'use strict';
// Launch film engine. film.html?film=<id> loads films/<id>.js, which calls registerFilm({...}).
// render(t) fully determines every animated style for time t (seconds). No CSS transitions or animations.

const PARAMS = new URLSearchParams(location.search);
const FILM = PARAMS.get('film');
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, p) => a + (b - a) * p;
const easeOut = (p) => 1 - Math.pow(1 - p, 3);
const easeInOut = (p) => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const prog = (t, a, d) => clamp((t - a) / d);

// Fixed structure: fade from black, title card, app window with 2–5 beats, outcome line, end card, fade to black.
function timeline(beatLens = [5.2, 5.2, 5.2]) {
  const beats = [4.4];
  beatLens.slice(0, -1).forEach((d, i) => beats.push(beats[i] + d));
  const beatsEnd = beats[beats.length - 1] + beatLens[beatLens.length - 1];
  return {
    titleIn: 0.3, titleOut: 3.5, winIn: 3.8, beats, beatsEnd,
    winOut: beatsEnd, outIn: beatsEnd + 0.5, outOut: beatsEnd + 3.1,
    endIn: beatsEnd + 3.4, fade: beatsEnd + 6.0, total: beatsEnd + 6.6,
  };
}
let T = timeline();

// ---- product + app shell ----
// A product file (products/<name>.js) calls registerProduct({...}); a film can override any field.
// Placeholder logo: a neutral geometric mark. Replace with your official logo SVG, inlined.
const PLACEHOLDER_LOGO = (c = '#fff') => `<svg viewBox="0 0 24 24"><rect x="3" y="3" width="8" height="8" rx="2" fill="${c}"/><rect x="13" y="3" width="8" height="8" rx="2" fill="${c}" opacity=".6"/><rect x="3" y="13" width="8" height="8" rx="2" fill="${c}" opacity=".6"/><rect x="13" y="13" width="8" height="8" rx="2" fill="${c}" opacity=".3"/></svg>`;
let PRODUCT = {
  name: 'Acme Cloud',
  logo: PLACEHOLDER_LOGO('var(--brand)'),          // used on title and end cards
  headerLogo: PLACEHOLDER_LOGO('#fff'),            // used in the app header
  showNameInHeader: true,
  theme: {},                                       // CSS variable overrides, e.g. {action: '#0a66ff'}
  fonts: [],                                       // optional [{family, src, weight}] @font-face; src relative to film.html
  disclosure: 'Product concept · Illustrative workflow · Not a released feature',
  shell: {org: 'acme-org', nav: 'project', project: 'checkout-service', active: 'Overview', avatar: 'JD'},
  navPresets: {},
};
function registerProduct(p) { PRODUCT = {...PRODUCT, ...p, shell: {...PRODUCT.shell, ...(p.shell || {})}, navPresets: {...PRODUCT.navPresets, ...(p.navPresets || {})}}; }

const NAV_ICON = {
  home: '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
  folder: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
  layers: '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
  rocket: '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M9 15l-3-3c1-4 5-9 12-9 0 7-5 11-9 12z"/><circle cx="14.5" cy="9.5" r="1.5"/>',
  key: '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',
  chart: '<path d="M5 20V10M12 20V4M19 20v-7"/>',
  list: '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
  shield: '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/>',
  users: '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M17 4a4 4 0 0 1 0 8M22 21a7 7 0 0 0-4-6.3"/>',
  settings: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
};
const navIcon = (n) => `<svg class="ni" viewBox="0 0 24 24">${NAV_ICON[n] || ''}</svg>`;
// Generic presets. Replace with your product's real nav order and labels (add them via navPresets).
// Item: string or {label, icon, badge, chevron}.
const NAV_PRESETS = {
  org: () => ({sections: [
    {title: 'Build', items: [{label: 'Projects', icon: 'folder'}, {label: 'Environments', icon: 'layers'}, {label: 'Deployments', icon: 'rocket'}]},
    {title: 'Secure', items: [{label: 'Secrets', icon: 'key'}, {label: 'Policies', icon: 'shield'}, {label: 'Access', icon: 'users'}]},
    {title: 'Organization', items: [{label: 'Usage', icon: 'chart'}, {label: 'Settings', icon: 'settings'}]},
  ]}),
  project: (sh) => ({back: 'Projects', title: sh.project, sections: [{items: ['Overview', 'Deployments', 'Environments', 'Secrets', 'Logs', 'Variables', {label: 'Settings', chevron: true}]}]}),
  settings: () => ({back: 'Back to organization', title: 'Settings', sections: [{items: ['General', 'Members', 'Teams', 'Billing', 'Audit log']}]}),
};
const CHEV = '<svg class="ni" viewBox="0 0 24 24" style="margin-left:auto;width:14px;height:14px"><path d="m9 6 6 6-6 6"/></svg>';
function chrome(sh) {
  const presets = {...NAV_PRESETS, ...PRODUCT.navPresets};
  const nav = typeof sh.nav === 'string' ? presets[sh.nav](sh) : sh.nav;
  const item = (it) => {
    const o = typeof it === 'string' ? {label: it} : it;
    return `<div class="sn-item${o.label === sh.active ? ' on' : ''}">${o.icon ? navIcon(o.icon) : ''}<span>${o.label}</span>${o.badge ? `<span class="sn-badge">${o.badge}</span>` : ''}${o.chevron ? CHEV : ''}</div>`;
  };
  const crumbs = [...(sh.crumbs || [sh.org, 'Projects', sh.project]), ...(sh.page ? [sh.page] : [])];
  return `
  <div class="topbar">
    <span class="logo">${PRODUCT.headerLogo}</span>${PRODUCT.showNameInHeader ? `<span class="pname">${PRODUCT.name}</span>` : ''}
    <div class="orgpick"><span>${sh.org}</span><svg class="ni" viewBox="0 0 24 24" style="width:14px;height:14px"><path d="m6 9 6 6 6-6"/></svg></div>
    <div class="hdr-actions"><span class="hb"><svg class="ni" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></span><span class="hb"><svg class="ni" viewBox="0 0 24 24"><path d="M6 9a6 6 0 1 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9M10 20a2 2 0 0 0 4 0"/></svg></span><span class="avatar">${sh.avatar}</span></div>
  </div>
  <div class="frame">
    <aside class="side">
      ${nav.back ? `<div class="sn-back"><svg class="ni" viewBox="0 0 24 24" style="width:14px;height:14px"><path d="m15 6-6 6 6 6"/></svg>${nav.back}</div>` : ''}
      ${nav.title ? `<div class="sn-title">${nav.title}</div>` : ''}
      ${nav.sections.map((sec) => `${sec.title ? `<div class="sn-sec">${sec.title}</div>` : ''}${sec.items.map(item).join('')}`).join('')}
    </aside>
    <main class="main"><div class="bc">${crumbs.map((c, i) => (i === crumbs.length - 1 ? `<b>${c}</b>` : `${c} <i>/</i> `)).join('')}</div></main>
  </div>`;
}

const ICON = {
  check: '<svg viewBox="0 0 24 24" width="1em" height="1em" style="vertical-align:-0.12em;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round"><path d="m5 12 4 4L19 6"/></svg>',
};

// ---- interaction helpers ----
const pressAmt = (t, t0) => prog(t, t0, 0.12) - prog(t, t0 + 0.2, 0.2);
function pressBtn(el, p) {
  el.style.transform = `scale(${1 - 0.06 * p})`;
  el.style.filter = p > 0 ? 'brightness(.85)' : 'none';
  el.style.boxShadow = `0 0 0 ${6 * p}px var(--action-ring)`;
}
function typeInto(el, text, t, t0, cps = 26) {
  const n = Math.floor(clamp((t - t0) * cps / text.length) * text.length);
  el.textContent = text.slice(0, n);
  return n;
}
function setDot(el, state) {
  const m = {ok: ['var(--ok)', ICON.check], fail: ['var(--crit)', '!'], pending: ['#cbd5e1', ''], run: ['var(--action)', '•']};
  const [bg, html] = m[state];
  if (el._s !== state) { el.style.background = bg; el.innerHTML = html; el._s = state; }
}
function enter(el, t, t0, dur = 0.6, dy = 14) {
  const p = easeOut(prog(t, t0, dur));
  el.style.opacity = p;
  el.style.transform = `${el.dataset.baseTransform || ''} translateY(${(1 - p) * dy}px)`;
  el.style.filter = p >= 1 ? 'none' : `blur(${(1 - p) * 6}px)`;
}

let F = null;
function registerFilm(def) { F = def; }
function loadScript(src) {
  return new Promise((res, rej) => {
    const s = document.createElement('script');
    s.src = src; s.onload = res; s.onerror = () => rej(new Error(`missing ${src}`));
    document.head.append(s);
  });
}

// ---- camera ----
const VW = 1920, VH = 930, WW = 1600, WH = 900;
const VC = [960, 470];
const OVERVIEW = {x: WW / 2, y: WH / 2, s: 0.97};
let CAMS = [];

// Fit a rect, but never zoom out past overview and never show past the window edges once zoomed in.
function focusOf(rect, pad = 0.1) {
  const w = rect.w * (1 + pad * 2), h = rect.h * (1 + pad * 2);
  const s = clamp(Math.min(1700 / w, 820 / h), OVERVIEW.s, 1.75);
  let x = rect.x + rect.w / 2, y = rect.y + rect.h / 2;
  if (WW * s >= VW) x = clamp(x, VC[0] / s, WW - (VW - VC[0]) / s); else x = WW / 2 + (VC[0] - VW / 2) / s;
  if (WH * s >= VH) y = clamp(y, VC[1] / s, WH - (VH - VC[1]) / s); else y = WH / 2 + (VC[1] - VH / 2) / s;
  return {x, y, s};
}
function measure(...args) {
  let pad = 0.1;
  if (typeof args[args.length - 1] === 'number') pad = args.pop();
  const win = $('#win').getBoundingClientRect();
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  for (const sel of args) {
    const r = $(sel).getBoundingClientRect();
    x0 = Math.min(x0, r.left - win.left); y0 = Math.min(y0, r.top - win.top);
    x1 = Math.max(x1, r.right - win.left); y1 = Math.max(y1, r.bottom - win.top);
  }
  return focusOf({x: x0, y: y0, w: x1 - x0, h: y1 - y0}, pad);
}
function camera(t) {
  let c = {...OVERVIEW};
  const mix = (a, b, p) => ({x: lerp(a.x, b.x, p), y: lerp(a.y, b.y, p), s: Math.exp(lerp(Math.log(a.s), Math.log(b.s), p))});
  for (const [t0, d, tgt] of CAMS) {
    const p = easeInOut(prog(t, t0, d));
    if (p <= 0) break;
    c = mix(c, tgt, p);
  }
  const back = easeInOut(prog(t, T.beatsEnd - 0.9, 0.9));
  return back > 0 ? mix(c, OVERVIEW, back) : c;
}

// Text that slides under the caption band fades out (mask, so it never fights a film's own opacity).
const BAND_TOP = 150 + 30, BAND_SOFT = 36;
function bandFade() {
  const stage = $('#stage').getBoundingClientRect();
  $$('#win .ph h1, #win .ph p, #win .side > div, #win .main > .bc, #win [data-band-fade]').forEach((el) => {
    const top = el.getBoundingClientRect().top - stage.top;
    el.style.setProperty('--bf', easeInOut(clamp((top - BAND_TOP) / BAND_SOFT)).toFixed(3));
  });
}

// ---- setup ----
function brandmark(p) {
  let html = `<span class="logo">${p.logo}</span><span>${p.name}</span>`;
  if (p.cobrand) html += `<span class="plus">+</span><span class="logo">${p.cobrand.logo}</span><span>${p.cobrand.name}</span>`;
  return html;
}
// A film has 2–5 beats; beatLens and captions must agree on the count.
const MIN_BEATS = 2, MAX_BEATS = 5, MAX_TOTAL = 45;
function validateBeats(f) {
  const lens = f.beatLens, caps = f.captions;
  if (!Array.isArray(lens) || !Array.isArray(caps)) throw new Error(`film "${FILM}": beatLens and captions must both be arrays`);
  if (lens.length !== caps.length) throw new Error(`film "${FILM}": beatLens has ${lens.length} entries but captions has ${caps.length}; they must match`);
  if (lens.length < MIN_BEATS || lens.length > MAX_BEATS) throw new Error(`film "${FILM}": ${lens.length} beats; use ${MIN_BEATS}–${MAX_BEATS} (split into two films if you need more)`);
  if (lens.some((d) => !(d > 0))) throw new Error(`film "${FILM}": every beatLens entry must be a positive number of seconds`);
}

function init() {
  validateBeats(F);
  const P = {...PRODUCT, ...(F.product || {})};
  PRODUCT = P;
  const theme = {...(P.theme || {}), ...(F.theme || {})};
  for (const [k, v] of Object.entries(theme)) document.documentElement.style.setProperty(`--${k}`, v);
  const faces = (P.fonts || []).map((f) => `@font-face{font-family:'${f.family}';src:url('${f.src}');font-weight:${f.weight || 400}}`).join('');
  document.head.insertAdjacentHTML('beforeend', `<style>${faces}${F.css || ''}</style>`);
  T = timeline(F.beatLens);
  if (T.total > MAX_TOTAL) console.warn(`film "${FILM}": total ${T.total.toFixed(1)}s exceeds ~${MAX_TOTAL}s; consider fewer or shorter beats`);
  $('#win').innerHTML = chrome({...P.shell, page: F.feature, ...(F.shell || {})});
  F.build($('.main'));
  $$('.brandmark').forEach((el) => { el.innerHTML = brandmark(P); });
  $('#title-head').textContent = F.title;
  $('#title-sub').textContent = F.sub;
  $('#outcome p').textContent = F.outcome;
  $('#end-feature').textContent = F.feature;
  $('#end-line').textContent = F.line;
  $('#end-disc').textContent = F.disclosure || P.disclosure;
  $('#win').style.transform = 'none';
  CAMS = F.cams(measure, focusOf);   // measured in final layout state
  window.FILM_DURATION = T.total;
}

function render(t) {
  const ti = easeOut(prog(t, T.titleIn, 0.9)), to = easeInOut(prog(t, T.titleOut, 0.5));
  const title = $('#title');
  title.style.opacity = ti * (1 - to);
  title.style.transform = `translateY(${(1 - ti) * 16 - to * 10}px) scale(${1 - to * 0.02})`;
  title.style.filter = `blur(${(1 - ti) * 8 + to * 6}px)`;
  enter($('#title-sub'), t, T.titleIn + 0.5, 0.8, 12);

  const wi = easeOut(prog(t, T.winIn, 1.0)), wo = easeInOut(prog(t, T.winOut, 0.5));
  const c = camera(t);
  const s = c.s * lerp(0.93, 1, wi) * (1 - 0.03 * wo);
  const win = $('#win');
  win.style.transform = `translate(${VC[0] - c.x * s}px, ${VC[1] - c.y * s + (1 - wi) * 30}px) scale(${s})`;
  win.style.opacity = wi * (1 - wo);
  win.style.filter = wi < 1 || wo > 0 ? `blur(${(1 - wi) * 8 + wo * 8}px)` : 'none';
  F.render(t);
  bandFade();

  const cap = $('#caption');
  let op = 0, idx = 0;
  T.beats.forEach((b, i) => {
    const end = i < T.beats.length - 1 ? T.beats[i + 1] : T.beatsEnd;
    const a = easeOut(prog(t, b + 0.1, 0.5)) * (1 - easeInOut(prog(t, end - 0.35, 0.35)));
    if (a > op) { op = a; idx = i; }
  });
  cap.style.opacity = op;
  cap.style.transform = `translateX(-50%) translateY(${(1 - op) * 10}px)`;
  cap.style.filter = op >= 1 ? 'none' : `blur(${(1 - op) * 4}px)`;
  $('.num', cap).textContent = String(idx + 1).padStart(2, '0');
  $('.txt', cap).textContent = F.captions[idx];

  const oi = easeOut(prog(t, T.outIn, 0.7)), oo = easeInOut(prog(t, T.outOut, 0.5));
  const out = $('#outcome');
  out.style.opacity = oi * (1 - oo);
  out.style.transform = `translateY(${(1 - oi) * 16 - oo * 8}px)`;
  out.style.filter = `blur(${(1 - oi) * 8 + oo * 6}px)`;

  const ei = easeOut(prog(t, T.endIn, 0.8));
  const end = $('#end');
  end.style.opacity = ei;
  end.style.transform = `translateY(${(1 - ei) * 14}px)`;
  end.style.filter = ei >= 1 ? 'none' : `blur(${(1 - ei) * 8}px)`;
  enter($('#end-line'), t, T.endIn + 0.4, 0.7, 10);
  enter($('#end-disc'), t, T.endIn + 0.9, 0.7, 6);

  $('#bg').style.opacity = 0.6 + 0.4 * Math.sin(clamp(t / T.total) * Math.PI);
  const blackIn = 1 - easeOut(prog(t, 0, 0.8));
  const blackOut = easeInOut(prog(t, T.fade, T.total - T.fade));
  $('#black').style.opacity = Math.max(blackIn, blackOut);
}

window.render = render;
window.filmReady = (async () => {
  if (!FILM) throw new Error('missing ?film=<id>');
  await loadScript(`films/${FILM}.js`);
  for (const u of F.uses || []) await loadScript(u);
  await document.fonts.ready;
  init();
  await document.fonts.ready;
  render(0);
  return true;
})();
