'use strict';
// Example film: creating an environment from an approved template (fictional product and data).
registerFilm({
  uses: ['products/acme.js'],
  shell: {nav: 'project', active: 'Environments', crumbs: ['northwind-platform', 'Projects', 'checkout-service', 'Environments'], page: 'New environment'},
  beatLens: [5.4, 5.8, 6.8],
  title: 'New environments in minutes.',
  sub: 'Start from a template your platform team already approved.',
  captions: ['Pick a template', 'Set what matters', 'Ready to share'],
  outcome: 'Every environment starts from an approved baseline.',
  feature: 'Environment templates',
  line: 'Approved once. Ready every time.',
  css: `
    .tpl{position:absolute;top:140px;width:420px;height:178px;padding:18px 20px}
    .tpl b{display:block;font-size:18px;color:var(--ink);margin:12px 0 4px}
    .tpl small{font-size:14px;color:var(--muted);line-height:1.45;display:block}
    .tpl .meta{position:absolute;left:20px;bottom:16px;font-size:13px;color:var(--muted)}
    .tpl .tic{width:38px;height:38px;border-radius:8px;border:1px solid var(--line);display:grid;place-items:center;color:var(--text)}
    .fl{font-size:13px;font-weight:600;color:var(--ink);margin:0 0 6px}
    .in{border:1px solid #cbd5e1;border-radius:6px;padding:9px 12px;font-size:15.5px;color:var(--ink);height:40px;margin-bottom:14px;display:flex;align-items:center}
    .in.mono{font-family:var(--mono);font-size:14.5px}
    .in .sel{margin-left:auto;color:var(--muted)}
    .grid2{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
    .step{display:flex;align-items:center;gap:14px;padding:13px 20px;border-bottom:1px solid var(--line-soft);font-size:15.5px}
    .step b{color:var(--ink);flex:1;font-weight:500}
    .step .m{color:var(--muted);font-size:14px;font-family:var(--mono)}
    #url{display:flex;align-items:center;gap:12px;padding:14px 20px}
    #url code{flex:1;font-size:15px;color:var(--action-strong)}
    .caret{display:inline-block;width:2px;height:18px;background:var(--action);margin-left:1px}
  `,
  build(main) {
    const ic = (d) => `<span class="tic"><svg class="ni" viewBox="0 0 24 24" style="width:20px;height:20px">${d}</svg></span>`;
    const tpls = [
      ['Web service', 'Container service, Postgres database and a preview URL.', '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>'],
      ['Worker with queue', 'Background worker, message queue and alerts.', '<path d="M4 7h16M4 12h16M4 17h10"/>'],
      ['Static site', 'Object storage with CDN and TLS.', '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'],
    ];
    const steps = [['Network', '10.42.0.0/16'], ['Database', 'postgres 16 · small'], ['Service', 'checkout:main'], ['Preview URL', 'TLS certificate']];
    main.insertAdjacentHTML('beforeend', `
      <div class="ph" style="position:absolute;left:34px;top:52px"><h1>New environment</h1><p>Choose a template, then set a few inputs.</p></div>
      ${tpls.map(([n, d, i], k) => `<div class="card tpl" id="t${k}" style="left:${34 + k * 436}px">${ic(i)}<b>${n}</b><small>${d}</small><span class="meta">Approved by platform team · v3</span></div>`).join('')}
      <div class="card" id="form" style="position:absolute;left:34px;top:348px;width:630px">
        <div class="card-h"><h2>Web service</h2><p>Inputs you can change. Everything else comes from the template.</p></div>
        <div class="card-b" style="padding-bottom:20px">
          <div class="fl">Environment name</div><div class="in mono"><span id="name"></span><span class="caret" id="caret"></span></div>
          <div class="grid2">
            <div><div class="fl">Region</div><div class="in f2">us-east<span class="sel">▾</span></div></div>
            <div><div class="fl">Size</div><div class="in f2">Small<span class="sel">▾</span></div></div>
          </div>
          <div class="fl">Expires</div><div class="in f2" style="margin-bottom:0">After 7 days<span class="sel">▾</span></div>
          <span class="btn" id="create" style="margin-top:18px">Create environment</span>
        </div>
      </div>
      <div class="card" id="status" style="position:absolute;left:696px;top:348px;width:630px">
        <div class="card-h" style="display:flex;align-items:center"><span style="flex:1"><h2>checkout-preview</h2><p>Web service · us-east · small</p></span><span class="badge" id="sb">Queued</span></div>
        ${steps.map(([n, m], i) => `<div class="step"><span class="sd" id="d${i}"></span><b>${n}</b><span class="m">${m}</span></div>`).join('')}
        <div id="url"><code>https://checkout-preview.acme.dev</code><span class="btn secondary" id="copy" style="padding:7px 14px;font-size:14px">Copy link</span></div>
      </div>`);
  },
  cams(r, fit) {
    const B = T.beats;
    // Beat 1 stays on the overview (zooming in on the cards would crop the header).
    // Beat 2 frames the content area edge to edge so no sliver of sidebar sits at the left of the frame.
    return [
      [B[1] - 0.2, 1.3, fit({x: 240, y: 380, w: 1360, h: 420}, -0.06)],
    ];
  },
  render(t) {
    const B = T.beats;
    $$('.tpl').forEach((el, i) => enter(el, t, 4.0 + i * 0.15, 0.7));
    // select the first template
    const sel = prog(t, B[0] + 2.2, 0.35);
    const t0 = $('#t0');
    t0.style.borderColor = sel > 0 ? 'var(--action)' : '';
    t0.style.background = sel > 0 ? 'var(--action-soft)' : '';
    t0.style.boxShadow = `0 0 0 ${3 * sel}px var(--action-ring)`;
    $$('#t1, #t2').forEach((el) => { el.style.opacity = Math.min(parseFloat(el.style.opacity || 1), 1 - 0.4 * sel); });

    enter($('#form'), t, B[1] - 0.6, 0.7);
    const n = typeInto($('#name'), 'checkout-preview', t, B[1] + 0.6, 14);
    $('#caret').style.opacity = n < 16 && t > B[1] && t < B[1] + 2.4 ? 1 : 0;
    $$('#form .f2').forEach((el, i) => {
      const h = prog(t, B[1] + 2.2 + i * 0.5, 0.25) - prog(t, B[1] + 2.6 + i * 0.5, 0.25);
      el.style.borderColor = h > 0 ? 'var(--action)' : '';
      el.style.boxShadow = `0 0 0 ${3 * h}px var(--action-ring)`;
    });
    const tp = B[1] + 4.4;
    pressBtn($('#create'), pressAmt(t, tp));
    const created = t >= tp + 0.3;
    $('#create').className = created ? 'btn secondary' : 'btn';
    $('#create').textContent = !created ? 'Create environment' : t >= T.beats[2] + 2.65 ? 'Created' : 'Creating…';   // Created when all four steps finish

    enter($('#status'), t, B[1] + 0.2, 0.7);   // shows what will be created while inputs are set
    let done = 0;
    for (let i = 0; i < 4; i++) {
      const s0 = B[2] + 0.5 + i * 0.7;
      const st = t < s0 ? 'pending' : t < s0 + 0.55 ? 'run' : 'ok';
      if (st === 'ok') done++;
      setDot($(`#d${i}`), st);
    }
    const [cls, txt] = done === 4 ? ['badge green', 'Ready'] : t >= B[2] + 0.5 ? ['badge blue', 'Creating'] : ['badge', 'Queued'];
    if ($('#sb').textContent !== txt) { $('#sb').className = cls; $('#sb').textContent = txt; }
    enter($('#url'), t, B[2] + 3.4, 0.6, 8);
  },
});
