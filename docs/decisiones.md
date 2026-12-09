# Registro de decisiones

Este registro explica **por qué** el sistema quedó como quedó. Cada decisión tiene contexto, la opción elegida, las alternativas que se descartaron y sus consecuencias. Las decisiones que vienen del PRD o del spec (28/10/2026) se citan como tales; el resto se tomó durante la construcción y se puede revisar.

Estado de cada decisión: **Vigente** (aplicada en el código), **Provisoria** (aplicada, pero conviene validarla en el piloto) o **Pendiente** (la decide otra persona).

## Resumen

| # | Decisión | Estado |
| --- | --- | --- |
| D01 | Cloud SQL Postgres como núcleo; Firebase solo para Auth y Hosting | Vigente (PRD) |
| D02 | API en Python (FastAPI) en Cloud Run; web en JS sin framework | Vigente (spec) |
| D03 | La web y la API comparten dominio: Hosting reescribe `/api/**` a Cloud Run | Vigente |
| D04 | Roles en Postgres, validados en el backend con el token de Firebase | Vigente |
| D05 | Historia y auditoría append-only, protegidas por triggers | Vigente |
| D06 | Deshacer = anular, no borrar | Vigente |
| D07 | Regla de supervivencia: confianza, después fecha; la sala le gana a las cargas | Vigente |
| D08 | Validación del RUT con módulo 11 y control del "001" | Provisoria |
| D09 | Normalización de teléfonos a E.164 con reglas uruguayas propias | Vigente |
| D10 | Intermediario = teléfono con ≥ N RUTs activos; el liberado guarda cuántos tenía | Vigente |
| D11 | Solo el RUT fusiona solo; los demás criterios van a revisión | Vigente (spec) |
| D12 | El preview de una carga corre el mismo código en un savepoint descartado | Vigente |
| D13 | Las cargas y las ingestas corren como tareas diferidas (Cloud Tasks) | Vigente (spec) |
| D14 | Exclusión por naturaleza y no llamar son reglas que no se pueden apagar | Vigente |
| D15 | La exclusión por naturaleza se versiona en la configuración | Vigente |
| D16 | Disponibilidad calculada por una función SQL sobre una versión de configuración | Vigente |
| D17 | Regla extra: "sin teléfono discable" (configurable) | Provisoria |
| D18 | Sorteo con orden sha256(semilla:empresa) sobre un snapshot congelado | Vigente |
| D19 | El CSV vuelve a aplicar las exclusiones al exportar | Vigente |
| D20 | Contactos en el CSV solo con permiso específico | Vigente |
| D21 | El job del CDR pasa datos crudos; la API normaliza con la configuración | Vigente (dónde corre: D33) |
| D22 | Asociación de llamadas a ítems por teléfono y ventana de campo | Vigente |
| D23 | Mapeo del .sav: estructura, prioridad de EC_RESULTADO y respaldo por RUT | Vigente |
| D24 | El estado por parte no retrocede, salvo al corregir el mapeo | Vigente |
| D25 | Límite de 30 MB por archivo | Vigente |
| D26 | Autenticación de jobs y tareas con token compartido | Vigente |
| D27 | Región Iowa (`us-central1`) para todo el sistema | Vigente (29/10/2026) |
| D28 | La fase 0 reusa los módulos del backend | Vigente |
| D29 | Catálogo de naturalezas sin exclusiones hasta cargar la hoja "excluidos" | Pendiente |
| D30 | Meses de enfriamiento por defecto: 6 | Pendiente |
| D31 | Cloud SQL arranca en `db-f1-micro`; el paso siguiente es `db-g1-small` | Vigente (29/10/2026) |
| D32 | Alta de usuarios con enlace de acceso: un solo paso, clave aleatoria y correo desde `notificaciones@` | Vigente (02/11/2026) |
| D33 | El job del CDR corre en Google Cloud, con la API; conexión en Configuración y contraseña en Secret Manager | Vigente (02/11/2026) |
| D34 | Carga v2: atributos administrables, origen del teléfono como evidencia, traducción de valores y estado «descartada» | Vigente (11/11/2026) |
| D35 | Llamada atendida: disposición ANSWERED del CDR o, si la disposición no lo dice, duración facturada > 0 | Provisoria (11/11/2026) |
| D36 | Borrado definitivo de empresas y cargas, solo administrador | Vigente (11/11/2026; ajustada por D37) |
| D37 | Borrar estudios y muestras, cancelar tareas al borrar y verificar la reproducibilidad con borrados (marco inmutable) | Vigente (11/11/2026) |
| D38 | Qué es una llamada y cómo se cuentan las llamadas a empresas (criterios del dashboard, sin filtro de campaña, filtro por empresa) | Vigente (11/11/2026) |
| D39 | Toda fila del .sav es una encuesta completa; el número usado y el adicional quedan verificados | Vigente (12/11/2026) |
| D40 | Los contactos como entidad: cargas, alta y edición manual, atributos de contacto y borrado definitivo | Vigente (12/11/2026; cambia lo dicho sobre contactos en D34) |
| D41 | Normalización y fusión de atributos (clave automática, similitud con pg_trgm, «Fusionar con…») | Vigente (12/11/2026) |
| D42 | Base provisoria: empresas sin RUT, sorteables, que pasan a la definitiva al tener RUT o al fusionarse | Vigente (12/11/2026) |
| D43 | Reglas de fusión en cascada, exactas o flexibles, con las coincidencias decididas en el preview | Vigente (12/11/2026) |
| D44 | Templates de sorteo como copias de criterios, empresas sin teléfono opcionales por muestra y todo dato de la empresa como filtro y estrato | Vigente (17/11/2026; reemplaza la habilitación por casillas de D34) |
| D45 | Proveedores del enriquecimiento (Google Places, Brave Search, Claude) y riesgo aceptado de guardar el teléfono de Places | Vigente (17/11/2026) |
| D46 | Enriquecimiento bajo demanda con estimación aprobada, tope por corrida y tope mensual duro; cascada de lo más barato a lo más caro | Vigente (17/11/2026) |
| D47 | Duplicados difusos entre empresas con RUT y grupo económico (relacionadas sin fusionar, una por grupo en el sorteo) | Vigente (17/11/2026) |
| D48 | Tablero de calidad por dimensión DMBOK con histórico diario | Vigente (17/11/2026) |
| D49 | Naturalezas jurídicas: se edita el nombre y la exclusión; el código y el borrado, solo si ninguna empresa la usa ni la usó; rutas por id | Vigente (20/11/2026) |
| D50 | Cargas por lotes: preview, confirmación, deshacer y borrado por lotes de 5.000 filas, cada uno una transacción; estado «interrumpida», reanudar, una carga pesada a la vez | Vigente (22/11/2026) |
| D51 | Crear la carga sin esperas: el archivo se parsea una vez al analizarlo (archivo_fila), los archivos grandes se leen en segundo plano, «Siguiente» responde enseguida y una clave evita cargas duplicadas | Vigente (22/11/2026) |
| D52 | Robustez de las cargas: lectura en streaming, servicio de Cloud Run aparte para las tareas (1 proceso, 2 GiB), tareas que se retoman solas (latido, reintentos, SIGTERM) y la migración antes de desplegar | Vigente (22/11/2026) |
| D53 | Lotes rápidos: cada lote se procesa por tandas de 500 filas con unas pocas consultas por tanda (precarga, decisión en memoria con la misma regla de supervivencia y escritura en bloque), planes de consulta correctos y medición por lote | Vigente (23/11/2026) |
| D54 | Identificadores de 6 a 11 dígitos aceptados como «RUT no verificado» (empresa.rut varchar(12) y rut_verificado), con interruptor en Configuración; un RUT de 12 dígitos se sigue validando | Vigente (23/11/2026) |
| D55 | Rendimiento con una base grande: disponibilidad guardada con triggers, resumen precalculado, lista de Empresas por clave con total estimado, ANALYZE al terminar cada operación grande, 15 s por consulta y 503 claros | Vigente (24/11/2026) |
| D56 | Armado de muestras: aviso de espera, Excel de tamaños, marco con total, sorteables y no sorteables por estrato, sin «Incluir empresas sin teléfono» y sorteo sistemático por CIIU con reemplazo vecino | Vigente (26/11/2026) |
| D57 | Enriquecimiento: Brave con `country=ALL`, el motivo de cada error de proveedor visible en la pantalla y un paso 5 opcional de búsqueda web con Claude que solo acepta teléfonos verificados en la página citada | Vigente (26/11/2026) |
| D58 | Descubrimiento: «Qué aporta» cada coincidencia (dato por dato, simulando la regla de supervivencia), «No guardar» por defecto si no aporta, filtro y «Omitir las que no aportan», «Qué se agregó» después de confirmar, CSV del preview y enlace al lote en la ficha | Vigente (26/11/2026) |
| D59 | Muestras: excluir empresas por una lista de teléfonos subida en Excel o CSV (si cualquiera de sus teléfonos está en la lista, la empresa entera queda no sorteable con el motivo «en lista de exclusión»); las listas son inmutables y se guardan con la muestra y con el template | Vigente (09/12/2026) |

## D01 — Cloud SQL Postgres como núcleo

**Contexto.** El dominio es relacional: el teléfono se vincula muchos a muchos con empresas, los sorteos son estratificados y la disponibilidad depende de varias tablas.

**Decisión (PRD).** Un solo esquema `empresas` en Cloud SQL for PostgreSQL 16, con migraciones numeradas (`db/empresas/0001_init.sql`…) que aplica `db/migrate.py`, igual que en paneles. Firebase se usa para autenticación y para servir la web.

**Descartado.** Firestore: no resuelve bien las consultas M:N ni los conteos por estrato, y obliga a duplicar datos.

**Consecuencias.** Hay un costo fijo mensual por la instancia (ver el documento de costos). Las migraciones en producción corren como Cloud Run job con la misma imagen de la API.

## D02 — FastAPI en Cloud Run y web sin framework

**Contexto.** El spec pide el mismo estilo que paneles: JS sin framework en Firebase Hosting y API Python en Cloud Run.

**Decisión.** API con FastAPI (validación con Pydantic, documentación automática en `/api/docs`) y `psycopg` 3 con pool de conexiones. Web en módulos ES nativos, sin paso de build: `index.html`, `css/app.css` y `js/`. La estética (tokens de color, Montserrat, sidebar oscuro, tarjetas, tablas) se tomó de la app de fichaje de Equipos.

**Consecuencias.** No hay dependencias de npm en producción. Cualquier persona que sepa HTML y JS puede mantener la web.

## D03 — Mismo dominio para la web y la API

**Decisión.** `firebase.json` reescribe `/api/**` al servicio `empresas-api` de Cloud Run. La web llama a rutas relativas (`/api/...`).

**Por qué.** Evita CORS y la configuración de dominios, y la API no queda expuesta con otro nombre a los usuarios.

**Consecuencias.** Las reescrituras de Hosting tienen un límite de tamaño de pedido (32 MB) y de tiempo (60 s): por eso los archivos se limitan a 30 MB (D25) y lo pesado corre en tareas diferidas (D13). El job del CDR y Cloud Tasks llaman directo a la URL de Cloud Run.

## D04 — Roles en Postgres, validados en el backend

**Decisión.** Firebase Auth autentica (email y clave). La API verifica el ID token con `firebase-admin` y busca el email en la tabla `usuario`, que tiene el rol (`admin`, `steward`, `jefe`, `coordinador`, `lectura`) y el permiso `exportar_contactos`. Cada endpoint de escritura declara los roles que acepta; el administrador puede todo. La web oculta lo que el rol no puede hacer, pero quien decide es la API.

**Arranque.** Los emails de la variable `ADMIN_EMAILS` quedan como administradores la primera vez que entran, para no depender de un INSERT manual. Desde D32, además, el despliegue les crea la cuenta y les manda su enlace de acceso.

**Cuentas.** Desde D32, las cuentas de Firebase las crea la API al dar de alta en la pantalla Usuarios; nadie las crea a mano en la consola. Desactivar a alguien en Usuarios también deshabilita su cuenta de Firebase.

**Modo dev.** Con `AUTH_MODE=dev` la API confía en el header `X-Dev-User`. Solo para desarrollo local y tests; el script de despliegue fija `AUTH_MODE=firebase`.

**Descartado.** Custom claims de Firebase: obligan a usar el Admin SDK para cada cambio de rol y el cambio tarda en propagarse al token.

## D05 — Historia y auditoría append-only

**Decisión.** `empresa_campo_historia`, `telefono_vinculo_historia` y `auditoria` tienen un trigger que rechaza cualquier UPDATE o DELETE. Lo exige el spec y es la base del linaje.

**Consecuencias.** Ninguna operación de la aplicación puede reescribir el pasado, ni siquiera por error. Corregir un dato es agregar una fila nueva.

## D06 — Deshacer es anular, no borrar

**Contexto.** El spec pide que una carga se pueda deshacer entera, y que una fusión se pueda revertir, pero la historia es append-only (D05).

**Decisión.**

- **Carga:** pasa a estado `deshecha`. El cálculo del valor vigente ignora las filas de historia de cargas deshechas. Se borran los vínculos de teléfono, contactos y sucursales que creó esa carga (no son tablas de historia). Las empresas que solo existían por esa carga quedan con `baja = 'anulada'`: no se borran, porque tienen historia asociada. Si una carga posterior trae ese RUT, la empresa se reactiva.
- **Fusión:** la empresa absorbida queda con `baja = 'fusionada'` y apunta a la absorbente. Lo que se movió (vínculos, contactos, sucursales, pedidos de no llamar heredados) queda listado en `empresa_fusion.movidos`, y deshacer lo devuelve. Los valores que aportó la absorbida entran como filas de historia con fuente `fusion`, que se ignoran si la fusión se deshace.

**Restricción.** Una carga solo se deshace si ninguna de sus empresas (altas o actualizadas) entró a una muestra, como pide el spec.

## D07 — Regla de supervivencia

**Decisión (spec).** Para cada campo, gana el valor de mayor confianza; a igual confianza, el más reciente. Si existe un valor confirmado por la sala (fuente `sala` o `sav`), los valores de cargas quedan fuera de la competencia aunque tengan más confianza. Un valor manual (data steward) sí puede ganarle a la sala, porque es una corrección explícita.

**Confianza.** Por defecto: manual 90, sala 80, sav 80, fusión 60, carga 50, sistema 40. Se cambian en la configuración. Cada carga puede declarar su propia confianza (por ejemplo, un padrón oficial a 70 y un directorio a 40).

**Conflictos.** Una carga cuenta como conflicto cada empresa donde llegó un valor distinto del vigente que no ganó. El preview muestra ejemplos para revisar.

## D08 — Validación del RUT

**Decisión.** 12 dígitos; registro (dígitos 1–2) entre 01 y 22; número (3–8) distinto de cero; posiciones 9–11 igual a `001`; dígito verificador con módulo 11 y pesos 4,3,2,9,8,7,6,5,4,3,2 (si da 10, es inválido). Se toleran puntos, guiones, espacios, el prefijo "UY" y el cero inicial que Excel suele comer.

**Estado: provisoria.** El control de `001` es el que aplican las librerías de validación más usadas (python-stdnum), pero conviene confirmarlo con el experimento D de la fase 0. Si aparecen RUTs legítimos que no lo cumplen, se quita esa línea de `api/app/rut.py`.

## D09 — Normalización de teléfonos

**Decisión.** Todo teléfono se guarda una sola vez, en E.164 (`+598…`). Reglas: fijos de 8 dígitos que empiezan con 2 o 4; celulares 09X (se guardan sin el 0); se aceptan los prefijos `+598`, `00598` y `598`, y el formato viejo con 0 de larga distancia (`042…`, `02…`); se quita el texto de internos ("int. 25"). Lo que tiene 5 dígitos o menos es interno; los 7 dígitos son del formato anterior a 2010 y quedan inválidos (no se adivina el prefijo). Los números que no se pueden normalizar se guardan crudos con estado inválido y nunca se exportan. El detalle con ejemplos está en `fase0/datos/reglas_normalizacion.md`.

**Por qué propio.** Las librerías genéricas (libphonenumber) no conocen los formatos viejos que traen las bases propias ni los internos del CDR, y agregan una dependencia pesada. Las reglas están cubiertas por tests.

## D10 — Intermediarios

**Decisión.** Un teléfono vinculado a «umbral» RUTs activos o más (5 por defecto) se marca `sospechoso` al terminar cada carga o ingesta, y deja de ser discable. El data steward lo **confirma** (todos sus vínculos pasan a `intermediario`) o lo **libera**. Al liberar se guarda cuántos RUTs tenía; vuelve a marcarse solo si suma RUTs nuevos, como pide el spec. La sala también puede confirmarlo con `EC_CALIDAD_TEL = 3` (estudio contable o jurídico).

**Señal adicional.** La bandeja muestra cuántos rubros distintos tienen las empresas que comparten el número: muchas empresas de rubros distintos es la firma típica de un estudio contable.

## D11 — Reglas de fusión en las cargas

**Decisión (spec).** La regla por defecto es RUT: si el RUT existe, se actualiza; si no, es alta. Las otras reglas (teléfono, razón social normalizada, dominio web) solo **detectan** coincidencias para filas cuyo RUT no existe en la base: esas filas no se dan de alta, van a la bandeja de revisión. Ahí el steward elige: alta como empresa nueva, aplicar los datos a la empresa existente o descartar.

**Por qué.** En la fase 1 toda empresa entra con RUT válido; las coincidencias por otros criterios suelen ser grupos económicos o errores de carga, y no deben fusionarse sin una persona.

## D12 — Preview exacto

**Decisión.** El preview de una carga ejecuta exactamente el mismo código que la confirmación, dentro de un savepoint que después se descarta. Los conteos (altas, actualizaciones, conflictos, rechazos, a revisión, nuevos sospechosos) son los reales.

**Descartado.** Un "simulador" separado: con el tiempo diverge de la carga real.

**Consecuencia.** Una carga grande se procesa dos veces (preview y confirmación). Es aceptable porque ambas corren en diferido.

## D13 — Tareas diferidas con Cloud Tasks

**Decisión (spec).** El preview y la confirmación de cargas, y la confirmación y el remapeo de ingestas de .sav, se crean como `tarea` en la base y se encolan en Cloud Tasks, que llama a `POST /api/tareas/{id}/ejecutar`. La web muestra el progreso con una barra (la tarea actualiza su avance en una conexión aparte). Una tarea que ya corrió no se vuelve a ejecutar aunque Cloud Tasks reintente.

**Modos.** `TASKS_MODE=cloudtasks` en producción, `background` (un hilo) en desarrollo e `inline` en los tests: siempre el mismo código.

## D14 — Reglas que no se pueden apagar

**Decisión.** La configuración permite activar o desactivar el enfriamiento, el bloqueo por muestra activa y la exclusión de empresas sin teléfono discable. La exclusión por naturaleza jurídica, la lista de no llamar, las empresas cerradas y las dadas de baja están **siempre** activas; la validación de la configuración rechaza cualquier intento de desactivarlas.

**Por qué.** El spec exige que las excluidas nunca entren a un marco ni a un CSV, con un test automático que lo verifique (`test_excluidas_nunca_en_marco_ni_csv`). Un interruptor en la configuración sería una forma de romper esa garantía.

## D15 — La exclusión por naturaleza se versiona

**Contexto.** El modelo de datos del spec pone `excluida` en el catálogo, pero R1.12 pide que el catálogo de naturalezas excluidas sea un parámetro versionado (las muestras guardan la versión con la que se sortearon).

**Decisión.** La lista de códigos excluidos vive en la configuración (`naturalezas_excluidas`). La columna `naturaleza_juridica.excluida` es un espejo que la API mantiene al guardar cada versión. Marcar o desmarcar una naturaleza desde la pantalla crea una versión nueva de la configuración.

## D16 — Disponibilidad en SQL

**Decisión.** La función `empresas.bloqueos(config)` devuelve, para cada empresa bloqueada, la regla y hasta cuándo, evaluada contra una configuración dada. La vista `v_empresa_disponible` la aplica con la configuración vigente (la usan el buscador y la ficha). El sorteo la aplica con la versión vigente al momento de sortear y guarda esa versión.

**Reglas nuevas.** Agregar una regla es agregar un `UNION ALL` en la función (migración nueva) y su clave en la validación de la configuración.

## D17 — Regla "sin teléfono discable"

**Decisión.** Además de las reglas del PRD, se agregó una que deja fuera del marco a las empresas sin ningún teléfono discable (válido, no intermediario, vínculo sin verificar o verificado, sin no llamar). Está activa por defecto y se puede apagar.

**Por qué.** Una empresa sin teléfono discable ocupa un lugar de la muestra y no genera renglones en el CSV. En la fase 2 esas empresas pasan a "requiere enriquecimiento".

**Estado: provisoria.** Si dirección prefiere sortearlas igual (por ejemplo, para medir cobertura), se apaga desde la configuración.

## D18 — Sorteo reproducible

**Contexto.** El PRD sugiere `setseed` + `ORDER BY random()` en SQL.

**Decisión.** Al sortear se congela un snapshot del marco (`marco_snapshot` y `marco_snapshot_item`: cada empresa disponible con su estrato). Dentro de cada estrato las empresas se ordenan por `sha256("semilla:empresa_id")` y se toman los primeros *n* como titulares y los siguientes *r* como reemplazos, en ese orden. La semilla se puede indicar o se genera al azar (62 bits) y se guarda con la versión de configuración.

**Por qué no `random()`.** El generador de Postgres puede cambiar entre versiones y su resultado depende del orden físico de las filas. El hash es estable en cualquier lenguaje y versión, así que cualquiera puede verificar la muestra fuera del sistema. El botón "Verificar reproducibilidad" re-ejecuta el sorteo sobre el snapshot y compara ítem por ítem (y hay un test que lo hace).

**Bloqueo.** Los sorteos se serializan con un `pg_advisory_xact_lock` para que dos muestras no tomen la misma empresa al mismo tiempo. Mientras la muestra está activa, sus empresas (titulares y reemplazos) quedan bloqueadas para otras muestras.

## D19 — El CSV vuelve a evaluar las exclusiones

**Decisión.** Al exportar, además de exigir teléfonos discables, se vuelven a aplicar las reglas de naturaleza excluida, no llamar, cerrada y baja con la configuración vigente. Un pedido de no llamar que llega con el campo en curso se respeta en el siguiente CSV. Solo salen los ítems liberados cuyo estado en la parte es pendiente o en curso.

**Formato.** Las columnas (nombre y campo) y el separador se configuran una vez para que coincidan con la importación de uContact. El link de Alchemer lleva `EC_ID_ITEM`, `EC_RUT` y `EC_TEL_USADO` (E.164 sin el +).

## D20 — Contactos personales en el CSV

**Decisión (Ley 18.331, R1.13).** La columna de contacto sugerido solo se completa si el usuario tiene el permiso `exportar_contactos`; si no, sale vacía y la pantalla lo avisa. Toda exportación queda auditada con la cantidad de renglones y si incluyó contactos. El rol `lectura` ve los contactos ocultos en la ficha.

## D21 — El job del CDR pasa datos crudos

**Decisión.** El job nocturno (4:00) lee la tabla `cdr` de MySQL en forma incremental y pasa las llamadas crudas a `cdr.procesar_lote`, la misma función que atiende `POST /api/intentos/lote` (que queda para cargas a mano). Dónde corre y cómo se configura está en D33; originalmente corría en un servidor Ubuntu y llamaba al endpoint por HTTP. Normalizar, descartar destinos internos, calcular la franja y cruzar con la base se hace en la API, con la configuración vigente.

**Por qué.** Los destinos internos, los prefijos de salida y las franjas son parámetros de la configuración (R1.12): si el job los aplicara, habría que redistribuirlo con cada cambio. Re-procesar un día no duplica intentos (idempotente por `cdr_id`). Lo que no cruza se cuenta en el lote pero no se guarda como intento.

## D22 — Asociación de llamadas a ítems

**Decisión.** Una llamada se asocia a un ítem cuando su destino es un teléfono vinculado a una empresa que es ítem de una muestra **activa** y la fecha de la llamada cae dentro de las fechas de campo del estudio. Si hay exactamente un ítem posible, se asocia; si hay más de uno (un número compartido o una empresa en dos muestras), la llamada se guarda sin ítem y va a conciliación.

## D23 — Mapeo del .sav

**Decisión.** El mapeo tiene cuatro partes: la variable de `response_id`; el identificador (variable y tipo, `id_item` o RUT); qué variable del .sav corresponde a cada dato del sistema (teléfono usado, calidad, teléfono alternativo, respondente, resultado, estado de Alchemer, RUT, encuestador, fecha); y, para las variables codificadas, qué código va a qué valor del sistema. El backend propone y el coordinador confirma; nada se aplica antes.

- `EC_RESULTADO` gana sobre el estado de Alchemer (`status`); si no hay resultado, se usa el estado.
- El código `ignorar` permite marcar explícitamente un código como sin efecto (por ejemplo, 9 = no sabe).
- Si una fila no trae `id_item` (o trae uno que no es del estudio), se intenta por RUT y, si el RUT tiene más de un ítem, por el teléfono usado. Es el respaldo que prevé el spec si falla la URL variable.
- Los valores crudos se guardan en `sav_fila.valores`: el mapeo se puede corregir después y reaplicar sin volver a subir el archivo.
- Subir dos veces el mismo .sav no duplica nada (idempotente por parte y `response_id`); las filas que no cambiaron no se reaplican.
- El mapeo confirmado queda como plantilla de la parte y se precarga en el próximo .sav; también se puede copiar la plantilla de otra parte.

## D24 — El estado por parte no retrocede

**Decisión.** Si llegan varias respuestas para el mismo ítem y parte, el estado avanza según el orden pendiente → en curso → no contactable → fuera de marco → rechazo → completa, y no retrocede. La excepción es el remapeo: cuando el coordinador corrige un mapeo, el estado se recalcula con el valor corregido aunque sea "menor".

## D25 — Límite de 30 MB por archivo

**Decisión.** Por la reescritura de Firebase Hosting (D03), los archivos que se suben desde la web no pueden pasar de 30 MB. Una base de 50.000 empresas en CSV ocupa unos 5–10 MB, así que alcanza para el uso previsto. Los archivos se guardan en un bucket privado de Cloud Storage con su hash, para linaje.

**Si hace falta más.** Subida directa al bucket con URL firmada (fase 2).

## D26 — Autenticación de jobs y tareas

**Decisión.** El export de auditoría y el alta de los administradores iniciales (`desplegar.sh invitar`) se autentican con el header `X-Job-Token`; Cloud Tasks con `X-Tarea-Token`. Los dos tokens se generan al desplegar, se guardan en Secret Manager y se comparan en tiempo constante. El job del CDR ya no usa el token: corre con la identidad de la cuenta de servicio y escribe directo en la base (D33).

**Descartado (por ahora).** Tokens OIDC de cuentas de servicio para el export de auditoría. El motivo original (un servidor Ubuntu sin identidad de Google) dejó de valer con D33; hoy todo corre en Google Cloud y se podría pasar a OIDC, pero el token rotable funciona y el cambio no aporta lo suficiente todavía.

## D27 — Región

**Contexto.** El PRD proponía `southamerica-east1` (São Paulo) por cercanía. Al revisar los costos se decidió (29/10/2026) que el sistema va **siempre en Iowa**.

**Decisión.** `us-central1` (Iowa) para Cloud SQL, Cloud Run, Cloud Tasks, Cloud Scheduler, Artifact Registry y el bucket; `firebase.json` reescribe `/api/**` al servicio de esa región. El dataset de BigQuery para auditoría queda en la multirregión `US`.

**Por qué.** Iowa es la región de precio de referencia de Google: los servicios cuestan del orden de un tercio menos que en São Paulo.

**Consecuencias.**

- Más latencia desde Montevideo (del orden de 150 ms por pedido en lugar de 40 ms). La API y la base están en la misma región, así que solo lo nota el navegador y no afecta las consultas internas. Para pantallas administrativas es imperceptible.
- Los datos personales (contactos) quedan alojados en Estados Unidos. Legal tiene que confirmar el encuadre de la transferencia internacional bajo la Ley 18.331, además de la inscripción ante la URCDP que ya estaba pendiente.
- El script de despliegue usa `REGION=us-central1` por defecto.

## D28 — La fase 0 reusa los módulos del backend

**Decisión.** Los scripts de `fase0/` importan `app.telefonos`, `app.rut`, `app.lectores` y `app.sav`. Lo que se valida con datos reales es exactamente lo que después corre en el sistema.

**Nota.** El spec toma el patrón de ingesta del repositorio de paneles (`sav.py`, ingesta diferida). Ese repositorio no estaba disponible en esta sesión de desarrollo, así que el patrón se implementó a partir de su descripción en el PRD y el spec. Conviene compararlos antes del piloto.

## D29 — Catálogo de naturalezas (pendiente)

El catálogo inicial (`db/empresas/0003_seed.sql`) trae las naturalezas jurídicas habituales en Uruguay **sin ninguna marcada como excluida**, porque la hoja "excluidos" del Excel de referencia todavía no se adjuntó. Para cargarla: `python fase0/cargar_excluidos.py <excel>` (ver `fase0/README.md`). **Decide:** dirección.

## D30 — Enfriamiento por defecto (pendiente)

La configuración inicial usa 6 meses de enfriamiento desde el último contacto efectivo; el PRD lo deja abierto. Es un parámetro: se cambia desde la pantalla de configuración sin despliegue. **Decide:** dirección.

## D31 — Cloud SQL arranca en `db-f1-micro`

**Contexto.** La propuesta original era `db-custom-1-3840` (1 vCPU dedicada, 3,75 GB), unos US$50 por mes solo en la instancia. Al revisar los costos se decidió (29/10/2026) empezar con el tamaño mínimo.

**Decisión.** La instancia se crea con `db-f1-micro` (núcleo compartido, 0,6 GB, 25 conexiones) y 10 GB de disco con autoincremento. Para respetar las 25 conexiones, la API se despliega con `DB_POOL_MAX=5` y hasta 3 instancias de Cloud Run. El script elige esos límites según el tamaño real de la instancia, así que un cambio de tamaño no requiere tocar código.

**Por qué alcanza para empezar.** El sistema tiene pocos usuarios simultáneos y lo pesado (cargas e ingestas) corre en segundo plano, con a lo sumo 2 tareas a la vez.

**Contras aceptados.** No tiene SLA de Google ni admite descuento por compromiso, y las cargas grandes y los sorteos son más lentos.

**Paso siguiente.** `db-g1-small` (1,7 GB, 50 conexiones), con `TIER=db-g1-small ./infra/desplegar.sh redimensionar`: unos minutos sin servicio y sin migrar datos. Las señales para hacerlo y el procedimiento están en `docs/cambio_a_small.md`. Cuando se haga, anotar acá la fecha.

## D32 — Alta de usuarios con enlace de acceso

**Contexto.** Para que una persona entrara había que darla de alta dos veces con el mismo email: una cuenta en la consola de Firebase y un registro con su rol en la pantalla Usuarios. Si faltaba uno, o había un error de tipeo, quedaba afuera. Las cuentas creadas a mano quedaban con el email sin verificar y la API las rechazaba. Encima, el login no mostraba el error: al fallar `/me`, la web cerraba la sesión de Firebase y el login se volvía a dibujar sin el mensaje. En el primer despliegue, el administrador inicial no pudo entrar y no vio ningún mensaje. (Spec: `specs/SPEC_alta_usuarios_enlace_acceso.md`.)

**Decisión.** Se adopta el modelo de `plataforma-informes-ec`:

- El administrador escribe email, nombre y rol en la pantalla Usuarios. La API crea la cuenta de Firebase con una clave aleatoria (`secrets.token_urlsafe`) que no se guarda, no se devuelve ni se loguea.
- La persona recibe un correo desde `notificaciones@equipos.com.uy` (SMTP de Google Workspace) con un enlace de Firebase para fijar su contraseña, que vence en una hora. «Reenviar acceso» manda uno nuevo: de bienvenida si nunca entró, de restablecimiento si ya entró.
- El correo es una comodidad, no un punto de falla. Si el SMTP falla, la cuenta queda creada y la pantalla muestra el motivo y el enlace una sola vez, para pasarlo por otro canal. El enlace no se guarda en la base, en la auditoría ni en los logs. Cada envío queda en `correo_envio` (sin el enlace), que se purga a los 90 días.
- Si el email ya tenía cuenta (creada a mano), no se crea otra ni se toca su clave: se registra en Usuarios, se marca verificada y se avisa que use «Reenviar acceso».
- Desactivar en Usuarios deshabilita la cuenta de Firebase; reactivar la habilita.
- El despliegue (`./infra/desplegar.sh todo` o `invitar`) les crea la cuenta y les manda el enlace a los administradores iniciales, con la misma lógica, a través de un endpoint protegido con el token del job que solo actúa sobre `ADMIN_EMAILS`.
- El login guarda el último error antes del `signOut` y lo vuelve a mostrar en el segundo dibujo. Los rechazos de Firebase (clave incorrecta, cuenta deshabilitada, demasiados intentos) también tienen su mensaje.

**Diferencia con `plataforma-informes-ec`.** Las cuentas se crean con `email_verified=True`. Nadie conoce la clave aleatoria, así que la única forma de entrar es el enlace que llega a ese buzón: eso prueba que la persona es dueña del email. Hace falta porque la API de la Base de Empresas exige email verificado.

**Seguridad.**

- La cuenta de servicio de la API suma el rol `roles/firebaseauth.admin` (crear, deshabilitar y generar enlaces).
- La contraseña SMTP es una contraseña de aplicación **exclusiva de este proyecto** (`empresas-smtp-password`), revocable sin afectar a `paneles` ni a `plataforma-informes-ec`, y nunca aparece en mensajes de error.

**Descartado.**

- **Ingreso con Google u otros proveedores:** fuera del alcance del spec; se mantiene email y contraseña, como en `paneles` y `plataforma-informes-ec`.
- **Seguir creando las cuentas en la consola de Firebase:** es justamente el doble paso que fallaba, y deja cuentas sin verificar.
- **Invitaciones propias que duren días:** exigen tokens propios y su gestión. El enlace de Firebase (una hora) más «Reenviar acceso» alcanza para pocos usuarios internos.
- **Un proveedor transaccional** (SendGrid, Mailgun): el volumen no lo justifica y la cuenta de Workspace ya se paga.

**Desarrollo local.** Con `AUTH_MODE=dev` las cuentas se simulan en memoria y, si no hay `SMTP_PASSWORD`, el correo "falla" con un motivo claro y la pantalla muestra el enlace de prueba. Los tests simulan Firebase y el SMTP.

**Pendiente (P1 del spec).**

- «¿Olvidaste tu contraseña?» con el correo de `notificaciones@` (hoy sale del remitente de Firebase).
- Plantillas editables desde Configuración.
- Último ingreso guardado en `usuario`.

## D33 — El job del CDR corre en Google Cloud

**Contexto.** El diseño original (D21) suponía que la base MySQL del CDR de uContact solo era accesible desde la red de Equipos. Por eso el job era un script aparte (`jobs/cdr/`) para correr en el servidor Ubuntu del dashboard o en una Mac de la oficina, con systemd o launchd, la conexión en un archivo `cdr_job.env` y el estado en un `estado.json` local. **El supuesto era incorrecto:** la base es accesible desde internet. Con eso, el job dependía de una máquina prendida, la conexión solo se podía cambiar entrando a esa máquina y nadie veía desde la aplicación si había corrido. (Spec: `specs/SPEC_job_cdr_en_cloud.md`.)

**Decisión.**

- **El job vive con la API:** `api/app/jobs/cdr_job.py`, desplegado como Cloud Run job `empresas-cdr` con la misma imagen (como `empresas-migrar`) y ejecutado por Cloud Scheduler a las 4:00 de Montevideo. Llama a `cdr.procesar_lote` en el mismo proceso, sin HTTP: una sola copia de la lógica, se actualiza con `desplegar.sh api` y usa la misma configuración y los mismos tests.
- **Estado y corridas en Postgres** (`cdr_estado`, `cdr_corrida`): Cloud Run no tiene disco. Cada lote y el avance del estado van en la misma transacción, así que el estado solo avanza si el lote se guardó y nunca retrocede; un reproceso no lo toca. Un lock de Postgres impide dos corridas a la vez.
- **Conexión en Configuración → CDR:** host, puerto, base, usuario, tabla o consulta, TLS y zona horaria son un bloque más de la configuración, versionado y auditado como el resto. «Probar conexión» clasifica el error (host, puerto, credenciales, base, tabla, permisos, TLS, columnas) para que se pueda resolver sin mirar logs.
- **La contraseña va a Secret Manager (`empresas-cdr-mysql-password`), no a `Parametros`:** la configuración se guarda en la base, se versiona, se muestra en pantalla y se audita, así que una contraseña ahí quedaría copiada en cada versión, en la auditoría y en el export a BigQuery. En Secret Manager solo la leen la API y el job, y el permiso de la cuenta de servicio es sobre ese secreto, no sobre todos. La pantalla nunca la devuelve; solo dice si está configurada, cuándo y por quién. Al cambiarla se deshabilitan las versiones anteriores. Tampoco aparece en errores ni logs (se reemplaza por `***`).
- **«Correr ahora» y «Reprocesar desde…»** ejecutan el Cloud Run job con argumentos propios (`run_job` con overrides), y la pantalla sigue la corrida.
- **IP fija opcional** (`IP_FIJA=1`: VPC, Cloud NAT e IP estática) solo si el servidor MySQL filtra por IP de origen.

**Descartado.**

- **Mantener el job en un servidor o una Mac:** depende de que la máquina esté prendida, queda fuera del monitoreo de Google Cloud y la conexión no se puede cambiar desde la aplicación.
- **Un servicio aparte para el job:** duplicaría la lógica de cruce y la configuración, y habría que desplegarlo por separado.
- **Contraseña en `Parametros` o en una variable de entorno fija:** la primera la expone (ver arriba); la segunda obliga a redesplegar para cambiarla.
- **Validar el certificado TLS del MySQL:** el servidor usa un certificado propio; se cifra sin validar la CA. Con «requerido», el job se niega a seguir si la conexión no quedó cifrada.

**Consecuencias.** El job escribe directo en la base, así que deja de usar `JOB_TOKEN` (D26). La migración 0005 agrega `cdr_estado`, `cdr_corrida` y la columna `cdr_lote.corrida_id`. La carpeta `jobs/cdr/` se elimina; sus tests pasan a `api/tests/test_cdr_job.py`. La fase 0 puede seguir corriendo en una laptop.

## D34 — Carga v2: atributos administrables y origen del teléfono

**Contexto.** En la primera prueba en producción la carga resultó difícil de usar y dejaba afuera información de negocio: los campos cargables estaban fijos en el código, el mapeo mostraba 21 campos juntos (incluidos contactos, que las bases no traen), no se guardaba de dónde salió cada teléfono y el estado de la carga no explicaba nada. (Spec: `specs/SPEC_carga_v2_atributos_y_origen_telefono.md`.)

**Decisión.**

- **Núcleo fijo, atributos administrables.** RUT, razón social, fantasía, naturaleza, CIIU, tamaño, departamento, localidad, dirección, web y estado siguen en el código: de ellos dependen la disponibilidad, los estratos, la fusión y las exclusiones. Todo lo demás es un **atributo** (`atributo`: clave inmutable, tipo texto/número/fecha/lista, sinónimos, filtro, estrato, activo) que crea un administrador. **Cambiado por D44 (17/11/2026):** «filtro» y «estrato» ya no restringen; todo atributo de empresa activo sirve como filtro y estrato del sorteo.
- **Mismo linaje para los atributos.** La historia va a `empresa_campo_historia` con `campo = 'atributo.<clave>'` y la misma regla de supervivencia (D07). `empresa_atributo` guarda el ganador **tipado** (texto, número o fecha) para filtrar y estratificar en SQL. Un número o una fecha que no se puede interpretar no rechaza la fila: queda como crudo, se cuenta como inválido y no entra a los filtros.
- **El origen del teléfono es evidencia del vínculo**, no un atributo del teléfono: `telefono_vinculo_origen` (vínculo, origen, carga, fecha), único por vínculo y origen. Un número que llega de dos orígenes queda con los dos; un teléfono cuenta en cada origen y los totales lo cuentan una vez. El catálogo `origen_telefono` tiene prioridad (el orden del CSV) y tres orígenes de sistema: **Sala** (`EC_TEL_ALT`), **Manual** (ficha) y **Sin dato** (vínculos anteriores al cambio, que la migración deja así).
- **Origen por columna o fijo, con origen por defecto obligatorio.** El mapeo guarda `origenes_telefono` ({columna de teléfono: {columna} | {fijo}}) y `origen_defecto`; `telefonos` sigue siendo la lista de columnas, así las plantillas viejas siguen abriendo.
- **Traducción de valores confirmada, nunca automática.** Los valores de origen y de atributos de lista que no coinciden exactamente con el catálogo se listan con su cantidad de filas; se sugiere sin mayúsculas, tildes ni espacios, pero la API rechaza la carga mientras quede alguno sin traducir. Es el criterio de la ingesta del .sav (D23). La traducción queda en la plantilla del tipo de fuente.
- ~~**Sin contactos en las cargas.** Se generan en el campo (`EC_RESP_*` del .sav). Una plantilla vieja con campos de contacto se abre y esos campos se ignoran con un aviso.~~ **Cambiado por D40 (D-d, 12/11/2026):** los contactos pueden venir en una carga (bloque «Contacto», uno por fila) y las plantillas viejas con campos de contacto pasan a usarlos.
- **«Descartada» ≠ «deshecha».** Descartar una carga en preview o en error la deja `descartada`; `deshecha` queda solo para una carga confirmada que se anuló. La migración 0006 pasa a `descartada` las deshechas que nunca se confirmaron. Deshacer también borra el origen que la carga sumó a vínculos que ya existían.
- **Sorteo y CSV.** Los filtros por atributo y por origen quedan en `muestra.criterios` y entran al snapshot (D18), así la muestra se reproduce con su semilla. El filtro de origen es una regla más del cuadro de exclusiones (`filtro_origen`). La exportación guarda en `muestra.exportacion` los orígenes elegidos y el orden (por prioridad de origen y después verificados, por defecto), y suma la columna `origen_telefono`.
- **Fusiones.** El vínculo que sobrevive hereda los orígenes del que se borra; deshacer la fusión los devuelve.

**Descartado.**

- **Volver administrables los campos del núcleo:** se podría romper el sorteo y las reglas de disponibilidad.
- **Columnas dinámicas en `empresa`** (una por atributo): exigen DDL desde la aplicación y migraciones por cada atributo.
- **Aplicar las traducciones sugeridas solas:** «GUIA TEL.» puede no ser la guía; un error de traducción contamina el análisis por origen sin que nadie lo note.
- **Recalcular el origen de los teléfonos viejos:** no hay de dónde sacarlo; quedan con «Sin dato».

**Consecuencias.** Migración `0006_carga_v2.sql` (compatible hacia atrás). Sin costo de infraestructura: son tablas y pantallas sobre la misma base y la misma API.

## D35 — Llamada atendida (contactabilidad por origen)

**Contexto.** La tarjeta de rendimiento por origen (C9) necesita saber si una llamada fue atendida. El spec lo dejó como pregunta abierta para coordinación de campo: disposición del CDR (`ANSWERED`) o `userfield`.

**Decisión provisoria.** Una llamada está atendida si la disposición del CDR empieza con `ANSWER` o, cuando la disposición no es una de las de Asterisk (por ejemplo, porque vino del `userfield` del marcador), si la duración facturada (`billsec`) es mayor a 0. BUSY, NO ANSWER, FAILED, CONGESTION y CANCEL nunca cuentan como atendidas aunque tengan duración. Está en un solo lugar (`ATENDIDA` en `api/app/actividad.py`) y la pantalla la explica.

**Pendiente.** Que coordinación de campo la confirme con un estudio real.

## D36 — Borrado definitivo de empresas y cargas

**Contexto.** Deshacer una carga anula y conserva la historia, y no se puede si alguna empresa ya entró a una muestra. Hacía falta poder limpiar pruebas y atender pedidos de supresión (Ley 18.331).

**Decisión.** Solo el administrador puede **Borrar empresa** (ficha) y **Borrar carga** (detalle de la carga), en cualquier estado (desde D37 también mientras se procesa: la tarea se cancela). Es definitivo y arrastra todo: historia, teléfonos vinculados (el teléfono se borra si no le queda otra empresa ni rastro), contactos, sucursales, atributos, empresas fusionadas dentro de la que se borra, su lugar en las muestras, e intentos del CDR y filas del .sav de esos ítems. **El marco congelado de los sorteos no se toca** (ajuste de D37): los ítems que se van se copian a `muestra_item_borrado`. Borrar una carga borra las empresas que solo venían de ella y recalcula las demás sin lo que aportó; elimina también su archivo. Se confirma escribiendo el RUT o «BORRAR». Queda un registro en Auditoría (`empresa.borrar`, `carga.borrar`) con los conteos.

**Cómo convive con el append-only.** La migración `0007_borrado_definitivo.sql` deja borrar filas de las historias solo dentro de una transacción marcada con `SET LOCAL empresas.purga = 'on'`, que usa únicamente `api/app/borrado.py`. La auditoría no tiene excepción.

**Consecuencias.** Las muestras que tenían esas empresas pierden esos ítems y sus conteos bajan. La verificación de reproducibilidad los sigue contando (D37); solo las muestras dañadas con la primera versión de este borrado, que sí borraba filas del marco congelado, quedan «no verificables». Los «no llamar» por número se conservan (y con ellos el teléfono). Sin costo de infraestructura.

## D37 — Borrado de estudios y muestras, cancelación de tareas y verificación con borrados

**Contexto.** No se podían borrar estudios ni muestras: las pruebas de sorteo quedaban para siempre y una muestra activa seguía bloqueando a sus empresas. Las cargas trabadas («analizando» o «en proceso» porque Cloud Tasks no ejecutó la tarea o porque se reinició la instancia) no se podían borrar. Y después de borrar empresas, «Verificar reproducibilidad» daba una falsa alarma porque el borrado quitaba filas del marco congelado. (Spec: `specs/SPEC_borrado_estudios_muestras_y_cargas_en_curso.md`; decisiones de Germán Araújo del 11/11/2026.)

**Decisión.**

- **Borrar muestra y borrar estudio, solo administrador**, con confirmación escrita (BORRAR para la muestra, el nombre para el estudio), como tareas (`muestra.borrar`, `estudio.borrar`) y con registro en Auditoría (`muestra.borrar`, `estudio.borrar`) con los conteos. Antes de confirmar, el modal muestra lo que se va a borrar (`GET …/borrado`).
- **Qué se borra:** la muestra, sus ítems y estados por parte, sus intentos del CDR, sus filas del .sav, la conciliación que apunta a ellos y su marco congelado (si ninguna otra muestra lo usa). Un estudio borra además sus partes, sus ingestas .sav (con las filas que no se asociaron) y los archivos .sav que nadie más usa. Los intentos del CDR sin ítem no se tocan.
- **Lo que el campo dejó en la base se conserva:** empresas, historia (incluida la de la sala), vínculos y su estado, contactos, teléfonos y último contacto efectivo. Una empresa que tuvo un contacto efectivo sigue en enfriamiento. La ficha marca «ingesta borrada» cuando el linaje apunta a una ingesta que ya no existe; el estudio y la parte siguen en el detalle de la historia.
- **Cancelación de tareas.** La tarea admite el estado `cancelada`. Borrar una carga cancela su preview o su confirmación; borrar un estudio, sus ingestas .sav en curso. La marca se hace con autocommit; una tarea cancelada no arranca, y una que está corriendo lo detecta al informar progreso y **revierte toda su transacción**: no aplica nada y no deja la carga ni la ingesta en «error». El borrado espera a que la tarea suelte los locks, con `lock_timeout` de 2 minutos; si se agota, falla con un mensaje claro y se reintenta. Una tarea huérfana (figura corriendo pero su proceso murió) no tiene locks: el borrado sigue de inmediato. Las tareas canceladas quedan como registro.
- **El marco congelado es inmutable.** Borrar una empresa ya no toca `marco_snapshot_item` (la migración quita su FK a `empresa`: el `empresa_id` queda como número, que sin la fila borrada no identifica a nadie). Los ítems que se van se copian a `muestra_item_borrado` con la acción y el registro de Auditoría. «Verificar reproducibilidad» re-sortea sobre el marco completo y compara contra los ítems que quedan más los borrados: **reproducible**, **reproducible con N empresas borradas después del sorteo**, **no coincide** (una alteración real) o **no verificable** (el marco perdió filas con la versión anterior del borrado).
- **Detalle de carga e ingesta:** una tarea que figura corriendo hace más de 30 minutos (más que el plazo de Cloud Tasks) se muestra como «trabada».

**Descartado.**

- **Revertir lo aprendido por el campo** al borrar una muestra: borraría información verdadera sobre las empresas (un número que no corresponde sigue sin corresponder).
- **Esperar a que termine la tarea antes de borrar** (lo que hacía D36): una tarea trabada no termina nunca.
- **Volver a sortear para «arreglar» la verificación:** ocultaría una alteración real; el marco inmutable más los ítems borrados permiten distinguirlas.
- **Borrar una parte suelta:** queda para más adelante (P2).

**Consecuencias.** Migración `0008_borrado_estudios_muestras.sql`. Sin costo de infraestructura.

## D38 — Qué es una llamada y cómo se cuentan las llamadas a empresas

**Contexto.** En Actividad, la columna «Llamadas» de las corridas del job del CDR mostraba las filas leídas del CDR (con tramos repetidos, internos y filas releídas), y «Nuevos» no decía qué eran. «Rendimiento por origen» no mostraba llamadas a empresas que no estaban en una muestra cuando se filtraba por estudio o muestra, porque el filtro era por ítem. Y no había forma de ver a qué empresas se llamó. (Spec: `specs/SPEC_conteo_llamadas_cdr_y_rendimiento_por_origen.md`, versión 2; decisiones de Germán Araújo del 11/11/2026.)

**Decisión.**

- **Una llamada** es lo que cuenta el dashboard de productividad CATI: **una por `uniqueid`** (los tramos cuentan una vez), con **destino externo** (no interno según `destinos_internos`), sin volver a contar las filas del segundo ya procesado en la corrida anterior. **No se filtra por campaña.**
- **Conteos de cada corrida** (`cdr_corrida.conteos`, `conteo_version = 2`): `llamadas`; `llamadas_a_empresas` (las que cruzan con un teléfono de la base, **nuevas más ya registradas**, así un reproceso repite el número en lugar de mostrar 0); `telefonos_marcados` y `empresas_llamadas` distintos; y el embudo `asociadas_a_muestra` + `en_conciliacion` + `sin_muestra` = `llamadas_a_empresas`. Las corridas anteriores muestran «—»: un reproceso con «Correr ahora» y fechas las recalcula.
- **`cdr_corrida_intento`** (migración 0009) guarda las llamadas a empresas de cada corrida, nuevas o ya registradas. Con eso salen los distintos y el embudo, y «Exportar empresas» de una corrida da exactamente sus empresas aunque los intentos se hayan guardado antes (su `lote_id` es el de la primera vez). Para las corridas anteriores se usa el `lote_id` de sus lotes, como pedía el spec.
- **Rendimiento por origen no depende de las muestras.** Sin filtros cuenta todas las llamadas a empresas del período. Con un estudio o una muestra, Actividad filtra **por empresa** (las llamadas a empresas que pertenecen a alguna de sus muestras), no por ítem: cuenta también la llamada hecha antes del campo o la que quedó en Conciliación. Aplica al tablero y a la tarjeta, así coinciden. La fila **Total** sale de todas las llamadas filtradas (cada teléfono y empresa una vez), y si alguna llamada a una empresa ya no tiene vínculo vigente aparece la fila «Sin vínculo vigente».
- **Lista de empresas llamadas** (`GET /api/actividad/empresas-llamadas`, también en CSV): una fila por empresa, con sus teléfonos llamados y su origen, llamadas, atendidas (D35), primera y última llamada, encuestadores, y estudio, muestra y estado del ítem. Se abre desde una corrida, desde cada número de la tarjeta y desde Actividad con los filtros vigentes. La ven y exportan administrador, coordinador y jefe; cada exportación queda en Auditoría (`actividad.exportar_empresas`). No incluye contactos (nombres de personas). Una llamada a un número compartido por varias empresas aparece en la fila de cada una; el total de llamadas arriba de la lista la cuenta una vez.

**Descartado.**

- **Filtrar por campaña:** las llamadas del marcador manual no tienen campaña y son parte del trabajo de campo.
- **Seguir filtrando por ítem:** escondía llamadas reales a empresas de la muestra (antes del campo, en Conciliación).
- **Guardar todas las llamadas del CDR, también las que no cruzan:** no se guardan (no son de empresas de la base); por eso las llamadas por encuestador del tablero siguen contando solo las llamadas a empresas (P1.1 queda para cuando se decida guardarlas).

**Consecuencias.** Migración `0009_conteo_llamadas.sql` (tabla e índices). El conteo nuevo vive en el job: hay que desplegar `api` y `cdr`. Sin costo de infraestructura.

## D39 — Toda fila del .sav es una encuesta completa

**Contexto.** En la primera ingesta real el .sav no traía `EC_RESULTADO` ni el `status` de Alchemer mapeados: las filas quedaron sin resultado, no contaron como encuestas, no marcaron el ítem ni actualizaron el último contacto efectivo. Además el número con el que se habló (`EC_TEL_USADO`) y el adicional (`EC_TEL_ALT`) entraban «sin verificar», y una fila sin aplicar no decía por qué. (Spec: `specs/SPEC_mejoras_sav_contactos_atributos_identidad.md`, decisiones D-a y D-b de Germán Araújo, 12/11/2026.)

**Decisión.**

- **Toda fila del .sav con response_id es una encuesta completa** (Alchemer exporta solo las completas). El mapeo ya no pide «resultado» ni «estado de Alchemer»: los mapeos y plantillas viejos que los tienen se limpian al usarlos. Si la fila está asociada a un ítem, el ítem queda «completa» en la parte (el estado más avanzado, no retrocede), y la empresa actualiza su último contacto efectivo con la fecha de la fila, haya o no `contacto_efectivo` en la configuración.
- **«Encuestas completas» cuenta las filas del .sav, asociadas o no** (tablero de Actividad, por encuestador con `EC_ENCUESTADOR` o «(sin encuestador)», detalle del estudio por parte y detalle de la ingesta). Los filtros de estudio toman las filas de las partes de ese estudio sin depender del ítem; con una muestra cuentan las filas asociadas a sus ítems; el período usa la fecha de la fila. La fila guarda fecha y encuestador (`sav_fila.fecha`, `sav_fila.encuestador`) para contarlas sin releer el archivo.
- **Teléfonos de la sala:** `EC_TEL_USADO` y `EC_TEL_ALT` se crean si no existen, se vinculan con origen «sala» y quedan **verificados**, con historia del vínculo y el linaje de la fila. Se normalizan con los prefijos de salida de la configuración. **Q1: una calidad negativa explícita gana** («no corresponde», «intermediario», «inexistente» para el número usado): ese número no se verifica. Un intermediario confirmado por el data steward no se verifica (decisión humana).
- **Motivo por fila** (`sav_fila.avisos`): «fila sin ítem asociado: en Conciliación», «EC_TEL_USADO no normalizable» (con el valor), «EC_TEL_USADO vacío», «EC_TEL_ALT vacío». El detalle de la ingesta los lista con conteos y filas de ejemplo. Al conciliar, la fila se aplica completa (teléfonos y contacto incluidos) y sale el aviso de «sin ítem».
- **Contacto–teléfono** (`contacto_telefono`): el contacto queda relacionado con el número por el que se habló («se habló el …», con estudio y parte) y con `EC_TEL_ALT` («número del contacto»). Reemplaza `telefono_vinculo.contacto_id`, que admitía un contacto por número (se migró). Volver a ingerir no suma «veces».
- **Línea de tiempo** con historia de contactos (`contacto_historia`, append-only con la misma excepción de purga que la historia de empresa) y lo que trajo cada ingesta agrupado en una línea desplegable («Ingesta .sav #12 (Estudio, Parte): 1 contacto nuevo, 1 teléfono verificado, ítem completo»).
- **Migración de lo ya ingerido:** «Corregir mapeo → Reaplicar» (`sav.remapear`) aplica la regla nueva a cada ingesta existente.

**Descartado.** Seguir buscando el resultado en una variable (Alchemer no exporta parciales); verificar igual un número que la sala marcó como que no corresponde (Q1).

**Consecuencias.** Migración `0010_sav_contactos.sql`. Hay que reaplicar las ingestas existentes después de desplegar (guía `docs/despliegue_mejoras_sav_contactos.md`).

## D40 — Los contactos como entidad

**Contexto.** Los contactos solo los creaba el .sav: no se podían cargar, agregar, editar ni borrar, ni tenían atributos. D34 había decidido que las bases no traen contactos; en la práctica sí los traen (D-d).

**Decisión.**

- **Alta, edición y borrado manual** en la pestaña Contactos de la ficha, para administrador y data steward (coordinador y lectura reciben 403). Campos: nombre (obligatorio), cargo, área, email (validado), sucursal, teléfonos (de la empresa o uno nuevo, que se vincula como manual) y atributos de contacto. Cada campo que cambia queda en `contacto_historia` con fuente manual y el usuario. Si el nombre normalizado coincide con otro contacto de la empresa, se avisa y se ofrece editar el existente.
- **Borrado definitivo** (dato personal, Ley 18.331): el contacto, su historia (purga), sus teléfonos de contacto, sus atributos y su «no llamar». En Auditoría queda `contacto.borrar` con el RUT de la empresa y el id del contacto, **sin el nombre**.
- **Contactos en la carga** (bloque «Contacto» del mapeo): un contacto por fila; se identifica dentro de la empresa por nombre normalizado o email; si existe, se completan solo los campos vacíos; su teléfono se vincula con el origen de la fila y queda como «número del contacto». Sin nombre, la fila se ignora con aviso. Deshacer o borrar la carga quita los contactos que trajo. Con un contacto en el archivo, una columna «Email» genérica se propone como email del contacto.
- **Atributos de contacto:** el catálogo tiene ámbito (`empresa` | `contacto`) y dos pestañas. Los valores van en `contacto_atributo` con historia. Se cargan desde la carga, desde el .sav (cualquier variable, con traducción de valores para las listas) y desde la ficha. No filtran ni estratifican el sorteo (P2). El ámbito no cambia después.
- El rol de lectura sigue viendo «(dato personal oculto)», también en la línea de tiempo.

**Descartado.** Deduplicar contactos entre empresas (fuera de alcance); varios contactos por fila de carga (P1).

**Consecuencias.** Tablas `contacto_historia`, `contacto_telefono`, `contacto_atributo` (migración 0010).

## D41 — Normalización y fusión de atributos

**Contexto.** La clave de un atributo se escribía a mano, nada detectaba que «Cant. empleados» y «Cantidad de empleados» eran el mismo atributo y los valores de lista distinguían mayúsculas.

**Decisión.**

- **Solo nombre y tipo son obligatorios.** Una lista puede quedar sin opciones (se completan en la carga). **La clave se genera sola** del nombre (minúsculas, sin tildes, guiones bajos, hasta 40 caracteres; `_2`, `_3` si existe) y no cambia si cambia el nombre. La API sigue aceptando una clave explícita; la web nunca la pide.
- **Atributos parecidos** con `pg_trgm` (extensión incluida en Cloud SQL): al mapear una carga, cada columna que no se reconoce se compara con nombres, claves y sinónimos (sin mayúsculas, tildes, puntuación ni palabras vacías como «de», «la», «cant.»), con umbral configurable (`umbral_similitud_atributos`, 0,6). Se ofrece «Usar ese atributo»: el nombre de la columna queda como sinónimo y la próxima base se mapea sola. Al crear un atributo parecido a otro se avisa.
- **Valores de lista** sin distinguir mayúsculas, tildes ni espacios («SI», «si» y «Sí » son «Sí», sin pedir traducción); los parecidos («Exportadora» / «Exportador») se sugieren en la traducción, nunca se aplican solos. **Texto:** se recortan espacios y se puede normalizar a mayúscula inicial o MAYÚSCULAS por atributo.
- **«Fusionar con…»** (solo administrador): A dentro de B, mismo ámbito, mismo tipo o B de texto. Los valores de A pasan a B como historia nueva (fuente `fusion`, `detalle.fusionado_de`) y se recalcula el vigente; nombres y sinónimos de A pasan a B; las opciones se unifican; A queda inactivo con la nota «fusionado en B» y nunca vuelve a tener valor vigente propio; las plantillas que usaban A se mapean a B. Bloqueado si A filtra o estratifica una muestra activa (se dice cuál). Auditoría `atributo.fusionar`.
- El atributo de sistema `id_informado` (D42) no se edita, borra ni fusiona.

**Consecuencias.** `CREATE EXTENSION pg_trgm` en la migración 0010 (lo crea el dueño de la base; ver la guía si Cloud SQL lo rechaza). Sin costo adicional.

## D42 — Base provisoria: empresas sin RUT

**Contexto.** Una base sin RUT (un directorio, un relevamiento web) se rechazaba entera aunque fueran empresas reales, y una fila con otro identificador se perdía (D-c).

**Decisión.**

- **Dos bases en la misma tabla** (`empresa.base`: `definitiva` | `provisoria`), para no duplicar teléfonos, contactos, muestras, CDR ni .sav. `rut` admite NULL **solo** en la provisoria (CHECK). Cada provisoria tiene un **código `P-` + id** (columna generada `codigo`, que en la definitiva es el RUT): sirve en la URL de la ficha, el buscador, la exportación y el .sav.
- **Cargas:** destino «Base definitiva» (como siempre) o «Base provisoria» (RUT opcional). En la provisoria, una fila con RUT válido va a la definitiva (opción activada por defecto). En la definitiva, la opción «Enviar las filas sin RUT válido a la provisoria» (desactivada por defecto) evita rechazarlas. Un identificador que no es RUT válido queda en el atributo de sistema `id_informado`. Las reglas comparan contra las dos bases. El destino queda en la carga y en la plantilla.
- **Pantalla «Base provisoria»** (data steward y administrador): código, razón social, teléfonos, carga, muestras, candidatas en la definitiva (teléfono, razón social y dirección parecidas, dominio, y el RUT que propuso el .sav), «Agregar RUT», «Fusionar con…», «Es otra empresa» y completar RUT por archivo `codigo_provisorio;rut` con preview. Inicio cuenta la provisoria aparte; «Empresas» sigue contando solo la definitiva.
- **Pasar a la definitiva:** «Agregar RUT» con un RUT válido nuevo (`empresa.promover`, con historia del campo `rut`); si el RUT existe, se ofrece fusionar la provisoria dentro de esa empresa (fusión existente, reversible). Los ítems de muestra y las llamadas de la absorbida se ven desde la absorbente.
- **Uso:** filtro «Base» en el buscador (definitiva por defecto); **Q2: «Incluir la base provisoria» viene desmarcado** en el sorteo (no cambia el marco de los estudios en curso; solo se guarda si se marca); las provisorias pasan por las mismas reglas de disponibilidad. La exportación agrega `EC_ID_EMPRESA` (código) y deja `EC_RUT` vacío; el .sav se asocia por `EC_ID_ITEM`. Un `EC_RUT` válido para una provisoria queda propuesto, no se aplica solo.

**Descartado.** Una tabla aparte para la provisoria (duplicaba todo el modelo); enriquecer el RUT automáticamente (P2).

**Consecuencias.** Migración `0011_base_provisoria.sql`. Las consultas que mostraban o enlazaban por RUT usan el código.

## D43 — Reglas de fusión en cascada

**Contexto.** La carga admitía una sola regla de fusión (`carga.regla_fusion`); hace falta una cascada (RUT, nombre, dirección…) y decidir los casos dudosos.

**Decisión.**

- **Lista ordenada de reglas por carga** (y en la plantilla): criterio (`rut`, `razon_social`, `telefono`, `dominio_web`, `direccion` con departamento, `email` de contacto) y tipo **exacta** (después de normalizar: tildes, mayúsculas, puntuación, sufijos societarios) o **flexible** (similitud `pg_trgm` ≥ umbral por regla, 0,85 por defecto). El RUT va siempre primero. Las cargas existentes se migran como lista de una regla.
- **Por fila:** gana la primera regla con resultado. Exacta con una candidata: se fusiona sola. Exacta con varias, flexible, o una coincidencia que uniría dos RUT válidos distintos: **se consulta**. Ninguna: alta (en la definitiva con RUT; en la provisoria sin RUT si el destino o la opción lo permiten; si no, rechazo).
- **«Coincidencias a decidir»** en el preview: la fila y su candidata lado a lado, regla y similitud; por fila «Fusionar», «Es otra empresa» o «Decidir después»; acciones masivas (≥ 95 %, ninguna). La confirmación usa esas decisiones, que quedan en la carga (`carga.decisiones`) y en Auditoría; lo que queda en «Decidir después» va a Revisión de fusiones con criterio y similitud.
- **Deshacer la carga** revierte lo que se fusionó en ella (sus datos) y las provisorias que pasó a la definitiva (`carga_promocion`).

**Descartado.** Fusionar sola una coincidencia flexible; unir dos RUT válidos distintos sin consultar.

**Consecuencias.** Columnas `carga.reglas`, `carga.opciones`, `carga.decisiones`, `revision_fusion.similitud`; índices de trigramas sobre razón social y dirección. La API anterior (`regla_fusion`) sigue funcionando.

## D44 — Templates de sorteo, empresas sin teléfono por muestra y filtros y estratos con todos los datos

**Contexto.** Cada muestra se armaba desde cero aunque se repitiera en cada ola; las empresas sin teléfono solo podían entrar al sorteo apagando la regla para todo el sistema; y solo los atributos marcados con las casillas «filtro» y «estrato» (y de lista, para estratos) servían en el sorteo. Además, los nombres de los formatos del CSV («uContact», «Planilla de la muestra») no decían qué generaban. (Spec: `specs/SPEC_templates_sorteo_sin_telefono_formatos_csv.md`, versión 3; decisiones de Germán Araújo del 17/11/2026.)

**Decisión.**

1. **Los templates son copias de criterios, no referencias vivas.** Un template (`muestra_template`) guarda los pasos 1 a 3 del asistente: filtros (de campo, por atributo, orígenes, base provisoria y empresas sin teléfono), estratos (con sus tramos y agrupamientos) y tamaños por estrato (con los descartados). No guarda la semilla, el estudio, el nombre ni las opciones de exportación. La muestra guarda su propia copia de los criterios y su `template_id`: **editar el template después no cambia las muestras ya creadas ni sorteadas**, y Verificar reproducibilidad no se ve afectado. Al aplicar un template los criterios se revalidan con las reglas actuales: lo que ya no existe (un atributo inactivo, un origen borrado) se saca con aviso, sin bloquear. El paso 3 marca los estratos del template sin empresas en el marco y los nuevos del marco. Un template se borra solo si nunca se usó; si no, se desactiva. Los ven y usan jefe y administrador. Auditoría: `muestra_template.crear`, `.editar`, `.borrar` y `muestra.crear` con `template_id`.
2. **Las empresas sin teléfono son opcionales por muestra.** «Incluir empresas sin teléfono discable» (`criterios.incluir_sin_telefono`) viene **desmarcado** (Q1): sin marcar, el comportamiento es el de siempre. Marcado, la regla `sin_telefono_discable` no se aplica a esa muestra; las demás sí (enfriamiento, muestra activa, no llamar, naturaleza excluida, baja, cerrada). Si la regla está apagada en la configuración general, la opción aparece marcada y deshabilitada. El filtro por origen sigue igual (una empresa sin teléfonos no tiene ninguno de ese origen). El sorteo y la vista previa cuentan las sin teléfono por estrato; el formato «Una fila por empresa» las trae con las columnas `tel_*` vacías y «Una fila por número» no las trae.
3. **Todo dato de la empresa sirve como filtro y como estrato**, sin habilitarlo antes: los campos fijos (razón social, fantasía, naturaleza, CIIU completo / a 2 / a 1 dígito, tamaño, departamento, localidad, dirección, web, estado) y todo atributo de empresa activo, de cualquier tipo. **Nunca los de contacto.** Filtros: lista (opciones), texto («contiene», «es uno de» sin mayúsculas ni tildes, «tiene dato» / «no tiene dato»), número y fecha (desde / hasta), cada uno con «incluir empresas sin dato»; se combinan con «y». Estratos: lista (uno por opción), texto (uno por valor normalizado, con «Otros» para los de menos de N empresas o fuera de los N más frecuentes), número (tramos que define el usuario, con cuartiles o tramos iguales sugeridos), fecha (año, semestre o tramos). Las reglas quedan en los criterios (`campos`, `estratos_def`) y el estrato de cada empresa se congela en el snapshot. **Se reemplaza la habilitación por casillas de la carga v2 (D34)**: «filtro» y «estrato» se quitan del formulario y de las validaciones; las columnas quedan sin uso.
4. **Formatos del CSV:** «Una fila por empresa» (primera y por defecto) y «Una fila por número»; los archivos se llaman `muestra{N}_parte{M}_por_empresa.csv` y `…_por_numero.csv`. El contenido no cambia. La API conserva los valores internos (`planilla`, `ucontact`).

**Descartado.** Templates que se apliquen «en vivo» (romperían la reproducibilidad); filtrar o estratificar por atributos de contacto; templates con opciones de exportación (P2); filtros combinados con «o» (P1).

**Consecuencias.** Migración `0012_templates_sorteo.sql`: tabla `muestra_template`, `muestra.template_id` (ON DELETE SET NULL), se quita el CHECK de `estratificable`, índices de `empresa_atributo` por atributo y valor, y la función `norm_txt`. La vista previa del marco responde en menos de 1 segundo con 100.000 empresas. Sin costo de infraestructura.

## D45 — Proveedores del enriquecimiento y riesgo de Google Places

**Contexto.** Muchas empresas no tienen un teléfono discable y conseguirlo es trabajo manual de la sala. La fase 2 del PRD preveía una cascada de fuentes externas. (Spec: `specs/SPEC_fase2_enriquecimiento.md`; decisiones de Germán Araújo del 17/11/2026, D-1 y D-5.)

**Decisión.**

1. **Proveedores:** Google Places (Text Search, SKU Enterprise: devuelve teléfono y sitio), Brave Search (para encontrar el sitio oficial) y un **modelo chico de Claude** (hoy `claude-haiku-5-5`, parámetro de la configuración) que lee la portada y la página de contacto del sitio y devuelve, con salida estructurada (JSON schema), teléfonos, emails institucionales, dirección y si el sitio es de un estudio contable o jurídico. Tavily y SerpAPI no se integran salvo que se mida que hacen falta.
2. **Se guarda el teléfono que devuelve Places**, con origen `google_places` en cada vínculo. Los términos de Google Maps Platform permiten guardar el `place_id` sin límite y la ubicación por 30 días, pero no habilitan expresamente guardar el teléfono ni el resto del contenido. **Riesgo aceptado** por dirección, con mitigaciones: el origen queda en cada vínculo (se puede borrar o desactivar en bloque), un interruptor de la configuración apaga Places sin desplegar, la latitud y la longitud no se piden ni se guardan, y se recomienda una consulta legal antes de usar Places en volumen (Q4).
3. **Claves en Secret Manager**, una por proveedor (`empresas-places-key`, `empresas-brave-key`, `empresas-anthropic-key`), con el patrón de la contraseña del CDR: se cargan desde Configuración → Enriquecimiento, nunca se devuelven y la Auditoría registra solo qué secreto cambió. Sin clave, el proveedor aparece «no configurado» y la cascada lo saltea.
4. **Datos personales (Ley 18.331):** solo datos institucionales. El prompt prohíbe nombres, celulares y emails de personas, y la salida **se valida** en el código: se descartan los teléfonos marcados como de una persona o que el texto presenta junto a un nombre o un título (Sr., Lic., Cr.…) y los emails cuya parte local no es genérica (info@, contacto@, ventas@…). El registro de cada paso guarda solo cuántos datos se descartaron, nunca cuáles.
5. **Orígenes y atributos de sistema nuevos:** orígenes `google_places` («Google Places») y `web` («Sitio web») con prioridad baja (900 y 910, editable); atributos `email_institucional`, `google_place_id` y `rubro_descubrimiento`. Rendimiento por origen mide sola cuánto rinde cada fuente paga.

**Descartado.** Enriquecimiento masivo automático (D46); scraping de directorios; Tavily y SerpAPI por ahora.

## D46 — Enriquecimiento bajo demanda con topes

**Contexto.** Enriquecer toda la base costaría del orden de US$2.400 cada 50.000 empresas; el gasto tiene que estar acotado y ser visible (D-2).

**Decisión.**

1. **Bajo demanda:** desde una muestra (empresas sin teléfono discable, o todas), desde Empresas con los filtros de la pantalla, o desde la ficha. Lanzan el administrador y el data steward; el jefe de estudio, solo desde una muestra.
2. **Estimación aprobada antes de gastar.** La corrida nace «estimada» con la lista de empresas, las salteadas y su motivo (teléfono verificado, enriquecida en los últimos 90 días, no llamar, cerrada, provisoria con candidata en la definitiva —se sugiere fusionar— y, según el corte, las que ya tienen teléfono discable), el **costo máximo** (todos los pasos para todas, con las llamadas gratuitas de Places que quedan en el mes) y el **esperado** (con la tasa de éxito medida de Places; 60 % mientras no haya 20 pasos de historia). Si el máximo supera lo permitido (el menor entre el tope por corrida y lo que queda del mes) o el máximo de empresas por corrida, hay que reducir la cantidad (primeras o al azar) para aprobar.
3. **Cascada de lo más barato a lo más caro:** fuentes propias (US$0) → Places → Brave (solo si falta el sitio) → lectura del sitio + Claude (solo si falta el teléfono). **El corte es configurable (Q1):** por defecto se corta apenas hay un teléfono; con «teléfono y sitio web» sigue hasta tener los dos. Un resultado de Places se acepta si el nombre tiene similitud de trigramas ≥ 0,6 y el departamento coincide cuando hay dato.
4. **Tope duro:** antes de cada llamada paga se **reserva** su costo máximo en `enriquecimiento_paso`, en una transacción propia con un lock, verificando el gasto de la corrida y el del mes. Si no entra, la corrida se detiene («detenida por tope») sin hacer esa llamada. Después se registra el costo real (Claude, por tokens de entrada y de salida). Así ni las corridas concurrentes superan el tope mensual.
5. **Se guarda empresa por empresa:** cancelar o llegar al tope no pierde lo conseguido. La corrida corre como tarea (Cloud Tasks) con progreso.
6. **Los datos entran con confianza 30** (cargas 50, sala 80): el sitio, la dirección y el email son historia con fuente `enriquecimiento` y nunca pisan datos de mejor fuente; los teléfonos entran «sin verificar» y los verifica la sala con el .sav. Un sitio de estudio contable o jurídico marca sus teléfonos como intermediario sospechoso, con el motivo, y van a la bandeja de Intermediarios.
7. **Deshacer** una corrida quita sus vínculos, su evidencia de origen y sus valores (la historia de una corrida deshecha deja de contar en la regla de supervivencia), salvo los teléfonos que la sala ya verificó.

**Descartado.** Enriquecimiento automático al cargar o al sortear (queda como aviso sugerido, P1); topes «blandos» que solo avisen.

**Consecuencias.** Tablas `enriquecimiento_corrida` (también los lotes de descubrimiento) y `enriquecimiento_paso`; `telefono.intermediario_motivo`; la historia acepta las fuentes `enriquecimiento` y `descubrimiento`. Bloque `enriquecimiento` en la configuración versionada (precios, topes, confianza, corte, modelo). Costo: solo el uso de las APIs, siempre bajo el tope mensual (valor inicial US$100).

## D47 — Duplicados difusos y grupo económico

**Contexto.** Las reglas de fusión resuelven filas sin RUT, pero no detectan dos empresas con RUT distinto que son la misma o del mismo grupo (D-3).

**Decisión.**

1. **Detección diaria** (Cloud Scheduler, y a mano desde la bandeja) de pares de la base definitiva con RUT distinto que comparten un teléfono discable (sin intermediarios y sin teléfonos con 5 o más RUT), el dominio del sitio (sin una lista editable de dominios genéricos), la dirección normalizada con el departamento, o una razón social con similitud ≥ 0,9 sin forma societaria.
2. **Bandeja «Posibles duplicados»** con el par lado a lado y la evidencia. Tres decisiones, todas auditadas: **fusionar** (la fusión reversible de siempre, eligiendo cuál queda), **son grupo económico** (`grupo_economico` y `empresa.grupo_economico_id`: quedan relacionadas sin fusionarse; si una ya está en un grupo, la otra se suma) y **sin relación** (el par no se vuelve a proponer). Un par con una empresa dada de baja queda obsoleto.
3. **Sorteo:** «Como máximo una empresa por grupo económico» (`criterios.una_por_grupo`), **marcada por defecto** en una muestra nueva (Q3). Si sale una empresa de un grupo que ya tiene otra en la muestra, se saltea y sigue la siguiente del orden; primero se completan los titulares de todos los estratos y después los reemplazos. La pertenencia a grupos se congela en el snapshot (`marco_snapshot_item.grupo_id`), así Verificar reproducibilidad sigue funcionando. La opción va en los criterios y en los templates; sin la clave (muestras viejas), el sorteo es el de siempre.

**Descartado.** Fusionar automáticamente por un criterio (siempre decide el data steward). La exclusividad por cliente o tema queda fuera de esta fase (D-4).

## D48 — Tablero de calidad

**Contexto.** No había una medida de la calidad de la base ni una lista de trabajo semanal para el data steward.

**Decisión.** Pantalla «Calidad de la base» (administrador, data steward y jefes) con una tarjeta por dimensión DMBOK del PRD —validez, unicidad, completitud, exactitud, actualidad, consistencia y base provisoria (informativa)—, cada indicador con su valor, meta, estado (cumple, cerca a 5 puntos, no cumple) y evolución. La exactitud se evalúa contra la medición de hace un trimestre («sube cada trimestre»). Cada indicador abre la lista de lo que lo incumple, con enlace a cada ficha; las alertas de consistencia (naturaleza que no coincide con la razón social, por ejemplo «SRL» con «… S.A.») se marcan como revisadas y vuelven si cambia la naturaleza o la razón social. Una tarjeta de enriquecimiento muestra el gasto del mes contra el tope, por proveedor, y el **costo por teléfono verificado** (gasto de enriquecimiento sobre los teléfonos de origen Google Places o Sitio web que pasaron a verificados), en el mes y acumulado, contra la meta de US$0,10. Un Cloud Scheduler diario guarda la foto de cada indicador en `calidad_medicion` (se puede correr dos veces: reemplaza la del día).

**Descartado.** Calcular la evolución sin histórico (no se puede reconstruir); un reporte por correo (P1).

## D49 — Editar y borrar naturalezas jurídicas

**Contexto.** La pantalla de Naturalezas jurídicas solo permitía crear naturalezas y marcarlas como excluidas: no había forma de corregir un nombre ni de sacar una naturaleza que sobraba.

**Decisión.**

1. **Se edita el nombre y la exclusión; el código, solo si la naturaleza no se usa.** El código es el identificador que guardan la historia de cada empresa (`empresa_campo_historia`, campo `naturaleza`), la configuración (`naturalezas_excluidas`, también en las versiones anteriores) y los criterios de las muestras y los templates. Cambiarlo rompería esas referencias. El nombre no puede quedar vacío ni repetir el de otra naturaleza.
2. **Se borra solo si ninguna empresa la tiene ni la tuvo**: ninguna empresa (activa o dada de baja) con esa naturaleza y ningún dato de la historia con ese código. Si estaba excluida, primero se saca de las excluidas con una versión nueva de la configuración.
3. **Auditoría:** `naturaleza.crear`, `naturaleza.editar` (con antes y después) y `naturaleza.borrar`. Solo el administrador.
4. **Compatibilidad:** `POST /api/naturalezas` sigue creando o actualizando (lo usan la demo y `fase0/cargar_excluidos.py`); la pantalla no deja crear un código que ya existe.
5. **Rutas por id, no por código (corrección del 20/11/2026).** Editar y borrar van a `PUT` / `DELETE /api/naturalezas/{id}`. El alta anterior no validaba el código y en producción quedó una naturaleza con el código vacío: con el código en la URL, el borrado iba a `/api/naturalezas/`, la API respondía una redirección 307 a la dirección directa de Cloud Run y el navegador la cortaba («Failed to fetch»). Una naturaleza **sin uso** puede corregir su código (si estaba excluida, el código nuevo reemplaza al viejo en la configuración), y la migración `0014_naturaleza_codigo.sql` agrega un CHECK `NOT VALID` que impide códigos vacíos de acá en adelante sin rechazar las filas viejas, que se corrigen o se borran desde la pantalla.

**Descartado.** Cambiar el código reescribiendo la historia (la historia es append-only); borrar una naturaleza en uso dejando a sus empresas sin naturaleza.

## D50 — Cargas por lotes

**Contexto.** El 22/11/2026 la confirmación de la carga #7 (190.000 filas) corrió 30 minutos, la cortó el plazo de Cloud Run y Cloud Tasks y Postgres revirtió todo: más de 3 millones de filas escritas y descartadas. La confirmación, el preview y el borrado procesaban toda la carga en una sola transacción y una sola tarea, y «Deshacer» corría dentro del pedido HTTP (Firebase Hosting corta a los 60 s). Además, la base quedó saturada y la web dio `PoolTimeout`. Ver `specs/SPEC_cargas_grandes_por_lotes.md`. (La spec la numera D49; ese número ya lo usaba la decisión de naturalezas jurídicas.)

**Decisión (opción A de la spec).**

1. **El archivo se lee una sola vez.** Al crear la carga, sus filas se copian a `carga_fila` (`COPY`, con el número de fila y el lote) y cada lote lee solo las suyas. `carga_fila` se borra cuando la carga queda confirmada, descartada, deshecha o borrada; mientras está en preview o interrumpida se conserva para poder reanudar. Las cargas creadas antes de este cambio arman sus filas la primera vez que se procesan.
2. **Lotes por RUT.** Los lotes (5.000 filas por defecto) se arman agrupando por RUT válido: todas las filas con el mismo RUT caen en el mismo lote, aunque estén lejos en el archivo, y un grupo nunca se parte. Las filas sin RUT van al final; si hay más de un lote de filas sin RUT, el preview marca sus conteos como **aproximados** (`aproximado_sin_rut`), porque dos filas sin RUT de lotes distintos podrían coincidir entre sí.
3. **Preview, confirmación, deshacer y borrado son tareas por pasos.** Cada paso es una transacción y una ejecución de la tarea (`tareas.Continuar`): al hacer commit, la misma tarea vuelve a la cola para el paso siguiente, con una pausa configurable (1 s) para que la web siga respondiendo. El estado de cada lote queda en `carga_lote` (preview hecho, pendiente / en proceso / aplicado / error, conteos, intentos, duración, error). Se loguea una línea por lote (`carga=… lote=… filas=… segundos=…`) y una ALARMA si un lote supera 10 minutos.
   - **Preview:** cada lote corre en un savepoint que se descarta y guarda sus conteos; el total es la suma. Las coincidencias a decidir se acumulan por número de fila, como antes.
   - **Confirmación:** cada lote aplica sus filas con la misma `carga_id` como fuente y detecta intermediarios sobre los teléfonos que tocó. El paso final suma los conteos, audita `carga.confirmar`, deja la carga «confirmada» y libera `carga_fila`.
   - **Idempotencia:** un lote «aplicado» no se vuelve a aplicar (Cloud Tasks puede reintentar). Un lote que falló se revirtió entero y se reintenta entero.
   - **Deshacer** deja de ser sincrónico: quitar los aportes en tandas de 20.000 filas, recalcular las empresas tocadas de a 2.000, anular las que quedaron sin respaldo y reevaluar intermediarios en tandas. Mientras dura, la carga está «deshaciendo» y ya no cuenta como respaldo de ninguna empresa.
   - **Borrar** va por los mismos pasos, con el estado «borrando». Si se corta, volver a tocar «Borrar carga» retoma desde el paso en que quedó.
4. **Estado «interrumpida».** Una carga queda interrumpida si un lote falla, si se cancela su tarea o si la tarea figura corriendo sin avanzar más de 35 minutos (más que el plazo de Cloud Tasks; lo revisan la pantalla de cargas y el job diario). Lo aplicado por los lotes terminados queda; el lote en curso se revirtió. Desde la pantalla: **Reanudar** (sigue desde el primer lote o paso no hecho), **Deshacer** (quita lo aplicado) o **Borrar**. Una carga interrumpida durante el preview, que no aplicó nada, se descarta.
5. **Una carga pesada a la vez.** Solo una carga puede estar en preview, confirmación, deshacer o borrado por lotes al mismo tiempo (advisory lock al encolar). Otra queda en cola con el aviso «Esperando a que termine la carga #N» y arranca sola cuando termina la anterior.
6. **Una operación vigente por carga.** `carga.tarea_id` identifica la operación en curso. Al final de cada paso la tarea bloquea la fila de la carga y verifica que sigue siendo la suya: si mientras tanto se pidió borrarla, el paso se revierte y no pisa el borrado.
7. **Configuración** (Configuración → Cargas grandes, versionada): filas por lote (5.000; entre 500 y 20.000), pausa entre lotes (1 s) y minutos sin avanzar para darla por cortada (35).
8. **La web** muestra «Lote N de M · X de Y filas», el avance «N de M lotes aplicados (X filas)», y consulta el progreso cada 5 s en las cargas de más de 20.000 filas.
9. **Estadísticas al día.** Al aplicar los lotes 1, 2, 4, 8… (cada vez que la carga duplica lo aplicado) se corre `ANALYZE` de las tablas que crecen. Sin eso, los planes que Postgres guarda para las consultas por fila y los chequeos de claves foráneas, armados con las tablas casi vacías, recorrían la tabla entera: en la primera carga grande, los primeros lotes tardaban de 2 a 4 veces más. Se probó forzar un plan por consulta (`plan_cache_mode`) y fue más lento.

**Medido** (test de volumen, 50.000 filas en lotes de 5.000, máquina de desarrollo): 10 a 26 s por lote de preview y unos 10 s por lote de confirmación (el primero, 39 s); 5 minutos en total. La meta es menos de 3 minutos por lote en producción.

**Compatibilidad.** Las reglas de negocio de la carga (mapeo, fusión, supervivencia, orígenes, atributos, contactos, base provisoria) no cambian: los tests de cargas corren con lotes de 2 filas para forzar varios lotes. Una carga chica es un solo lote.

**Descartado.** B, correr la carga como Cloud Run job en una sola transacción: satura la base durante horas. C, agrandar la base como única solución: cuesta más y no garantiza bajar de 30 minutos. Lotes en paralelo de una misma carga (P2). Reescribir `procesar` para precargar todo el lote en pocas consultas: se deja para cuando las mediciones en producción lo pidan, porque cambia el código que decide cada fila y el tiempo medido por lote ya está lejos del límite. Ajustar `CARGAS_TAMANO_LOTE` y `CARGAS_PAUSA` por variable de entorno queda para los tests.

## D51 — Crear la carga sin esperas mudas

**Contexto.** Con un archivo de 193.556 filas, «Siguiente» en el paso 2 de la carga no mostraba nada. El archivo se parseaba tres veces: al analizarlo, al revisar los valores a traducir (`POST /cargas/valores`) y al crear la carga (`POST /cargas`, que además copiaba todas las filas). Las dos últimas, dentro de pedidos sincrónicos, sin aviso en la pantalla, y Firebase Hosting corta a los 60 s: el navegador recibía un error mientras la API seguía y creaba la carga igual, y un segundo «Siguiente» creaba otra. Ver `specs/SPEC_crear_carga_asincrona.md`.

**Decisión.**

1. **El archivo se parsea una sola vez, al analizarlo.** Sus filas quedan en `archivo_fila` (`archivo_id`, `fila`, `datos`) y sus columnas y su cantidad de filas, en `archivo`. Todo lo que sigue sale de ahí. Si un archivo no tiene sus filas guardadas (uno subido antes de este cambio, o uno cuyas filas ya se liberaron), se leen y se guardan una vez, la primera vez que hacen falta. El log dice «archivo N parseado».
2. **Un archivo grande se lee en segundo plano.** Si pesa más de 10 MB o tiene más de 20.000 filas (estimadas sin parsearlo: los saltos de línea de un CSV, o la dimensión de la hoja de un Excel, o sus filas contadas en el XML), «Analizar» guarda el archivo, crea la tarea `archivo.leer` y responde enseguida. La pantalla muestra «Leyendo el archivo… N filas» y el resultado de la tarea es el mismo análisis de siempre. Los archivos chicos siguen igual que antes.
3. **Los valores a traducir se cuentan con una consulta** sobre `archivo_fila` (un `GROUP BY` del valor de cada columna), con la misma limpieza de siempre: con 200.000 filas tarda 0,1 s. Mientras tanto, «Siguiente» queda deshabilitado con «Revisando los valores…».
4. **Crear la carga responde enseguida.** Valida el mapeo con las columnas del análisis, verifica la traducción con la misma consulta, crea la carga y la plantilla y encola el preview: 0,1 s con 200.000 filas. El **primer paso del preview** reparte las filas en lotes por RUT (D50) con «Preparando los lotes…» (3 s con 200.000 filas); `carga_fila` guarda solo el lote de cada fila, y los datos se leen de `archivo_fila`. La pantalla muestra «Creando la carga…», «Preparando los lotes…» y «Calculando el preview… Lote N de M».
5. **Sin cargas duplicadas.** La web genera una clave al abrir el paso del mapeo y la manda al crear: la misma clave de la misma persona devuelve la carga ya creada (`carga.clave`, única por responsable). Además, si la misma persona está creando una carga de ese archivo (en «analizando», en los últimos 10 minutos), «Siguiente» ofrece **Ir a la carga #N** en lugar de crear otra.
6. **Las filas intermedias se liberan.** Al confirmar, descartar, deshacer o borrar la carga (si ninguna otra carga en curso usa el archivo), y en el job diario de calidad, que libera las de los archivos de hace más de 24 horas que ninguna carga en curso necesita. No hace falta otro Cloud Scheduler.

**Descartado.** Subir el archivo directo al bucket con una URL firmada (P2, para archivos de más de 30 MB). Guardar las filas en un CSV normalizado en el bucket: la tabla permite contar valores y leer lotes con una consulta.

## D52 — Robustez de las cargas por lotes

**Contexto.** La carga #8 (`acumulaGermanV7.xlsx`, 193.556 filas, 40 lotes) quedó «interrumpida» sin ningún lote de preview hecho. Según los logs de Cloud Run del 22/11/2026: un proceso de uvicorn se murió unas 40 veces seguidas, una cada 6–7 segundos (el patrón del OOM killer con 2 procesos en 1 GiB, uno de ellos con el .xlsx entero en memoria), y al apagarse la instancia murió el proceso que corría el lote 1. La tarea quedó «corriendo» sin que nadie la retomara hasta los 35 minutos. Además, la versión con lotes se desplegó antes que su migración, y la API dio errores 500 hasta que se aplicó. Ver `specs/SPEC_cargas_lotes_robustez.md`.

**Decisión.**

1. **Memoria acotada.** El archivo se lee de a una fila (`lectores.iterar_tabla`: openpyxl en modo `read_only`, el CSV con un lector por líneas) y se copia a `archivo_fila` sin armar la lista entera. Cada lote deja en el log el RSS del proceso al empezar y al terminar (`carga=8 preview lote=1/40 filas=4812 segundos=… rss_mb=180→195`) y un warning si pasa del 75 % del límite; después de los lotes grandes se libera la memoria (`gc.collect()`). Medido con `docs/build/medir_memoria.py` (200.000 filas): 101 MB de pico al leer el archivo y unos 200 MB en un lote de 5.000, contra la meta de 600 MB.
2. **Opción a: un servicio de Cloud Run aparte para las tareas** (`empresas-tareas`), con la misma imagen, **1 proceso, concurrencia 1 y 2 GiB**. Cloud Tasks le manda todas las tareas (`TAREAS_URL`). La API de la web sigue con 2 procesos y 1 GiB, y una carga pesada no la afecta. Escala a cero: sin costo fijo. Se eligió sobre la opción b (un solo servicio con 1 proceso y 2 GiB) porque esa deja a la web con un solo proceso y la sigue exponiendo a una carga pesada.
3. **Las tareas que mueren se retoman solas.**
   - **Latido:** mientras corre, un hilo actualiza `tarea.actualizado` cada 30 s, con la marca de su dueño (`tarea.dueno`). Una tarea viva nunca parece trabada, aunque un lote tarde.
   - **Retomar:** `tareas.ejecutar` también toma una tarea «corriendo» si no late hace más de **3 minutos** (su proceso murió) y sigue desde el lote que no se terminó; los terminados ya están en `carga_lote`. Si la encuentra viva, responde **503**, así Cloud Tasks reintenta más tarde en lugar de darla por hecha. Al final de cada lote se verifica que el dueño sigue siendo el mismo: si otro proceso la retomó, ese lote no se confirma.
   - **Cola de Cloud Tasks:** hasta 5 intentos, de 30 s a 5 min (`desplegar.sh`).
   - **Respaldo:** `revisar_trabadas` (la pantalla y el job diario) baja de 35 a **10 minutos** (configurable) y, antes de dar una carga por «interrumpida», **la vuelve a encolar una vez sola**; recién si se corta de nuevo queda interrumpida para que una persona decida. Cubre también una tarea «pendiente» cuyo aviso se perdió.
   - **Despliegues:** al recibir SIGTERM, la tarea en curso revierte su lote, vuelve a «pendiente» y se encola de nuevo, para que la tome la revisión nueva; la carga sigue sin quedar interrumpida.
4. **Nunca código sin su migración.** `desplegar.sh api` construye la imagen, **aplica las migraciones con esa imagen** (job `empresas-migrar`) y solo si salen bien despliega el servicio de tareas y la API; si fallan, no despliega y lo dice. Al arrancar, la API compara las migraciones del código con `public.empresas_migraciones`: si falta alguna, lo escribe en el log y `GET /api/me` se lo avisa a los administradores, que ven una franja roja.
5. **Avance del lote en curso:** «Lote 1 de 40 · fila 2.300 de 4.812 · 1 min 40 s» (la fila se informa cada 500 y el tiempo lo calcula la base desde que empezó el lote). Si un lote pasa de 10 minutos, la pantalla avisa que, si no avanza en 3 minutos, el sistema lo retoma solo.

**Descartado.** Matar el lote a los 30 minutos y depender solo de Reanudar a mano; agrandar Cloud SQL; leer el archivo entero y solo subir la memoria (el archivo de mañana puede tener más columnas).

## D53 — Lotes de carga rápidos

**Contexto.** La carga #9 (193.556 filas) no terminaba el lote 1 del preview en los 30 minutos del pedido. Con `pg_stat_statements` en producción: unas 30 consultas por fila, 1 fila por segundo, y consultas que deberían tardar menos de 0,5 ms tardaban de 4 a 28 ms (`SELECT * FROM empresa WHERE rut = $1`, 7 ms). Dos causas que se suman: planes armados con estadísticas de tablas vacías (las cargas anteriores se habían borrado), que recorren la tabla entera, y la ida y vuelta de cada consulta entre Cloud Run y una `db-f1-micro`. En una copia local las mismas 30 consultas por fila no se notan. Ver `specs/SPEC_lotes_rapidos.md`. (D50 ya pedía operaciones por lote; se había dejado para cuando las mediciones lo pidieran.)

**Decisión.**

1. **Planes correctos (V1).** Antes del primer lote de cada operación (preview, confirmación, deshacer y borrado) y cada 5 lotes de la confirmación, `ANALYZE` de las tablas que toca la carga, en una conexión aparte (fuera de la transacción del lote; solo con lotes de 500 filas o más). Dentro de cada lote, `SET LOCAL plan_cache_mode = force_custom_plan` y `SET LOCAL enable_seqscan = off`: un plan por consulta con las estadísticas actuales, y los índices aunque las estadísticas digan que la tabla está vacía. Además, `SET LOCAL jit = off`: con los recorridos «deshabilitados», Postgres les asigna un costo enorme y hasta la lectura de un catálogo de 4 filas pasaba el umbral del JIT y se compilaba (unos 100 ms por consulta; medido, todo 7 veces más lento). Además, después de escribir el **primer lote**, `ANALYZE` dentro de su misma transacción (en el preview, dentro del savepoint): ve las filas recién insertadas. Sin eso, con la base vacía, Postgres creía que las tablas tenían 0 filas y la detección de intermediarios recorría todos los vínculos por cada teléfono (medido: 11, 31 y 46 s en los lotes 1 a 3, contra 1,8 s). La detección de intermediarios parte de la lista de teléfonos y cuenta cada uno por índice, y los `UPDATE`/`DELETE` por tandas llevan `id = ANY(…)`, así no dependen de las estadísticas.
2. **Por tandas, no fila por fila (V2).** `cargas.procesar` trabaja por tandas de 500 filas (`CARGAS_TANDA`) con el motor de `cargas_tanda.py`:
   - **Precarga** en unas pocas consultas: las empresas por RUT, su historia por campo (la misma consulta de los valores vigentes, con `= ANY`), sus atributos vigentes y sucursales, los teléfonos por e164 o crudo y sus vínculos. Los catálogos (atributos, orígenes, naturalezas), una vez por lote.
   - **Decisión en memoria**, fila por fila y en el orden del archivo, con la misma regla de supervivencia (`empresas.ganador`): altas, actualizaciones, conflictos, sucursales, teléfonos, vínculos, orígenes. La historia nueva lleva la hora de la transacción (la que pone la base) e ids en el orden de inserción, así los desempates son los mismos.
   - **Escritura en bloque:** ids reservados en orden, `COPY` para altas, historia, sucursales, teléfonos y vínculos, un `UPDATE … FROM unnest` para los valores vigentes y un upsert para los atributos.
   - **Lo poco común sigue fila por fila,** en su lugar y en orden: filas sin RUT válido (base provisoria), RUT nuevo con reglas de fusión además del RUT (la cascada consulta la base), empresas fusionadas o anuladas, y contactos con teléfono. Antes de una de esas filas se escribe lo pendiente y después se vuelve a precargar (en ventanas que se achican si hay muchas). Los contactos sin teléfono se aplican después de escribir la tanda, en el orden de las filas.
   - **El resultado es idéntico:** un test corre el mismo escenario con los dos algoritmos y compara la base entera por claves naturales (empresas, historia y su orden, atributos, teléfonos, vínculos y su historia, orígenes, sucursales, contactos con su historia, teléfonos y atributos, rechazos, revisión de fusiones y conteos). El escenario incluye RUT repetidos en la misma tanda y en otras, actualizaciones contra datos existentes, conflictos con la sala, teléfonos compartidos e inválidos, atributos de lista con traducción, contactos con y sin teléfono, sucursales, empresas fusionadas y anuladas y una carga con regla de fusión por teléfono. Se comprobó que el test detecta errores introducidos a propósito. `CARGAS_POR_FILA=1` vuelve al algoritmo anterior.
   - **Deshacer y borrar** recalculan las empresas por tandas (`empresas.recalcular_varias`: una consulta de historia para todas), con el mismo resultado que de a una (también con test).
3. **Medición (V3).** Cada lote deja en el log `filas_s`, la cantidad de consultas y el tiempo en la base contra el total (`carga=9 preview lote=1/40 filas=4812 segundos=38 filas_s=126 consultas=410 base_s=12.1 …`), y un warning si baja de 20 filas por segundo. Las consultas quedan en `carga_lote.consultas` y `preview_consultas` (migración 0018).

**Medido** (máquina de desarrollo, base vacía, 50.000 filas en lotes de 5.000): **0,026 consultas por fila** en el preview y en la confirmación (antes, unas 30); cada lote tarda unos 1,8 s (unas 2.700 filas por segundo; el primero de la confirmación, 3,5 s) y la carga completa, 41 s. Antes de este cambio, la misma carga tardaba unos 5 minutos en esta máquina. En producción, con la ida y vuelta a Cloud SQL y la CPU compartida, va a ser más lento: se verifica con `filas_s` en el log después de desplegar.

**Descartado.** Agrandar Cloud SQL antes de medir esto (`db-custom-1-3840`, unos US$50 por mes; `db-g1-small`, US$25–30): queda como recurso si no se llega a 100 filas por segundo. Reescribir también la cascada de reglas flexibles y los contactos con teléfono por tandas: son casos poco comunes y el algoritmo fila por fila, con planes correctos, los resuelve.

## D54 — RUT sin control de largo

**Contexto.** Al cargar la base `acumulaGermanV7` (Mypes) se rechazaban filas por «RUT con 7 dígitos (se esperan 12)» u «8 dígitos». Suelen ser cédulas de unipersonales, empresas que se quieren tener. Germán Araújo pidió desactivar el control del largo; se le presentaron como alternativas la base provisoria y la cédula como identificador, y eligió esta opción sabiendo sus riesgos. Ver `specs/SPEC_rut_sin_control_de_largo.md`.

**Decisión.**

1. **Validación en dos niveles** (`rut.validar(valor, cortos)`):

   | Caso | Resultado |
   | --- | --- |
   | Exactamente 12 dígitos | Se valida como siempre: registro, «001» y dígito verificador. Si falla, se rechaza |
   | Entre 6 y 11 dígitos, solo números | Se acepta como **«no verificado»**, tal como vino (sin agregar ceros) |
   | Vacío, con letras o con más de 12 dígitos | Se rechaza |

   Un valor de 11 dígitos sigue recibiendo el 0 de adelante que Excel suele comer. Si así da un RUT válido, entra verificado; si no, se acepta como no verificado con sus 11 dígitos (la spec no decía qué hacer en ese caso).
2. **Interruptor:** Configuración → Cargas grandes, «Aceptar identificadores de 6 a 11 dígitos sin validar» (`cargas.aceptar_rut_no_verificado`), activado por defecto. Rige donde se crea una empresa o se le asigna el identificador: la carga, el alta manual, «Agregar RUT» de la base provisoria (también por archivo) y el `EC_RUT` que el .sav propone para una provisoria. Para **encontrar** una empresa que ya existe (la ficha por URL, el buscador, la asociación del .sav por `EC_RUT`) se aceptan siempre de 6 a 12 dígitos. Así, apagar el interruptor no deja inaccesibles las que ya entraron.
3. **Guardado** (migración 0019): `empresa.rut` pasa de `char(12)` (que rellenaba con espacios) a `varchar(12)` con un CHECK de 6 a 12 dígitos. Para eso se rearman la vista de disponibilidad y la columna generada `codigo`. `empresa.rut_verificado` es una columna generada: `true` con 12 dígitos y `false` con menos, así no se puede desincronizar. La unicidad sigue sobre el número normalizado. `carga_promocion.rut_anterior` y `provisoria_rut_propuesto.rut` también pasan a `varchar(12)`.
4. **Pantallas:** la ficha muestra «RUT no verificado (N dígitos)», el buscador agrega el filtro «RUT verificado / no verificado» y la ruta de la ficha acepta de 6 a 12 dígitos. `rut.formatear` y `rutFmt` muestran los no verificados solo con dígitos. El CSV de uContact y el link de Alchemer llevan el número tal cual en `EC_RUT`.
5. **Calidad:** «RUT válido» se calcula sobre los RUT de 12 dígitos; el indicador nuevo **«Empresas con RUT no verificado»** (informativo) los cuenta y abre la lista.

**Riesgos aceptados.** Pueden entrar errores de tipeo (un RUT al que le faltan dígitos): quedan marcados, se filtran y el tablero los cuenta. La misma empresa puede quedar dos veces, con su cédula y con su RUT: se resuelve con la bandeja de posibles duplicados (mismo teléfono, web o dirección) y la fusión manual. Un número de otra persona o empresa puede coincidir por casualidad: se revisa con la historia por fuente de la ficha.

**Descartado.** Mandar esas filas a la base provisoria o guardar la cédula como atributo (las alternativas que se presentaron). Distinguir si el número es una cédula, un BPS u otra cosa, y unificar sola una empresa no verificada con su RUT de 12 dígitos (fuera de alcance).

## D55 — Rendimiento con una base grande

**Contexto.** Después de la primera carga grande (193.553 empresas, 2,1 millones de filas de historia), Empresas daba «Error»: `GET /api/empresas/valores` tardaba 11 a 22 s, la lista 9 s, y después todo fallaba con `PoolTimeout` a los 30 s. Con las estadísticas al día seguía tardando más de 5 s. La causa principal eran las consultas: el buscador y Inicio calculaban la disponibilidad de **toda** la base con `bloqueos(cfg)` en cada pedido (la función no se puede «meter» en la consulta, así que filtrar después no ayuda), contaban el total con `count(*) OVER ()`, contaban los teléfonos discables con un subselect por fila y paginaban con `OFFSET`; los valores de los filtros y el uso de las naturalezas recorrían las tablas enteras en cada visita. Ver `specs/SPEC_rendimiento_base_grande.md`.

**Decisión.**

1. **Estadísticas sin intervención (P-1).** Una tarea **«base.mantenimiento»** corre al terminar cada confirmación, deshacer o borrado de carga, borrado de muestra o de estudio, ingesta o remapeo de .sav, enriquecimiento o descubrimiento (y su deshacer), sorteo y cierre de muestra. Hace `ANALYZE` de las tablas que tocó la operación **de a una**, cada una en su transacción corta y fuera de los lotes, con la duración en el log (`ANALYZE empresa_campo_historia 42 s`). El ANALYZE cada 5 lotes de la confirmación (D53) ya estaba; ahora también va de a una tabla. El job diario (`/jobs/calidad`) analiza las tablas con `n_mod_since_analyze` mayor al 10 % de sus filas. La migración pone `autovacuum_analyze_scale_factor = 0.02` y `autovacuum_vacuum_scale_factor = 0.05` en `empresa`, `empresa_campo_historia` y `empresa_atributo`.
2. **Disponibilidad guardada (P-2).** Tabla `empresa_disponibilidad` (disponible, reglas, hasta y **teléfonos discables**). Para no depender de que cada operación se acuerde de avisar, **triggers por sentencia** (con las filas que cambiaron) anotan en `disponibilidad_pendiente` las empresas afectadas: altas y cambios de baja, estado, naturaleza o último contacto efectivo; vínculos de teléfono; teléfonos que cambian de estado, tipo o marca de intermediario; «no llamar» por empresa, teléfono o contacto; ítems de muestra y muestras que cambian de estado; naturalezas que cambian de código. Las anotadas se recalculan con `disponibilidad_calcular(cfg, ids)`, que aplica **las mismas reglas que `bloqueos(cfg)`** (función `bloqueos_ids`) solo a esas empresas. Las procesa el mantenimiento de a 5.000, el job cada 10 minutos y, si son hasta 2.000, el mismo pedido que va a leer (así una edición chica se ve enseguida). `disponibilidad_pendiente` no tiene clave única a propósito: una carga que anota una empresa nunca espera a otra transacción que anotó la misma.
   - **Configuración:** la tabla guarda con qué reglas se calculó (meses de enfriamiento, reglas activas, naturalezas excluidas). Un cambio que afecta a pocas empresas las anota: una naturaleza excluida o habilitada (sus empresas), los meses o la regla de enfriamiento (las que tuvieron contacto efectivo), la regla de muestra activa (las que están en una). Cambiar la regla «sin teléfono discable» puede afectar a cualquiera: la tabla queda **no lista** y se recalcula entera en segundo plano, con progreso. Mientras no está lista, el buscador usa el cálculo anterior (`v_empresa_disponible`), y una franja lo avisa. Lo mismo pasa después del despliegue, hasta que termina el llenado inicial.
   - **El tiempo:** el enfriamiento vence sin que cambie nada. Antes de leer, y en el job diario, se anotan las empresas cuyo «hasta» ya pasó.
   - **Quién la usa:** el buscador, Inicio, «Enriquecer estas N empresas» y la vista previa del marco al armar una muestra. La **ficha** calcula la suya en el momento con `disponibilidad_calcular` (una empresa, exacto y rápido). **El sorteo sigue calculando al momento**, con `bloqueos_ids` sobre el universo filtrado: es lo más simple que garantiza un marco correcto aunque haya un recálculo pendiente, y es la misma regla que antes (el test lo compara con `bloqueos`). La exportación del CSV también usa `bloqueos_ids` sobre las empresas de la muestra, en lugar de la base entera.
   - **Verificación:** un test compara la tabla con `v_empresa_disponible` después de cada operación (carga, «no llamar», sorteo, .sav, cierre, cambios de configuración, teléfonos inexistentes o intermediarios, deshacer y vencimiento del enfriamiento), y otro hace `EXPLAIN` de la consulta del buscador y verifica que no use `bloqueos`, la vista ni las tablas de las reglas.
3. **Lista de Empresas (P-3).** Sin `count(*) OVER ()`: el total es exacto cuando hay una sola página o el estimado es menor a 5.000 (contar es barato); si no, sin filtros se usa el contador guardado de Inicio y con filtros el estimado del planificador (`EXPLAIN`), y la pantalla dice «≈» con un enlace **Contar exacto** (`exacto=true`). Los teléfonos discables salen de la columna guardada. La página siguiente es **por clave** (`despues`, la razón social y el código de la última fila): la página 50 cuesta lo mismo que la 1; «Anterior» vuelve sobre las claves guardadas en la pantalla. `pagina` sigue funcionando (con `OFFSET`) para quien la use. Índices nuevos (0021): `(base, baja, departamento|tamano|naturaleza_id)`, el orden del buscador `(base, razón social nula, razón social, código) WHERE baja IS NULL`, trigramas sobre `razon_social` y `fantasia` para `ILIKE '%…%'`, `left(ciiu, 2)`, `empresa_campo_historia (campo, valor)` y `telefono_vinculo (contacto_id)`.
4. **Resumen precalculado (P-4).** Tabla `resumen_base` con tres claves: **valores** de los filtros (departamento, tamaño, CIIU a 2 dígitos y localidad, con su cantidad, en una sola recorrida con `GROUPING SETS`), los **contadores de Inicio** (empresas, provisorias, disponibles, con teléfono discable, teléfonos, sospechosos, intermediarios y provisorias con candidatas) y el **uso de las naturalezas**. Cada sentencia que cambia algo que cuentan avanza un contador (`resumen_cambios_seq`, por triggers; los cambios de la disponibilidad guardada avanzan otro que solo afecta a Inicio). Un resumen calculado con un valor anterior está viejo: en una base de menos de 20.000 empresas se recalcula en el momento; en una grande se muestra el guardado, con su fecha, y se encola el mantenimiento. Las bandejas de Inicio (revisión, conciliación, muestras activas, no llamar, llamadas de 7 días) siguen contándose al momento: son chicas. Borrar una naturaleza vuelve a verificar su uso al momento.
5. **La web no se queda sin conexiones (P-5).** `statement_timeout` de 15 s en las conexiones de la API (`DB_STATEMENT_TIMEOUT_MS`); el servicio de tareas y el job del CDR van sin límite, y en la API lo levantan las tareas, los jobs (`/api/jobs/…`) y la ejecución de tareas, y lo suben a 120 s las descargas del CSV, el sorteo y el marco, y a 60 s la calidad. Una consulta cortada responde **503** «La consulta tardó demasiado. Si hay una carga grande en curso, probá en unos minutos.» y la conexión vuelve al pool. La espera del pool baja de 30 a **10 s**; sin conexión, **503** «La base está ocupada; reintentá en unos segundos» y la web reintenta **una vez** a los 1,5 s. Pool en la `db-f1-micro` (25 conexiones, 22 usables): API 4 × 3 instancias = 12, tareas 3 × 2 = 6, job del CDR 3, migraciones 1: **22** (antes 15 + 6 + 1 sin contar el CDR, que podía pasarse). Franja amarilla con `GET /api/estado` (cada 30 s y al cambiar de pantalla): «Hay una carga grande en curso (lote N de M): algunas pantallas pueden estar lentas». Los valores de los filtros se guardan en el navegador 10 minutos o hasta que cambia su fecha.
6. **Medición (P-6).** Un middleware ASGI registra los pedidos de más de 2 s (`pedido lento: GET /api/empresas 3.4 s usuario=… estado=200`). Configuración → **Rendimiento de la base** (administradores) muestra la antigüedad de las estadísticas, el estado de la disponibilidad, la fecha de cada resumen con un botón **Recalcular ahora**, y las 10 consultas con más tiempo promedio de `pg_stat_statements` (sin las de mantenimiento); el job diario reinicia `pg_stat_statements` una vez por semana para que sean «los últimos 7 días». Test de volumen (`RUN_LENTOS=1`) con 200.000 empresas sintéticas: llenado inicial 13 s; página 1 9 ms, filtro por departamento 29 ms, «SRL» 58 ms, «pérez» 76 ms, página 50 6 ms, valores 3 ms, naturalezas 4 ms, Inicio 6 ms (Postgres local; la consulta anterior del buscador, 127 ms en la misma máquina: unas 14 veces más trabajo).
7. **Lo que cuesta en las cargas.** Los triggers y el ANALYZE del preview suman algo de tiempo por lote: con 50.000 filas en Postgres local, de 1,2 a 1,5 s por lote en el preview y de 1,3 a 1,5 s en la confirmación (29 s → 36 s en total, con el mantenimiento final incluido). Al medirlo aparecieron dos planes que se rompían cuando las estadísticas dicen «tabla vacía», y se arreglaron:
   - **El preview** descarta lo que escribe, así que un ANALYZE de afuera (autovacuum) ve las tablas vacías y deja «0 filas». Desde el segundo lote, la cuenta de intermediarios recorría entero un índice de vínculos por cada teléfono: de 1,2 a 6 s por lote. Ahora cada lote del preview analiza `empresa`, `telefono` y `telefono_vinculo` dentro de su transacción (ven sus propias filas), y la cuenta usa `count(*)` en lugar de `count(DISTINCT empresa_id)` (es lo mismo, porque el vínculo es único por teléfono y empresa). En `main` pasaba igual, pero el preview terminaba antes de que llegara el autovacuum; en la `db-f1-micro`, con lotes más lentos, es probable que también pasara.
   - **El borrado de las marcas pendientes** usa `id = ANY(ARRAY(…))`: con `IN (subconsulta … SKIP LOCKED)` Postgres volvía a correr la subconsulta por cada fila (más de 8 minutos con 100.000 marcas).
8. **Migraciones sin transacción.** `db/migrate.py` acepta archivos que empiezan con `-- migrate: sin-transaccion`: ejecuta cada sentencia por separado (lo que necesita `CREATE INDEX CONCURRENTLY`, que no bloquea la aplicación), borra y rehace un índice que un intento anterior dejó inválido, e informa el tamaño de cada índice.

**Riesgos aceptados.** Durante una carga grande la disponibilidad guardada de las empresas que la carga va tocando queda vieja hasta que termina (el mantenimiento espera a que no haya cargas pesadas); los listados lo toleran y el sorteo no depende de ella. Un resumen calculado justo mientras otra transacción todavía no confirmó un cambio puede quedar marcado «al día» sin ese cambio hasta el próximo cambio, el job diario o el botón. Los totales «≈» pueden diferir del exacto en unos puntos porcentuales.

**Descartado.** Una vista materializada (se refresca entera: minutos en la f1-micro y bloquea o duplica disco). Recalcular la disponibilidad dentro de cada lote (alarga los lotes). Contar el total exacto siempre (es lo que hacía lenta la lista). Agrandar Cloud SQL (sección 9 del spec): queda como paso siguiente si con esto no se llega a los objetivos.

## D56 — Armado de muestras: marco completo, Excel de tamaños y sorteo sistemático por CIIU

**Contexto.** Con la base grande, «Ver marco disponible» y aplicar un template tardaban varios segundos sin ninguna señal, y los usuarios volvían a hacer clic (pares de consultas en los logs). Los tamaños de una muestra con muchos estratos se tipeaban de a uno. El marco mostraba por estrato solo las empresas sorteables, sin decir cuántas se perdían ni por qué. Y había un solo método de sorteo, aleatorio simple. Ver `specs/SPEC_muestras_marco_excel_sistematico.md`, que reemplaza el requisito R3 de `SPEC_templates_sorteo_sin_telefono_formatos_csv.md`.

**Decisiones de Germán Araújo (24–25/11/2026).**

1. Se elimina la opción «Incluir empresas sin teléfono discable». Las empresas sin teléfono aparecen en el marco como **no sorteables** y nunca se sortean.
2. En el sorteo sistemático, el reemplazo de cada titular es **su vecino en la lista**.
3. La lista del sistemático se ordena por **CIIU completo**.

**Decisión.**

1. **Aviso de espera (R1).** `conEspera(control, texto, fn)` en `ui.js`:
   - deshabilita el control con un spinner y abre un modal que bloquea la pantalla, con un contador de segundos (a los 20 s agrega «La base es grande; puede tardar hasta 2 minutos»);
   - mientras está abierto, no deja lanzar otra consulta del armado;
   - si falla, muestra el mensaje del servidor (incluidos los 503 de D55) con «Cerrar».

   Lo usan:
   - «Ver marco disponible», en el asistente y en una muestra en borrador;
   - elegir un template (que ya trae el marco en la misma respuesta);
   - «Crear y sortear» y «Sortear»;
   - el Excel y los no sorteables.

   Si cambia un filtro o un estrato después de ver el marco, el resultado queda marcado «Volvé a consultar el marco» y no se puede sortear ni bajar el Excel hasta reconsultarlo.
2. **Marco completo (R3).**
   - **Cálculo.** `calcular_marco` calcula los estratos sobre **todo el universo**: las empresas que cumplen los filtros, sorteables o no. Por estrato devuelve `total`, `sorteables`, `no_sorteables` y `motivos`. Una empresa con dos motivos cuenta en los dos, pero una sola vez en no sorteables.
   - **Compatibilidad.** `disponibles` queda como sinónimo de `sorteables`.
   - **Sorteo.** El sorteo usa el mismo cálculo y congela en el snapshot solo las sorteables.
   - **Las etiquetas se calculan sobre el universo.** Es un cambio para los sorteos nuevos: con «Agrupar en Otros los de menos de N» o «los N más frecuentes» cuenta el total del estrato, no solo sus sorteables. Las muestras ya sorteadas no cambian, porque «Verificar reproducibilidad» usa las etiquetas congeladas.
   - **No sorteables.** «Descargar no sorteables» (`POST /muestras/marco/no-sorteables.csv`) lista esas empresas con su estrato y su motivo. El motivo «sin teléfono del origen elegido» es el filtro de origen.
3. **Sin «Incluir empresas sin teléfono».**
   - `criterios.validar` descarta `incluir_sin_telefono`. Si venía, avisa («La opción "Incluir empresas sin teléfono" ya no existe: las empresas sin teléfono no se sortean») al aplicar un template y al ver el marco.
   - Un template la pierde al guardarse.
   - Una muestra en borrador la muestra como aviso en su detalle y se sortea sin ella.
   - Las muestras ya sorteadas no se tocan: el detalle sigue diciendo cuántas empresas sin teléfono entraron, y la verificación usa el snapshot.
   - La regla de Configuración «Excluir empresas sin teléfono discable» es la única que decide.
   - Consecuencia: «Enriquecer las sin teléfono de una muestra» ya no encuentra empresas salvo con esa regla apagada. La salida prevista es el CSV de no sorteables; la pregunta abierta de la spec (un botón «Enriquecer las sin teléfono de este marco») queda para otra spec.
4. **Excel de tamaños (R2, con `openpyxl`).**
   - **Endpoints.**
     - `POST /muestras/marco/tamanos.xlsx` arma el Excel con los criterios del asistente, aunque la muestra todavía no exista.
     - `GET /muestras/{id}/tamanos.xlsx` lo arma para una muestra; si está sorteada, con los números del sorteo y solo de lectura.
     - `POST /muestras/tamanos/importar` **no guarda**: devuelve `{tamanos, avisos, errores, importados}` y la pantalla los vuelca en la tabla.
   - **Hoja «Tamaños».**
     - Columnas: Estrato, Total, Sorteables y No sorteables (fórmula).
     - Titulares y Reemplazos editables; son las únicas celdas desbloqueadas.
     - «¿Alcanza?» y, como P1, «Tamaño proporcional sugerido», las dos con fórmulas.
     - Una fila de totales.
     - Protegida **sin contraseña**.
     - `fullCalcOnLoad`, para que Excel y LibreOffice calculen al abrir (verificado con LibreOffice).
   - **Otras hojas.** «Instrucciones» con los criterios resumidos, y «_meta» oculta con estudio, muestra, versión, método y un hash de los filtros y estratos.
   - **Lectura.** La importación lee por nombre de columna. Reglas:
     - estrato que no está en el marco: se ignora, con aviso;
     - estrato del marco que no está en el Excel: queda con el valor de la pantalla, con aviso;
     - celda vacía: 0;
     - negativo, decimal o texto: error solo en esa fila;
     - no alcanza: se importa, con aviso;
     - hash distinto: aviso;
     - sin la hoja o sin la columna Estrato: se rechaza.

     Se aceptan números escritos como texto si son solo dígitos.
5. **Sorteo sistemático por CIIU (R4).** `criterios.metodo` puede ser `aleatorio` o `sistematico_ciiu`. Solo se guarda si es sistemático, así los criterios de las muestras viejas no cambian; va junto con `orden_sistematico = ["ciiu"]` (P2). `sortear_snapshot` despacha a `sortear_aleatorio` (el de siempre, sin cambios) o a `sortear_sistematico`, una función pura que trabaja estrato por estrato:
   1. **Orden.** Por CIIU completo; las empresas sin CIIU al final; los empates, por `sha256(semilla:empresa_id)`.
   2. **Titulares.** Con `n < N`, arranque `a = sha256(semilla:estrato:arranque) mod N` y posiciones `floor((a + i·N) / n)`, en aritmética entera, sin flotantes. Con `n ≥ N`, todas son titulares.
   3. **Reemplazos.** El de cada titular es la siguiente empresa libre de la lista, en círculo. Los titulares toman reemplazo en el orden `sha256(semilla:titular_id)`, así liberar «los próximos M» no favorece los CIIU bajos. Con `r > n` se da otra vuelta.
   4. **Una por grupo económico.** Si en una posición hay una empresa de un grupo ya usado, se toma la siguiente libre de otro grupo. Primero los titulares de todos los estratos y después los reemplazos.
   5. **Salida.** Titulares `1…n` en el orden de la lista; reemplazos `n+1…`.
   - **Vecino.** `muestra_item.reemplaza_a` guarda la empresa del titular; la lista de ítems muestra «Vecino de …».
   - **Liberación.** Se sigue liberando por estrato y en orden. Además, como P1, **Liberar su reemplazo** sobre un titular (`POST /muestras/{id}/liberar-vecino`).
   - **Snapshot.** Todos los sorteos nuevos, con los dos métodos, congelan el CIIU (`marco_snapshot_item.ciiu`, y `marco_snapshot.ciiu_congelado = true`). `verificar` usa el método guardado y el CIIU congelado; un sistemático sin CIIU congelado da `no_verificable`.
   - **Validación.** Con sistemático, un estrato con 0 titulares no puede tener reemplazos (422).
6. **Migración `0022`.** Columnas nuevas y nulas (`marco_snapshot_item.ciiu`, `marco_snapshot.ciiu_congelado`, `muestra_item.reemplaza_a`), sin reescribir datos.

**Riesgos aceptados.**
- El sistemático con pocas empresas por estrato da un intervalo chico y los reemplazos quedan pegados a los titulares; es lo que se pidió («vecino»).
- El cálculo de etiquetas sobre todo el universo puede tardar más en la base grande. Medido con 200.000 empresas sintéticas en Postgres local: «Ver marco disponible» tarda entre 1,4 y 2,2 s, y el Excel 1,4 s. Las rutas del marco tienen 120 s como límite (D55). Si en la `db-f1-micro` igual se pasa, se cuenta por estrato en SQL con la disponibilidad guardada.

**Descartado.**
- Otras variables de orden (P2).
- Asignar tamaños dentro de la pantalla (proporcional o Neyman): el Excel trae una sugerencia proporcional como ayuda.
- Botón de cancelar en el aviso de espera: la consulta sigue en el servidor igual.

## D57 — Enriquecimiento: Brave sin país, errores visibles y búsqueda web con Claude

**Contexto.** En la corrida #2 («4 Cabezas SAS») el paso Brave Search terminó en «error». La causa era `country=uy`: Brave respondió **HTTP 422** (`VALIDATION`, `loc: ["query","country"]`) porque Uruguay no está en su lista de países. La pantalla mostraba «error» sin el motivo, que solo se veía con SQL. Además, una empresa sin sitio en Places ni en Brave terminaba «sin resultado» sin otro intento. Ver `specs/SPEC_brave_pais_y_errores_visibles.md`.

**Decisión.**

1. **Parámetros de Brave (B1).** Son constantes en `proveedores.py`, con el enlace a la referencia de la API (`api-dashboard.search.brave.com/app/documentation/web-search/query`):
   - `BRAVE_PAIS = "ALL"`. Sin `country`, Brave usa `US`, así que se manda explícito. La consulta ya lleva «Uruguay» y la localidad.
   - `search_lang = "es"` **se mantiene**. El 422 del 26/11 rechazó solo `country`, y la validación de Brave lista todos los campos inválidos de un pedido.
   - `ui_lang` **no se manda**. Desde este entorno no se pudo leer la referencia (el dominio de la documentación está bloqueado) ni confirmar que `es-UY` esté admitido, y sin él Brave responde igual.
2. **El motivo del proveedor en el error (B2).**
   - **Detalle.** `detalle_error(respuesta, clave)` arma el texto:
     - Brave: `loc: msg` de cada error de validación (por ejemplo, «country: Input should be …»), o si no, `detail`;
     - Google y Anthropic: `error.message`.
     - Cambia la clave por `***` si aparece, y recorta a 300 caracteres.
   - **Mensajes.** Los errores de Places y Brave quedan como «Brave Search respondió 422: country: Input should be …». Los de Claude pasan por `error_claude`, que agrega el detalle del SDK.
   - **429 de Brave.** Se reintenta **una vez** después de 1,1 s. Solo se cobra el pedido que respondió bien: la reserva se hace una vez por paso.
3. **El motivo en la pantalla (B3).**
   - **API.** `GET /enriquecimiento/{id}` agrega `errores`: por proveedor, `[{motivo, n}]` agrupados, del más frecuente al menos. Sale del `detalle->>'error'` de los pasos con resultado «error».
   - **Pasos.** Debajo de cada fila con error va el motivo más frecuente con su cantidad; los demás, al pasar el mouse.
   - **Empresas.**
     - Una empresa que terminó sin teléfono y con algún paso en error queda con resultado **«error»** (antes, «sin resultado»), con la lista de errores en su salida.
     - El chip muestra los motivos en el `title`.
     - Aparece la pestaña «Con error» y el resumen de la corrida agrega `con_error`.
     - La tasa de éxito cuenta estas empresas como intentadas.
4. **Paso 5: búsqueda web con Claude (B4).**
   - **Cuándo.** Al final de la cascada, solo si la empresa sigue sin teléfono discable, el proveedor `claude_web` está activo y hay clave de Claude. Usa la misma clave (`empresas-anthropic-key`) y el modelo configurado.
   - **Llamada.** `claude_buscar_web` usa la herramienta de búsqueda web del servidor de Anthropic, con `max_uses` = búsquedas máximas (por defecto 3) y `user_location` en Uruguay (`country: "UY"`, `America/Montevideo`).
     - **Versión.** Con Haiku, `web_search_20250305` (la básica); con los demás modelos, `web_search_20260209`, con filtrado dinámico.
     - **Pausas.** Si el servidor corta su bucle (`stop_reason = pause_turn`), se continúa hasta 4 veces, sumando tokens y búsquedas.
     - **Respuesta.** Las instrucciones piden un JSON (`telefonos` con su `url`, `web`, `email`, `direccion`, `confianza`), vacío si no hay una fuente clara de **esa** empresa, y prohíben los datos personales.
   - **Verificación obligatoria** (`verificar_telefonos`, contra números inventados). Cada teléfono propuesto:
     - necesita su URL;
     - se baja esa página (una sola, sin seguir enlaces) y el número, normalizado, tiene que aparecer en ella, escrito de cualquier forma;
     - esa página solo se lee si su dirección es pública (`host_publico`): nunca una IP privada, local o de metadatos de la nube, tampoco después de una redirección, porque la URL la eligió el modelo a partir de páginas de terceros;
     - en un **directorio** (`cfg["directorios"]`), además, tiene que estar a menos de 300 caracteres de al menos la mitad de las palabras del nombre;
     - si es un celular junto al nombre de una persona, se descarta como dato personal.
     - Solo cuentan las respuestas con `confianza ≥ 0,5` y sin negativa del modelo.
     - Los descartados quedan en el detalle del paso como «no verificados», con la URL y el motivo y **sin el número**.
   - **Origen.**
     - Los teléfonos verificados entran con el origen nuevo **«Búsqueda web (Claude)»** (`claude_web`, migración `0023`). El vínculo guarda la URL en `telefono_vinculo_historia.detalle.url`, y la ficha muestra «página fuente» con el enlace.
     - Del mismo resultado también entran el email (solo genérico), la dirección y la web (si no es un directorio).
     - Se deshace como cualquier otra corrida.
   - **Detalle del paso** (`enriquecimiento_paso`, proveedor `claude_web`): búsquedas, tokens, propuestos, verificados, no verificados con sus motivos, URLs, confianza, la reserva y `excede_reserva`.
   - **Costo y topes.**
     - **Reserva.** Antes de llamar se reserva `búsquedas máximas × precio por búsqueda + costo de los tokens estimados` (30.000 de entrada y 2.000 de salida, con los precios de Claude). Si no alcanza el tope, la corrida se detiene «por el tope» sin llamar.
     - **Costo registrado.** Se registra el real: búsquedas usadas × precio + tokens reales. Si alguna vez superara la reserva, queda marcado `excede_reserva`.
     - **Estimación.** Suma este paso al máximo (todas las empresas) y al esperado (la fracción `1 − tasa de éxito de Places`), y lo muestra aparte: «Búsqueda web (Claude): hasta US$X».
   - **Configuración.** En Configuración → Enriquecimiento se agregan:
     - el interruptor «Búsqueda web con Claude», **apagado por defecto**;
     - las búsquedas máximas por empresa (1 a 10, por defecto 3);
     - el precio por búsqueda (por defecto US$0,01).

     Los tokens estimados se pueden cambiar por la API. Apagar Claude por clave inválida apaga también este paso.
5. **Migración `0023`.** Registra el origen `claude_web` (sistema, prioridad 920) y agrega `claude_web` al check de proveedor de `enriquecimiento_paso`. No reescribe datos.

**Riesgos aceptados.**
- La verificación lee la página con el mismo lector simple del paso 4: una página que arma los números con JavaScript no los muestra y el teléfono se descarta aunque sea real. Se prefiere perder alguno a aceptar uno inventado.
- Un número que aparece en la página citada puede ser de otra empresa del mismo directorio o grupo. La regla de cercanía al nombre en los directorios y la confianza mínima lo reducen, pero no lo eliminan.
- El costo real por empresa depende de cuánto texto devuelven las búsquedas. La reserva usa 30.000 tokens de entrada, que cubren lo medido en la documentación (10.000 a 30.000).

**Descartado.**
- `ui_lang=es-UY`, hasta poder confirmarlo en la referencia de Brave.
- Claude sin búsqueda web para datos de contacto: inventaría números.
- Brave o Claude en el descubrimiento de empresas nuevas (P2 de la spec): va en otra spec, después de medir el paso 5.

## D58 — Descubrimiento: qué aporta cada coincidencia

**Contexto.** En el preview de un lote de descubrimiento, una coincidencia mostraba los datos de Google Places y la empresa con la que coincidió, pero no qué agregaría «Completar la empresa». Muchas no aportan nada (si coincidió por teléfono, ya tiene ese teléfono), y se confirmaban a ciegas o se revisaba ficha por ficha. Después de confirmar solo había totales. Ver `specs/SPEC_descubrimiento_que_aporta.md`.

**Decisión.**

1. **Qué aporta (A1).** `descubrimiento.agregar_aportes` agrega a cada fila «coincide» una lista `aporta`, con un elemento por dato que aplica «Completar»:
   - **Teléfono:** `nuevo` (la empresa no tiene ese vínculo), `igual` (ya lo tiene) o `sin_dato` (Places no trajo uno discable).
   - **Sitio:** mismo dominio (`proveedores.dominio`) es `igual`; sin sitio vigente, `nuevo`; si no, `distinto`.
   - **Dirección:** la normalización de la regla `direccion` (`provisorias.direccion_normalizada`) y la similitud de trigramas con su umbral (0,85): `igual`, `nuevo` o `distinto`.
   - **Distinto → simulación.** Se agrega a la historia del campo una fila candidata (fuente `descubrimiento`, la confianza configurada, fecha actual) y se aplica `empresas.ganador`, la misma regla de supervivencia. Si gana, `reemplaza`; si no, `solo_historia`, con el motivo: «el vigente viene de la sala», «el vigente tiene más confianza (50 contra 30; viene de una carga)» o «es igual de confiable y más reciente».
   - **Place ID:** `nuevo`, `igual` o `distinto`. **No cuenta como aporte**: toda coincidencia que no estaba guardada lo trae, y si contara ninguna quedaría en «No aporta nada» (contradice el primer criterio de aceptación).
   - `aporta_algo` = hay algún `nuevo` o `reemplaza` en teléfono, sitio o dirección.
   - **Acción por defecto.** «Completar» solo si la regla es exacta **y** aporta algo; si no aporta, «No guardar» aunque la regla sea exacta. Las flexibles siguen en «No guardar» con el aviso «revisá».
   - **Rendimiento.** Los datos de las empresas coincidentes se precargan para todo el lote, con 4 consultas: vigentes y place ID, historia de sitio y dirección (`_CANDIDATOS_VARIAS`), vínculos con los teléfonos del lote, y la similitud de todos los pares de direcciones (`unnest` de dos arreglos). Un lote de 60 filas usa 4 consultas (test).
   - El resumen del lote agrega `aportan`.
2. **Pantalla (A2).**
   - Columna **Qué aporta**, entre «En la base» y «Qué hacer»:
     - chip verde para lo nuevo («Teléfono nuevo», «Sitio nuevo», «Dirección nueva»);
     - naranja para «distinto: reemplaza», con el valor actual y el de Places al pasar el mouse;
     - gris para «distinto: solo historia», con el motivo;
     - texto tenue «ya lo tiene» para los iguales;
     - «No aporta nada» arriba cuando no aporta.
   - Tarjeta **coinciden y aportan**.
   - **Filtro:** Todas · Nuevas · Coinciden y aportan · Coinciden sin aporte · Ya guardadas. Oculta filas sin quitarlas, así no se pierden las elecciones de «Qué hacer».
   - **Omitir las que no aportan** pone «No guardar» solo en las coincidencias sin aporte.
   - Un lote anterior a D58 (sin `aporta`) muestra «—» y el filtro «Coinciden» en lugar de los dos nuevos.
3. **Después de confirmar (A3).**
   - **Detalle.** `confirmar` guarda en `resultado.confirmado.detalle`, por cada empresa completada, `{i, empresa_id, telefono, web, direccion}`:
     - teléfono: `nuevo` o `ya_tenia`, según `vincular`;
     - sitio y dirección: `nuevo`, `igual`, `reemplazo` (cambió el vigente, según los `cambios` de `aplicar_valores`) o `historia`.
     - Se calcula con las mismas comparaciones que el preview, así la simulación y lo real se pueden contrastar (test con todos los casos).
   - **Pantalla.** La columna pasa a **Qué se agregó**: «Sin cambios» si no hubo nada nuevo ni reemplazado; «No se guardó» para las coincidencias omitidas.
   - **Aviso.** Suma «K empresas completadas sin cambios».
   - **Auditoría.** Guarda los conteos, sin el detalle.
4. **CSV del preview (P1).** `GET /descubrimiento/{id}/preview.csv` (separador `;`, UTF-8 con BOM):
   - los datos de Places, la empresa de la base, regla y similitud;
   - «Qué aporta» con las mismas etiquetas de la pantalla, la acción sugerida y, si el lote está confirmado, «Qué se agregó».
   - Botón **Descargar CSV** en el lote.
5. **Enlace en la ficha (P1).** En «Valores vigentes», un dato que vino de un descubrimiento o de un enriquecimiento enlaza al lote. Los teléfonos ya enlazaban al lote en la columna Origen.
6. **Sin migraciones.** Todo va en el JSON `resultado` del lote.

**Riesgos aceptados.**
- **Sitio o dirección «igual» con texto distinto.** Si el sitio o la dirección de Places es «igual» por dominio o similitud pero el texto es distinto, al completar se agrega igual a la historia y, si gana, el texto vigente cambia de forma (`http://x.com.uy` → `https://www.x.com.uy/`). Se informa «igual» porque el dato es el mismo. «Completar» sigue aplicando los mismos campos (fuera de alcance cambiarlo).
- **La simulación usa la hora del preview.** Si entre el preview y la confirmación entra un dato nuevo para esa empresa (una carga, la sala), lo real puede diferir de lo simulado. Por eso «Qué se agregó» muestra lo que pasó, no lo previsto.

**Descartado.**
- Elegir dato por dato qué completar, y aplicar departamento y localidad al completar (P2 de la spec).
- La misma columna en el enriquecimiento (P2).

## D59 — Muestras: lista de exclusión de teléfonos

**Contexto.** A veces una muestra no tiene que llamar a ciertos números: los que se usaron en otro estudio fuera del sistema, los que pidió un cliente o una lista de «no llamar». No había forma de cargarlos en el armado: había que sortear y después buscar y borrar ítems a mano, lo que además rompía la limpieza del sorteo. Ver `specs/SPEC_muestras_lista_exclusion_telefonos.md`.

**Decisiones de Germán Araújo.**
- Si **cualquiera** de los teléfonos de una empresa está en la lista, se excluye la empresa entera (no solo el número).
- La lista se guarda con la muestra y con los templates.
- En el marco, las empresas excluidas aparecen como **no sorteables**, con el motivo «en lista de exclusión».

**Decisión.**

1. **Lectura del archivo (L1).** `listas_exclusion.leer`:
   - `.xlsx` (openpyxl, solo lectura), `.xls` (xlrd, dependencia nueva) o `.csv` (`;` o `,`, con la misma decodificación que las cargas). Primera hoja.
   - **Columna:** la que se llama teléfono, número, tel o celular, sin mayúsculas ni tildes; si ninguna, la primera. Si la primera fila ya es un número válido, se toma como dato (archivo sin encabezado).
   - **Normalización:** `telefonos.normalizar`, la misma regla que las cargas. Antes, las celdas numéricas pasan a texto sin decimales ni notación científica (`99123456.0`, `9.9123456E+07` → `99123456`), y a un número de 8 dígitos que empieza con 9 se le agrega el 0. Se guarda el E.164; vale todo número que la regla normaliza (fijo, celular, especial o internacional).
   - **Conteos:** filas leídas (sin el encabezado ni las vacías), números válidos sin repetir, inválidos (fila, valor y motivo de `normalizar`; no se guardan), **repetidos = números que aparecen más de una vez** (el ejemplo de la spec, tres formas del mismo celular, da 1) y además `filas_repetidas` (las filas de más), para que cierre la cuenta: filas = válidos + inválidos + filas de más.
   - **Límites:** 10 MB (413) y 100.000 números (413). Un archivo sin ningún número válido se rechaza (422).
2. **Guardado (L2).** Migración `0024_listas_exclusion.sql`:
   - `lista_exclusion` (`id`, `nombre`, `archivo`, `n_numeros`, `n_invalidos`, `n_repetidos`, `n_filas`, `creada`, `creada_por`) y `lista_exclusion_numero` (`lista_id`, `e164`), clave (`lista_id`, `e164`), índice por `e164`, borrado en cascada. Los números se insertan con `COPY`.
   - **Inmutables:** subir otro archivo crea otra lista. Solo el nombre se puede cambiar (`PATCH`, auditado).
   - **Criterios:** `criterios.listas_exclusion = [id, …]`, validado en `criterios.validar` como el resto: una lista que no existe se rechaza (422) o, al aplicar un template, se saca con el aviso «Se quitó la lista de exclusión #N: ya no existe». La clave se guarda solo si hay listas: los criterios de las muestras viejas no cambian. Los templates la guardan (`CLAVES_PASOS`).
   - **Borrado:** no se puede mientras la use una muestra (de cualquier estado) o un template; el 409 nombra cuáles (hasta 3 de cada uno y «y N más»). Si la muestra se borra, la lista queda libre.
   - **Endpoints** (rol jefe, como crear una muestra): `POST /listas-exclusion` (multipart, con `nombre` opcional), `GET /listas-exclusion` (P1, para elegir una ya subida), `GET /listas-exclusion/{id}` (conteos y usos, sin los números), `PATCH` (nombre), `DELETE`, `GET /listas-exclusion/{id}/numeros.csv` (E.164 y formato nacional).
   - **Muestra en borrador:** `PUT /muestras/{id}/listas-exclusion` cambia solo esa clave de los criterios (409 si ya se sorteó).
   - **Auditoría:** `lista_exclusion.crear` (nombre, archivo y conteos), `lista_exclusion.renombrar`, `lista_exclusion.borrar` y `muestra.listas_exclusion` (ids). **Nunca los números** (test).
3. **Exclusión (L3).** Regla nueva `lista_exclusion` en `calcular_marco`, junto a `_filtro_origen`, así vale para el marco, «Descargar no sorteables», el Excel de tamaños y el sorteo:
   - **Una consulta por armado**, desde los números de las listas hacia los vínculos: `lista_exclusion_numero → telefono (e164) → telefono_vinculo`. Cuenta **cualquier vínculo**, en cualquier estado (también «no corresponde», «intermediario», «inexistente»). Las empresas que devuelve y están en el universo suman la regla a sus bloqueos.
   - Se usa la consulta desde las listas y no `v.empresa_id = ANY(universo)` como proponía la spec: con el universo de toda la base, el arreglo de 193.000 ids pesa más que la consulta. Con 193.000 empresas, 250.000 vínculos y una lista de 100.000 números tarda 0,4 s (límite: 5 s).
   - **Al ver el marco y al sortear** se recalcula: si entre una cosa y la otra se vincula un número de la lista a otra empresa, esa también queda afuera.
   - **Sorteo:** las excluidas no entran al snapshot, así que «Verificar reproducibilidad» no cambia. `resultado.exclusiones.lista_exclusion` dice cuántas empresas excluyó y `resultado.listas_exclusion`, qué listas (id, nombre, cantidad de números).
4. **Pantalla (L4).**
   - **Paso 1** (y la edición de templates): sección **Excluir empresas con estos teléfonos** con **Subir lista (Excel o CSV)**, **Elegir una lista existente** (P1: nombre, cantidad, fecha y quién la subió), un chip por lista (descargar ⬇, renombrar ✎, quitar ×) y el recuadro con el resultado de la subida y **Ver inválidos**. Mientras se lee, el aviso de espera «Leyendo la lista…». Agregar o quitar una lista marca el marco como desactualizado.
   - **Marco:** el motivo «en lista de exclusión» (en `sorteo.js` y `ui.js`) y, si excluyó a alguien, **Qué empresas excluyen las listas** (P1): CSV con RUT, razón social, estrato, el número que coincidió y la lista (`POST /muestras/marco/excluidas-por-lista.csv`).
   - **Resumen de criterios** (muestras y templates): «excluye empresas con teléfonos de: lista A (1.234 números), lista B (56 números)». El Excel de tamaños agrega la misma línea.
   - **Detalle de la muestra:** «Excluidas por lista: N empresas» con cada lista y su enlace para bajar los números; en **borrador**, una tarjeta con la misma sección para cambiar las listas antes de sortear.
   - **Templates de sorteo:** una tabla **Listas de exclusión de teléfonos** para bajar los números o borrar una lista.

**Riesgos aceptados.**
- **Un número compartido excluye a muchas empresas.** Un intermediario (un estudio contable, una central) vinculado a varias empresas las excluye a todas, porque cuenta cualquier vínculo. Es lo que se decidió («cualquiera de sus teléfonos, en cualquier estado»); el recuadro de la subida dice a cuántas empresas están vinculados los números y el CSV de excluidas lo muestra empresa por empresa.
- **Un número que no está en la base no excluye a nadie hoy**, pero sí a la empresa a la que se le vincule antes del sorteo (la regla se recalcula al sortear).
- **La lista no se versiona por muestra:** como es inmutable, la muestra guarda solo el id. Mientras una muestra la use, no se puede borrar.

**Descartado.**
- Excluir solo el número y seguir sorteando la empresa con sus otros teléfonos (decisión de Germán).
- Excluir por RUT o razón social, una lista global de «no llamar» y listas de inclusión (P2 de la spec).

## Preguntas abiertas que heredan del PRD

| Pregunta | Quién | Impacto en lo construido |
| --- | --- | --- |
| ¿Cuántos meses de enfriamiento? | Dirección | Solo un parámetro (D30) |
| ¿Qué padrón o directorio se usa como semilla y con qué licencia? | Dirección + legal | Cada carga registra su licencia |
| ¿Hay que inscribir la base ante la URCDP? | Legal | No bloquea construir; sí operar |
| ¿Qué destinos del CDR son internos? | Coordinación de campo | Lista inicial en `fase0/datos/destinos_internos.csv`; se edita en la configuración |
