#!/usr/bin/env python3
"""Ampliación ordenada del atlas nosológico con el Atlas clínico-geométrico del espectro afectivo.

Cada lámina del atlas geométrico pasa a ser un apartado de la ficha del tema o concepto que trata
(catálogo en trabajo/catalogo_ampliacion.py). No se crean nodos de capítulo ni de monografía: los
conceptos nuevos se colocan en la vista, el sector y el anillo que les corresponden, sin año, y las
monografías farmacológicas van como apartados de los nodos de cada fármaco.

Uso: python3 trabajo/ampliacion_ordenada.py <breviario_datos.json> <ATLAS.pdf> <versión> <fecha> [--write]
     p. ej. ... breviario_datos_v5_19.json ATLAS_v5_19.pdf v5.19 "22 de diciembre de 2026" --write
     Con la variable AG_SALIDA los nodos se escriben en ese archivo y no en src/data/nodes.jsonl; después,
     trabajo/fusionar_version.py lleva a los nodos vigentes solo lo que cambia entre dos ediciones.
La entrada son los datos del libro (capítulos, láminas, síntesis y bibliografía) y el PDF (para leer
la tesis y los recuadros de cada lámina). Es idempotente: antes de aplicar, retira lo que añadió.
"""
import json, re, sys, subprocess, collections, os
sys.path.insert(0, os.path.dirname(__file__))
from catalogo_ampliacion import CAT, APARTES, RUBRO, RECUADROS

SRC = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'nodes.jsonl')
SALIDA = os.environ.get('AG_SALIDA') or SRC
BD, PDF, VER, FECHA = sys.argv[1:5]
WRITE = '--write' in sys.argv
D = json.load(open(BD, encoding='utf8'))
ATLAS = 'Atlas clínico-geométrico del espectro afectivo'
ORIG = 'atlas-geometrico'
SEC0 = 'Láminas del atlas geométrico'
SYNT = 'Síntesis del atlas geométrico'

# ---------------------------------------------------------------- nodos de partida (sin lo añadido antes)
BASE = os.environ.get('AG_BASE', 'c3f78eb')   # commit con los 1.350 nodos de partida
NODES = [json.loads(l) for l in subprocess.run(['git', 'show', f'{BASE}:src/data/nodes.jsonl'], capture_output=True, text=True,
         cwd=os.path.dirname(os.path.abspath(__file__)), check=True).stdout.splitlines() if l.strip()]
NEWIDS = {c['id'] for c in CAT if c['new']}
BY = {n['id']: n for n in NODES}

# ---------------------------------------------------------------- texto de las láminas
_cache = [''] + subprocess.run(['pdftotext', PDF, '-'], capture_output=True, text=True).stdout.split('\f')
def ptext(p): return _cache[p]
def blocks(L):
    B, cur = [], []
    for l in L:
        if l.strip(): cur.append(l.strip())
        elif cur: B.append(cur); cur = []
    if cur: B.append(cur)
    return B
def clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return s.replace(' ,', ',').replace(' .', '.')
HDR = re.compile(r'^[FEIHG](/[FEIHG])* · ')
TAG = re.compile(r'^[FEIHG](/[FEIHG])*( · [^|]{0,80})?$')
FOOT = re.compile(r'SEGOVIA VERA|MODELO DEL ATLAS|^ATLAS CLÍNICO|^CAP\. ')
def page(p):
    L = [l for l in ptext(p).replace('\f', '').split('\n') if not FOOT.search(l)]
    B = blocks(L)
    hb = None
    for i, b in enumerate(B[:5]):
        if HDR.match(b[0]): hb = i; break
    if hb is None: return {'sub': '', 'rel': [], 'boxes': []}
    hdr = clean(' '.join(B[hb]))
    tb = B[hb + 1] if hb + 1 < len(B) else []
    sub = ' '.join(tb[1:])
    sub = sub[:sub.rfind('.') + 1] if '.' in sub else ''
    rel = []
    m = re.search(r'relación con pp?\. ([\d ,y–-]+)', hdr)
    if m: rel = [int(x) for x in re.findall(r'\d+', m.group(1))]
    boxes = []
    for i in range(hb + 2, len(B) - 1):
        b = B[i]
        if len(b) == 1 and TAG.match(b[0]):
            head = ' '.join(B[i - 1]) if len(B[i - 1]) <= 2 else ''
            if head and (head[0].islower() or re.fullmatch(r'[\d ,.%–:·()-]+', head) or len(head) > 90 or head.endswith('.')): head = ''
            para = clean(' '.join(B[i + 1]))
            if len(para) > 70 and para[-1] in '.)»' and para[0].isupper():
                boxes.append({'h': clean(head), 't': para})
    return {'sub': clean(sub), 'rel': rel, 'boxes': boxes}

# ---------------------------------------------------------------- bibliografía
REFS = {r[0]: r for r in D['refs']}
def bib_first(a, z):
    """P01–P18 no están en las tablas del volcado: se leen de las primeras páginas de la bibliografía."""
    L = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(a), '-l', str(z), PDF, '-'], capture_output=True, text=True).stdout.splitlines()]
    cur, buf = None, []
    for ln in L:
        if re.fullmatch(r'P\d\d', ln): cur, buf = ln, []; continue
        if cur is None or not ln: continue
        if ln.startswith('DOI ') or ' | PMID ' in ln or ln.startswith('PMID '):
            doi = re.search(r'DOI (\S+)', ln); pm = re.search(r'PMID (\d+)', ln)
            title, cita = buf[0], ' '.join(buf[1:])
            if ' et al. ' in cita: au, src = cita.split(' et al. ', 1); au += ' et al.'
            else: au, src = cita.split('. ', 1) if '. ' in cita else (cita, '')
            REFS.setdefault(cur, [cur, title, au, src, doi.group(1) if doi else '', pm.group(1) if pm else ''])
            cur = None; continue
        buf.append(ln)
bib_first(D['bib'][0], D['bib'][0] + 6)
NMETHOD = {
 'N1': ['N1', 'DSM-5-TR: actualización y cambios en los trastornos bipolares I y II (fichas oficiales)', 'American Psychiatric Association', '2022; consultado el 28-oct-2026', 'psychiatry.org/psychiatrists/practice/dsm/updates-to-dsm/updates-to-dsm-5-tr-criteria-text', ''],
 'N2': ['N2', 'Persistent Depressive Disorder: retirada de «dysthymia» y especificadores inaplicables (DSM-5-TR)', 'American Psychiatric Association', '2022; consultado el 28-oct-2026', 'psychiatry.org (APA-DSM5TR-PersistentDepressive.pdf)', ''],
 'N3': ['N3', 'Clinical descriptions and diagnostic requirements for ICD-11 mental, behavioural and neurodevelopmental disorders (CDDR)', 'Organización Mundial de la Salud', 'Ginebra: OMS; 2024. ISBN 9789240077263; consultado el 28-oct-2026', 'who.int/publications/i/item/9789240077263', ''],
 'N4': ['N4', 'Selected Health Conditions and Likelihood of Improvement with Treatment (criterios del DSM-5)', 'National Academies of Sciences, Engineering, and Medicine', 'Washington, DC: National Academies Press; 2019; consultado el 28-oct-2026', 'ncbi.nlm.nih.gov/books/NBK559511', ''],
 'N5': ['N5', 'Bipolar disorder: assessment and management. Clinical guideline CG185, recomendaciones por fase', 'National Institute for Health and Care Excellence (NICE)', '2014, actualizada; consultada el 28-oct-2026', 'nice.org.uk/guidance/cg185/chapter/recommendations', ''],
 'N6': ['N6', 'Entitlement eligibility guidelines: bipolar and related disorders', 'Veterans Affairs Canada', 'Revisión de 2025; consultada el 28-oct-2026', 'veterans.gc.ca (entitlement-eligibility-guidelines, bipolar and related disorders)', ''],
}
for k, v in NMETHOD.items(): REFS.setdefault(k, v)
KEYMAP = {'P262': 'P07', 'P549': 'P15', 'P676': 'P16', 'P892': 'P13', 'P602': 'P563', 'P619': 'P564', 'P620': 'P243'}
PART = {'de', 'del', 'la', 'van', 'von', 'der', 'den', 'di', 'da', 'dos', 'das', 'le', 'du', 'y', 'ten', 'st'}
GROUPW = re.compile(r'[()]|[Gg]roup|Committee|Consortium|Collaborat|Network|Task Force|Society|Working|Investigators|Association|Organi[sz]ation|Institute|Agency|Agencia|Administration|Foundation')
def authors(a):
    a = a.strip().rstrip('.')
    etal = a.endswith('et al')
    a = re.sub(r',? et al$', '', a)
    out = []
    for nm in [x.strip() for x in re.split('[,;]', a) if x.strip()]:
        parts = nm.split()
        if len(parts) == 2 and re.fullmatch(r'[A-Z]{1,3}(-[A-Z])?', parts[1]): out.append(nm); continue
        if len(parts) < 2 or GROUPW.search(nm): out.append(nm); continue
        i = len(parts) - 1
        while i > 1 and parts[i - 1].lower() in PART: i -= 1
        sur = ' '.join(parts[i:]); giv = parts[:i]
        ini = ''.join('-'.join(y[0] for y in g.split('-') if y) for g in giv if g[0].isalpha())
        out.append(f'{sur} {ini}'.strip())
    return ', '.join(out) + (' et al.' if etal else '')
def year_of(r):
    if r[0] == 'N79': return 2026      # fichas de 2019 a 2025, consultadas en 2026
    m = re.search(r'\b(1[89]\d\d|20\d\d)\b', r[3])
    return int(m.group(1)) if m else None
def fmt(key):
    r = REFS.get(key)
    if not r: return None
    k, title, au, src, ident, pmid = r
    y = year_of(r); title = title.strip().rstrip('.')
    if key[0] == 'P':
        m = re.match(r'^(.*?)\.\s*(\d{4})[^;]*;\s*(.*)$', src)
        jr = (m.group(1) + ' ' + m.group(3)).rstrip('.') if m else src.rstrip('.')
        s = f'{authors(au)}' + (f' ({y}). ' if y else '. ') + f'{title}. {jr}'
        if ident and ident.startswith('10.'): s += f' · doi:{ident}'
        if pmid: s += f' · PMID {pmid}'
        return s
    return f'{au.rstrip(".")}' + (f' ({y}). ' if y else '. ') + f'{title}. {src.rstrip(".")}' + (f' · {ident}' if ident else '')
ORGS = [('Food and Drug', 'FDA'), ('European Medicines', 'EMA'), ('Agencia Española de Medicamentos', 'AEMPS'), ('National Institute for Health and Care', 'NICE'),
        ('American Psychiatric Association', 'APA'), ('Organización Mundial', 'OMS'), ('World Health Organization', 'OMS'), ('National Academies', 'NASEM'),
        ('Veterans Affairs Canada', 'Veterans Affairs Canada'), ('Canadian Network', 'CANMAT'), ('International Society for Bipolar', 'ISBD'),
        ('World Federation of Societies', 'WFSBP'), ('British Association', 'BAP'), ('Royal Australian', 'RANZCP')]
def cite(key):
    """Clave del atlas -> cita autor-año legible."""
    key = KEYMAP.get(key, key)
    r = REFS.get(key)
    if not r: return None
    y = year_of(r)
    au = re.sub(r'\s*\(eds?\.?\)', '', r[2].strip().rstrip('.')).strip()
    if key[0] == 'P' and '; ' in au: au = au.split('; ')[0] + ', et al'      # grupo de estudio tras los autores
    if key[0] == 'N':
        lab = next((ab for pat, ab in ORGS if pat in au), None)
        if not lab:
            lab = re.split(r',| y | and ', au)[0].strip()
            if len(lab) > 40: lab = lab[:40].rsplit(' ', 1)[0]
        return f'{lab}, {y}' if y else lab
    names = authors(au) if key[0] == 'P' else au
    first = re.split(r',| y | and |;', names)[0].strip()
    if key[0] == 'P' and not GROUPW.search(first):
        first = re.sub(r' [A-Z]{1,3}(-[A-Z])?$', '', first)
    else:
        first = re.sub(r'\s*\((?:eds?|coords?)\.?\)', '', first)
        ws = first.split()
        if key[0] == 'L' and len(ws) >= 2 and not GROUPW.search(first): first = ws[-1]
    many = ('et al' in au) or (len(re.split(r',| y | and ', au)) > 2)
    two = not many and len(re.split(r',| y | and ', au)) == 2
    if two:
        second = re.split(r',| y | and ', names)[1].strip()
        second = re.sub(r' [A-Z]{1,3}(-[A-Z])?$', '', second) if key[0] == 'P' else second.split()[-1]
        lab = f'{first} y {second}'
    else:
        lab = first + (' et al.' if many else '')
    return f'{lab}, {y}' if y else lab
def expand(tok):
    out = []
    for m in re.finditer(r'([PNL])(\d{1,4})(?:\s*[–-]\s*\1?(\d{1,4}))?', tok):
        pre, a, b = m.group(1), int(m.group(2)), m.group(3)
        rng = range(a, int(b) + 1) if b and int(b) > a and int(b) - a < 40 else [a]
        for i in rng:
            k = f'{pre}{i:02d}' if pre in 'PL' else f'{pre}{i}'
            k = KEYMAP.get(k, k)
            if k not in out: out.append(k)
    return out
KEYSEQ = re.compile(r'\b[PNL]\d{1,4}(?:\s*[–-]\s*[PNL]?\d{1,4})?(?:(?:\s*,\s*|\s*;\s*|\s+y\s+)[PNL]\d{1,4}(?:\s*[–-]\s*[PNL]?\d{1,4})?)*\b')
MISS = collections.Counter(); USED = collections.Counter()
def prose(s, keys=None):
    """Sustituye las claves del atlas por citas autor-año y retira las remisiones internas."""
    s = re.sub(r'\b(revisiones|artículos|estudios|PDF) de la carpeta\b', r'\1', s)
    s = re.sub(r'\s*\bD\d\d\b(?:\s*[,;y]\s*\bD\d\d\b)*', '', s)              # dosieres del anexo (material del autor)
    s = re.sub(r'\b(L1[34]|L\d\d), (pág|cap|p)\.', r'\1, \2.', s)
    def rep(m):
        ks = expand(m.group(0))
        cs = []
        for k in ks:
            c = cite(k)
            if c: cs.append(c); USED[k] += 1
            else: MISS[k] += 1
            if keys is not None and k not in keys and c: keys.append(k)
        if not cs: return ''
        if len(cs) > 4: cs = cs[:3] + [f'y otros {len(cs) - 3}']
        return '; '.join(cs)
    s = KEYSEQ.sub(rep, s)
    s = re.sub(r'\b((?:1[89]|20)\d\d)(?:, \1)+\b', r'\1', s)                    # «Autor, 2009, 2009»
    s = re.sub(r'\b((?:1[89]|20)\d\d)(?:–\d\d)?; ((?:1[89]|20)\d\d)\)', lambda m: m.group(0), s)
    s = re.sub(r'\(\s*[;,]\s*', '(', s); s = re.sub(r'\s*[;,]\s*\)', ')', s); s = re.sub(r'\(\s*\)', '', s)
    s = re.sub(r'\bpp?\. \d+(?:[–-]\d+)?(?:,? (?:y|pp?\.) \d+(?:[–-]\d+)?)*(?= del atlas| de este atlas)', '', s)
    s = ATLASP.sub(lambda m: m.group(0) if re.search(r'(?:1[89]|20)\d\d,\s*$', s[max(0, m.start() - 8):m.start()]) or not all(int(x) in ENT for x in re.findall(r'\d+', m.group(1))) else m.group(0) + ' del atlas', s)
    return clean(s)
ATLASP = re.compile(r'\bpp?\. (\d{1,4}(?:[–-]\d{1,4})?(?:(?:, | y )\d{1,4}(?:[–-]\d{1,4})?)*)(?! del atlas)(?![\d–-])')
def keys_of(s):
    return [k for m in KEYSEQ.finditer(re.sub(r'\bD\d\d\b', '', s)) for k in expand(m.group(0))]

# ---------------------------------------------------------------- láminas
ENT = {}
for c in D['chapters']:
    for e in c['entries']: ENT[e['p']] = (c, e)
EV = {1: 'E1, guía', 2: 'E2, metaanálisis o revisión sistemática', 3: 'E3, ensayo', 4: 'E4, cohorte o estudio transversal', 5: 'E5, serie o estudio abierto', 6: 'E6, opinión de experto o consenso', 7: 'E7, preclínico'}
def lamina(p):
    c, e = ENT[p]
    P = page(p)
    keys = []
    title = re.sub(r'\s+·\s+', ' · ', e['title']).strip()
    lead = prose(e['lead'], keys)
    sub = prose(P['sub'], keys) if P['sub'] else ''
    ws = lambda x: set(w for w in re.findall(r'\w+', x.lower()) if len(w) > 3)
    if sub and (sub[:40] in lead or (ws(sub) and len(ws(sub) & ws(lead)) / len(ws(sub)) > 0.45)): sub = ''
    li = []
    for b in P['boxes'][:5]:
        t = prose(b['t'], keys)
        if t[:50] in lead or len(t) < 60 or any(t[:50] in x for x in li): continue
        b['h'] = next((v for (q, ini), v in RUBRO.items() if q == p and b['t'].startswith(ini)), b['h'])
        h = prose(re.sub(r'^(?:[FEIHG](?:/[FEIHG])* · )+', '', b['h'])).strip(' ·:.') if b['h'] else ''
        li.append((h + ': ' if h else '') + t)
        if len(li) == 4: break
    if p in RECUADROS: li = [h + ': ' + prose(t, keys) for h, t in RECUADROS[p]]
    for k in e.get('keys', []):
        for kk in expand(k):
            if kk not in keys and REFS.get(kk): keys.append(kk)
    sec = {'t': title, 'x': (sub + ' ' + lead).strip(), 'pdf': p}
    if li: sec['li'] = li
    return sec, keys, P['rel'], c

# ---------------------------------------------------------------- síntesis de los capítulos
PAGE2C = {p: cat['id'] for cat in CAT for p in cat['pages']}
CATK = collections.defaultdict(collections.Counter)   # clave -> conceptos que la citan
LAM = {}
for cat in CAT:
    for p in cat['pages']:
        sec, keys, rel, c = lamina(p)
        LAM[p] = (sec, keys, rel, c)
        for k in keys: CATK[k][cat['id']] += 1
SYN = collections.defaultdict(list)
for c in D['chapters']:
    for col, items in c['synth']:
        for lvl, txt in items:
            ks = keys_of(txt)
            score = collections.Counter()
            for k in ks:
                tot = sum(CATK[k].values())
                for cid, n in CATK[k].items(): score[cid] += n / tot
            if not score: continue
            best = score.most_common(1)[0][0]
            SYN[best].append(f'{col} ({EV.get(lvl, "E%s" % lvl)}): {prose(txt)}')

# ---------------------------------------------------------------- índice de PMID de los nodos previos
PMIDX = collections.defaultdict(set)
for n in NODES:
    for r in n.get('refs', []):
        for m in re.finditer(r'PMID (\d+)', r): PMIDX[m.group(1)].add(n['id'])
def pm(k):
    r = REFS.get(k); return r[5] if r and r[5] else None

# ---------------------------------------------------------------- aplicar el catálogo
NOTE = ('Cada apartado resume una lámina del {a} (Segovia Vera, {v}, {f}): su tesis, sus recuadros y sus fuentes, '
        'con un botón que abre esa página del PDF incrustado. En la síntesis, cada afirmación lleva su nivel de evidencia: '
        'E1 guía, E2 metaanálisis o revisión sistemática, E3 ensayo, E4 cohorte, estudio transversal o análisis post hoc, '
        'E5 serie o estudio abierto, E6 opinión de experto o consenso, E7 estudio preclínico.')
EVX = 'Afirmaciones de la síntesis de capítulo del atlas que se apoyan en estas láminas, con su nivel de evidencia.'
STAT = collections.Counter(); OUT = []; BACK = collections.defaultdict(list)
for cat in CAT:
    secs, keys, rels = [], [], list(cat['rel'])
    for p in cat['pages']:
        sec, ks, rel, c = LAM[p]
        secs.append(sec)
        for k in ks:
            if k not in keys: keys.append(k)
        for q in rel:
            t = PAGE2C.get(q)
            if t and t != cat['id'] and t not in rels: rels.append(t)
    cnt = collections.Counter()
    for k in keys:
        for o in sorted(PMIDX.get(pm(k) or '-', ())):
            if o != cat['id']: cnt[o] += 1
    for o, _ in cnt.most_common(5):
        if o not in rels: rels.append(o)
    pages = cat['pages']
    rango = ', '.join(map(str, pages)) if len(pages) <= 4 else f'{pages[0]}–{pages[-1]}'
    head = {'t': SEC0, 'x': f'{len(pages)} lámina{"s" if len(pages) > 1 else ""} del {ATLAS} ({VER}, {FECHA}; p{"p" if len(pages) > 1 else ""}. {rango}). '
            'Cada apartado resume una lámina (su tesis, sus recuadros y sus fuentes) y tiene un botón que abre esa página del PDF incrustado.'}
    syn = SYN.get(cat['id'], [])
    if cat['new']:
        if cat['id'] in BY: raise SystemExit('id ya existe: ' + cat['id'])
        n = {'id': cat['id'], 'n': cat['n'], 'ab': cat['ab'], 'k': cat['k'], 'vw': cat['vw'], 'sp': cat['sp'], 'ring': cat['ring'],
             'trad': cat['trad'], 'cs': 'm', 'desc': cat['desc'], 'feats': syn[:6] if syn else [s['x'].split('. ')[0].rstrip('.') + '.' for s in secs[:3]],
             'sec': [head] + secs + ([{'t': SYNT, 'x': EVX, 'li': syn[6:]}] if len(syn) > 6 else []),
             'note': NOTE.format(a=ATLAS, v=VER, f=FECHA), 'refs': [], 'rel': [], 'origen': ORIG,
             'pdf': {'doc': 'mapa_integr', 'm': 'Atlas integral', 'p': pages[0]}}
        ev = collections.Counter()
        for s in syn:
            m = re.search(r'\(E(\d)', s)
            if m: ev[int(m.group(1))] += 1
        n['ev'] = {1: 'guia', 2: 'meta', 3: 'ecr', 4: 'obs', 5: 'obs', 6: 'hip', 7: 'hip'}[min(ev)] if ev else ('fen' if cat['trad'] == 'phenom' else 'obs')
        if cat['grp']: n['grp'] = cat['grp']
        if cat['tags']: n['tags'] = cat['tags']
        BY[n['id']] = n; OUT.append(n); STAT['nuevos'] += 1
    else:
        n = BY[cat['id']]
        if not pages: continue
        n['sec'] = n.get('sec', []) + [head] + secs + ([{'t': SYNT, 'x': EVX, 'li': syn}] if syn else [])
        n['pdf'] = {'doc': 'mapa_integr', 'm': 'Atlas integral', 'p': pages[0]}
        if cat['grp']: n['grp'] = cat['grp']
        STAT['ampliados'] += 1
    have = set(re.findall(r'PMID (\d+)', ' '.join(n['refs'])))
    for k in keys:
        f = fmt(k)
        if not f: continue
        if pm(k) and pm(k) in have: continue
        n['refs'].append(f); have.add(pm(k) or '')
    for r in rels:
        if r != n['id'] and r not in n['rel']: n['rel'].append(r)
        BACK[r].append(n['id'])
    STAT['laminas'] += len(pages)
# enlaces de vuelta (los conceptos nuevos aparecen en las fichas que los citan)
for t, srcs in BACK.items():
    if t in BY:
        for s in srcs:
            if s in NEWIDS and s not in BY[t]['rel'] and s != t: BY[t]['rel'].append(s)
# apartados sueltos: la parte de una lámina común que corresponde a cada ficha
for ap in APARTES:
    n = BY[ap['id']]; ks = []
    x = prose(ap['x'], ks)
    pl = f'Un apartado tomado de una lámina del {ATLAS} ({VER}, {FECHA}; p. {ap["p"]}), con un botón que abre esa página del PDF incrustado.'
    n['sec'] = n.get('sec', []) + [{'t': SEC0, 'x': pl}, {'t': ap['t'], 'x': x, 'pdf': ap['p']}]
    n['pdf'] = {'doc': 'mapa_integr', 'm': 'Atlas integral', 'p': ap['p']}
    have = set(re.findall(r'PMID (\d+)', ' '.join(n['refs'])))
    for k in ks:
        if pm(k) and pm(k) in have: continue
        if fmt(k) and fmt(k) not in n['refs']: n['refs'].append(fmt(k))
    if PAGE2C[ap['p']] not in n['rel']: n['rel'].append(PAGE2C[ap['p']])
    if n['id'] not in BY[PAGE2C[ap['p']]]['rel']: BY[PAGE2C[ap['p']]]['rel'].append(n['id'])
    STAT['apartes'] += 1
# limpiar enlaces a ids inexistentes
for n in BY.values():
    n['rel'] = [r for r in dict.fromkeys(n.get('rel', [])) if r in BY and r != n['id']]
STAT['refs_sin_resolver'] = sum(MISS.values())
print(dict(STAT), MISS.most_common(20), file=sys.stderr)

# ---------------------------------------------------------------- ficha del propio atlas: edición e índice del libro a las fichas
def ficha_atlas():
    m = BY['mapa_integr']
    npag = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', PDF], capture_output=True, text=True).stdout).group(1))
    caps = D['chapters']
    ncap = sum(1 for c in caps if c['num'].isdigit())
    nP = sum(1 for k in REFS if k[0] == 'P'); nN = sum(1 for r in D['refs'] if r[0][0] == 'N'); nL = sum(1 for k in REFS if k[0] == 'L')
    an, bib = D['annex'], D['bib']
    idx = (bib[1] + 1, npag - 1) if npag - 1 > bib[1] else None      # índices, entre la bibliografía y la contraportada
    m['n'] = f'{ATLAS} (Segovia Vera, {VER})'
    m['desc'] = (f'Atlas visual de {npag:,} páginas de F. J. Segovia Vera (edición {VER}, fechada el {FECHA}) sobre nosología, fenomenología, curso, '
        f'biología y tratamiento en el espectro afectivo. Se ordena en dieciséis capítulos y un apéndice (pp. {caps[0]["a"]}–{caps[-1]["z"]}), cada capítulo con una portada '
        '(pregunta clínica, mapa de láminas y tres ideas) y una síntesis en tres columnas (establecido, propuesta, abierto) en la que cada afirmación lleva su nivel de evidencia E1–E7 '
        '(glosario en la p. 4) y su fuente. Capítulos: ' + '; '.join(f'{c["num"]} {c["title"][0].lower() + c["title"][1:]}' for c in caps if c['num'].isdigit()) +
        f'; apéndice de lecturas, glosario y método. Cierra con el método, las fuentes normativas y el catálogo de dosieres (pp. {caps[-1]["z"] + 1}–{an[0] - 1}), un anexo de fichas técnicas '
        f'de trece monoterapias bipolares del Atlas Glífico (pp. {an[0]}–{an[1]}) y la bibliografía verificada (pp. {bib[0]}–{bib[1]}): {nP:,} publicaciones con DOI y enlace a PubMed, '
        f'{nN} fuentes normativas y {nL} libros. ' + (f'Los índices finales (pp. {idx[0]}–{idx[1]}) reúnen veinte rutas de lectura, el índice ordinal de láminas y los de materias, fármacos, estudios y autores. ' if idx else '') + 'Las láminas de curso son cartas vitales semanales: una barra por semana (elevación hacia arriba, depresión hacia abajo, con los umbrales '
        'de episodio), carriles alineados de episodios, tratamiento, exposición o funcionamiento, y recuadros con las cifras de las fuentes. En el atlas nosológico, el resto de las láminas '
        'está repartido por temas: cada concepto reúne en su ficha las láminas que lo tratan, con un botón que abre su página (apartado «Del libro a las fichas»). '
        'Van incrustados cuatro documentos, que se eligen desde los botones de la ficha: el Breviario del espectro afectivo en su versión ilustrada y en su versión de texto, '
        f'síntesis clínica del atlas; el atlas integral ({VER}), y el volumen de las 37 cartas vitales de curso reunidas.').replace(',', '.', 0)
    m['desc'] = re.sub(r'(\d),(\d{3})', r'\1.\2', m['desc'])
    f = m['feats']
    f[4] = (f'Índice (p. 2): guía de lectura p. 3; glosario p. 4; capítulos 1–{ncap} en pp. {caps[0]["a"]}–{caps[-2]["z"]}; apéndice pp. {caps[-1]["a"]}–{caps[-1]["z"]}; '
            f'método, fuentes normativas y catálogo pp. {caps[-1]["z"] + 1}–{an[0] - 1}; anexo de fichas técnicas pp. {an[0]}–{an[1]}; bibliografía verificada pp. {bib[0]}–{bib[1]}' + (f'; índices y rutas de lectura pp. {idx[0]}–{idx[1]}' if idx else ''))
    c14 = next(c for c in caps if c['num'] == '14')
    f[6] = (f'Capítulo 14 (pp. {c14["a"]}–{c14["z"]}): monografías por fármaco (litio, asenapina, antipsicóticos, eutimizantes, antidepresivos, coadyuvantes y combinaciones) que separan, '
            'con fechas, la evidencia, las autorizaciones y guías, y el discurso de los manuales; en el atlas nosológico, cada monografía es un apartado de la ficha de su fármaco')
    f[7] = re.sub(r'\(pp\. \d+–\d+\)', '(pp. 243–248)', f[7])
    m['note'] = (f'Modelo propio de F. J. Segovia Vera: su valor es heurístico y docente, y la geometría es conceptual y sin calibración individual (así lo declara el propio documento). '
        f'Esta edición incrusta la {VER} ({npag:,} páginas, {FECHA}), que sustituye a todas las versiones incrustadas antes. Respecto a la v4.23, amplía el libro con la evidencia de artículos '
        'y guías originales sobre nosología, manía, depresión bipolar frente a unipolar, curso y polaridad, pronóstico y cognición, genética y neuroprogresión, y tratamientos; rediseña '
        'las figuras según el tipo de dato, y añade láminas de historia de la melancolía y de la manía, de bipolaridad juvenil, de fármacos sin indicación en el trastorno bipolar y de antiinflamatorios. Lo que el documento afirma sobre criterios, fármacos y fuentes debe contrastarse con sus páginas de método y bibliografía '
        f'(pp. {caps[-1]["z"] + 1}–{an[0] - 1} y {bib[0]}–{bib[1]}) y con las fichas técnicas vigentes.').replace(f'{npag:,}', f'{npag:,}'.replace(',', '.'))
    m['refs'][0] = f'Segovia Vera FJ (2026). Atlas clínico-geométrico del espectro afectivo: nosología, fenomenología, curso, incertidumbre. Edición {VER}, {FECHA} (documento propio, {npag:,} páginas; incrustado en esta edición)'.replace(f'{npag:,}', f'{npag:,}'.replace(',', '.'))
    m['refs'][1] = f'Segovia Vera FJ (2026). Cartas vitales de curso. Atlas clínico-geométrico del espectro afectivo {VER}, {FECHA} (documento propio; incrustado en esta edición)'
    m['refs'][2] = 'Segovia Vera FJ (2026). Breviario del espectro afectivo, ediciones ilustrada y de texto (documento propio; incrustado en esta edición)'
    rec = ' · '.join(['p. 3, guía de lectura con veinte preguntas y sus páginas', 'p. 4, glosario'] +
                     [f'pp. {c["a"]}–{c["z"]}, ' + (f'cap. {c["num"]} ({c["title"][0].lower() + c["title"][1:]})' if c['num'].isdigit() else 'apéndice (lecturas, glosario y método)') for c in caps] +
                     [f'pp. {caps[-1]["z"] + 1}–{an[0] - 1}, método, fuentes normativas y catálogo de dosieres', f'pp. {an[0]}–{an[1]}, anexo de fichas técnicas', f'pp. {bib[0]}–{bib[1]}, bibliografía verificada'] + ([f'pp. {idx[0]}–{idx[1]}, índices y rutas de lectura'] if idx else []))
    m['sec'][0] = {'t': 'Recorrido editorial del documento', 'x': f'Según el índice del documento ({VER}, p. 2): {rec}.'}
    links = []
    for c in caps:
        got = []
        for cat in sorted(CAT, key=lambda x: min(x['pages']) if x['pages'] else 9999):
            if any(c['a'] <= p <= c['z'] for p in cat['pages']) and cat['id'] not in got: got.append(cat['id'])
        if got:
            lab = f'cap. {c["num"]} · {c["title"]}' if c['num'].isdigit() else 'Apéndice'
            links.append({'ids': got, 't': f'{lab} (pp. {c["a"]}–{c["z"]})'})
    m['sec'] = [x for x in m['sec'] if x['t'] != 'Del libro a las fichas'] + [{'t': 'Del libro a las fichas', 'x': (
        'Cada capítulo del atlas, con los temas y conceptos del atlas nosológico que reúnen sus láminas. Un mismo concepto puede recoger láminas de varios capítulos. '
        'Las cartas vitales de curso y las láminas de método propio del autor no se reparten: se consultan en el PDF.'), 'links': links}]
ficha_atlas()
ALL = NODES + OUT
if WRITE:
    with open(SALIDA, 'w', encoding='utf8') as f:
        for n in ALL: f.write(json.dumps(n, ensure_ascii=False) + '\n')
else:
    json.dump([BY[c['id']] for c in CAT], open('/tmp/claude-0/w/ampliacion_preview.json', 'w'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- galería: síntesis de capítulo (serie ag_sintesis)
DRAW = r'''
const LV = {1:'E1 guía',2:'E2 metaanálisis o RS',3:'E3 ensayo',4:'E4 cohorte o transversal',5:'E5 serie o abierto',6:'E6 experto o consenso',7:'E7 preclínico'};
module.exports = {
  key: KEY,
  meta: { title: TITLE, kind: 'mat', cap: CAP, refs: REFS, nodes: NODES, serie: { id: 'ag_sintesis', t: 'Síntesis de los capítulos del atlas geométrico', i: SI } },
  draw(Fig) {
    const W = 2300, X = 50, IW = W - 2 * X;
    const F = new Fig({ key: KEY, title: TITLE, w: W, desc: 'Pregunta del capítulo, tres ideas enlazadas a sus fichas, tabla de síntesis con nivel de evidencia E1–E7, criterio de prevalencia e índice de temas y conceptos.' });
    let y = F.band(100, 'Pregunta del capítulo', { n: 1 }) + 24;
    const q = F.box('q', { x: X, y, w: IW, type: 'q', fs: 21, node: 'mapa_integr', title: DATA.q, text: DATA.qnote });
    y = q.y + q.h + 34;
    y = F.band(y, 'Tres ideas', { n: 2 }) + 24;
    const IWd = (IW - 2 * 30) / 3; const ib = DATA.ideas.map((d, i) => F.box('i' + i, { x: X + i * (IWd + 30), y, w: IWd, type: 'dx', fs: 18, node: d.node, title: d.t, text: d.x }));
    const ih = Math.max(...ib.map(b => b.h)); ib.forEach(b => b.h = ih); F._grow(y + ih);
    y += ih + 34;
    y = F.band(y, 'Síntesis: lo establecido, lo propuesto y lo abierto', { n: 3 }) + 20;
    const rows = [];
    DATA.syn.forEach(([col, items]) => items.forEach(([l, t], i) => rows.push([{ t: i ? '' : ({Establecido:'Establecido', Propuesta:'Propuesto', Abierto:'Abierto'}[col] || col), bold: true }, LV[l] || ('E' + l), t])));
    const t = F.table({ x: X, y, fs: 17, cols: [{ w: 230, label: 'Bloque' }, { w: 300, label: 'Nivel de evidencia' }, { w: IW - 530, label: 'Afirmación y fuente' }], rows });
    y = t.y + 30;
    if (DATA.note[1]) { const nb = F.box('prev', { x: X, y, w: IW, type: 'act', fs: 18, align: 'left', title: DATA.note[0] || 'Qué prevalece', text: DATA.note[1] }); y = nb.y + nb.h + 34; }
    y = F.band(y, 'Temas y conceptos del capítulo (pp. ' + DATA.pp + ')', { n: 4 }) + 20;
    const half = Math.ceil(DATA.lams.length / 2), cw = (IW - 30) / 2;
    const mk = L => L.map(([p, tt, id]) => [p, { t: tt, node: id }]);
    const t1 = F.table({ x: X, y, fs: 16, cols: [{ w: 210, label: 'Páginas' }, { w: cw - 210, label: 'Tema o concepto (enlace a su ficha)' }], rows: mk(DATA.lams.slice(0, half)) });
    const t2 = DATA.lams.length > 1 ? F.table({ x: X + cw + 30, y, fs: 16, cols: [{ w: 210, label: 'Páginas' }, { w: cw - 210, label: 'Tema o concepto (enlace a su ficha)' }], rows: mk(DATA.lams.slice(half)) }) : t1;
    y = Math.max(t1.y, t2.y) + 30;
    if (DATA.rel.length) {
      y = F.band(y, 'Otras fichas del atlas nosológico relacionadas', { n: 5 }) + 20;
      const rh = Math.ceil(DATA.rel.length / 2), mr = L => L.map(([v, tt, id]) => [v, { t: tt, node: id }]);
      const r1 = F.table({ x: X, y, fs: 16, cols: [{ w: 200, label: 'Vista' }, { w: cw - 200, label: 'Ficha (enlace)' }], rows: mr(DATA.rel.slice(0, rh)) });
      const r2 = DATA.rel.length > 1 ? F.table({ x: X + cw + 30, y, fs: 16, cols: [{ w: 200, label: 'Vista' }, { w: cw - 200, label: 'Ficha (enlace)' }], rows: mr(DATA.rel.slice(rh)) }) : r1;
      y = Math.max(r1.y, r2.y) + 30;
    }
    F.box('lim', { x: X, y, w: IW, type: 'lim', fs: 17, align: 'left', title: 'Límites', text: LIM });
    F.footer(FOOT);
    return F;
  }
};
'''
def galeria():
    VWN = {'nos': 'Nosología', 'sem': 'Semiología', 'eti': 'Etiopatogenia', 'ter': 'Terapéutica', 'hist': 'Historia'}
    AB = {n['id']: n for n in ALL}
    ATL = f'Segovia Vera FJ (2026). Atlas clínico-geométrico del espectro afectivo: nosología, fenomenología, curso, incertidumbre. Edición {VER}, {FECHA} (documento propio; incrustado en la ficha del atlas)'
    keys = []
    # cartas de curso farmacológico (cap. 15): cada carta va a la ficha de su fármaco en Terapéutica
    DRUG = [('Quetiapina', 'quetiapina'), ('Litio e interacción', 'intox_litio'), ('Valproato', 'vpa_bip'), ('Litio', 'lm_bip'), ('Aripiprazol', 'aripiprazol'),
            ('Olanzapina', 'olanzapina'), ('Cariprazina', 'cariprazina'), ('Risperidona', 'risperidona'), ('Carbamazepina', 'carbamaz'), ('Lurasidona', 'lurasidona'),
            ('Lumateperona', 'lumateperona')]
    TIT = {e['p']: e['title'] for c in D['chapters'] for e in c['entries']}
    def conc(p):
        if p in PAGE2C: return PAGE2C[p]
        m = re.match(r'Curso \d+\w? · (.*)', re.sub(r'\s+', ' ', TIT.get(p, '')))
        return next((i for w, i in DRUG if m and m.group(1).startswith(w)), None)
    for SI, c in enumerate([c for c in D['chapters'] if c['num'].isdigit()]):
        num = c['num']; key = 'mat_ag_sintesis_' + ('cap%02d' % int(num) if num.isdigit() else 'apendice')
        title = (f'Atlas geométrico, capítulo {num}: {c["title"]}. Pregunta, ideas y síntesis con nivel de evidencia' if num.isdigit()
                 else f'Atlas geométrico, apéndice: {c["title"]}. Pregunta, ideas y síntesis con nivel de evidencia')
        ks = []
        ideas = []
        for t, x, p in c['ideas']:
            m = re.search(r'\d+', p); pid = conc(int(m.group())) if m else None
            ideas.append({'t': prose(t, ks), 'x': prose(x, ks) + f' ({p} del atlas)', 'node': pid if pid in AB else 'mapa_integr'})
        syn = [[col, [[l, prose(t, ks)] for l, t in items]] for col, items in c['synth']]
        note = c.get('note') or ['', '']
        notex = ' '.join(note[1]) if isinstance(note[1], list) else note[1]
        note = [prose(note[0] or '', ks), prose(notex or '', ks)]
        lams, order = {}, []
        for e in c['entries']:
            cid = conc(e['p'])
            if cid and cid in AB:
                if cid not in lams: lams[cid] = []; order.append(cid)
                lams[cid].append(e['p'])
        def pr(L): return f'pp. {L[0]}–{L[-1]}' if len(L) > 1 and L[-1] - L[0] == len(L) - 1 else ('p. ' + str(L[0]) if len(L) == 1 else 'pp. ' + ', '.join(map(str, L[:4])) + ('…' if len(L) > 4 else ''))
        LAMS = [[pr(lams[i]), AB[i]['n'], i] for i in order]
        cnt = collections.Counter()
        for i in order:
            for r in AB[i].get('rel', []):
                if r in AB and r not in lams and r != 'mapa_integr': cnt[r] += 1
        rel = [[VWN.get(AB[r]['vw'], AB[r]['vw']), AB[r]['n'], r] for r, _ in sorted(cnt.items(), key=lambda x: (-x[1], AB[x[0]]['n']))[:10]]
        refs = [ATL] + [f for f in (fmt(k) for k in ks) if f and re.search(r'\(\d{4}', f)][:45]
        nodes = (['mapa_integr'] + sorted(order, key=lambda i: -len(lams[i])))[:8]
        cap = (f'Síntesis del capítulo {num} del atlas clínico-geométrico (pp. {c["a"]}–{c["z"]}), ' if num.isdigit() else f'Síntesis del apéndice del atlas clínico-geométrico (pp. {c["a"]}–{c["z"]}), ') + \
              ('con su pregunta clínica y tres ideas, cada una enlazada a la ficha del tema o concepto que reúne su lámina. En medio, la síntesis en tres bloques (lo establecido, lo propuesto y lo abierto): '
               'cada afirmación conserva su nivel de evidencia (E1 guía, E2 metaanálisis o revisión sistemática, E3 ensayo, E4 cohorte, estudio transversal o análisis post hoc, E5 serie o estudio abierto, '
               'E6 opinión de experto o consenso, E7 preclínico) y su fuente con autor y año, desarrollada en las referencias. Debajo, lo que prevalece cuando las fuentes discrepan y el índice de temas y conceptos '
               'del atlas nosológico que recogen las láminas del capítulo. El nivel de evidencia describe el tipo de fuente, no la importancia clínica de la afirmación.')
        lim = (f'Síntesis editorial del atlas, edición {VER}, fechada a {FECHA}. Las cifras proceden de los resúmenes y textos citados; no sustituyen a la lectura de las fuentes '
               'ni a la ficha técnica vigente, y no son recomendaciones individuales.')
        foot = f'Fuente: Segovia Vera FJ, Atlas clínico-geométrico del espectro afectivo, {VER} (2026), pp. {c["a"]}–{c["z"]}. Fuentes completas en las referencias. Esquema docente.'
        DATA = {'q': prose(c['q'], ks), 'qnote': prose(c['qnote'], ks), 'ideas': ideas, 'syn': syn, 'note': note, 'lams': LAMS, 'rel': rel, 'pp': f"{c['a']}–{c['z']}"}
        J = lambda o: json.dumps(o, ensure_ascii=False)
        mod = (f'// Síntesis del capítulo {num} del atlas geométrico (generado por trabajo/ampliacion_ordenada.py; se edita allí).\n'
               f'const KEY = {J(key)}, TITLE = {J(title)}, CAP = {J(cap)}, SI = {SI};\nconst REFS = {J(refs)};\nconst NODES = {J(nodes)};\n'
               f'const LIM = {J(lim)}, FOOT = {J(foot)};\nconst DATA = {J(DATA)};' + DRAW)
        open(os.path.join(os.path.dirname(SRC), '..', 'figsrc', key + '.js'), 'w', encoding='utf8').write(mod)
        keys.append(key)
    print('galería:', ' '.join(keys))
if WRITE: galeria()
