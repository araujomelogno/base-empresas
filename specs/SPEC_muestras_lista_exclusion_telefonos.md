# SPEC — Muestras: excluir empresas por una lista de teléfonos subida en Excel

**Sistema:** Base de Empresas (repo `araujomelogno/base-empresas`, región **us-central1**)
**Destino:** `specs/SPEC_muestras_lista_exclusion_telefonos.md`, para que Claude Code lo implemente y lo despliegue.
**Base:** `main` en `00f03e9` (PR #28, D58).
**Fecha:** 09/12/2026
**Decisiones de Germán Araújo:**
- Si **cualquiera** de los teléfonos de una empresa está en la lista, se excluye la empresa entera.
- La lista se guarda con la muestra y con los templates.
- En el marco, las empresas excluidas aparecen como **no sorteables**, con el motivo «en lista de exclusión».

---

## 1. Problema

A veces hay que armar una muestra que no llame a ciertos números. Por ejemplo, los que ya se usaron en otro estudio fuera del sistema, los que pidió un cliente o una lista de «no llamar». Hoy no hay forma de cargar esos números en el armado de la muestra. Hay que sortear y después buscar y borrar ítems a mano, lo que además rompe la limpieza del sorteo.

## 2. Objetivos

1. En el paso «1 · Filtros» se puede subir un Excel o un CSV con números de teléfono.
2. Ninguna empresa que tenga alguno de esos números vinculado sale sorteada, ni como titular ni como reemplazo.
3. Se ve cuántos números se leyeron, cuántos se reconocieron y cuántas empresas quedan excluidas por la lista, en total y por estrato.
4. Con la misma lista, el sorteo es reproducible, y la lista queda registrada en la muestra y en el template.

## 3. Fuera de alcance

- Excluir por RUT o por razón social. Se puede agregar después con la misma estructura (P2).
- Una lista «no llamar» global y permanente para todas las muestras. Esta lista es por muestra o template.
- Sacar ítems de muestras ya sorteadas.
- Excluir solo el número y seguir sorteando la empresa con sus otros teléfonos (se descartó: decide la empresa entera).

## 4. Historias de usuario

- Como **jefe de campo**, quiero subir una planilla con números para que la muestra no incluya a las empresas que los tienen.
- Como **jefe de campo**, quiero ver cuántos números no se pudieron leer y cuántos no están en la base, para saber si subí bien el archivo.
- Como **jefe de campo**, quiero que el template recuerde la lista, para repetir el armado sin volver a subirla.
- Como **auditor**, quiero saber qué lista se usó en una muestra y poder verificar el sorteo.

## 5. Requisitos (P0)

### L1. Subir la lista

**Dónde.** En «1 · Filtros» del asistente «Nueva muestra», en la edición de templates y en el detalle de una muestra en **borrador**, aparece la sección **«Excluir empresas con estos teléfonos»** con el botón «Subir lista (Excel o CSV)».

**Formato aceptado.**
- `.xlsx`, `.xls` o `.csv` (separado por coma o punto y coma).
- Se toma la primera hoja. La columna de los números es la que se llame `telefono`, `teléfono`, `numero`, `número`, `tel` o `celular` (sin distinguir mayúsculas ni tildes). Si ninguna se llama así, se usa la **primera columna**.
- Una fila por número. Se ignoran las filas vacías y la de encabezado.

**Normalización.** Cada valor pasa por `telefonos.normalizar` (la misma regla que en las cargas) y se guarda su `e164`. Además:
- Las celdas numéricas de Excel se leen como texto **sin** decimales ni notación científica (por ejemplo, `99123456.0` → `99123456`).
- Si un número de 8 dígitos empieza con 9 (un celular al que Excel le sacó el 0), se le agrega el 0 adelante antes de normalizar.
- Se aceptan espacios, puntos, guiones, paréntesis y el prefijo `+598` o `598`.

**Resultado de la subida** (se muestra en un recuadro debajo del botón, antes de seguir):
- Filas leídas · números válidos · inválidos · repetidos dentro del archivo.
- De los válidos: **cuántos están en la base** (existen en `telefono`) y **a cuántas empresas** están vinculados.
- Un enlace «Ver inválidos» con la fila y el valor de cada uno. Los inválidos no se guardan y no impiden seguir.

**Límites.** Hasta **100.000 números** y **10 MB** por archivo. Si se supera, se rechaza el archivo con el motivo.

**Varias listas.** Se pueden subir varias. Cada una queda como un chip con su nombre (el del archivo, editable) y su cantidad de números, y se puede quitar. Una empresa queda excluida si tiene un número en **cualquiera** de ellas.

### L2. Guardado

- **Tabla nueva `lista_exclusion`**: `id`, `nombre`, `archivo` (nombre original), `n_numeros`, `n_invalidos`, `creada`, `creada_por`.
- **Tabla nueva `lista_exclusion_numero`**: `lista_id`, `e164`, con clave primaria (`lista_id`, `e164`) e índice por `e164`.
- Las listas son **inmutables**: subir otro archivo crea una lista nueva. Así, una muestra o un template que la usa no cambia por debajo.
- **En los criterios:** `criterios.listas_exclusion = [id, …]`, en la muestra y en el template, como el resto de los filtros.
- Al aplicar un template cuya lista ya no existe, se saca con aviso, como hoy con lo que ya no existe en un template.
- **Borrado:** una lista no se puede borrar mientras la use una muestra (de cualquier estado) o un template. Si no la usa nadie, se borra con sus números. Si la muestra que la usaba se borra, la lista queda huérfana y se puede borrar.
- Auditoría: `lista_exclusion.crear` (con nombre y conteos, nunca los números) y `lista_exclusion.borrar`.

**Endpoints:**
- `POST /listas-exclusion` (multipart): crea la lista y devuelve `{id, nombre, n_numeros, n_invalidos, repetidos, en_base, empresas, invalidos: [{fila, valor, motivo}]}`.
- `GET /listas-exclusion/{id}`: datos y conteos (no los números).
- `GET /listas-exclusion/{id}/numeros.csv`: los números normalizados, para revisar.
- `DELETE /listas-exclusion/{id}`: con la regla de borrado de arriba.
- Permisos: los mismos que para crear una muestra (jefe de campo).

### L3. Exclusión en el marco y en el sorteo

- **Regla nueva `lista_exclusion`** en el cálculo de bloqueos del armado: una empresa del universo queda bloqueada si **algún** teléfono vinculado a ella (`telefono_vinculo`, en cualquier estado, discable o no) tiene un `e164` presente en alguna de las listas de `criterios.listas_exclusion`. Se suma a `bloqueos` como `sin_telefono_discable`, `enfriamiento`, etc. Se aplica junto a `_filtro_origen`, en `previsualizar_marco` y en `sortear`.
- **Consulta:** una sola por armado, por ejemplo `SELECT DISTINCT v.empresa_id FROM telefono_vinculo v JOIN telefono t ON t.id = v.telefono_id JOIN lista_exclusion_numero l ON l.e164 = t.e164 WHERE l.lista_id = ANY(%s) AND v.empresa_id = ANY(%s)`.
- **Marco (D56):** esas empresas cuentan en **No sorteables**, con el motivo **«en lista de exclusión»** (agregar la etiqueta en `ui.js`). Aparecen en el detalle por motivo de cada estrato, en el Excel de tamaños y en «Descargar no sorteables».
- **Sorteo:** no entran al snapshot. Como el snapshot guarda solo las sorteables, «Verificar reproducibilidad» no cambia.
- **Momento del cálculo:** igual que las demás reglas, se calcula al ver el marco y se vuelve a calcular al sortear. Si entre una cosa y la otra se vincula un número de la lista a otra empresa, esa empresa también queda excluida al sortear.
- **Resultado de la muestra:** `resultado.exclusiones.lista_exclusion` con la cantidad de empresas excluidas, y `resultado.listas_exclusion` con id, nombre y cantidad de números de cada lista usada.

### L4. Pantalla

- **Paso 1:** la sección de L1 con los chips de las listas y su recuadro de resultado.
- **Resumen de criterios** (`sorteo.js`, el texto legible de la muestra y del template): «Excluye empresas con teléfonos de: *lista A* (1.234 números), *lista B* (56)».
- **Detalle de la muestra:** en el informe del sorteo, una línea «Excluidas por lista: N empresas», y el nombre de cada lista con un enlace para bajar sus números.
- Mientras se sube y procesa el archivo, se usa el aviso de espera de D56 (`conEspera`): «Leyendo la lista…».

### Criterios de aceptación

- [ ] Un Excel con `099 123 456`, `+598 99123456`, `99123456` (celda numérica) y `2 413 2543` da 2 números válidos (`+59899123456` repetido y `+59824132543`) y 1 repetido.
- [ ] Una empresa con dos teléfonos, uno de ellos en la lista, no sale sorteada y figura como no sorteable con el motivo «en lista de exclusión».
- [ ] Una empresa cuyo único número de la lista está vinculado con estado no discable también queda excluida.
- [ ] Con dos listas, se excluye la unión.
- [ ] Un template con lista, al aplicarse, deja la lista en el paso 1 y el marco da los mismos conteos.
- [ ] No se puede borrar una lista que usa una muestra o un template; el mensaje dice cuál la usa.
- [ ] «Verificar reproducibilidad» da «reproducible» en una muestra sorteada con lista.
- [ ] Una lista de 100.000 números se procesa en menos de 30 segundos, y el marco con esa lista sobre la base grande (≈193.000 empresas) no tarda más de 5 segundos extra.
- [ ] Ni la auditoría ni los registros contienen los números de la lista.

## 6. Requisitos P1

- **Reusar listas ya subidas:** además de «Subir lista», un selector «Elegir una lista existente», con nombre, fecha, quién la subió y cantidad de números.
- **Ver qué empresas excluye** una lista en el marco actual: CSV con RUT, razón social, estrato y el número que coincidió.

## 7. Consideraciones futuras (P2)

- Excluir por RUT o por código de empresa, con el mismo mecanismo de listas.
- Una lista «no llamar» global, que se aplique a todas las muestras desde Configuración.
- Listas de **inclusión** (sortear solo entre las empresas con esos números).

## 8. Documentación

- `docs/decisiones.md`: D59 con las tres decisiones de Germán.
- Manual, armado de muestras: cómo subir la lista, el formato y el motivo «en lista de exclusión».

## 9. Despliegue

```bash
cd ~/base-empresas && git checkout main && git pull
export REGION=us-central1
PROYECTO=equipos-base-empresas REGION=us-central1 ./infra/desplegar.sh api
PROYECTO=equipos-base-empresas REGION=us-central1 ./infra/desplegar.sh web
```

`api` aplica la migración (tablas `lista_exclusion` y `lista_exclusion_numero`) antes de publicar la versión. **No desplegar con un sorteo o una carga en curso.**

## 10. Costo

**Ninguno adicional.** No hay servicios nuevos. Una lista de 100.000 números ocupa unos 10 MB en Cloud SQL, dentro del disco actual. La lectura del archivo y el cruce usan el servicio `empresas-api` existente.
