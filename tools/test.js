// Prueba de humo en navegador: node tools/test.js   (necesita playwright; PWP=ruta opcional al módulo)
const path = require('path');
const { chromium } = require(process.env.PWP || 'playwright');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
  const errs = [], net = [];
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('request', r => { if (!/^(file|blob|data):/.test(r.url())) net.push(r.url()); });
  const U = 'file://' + path.join(__dirname, '..', 'atlas_nosologico.html');
  const ok = (c, m) => { console.log((c ? 'ok    ' : 'FALLO ') + m); if (!c) process.exitCode = 1; };

  // registra qué documento y qué página se abren
  await p.addInitScript(() => { let n = 0; const c = URL.createObjectURL.bind(URL), o = window.open.bind(window); URL.createObjectURL = b => { n = b.size; return c(b); }; window.open = (u, t) => { window.__ult = { u, n }; return o('about:blank', t); }; });
  await p.goto(U); await p.waitForTimeout(900);
  ok(+(await p.textContent('#figN')) > 0, 'figuras cargadas: ' + await p.textContent('#figN'));
  for (const v of ['nos', 'sem', 'eti', 'ter', 'hist', 'idx']) { await p.click('.tab[data-v=' + v + ']'); await p.waitForTimeout(350); }
  ok(true, 'las seis vistas se abren');

  await p.goto(U + '#id=ptsd'); await p.waitForTimeout(600);
  ok((await p.textContent('.ename')).length > 3, 'ficha por enlace directo');
  await p.click('[data-a=rmap]'); await p.waitForTimeout(300);
  const formas = await p.$$eval('.rmsvg .rn path', x => new Set(x.map(e => /[LlhHvV]/.test(e.getAttribute('d')) ? 'p' : 'c')).size);
  ok(formas > 1, 'mapa de relaciones con formas por tipo');
  await p.keyboard.press('Escape');

  await p.click('#bSym'); await p.fill('#symq', 'hipervigilancia'); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
  ok((await p.$$('.symr')).length > 0, 'búsqueda por síntomas devuelve resultados');
  await p.click('.mclose');

  await p.click('#bFig'); await p.waitForTimeout(300);
  await p.fill('#figq', 'litio'); await p.waitForTimeout(200);
  const nf = (await p.$$('.figcard')).length;
  ok(nf > 0 && nf < 40, 'la búsqueda de láminas filtra (' + nf + ')');
  await p.fill('#figq', ''); await p.click('[data-fk=circ]'); await p.waitForTimeout(200);
  ok((await p.$$('.figcard')).length >= 5 && !(await p.$('.figcard[data-fig^=dd_]')), 'filtro de láminas por tipo');
  await p.click('.figcard[data-fig=circ_monoaminas]'); await p.waitForTimeout(400);
  const navt = async () => p.$eval('.fignav .pcur', e => e.textContent);
  const n0 = await navt(); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(300);
  ok(n0.includes(' de ') && (await navt()) !== n0, 'flechas para pasar de lámina');
  await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(300);
  ok((await navt()) === n0, 'vuelta a la lámina anterior');
  const pcur = async () => p.$eval('#figpn .pcur:last-child', e => e.textContent);
  ok(/figura completa/.test(await pcur()), 'figura alta abierta entera por defecto');
  await p.click('[data-fp="0"]');
  ok(/Panel 1 de/.test(await pcur()), 'modo por paneles a petición');
  await p.click('[data-fp=next]');
  ok(/Panel 2 de/.test(await pcur()), 'navegación entre paneles');
  await p.click('[data-fp=full]');
  ok(/figura completa/.test(await pcur()), 'vuelta a la figura completa');
  await p.click('[data-fn=gal]'); await p.waitForTimeout(300);
  ok(!!(await p.$('#figq')), 'botón de vuelta a la galería');
  await p.click('[data-fk=""]');
  await p.keyboard.press('Escape');

  // contraste de los colores de sector como texto (≥4,5:1 sobre fondo, papel y papel2) y cambio de tema sin redibujar
  const tema = async t => { for (let i = 0; i < 3 && (await p.evaluate(() => document.body.classList.contains('dark') ? 'dark' : document.body.classList.contains('eink') ? 'eink' : 'light')) !== t; i++) await p.click('#bTheme'); };
  await p.goto(U + '#id=esq'); await p.reload(); await p.waitForTimeout(600);
  await tema('light'); const tit = () => p.$eval('.ename', e => getComputedStyle(e).color); const c0 = await tit();
  await tema('dark'); const c1 = await tit();
  ok(c0 !== c1, 'el título de la ficha cambia de tono en oscuro');
  const bajos = await p.evaluate(() => {
    const S = document.createElement('i'); document.body.appendChild(S);
    const lum = v => { S.style.color = 'var(' + v + ')'; const [r, g, b] = getComputedStyle(S).color.match(/[\d.]+/g).map(x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
    const out = []; for (const v in ATLAS_CFG.VIEWS) for (const s of ATLAS_CFG.VIEWS[v].sectors) for (const f of ['--bg', '--paper', '--paper2']) { const a = lum('--s-' + v + '-' + s.id), b = lum(f); if ((Math.max(a, b) + .05) / (Math.min(a, b) + .05) < 4.5) out.push(v + '-' + s.id + ' en ' + f); }
    S.remove(); return out;
  });
  ok(!bajos.length, 'colores de sector legibles en oscuro' + (bajos.length ? ': ' + bajos.join(', ') : ''));
  await tema('light');

  await p.goto(U + '#id=mapa_integr'); await p.waitForTimeout(500);
  ok((await p.$$('[data-a=pdf]')).length === 1, 'botón del PDF incrustado');

  await p.goto(U + '#id=emel'); await p.waitForTimeout(400);
  const obras = await p.$$eval('.sbtn.big[data-a=pdfpage]', x => x.map(e => e.dataset.doc));
  ok(obras.join() === 'mapa_integr,espectro_dep_mayor', 'una ficha con láminas de dos obras ofrece las dos (' + obras.join(', ') + ')');
  for (const doc of ['mapa_integr', 'espectro_dep_mayor']) {
    const [pop] = await Promise.all([p.waitForEvent('popup'), p.click('.sbtn[data-a=pdfpage][data-doc=' + doc + ']')]);
    const url = await p.evaluate(() => window.__ult); await pop.close();
    ok(new RegExp('^blob:.*#page=\\d+$').test(url.u) && url.n > 1e5, 'se abre el PDF de ' + doc + ' en su página (' + url.u.split('#')[1] + ', ' + (url.n / 1048576).toFixed(1) + ' MB)');
  }

  ok(!errs.length, 'sin errores de consola' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
  ok(!net.length, 'sin peticiones de red');
  await b.close();
})();
