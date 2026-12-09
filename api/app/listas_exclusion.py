"""Listas de exclusión de teléfonos para el armado de muestras (SPEC_muestras_lista_exclusion_telefonos, D59).

En el paso «1 · Filtros» se sube un Excel o un CSV con números. Cada número se normaliza con la misma regla que las
cargas (telefonos.normalizar) y se guarda su E.164. Una empresa del universo queda no sorteable, con el motivo
«en lista de exclusión», si ALGUNO de sus teléfonos vinculados (en cualquier estado, discable o no) está en alguna de
las listas de criterios.listas_exclusion.

Las listas son inmutables (subir otro archivo crea una lista nueva) y no se borran mientras las use una muestra o un
template. Los números nunca van a la auditoría ni a los registros: solo el nombre y los conteos.
"""
import csv
import io
import re
import unicodedata
from decimal import Decimal, InvalidOperation

from fastapi import HTTPException
from psycopg.types.json import Jsonb

from . import auditoria, telefonos
from .lectores import _decodificar

MAX_NUMEROS = 100_000
MAX_BYTES = 10 * 1024 * 1024
MAX_INVALIDOS_DEVUELTOS = 2_000
COLUMNAS = ("telefono", "numero", "tel", "celular")
REGLA = "lista_exclusion"


# ─────────────────────────────────────────────────────────────
# Lectura del archivo
# ─────────────────────────────────────────────────────────────

def _sin_tildes(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower().strip()


def _texto_celda(v) -> str:
    """Celda a texto, sin decimales ni notación científica (99123456.0 y 9.9123456E+07 → 99123456)."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, float):
        if v != v:
            return ""
        return str(int(v)) if v.is_integer() else str(v)
    if isinstance(v, int):
        return str(v)
    s = str(v).strip()
    if re.fullmatch(r"\d+\.0+", s):
        return s.split(".")[0]
    if re.fullmatch(r"\d+(?:[.,]\d+)?[eE]\+?\d+", s):
        try:
            d = Decimal(s.replace(",", "."))
            if d == d.to_integral_value():
                return str(int(d))
        except InvalidOperation:
            pass
    return s


def normalizar(valor) -> telefonos.Telefono:
    """telefonos.normalizar con los arreglos de una planilla: celdas numéricas y el 0 que Excel le saca a un celular."""
    s = _texto_celda(valor)
    if re.fullmatch(r"9\d{7}", s):
        s = "0" + s        # celular de 8 dígitos al que Excel le sacó el 0
    return telefonos.normalizar(s)


def _filas(datos: bytes, archivo: str):
    """(encabezado, iterador de (número de fila, celdas)) de la primera hoja."""
    ext = (archivo or "").rsplit(".", 1)[-1].lower() if "." in (archivo or "") else ""
    if ext == "csv" or ext == "txt":
        txt = _decodificar(datos)
        primeras = txt[:5000]
        sep = ";" if primeras.count(";") >= primeras.count(",") and ";" in primeras else ","
        if sep == "," and "\t" in primeras and "," not in primeras:
            sep = "\t"
        filas = ((i, f) for i, f in enumerate(csv.reader(io.StringIO(txt), delimiter=sep), start=1))
    elif ext == "xlsx":
        from openpyxl import load_workbook
        try:
            wb = load_workbook(io.BytesIO(datos), read_only=True, data_only=True)
        except Exception as e:
            raise HTTPException(422, f"No se pudo abrir el Excel: {e}") from e
        filas = ((i, list(f or ())) for i, f in enumerate(wb.worksheets[0].iter_rows(values_only=True), start=1))
    elif ext == "xls":
        try:
            import xlrd
            hoja = xlrd.open_workbook(file_contents=datos).sheet_by_index(0)
        except Exception as e:
            raise HTTPException(422, f"No se pudo abrir el Excel: {e}") from e
        filas = ((i + 1, hoja.row_values(i)) for i in range(hoja.nrows))
    else:
        raise HTTPException(415, "Formato no soportado: subí un .xlsx, .xls o .csv")
    for i, f in filas:
        celdas = [_texto_celda(c) for c in f]
        if any(c.strip() for c in celdas):
            yield i, celdas


def leer(datos: bytes, archivo: str) -> dict:
    """Lee el archivo y devuelve {filas, numeros (e164, en el orden del archivo, sin repetir), invalidos, repetidos,
    columna}. La columna es la que se llama teléfono, número, tel o celular; si ninguna, la primera."""
    if len(datos) > MAX_BYTES:
        raise HTTPException(413, f"El archivo pesa {len(datos) / 1024 / 1024:.1f} MB: el máximo es 10 MB")
    filas = _filas(datos, archivo)
    try:
        n1, primera = next(filas)
    except StopIteration:
        raise HTTPException(422, "El archivo está vacío") from None
    nombres = [_sin_tildes(c) for c in primera]
    col = next((k for k, c in enumerate(nombres) if c in COLUMNAS), None)
    pendientes = []
    if col is None:
        col = 0
        # Sin encabezado reconocible: si la primera fila ya es un número, es un dato
        if primera and normalizar(primera[0]).e164:
            pendientes.append((n1, primera))
    columna = primera[col] if not pendientes and col < len(primera) else None
    vistos: dict[str, int] = {}
    invalidos, leidas = [], 0

    def todas():
        yield from pendientes
        yield from filas

    for i, celdas in todas():
        valor = celdas[col] if col < len(celdas) else ""
        if not valor.strip():
            continue
        leidas += 1
        if leidas > MAX_NUMEROS:
            raise HTTPException(413, f"La lista tiene más de {MAX_NUMEROS:,} números: el máximo es {MAX_NUMEROS:,}"
                                .replace(",", "."))
        t = normalizar(valor)
        if not t.e164:
            invalidos.append({"fila": i, "valor": valor[:80], "motivo": t.motivo or "no es un teléfono"})
        else:
            vistos[t.e164] = vistos.get(t.e164, 0) + 1
    # repetidos: números que aparecen más de una vez; filas_repetidas: las filas de más (filas = válidos + inválidos
    # + filas_repetidas)
    return {"filas": leidas, "numeros": list(vistos), "invalidos": invalidos,
            "repetidos": sum(1 for n in vistos.values() if n > 1),
            "filas_repetidas": sum(n - 1 for n in vistos.values()), "columna": columna}


# ─────────────────────────────────────────────────────────────
# Guardado
# ─────────────────────────────────────────────────────────────

def _en_base(conn, ids: list[int]) -> dict:
    """De los números de las listas: cuántos están en la base y a cuántas empresas están vinculados."""
    r = conn.execute(
        "SELECT count(DISTINCT t.id) AS en_base, count(DISTINCT v.empresa_id) AS empresas"
        " FROM lista_exclusion_numero l JOIN telefono t ON t.e164 = l.e164"
        " LEFT JOIN telefono_vinculo v ON v.telefono_id = t.id WHERE l.lista_id = ANY(%s)", (ids,)).fetchone()
    return {"en_base": r["en_base"], "empresas": r["empresas"]}


def crear(conn, datos: bytes, archivo: str, nombre: str | None, actor: str) -> dict:
    leido = leer(datos, archivo)
    if not leido["numeros"]:
        raise HTTPException(422, f"No se encontró ningún número válido en el archivo ({len(leido['invalidos'])} inválidos)")
    nombre = (nombre or "").strip() or re.sub(r"\.(xlsx|xls|csv|txt)$", "", archivo or "", flags=re.I).strip() or "Lista"
    lista = conn.execute(
        "INSERT INTO lista_exclusion (nombre, archivo, n_numeros, n_invalidos, n_repetidos, n_filas, creada_por)"
        " VALUES (%s,%s,%s,%s,%s,%s,%s) RETURNING *",
        (nombre[:200], archivo, len(leido["numeros"]), len(leido["invalidos"]), leido["repetidos"], leido["filas"],
         actor)).fetchone()
    with conn.cursor() as cur, cur.copy("COPY lista_exclusion_numero (lista_id, e164) FROM STDIN") as cp:
        for e in leido["numeros"]:
            cp.write_row((lista["id"], e))
    conteos = _en_base(conn, [lista["id"]])
    auditoria.registrar(conn, actor, "lista_exclusion.crear", "lista_exclusion", lista["id"],
                        {"nombre": lista["nombre"], "archivo": archivo, "filas": leido["filas"],
                         "n_numeros": lista["n_numeros"], "n_invalidos": lista["n_invalidos"],
                         "repetidos": leido["repetidos"], **conteos})
    return {**_publica(lista), "repetidos": leido["repetidos"], "filas_repetidas": leido["filas_repetidas"],
            "filas": leido["filas"], "columna": leido["columna"],
            **conteos, "invalidos": leido["invalidos"][:MAX_INVALIDOS_DEVUELTOS],
            "invalidos_recortados": len(leido["invalidos"]) > MAX_INVALIDOS_DEVUELTOS}


def _publica(lista: dict) -> dict:
    return {k: lista[k] for k in ("id", "nombre", "archivo", "n_numeros", "n_invalidos", "n_repetidos", "n_filas",
                                  "creada", "creada_por")}


def obtener(conn, lista_id: int) -> dict:
    lista = conn.execute("SELECT * FROM lista_exclusion WHERE id = %s", (lista_id,)).fetchone()
    if lista is None:
        raise HTTPException(404, "Lista de exclusión inexistente")
    return {**_publica(lista), "repetidos": lista["n_repetidos"], **_en_base(conn, [lista_id]), **usos(conn, lista_id)}


def listar(conn) -> list[dict]:
    """P1: las listas ya subidas, para elegirlas en otra muestra (sin los números)."""
    return [_publica(r) for r in conn.execute("SELECT * FROM lista_exclusion ORDER BY creada DESC, id DESC")]


def por_ids(conn, ids: list[int]) -> list[dict]:
    """Id, nombre y cantidad de números de cada lista, en el orden pedido (las que no existen no vienen)."""
    if not ids:
        return []
    filas = {r["id"]: r for r in conn.execute(
        "SELECT id, nombre, n_numeros FROM lista_exclusion WHERE id = ANY(%s)", (list(ids),))}
    return [dict(filas[i]) for i in ids if i in filas]


def usos(conn, lista_id: int) -> dict:
    """Muestras (de cualquier estado) y templates que la usan en sus criterios."""
    j = Jsonb([lista_id])
    muestras = conn.execute(
        "SELECT m.id, m.nombre, m.estado, e.nombre AS estudio FROM muestra m JOIN estudio e ON e.id = m.estudio_id"
        " WHERE m.criterios->'listas_exclusion' @> %s ORDER BY m.id", (j,)).fetchall()
    plantillas = conn.execute(
        "SELECT id, nombre FROM muestra_template WHERE criterios->'listas_exclusion' @> %s ORDER BY id", (j,)).fetchall()
    return {"muestras": muestras, "templates": plantillas}


def renombrar(conn, lista_id: int, nombre: str, actor: str) -> dict:
    n = (nombre or "").strip()
    if not n:
        raise HTTPException(422, "Indicá el nombre de la lista")
    lista = conn.execute("UPDATE lista_exclusion SET nombre = %s WHERE id = %s RETURNING *", (n[:200], lista_id)).fetchone()
    if lista is None:
        raise HTTPException(404, "Lista de exclusión inexistente")
    auditoria.registrar(conn, actor, "lista_exclusion.renombrar", "lista_exclusion", lista_id, {"nombre": n})
    return _publica(lista)


def borrar(conn, lista_id: int, actor: str) -> dict:
    lista = conn.execute("SELECT * FROM lista_exclusion WHERE id = %s FOR UPDATE", (lista_id,)).fetchone()
    if lista is None:
        raise HTTPException(404, "Lista de exclusión inexistente")
    u = usos(conn, lista_id)
    if u["muestras"] or u["templates"]:
        quien = [f"la muestra «{m['nombre']}» ({m['estudio']}, {m['estado']})" for m in u["muestras"][:3]]
        quien += [f"el template «{t['nombre']}»" for t in u["templates"][:3]]
        resto = len(u["muestras"]) + len(u["templates"]) - len(quien)
        raise HTTPException(409, f"La lista «{lista['nombre']}» no se puede borrar: la usa {', '.join(quien)}"
                                 + (f" y {resto} más" if resto > 0 else ""))
    conn.execute("DELETE FROM lista_exclusion WHERE id = %s", (lista_id,))
    auditoria.registrar(conn, actor, "lista_exclusion.borrar", "lista_exclusion", lista_id,
                        {"nombre": lista["nombre"], "n_numeros": lista["n_numeros"]})
    return {"borrada": lista_id}


def numeros(conn, lista_id: int) -> tuple[dict, list[str]]:
    lista = conn.execute("SELECT * FROM lista_exclusion WHERE id = %s", (lista_id,)).fetchone()
    if lista is None:
        raise HTTPException(404, "Lista de exclusión inexistente")
    return lista, [r["e164"] for r in conn.execute(
        "SELECT e164 FROM lista_exclusion_numero WHERE lista_id = %s ORDER BY e164", (lista_id,))]


# ─────────────────────────────────────────────────────────────
# Criterios y armado
# ─────────────────────────────────────────────────────────────

def validar(conn, ids, problema=None) -> list[int]:
    """criterios.listas_exclusion: ids de listas que existen. Las que no: problema(msg) (se sacan con aviso o se
    rechazan, como el resto de los criterios); sin problema, 422."""
    if problema is None:
        def problema(msg):
            raise HTTPException(422, msg)
    try:
        pedidas = sorted({int(x) for x in (ids or [])})
    except (TypeError, ValueError):
        raise HTTPException(422, "Listas de exclusión inválidas") from None
    if not pedidas:
        return []
    existen = {r["id"] for r in conn.execute("SELECT id FROM lista_exclusion WHERE id = ANY(%s)", (pedidas,))}
    for i in pedidas:
        if i not in existen:
            problema(f"Se quitó la lista de exclusión #{i}: ya no existe")
    return [i for i in pedidas if i in existen]


def empresas_excluidas(conn, ids: list[int]) -> set[int]:
    """Las empresas con algún teléfono vinculado (en cualquier estado) que está en alguna de las listas. Una sola
    consulta, desde los números de las listas (índice por e164) hacia los vínculos."""
    if not ids:
        return set()
    return {r["empresa_id"] for r in conn.execute(
        "SELECT DISTINCT v.empresa_id FROM lista_exclusion_numero l JOIN telefono t ON t.e164 = l.e164"
        " JOIN telefono_vinculo v ON v.telefono_id = t.id WHERE l.lista_id = ANY(%s)", (list(ids),))}


def aplicar(conn, universo: list[dict], ids: list[int], bloqueos) -> None:
    """Regla «lista_exclusion»: se suma a los bloqueos del armado (marco y sorteo), como el filtro de origen."""
    if not ids:
        return
    excluidas = empresas_excluidas(conn, ids)
    if not excluidas:
        return
    for f in universo:
        if f["id"] in excluidas:
            bloqueos[f["id"]].add(REGLA)


def coincidencias(conn, ids: list[int], empresa_ids: list[int]) -> dict[int, list[tuple[str, str]]]:
    """P1: por empresa, los números de las listas que coincidieron, con el nombre de la lista."""
    salida: dict[int, list[tuple[str, str]]] = {}
    if not ids or not empresa_ids:
        return salida
    for r in conn.execute(
            "SELECT DISTINCT v.empresa_id, t.e164, x.nombre FROM lista_exclusion_numero l"
            " JOIN lista_exclusion x ON x.id = l.lista_id JOIN telefono t ON t.e164 = l.e164"
            " JOIN telefono_vinculo v ON v.telefono_id = t.id"
            " WHERE l.lista_id = ANY(%s) AND v.empresa_id = ANY(%s) ORDER BY v.empresa_id, t.e164, x.nombre",
            (list(ids), list(empresa_ids))):
        salida.setdefault(r["empresa_id"], []).append((r["e164"], r["nombre"]))
    return salida
