// ════════════════════════════════════════════════════════════════
//  Utilidades de interfaz (mismo estilo que la app de fichaje)
// ════════════════════════════════════════════════════════════════
import * as api from './api.js';

export const TZ = (window.APP_CONFIG || {}).tz || 'America/Montevideo';
export const $ = (sel, ctx = document) => ctx.querySelector(sel);
export const $$ = (sel, ctx = document) => [...ctx.querySelectorAll(sel)];
export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const main = () => document.getElementById('main');

export function initials(name, email) {
  const src = (name || email || '?').trim();
  const parts = src.split(/[\s.@]+/).filter(Boolean);
  return (parts.length >= 2 ? parts[0][0] + parts[1][0] : src.slice(0, 2)).toUpperCase();
}

export function toast(msg, type = '') {
  const w = document.getElementById('toast-wrap');
  const t = document.createElement('div');
  t.className = 'toast ' + type;
  t.innerHTML = `<span>${type === 'ok' ? '✅' : type === 'err' ? '⚠️' : 'ℹ️'}</span><span>${esc(msg)}</span>`;
  w.appendChild(t);
  setTimeout(() => { t.style.opacity = '0'; t.style.transform = 'translateY(8px)'; t.style.transition = 'all .25s'; setTimeout(() => t.remove(), 260); }, 4200);
}

export const num = (n) => (n === null || n === undefined || n === '') ? '—' : Number(n).toLocaleString('es-UY');
export const pct = (a, b) => b ? (100 * a / b).toLocaleString('es-UY', { maximumFractionDigits: 1 }) + '%' : '—';
export function fecha(s) {
  if (!s) return '—';
  const d = new Date(s.length === 10 ? s + 'T12:00:00' : s);
  return d.toLocaleDateString('es-UY', { timeZone: TZ, day: '2-digit', month: '2-digit', year: 'numeric' });
}
export function fechaHora(s) {
  if (!s) return '—';
  return new Date(s).toLocaleString('es-UY', { timeZone: TZ, day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' });
}
export const rutFmt = (r) => r && r.length === 12 ? `${r.slice(0, 2)}.${r.slice(2, 5)}.${r.slice(5, 8)}.${r.slice(8, 11)}-${r[11]}` : (r || '');

const ETIQUETAS = {
  sin_verificar: 'sin verificar', no_corresponde: 'no corresponde', en_curso: 'en curso', fuera_de_marco: 'fuera de marco',
  no_contactable: 'no contactable', en_proceso: 'en proceso', naturaleza_excluida: 'naturaleza excluida', no_llamar: 'no llamar',
  muestra_activa: 'en muestra activa', sin_telefono_discable: 'sin teléfono discable', enfriamiento: 'enfriamiento',
  actualizar_candidata: 'actualizó candidata', no_disponible: 'no disponible',
  vinculo: 'estado de vínculo teléfono–empresa', estado_parte: 'estado de la parte', tel_alt_nuevo: 'teléfono alternativo nuevo',
  tel_usado_nuevo: 'teléfono usado nuevo', tel_usado_verificado: 'teléfono usado verificado', tel_alt_verificado: 'teléfono adicional verificado',
  contacto_telefono: 'contacto relacionado con el número', atributos_contacto: 'atributos de contacto', contacto_nuevo: 'contacto nuevo', empresa_cerrada: 'empresa marcada cerrada',
  calidad_sin_telefono: 'calidad informada sin teléfono usado', intermediario_confirmado: 'intermediario confirmado por la sala',
  ultimo_contacto_efectivo: 'último contacto efectivo actualizado', total_excluidas: 'total excluidas (sin repetir)',
  baja: 'dada de baja', cerrada: 'empresa cerrada', filtro_origen: 'filtro de origen del teléfono', lista_exclusion: 'en lista de exclusión',
  descartada: 'descartada', deshecha: 'deshecha', sin_dato: 'sin dato', cancelada: 'cancelada', trabada: 'trabada',
};
// Etiquetas por tipo de objeto: un mismo valor puede significar cosas distintas según la entidad
// (por ejemplo «cerrada» en una empresa y en una muestra). Si el tipo no tiene etiqueta para ese
// valor, se usa la global. La clase CSS (el color) sigue siendo est-<estado>.
const ETIQUETAS_POR_TIPO = {
  muestra: { borrador: 'borrador', activa: 'muestra activa', cerrada: 'muestra cerrada' },
  empresa: { activa: 'activa', cerrada: 'empresa cerrada', desconocida: 'desconocida' },
};
export const etiqueta = (s, tipo) => (tipo && (ETIQUETAS_POR_TIPO[tipo] || {})[s]) || ETIQUETAS[s] || String(s ?? '').replace(/_/g, ' ');
export const est = (s, texto, tipo) => `<span class="est est-${esc(s)}">${esc(texto ?? etiqueta(s, tipo))}</span>`;
// Estado de un objeto con su etiqueta por contexto: estDe('muestra', m.estado)
export const estDe = (tipo, s) => est(s, undefined, tipo);

export function pageHeader(titulo, acento, sub, acciones = '') {
  return `<div class="page-header"><div class="accent-bar"></div>
    <div class="header-row"><div><h2>${esc(titulo)} <span class="accent">${esc(acento || '')}</span></h2><p>${sub || ''}</p></div>
    <div class="gap" id="ph-actions">${acciones}</div></div></div>`;
}

export function stats(items) {
  // [valor, etiqueta, clase, enlace opcional]: con enlace, el indicador lleva a la lista que cuenta
  return `<div class="stat-grid">${items.map(([v, l, cls, href]) => {
    const tag = href ? 'a' : 'div';
    return `<${tag} class="stat ${cls || ''}${href ? ' stat-link' : ''}"${href ? ` href="${esc(href)}"` : ''}><div class="stat-num mono">${typeof v === 'number' ? num(v) : esc(v ?? '—')}</div><div class="stat-label">${esc(l)}</div></${tag}>`;
  }).join('')}</div>`;
}

export function tabla(cols, filas, vacio = 'Sin datos') {
  if (!filas.length) return `<div class="empty-state"><span class="ei">🗂️</span>${esc(vacio)}</div>`;
  return `<div class="table-wrap"><table><thead><tr>${cols.map(c => `<th class="${c.cls || ''}">${esc(c.t)}</th>`).join('')}</tr></thead>
    <tbody>${filas.map((f, i) => `<tr ${f.__tr || ''}>${cols.map(c => `<td class="${c.cls || ''}">${c.f ? c.f(f, i) : esc(f[c.k])}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
}

export function card(titulo, cuerpo, acciones = '', tight = false) {
  return `<div class="card"><div class="card-header"><div class="card-header-title">${esc(titulo)}</div><div class="gap">${acciones}</div></div>
    <div class="card-body ${tight ? 'tight' : ''}">${cuerpo}</div></div>`;
}

export function cargando(el = main()) { el.innerHTML = `<div class="center-screen" style="min-height:40vh"><div class="spinner"></div></div>`; }

export function errorEn(el, e) {
  el.innerHTML = `<div class="alert alert-error">⚠️ ${esc(e.message || e)}</div>`;
}

// ── Modal ──
export function modal({ titulo, cuerpo, acciones = [], ancho }) {
  return new Promise((resolve) => {
    const b = document.createElement('div');
    b.className = 'modal-backdrop';
    b.innerHTML = `<div class="modal-box" style="${ancho ? `max-width:${ancho}px` : ''}"><div class="modal-head"><div class="modal-title">${esc(titulo)}</div>
      <button class="modal-close" data-x>×</button></div><div class="modal-body">${cuerpo}</div>
      <div class="modal-foot">${acciones.map((a, i) => `<button class="btn ${a.cls || 'btn-outline'}" data-i="${i}">${esc(a.t)}</button>`).join('')}</div></div>`;
    document.body.appendChild(b);
    const cerrar = (v) => { b.remove(); resolve(v); };
    b.querySelector('[data-x]').onclick = () => cerrar(null);
    b.onclick = (e) => { if (e.target === b) cerrar(null); };
    b.querySelectorAll('[data-i]').forEach(btn => btn.onclick = async () => {
      const a = acciones[+btn.dataset.i];
      if (!a.fn) return cerrar(a.valor ?? null);
      btn.disabled = true;
      try {
        const v = await a.fn(b);
        if (v !== false) cerrar(v ?? true);
      } catch (e) { toast(e.message, 'err'); } finally { btn.disabled = false; }
    });
    const primero = b.querySelector('input, select, textarea');
    if (primero) setTimeout(() => primero.focus(), 30);
  });
}

// D56 (R1): una consulta larga del armado de muestras. Deshabilita el control (con spinner), abre un modal que
// bloquea la pantalla con un contador de segundos y no deja lanzar otra consulta hasta que termine. Si falla, el
// modal muestra el mensaje del servidor con «Cerrar». Devuelve el resultado, o undefined si falló o si ya había
// otra consulta en curso.
let _enEspera = false;
export function hayEspera() { return _enEspera; }
export async function conEspera(control, texto, fn) {
  if (_enEspera) return undefined;
  _enEspera = true;
  const boton = control && control.tagName === 'BUTTON' ? control : null;
  const antes = boton ? boton.innerHTML : null;
  if (control) control.disabled = true;
  if (boton) boton.innerHTML = `<span class="spinner spinner-sm"></span>${esc(boton.textContent)}`;
  const b = document.createElement('div');
  b.className = 'modal-backdrop espera';
  b.innerHTML = `<div class="modal-box" style="max-width:460px" role="alertdialog" aria-live="polite"><div class="modal-body">
    <div class="gap" style="justify-content:flex-start;gap:0.75rem"><span class="spinner" style="margin:0;flex:none"></span><strong>${esc(texto)}</strong></div>
    <div class="small muted mt"><span data-seg>0</span> s</div><div class="small mt" data-largo></div></div></div>`;
  document.body.appendChild(b);
  const t0 = Date.now();
  const reloj = setInterval(() => {
    const s = Math.floor((Date.now() - t0) / 1000);
    b.querySelector('[data-seg]').textContent = s;
    if (s >= 20) b.querySelector('[data-largo]').textContent = 'La base es grande; puede tardar hasta 2 minutos.';
  }, 500);
  try {
    const r = await fn();
    clearInterval(reloj);
    b.remove();
    return r;
  } catch (e) {
    clearInterval(reloj);
    b.querySelector('.modal-box').innerHTML = `<div class="modal-head"><div class="modal-title">No se pudo completar</div></div>
      <div class="modal-body"><div class="alert alert-error"><span>${esc(e.message || String(e))}</span></div></div>
      <div class="modal-foot"><button class="btn btn-orange" data-cerrar>Cerrar</button></div>`;
    await new Promise(ok => { b.querySelector('[data-cerrar]').onclick = () => { b.remove(); ok(); }; });
    return undefined;
  } finally {
    _enEspera = false;
    if (control) control.disabled = false;
    if (boton) boton.innerHTML = antes;
  }
}

// Confirmación de un borrado definitivo: hay que escribir una palabra (BORRAR, el nombre, el RUT).
// normalizar: cómo se compara lo escrito (por defecto, sin espacios en los extremos y sin mayúsculas).
export async function confirmarEscrito({ titulo, cuerpo, palabra, ayuda, normalizar = (s) => s.trim().toUpperCase() }) {
  return modal({ titulo, cuerpo: `${cuerpo}<p class="mt">${ayuda || `Escribí <strong>${esc(palabra)}</strong> para confirmar.`}</p>
      <div class="form-group"><input type="text" id="m-borrar" autocomplete="off" /></div>`,
    acciones: [{ t: 'Cancelar' }, { t: 'Borrar definitivamente', cls: 'btn-danger', fn: (b) => {
      if (normalizar(b.querySelector('#m-borrar').value) !== normalizar(palabra)) { toast('Lo que escribiste no coincide', 'err'); return false; }
      return true;
    } }] });
}

export async function confirmar(titulo, texto, boton = 'Confirmar', cls = 'btn-orange') {
  return modal({ titulo, cuerpo: `<p>${texto}</p>`, acciones: [{ t: 'Cancelar' }, { t: boton, cls, valor: true }] });
}

export async function pedirTexto(titulo, label, { obligatorio = true, placeholder = '' } = {}) {
  return modal({
    titulo, cuerpo: `<div class="form-group"><label>${esc(label)}</label><input type="text" id="m-txt" placeholder="${esc(placeholder)}" /></div>`,
    acciones: [{ t: 'Cancelar' }, {
      t: 'Aceptar', cls: 'btn-orange', fn: (b) => {
        const v = b.querySelector('#m-txt').value.trim();
        if (obligatorio && !v) { toast('Completá el campo', 'err'); return false; }
        return v || '';
      },
    }],
  });
}

// ── Tareas diferidas: barra de progreso hasta que terminan ──
// Si una tarea sigue "pendiente" pasado este tiempo, Cloud Tasks no pudo ejecutarla: se avisa
// en pantalla (y se sigue esperando, por si arranca).
const PENDIENTE_AVISO_MS = 90000;

// 100 → «1 min 40 s»; 45 → «45 s»
// «hace 3 min» (D55: fecha de los resúmenes y de las estadísticas de la base)
export function hace(s) {
  if (!s) return '—';
  const min = Math.round((Date.now() - new Date(s).getTime()) / 60000);
  if (min < 1) return 'hace menos de un minuto';
  if (min < 60) return `hace ${min} min`;
  const h = Math.round(min / 60);
  return h < 48 ? `hace ${h} h` : `hace ${Math.round(h / 24)} días`;
}
export const duracion = (seg) => seg >= 60 ? `${Math.floor(seg / 60)} min${seg % 60 ? ` ${seg % 60} s` : ''}` : `${seg} s`;

export async function seguirTarea(tareaId, el, { texto = 'Procesando' } = {}) {
  // Las tareas por lotes (D50) vuelven a «pendiente» entre un lote y el siguiente: el aviso de «no arrancó» se basa en
  // cuánto hace que no cambia nada, no en cuánto hace que empezó. Las cargas grandes se consultan cada 5 s.
  let ultimoCambio = Date.now(), firma = '';
  for (;;) {
    const t = await api.get(`/tareas/${tareaId}`);
    const f = `${t.estado}|${t.progreso}|${t.mensaje || ''}`;
    if (f !== firma) { firma = f; ultimoCambio = Date.now(); }
    const enCola = (t.mensaje || '').startsWith('Esperando');
    const trabada = t.estado === 'pendiente' && !enCola && Date.now() - ultimoCambio > PENDIENTE_AVISO_MS;
    const total = t.total || 0;
    const p = total ? Math.min(100, Math.round(100 * t.progreso / total)) : (t.estado === 'ok' ? 100 : 5);
    // El mensaje de la tarea («Creando la carga…», «Preparando los lotes…», «Leyendo el archivo… 45.000 filas») se
    // muestra solo; el avance por lotes va después del texto de la operación («Calculando el preview… Lote 3 de 38»).
    const enCurso = t.mensaje && !['ok', 'error', 'cancelada'].includes(t.estado);
    // R4 (D52): en un lote, cuánto lleva («Lote 1 de 40 · fila 2.300 de 4.812 · 1 min 40 s»)
    const lote = enCurso && /^Lote \d/.test(t.mensaje);
    const lleva = lote && t.estado === 'corriendo' && t.segundos_paso != null ? ` · ${duracion(t.segundos_paso)}` : '';
    const etiquetaTxt = !enCurso ? `${esc(texto)}… ${est(t.estado)}`
      : lote ? `${esc(texto)}… ${esc(t.mensaje)}${lleva}` : esc(t.mensaje);
    const lento = lote && t.estado === 'corriendo' && t.segundos_paso > 600;
    if (el) el.innerHTML = `<div class="progress"><span style="width:${p}%"></span></div>
      <div class="progress-label"><span>${etiquetaTxt}</span><span class="mono">${total ? `${num(t.progreso)} / ${num(total)}` : ''}</span></div>` +
      (lento ? `<div class="alert alert-warn mt">Este lote está tardando más de lo normal; si no avanza en 3 minutos, el
        sistema lo retoma solo.</div>` : '') +
      (trabada ? `<div class="alert alert-warn mt">La tarea #${esc(String(tareaId))} todavía no arrancó. Si sigue así, avisale a un
        administrador: Cloud Tasks no está pudiendo ejecutarla (ver «Problemas frecuentes» en la guía de despliegue).</div>` : '');
    if (t.estado === 'ok') return t;
    if (t.estado === 'error') throw new Error(t.error || 'La tarea falló');
    if (t.estado === 'cancelada') throw new Error(t.error || 'La tarea se canceló');
    await new Promise(r => setTimeout(r, total >= 20000 ? 5000 : 900));
  }
}

// Un botón «ocupado»: deshabilitado, con un spinner y un texto («Revisando los valores…»). Devuelve cómo volverlo atrás.
export function ocupado(btn, texto) {
  if (!btn) return () => {};
  const antes = btn.innerHTML;
  btn.disabled = true;
  btn.innerHTML = `<span class="spinner spinner-sm"></span>${esc(texto)}`;
  return () => { btn.disabled = false; btn.innerHTML = antes; };
}

// ── Barras horizontales de una sola serie, con valor y tooltip ──
export function barras(filas, { label, valor, formato = num } = {}) {
  if (!filas.length) return `<div class="empty-state">Sin datos en el período</div>`;
  const max = Math.max(...filas.map(f => f[valor])) || 1;
  return `<div class="bars" role="list">${filas.map(f => {
    const v = f[valor];
    return `<div class="bar-row" role="listitem" title="${esc(f[label])}: ${esc(formato(v))}"><div class="bl">${esc(f[label])}</div>
      <div class="bt"><span style="width:${Math.max(1, 100 * v / max)}%"></span></div><div class="bv">${esc(formato(v))}</div></div>`;
  }).join('')}</div>`;
}

export function columnas(filas, { label, valor }) {
  if (!filas.length) return `<div class="empty-state">Sin datos en el período</div>`;
  const max = Math.max(...filas.map(f => f[valor])) || 1;
  return `<div class="cols">${filas.map(f => `<div class="col" style="height:${Math.max(2, 100 * f[valor] / max)}%"
      title="${esc(fecha(f[label]))}: ${esc(num(f[valor]))} intentos"></div>`).join('')}</div>
    <div class="cols-labels"><span>${esc(fecha(filas[0][label]))}</span><span>máx. ${num(max)} por día</span><span>${esc(fecha(filas[filas.length - 1][label]))}</span></div>`;
}

export function chips(nombre, opciones, seleccion = []) {
  return `<div class="chips" data-chips="${esc(nombre)}">${opciones.map(o => {
    const [v, t] = Array.isArray(o) ? o : [o, o];
    return `<span class="chip ${seleccion.includes(v) ? 'on' : ''}" data-v="${esc(v)}">${esc(t)}</span>`;
  }).join('')}</div>`;
}
export function activarChips(ctx, onChange) {
  $$('[data-chips] .chip', ctx).forEach(c => c.onclick = () => { c.classList.toggle('on'); onChange && onChange(); });
}
export const chipsSel = (ctx, nombre) => $$(`[data-chips="${nombre}"] .chip.on`, ctx).map(c => c.dataset.v);

export function json(o) { return `<pre class="json">${esc(JSON.stringify(o, null, 2))}</pre>`; }

export function tabs(nombre, items, activo) {
  return `<div class="tabs" data-tabs="${nombre}">${items.map(([id, t]) => `<button class="tab ${id === activo ? 'active' : ''}" data-tab="${id}">${esc(t)}</button>`).join('')}</div>`;
}

export function archivoDrop(id, texto, accept) {
  return `<label class="file-drop" id="${id}-zona"><input type="file" id="${id}" accept="${accept}" />
    <div style="font-size:1.8rem">📄</div><div id="${id}-nombre">${esc(texto)}</div></label>`;
}
export function activarDrop(id, onFile) {
  const zona = document.getElementById(id + '-zona');
  const input = document.getElementById(id);
  const usar = (f) => { if (!f) return; document.getElementById(id + '-nombre').textContent = f.name; onFile(f); };
  input.onchange = () => usar(input.files[0]);
  zona.ondragover = (e) => { e.preventDefault(); zona.classList.add('over'); };
  zona.ondragleave = () => zona.classList.remove('over');
  zona.ondrop = (e) => { e.preventDefault(); zona.classList.remove('over'); usar(e.dataTransfer.files[0]); };
}
