#!/usr/bin/env python3
"""Genera los módulos de figura (src/figsrc/*.js) del atlas geométrico: mapa de capítulos,
síntesis de cada capítulo e índice de cartas vitales. Uso: python3 trabajo/figuras_atlas_geometrico.py <breviario_datos.json>
Después: node tools/fig.js <clave> para cada módulo."""
import json, sys, os, re
R = os.path.join(os.path.dirname(__file__), '..')
D = json.load(open(sys.argv[1], encoding='utf8'))
N = [json.loads(l) for l in open(os.path.join(R, 'src/data/nodes.jsonl'), encoding='utf8') if l.strip()]
BY = {n['id']: n for n in N}
P2 = {}
for n in N:
    if n.get('origen') == 'atlas-geometrico' and n.get('pdf'):
        if n['id'].startswith(('ag_mono_', 'ag_tema_')):
            for s in n.get('sec', []):
                m = re.search(r'\(p\. (\d+)\)$', s['t'])
                if m: P2[int(m.group(1))] = n['id']
        elif not n['id'].startswith(('ag_cap', 'ag_apendice')):
            P2[n['pdf']['p']] = n['id']
def chid(c): return 'ag_cap%02d' % int(c['num']) if c['num'].isdigit() else 'ag_apendice'
ATL = 'Segovia Vera FJ (2026). Atlas clínico-geométrico del espectro afectivo: nosología, fenomenología, curso, incertidumbre. Edición v4.23, 07-12-2026 (documento propio, 864 pp.; incrustado en la ficha del atlas)'
COMMON = r'''
const LV = {1:'E1 guía',2:'E2 metaanálisis o RS',3:'E3 ensayo',4:'E4 cohorte o transversal',5:'E5 serie o abierto',6:'E6 experto o consenso',7:'E7 preclínico'};
'''
def js(o): return json.dumps(o, ensure_ascii=False)
out = []
# ---------------- síntesis por capítulo
for SI, c in enumerate(D['chapters']):
    cid = chid(c); num = c['num']
    key = 'mat_ag_sintesis_' + ('cap%02d' % int(num) if num.isdigit() else 'apendice')
    title = (f'Atlas geométrico, capítulo {num}: {c["title"]}. Pregunta, ideas y síntesis con nivel de evidencia' if num.isdigit()
             else f'Atlas geométrico, apéndice: {c["title"]}. Pregunta, ideas y síntesis con nivel de evidencia')
    ideas = []
    for t, x, p in c['ideas']:
        m = re.search(r'\d+', p); pid = P2.get(int(m.group())) if m else None
        ideas.append({'t': t, 'x': x, 'p': p, 'node': pid if pid in BY else cid})
    syn = [[col, [[l, t] for l, t in items]] for col, items in c['synth']]
    note = c.get('note') or ['', '']
    notex = ' '.join(note[1]) if isinstance(note[1], list) else note[1]
    lams = []
    seen = set()
    for e in c['entries']:
        nid = P2.get(e['p'])
        if not nid or nid not in BY: continue
        lab = re.sub(r'\s+', ' ', e['title'].replace('  ·  ', ' · '))
        if nid.startswith(('ag_mono_', 'ag_tema_')):
            if nid in seen: continue
            seen.add(nid); pages = [x['p'] for x in c['entries'] if P2.get(x['p']) == nid]
            lams.append([f'pp. {pages[0]}–{pages[-1]}' if len(pages) > 1 else f'p. {pages[0]}', BY[nid]['n'], nid])
        else:
            lams.append([f'p. {e["p"]}', lab, nid])
    VWN = {'nos': 'Nosología', 'sem': 'Semiología', 'eti': 'Etiopatogenia', 'ter': 'Terapéutica', 'hist': 'Historia'}
    cnt = {}
    for _, _, nid in lams:
        for r in BY[nid].get('rel', []):
            if r in BY and not r.startswith('ag_') and r != 'mapa_integr': cnt[r] = cnt.get(r, 0) + 1
    rel = [[VWN.get(BY[r]['vw'], BY[r]['vw']), BY[r]['n'], r] for r, _ in sorted(cnt.items(), key=lambda x: (-x[1], BY[x[0]]['n']))[:10]]
    refs = [r for r in BY[cid]['refs'] if re.search(r'\(\d{4}', r)][:40]
    refs = [ATL] + refs
    cap = (f'Traslado de la portada y de la síntesis del capítulo {num} del atlas clínico-geométrico (pp. {c["a"]}–{c["z"]}). ' if num.isdigit() else f'Traslado de la portada y de la síntesis del apéndice del atlas clínico-geométrico (pp. {c["a"]}–{c["z"]}). ') + \
          'Arriba, la pregunta clínica del capítulo y sus tres ideas, cada una enlazada a la ficha que contiene su lámina. En medio, la síntesis en tres bloques (lo establecido, lo propuesto y lo abierto): cada afirmación conserva su nivel de evidencia (E1 guía, E2 metaanálisis o revisión sistemática, E3 ensayo, E4 cohorte, estudio transversal o análisis post hoc, E5 serie o estudio abierto, E6 opinión de experto o consenso, E7 preclínico) y sus claves bibliográficas con año, que se resuelven en las referencias de la figura y de cada ficha. Debajo, lo que prevalece cuando las fuentes discrepan y el índice de las láminas agrupadas en temas, con enlace a la ficha de cada tema o monografía. El nivel de evidencia describe el tipo de fuente, no la importancia clínica de la afirmación.'
    mod = f'''// Síntesis del capítulo {num} del atlas geométrico (generado por trabajo/figuras_atlas_geometrico.py; se edita allí).
const DATA = {js({"q": c["q"], "qnote": c["qnote"], "ideas": ideas, "syn": syn, "note": [note[0], notex], "lams": lams, "rel": rel, "cid": cid, "pp": f"{c['a']}–{c['z']}"})};
const TITLE = {js(title)};{COMMON}
module.exports = {{
  key: {js(key)},
  meta: {{ title: TITLE, kind: 'mat', cap: {js(cap)}, refs: {js(refs)}, nodes: [{js(cid)}, 'mapa_integr'], serie: {{ id: 'ag_sintesis', t: 'Síntesis de los capítulos del atlas geométrico', i: {SI} }} }},
  draw(Fig) {{
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({{ key: {js(key)}, title: TITLE, w: W, desc: 'Pregunta del capítulo, tres ideas enlazadas a sus láminas, tabla de síntesis con nivel de evidencia E1–E7, criterio de prevalencia e índice de temas.' }});
    let y = F.band(100, 'Pregunta del capítulo', {{ n: 1 }}) + 24;
    const q = F.box('q', {{ x: X, y, w: IW, type: 'q', fs: 21, node: DATA.cid, title: DATA.q, text: DATA.qnote }});
    y = q.y + q.h + 34;
    y = F.band(y, 'Tres ideas', {{ n: 2 }}) + 24;
    const IWd = (IW - 2 * 30) / 3; const ib = DATA.ideas.map((d, i) => F.box('i' + i, {{ x: X + i * (IWd + 30), y, w: IWd, type: 'dx', fs: 18, node: d.node, title: d.t, text: d.x + ' (' + d.p + ')' }}));
    const ih = Math.max(...ib.map(b => b.h)); ib.forEach(b => b.h = ih); F._grow(y + ih);
    y += ih + 34;
    y = F.band(y, 'Síntesis: lo establecido, lo propuesto y lo abierto', {{ n: 3 }}) + 20;
    const rows = [];
    DATA.syn.forEach(([col, items]) => items.forEach(([l, t], i) => rows.push([{{ t: i ? '' : ({{Establecido:'Establecido', Propuesta:'Propuesto', Abierto:'Abierto'}}[col] || col), bold: true }}, LV[l] || ('E' + l), t])));
    let t = F.table({{ x: X, y, fs: 17, cols: [{{ w: 230, label: 'Bloque' }}, {{ w: 300, label: 'Nivel de evidencia' }}, {{ w: IW - 530, label: 'Afirmación, con su clave y año' }}], rows }});
    y = t.y + 30;
    if (DATA.note[1]) {{ const nb = F.box('prev', {{ x: X, y, w: IW, type: 'act', fs: 18, align: 'left', title: DATA.note[0] || 'Qué prevalece', text: DATA.note[1] }}); y = nb.y + nb.h + 34; }}
    y = F.band(y, 'Temas del capítulo (pp. ' + DATA.pp + ')', {{ n: 4 }}) + 20;
    const half = Math.ceil(DATA.lams.length / 2), cw = (IW - 30) / 2;
    const mk = L => L.map(([p, tt, id]) => [p, {{ t: tt, node: id }}]);
    const t1 = F.table({{ x: X, y, fs: 16, cols: [{{ w: 130, label: 'Página' }}, {{ w: cw - 130, label: 'Tema o monografía (enlace a su ficha)' }}], rows: mk(DATA.lams.slice(0, half)) }});
    const t2 = DATA.lams.length > 1 ? F.table({{ x: X + cw + 30, y, fs: 16, cols: [{{ w: 130, label: 'Página' }}, {{ w: cw - 130, label: 'Tema o monografía (enlace a su ficha)' }}], rows: mk(DATA.lams.slice(half)) }}) : t1;
    y = Math.max(t1.y, t2.y) + 30;
    if (DATA.rel.length) {{
      y = F.band(y, 'Fichas del atlas nosológico que tratan lo mismo', {{ n: 5 }}) + 20;
      const rh = Math.ceil(DATA.rel.length / 2), mr = L => L.map(([v, tt, id]) => [v, {{ t: tt, node: id }}]);
      const r1 = F.table({{ x: X, y, fs: 16, cols: [{{ w: 200, label: 'Vista' }}, {{ w: cw - 200, label: 'Ficha (enlace)' }}], rows: mr(DATA.rel.slice(0, rh)) }});
      const r2 = DATA.rel.length > 1 ? F.table({{ x: X + cw + 30, y, fs: 16, cols: [{{ w: 200, label: 'Vista' }}, {{ w: cw - 200, label: 'Ficha (enlace)' }}], rows: mr(DATA.rel.slice(rh)) }}) : r1;
      y = Math.max(r1.y, r2.y) + 30;
    }}
    F.box('lim', {{ x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: 'Síntesis editorial del atlas, fechada a 7 de diciembre de 2026. Las cifras proceden de los resúmenes y textos citados; no sustituyen a la lectura de las fuentes ni a la ficha técnica vigente, y no son recomendaciones individuales.' }});
    F.footer('Fuente: Segovia Vera FJ, Atlas clínico-geométrico del espectro afectivo, v4.23 (2026), pp. ' + DATA.pp + '. Claves P###, N##, L## y D## resueltas en las referencias. Esquema docente.');
    return F;
  }}
}};
'''
    out.append((key, mod))
# ---------------- mapa de capítulos
chs = []
for c in D['chapters']:
    chs.append({'id': chid(c), 'num': c['num'], 't': c['title'], 'q': c['q'], 'pp': f"pp. {c['a']}–{c['z']}", 'n': len(c['entries'])})
key = 'mod_ag_mapa_capitulos'
title = 'Atlas clínico-geométrico del espectro afectivo: mapa de capítulos, preguntas y claves de lectura'
cap = 'Mapa del atlas clínico-geométrico del espectro afectivo (v4.23): los dieciséis capítulos y el apéndice, cada uno con su pregunta clínica, sus páginas y el número de láminas, enlazados a la ficha del capítulo, que a su vez enlaza una ficha por lámina. Debajo, las dos claves de lectura del atlas: la epistemológica de cada bloque (F criterio formal, E hallazgo empírico, I interpretación clínica, H hipótesis o propuesta, G geometría editorial no calibrada) y los niveles de evidencia E1–E7 de las síntesis. Las curvas del atlas son viñetas geométricas: altura, pendiente, área y grosor no son frecuencias poblacionales, pronósticos ni dosis.'
mod = f'''// Mapa de capítulos del atlas geométrico (generado por trabajo/figuras_atlas_geometrico.py).
const CH = {js(chs)};
const TITLE = {js(title)};
module.exports = {{
  key: {js(key)},
  meta: {{ title: TITLE, kind: 'mod', cap: {js(cap)}, refs: {js([ATL, 'OMS (2024). Clinical descriptions and diagnostic requirements for ICD-11 mental, behavioural and neurodevelopmental disorders (CDDR). Ginebra: OMS. ISBN 9789240077263', 'American Psychiatric Association (2022). Diagnostic and Statistical Manual of Mental Disorders, 5.ª ed., texto revisado (DSM-5-TR). Washington, DC: APA Publishing'])}, nodes: ['mapa_integr'] }},
  draw(Fig) {{
    const W = 2300, X = 50, IW = W - 2 * X, G = 26, C = 3, CW = (IW - (C - 1) * G) / C;
    const F = new Fig({{ key: {js(key)}, title: TITLE, w: W, desc: 'Diecisiete cajas, una por capítulo y el apéndice, con su pregunta clínica y enlace a su ficha; debajo, la clave epistemológica F/E/I/H/G y los niveles de evidencia E1–E7.' }});
    let y = F.band(100, 'Capítulos: pregunta clínica, páginas y láminas', {{ n: 1 }}) + 24;
    for (let i = 0; i < CH.length; i += C) {{
      const row = CH.slice(i, i + C).map((c, j) => F.box('c' + c.id, {{ x: X + j * (CW + G), y, w: CW, type: c.num === 'Ap.' ? 'info' : 'dx', fs: 18, node: c.id,
        title: (c.num === 'Ap.' ? 'Apéndice · ' : c.num + ' · ') + c.t, text: c.q + ' (' + c.pp + '; ' + c.n + ' láminas)' }}));
      const h = Math.max(...row.map(b => b.h)); row.forEach(b => b.h = h); F._grow(y + h); y += h + G;
    }}
    y += 10; y = F.band(y, 'Claves de lectura', {{ n: 2 }}) + 20;
    const t = F.table({{ x: X, y, fs: 18, cols: [{{ w: 380, label: 'Clave epistemológica (cabecera y recuadros)' }}, {{ w: IW - 380, label: 'Qué afirma el bloque' }}], rows: [
      ['F · criterio formal', 'Criterio de una clasificación (DSM-5-TR, CIE-11) o de una ficha técnica, resumido con su alcance de cotejo.'],
      ['E · hallazgo empírico', 'Dato publicado atribuido a su fuente, con clave y año.'],
      ['I · interpretación clínica', 'Lectura editorial del atlas sobre lo que el dato permite o no permite concluir.'],
      ['H · hipótesis o propuesta', 'Modelo, propuesta de escuela u opinión de experto fechada.'],
      ['G · geometría editorial', 'Forma gráfica no calibrada: orienta la lectura, no mide.']] }});
    y = t.y + 24;
    const t2 = F.table({{ x: X, y, fs: 18, cols: [{{ w: 380, label: 'Nivel de evidencia (síntesis)' }}, {{ w: IW - 380, label: 'Tipo de fuente' }}], rows: [
      ['E1', 'Guía de práctica clínica'], ['E2', 'Metaanálisis o revisión sistemática'], ['E3', 'Ensayo controlado'], ['E4', 'Cohorte, estudio transversal o análisis post hoc'],
      ['E5', 'Serie de casos o estudio abierto'], ['E6', 'Opinión de experto o consenso (incluido el juicio propio de un manual)'], ['E7', 'Estudio preclínico: animales, in vitro o tejido fuera del paciente']] }});
    y = t2.y + 26;
    F.box('atl', {{ x: X, y, w: IW, type: 'act', fs: 18, node: 'mapa_integr', align: 'left', title: 'Documento completo', text: 'La ficha del atlas incrusta el atlas íntegro (864 pp.), los dos breviarios y el volumen de cartas vitales; cada ficha de lámina abre el PDF en su página.' }});
    F.footer('Fuente: Segovia Vera FJ, Atlas clínico-geométrico del espectro afectivo, v4.23 (2026), índice (p. 2), glosario (p. 4) y método (p. 436). Esquema docente.');
    return F;
  }}
}};
'''
out.append((key, mod))
# ---------------- cartas vitales
cur = []
for c in D['chapters']:
    for e in c['entries']:
        m = re.match(r'Curso (\d+\w?) · (.*)', re.sub(r'\s+', ' ', e['title']))
        if m and P2.get(e['p']) in BY: cur.append([m.group(1), m.group(2), f"p. {e['p']}", c['num'], P2[e['p']]])
key = 'mat_ag_cartas_vitales'
title = f'Cartas vitales de curso del atlas geométrico: índice de las {len(cur)} cartas por capítulo'
cap = 'Índice de las cartas vitales de curso del atlas clínico-geométrico: una barra por semana (elevación hacia arriba, depresión hacia abajo, con los umbrales de episodio) y carriles alineados de episodios, tratamiento, exposición o funcionamiento. Lo calibrado reproduce cifras publicadas con su clave y su año (por ejemplo, las semanas en cada polo del seguimiento del NIMH: Judd 2002 y 2003); el orden y la forma de los episodios son esquemáticos. Cada fila enlaza con la ficha de su carta, que abre la lámina en el PDF.'
mod = f'''// Índice de cartas vitales (generado por trabajo/figuras_atlas_geometrico.py).
const CUR = {js(cur)};
const TITLE = {js(title)};
const CAPS = {{'6':'Curso, polaridad y residuo','8':'Moduladores','9':'Poblaciones especiales','12':'Eficacia por fase','15':'Cursos farmacológicos','16':'Resistencia y suicidio'}};
module.exports = {{
  key: {js(key)},
  meta: {{ title: TITLE, kind: 'mat', cap: {js(cap)}, refs: {js([ATL, 'Segovia Vera FJ (2026). Cartas vitales de curso. Atlas clínico-geométrico del espectro afectivo v4.23 (documento propio, 40 pp.; incrustado en la ficha del atlas)', fmt01 if (fmt01 := next((r for r in BY['ag_cap06']['refs'] if r.startswith('P01 ')), None)) else ATL])}, nodes: ['mapa_integr', 'ag_cap06', 'ag_cap15'] }},
  draw(Fig) {{
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({{ key: {js(key)}, title: TITLE, w: W, desc: 'Tabla de las cartas vitales de curso, agrupadas por capítulo, con su página y enlace a la ficha de cada carta.' }});
    let y = F.band(100, 'Cartas por capítulo', {{ n: 1 }}) + 20;
    const rows = CUR.map(([n, t, p, ch, id], i) => [{{ t: (i === 0 || CUR[i - 1][3] !== ch) ? ('Cap. ' + ch + ' · ' + (CAPS[ch] || '')) : '', bold: true }}, 'Curso ' + n, {{ t: t, node: id }}, p]);
    const tb = F.table({{ x: X, y, fs: 17, cols: [{{ w: 420, label: 'Capítulo' }}, {{ w: 170, label: 'Carta' }}, {{ w: IW - 420 - 170 - 140, label: 'Qué dibuja (enlace a su ficha)' }}, {{ w: 140, label: 'Página' }}], rows }});
    y = tb.y + 26;
    F.box('lim', {{ x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Cómo se leen', text: 'Las cartas separan lo calibrado (cifras con clave y año) de lo esquemático (orden, forma y duración de cada episodio). Un paciente concreto no tiene por qué parecerse a una carta; su utilidad es ordenar la anamnesis longitudinal y fechar episodios, tratamientos y exposiciones.' }});
    F.footer('Fuente: Segovia Vera FJ, Atlas clínico-geométrico del espectro afectivo, v4.23 (2026), y volumen de cartas vitales de curso (40 pp.). Esquema docente.');
    return F;
  }}
}};
'''
out.append((key, mod))
for k, m in out:
    open(os.path.join(R, 'src/figsrc', k + '.js'), 'w', encoding='utf8').write(m)
print('\n'.join(k for k, _ in out))
