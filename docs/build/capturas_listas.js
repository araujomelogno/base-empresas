// Capturas de SPEC_muestras_lista_exclusion_telefonos (D59): subir una lista en el paso 1, el recuadro con el resultado y los
// inválidos, el marco con el motivo «en lista de exclusión», el informe del sorteo, una muestra en borrador y la tabla de
// listas en Templates. Crea una lista «Estudio anterior» por la API y sortea una muestra en el estudio ESTUDIO.
//   BASE=http://localhost:8080 ESTUDIO=1 LISTA=no_llamar_cliente.xlsx OTRA=estudio_anterior.xlsx \
//     node docs/build/capturas_listas.js docs/manual/img
const fs = require('fs');
const { chromium } = require('playwright');
const OUT = process.argv[2], BASE = process.env.BASE || 'http://localhost:8080', ESTUDIO = process.env.ESTUDIO || '1';
const LISTA = process.env.LISTA, OTRA = process.env.OTRA;

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1500, height: 1000 }, deviceScaleFactor: 1.5, locale: 'es-UY', acceptDownloads: true });
  const p = await ctx.newPage();
  const errores = [];
  p.on('pageerror', e => errores.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errores.push(m.text()); });
  const w = (ms = 900) => p.waitForTimeout(ms);
  const sinToasts = () => p.evaluate(() => document.querySelectorAll('.toast').forEach(t => t.remove()));
  const ir = async (ruta, ms = 1500) => { await p.goto(`${BASE}/#/inicio`); await w(400); await p.goto(`${BASE}/#/${ruta}`); await w(ms); };
  const H = { 'X-Dev-User': 'jefe@equipos.com.uy' };
  await p.route('**/js/config.js', r => r.fulfill({ contentType: 'application/javascript',
    body: 'window.APP_CONFIG = { firebaseConfig: {}, authMode: "dev", apiBase: "/api", tz: "America/Montevideo" };' }));
  await p.goto(BASE); await w(600);
  await p.fill('#login-user', 'jefe@equipos.com.uy'); await p.click('#login-btn'); await w(1200);

  // Una lista ya subida (para «Elegir una lista existente»)
  const otra = await (await p.request.post(`${BASE}/api/listas-exclusion`, { headers: H, multipart: {
    archivo: { name: 'estudio_anterior.xlsx', mimeType: 'application/octet-stream', buffer: fs.readFileSync(OTRA) },
    nombre: 'Estudio anterior (oct. 2026)' } })).json();
  console.log('lista por la API:', otra.id, otra.nombre, otra.n_numeros);

  // 88 · Paso 1: subir la lista y el recuadro con el resultado
  await ir(`estudios/${ESTUDIO}/nueva-muestra`, 2000);
  await p.setInputFiles('[data-lista-archivo]', LISTA); await w(2500);
  const paso1 = p.locator('.card', { has: p.locator('#m-listas') });
  console.log('resultado:', (await p.locator('[data-lista-resultado]').innerText()).replace(/\s+/g, ' '));
  await p.locator('#m-listas').screenshot({ path: `${OUT}/88-lista-subida.png` });
  // 89 · Ver inválidos y elegir además la lista existente
  await p.click('[data-lista-resultado] summary'); await w(400);
  await p.locator('#m-listas').screenshot({ path: `${OUT}/89-lista-invalidos.png` });
  await p.selectOption('[data-lista-elegir]', String(otra.id)); await w(500);
  console.log('chips:', (await p.locator('#m-listas .chips').innerText()).replace(/\s+/g, ' '));

  // 90 · El marco: no sorteables por «en lista de exclusión»
  await p.click('#m-marco'); await w(2500);
  console.log('marco:', (await p.locator('#m-marco-res').innerText()).replace(/\s+/g, ' '));
  await paso1.screenshot({ path: `${OUT}/90-lista-chips.png` });
  await p.locator('#m-marco-res').screenshot({ path: `${OUT}/91-marco-lista-exclusion.png` });
  const [csv] = await Promise.all([p.waitForEvent('download'), p.click('#m-excluidas-lista')]);
  console.log('csv de excluidas:', csv.suggestedFilename(), fs.readFileSync(await csv.path(), 'utf8').split('\n').length - 2, 'filas');

  // 92 · Sortear y el informe del sorteo
  await p.fill('#m-n-todos', '3'); await p.fill('#m-r-todos', '1'); await p.click('#m-aplicar');
  await p.fill('#m-nombre', 'Ola 2 sin clientes'); await p.click('#m-sortear'); await w(600);
  await p.click('.modal-box .btn-orange'); await w(3500); await sinToasts();
  const informe = p.locator('.card', { hasText: 'No sorteables al sortear' });
  console.log('informe:', (await informe.innerText()).replace(/\s+/g, ' ').slice(0, 400));
  await informe.screenshot({ path: `${OUT}/92-sorteo-excluidas-por-lista.png` });
  const muestraId = p.url().split('/').pop();
  const v = await (await p.request.post(`${BASE}/api/muestras/${muestraId}/verificar`, { headers: H })).json();
  console.log('verificar:', v.resultado);

  // 93 · Una muestra en borrador: las listas se cambian en el detalle
  const borrador = await (await p.request.post(`${BASE}/api/muestras`, { headers: H, data: { estudio_id: +ESTUDIO,
    nombre: 'Ola 3 (borrador)', criterios: { n_por_estrato: 5, listas_exclusion: [otra.id] } } })).json();
  await ir(`muestras/${borrador.id}`, 2000);
  await p.locator('.card', { has: p.locator('#mu-listas') }).screenshot({ path: `${OUT}/93-borrador-listas.png` });

  // 94 · Templates: la tabla de listas y el borrado de una lista en uso
  await ir('templates', 1500);
  const tabla = p.locator('.card', { hasText: 'Listas de exclusión de teléfonos' });
  await tabla.locator(`[data-lborrar="${otra.id}"]`).click(); await w(400);
  await p.click('.modal-box .btn-danger'); await w(1200);
  console.log('al borrar:', (await p.locator('.toast').last().innerText()).replace(/\s+/g, ' '));
  await sinToasts();
  await tabla.screenshot({ path: `${OUT}/94-templates-listas.png` });

  console.log('errores de la página:', errores.length ? errores : 'ninguno');
  await b.close();
})();
