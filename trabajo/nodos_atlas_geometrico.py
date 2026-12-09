#!/usr/bin/env python3
"""Traslada el Atlas clínico-geométrico del espectro afectivo (v4.23) al atlas nosológico.

Entrada: breviario_datos.json (capítulos, láminas, síntesis y bibliografía del atlas) y el PDF
del atlas (para leer la cabecera de fuentes, la tesis y los recuadros de cada lámina).
Salida: nodos nuevos (un nodo por capítulo, uno por lámina y uno por monografía farmacológica)
añadidos a src/data/nodes.jsonl, y enlaces de vuelta en los nodos ya existentes.

Uso: python3 trabajo/nodos_atlas_geometrico.py <breviario_datos.json> <atlas.pdf> [--write]
"""
import json, re, sys, subprocess, unicodedata, collections, os
if os.environ.get('PYTHONHASHSEED') != '0':  # salida reproducible (orden de los conjuntos)
    os.execve(sys.executable, [sys.executable] + sys.argv, {**os.environ, 'PYTHONHASHSEED': '0'})
SRC = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'nodes.jsonl')
BD, PDF = sys.argv[1], sys.argv[2]
WRITE = '--write' in sys.argv
D = json.load(open(BD, encoding='utf8'))
OLD = [json.loads(l) for l in open(SRC, encoding='utf8') if l.strip()]
OLD = [n for n in OLD if n.get('origen') != 'atlas-geometrico']
for n in OLD:
    n['rel'] = [r for r in n.get('rel', []) if not r.startswith('ag_')]
    n['sec'] = [x for x in n.get('sec', []) if x.get('t') != 'Capítulos trasladados a fichas']
BYOLD = {n['id']: n for n in OLD}
ATLAS = 'Atlas clínico-geométrico del espectro afectivo'

# ---------------------------------------------------------------- texto de las láminas
HDR = re.compile(r'^[FEIHG](/[FEIHG])* · ')
TAG = re.compile(r'^[FEIHG](/[FEIHG])*( · [^|]{0,80})?$')
_cache = {}
def ptext(p):
    if p not in _cache:
        _cache[p] = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), PDF, '-'], capture_output=True, text=True).stdout
    return _cache[p]
def blocks(L):
    B, cur = [], []
    for l in L:
        if l.strip(): cur.append(l.strip())
        elif cur: B.append(cur); cur = []
    if cur: B.append(cur)
    return B
def clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = s.replace(' ,', ',').replace(' .', '.')
    return s
def page(p):
    B = blocks(ptext(p).replace('\f', '').split('\n'))
    hb = None
    for i, b in enumerate(B[:5]):
        if HDR.match(b[0]) and ('|' in ' '.join(b) or re.search(r'[PNLD]\d', b[0])): hb = i; break
    if hb is None: return None
    hdr = clean(' '.join(B[hb]))
    tb = B[hb + 1] if hb + 1 < len(B) else []
    sub = ' '.join(tb[1:])
    if not sub and hb + 2 < len(B) and len(' '.join(B[hb + 2])) > 40 and '.' in ' '.join(B[hb + 2]): sub = ' '.join(B[hb + 2])
    if '.' in sub: sub = sub[:sub.rfind('.') + 1]
    else: sub = ''
    rel = []
    m = re.search(r'relación con pp?\. ([\d ,y–-]+)', hdr)
    if m: rel = [int(x) for x in re.findall(r'\d+', m.group(1))]
    boxes = []
    for i in range(hb + 2, len(B) - 1):
        b = B[i]
        if len(b) == 1 and TAG.match(b[0]):
            head = ' '.join(B[i - 1]) if len(B[i - 1]) <= 2 else ''
            if head and (head[0].islower() or re.fullmatch(r'[\d ,.%–:·-]+', head) or len(head) > 90): head = ''
            para = clean(' '.join(B[i + 1]))
            if len(para) > 70 and para[-1] in '.)»':
                boxes.append({'h': clean(head), 'tag': b[0], 't': para})
    return {'hdr': hdr, 'sub': clean(sub), 'rel': rel, 'boxes': boxes}

def readings(p):
    B = blocks(ptext(p).replace('\f', '').split('\n'))
    out = []; i = 0
    while i < len(B):
        b = B[i]
        k = b[-1] if re.fullmatch(r'[PL]\d{2,3}', b[-1]) else None
        if k and i + 3 < len(B) and re.fullmatch(r'(19|20)\d\d(–\d\d)?', B[i + 1][0]):
            out.append({'h': f"{B[i + 1][0]} · {' '.join(B[i + 2])}", 'tag': f'H · {k}' if k[0] == 'L' else f'E · {k}', 't': clean(' '.join(B[i + 3]))}); i += 4; continue
        if re.fullmatch(r'20\d\d', b[-1]) and i + 2 < len(B) and len(B[i + 1]) == 1 and len(B[i + 1][0]) < 60 and p == 433 and 'NEI' in ' '.join(B[i + 2]):
            out.append({'h': f"{b[-1]} · {B[i + 1][0]}", 'tag': 'material docente', 't': clean(' '.join(B[i + 2]))}); i += 3; continue
        i += 1
    return out
# ---------------------------------------------------------------- bibliografía
REFS = {r[0]: r for r in D['refs']}
FIGT = json.load(open(os.path.join(os.path.dirname(BD), 'breviario_figtexto.json'), encoding='utf8'))
# P01–P18 no están en las tablas de breviario_datos.json: se leen de la bibliografía del atlas (pp. 662–667)
def bib_first(a=662, z=667):
    L = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(a), '-l', str(z), PDF, '-'], capture_output=True, text=True).stdout.splitlines()]
    cur, buf = None, []
    for ln in L:
        if re.fullmatch(r'P\d\d', ln): cur, buf = ln, []; continue
        if cur is None or not ln: continue
        if ln.startswith('DOI ') or ' | PMID ' in ln:
            doi = re.search(r'DOI (\S+)', ln); pm = re.search(r'PMID (\d+)', ln)
            title, cita = buf[0], ' '.join(buf[1:])
            if ' et al. ' in cita: au, src = cita.split(' et al. ', 1); au += ' et al.'
            else: au, src = cita.split('. ', 1)
            if cur not in REFS: REFS[cur] = [cur, title, au, src, doi.group(1) if doi else '', pm.group(1) if pm else '']
            cur = None; continue
        buf.append(ln)
bib_first()
# N1–N6: fuentes normativas de la página de método (p. 436), con fecha de corte
NMETHOD = {
 'N1': ['N1', 'DSM-5-TR: actualización y cambios en los trastornos bipolares I y II (fichas oficiales, no el manual íntegro)', 'American Psychiatric Association', '2022; consultado el 28-oct-2026', 'psychiatry.org/psychiatrists/practice/dsm/updates-to-dsm/updates-to-dsm-5-tr-criteria-text', ''],
 'N2': ['N2', 'Persistent Depressive Disorder: retirada de «dysthymia» y especificadores inaplicables (DSM-5-TR)', 'American Psychiatric Association', '2022; consultado el 28-oct-2026', 'psychiatry.org (APA-DSM5TR-PersistentDepressive.pdf)', ''],
 'N3': ['N3', 'Clinical descriptions and diagnostic requirements for ICD-11 mental, behavioural and neurodevelopmental disorders (CDDR); cotejo directo de episodios (pp. 212–224), trastornos bipolares (pp. 225–243) y ciclotimia (p. 240)', 'Organización Mundial de la Salud', 'Ginebra: OMS; 2024. ISBN 9789240077263; consultado el 28-oct-2026', 'who.int/publications/i/item/9789240077263', ''],
 'N4': ['N4', 'Selected Health Conditions and Likelihood of Improvement with Treatment: reproducción de los criterios del DSM-5 (no del DSM-5-TR)', 'National Academies of Sciences, Engineering, and Medicine', 'Washington, DC: National Academies Press; 2019; consultado el 28-oct-2026', 'ncbi.nlm.nih.gov/books/NBK559511', ''],
 'N5': ['N5', 'Bipolar disorder: assessment and management. Clinical guideline CG185, recomendaciones por fase', 'National Institute for Health and Care Excellence (NICE)', '2014, actualizada; consultada el 28-oct-2026', 'nice.org.uk/guidance/cg185/chapter/recommendations', ''],
 'N6': ['N6', 'Entitlement eligibility guidelines: bipolar and related disorders (criterios derivados del DSM-5-TR para manía, hipomanía, depresión, bipolar I y II y ciclotimia)', 'Veterans Affairs Canada', 'Revisión de 2025; consultada el 28-oct-2026', 'veterans.gc.ca (entitlement-eligibility-guidelines, bipolar and related disorders)', ''],
}
for k, v in NMETHOD.items(): REFS.setdefault(k, v)
DOSN = {'D01': ('Litio', '441–456'), 'D02': ('Valproato', '457–472'), 'D03': ('Carbamazepina', '473–488'), 'D04': ('Lamotrigina', '489–504'),
        'D05': ('Quetiapina', '505–520'), 'D06': ('Lurasidona', '521–536'), 'D07': ('Olanzapina y olanzapina-fluoxetina', '537–554'),
        'D08': ('Risperidona y paliperidona', '555–585'), 'D09': ('Aripiprazol', '586–601'), 'D10': ('Cariprazina', '602–617'),
        'D11': ('Asenapina', '618–633'), 'D12': ('Ziprasidona', '634–649'), 'D13': ('Haloperidol', '650–660')}
PART = {'de', 'del', 'la', 'van', 'von', 'der', 'den', 'di', 'da', 'dos', 'das', 'le', 'du', 'y', 'ten', 'st'}
def authors(a):
    a = a.strip().rstrip('.')
    etal = a.endswith('et al')
    a = re.sub(r',? et al$', '', a)
    out = []
    for nm in [x.strip() for x in a.split(',') if x.strip()]:
        parts = nm.split()
        if len(parts) == 2 and re.fullmatch(r'[A-Z]{1,3}(-[A-Z])?', parts[1]): out.append(nm); continue
        if len(parts) < 2 or re.search(r'[()]|Group|Committee|Consortium|Collaborat|Network|Task Force|Society|Working|Investigators', nm):
            out.append(nm); continue
        i = len(parts) - 1
        while i > 1 and parts[i - 1].lower() in PART: i -= 1
        sur = ' '.join(parts[i:]); giv = parts[:i]
        ini = ''.join('-'.join(y[0] for y in g.split('-') if y) for g in giv if g[0].isalpha())
        out.append(f'{sur} {ini}'.strip())
    s = ', '.join(out)
    return s + (' et al.' if etal else '')
def year_of(r):
    m = re.search(r'\b(1[89]\d\d|20\d\d)\b', r[3])
    return int(m.group(1)) if m else None
def fmt(key):
    if key in DOSN:
        nm, pp = DOSN[key]
        return f'{key} · Segovia Vera FJ (2026). Atlas Glífico, monoterapias bipolares v1.0: dosier «{nm}». Ficha técnica en el anexo del {ATLAS} v4.23, pp. {pp} (documento del autor, no indexado)'
    r = REFS.get(key)
    if not r: return None
    k, title, au, src, ident, pmid = r
    y = year_of(r)
    title = title.strip()
    if key[0] == 'P':
        m = re.match(r'^(.*?)\.\s*(\d{4})[^;]*;\s*(.*)$', src)
        jr = (m.group(1) + ' ' + m.group(3)).rstrip('.') if m else src.rstrip('.')
        s = f'{key} · {authors(au)}' + (f' ({y}). ' if y else '. ') + f'{title.rstrip(".")}. {jr}'
        if ident and ident.startswith('10.'): s += f' · doi:{ident}'
        if pmid: s += f' · PMID {pmid}'
        return s
    s = f'{key} · {au.rstrip(".")}' + (f' ({y}). ' if y else '. ') + f'{title.rstrip(".")}. {src.rstrip(".")}'
    if ident: s += f' · {ident}'
    return s
KEYMAP = {'P262': 'P07', 'P549': 'P15', 'P676': 'P16', 'P892': 'P13', 'P602': 'P563', 'P619': 'P564', 'P620': 'P243'}
def keys_in(s):
    out = []
    for m in re.finditer(r'\b([PNLD])(\d{1,3})(?:\s*[–-]\s*\1?(\d{1,3}))?\b', s):
        pre, a, b = m.group(1), int(m.group(2)), m.group(3)
        rng = range(a, int(b) + 1) if b and int(b) > a and int(b) - a < 25 else [a]
        for i in rng:
            k = f'{pre}{i:02d}' if pre in 'PD' else f'{pre}{i}' if pre == 'N' else f'{pre}{i:02d}'
            if pre == 'N' and i == 0: continue
            if pre == 'P' and i >= 100: k = f'P{i}'
            k = KEYMAP.get(k, k)
            if k not in out: out.append(k)
    return out

# ---------------------------------------------------------------- utilidades
def slug(s, n=44):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'[^a-z0-9]+', '_', s).strip('_')
    stop = {'de', 'la', 'el', 'los', 'las', 'y', 'en', 'del', 'a', 'un', 'una', 'con', 'por', 'que', 'se', 'o', 'al', 'lo', 'su'}
    w = [x for x in s.split('_') if x not in stop]
    out = ''
    for x in w:
        if len(out) + len(x) + 1 > n: break
        out = (out + '_' + x) if out else x
    return out or s[:n]
def norm(s): return re.sub(r'\s+', ' ', s.replace('  ·  ', ' · ')).strip()
PMIDX = collections.defaultdict(set)
for n in OLD:
    for r in n.get('refs', []):
        for m in re.finditer(r'PMID (\d+)', r): PMIDX[m.group(1)].add(n['id'])
def pmid_of(k):
    r = REFS.get(k); return r[5] if r and r[5] else None
DRUGNODE = {}
for n in OLD:
    if n['vw'] == 'ter' and n['k'] in ('tx', 'sus'):
        DRUGNODE.setdefault(norm(n['n']).split(' ')[0].split('(')[0].lower().rstrip(','), n['id'])
LEVEL_EV = {1: 'guia', 2: 'meta', 3: 'ecr', 4: 'obs', 5: 'obs', 6: 'hip', 7: 'hip'}
SYN_T = {'Establecido': 'Establecido', 'Propuesta': 'Propuesta', 'Abierto': 'Abierto'}

# ---------------------------------------------------------------- clasificación por capítulo
def classify(ch, title, text):
    t = (title + ' ' + text).lower()
    tl = title.lower()
    if ch == '1':
        if re.search(r'gramática|precisiones|cie-10|categorías y dim', tl): return ('con', 'nos', 'bip', 1, 'dsm')
        if 'línea histórica' in tl: return ('con', 'nos', 'bip', 5, 'classic')
        if re.search(r'tiempo vivido|binswanger|typus|cuerpo|vivencia|fenomenol|el otro, el yo|estatuto', tl): return ('con', 'nos', 'bip', 4, 'phenom')
        if 'carlson' in tl: return ('con', 'nos', 'bip', 2, 'clinical')
        if 'temperamento' in tl: return ('con', 'nos', 'bip', 3, 'akiskal')
        return ('con', 'nos', 'bip', 3, 'clinical')
    if ch == '2':
        tr = 'akiskal' if re.search(r'akiskal|tipos bipolares|temperamento', t) else 'zurich' if 'zúrich' in t or 'angst' in tl else 'clinical'
        return ('con', 'nos', 'bip', 2, tr)
    if ch == '3':
        sp = 'cro' if re.search(r'ritmo|circad', tl) else 'nq' if 'dopamin' in tl else 'mod'
        return ('mod', 'eti', sp, 3, 'dimensional' if re.search(r'hitop|rdoc|ace', tl) else 'neurobio' if sp != 'mod' else 'clinical')
    if ch == '4':
        tr = 'kraepelin' if 'kraepelin' in tl else 'koukopoulos' if 'koukopoulos' in t else 'clinical'
        return ('con', 'nos', 'bip', 2, tr)
    if ch == '5':
        if re.search(r'cribado|instrumento|escala|cuestionario', tl): return ('ins', 'ter', 'ins', 1, 'clinical')
        if 'cicloide' in tl: return ('con', 'nos', 'brg', 2, 'wkl')
        if 'esquizoafectivo' in tl: return ('con', 'nos', 'brg', 2, 'clinical')
        return ('con', 'nos', 'bip', 2, 'clinical')
    if ch == '6': return ('con', 'nos', 'bip', 2, 'clinical')
    if ch == '7': return ('con', 'nos', 'bip', 3, 'clinical')
    if ch == '8':
        if re.search(r'antidepres|viraje', tl): return ('con', 'ter', 'ad', 2, 'clinical')
        if re.search(r'chemsex|sustancia|patología dual|alcohol|consumo', tl): return ('con', 'nos', 'sub', 2, 'clinical')
        if 'minorías' in tl or 'lgtb' in t: return ('con', 'eti', 'soc', 2, 'clinical')
        return ('con', 'nos', 'bip', 2, 'clinical')
    if ch == '9':
        if re.search(r'infancia|pediátric|adolesc', tl): return ('con', 'nos', 'inf', 2, 'clinical')
        if re.search(r'avanzada|tardío|mayores', tl): return ('con', 'nos', 'ger', 2, 'clinical')
        return ('con', 'nos', 'bip', 2, 'clinical')
    if ch == '10':
        sp = 'gen' if re.search(r'heredab|genét|gemelos|pgc|genómic|correlación genética', tl) else 'cro' if re.search(r'ritmo|autorregistro', tl) else 'nei' if re.search(r'microbiota|inflama', tl) else 'cir' if re.search(r'neuroimagen|ventrícul', tl) else 'nq' if 'litio' in tl else 'mod'
        return ('mec', 'eti', sp, 2, 'neurobio')
    if ch == '11':
        if re.search(r'psicoterapia|psicoeduca|psicosocial|familia', tl): return ('con', 'ter', 'tcc', 1, 'clinical')
        if re.search(r'ritmos sociales', tl): return ('con', 'ter', '3g', 1, 'clinical')
        if 'cronoterapia' in tl: return ('con', 'ter', 'neu', 2, 'clinical')
        return ('con', 'ter', 'est', 1, 'clinical')
    if ch in ('12', '13'):
        sp = 'ap' if re.search(r'antipsicótic|ocupación d2', tl) else 'est'
        return ('con', 'ter', sp, 1, 'clinical')
    if ch in ('14', '15'):
        dg = drug_of(title)
        sp, ring = DRUGPOS.get(dg, ('est', 2))
        return ('tx', 'ter', sp, ring, 'clinical')
    if ch == '16':
        if re.search(r'\btec\b', tl): return ('tx', 'ter', 'neu', 2, 'clinical')
        if 'ketamina' in tl: return ('tx', 'ter', 'otr', 3, 'clinical')
        if re.search(r'suicid|riesgo suicida|cronograma', tl): return ('con', 'ter', 'est', 1, 'clinical')
        return ('con', 'ter', 'est', 2, 'clinical')
    return ('con', 'nos', 'bip', 3, 'clinical')
DRUGS = [('litio', ['litio', 'litemia']), ('valproato', ['valproato']), ('carbamazepina', ['carbamazepina']), ('oxcarbazepina', ['oxcarbazepina']),
         ('lamotrigina', ['lamotrigina']), ('olanzapina', ['olanzapina']), ('lurasidona', ['lurasidona']), ('aripiprazol', ['aripiprazol']),
         ('risperidona', ['risperidona']), ('quetiapina', ['quetiapina']), ('ziprasidona', ['ziprasidona']), ('clozapina', ['clozapina']),
         ('brexpiprazol', ['brexpiprazol']), ('cariprazina', ['cariprazina']), ('lumateperona', ['lumateperona']), ('asenapina', ['asenapina']),
         ('dextrometorfano', ['dextrometorfano']), ('venlafaxina', ['venlafaxina']), ('isrs', ['isrs']), ('bupropion', ['bupropión']),
         ('clonidina', ['clonidina']), ('tamoxifeno', ['tamoxifeno']), ('pramipexol', ['pramipexol']), ('tiroidea', ['tiroidea']),
         ('combinaciones', ['combinaciones']), ('otros', ['los demás fármacos'])]
def drug_of(title):
    tl = title.lower()
    for k, ws in DRUGS:
        if any(w in tl for w in ws): return k
    return None
DRUGPOS = {'litio': ('est', 1), 'valproato': ('est', 1), 'lamotrigina': ('est', 1), 'carbamazepina': ('est', 2), 'oxcarbazepina': ('est', 3),
           'olanzapina': ('ap', 1), 'lurasidona': ('ap', 1), 'aripiprazol': ('ap', 1), 'risperidona': ('ap', 1), 'quetiapina': ('ap', 1),
           'cariprazina': ('ap', 1), 'asenapina': ('ap', 1), 'ziprasidona': ('ap', 2), 'clozapina': ('ap', 2), 'lumateperona': ('ap', 2),
           'brexpiprazol': ('ap', 3), 'venlafaxina': ('ad', 2), 'isrs': ('ad', 2), 'bupropion': ('ad', 2), 'dextrometorfano': ('otr', 3),
           'clonidina': ('otr', 3), 'tamoxifeno': ('otr', 3), 'pramipexol': ('otr', 3), 'tiroidea': ('otr', 3), 'combinaciones': ('est', 2), 'otros': ('otr', 4)}
DRUGNAME = {'litio': 'Litio', 'valproato': 'Valproato', 'carbamazepina': 'Carbamazepina', 'oxcarbazepina': 'Oxcarbazepina', 'lamotrigina': 'Lamotrigina',
            'olanzapina': 'Olanzapina y olanzapina-fluoxetina', 'lurasidona': 'Lurasidona', 'aripiprazol': 'Aripiprazol', 'risperidona': 'Risperidona',
            'quetiapina': 'Quetiapina', 'ziprasidona': 'Ziprasidona', 'clozapina': 'Clozapina', 'brexpiprazol': 'Brexpiprazol', 'cariprazina': 'Cariprazina',
            'lumateperona': 'Lumateperona', 'asenapina': 'Asenapina', 'dextrometorfano': 'Dextrometorfano (con memantina o bupropión)',
            'venlafaxina': 'Venlafaxina', 'isrs': 'Inhibidores selectivos de la recaptación de serotonina', 'bupropion': 'Bupropión',
            'clonidina': 'Clonidina y dexmedetomidina', 'tamoxifeno': 'Tamoxifeno', 'pramipexol': 'Pramipexol', 'tiroidea': 'Hormona tiroidea',
            'combinaciones': 'Combinaciones farmacológicas frecuentes', 'otros': 'Otros fármacos del trastorno bipolar: orígenes'}
EXISTING_DRUG = {'litio': ['lm_bip', 'litio'], 'valproato': ['vpa_bip', 'valproato'], 'lamotrigina': ['lamotrig'], 'carbamazepina': ['carbamaz', 'carbamazepina'],
                 'oxcarbazepina': ['oxcarbaz', 'oxcarbazepina'], 'olanzapina': ['olanzapina'], 'lurasidona': ['lurasidona'], 'aripiprazol': ['aripiprazol'],
                 'risperidona': ['risperidona'], 'quetiapina': ['quetiapina'], 'ziprasidona': ['ziprasidona'], 'clozapina': ['clozapina'],
                 'brexpiprazol': ['brexpiprazol'], 'cariprazina': ['cariprazina'], 'lumateperona': ['lumateperona'], 'asenapina': ['asenapina'],
                 'venlafaxina': ['venlafaxina'], 'bupropion': ['bupropion'], 'clonidina': ['clonidina'], 'tamoxifeno': ['tamoxifeno'],
                 'pramipexol': ['pax_bd', 'pramipexol'], 'tiroidea': ['t3_t4', 'levotiroxina'], 'isrs': ['isrs'], 'dextrometorfano': ['dextrometorfano']}
def tags_of(t):
    t = t.lower(); out = []
    for tag, pat in [('akiskal', r'akiskal|temperament'), ('kouk', r'koukopoulos'), ('child', r'infancia|pediátr|adolesc|descendencia'),
                     ('elderly', r'edad avanzada|mayores de 60|inicio tardío'), ('repro', r'embarazo|periparto|lactancia|posparto|reproductiv'),
                     ('risk', r'suicid'), ('lgtbi', r'lgtb|minorías'), ('chemsex', r'chemsex'), ('sexdif', r'\bsexo\b|mujeres')]:
        if re.search(pat, t): out.append(tag)
    return out

# ---------------------------------------------------------------- síntesis por capítulo
def synth_items(c):
    out = []
    for col, items in c['synth']:
        for lvl, txt in items: out.append((SYN_T.get(col, col), lvl, txt, keys_in(txt)))
    return out

CH_VIEW = {'1': ('con', 'nos', 'bip', 3), '2': ('con', 'nos', 'bip', 2), '3': ('mod', 'eti', 'mod', 3), '4': ('con', 'nos', 'bip', 2),
           '5': ('con', 'nos', 'bip', 2), '6': ('con', 'nos', 'bip', 2), '7': ('con', 'nos', 'bip', 3), '8': ('con', 'nos', 'bip', 2),
           '9': ('con', 'nos', 'bip', 2), '10': ('mod', 'eti', 'mod', 2), '11': ('con', 'ter', 'est', 1), '12': ('con', 'ter', 'est', 1),
           '13': ('con', 'ter', 'est', 1), '14': ('con', 'ter', 'est', 1), '15': ('con', 'ter', 'est', 1), '16': ('con', 'ter', 'est', 1),
           'Ap.': ('con', 'nos', 'bip', 3)}
def chid(c): return 'ag_cap%02d' % int(c['num']) if c['num'].isdigit() else 'ag_apendice'
NEW = []; PAGE2ID = {}; ids = set(BYOLD)
def uniq(base):
    i, b = 2, base
    while b in ids: b = f'{base}_{i}'; i += 1
    ids.add(b); return b
# primera pasada: identificadores
for c in D['chapters']:
    cid = chid(c); ids.add(cid)
    for p in range(c['a'], c['z'] + 1): PAGE2ID.setdefault(p, cid)
    for e in c['entries']:
        if c['num'] == '14':
            dg = drug_of(e['title']) or 'otros'
            nid = 'ag_mono_' + dg
            if nid not in ids: ids.add(nid)
        else:
            nid = uniq('ag_' + slug(norm(e['title'])))
        e['_id'] = nid; PAGE2ID[e['p']] = nid

def ref_list(keys, limit=30):
    out, miss = [], []
    for k in keys:
        f = fmt(k)
        if f: out.append(f)
        elif k[0] in 'PNL': miss.append(k)
    return out[:limit], miss
def ev_for(levels, hdr, ch, title):
    if levels: return LEVEL_EV[min(levels)]
    tl = title.lower()
    if hdr and hdr.startswith('F'): return 'crit'
    if ch == '1' and re.search(r'tiempo vivido|typus|cuerpo|fenomenol|vivencia|el otro', tl): return 'fen'
    if re.search(r'histór|genealog|orígenes|kraepelin', tl): return 'hist'
    if hdr and hdr[0] in 'HG': return 'hip'
    if re.search(r'metaanál|revisión', tl): return 'meta'
    if re.search(r'guía|consenso|isbd|canmat|nice', tl): return 'guia'
    return 'obs'
def ab_of(title, used):
    t = norm(title)
    t = re.sub(r'^Curso (\d+\w?) · ', r'Curso \1: ', t)
    first = re.split(r':| · ', t)[0].strip()
    cand = first if len(first) <= 34 else ' '.join(first[:34].split(' ')[:-1])
    if cand in used or len(cand) < 16:
        cand = t if len(t) <= 40 else ' '.join(t[:40].split(' ')[:-1]) + '…'
    used.add(cand); return cand
def year_for(keys, title):
    ys = [year_of(REFS[k]) for k in keys if k in REFS and year_of(REFS[k])]
    m = re.findall(r'\b(1[89]\d\d|20\d\d)\b', title)
    if m: return int(m[-1])
    return max(ys) if ys else 2026
USED_AB = set(n.get('ab', '') for n in OLD)
NOTE_CLAVE = 'En la cabecera, F señala criterio formal; E, hallazgo empírico; I, interpretación clínica; H, hipótesis o propuesta, y G, geometría editorial no calibrada. Las claves P###, N## y L## remiten a la bibliografía verificada del atlas (artículos con PubMed, fuentes normativas y libros), y D## a los dosieres de monoterapia de su anexo; todas se resuelven en las referencias de esta ficha.'
STAT = collections.Counter(); MISS = collections.Counter()
mono = collections.OrderedDict()
for c in D['chapters']:
    cid = chid(c); syn = synth_items(c)
    kfreq = collections.Counter(k for e in c['entries'] for k in set(keys_in(e['lead'])))
    for e in c['entries']:
        P = page(e['p']) or {'hdr': '', 'sub': '', 'rel': [], 'boxes': []}
        if e['p'] in (432, 433): P['boxes'] = readings(e['p'])
        title = norm(e['title']); lead = clean(e['lead'])
        sub = P['sub'] if P['sub'] and P['sub'][:40] not in lead else ''
        if sub:
            ws = lambda x: set(w for w in re.findall(r'\w+', x.lower()) if len(w) > 3)
            a_, b_ = ws(sub), ws(lead)
            if a_ and len(a_ & b_) / len(a_) > 0.45: sub = ''
        bx = P['boxes'][:8] if e['p'] not in (432, 433) else P['boxes']
        keys = keys_in(P['hdr'] + ' ' + lead + ' ' + ' '.join(b['tag'] + ' ' + b['t'] for b in bx)) + [k for k in e.get('keys', []) for k in keys_in(k)]
        keys = list(dict.fromkeys(keys))
        # síntesis que comparten claves con la lámina
        spec = {k for k in keys_in(lead) if k[0] == 'P' and kfreq[k] <= 3}
        mine = [s for s in syn if set(s[3]) & spec]
        if not mine and not bx:
            spec2 = {k for k in keys if k[0] == 'P' and kfreq[k] <= 6}
            mine = [s for s in syn if set(s[3]) & spec2][:3]
        feats = []
        for b in bx:
            tg = b['tag'].replace(' · ', ', ').replace(',', ' ·', 1) if ' · ' in b['tag'] else b['tag']
            head = b['h'].rstrip('.:')
            feats.append((f"{head}: " if head else '') + f"{b['t']}" + (f" ({b['tag']})" if b['tag'] not in ('E', 'I', 'H', 'F', 'G') else ''))
        for col, lvl, txt, ks in mine[:4]:
            feats.append(f'{col} (E{lvl}) · {txt}')
        rels = [cid]
        for p in P['rel']:
            t = PAGE2ID.get(p)
            if t and t != e['_id'] and t not in rels: rels.append(t)
        cnt = collections.Counter()
        for k in keys:
            pm = pmid_of(k)
            if pm:
                for o in PMIDX.get(pm, ()): cnt[o] += 1
        for o, _ in cnt.most_common(6):
            if o not in rels: rels.append(o)
        dg = drug_of(title) if c['num'] in ('12', '13', '14', '15', '16') else None
        for o in EXISTING_DRUG.get(dg, []):
            if o in BYOLD and o not in rels: rels.append(o); break
        k_, vw, sp, ring, trad = classify(c['num'], title, lead)
        refs, miss = ref_list(keys)
        STAT['miss'] += len(miss); MISS.update(miss)
        node = {'id': e['_id'], 'n': title, 'ab': None, 'k': k_, 'vw': vw, 'sp': sp, 'ring': ring, 'trad': trad,
                'cs': 'h' if (P['hdr'] or '').startswith('F') else 'l' if (P['hdr'] or '')[:1] in 'HG' else 'm',
                'y': year_for(keys, title), 'ev': ev_for([m[1] for m in mine], P['hdr'], c['num'], title),
                'desc': (sub + ' ' + lead).strip(), 'feats': feats,
                'note': f"Lámina de la p. {e['p']} del {ATLAS} (v4.23, 7 de diciembre de 2026), capítulo {c['num']} ({c['title']})." + (f" Cabecera de fuentes de la lámina: {P['hdr']}." if P['hdr'] else '') + ' ' + NOTE_CLAVE,
                'refs': refs, 'rel': rels, 'origen': 'atlas-geometrico', 'pdf': {'doc': 'mapa_integr', 'm': 'Atlas integral', 'p': e['p']}}
        tg = tags_of(title + ' ' + lead)
        if tg: node['tags'] = tg
        fsec = []
        for fk in [str(e['p'])] + [f"{e['p']}.{i}" for i in range(2, 5)]:
            ft = FIGT.get(fk)
            if not ft: continue
            sec = {'t': 'Cómo se lee la lámina' + (f": {ft['titulo']}" if ft.get('titulo') else '')}
            if ft.get('texto'): sec['x'] = clean(re.sub(r'<[^>]+>', '', ' '.join(ft['texto'])))
            tb = ft.get('tabla') or []
            if len(tb) > 1:
                hd = tb[0]
                sec['li'] = [clean(re.sub(r'<[^>]+>', '', ' · '.join(f'{h}: {v}' if j else v for j, (h, v) in enumerate(zip(hd, row)) if v))) for row in tb[1:]]
            fsec.append(sec)
        if fsec: node['sec'] = fsec
        if c['num'] == '14':
            mono.setdefault(e['_id'], {'dg': dg or 'otros', 'parts': []})['parts'].append((e, node, P, mine))
            continue
        node['ab'] = ab_of(title, USED_AB)
        NEW.append(node); STAT['laminas'] += 1; STAT['boxes'] += len(bx)
# monografías agrupadas por fármaco
for mid, M in mono.items():
    parts = M['parts']; dg = M['dg']; e0, n0, P0, _ = parts[0]
    allrefs, rels, feats, secs, tags = [], [], [], [], []
    for e, nd, P, mine in parts:
        for r in nd['refs']:
            if r not in allrefs: allrefs.append(r)
        for r in nd['rel']:
            if r != mid and r not in rels: rels.append(r)
        for t in nd.get('tags', []):
            if t not in tags: tags.append(t)
        secs.append({'t': f"{nd['n']} (p. {e['p']})", 'x': nd['desc'], 'li': [f for f in nd['feats'] if not re.match(r'^(Establecido|Propuesta|Abierto) \(E', f)]})
        secs += nd.get('sec', [])
        for f in nd['feats']:
            if re.match(r'^(Establecido|Propuesta|Abierto) \(E', f) and f not in feats: feats.append(f)
    for s in secs:
        if not s['li']: del s['li']
    pages = [e['p'] for e, *_ in parts]
    name = DRUGNAME[dg]
    node = {'id': mid, 'n': f'{name} en el trastorno bipolar: monografía del atlas geométrico' if dg not in ('combinaciones', 'otros') else name,
            'ab': f'{name.split(" (")[0]}: monografía' if dg not in ('combinaciones', 'otros') else ('Combinaciones: monografía' if dg == 'combinaciones' else 'Orígenes de otros fármacos'),
            'k': 'tx', 'vw': 'ter', 'sp': DRUGPOS[dg][0], 'ring': DRUGPOS[dg][1], 'trad': 'clinical',
            'cs': 'm', 'y': max(nd['y'] for _, nd, _, _ in parts), 'ev': 'meta' if any('E2' in f for f in feats) else n0['ev'],
            'desc': f"Monografía del capítulo 14 del {ATLAS} en {len(parts)} lámina{'s' if len(parts) > 1 else ''} (pp. {', '.join(map(str, pages))}). " + ' '.join(nd['desc'] for _, nd, _, _ in parts[:1]),
            'feats': feats[:8], 'sec': secs,
            'note': f"Las monografías del atlas separan, con fechas, tres carriles: la evidencia (ensayos y metaanálisis), las autorizaciones y guías, y el discurso de los manuales; la tercera lámina coteja la ficha técnica y señala tres discrepancias. {NOTE_CLAVE}",
            'refs': allrefs[:40], 'rel': ['ag_cap14'] + [r for r in rels if r != 'ag_cap14'][:14], 'origen': 'atlas-geometrico',
            'pdf': {'doc': 'mapa_integr', 'm': 'Atlas integral', 'p': pages[0]}}
    if tags: node['tags'] = tags
    NEW.append(node); STAT['monografias'] += 1
# nodos de capítulo
CHN = []
for c in D['chapters']:
    cid = chid(c); k_, vw, sp, ring = CH_VIEW[c['num']]
    ents = [e for e in c['entries']]
    seen = []
    for e in ents:
        if e['_id'] not in seen: seen.append(e['_id'])
    syn = {}
    for col, items in c['synth']:
        syn[col] = [f'(E{l}) {t}' for l, t in items]
    secs = []
    for col in ('Establecido', 'Propuesta', 'Abierto'):
        if syn.get(col): secs.append({'t': {'Establecido': 'Lo establecido', 'Propuesta': 'Lo propuesto', 'Abierto': 'Lo abierto'}[col], 'li': syn[col]})
    if c.get('note'): secs.append({'t': c['note'][0], 'x': ' '.join(c['note'][1]) if isinstance(c['note'][1], list) else c['note'][1]})
    # láminas por bloques de 3 para los enlaces
    byid = {n['id']: n for n in NEW}
    links = []
    for i in range(0, len(seen), 3):
        grp = seen[i:i + 3]
        links.append({'ids': grp, 't': '; '.join(f"p. {next(e['p'] for e in ents if e['_id'] == g)}" for g in grp)})
    secs.append({'t': f'Láminas del capítulo ({len(ents)})', 'x': f"Páginas {c['a']}–{c['z']} del atlas. Cada ficha enlazada reproduce la idea principal de su lámina, sus recuadros y sus fuentes.", 'links': links})
    title = c['title']
    node = {'id': cid, 'n': (f"Capítulo {c['num']} del atlas geométrico: {title}" if c['num'].isdigit() else f'Apéndice del atlas geométrico: {title}'),
            'ab': (f"Cap. {c['num']} · {title}" if c['num'].isdigit() else 'Apéndice: lecturas y método')[:40],
            'k': k_, 'vw': vw, 'sp': sp, 'ring': ring, 'trad': 'clinical', 'cs': 'm', 'y': 2026, 'ev': 'guia' if c['num'] in ('11', '12') else 'meta',
            'desc': f"{c['q']} {c['qnote']}", 'feats': [re.sub(r'^\d+\s*·\s*', '', t).rstrip('.:') + '. ' + x.rstrip() + f' ({p})' for t, x, p in c['ideas']], 'sec': secs,
            'note': f"Pregunta y síntesis del capítulo {c['num']} del {ATLAS} (v4.23, pp. {c['a']}–{c['z']}). En las síntesis, cada afirmación lleva su nivel de evidencia: E1 guía, E2 metaanálisis o revisión sistemática, E3 ensayo, E4 cohorte, estudio transversal o análisis post hoc, E5 serie o estudio abierto, E6 opinión de experto o consenso, E7 estudio preclínico. {NOTE_CLAVE}",
            'refs': [], 'rel': ['mapa_integr'] + [x for x in seen if x != cid][:60], 'origen': 'atlas-geometrico',
            'pdf': {'doc': 'mapa_integr', 'm': 'Atlas integral', 'p': c['a']}}
    ks = []
    for col, items in c['synth']:
        for _, t in items: ks += keys_in(t)
    ks += keys_in(' '.join(c['note'][1]) if c.get('note') and isinstance(c['note'][1], list) else (c['note'][1] if c.get('note') else ''))
    ks += keys_in(' '.join(x for _, x, _ in c['ideas']))
    node['refs'], _ = ref_list(list(dict.fromkeys(ks)), 60)
    CHN.append(node)
# capítulos vecinos
for i, n in enumerate(CHN):
    if i: n['rel'].insert(1, CHN[i - 1]['id'])
    if i + 1 < len(CHN): n['rel'].insert(1, CHN[i + 1]['id'])
ALL = CHN + NEW
allids = set(BYOLD) | {n['id'] for n in ALL}
for n in ALL:
    n['rel'] = [r for r in dict.fromkeys(n['rel']) if r in allids and r != n['id']]
    if not n.get('ab'): n['ab'] = n['n'][:40]
# enlaces de vuelta: cada nodo previo citado recibe el capítulo que más lo cita (máx. 2) y su monografía
back = collections.defaultdict(collections.Counter)
for n in NEW:
    ch = n['rel'][0] if n['rel'] and n['rel'][0].startswith('ag_cap') else None
    for r in n['rel']:
        if r in BYOLD and ch: back[r][ch] += 1
        if r in BYOLD and n['id'].startswith('ag_mono_'): back[r][n['id']] += 5
for o, cnt in back.items():
    for t, _ in cnt.most_common(2):
        if t not in BYOLD[o]['rel']: BYOLD[o]['rel'].append(t)
# mapa_integr enlaza los capítulos
mi = BYOLD['mapa_integr']
for n in CHN:
    if n['id'] not in mi['rel']: mi['rel'].append(n['id'])
sec_caps = {'t': 'Capítulos trasladados a fichas', 'x': 'Cada capítulo del atlas tiene su ficha (pregunta, tres ideas, síntesis en tres columnas con nivel de evidencia y lo que prevalece), enlazada a una ficha por lámina con su idea principal, sus recuadros, sus fuentes resueltas y un botón que abre la lámina en el PDF incrustado. Las monografías farmacológicas del capítulo 14 se agrupan en una ficha por fármaco.',
            'links': [{'ids': [n['id'] for n in CHN[i:i + 3]], 't': ', '.join(n['ab'] for n in CHN[i:i + 3])} for i in range(0, len(CHN), 3)]}
mi['sec'] = [s for s in mi.get('sec', []) if s['t'] != sec_caps['t']] + [sec_caps]
STAT['capitulos'] = len(CHN); STAT['nuevos'] = len(ALL); STAT['backlinks'] = len(back)
print(dict(STAT), MISS.most_common(40), file=sys.stderr)
if WRITE:
    with open(SRC, 'w', encoding='utf8') as f:
        for n in OLD + ALL: f.write(json.dumps(n, ensure_ascii=False) + '\n')
else:
    json.dump(ALL, open('/tmp/ag_preview.json', 'w'), ensure_ascii=False, indent=1)
