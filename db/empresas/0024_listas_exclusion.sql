-- 0024_listas_exclusion.sql — SPEC_muestras_lista_exclusion_telefonos (D59)
-- Listas de teléfonos subidas en Excel o CSV para excluir empresas del sorteo de una muestra. Las listas son
-- inmutables: subir otro archivo crea una lista nueva, así una muestra o un template que la usa no cambia por debajo.
-- La muestra y el template la referencian en criterios.listas_exclusion = [id, …].
SET search_path TO empresas, public;

CREATE TABLE IF NOT EXISTS lista_exclusion (
  id           serial PRIMARY KEY,
  nombre       text NOT NULL,                 -- el del archivo, editable
  archivo      text,                          -- nombre original del archivo
  n_numeros    int NOT NULL DEFAULT 0,        -- números válidos, sin repetir
  n_invalidos  int NOT NULL DEFAULT 0,
  n_repetidos  int NOT NULL DEFAULT 0,        -- repetidos dentro del archivo
  n_filas      int NOT NULL DEFAULT 0,        -- filas leídas (sin el encabezado ni las vacías)
  creada       timestamptz NOT NULL DEFAULT now(),
  creada_por   text NOT NULL
);

CREATE TABLE IF NOT EXISTS lista_exclusion_numero (
  lista_id int NOT NULL REFERENCES lista_exclusion(id) ON DELETE CASCADE,
  e164     text NOT NULL,
  PRIMARY KEY (lista_id, e164)
);
CREATE INDEX IF NOT EXISTS lista_exclusion_numero_e164 ON lista_exclusion_numero(e164);
