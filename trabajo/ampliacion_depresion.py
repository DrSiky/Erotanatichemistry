#!/usr/bin/env python3
# Traslada «El espectro depresivo mayor» a las fichas del atlas nosológico, por temas y conceptos.
#   python3 trabajo/ampliacion_depresion.py [--write]
# Parte siempre de los nodos del commit BASE, de modo que puede repetirse. Datos: trabajo/depresion_datos.json;
# reparto página → concepto: trabajo/catalogo_depresion.py.
import json, os, re, subprocess, sys, collections
AQ = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(AQ, '..', 'src')
sys.path.insert(0, AQ)
from catalogo_depresion import CAT, OMITIR, CAMBIO, DATO
WRITE = '--write' in sys.argv
BASE = os.environ.get('DEP_BASE', '6a8159e')
OBRA = 'espectro_dep_mayor'; TIT = 'El espectro depresivo mayor'; FECHA = '23 de diciembre de 2026'; NPAG = 146
SEC0 = f'Láminas de «{TIT}»'; SYNT = f'Síntesis de «{TIT}»'
D = json.load(open(os.path.join(AQ, 'depresion_datos.json'), encoding='utf8'))
P = {int(k): v for k, v in D['laminas'].items()}; FU = D['fuentes']; NO = D['normas']; ROT = dict(D['rotulo'])
NODES = [json.loads(l) for l in subprocess.run(['git', 'show', f'{BASE}:src/data/nodes.jsonl'], capture_output=True, text=True, cwd=AQ, check=True).stdout.splitlines() if l.strip()]
BY = {n['id']: n for n in NODES}; NBASE = len(NODES)

# ---------------------------------------------------------------- citas
ROT['PGC 2025'] = 'Psychiatric Genomics Consortium, 2025'
FU['PGC 2025']['autores'] = ['Major Depressive Disorder Working Group of the Psychiatric Genomics Consortium']
for k in NO:
    if re.match(r'(FDA|EMA|AEMPS) [A-Za-z]', k):
        y = re.findall(r'(?:Autorización|Revisión|revisión|Consulta) de (?:[^.;]*?)(\d{4})', NO[k]['txt']); ag, pr = k.split(' ', 1)
        ano = (ROT.get(k) or '').split(', ')[-1] or y[-1]
        ROT[k] = f'{ag}, {pr}, {ano}'
ROT.update({k: v.replace('Ten Have', 'ten Have').replace(' CF 3rd', '') for k, v in ROT.items() if v})
KEY = re.compile(r'⟦([^⟧]+)⟧')
def usa(t, ks):
    for k in KEY.findall(t):
        assert k in FU or k in NO, k
        if k not in ks: ks.append(k)
def cita(t):
    """⟦clave⟧ → «Autor, año» dentro de paréntesis y «Autor (año)» fuera."""
    out, depth, i = [], 0, 0
    for m in KEY.finditer(t):
        seg = t[i:m.start()]; depth += seg.count('(') - seg.count(')'); out.append('; ' if depth > 0 and i and seg == ', ' else seg); i = m.end()
        lab = ROT[m.group(1)]
        out.append(lab if depth > 0 else re.sub(r', (\d{4})$', r' (\1)', lab))
    return ''.join(out) + t[i:]
PAGR = re.compile(r'(⟦(?:OMS|APA)[^⟧]*⟧, )?(\bpp?\. \d+(?:(?:, | y | a |–)\d+)*)')
def prosa(t, ks, p=None):
    for q, a, b in CAMBIO:
        if q == p: t = t.replace(a, b)
    usa(t, ks)
    t = PAGR.sub(lambda m: m.group(0) if m.group(1) else m.group(2) + ' de la obra', t)
    t = re.sub(r'\s+', ' ', cita(t)).strip()
    assert not re.search(r'cap[ií]tulos? \d|Atlas cl[ií]nico|Atlas,', t), (p, t)
    return t
def ref(k):
    if k in NO:
        ag, resto = NO[k]['txt'].split('. ', 1)
        return f"{ag} ({ROT[k].split(', ')[-1]}). {resto} · {NO[k]['url']}"
    f = FU[k]; a = f['autores']; au = ', '.join(a[:6]) + (', et al.' if len(a) > 6 else '')
    vol = f['vol'] + (f"({f['num']})" if f['num'] else '') + (f":{f['pags']}" if f['pags'] else '')
    s = f"{au} ({f['anyo']}). {f['titulo'].rstrip('.')}. {f['revista']} {vol}".rstrip()
    if f['doi']: s += f" · doi:{f['doi']}"
    if f['pmid']: s += f" · PMID {f['pmid']}"
    return s
PM = re.compile(r'PMID:?\s*(\d{6,9})')
def anade_refs(n, ks):
    L = n.setdefault('refs', []) if n.get('refs') is not None else n.__setitem__('refs', []) or n['refs']
    have = ' '.join(L); pm = set(PM.findall(have)); low = have.lower(); c = 0
    for k in ks:
        if k in FU:
            if FU[k]['pmid'] in pm or (FU[k]['doi'] and FU[k]['doi'].lower() in low): continue
        elif NO[k]['url'] in have: continue
        L.append(ref(k)); c += 1
    return c

# ---------------------------------------------------------------- síntesis: cada afirmación, a la ficha de sus láminas
PAGE2C = {p: c['id'] for c in CAT for p in c['pages']}
CAPS = []   # (número, título, primera, última, página de síntesis)
a = 5
for p in sorted(P):
    if P[p].get('grupos'): CAPS.append([len(CAPS) + 1, None, a, p, p]); a = p + 1
TCAP = ['Una categoría sin teoría', 'De las dos depresiones a una', 'Heterogeneidad', 'Melancolía', 'Depresión psicótica', 'Depresión persistente', 'Ansiosa, atípica y mixta',
        'Los bordes de la depresión', 'Sexo y vida reproductiva', 'Edades de la vida', 'Cuerpo y sustancias', 'Lo que cruza todas las formas', 'De los genes al acontecimiento',
        'Episodio, recurrencia y cronicidad', 'Cómo leer la evidencia', 'Fármacos y psicoterapia, forma por forma']
assert len(CAPS) == 16
for c, t in zip(CAPS, TCAP): c[1] = t
def paginas(ev):
    ev = re.split(r'Atlas clínico', ev)[0]
    out = []
    for m in re.finditer(r'\bpp?\. (\d+(?:(?:, | y )\d+)*)', ev): out += [int(x) for x in re.findall(r'\d+', m.group(1))]
    return out
def nivel(ev):
    """Naturaleza y grado de la afirmación, sin fuentes ni páginas."""
    e = KEY.sub('', ev); e = re.sub(r'Atlas clínico.*$', '', e); e = re.sub(r'(?i)cap[ií]tulos? [\d y,a]+', '', e); e = re.sub(r'\bpp?\. [\d y,]+', '', e)
    e = [x.strip(' ;,') for x in e.split('·')]
    e = [re.sub(r'\s+', ' ', re.sub(r'(\s*(frente a|y|,))+$', '', x)).strip() for x in e]
    e = ['criterio formal' if x == 'F' else x for x in e if x and x not in ('y', 'frente a')]
    e = ', '.join(e).replace('Laguna de estas fuentes', 'laguna de las fuentes consultadas')
    return e[:1].lower() + e[1:] if not re.match(r'E\d', e) else e
# afirmaciones sin lámina propia en su capítulo: lámina del concepto al que pertenecen
SUELTAS = [('Cómo recuperar lo que los criterios', 6), ('Si la melancolía debe volver', 23), ('La definición del caso altera', 81), ('De los diez loci', 81),
           ('Muestras enormes o fenotipo fino', 81), ('Qué parte corresponde al espectro bipolar', 23)]
SYN = collections.defaultdict(list); SCAP = {}
for num, t, a, z, ps in CAPS:
    rows = []
    for g, af in P[ps]['grupos']:
        for x, ev in af:
            pp = [q for q in paginas(ev) if q in PAGE2C]
            cs = KEY.findall(ev)
            if not pp and cs:
                sc = {q: sum(('⟦%s⟧' % k) in json.dumps(P[q], ensure_ascii=False) for k in cs) for q in range(a, z)}
                m = max(sc.values()); pp = [q for q in sc if sc[q] == m][:1] if m else []
            if not pp: pp = [q for i, q in SUELTAS if x.startswith(i)]
            ks = []; txt = prosa(x, ks, ps); usa(' '.join('⟦%s⟧' % k for k in cs), ks)
            fr = re.search(r'⟦[^⟧]+⟧(?:, ⟦[^⟧]+⟧)* frente a ⟦[^⟧]+⟧(?:, ⟦[^⟧]+⟧)*', ev)
            src = (', frente a '.join('; '.join(ROT[k] for k in KEY.findall(s)) for s in fr.group(0).split(' frente a ')) if fr else '; '.join(ROT[k] for k in cs))
            r = {'g': g, 'x': txt, 'niv': nivel(ev), 'src': src, 'pp': pp, 'ks': ks}
            rows.append(r)
            for cid in dict.fromkeys(PAGE2C[q] for q in pp): SYN[cid].append(r)
    SCAP[num] = rows

# ---------------------------------------------------------------- láminas y fichas
HEAD = (f'Cada apartado resume una lámina de «{TIT}» (Segovia Vera, {FECHA}), volumen sobre las depresiones sin manía ni hipomanía, con un botón que abre esa página del PDF incrustado. '
        'En estos apartados, «la obra» designa ese volumen, y las páginas que se citan son las suyas. «Qué demuestra» indica la naturaleza de la prueba y su nivel: E1 guía, E2 metaanálisis o revisión sistemática, '
        'E3 ensayo, E4 cohorte, estudio transversal o análisis post hoc, E5 serie o estudio abierto, E6 opinión de experto o consenso, E7 estudio preclínico.')
def lamina(p, ks):
    d = P[p]; li = []
    for lad, t in d['col']:
        if (p, lad) in OMITIR: continue
        li.append(f"{lad.rstrip('.')}{'' if lad[-1] in '?!' else ':'} {prosa(t, ks, p)}")
    if p in DATO: li.append('Dato de la figura: ' + prosa(DATO[p], ks, p))
    for tit, ev, t in d['con']:
        niv = '' if ev in ('', 'Límite') else f" ({ev.replace(' · ', ', ')})"
        li.append(f'{tit}{niv}: {prosa(t, ks, p)}')
    if p == 7: li.append('[∆] Los datos del DSM-5-TR de esta lámina no se han cotejado con el texto original del manual; los de la CIE-11 proceden de la edición española oficial.')
    usa(d['f'], ks)
    return {'t': d['t'], 'x': prosa(d['e'], ks, p), 'li': li, 'pdf': p, 'doc': OBRA}
def con_fuente(r): return r['x'].rstrip('.') + (f" ({r['src']})" if r['src'] else '') + '.'
NEW = []; STAT = collections.Counter(); PMOF = {}
for cat in CAT:
    ks = []; w = cat['new']
    if w:
        n = {'id': cat['id'], 'n': w['n'], 'ab': w['ab'], 'k': w['k'], 'vw': w['vw'], 'sp': w['sp'], 'ring': w['ring'], 'trad': w['trad'], 'cs': 'm', 'desc': prosa(w['desc'], ks),
             'feats': [], 'sec': [], 'refs': [], 'rel': [], 'origen': 'espectro-depresivo', 'ev': w['ev']}
        for k in ('grp', 'tags', 'al'):
            if w[k]: n[k] = w[k]
        assert n['id'] not in BY; BY[n['id']] = n; NEW.append(n)
    else: n = BY[cat['id']]
    secs = [lamina(p, ks) for p in cat['pages']]
    n['sec'] = (n.get('sec') or []) + [{'t': SEC0, 'x': HEAD}] + secs
    sy = SYN.get(cat['id'], [])
    if sy:
        n['sec'].append({'t': SYNT, 'x': 'Afirmaciones de las síntesis de capítulo que se apoyan en estas láminas, con la naturaleza de la prueba, su nivel de evidencia y su fuente.',
                         'li': [f"{r['g']}{' (' + r['niv'] + ')' if r['niv'] else ''}: {con_fuente(r)}" for r in sy]})
        for r in sy: usa(' '.join('⟦%s⟧' % k for k in r['ks']), ks)
    if w:
        fe = [s['t'] + (' ' if s['t'][-1] in '?!' else '. ') + s['x'] for s in secs]
        est = [con_fuente(r) for r in sy if r['g'] == 'Establecido' and r['src']]
        n['feats'] = (fe + est)[:7]
    STAT['refs'] += anade_refs(n, ks); STAT['lam'] += len(secs); STAT['syn'] += len(sy)
    PMOF[cat['id']] = {k for k in ks}
# relaciones: las del catálogo, y las fichas de las láminas a las que remite el texto
def une(a, b):
    r = BY[a].get('rel') or []
    if a != b and b not in r: BY[a]['rel'] = r + [b]; STAT['rel'] += 1
for cat in CAT:
    for r in cat['rel']: une(cat['id'], r)
    if cat['new']:
        for r in cat['rel']:
            if r in PAGE2C.values(): une(r, cat['id'])
    for s in [x for x in BY[cat['id']]['sec'] if x.get('doc') == OBRA]:
        for m in re.finditer(r'\bpp?\. (\d+(?:(?:, | y )\d+)*) de la obra', ' '.join([s['x']] + s['li'])):
            for q in re.findall(r'\d+', m.group(1)):
                if int(q) in PAGE2C: une(cat['id'], PAGE2C[int(q)])

# ---------------------------------------------------------------- ficha de la obra
links = []
for num, t, a, z, ps in CAPS:
    ids = list(dict.fromkeys(PAGE2C[p] for p in range(a, z) if p in PAGE2C)); links.append({'ids': ids, 't': f'cap. {num} · {t}'})
nU = len(FU); nN = len(NO); nL = sum(1 for p in P if p in PAGE2C)
AUT = f'Segovia Vera FJ (2026). {TIT}. {FECHA} (documento propio, {NPAG} páginas; incrustado en esta edición)'
o = {'id': OBRA, 'n': f'{TIT} (Segovia Vera)', 'ab': 'Espectro depresivo mayor', 'k': 'con', 'vw': 'nos', 'sp': 'dep', 'ring': 3, 'trad': 'clinical', 'cs': 'm',
     'al': ['Depresiones no maniacodepresivas'],
     'desc': f'Volumen de {NPAG} páginas de F. J. Segovia Vera, fechado el {FECHA}, sobre las depresiones sin manía ni hipomanía. Separa las formas que la etiqueta «depresión mayor» reúne, muestra dónde se cruzan y dice con qué grado de evidencia se sostiene cada una. '
             f'Se ordena en dieciséis capítulos con {nL} láminas y una síntesis por capítulo, que distingue lo establecido, lo que está en discusión y lo abierto: ' + '; '.join(f'{c[0]} {c[1][0].lower() + c[1][1:]}' for c in CAPS) +
             '. Complementa al Atlas clínico-geométrico del espectro afectivo, dedicado sobre todo al trastorno bipolar. En el atlas nosológico sus láminas están repartidas por temas: cada concepto reúne en su ficha las que lo tratan, con un botón que abre su página.',
     'feats': ['Cada lámina une una figura, elegida según el tipo de dato, con la prosa que explica de dónde sale, qué lo limita y con qué otra se relaciona',
               'La franja inferior separa lo que el estudio demuestra de lo que no demuestra o se discute',
               'Naturaleza de la afirmación: F criterio formal, E hallazgo empírico, H hipótesis o propuesta; nivel de evidencia de E1 (guía) a E7 (preclínico)',
               'El nivel describe el diseño del estudio, y no el tamaño del efecto ni la calidad de cada trabajo',
               f'Bibliografía de {nU} artículos con PMID y DOI, y {nN} fuentes normativas y reguladoras (pp. 126–145)'],
     'sec': [{'t': 'Recorrido del volumen', 'x': 'Guía de lectura (p. 2) · índice de láminas (pp. 3–4) · ' + ' · '.join(f'cap. {c[0]}, {c[1][0].lower() + c[1][1:]} (pp. {c[2]}–{c[3]})' for c in CAPS) + ' · índice de fármacos y materias (p. 125) · bibliografía (pp. 126–145).'},
             {'t': 'Del libro a las fichas', 'x': 'Cada capítulo, con los temas y conceptos del atlas nosológico que reúnen sus láminas. Un mismo concepto puede recoger láminas de varios capítulos.', 'links': links}],
     'note': 'Obra propia de revisión narrativa. No es fuente primaria: cada afirmación debe contrastarse con el artículo, la clasificación o la ficha técnica que la sostiene, citados en cada lámina. '
             'Una parte de los artículos se ha consultado solo por su resumen. Las cohortes y los ensayos reúnen formas distintas de depresión bajo un mismo diagnóstico, lo que limita lo que puede decirse de cada una.',
     'refs': [AUT], 'rel': ['mapa_integr', 'ddm', 'ep_depmay', 'emel', 'dpsic', 'ddp', 'eatip', 'danx', 'dm_heterogeneidad', 'dep_neurotica', 'curso_dm', 'suicidio_dm', 'ad_eficacia', 'dep_eleccion_tto', 'psicoter_dep', 'potenciacion_dep'],
     'origen': 'espectro-depresivo', 'ev': 'obs', 'y': None}
o.pop('y'); BY[OBRA] = o; NEW.append(o); une('mapa_integr', OBRA)
ALL = NODES + NEW; ids = {n['id'] for n in ALL}; assert len(ids) == len(ALL)
for n in ALL: assert all(r in ids for r in n.get('rel') or []), n['id']
print('nodos', NBASE, '→', len(ALL), dict(STAT))
sin = [(k, r['x'][:70]) for k, v in SCAP.items() for r in v if not r['pp']]
print('síntesis sin ficha:', sin)
if WRITE:
    open(os.path.join(SRC, 'data', 'nodes.jsonl'), 'w', encoding='utf8').write(''.join(json.dumps(n, ensure_ascii=False) + '\n' for n in ALL))
else: json.dump({c['id']: BY[c['id']] for c in CAT}, open(os.environ.get('PREV', '/dev/null'), 'w'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- galería: una lámina por síntesis de capítulo (serie dep_sintesis)
DRAW = r"""
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: 'mat', cap: CAP, refs: REFS, nodes: NODES, serie: { id: 'dep_sintesis', t: 'Síntesis de los capítulos de «El espectro depresivo mayor»', i: SI } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: 'Idea central del capítulo, tabla de síntesis con la naturaleza y el nivel de cada afirmación, lectura del conjunto e índice de temas y conceptos.' });
    let y = F.band(100, 'Idea central del capítulo', { n: 1 }) + 24;
    const q = F.box('q', { x: X, y, w: IW, type: 'q', fs: 21, node: 'espectro_dep_mayor', title: DATA.t, text: DATA.e });
    y = q.y + q.h + 34;
    y = F.band(y, 'Síntesis: lo establecido, lo que está en discusión y lo abierto', { n: 2 }) + 20;
    let prev = '';
    const rows = DATA.rows.map(([g, l, t]) => { const r = [{ t: g === prev ? '' : g, bold: true }, l, t]; prev = g; return r; });
    const t = F.table({ x: X, y, fs: 17, cols: [{ w: 210, label: 'Bloque' }, { w: 330, label: 'Prueba y nivel' }, { w: IW - 540, label: 'Afirmación y fuente' }], rows });
    y = t.y + 30;
    const nb = F.box('prev', { x: X, y, w: IW, type: 'act', fs: 18, align: 'left', title: 'Lectura del conjunto (interpretación)', text: DATA.tesis }); y = nb.y + nb.h + 34;
    y = F.band(y, 'Temas y conceptos del capítulo (pp. ' + DATA.pp + ')', { n: 3 }) + 20;
    const cw = (IW - 30) / 2;
    const par = (L, w0, l0, l1) => {
      const h = Math.ceil(L.length / 2), mk = Q => Q.map(([p, tt, id]) => [p, { t: tt, node: id }]);
      const c = [{ w: w0, label: l0 }, { w: cw - w0, label: l1 }];
      const a = F.table({ x: X, y, fs: 16, cols: c, rows: mk(L.slice(0, h)) });
      const b = L.length > 1 ? F.table({ x: X + cw + 30, y, fs: 16, cols: c, rows: mk(L.slice(h)) }) : a;
      y = Math.max(a.y, b.y) + 30;
    };
    par(DATA.lams, 210, 'Páginas', 'Tema o concepto (enlace a su ficha)');
    if (DATA.rel.length) { y = F.band(y, 'Otras fichas del atlas nosológico relacionadas', { n: 4 }) + 20; par(DATA.rel, 200, 'Vista', 'Ficha (enlace)'); }
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM });
    F.footer(FOOT);
    return F;
  }
};
"""
VWN = {'nos': 'Nosología', 'sem': 'Semiología', 'eti': 'Etiopatogenia', 'ter': 'Terapéutica', 'hist': 'Historia'}
J = lambda x: json.dumps(x, ensure_ascii=False)
def galeria():
    keys = []
    for num, t, a, z, ps in CAPS:
        d = P[ps]; key = 'mat_dep_sintesis_cap%02d' % num; ks = []
        title = f'Espectro depresivo mayor, capítulo {num}: {t}. Síntesis con nivel de evidencia'
        rows = [[r['g'], (r['niv'][:1].upper() + r['niv'][1:]) or 'Sin nivel asignado', con_fuente(r)] for r in SCAP[num]]
        for r in SCAP[num]:
            for k in r['ks']:
                if k not in ks: ks.append(k)
        L = collections.OrderedDict()
        for p in range(a, z): L.setdefault(PAGE2C[p], []).append(p)
        pr = lambda q: ('p. ' + str(q[0])) if len(q) == 1 else (f'pp. {q[0]}–{q[-1]}' if q[-1] - q[0] == len(q) - 1 else 'pp. ' + ', '.join(map(str, q[:-1])) + ' y ' + str(q[-1]))
        lams = [[pr(q), BY[i]['n'], i] for i, q in L.items()]
        cnt = collections.Counter(r for i in L for r in BY[i].get('rel') or [] if r not in L and r not in (OBRA, 'mapa_integr'))
        rel = [[VWN.get(BY[r]['vw'], BY[r]['vw']), BY[r]['n'], r] for r, _ in sorted(cnt.items(), key=lambda x: (-x[1], BY[x[0]]['n']))[:10]]
        cap = (f'Síntesis del capítulo {num} de «{TIT}» (pp. {a}–{z}). Distingue lo establecido, lo que está en discusión y lo abierto. Cada afirmación lleva la naturaleza de la prueba, su nivel de evidencia '
               '(E1 guía, E2 metaanálisis o revisión sistemática, E3 ensayo, E4 cohorte, estudio transversal o análisis post hoc, E5 serie o estudio abierto, E6 opinión de experto o consenso, E7 preclínico) y su fuente, '
               'desarrollada en las referencias. Debajo figuran la lectura del conjunto, que es interpretación, y el índice de temas y conceptos del atlas nosológico que recogen las láminas del capítulo. '
               'El nivel describe el tipo de fuente, y no el tamaño del efecto ni la importancia clínica.')
        lim = f'Síntesis editorial fechada el {FECHA}. No sustituye a la lectura de las fuentes, a los manuales ni a la ficha técnica vigente, y no contiene recomendaciones individuales.'
        foot = f'Fuente: Segovia Vera FJ, {TIT} (2026), pp. {a}–{z}. Fuentes completas en las referencias. Esquema docente.'
        DATA = {'t': d['t'], 'e': prosa(d['e'], ks), 'rows': rows, 'tesis': prosa(d['tesis'], ks), 'lams': lams, 'rel': rel, 'pp': f'{a}–{z}'}
        nodes = ([OBRA] + sorted(L, key=lambda i: -len(L[i])))[:12]
        mod = (f'// Síntesis del capítulo {num} de «{TIT}» (generado por trabajo/ampliacion_depresion.py; se edita allí).\n'
               f'const KEY = {J(key)}, TITLE = {J(title)}, CAP = {J(cap)}, SI = {num - 1};\nconst REFS = {J([AUT] + [ref(k) for k in ks])};\nconst NODES = {J(nodes)};\n'
               f'const LIM = {J(lim)}, FOOT = {J(foot)};\nconst DATA = {J(DATA)};' + DRAW)
        open(os.path.join(SRC, 'figsrc', key + '.js'), 'w', encoding='utf8').write(mod); keys.append(key)
    print('galería:', ' '.join(keys))
if WRITE: galeria()
