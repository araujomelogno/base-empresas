"""SPEC_muestras_lista_exclusion_telefonos (D59): excluir empresas del sorteo con una lista de teléfonos en Excel o CSV."""
import io
import time

from openpyxl import Workbook

from conftest import cargar, rut_valido
from test_muestra import estudio, leer_csv


def xlsx(filas: list[list]) -> bytes:
    wb = Workbook()
    ws = wb.active
    for f in filas:
        ws.append(f)
    b = io.BytesIO()
    wb.save(b)
    return b.getvalue()


def subir(api, archivo, contenido, rol="jefe", nombre=None):
    r = api.c.post("/api/listas-exclusion", headers=api._h(rol), files={"archivo": (archivo, io.BytesIO(contenido))},
                   data={"nombre": nombre} if nombre else {})
    assert r.status_code == 200, r.text
    return r.json()


def base(api, n=10):
    """n empresas, todas con un fijo 2900000i; la 0 además tiene el celular 099 100 000 y la 1 el 099 100 001."""
    filas = [{"RUT": rut_valido(i), "Razón social": f"Empresa {i}",
              "Teléfono": f"2900{i:04d}" + (f" / 0991000{i:02d}" if i < 2 else ""),
              "Departamento": "Montevideo" if i % 2 else "Salto"} for i in range(n)]
    cargar(api, filas)


def empresa_id(sql, i):
    return sql.execute("SELECT id FROM empresa WHERE codigo = %s", (rut_valido(i),)).fetchone()["id"]


def marco(api, criterios, rol="jefe"):
    r = api.post("/muestras/marco", rol=rol, json=criterios)
    assert r.status_code == 200, r.text
    return r.json()


def sortear(api, est, criterios, nombre="M", semilla=7, template_id=None):
    m = api.post("/muestras", rol="jefe", json={"estudio_id": est["id"], "nombre": nombre, "criterios": criterios,
                                                "template_id": template_id})
    assert m.status_code == 200, m.text
    r = api.post(f"/muestras/{m.json()['id']}/sortear", rol="jefe", json={"semilla": semilla})
    assert r.status_code == 200, r.text
    return m.json()["id"], r.json()


# ─── L1 · Lectura del archivo ───

def test_excel_con_formatos_variados_y_repetidos(api):
    r = subir(api, "no llamar.xlsx", xlsx([["Nombre", "Teléfono"], ["a", "099 123 456"], ["b", "+598 99123456"],
                                           ["c", 99123456], [None, None], ["d", "2 413 2543"], ["e", "abc"]]))
    assert (r["filas"], r["n_numeros"], r["repetidos"], r["filas_repetidas"], r["n_invalidos"]) == (5, 2, 1, 2, 1)
    assert r["nombre"] == "no llamar" and r["columna"] == "Teléfono"
    assert r["invalidos"] == [{"fila": 7, "valor": "abc", "motivo": "sin dígitos"}]
    nums = leer_csv(api.get(f"/listas-exclusion/{r['id']}/numeros.csv", rol="jefe"))
    assert [x["e164"] for x in nums] == ["+59824132543", "+59899123456"]
    assert [x["nacional"] for x in nums] == ["24132543", "099123456"]


def test_celdas_numericas_sin_decimales_ni_notacion_cientifica(api):
    r = subir(api, "x.xlsx", xlsx([["celular"], [99123456.0], ["99123457.0"], ["9.9123458E+07"], ["(02) 413-2543"]]))
    assert r["n_numeros"] == 4 and r["n_invalidos"] == 0


def test_csv_sin_encabezado_usa_la_primera_columna(api):
    contenido = "29001234;Empresa A\n099 111 222;Empresa B\n\n598 29001235;C\n".encode("cp1252")
    r = subir(api, "lista.csv", contenido, nombre="Clientes 2026")
    assert (r["nombre"], r["filas"], r["n_numeros"], r["columna"]) == ("Clientes 2026", 3, 3, None)


def test_columna_por_nombre_sin_tildes_ni_mayusculas(api):
    r = subir(api, "l.csv", "id,NÚMERO,otro\n1,099111222,x\n2,099111223,y\n".encode())
    assert r["n_numeros"] == 2 and r["columna"] == "NÚMERO"


def test_limites_y_archivos_invalidos(api):
    grande = b"telefono\n" + b"2" * (10 * 1024 * 1024)
    r = api.subir("/listas-exclusion", "g.csv", grande, rol="jefe")
    assert r.status_code == 413 and "10 MB" in r.json()["detail"]
    muchos = "telefono\n" + "\n".join(f"099{i:06d}" for i in range(100_001))
    r = api.subir("/listas-exclusion", "m.csv", muchos.encode(), rol="jefe")
    assert r.status_code == 413 and "100.000" in r.json()["detail"]
    assert api.subir("/listas-exclusion", "a.pdf", b"x", rol="jefe").status_code == 415
    assert api.subir("/listas-exclusion", "a.csv", b"telefono\nhola\n", rol="jefe").status_code == 422
    assert api.subir("/listas-exclusion", "a.csv", b"telefono\n099111222\n", rol="coordinador").status_code == 403


def test_cuantos_estan_en_la_base_y_a_cuantas_empresas(api):
    base(api, 4)
    r = subir(api, "l.csv", b"tel\n29000000\n099100001\n29000003\n099999999\n")
    assert (r["n_numeros"], r["en_base"], r["empresas"]) == (4, 3, 3)
    assert api.get(f"/listas-exclusion/{r['id']}", rol="jefe").json()["empresas"] == 3


def test_cien_mil_numeros_en_menos_de_30_segundos(api):
    contenido = ("telefono\n" + "\n".join(f"099{i:06d}" for i in range(100_000))).encode()
    t0 = time.monotonic()
    r = subir(api, "grande.csv", contenido)
    assert r["n_numeros"] == 100_000
    assert time.monotonic() - t0 < 30


# ─── L3 · Exclusión en el marco y en el sorteo ───

def test_empresa_con_un_numero_en_la_lista_no_se_sortea(api, sql):
    base(api, 10)
    lista = subir(api, "l.csv", b"telefono\n099 100 000\n")   # el celular de la empresa 0 (también tiene un fijo)
    c = {"listas_exclusion": [lista["id"]], "estratificar_por": ["departamento"]}
    m = marco(api, c)
    assert (m["universo"], m["sorteables"], m["no_sorteables"]) == (10, 9, 1)
    assert m["exclusiones"]["lista_exclusion"] == 1
    salto = next(e for e in m["estratos"] if e["estrato"] == "Salto")
    assert salto["motivos"] == {"lista_exclusion": 1}
    ns = leer_csv(api.post("/muestras/marco/no-sorteables.csv", rol="jefe", json=c))
    assert [(x["rut"], x["motivo"]) for x in ns] == [(rut_valido(0), "en lista de exclusión")]
    est = estudio(api)
    mid, res = sortear(api, est, {**c, "n_por_estrato": 5, "reemplazos_por_estrato": 5})
    assert res["exclusiones"]["lista_exclusion"] == 1
    assert res["listas_exclusion"] == [{"id": lista["id"], "nombre": "l", "n_numeros": 1}]
    items = {r["empresa_id"] for r in sql.execute("SELECT empresa_id FROM muestra_item WHERE muestra_id = %s", (mid,))}
    assert len(items) == 9 and empresa_id(sql, 0) not in items
    assert api.post(f"/muestras/{mid}/verificar", rol="jefe").json()["resultado"] == "reproducible"
    det = api.get(f"/muestras/{mid}").json()
    assert det["criterios"]["listas_exclusion"] == [lista["id"]]


def test_vinculo_no_discable_tambien_excluye(api, sql):
    base(api, 4)
    eid = empresa_id(sql, 1)
    sql.execute("UPDATE telefono_vinculo SET estado = 'no_corresponde' WHERE empresa_id = %s"
                " AND telefono_id = (SELECT id FROM telefono WHERE e164 = '+59899100001')", (eid,))
    lista = subir(api, "l.csv", b"telefono\n099100001\n")
    m = marco(api, {"listas_exclusion": [lista["id"]]})
    assert m["sorteables"] == 3 and m["exclusiones"]["lista_exclusion"] == 1


def test_dos_listas_excluyen_la_union(api):
    base(api, 6)
    a = subir(api, "a.csv", b"telefono\n29000000\n29000001\n")
    b = subir(api, "b.csv", b"telefono\n29000001\n29000002\n")
    assert marco(api, {"listas_exclusion": [a["id"]]})["sorteables"] == 4
    assert marco(api, {"listas_exclusion": [a["id"], b["id"]]})["sorteables"] == 3
    csv = leer_csv(api.post("/muestras/marco/excluidas-por-lista.csv", rol="jefe",
                            json={"listas_exclusion": [a["id"], b["id"]]}))
    assert sorted((x["rut"], x["telefono"], x["lista"]) for x in csv) == sorted([
        (rut_valido(0), "29000000", "a"), (rut_valido(1), "29000001", "a"), (rut_valido(1), "29000001", "b"),
        (rut_valido(2), "29000002", "b")])


def test_lista_inexistente_se_rechaza_o_se_quita_con_aviso(api, sql):
    base(api, 2)
    r = api.post("/muestras/marco", rol="jefe", json={"listas_exclusion": [999]})
    assert r.status_code == 422 and "#999" in r.json()["detail"]
    sql.execute("INSERT INTO muestra_template (nombre, criterios, creado_por) VALUES ('T', '{\"listas_exclusion\": [999]}', 'x')")
    tid = sql.execute("SELECT id FROM muestra_template").fetchone()["id"]
    ap = api.post(f"/muestra-templates/{tid}/aplicar", rol="jefe").json()
    assert "listas_exclusion" not in ap["criterios"] and any("#999" in a for a in ap["avisos"])


# ─── L2 · Templates, borrador y borrado ───

def test_template_recuerda_la_lista(api):
    base(api, 8)
    lista = subir(api, "l.csv", b"telefono\n29000000\n29000003\n")
    c = {"listas_exclusion": [lista["id"]], "estratificar_por": ["departamento"]}
    t = api.post("/muestra-templates", rol="jefe", json={"nombre": "Con lista", "criterios": {**c, "n_por_estrato": 2}})
    assert t.status_code == 200, t.text
    ap = api.post(f"/muestra-templates/{t.json()['id']}/aplicar", rol="jefe").json()
    assert ap["criterios"]["listas_exclusion"] == [lista["id"]] and not ap["avisos"]
    directo = marco(api, c)
    assert (ap["marco"]["sorteables"], ap["marco"]["exclusiones"]) == (directo["sorteables"], directo["exclusiones"]) == \
        (6, {"lista_exclusion": 2, "total_excluidas": 2})
    assert "lista de exclusión de teléfonos" in api.get("/muestra-templates", rol="jefe").json()[0]["resumen"]["filtros"]


def test_no_se_borra_una_lista_en_uso(api, sql):
    base(api, 4)
    lista = subir(api, "Clientes.csv", b"telefono\n29000000\n")
    libre = subir(api, "Libre.csv", b"telefono\n29000001\n")
    t = api.post("/muestra-templates", rol="jefe", json={"nombre": "Ola 1", "criterios": {"listas_exclusion": [lista["id"]]}})
    r = api.delete(f"/listas-exclusion/{lista['id']}", rol="jefe")
    assert r.status_code == 409 and "template «Ola 1»" in r.json()["detail"]
    api.delete(f"/muestra-templates/{t.json()['id']}", rol="jefe")
    est = estudio(api)
    m = api.post("/muestras", rol="jefe", json={"estudio_id": est["id"], "nombre": "Muestra X",
                                                "criterios": {"listas_exclusion": [lista["id"]], "n_por_estrato": 1}})
    r = api.delete(f"/listas-exclusion/{lista['id']}", rol="jefe")
    assert r.status_code == 409 and "muestra «Muestra X» (Clima 2026, borrador)" in r.json()["detail"]
    sql.execute("DELETE FROM muestra WHERE id = %s", (m.json()["id"],))   # muestra borrada: la lista queda huérfana
    assert api.delete(f"/listas-exclusion/{lista['id']}", rol="jefe").json() == {"borrada": lista["id"]}
    assert api.delete(f"/listas-exclusion/{libre['id']}", rol="jefe").status_code == 200
    assert sql.execute("SELECT count(*) AS n FROM lista_exclusion_numero").fetchone()["n"] == 0


def test_listas_de_una_muestra_en_borrador(api):
    base(api, 4)
    lista = subir(api, "l.csv", b"telefono\n29000000\n")
    est = estudio(api)
    m = api.post("/muestras", rol="jefe", json={"estudio_id": est["id"], "nombre": "B", "criterios": {"n_por_estrato": 4}}).json()
    r = api.put(f"/muestras/{m['id']}/listas-exclusion", rol="jefe", json={"listas": [lista["id"]]})
    assert r.status_code == 200 and r.json()["listas"] == [{"id": lista["id"], "nombre": "l", "n_numeros": 1}]
    det = api.get(f"/muestras/{m['id']}").json()
    assert det["criterios"]["listas_exclusion"] == [lista["id"]] and det["criterios"]["n_por_estrato"] == 4
    assert api.put(f"/muestras/{m['id']}/listas-exclusion", rol="jefe", json={"listas": [999]}).status_code == 422
    api.post(f"/muestras/{m['id']}/sortear", rol="jefe", json={"semilla": 1})
    assert api.put(f"/muestras/{m['id']}/listas-exclusion", rol="jefe", json={"listas": []}).status_code == 409


def test_renombrar_y_elegir_una_lista_existente(api):
    lista = subir(api, "x.csv", b"telefono\n29000000\n")
    assert api.patch(f"/listas-exclusion/{lista['id']}", rol="jefe", json={"nombre": "No llamar"}).json()["nombre"] == "No llamar"
    todas = api.get("/listas-exclusion", rol="jefe").json()
    assert [(x["id"], x["nombre"], x["n_numeros"], x["creada_por"]) for x in todas] == \
        [(lista["id"], "No llamar", 1, "jefe@equipos.com.uy")]


def test_la_auditoria_no_guarda_los_numeros(api, sql):
    base(api, 3)
    lista = subir(api, "l.csv", b"telefono\n099 100 000\n29000002\n")
    est = estudio(api)
    sortear(api, est, {"listas_exclusion": [lista["id"]], "n_por_estrato": 1})
    api.patch(f"/listas-exclusion/{lista['id']}", rol="jefe", json={"nombre": "otra"})
    textos = [r["t"] for r in sql.execute("SELECT detalle::text AS t FROM auditoria WHERE detalle IS NOT NULL"
                                          " AND (accion LIKE 'lista_exclusion.%%' OR accion LIKE 'muestra.%%')")]
    assert textos and not any(x in t for t in textos for x in ("99100000", "29000002"))
    crear = sql.execute("SELECT detalle FROM auditoria WHERE accion = 'lista_exclusion.crear'").fetchone()["detalle"]
    assert crear["n_numeros"] == 2 and crear["empresas"] == 2
