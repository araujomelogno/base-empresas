# Despliegue: listas de exclusión de teléfonos en las muestras

Este documento lleva a producción las listas de exclusión en el armado de muestras, en el proyecto `equipos-base-empresas`, región **Iowa (`us-central1`)**, desde tu MacBook. La decisión está en [`docs/decisiones.md`](decisiones.md) (D59), el pedido en [`specs/SPEC_muestras_lista_exclusion_telefonos.md`](../specs/SPEC_muestras_lista_exclusion_telefonos.md) y el uso, en el manual («Excluir empresas con una lista de teléfonos», guía 35 del Word).

**Qué cambia:**

| Cambio | Detalle |
| --- | --- |
| Subir una lista en el paso 1 | «Excluir empresas con estos teléfonos»: un Excel (`.xlsx` o `.xls`) o un CSV con números. Un recuadro dice filas leídas, válidos, inválidos, repetidos, cuántos están en la base y a cuántas empresas están vinculados. Hasta 100.000 números y 10 MB |
| Exclusión | Una empresa con **cualquiera** de sus teléfonos en la lista (en cualquier estado del vínculo) queda no sorteable con el motivo «en lista de exclusión», en el marco y al sortear. Varias listas excluyen la unión |
| Muestras y templates | La lista se guarda con la muestra y con el template (`criterios.listas_exclusion`). Una muestra en borrador puede cambiar sus listas en su detalle |
| Informe del sorteo | «Excluidas por lista: N empresas», con cada lista y un enlace para bajar sus números |
| Listas existentes y borrado | «Elegir una lista existente» en el paso 1; en Templates de sorteo, una tabla para bajar los números o borrar una lista (no se puede si la usa una muestra o un template) |
| Qué empresas excluye | En el marco, «Qué empresas excluyen las listas» baja un CSV con RUT, razón social, estrato, el número que coincidió y la lista |

**Tiempo estimado:** 10 minutos. **Costo:** ninguno adicional (no hay servicios nuevos; una lista de 100.000 números ocupa unos 10 MB en Cloud SQL). **Migración:** `0024_listas_exclusion.sql` (tablas `lista_exclusion` y `lista_exclusion_numero`). `desplegar.sh api` la aplica con la imagen nueva **antes** de pasarle el tráfico; si falla, no se despliega nada. Es compatible hacia atrás: la versión anterior sigue andando con las tablas nuevas.

**Dependencia nueva:** `xlrd` (para leer `.xls`). Va en `api/requirements.txt` y se instala al construir la imagen.

## Antes de empezar

**No despliegues con un sorteo o una carga en curso.** Mirá en la aplicación que no haya nadie sorteando ni una carga confirmándose (Cargas → en proceso). El despliegue tarda unos minutos y, mientras se pasa el tráfico, una operación larga puede cortarse.

## Paso a paso

```bash
cd ~/base-empresas && git checkout main && git pull
```

```bash
PROYECTO=equipos-base-empresas REGION=us-central1 ./infra/desplegar.sh api
```

```bash
PROYECTO=equipos-base-empresas REGION=us-central1 ./infra/desplegar.sh web
```

`api` construye la imagen, aplica la migración y publica `empresas-tareas` y `empresas-api`. En la salida tiene que aparecer `aplicada 0024_listas_exclusion.sql`. Si ya está mergeado el fix de región del script, la variable es `EMPRESAS_REGION=us-central1`. Si se usa IP fija para el CDR, `api` va con `IP_FIJA=1`, como siempre. Después, recargá la aplicación con **Cmd+Shift+R**.

## Verificación

1. Armá un Excel con una columna «Teléfono» y tres o cuatro números de empresas que conozcas (por ejemplo, copiados de sus fichas), en formatos distintos (`099 123 456`, `+598 2413 2543`), más una fila con un texto cualquiera.
2. **Estudios** → un estudio → **Nueva muestra**. En el paso 1, **Subir lista (Excel o CSV)**. El recuadro tiene que decir cuántas filas leyó, cuántos números válidos y 1 inválido (con **Ver inválidos**), y cuántos están en la base y a cuántas empresas están vinculados.
3. **Ver marco disponible**: «No sorteables por motivo» incluye **en lista de exclusión** con la cantidad de empresas. **Qué empresas excluyen las listas** baja un CSV con esas empresas y el número que coincidió.
4. Si querés probar el sorteo sin dejar una muestra activa, guardá un template con la lista (**Guardar como template…**) y aplicalo en otra «Nueva muestra»: la lista vuelve al paso 1 y el marco da los mismos números. Borrá el template después.
5. **Templates de sorteo**: abajo aparece la tabla **Listas de exclusión de teléfonos** con la lista. **Borrar** funciona si no la usa ninguna muestra ni template.
6. En **Auditoría**, `lista_exclusion.crear` tiene el nombre y los conteos, sin los números.

## Si algo sale mal

| Síntoma | Causa probable | Qué hacer |
| --- | --- | --- |
| No aparece «Excluir empresas con estos teléfonos» en el paso 1 | El navegador tiene la versión anterior de la pantalla | Recargá con Cmd+Shift+R |
| «No se pudo abrir el Excel» con un `.xls` | Un `.xls` muy viejo o dañado, o un archivo de otro programa renombrado | Abrilo en Excel y guardalo como `.xlsx` o CSV |
| «0 están en la base» con números que sí existen | Se leyó otra columna (la primera, porque ninguna se llama teléfono, número, tel o celular) | Renombrá la columna de los números a «Teléfono» y volvé a subir. El recuadro dice qué columna leyó |
| La lista excluye muchas más empresas de las esperadas | La lista tiene el número de un intermediario (un estudio contable, una central) vinculado a muchas empresas | Mirá «Qué empresas excluyen las listas». Si no corresponde, sacá ese número del archivo y subilo de nuevo (crea otra lista) |
| «La lista … no se puede borrar: la usa la muestra …» | La usa una muestra (de cualquier estado) o un template | Es esperado: las listas en uso no se borran. Se puede borrar cuando ya no la usa nadie |
| La migración falla al desplegar | Un problema de conexión con Cloud SQL | No se despliega nada: la versión anterior sigue andando. Volvé a correr `desplegar.sh api` |

**Volver atrás:** redirigí el tráfico de `empresas-api` y `empresas-tareas` a la revisión anterior (ver [despliegue.md](despliegue.md), «Actualizaciones»). Las tablas nuevas quedan y la versión anterior las ignora. Una muestra **sorteada** con lista queda bien (las excluidas nunca entraron al marco congelado y «Verificar reproducibilidad» sigue dando igual); una muestra **en borrador** con lista, si se sortea con la versión anterior, se sortea **sin** la lista (la versión anterior no conoce la clave).
