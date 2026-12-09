"""Actualiza el manual de Word: excluir empresas del sorteo con una lista de teléfonos (D59). Guía 7 (remite a la nueva),
guía 35 nueva (subir la lista, el resultado y los inválidos, el formato del archivo, el marco, el informe del sorteo, la
muestra en borrador y la tabla de listas en Templates; figuras 44ao a 44at) y el glosario. Se aplica después de
manual_descubrimiento.py.

Uso: python docs/build/manual_listas.py docs/Manual_de_usuario_Base_de_Empresas.docx docs/manual/img
"""
import copy
import itertools
import sys

import docx
from docx.oxml.ns import qn
from PIL import Image

RUTA, IMG = sys.argv[1], sys.argv[2]
d = docx.Document(RUTA)
ids = itertools.count(9999)


def par(prefijo, estilo=None):
    return next(p for p in d.paragraphs if p.text.strip().startswith(prefijo) and (estilo is None or p.style.name == estilo))


T_TEXTO = par("Corregir un mapeo.")
RPR_NEG, RPR_NOR = copy.deepcopy(T_TEXTO.runs[0]._r.rPr), copy.deepcopy(T_TEXTO.runs[1]._r.rPr)
T_H2 = par("Administrador/a", "Heading 2")
T_H3 = par("Guía 18.", "Heading 3")
T_CAPTION = par("Figura 44.")
T_IMAGEN = d.paragraphs[[i for i, p in enumerate(d.paragraphs) if p.text.startswith("Figura 44.")][0] - 1]
assert T_IMAGEN._p.xpath(".//w:drawing")
ANCHO_MAX = int(T_IMAGEN._p.find(".//" + qn("wp:extent")).get("cx"))


def _limpiar(el):
    for h in list(el):
        if h.tag != qn("w:pPr"):
            el.remove(h)


def _run(el, texto, rpr):
    r = el.makeelement(qn("w:r"), {})
    if rpr is not None:
        r.append(copy.deepcopy(rpr))
    t = r.makeelement(qn("w:t"), {qn("xml:space"): "preserve"})
    t.text = texto
    r.append(t)
    el.append(r)


def texto(segs, plantilla=T_TEXTO):
    el = copy.deepcopy(plantilla._p)
    _limpiar(el)
    for t, neg in segs:
        _run(el, t, RPR_NEG if neg else RPR_NOR)
    return el


def titulo(t, plantilla):
    el = copy.deepcopy(plantilla._p)
    rpr = plantilla.runs[0]._r.rPr
    _limpiar(el)
    _run(el, t, rpr)
    return el


def imagen(nombre, ancho=1.0):
    el = copy.deepcopy(T_IMAGEN._p)
    rid, _ = d.part.get_or_add_image(f"{IMG}/{nombre}.png")
    el.find(".//" + qn("a:blip")).set(qn("r:embed"), rid)
    w, h = Image.open(f"{IMG}/{nombre}.png").size
    cx = int(ANCHO_MAX * ancho)
    cy = int(cx * h / w)
    for tag in ("wp:extent", "a:ext"):
        e = el.find(".//" + qn(tag))
        e.set("cx", str(cx))
        e.set("cy", str(cy))
    pr = el.find(".//" + qn("wp:docPr"))
    pr.set("id", str(next(ids)))
    pr.set("name", nombre)
    return el


def caption(numero, t):
    el = copy.deepcopy(T_CAPTION._p)
    runs = el.findall(qn("w:r"))
    runs[0].find(qn("w:t")).text = f"Figura {numero}. "
    runs[1].find(qn("w:t")).text = t
    for r in runs[2:]:
        el.remove(r)
    return el


def tabla(filas):
    plantilla = next(t for t in d.tables if t.rows[0].cells[0].text.strip() == "Para…")
    tbl = copy.deepcopy(plantilla._tbl)
    trs = tbl.findall(qn("w:tr"))
    for tr in trs[2:]:
        tbl.remove(tr)
    for _ in filas[2:]:
        tbl.append(copy.deepcopy(trs[1]))
    t = docx.table.Table(tbl, plantilla._parent)
    for i, f in enumerate(filas):
        for j, v in enumerate(f):
            p = t.rows[i].cells[j].paragraphs[0]
            for r in p.runs[1:]:
                r._r.getparent().remove(r._r)
            p.runs[0].text = v
    return tbl


def celda(t, fila, col, valor):
    p = t.rows[fila].cells[col].paragraphs[0]
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
    p.runs[0].text = valor


def tabla_con(primera):
    return next(t for t in d.tables if t.rows[0].cells[0].text.strip() == primera)


def reemplazar(p, segs):
    el = texto(segs, p)
    p._p.addprevious(el)
    p._p.getparent().remove(p._p)




_paso = par("1 \tFiltros")._p.findall(qn("w:r"))
RPR_PASO_NEG, RPR_PASO_NOR = copy.deepcopy(_paso[3].find(qn("w:rPr"))), copy.deepcopy(_paso[4].find(qn("w:rPr")))
_celda = tabla_con("Para…").rows[1].cells[1].paragraphs[0].runs
RPR_CELDA_NOR = copy.deepcopy(_celda[1]._r.rPr)


def tabla_mixta(filas):
    """Como tabla(), pero la segunda columna lleva una parte en negrita y otra normal: (negrita, normal)."""
    tbl = tabla([[f[0], f[1] if isinstance(f[1], str) else f[1][0]] for f in filas])
    t = docx.table.Table(tbl, None)
    for i, f in enumerate(filas):
        if not isinstance(f[1], str):
            el = t.rows[i].cells[1].paragraphs[0]._p
            _run(el, f[1][1], RPR_CELDA_NOR)
    return tbl


def item(p, segs):
    """Reescribe un paso numerado (« 1 \\t…») conservando el número y el tabulador."""
    runs = p._p.findall(qn("w:r"))
    rpr_neg, rpr_nor = copy.deepcopy(RPR_PASO_NEG), copy.deepcopy(RPR_PASO_NOR)
    for r in runs[3:]:
        p._p.remove(r)
    if runs[2].find(qn("w:t")) is not None and runs[2].find(qn("w:t")).text not in (None, "\t"):
        runs[2].find(qn("w:t")).text = "\t"
    for t, neg in segs:
        _run(p._p, t, rpr_neg if neg else rpr_nor)


def item_nuevo(p, numero, segs):
    """Clona el paso p a continuación de sí mismo con otro número y otro texto."""
    el = copy.deepcopy(p._p)
    p._p.addnext(el)
    q = docx.text.paragraph.Paragraph(el, p._parent)
    el.findall(qn("w:r"))[1].find(qn("w:t")).text = f"{numero} "
    item(q, segs)
    return q


def cambiar_imagen(caption_prefijo, nombre, ancho=1.0):
    ps = d.paragraphs
    i = next(i for i, p in enumerate(ps) if p.text.startswith(caption_prefijo))
    viejo = ps[i - 1]._p
    assert viejo.xpath(".//w:drawing"), caption_prefijo
    viejo.addprevious(imagen(nombre, ancho))
    viejo.getparent().remove(viejo)


def caption_texto(prefijo, t):
    p = par(prefijo)
    p.runs[1].text = t
    for r in p.runs[2:]:
        r._r.getparent().remove(r._r)




def agregar_fila(t, valores):
    """Clona la última fila de la tabla t y le pone otros valores."""
    tr = copy.deepcopy(t.rows[-1]._tr)
    t._tbl.append(tr)
    for j, v in enumerate(valores):
        celda(t, len(t.rows) - 1, j, v)


# ── Guía 7, paso 1: remite a la guía 35 ──
p = par("1 \tFiltros")
p.runs[-1].text = p.runs[-1].text.rstrip() + (" Abajo, «Excluir empresas con estos teléfonos» deja afuera a las empresas que "
                                              "tienen algún número de una lista subida en Excel o CSV (guía 35).")

# ── Guía 35 nueva, después de la guía 34 ──
ancla = par("Figura 44an.")._p
bloques = [
    titulo("Guía 35. Muestras: excluir empresas con una lista de teléfonos", T_H3),
    texto([("Para qué. ", True), ("Para que una muestra no llame a ciertos números (los que se usaron en otro estudio fuera del "
           "sistema, los que pidió un cliente, una lista de «no llamar»). Toda empresa que tenga alguno de esos números "
           "vinculado, en cualquiera de sus teléfonos, queda no sorteable con el motivo «en lista de exclusión»: no sale ni "
           "como titular ni como reemplazo, aunque tenga otros teléfonos.", False)]),
    texto([("Subir la lista. ", True), ("En el paso 1 de «Nueva muestra», en Excluir empresas con estos teléfonos, tocá Subir "
           "lista (Excel o CSV). Un recuadro dice cuántas filas se leyeron, cuántos números válidos, inválidos y repetidos "
           "había, y de los válidos cuántos están en la base y a cuántas empresas están vinculados. Ver inválidos lista la "
           "fila, el valor y el motivo de cada uno: no se guardan y no impiden seguir.", False)]),
    imagen("88-lista-subida", 0.6), caption("44ao", "Una lista recién subida"),
    imagen("89-lista-invalidos", 0.6), caption("44ap", "Ver inválidos: la fila, el valor y el motivo"),
    tabla([["El archivo", "Cómo se lee"],
           ["Formato", ".xlsx, .xls o .csv (separado por coma o punto y coma); la primera hoja"],
           ["Columna", "La que se llame teléfono, número, tel o celular (sin importar mayúsculas ni tildes); si no, la primera"],
           ["Filas", "Una por número; se ignoran las vacías y la de encabezado"],
           ["Números", "Con espacios, puntos, guiones, paréntesis, +598 o 598. Las celdas numéricas de Excel se leen sin "
                       "decimales, y a un celular al que Excel le sacó el 0 se le agrega"],
           ["Límites", "Hasta 100.000 números y 10 MB por archivo"]]),
    texto([("Varias listas. ", True), ("Cada lista queda como un chip con su nombre y su cantidad de números: "
           "⬇ baja los números, ✎ le cambia el nombre y × la quita de la muestra. Una empresa queda afuera si tiene un número en cualquiera de "
           "ellas. Elegir una lista existente ofrece las que ya se subieron, con su fecha y quién la subió.", False)]),
    texto([("El marco. ", True), ("Ver marco disponible cuenta a las excluidas en No sorteables, con el motivo «en lista de "
           "exclusión», en el total y en cada estrato. Qué empresas excluyen las listas baja un CSV con el RUT, la razón social, "
           "el estrato, el número que coincidió y la lista. Ojo: si la lista tiene el número de un intermediario, se excluyen "
           "todas las empresas que lo tienen vinculado.", False)]),
    imagen("91-marco-lista-exclusion", 0.75), caption("44aq", "«En lista de exclusión» entre los motivos de no sorteables"),
    texto([("Al sortear. ", True), ("La regla se vuelve a calcular. En el detalle de la muestra, No sorteables al sortear dice "
           "«Excluidas por lista: N empresas» con cada lista y su enlace para bajar los números. «Verificar reproducibilidad» "
           "funciona igual.", False)]),
    imagen("92-sorteo-excluidas-por-lista", 0.55), caption("44ar", "El informe del sorteo con las excluidas por lista"),
    texto([("Borradores, templates y borrado. ", True), ("Una muestra en borrador muestra la misma sección en su detalle, para "
           "cambiar las listas antes de sortear. Un template guarda sus listas. Las listas no cambian: subir otro archivo crea "
           "otra. En Templates de sorteo, la tabla Listas de exclusión de teléfonos permite bajar los números o borrar una "
           "lista; no se borra mientras la use una muestra o un template, y el mensaje dice cuál. Ni la Auditoría ni los "
           "registros guardan los números.", False)]),
    imagen("93-borrador-listas", 1.0), caption("44as", "Una muestra en borrador: las listas se cambian en su detalle"),
    imagen("94-templates-listas", 1.0), caption("44at", "Templates de sorteo: las listas de exclusión"),
]
for el in bloques:
    ancla.addnext(el)
    ancla = el

# ── Glosario ──
g = tabla_con("Término")
agregar_fila(g, ["Lista de exclusión", "Archivo de teléfonos subido en el paso 1 de una muestra: las empresas con alguno de "
                                       "esos números quedan no sorteables («en lista de exclusión»). Se guarda con la muestra "
                                       "y el template y no cambia"])

d.save(RUTA)
print("ok")
