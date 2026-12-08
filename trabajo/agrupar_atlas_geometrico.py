#!/usr/bin/env python3
"""Agrupa las fichas de lámina del atlas geométrico en fichas de tema.

Se ejecuta después de nodos_atlas_geometrico.py --write y antes de figuras_atlas_geometrico.py.
Cada tema reúne láminas consecutivas y afines de un mismo capítulo: la ficha conserva, lámina a
lámina, la idea principal, los recuadros, la lectura de la figura y un botón a su página del PDF.
Los identificadores de lámina quedan como redirecciones (src/data/extra.json), de modo que los
enlaces antiguos siguen abriendo el tema que los contiene. Además, cada ficha del atlas geométrico
(capítulo, tema y monografía) recibe su posición en la serie del libro, que la plantilla recorre
con «anterior» y «siguiente».

Uso: python3 trabajo/agrupar_atlas_geometrico.py
"""
import json, os, re, sys, collections, unicodedata
R = os.path.join(os.path.dirname(__file__), '..')
SRC = os.path.join(R, 'src/data/nodes.jsonl')
EXTRA = os.path.join(R, 'src/data/extra.json')
ATLAS = 'Atlas clínico-geométrico del espectro afectivo'

# (título del tema, abreviatura, páginas de sus láminas)
GROUPS = [
    # 1 · Fundamentos y fenomenología
    ('Diagnóstico bipolar: gramática, términos, clasificaciones e historia', 'Gramática diagnóstica', [6, 7, 8, 9, 10]),
    ('Matriz fenomenológica: bandas, conectores y planos', 'Matriz fenomenológica', [11, 12, 13, 14, 15, 16]),
    ('Fenomenología clínica de la manía y de la depresión bipolar', 'Fenomenología clínica', [17, 18, 19, 20, 21, 24]),
    ('Temperamentos afectivos y frontera fenomenológica con el trastorno límite', 'Temperamentos y límite', [23, 25]),
    ('Tiempo vivido en la depresión y en la manía: de Minkowski a la cronometría', 'Tiempo vivido', [22, 26, 27, 28]),
    ('Cuerpo, otro, typus melancholicus y estados mixtos en la fenomenología', 'Fenomenología del yo y lo mixto', [29, 30, 31, 32, 33]),
    # 2 · Espectro
    ('El espectro bipolar: propuestas, prototipos y prevalencias', 'Espectro: propuestas', [38, 39, 40, 41, 44]),
    ('El espectro según la WPA (2002) y según Ghaemi', 'Espectro: WPA y Ghaemi', [42, 43, 45]),
    ('Tipos bipolares, temperamento y rasgo clínico', 'Tipos y temperamento', [46, 47]),
    ('Bipolar II y criterios de investigación CRDC-BP', 'Bipolar II y CRDC-BP', [48, 49]),
    ('Creatividad y trastorno del ánimo', 'Creatividad', [50, 51, 52]),
    # 3 · Modelos
    ('Modelos dimensionales: HiTOP, RDoC, ACE y matriz de modelos', 'Modelos dimensionales', [56, 57, 58, 59, 67]),
    ('Modelos del eje maníaco-depresivo, kindling y primacía de la manía', 'Eje maníaco-depresivo', [60, 61, 62]),
    ('Ritmos, recompensa, neuroprogresión y dopamina', 'Ritmos, recompensa y dopamina', [63, 64, 65, 66]),
    # 4 · Mixticidad
    ('Definiciones de lo mixto: de Kraepelin a la cronología ACE', 'Definiciones de lo mixto', [71, 72, 73, 74, 75, 78]),
    ('Estados mixtos: frecuencia, síntomas, correlatos y subtipos', 'Mixtos: clínica', [76, 77, 82, 88]),
    ('Depresión mixta y síntomas maníacos subumbrales', 'Depresión mixta', [79, 80, 81, 83]),
    ('Tratamiento de los estados mixtos y lecturas de autor', 'Mixtos: tratamiento', [84, 85, 86, 87]),
    # 5 · Diagnóstico
    ('Caracterización clínica y cribado de bipolaridad', 'Cribado y escalas', [92, 93, 94, 95, 97]),
    ('Marcadores de bipolaridad en el episodio depresivo', 'Marcadores en la depresión', [96, 98, 99, 100, 103, 104]),
    ('Bipolar I frente a bipolar II y guía diagnóstica de la ISBD', 'Bipolar I y II', [101, 102]),
    ('Infradiagnóstico y latencias del diagnóstico bipolar', 'Infradiagnóstico', [105, 106]),
    ('Diagnóstico diferencial: causas médicas, comorbilidad y TOC', 'Diferencial y comorbilidad', [107, 108, 112]),
    ('Trastorno bipolar y trastorno límite de la personalidad', 'Bipolar y límite', [109, 110, 111, 113]),
    ('Psicosis, catatonía, psicosis cicloide y trastorno esquizoafectivo', 'Psicosis y esquizoafectivo', [114, 115, 116, 117]),
    # 6 · Curso
    ('Cartas de curso 01–09: de la depresión única a la psicosis episódica', 'Cartas de curso 01–09', list(range(121, 133))),
    ('Transiciones diagnósticas y conversión de depresión a bipolar', 'Conversión a bipolar', [133, 134, 135, 136]),
    ('Curso a largo plazo y edad de inicio', 'Curso y edad de inicio', [137, 138, 139, 140]),
    ('Polaridad predominante', 'Polaridad predominante', [141, 142, 143, 144, 145]),
    ('Ciclación rápida y patrón estacional', 'Ciclación rápida', [146, 147, 148, 149]),
    ('Recaída, pródromos y viraje entre estados', 'Recaída y pródromos', [150, 151, 152, 153]),
    ('Cognición y residuo entre episodios', 'Cognición', [154, 155, 156, 157, 158, 159]),
    ('Funcionamiento, discapacidad y carga social', 'Funcionamiento', [160, 161, 162, 163]),
    # 7 · Riesgo y estadificación
    ('Descendencia de alto riesgo y pródromo', 'Alto riesgo', [168, 169, 170]),
    ('Estadificación clínica y consensos de la ISBD', 'Estadificación', [171, 172, 173, 174, 175]),
    # 8 · Exposición, contexto y comorbilidad
    ('Antidepresivos en el trastorno bipolar: viraje, activación y ciclación', 'Antidepresivos y viraje', [179, 180, 181, 182, 186, 187, 188]),
    ('Cartas de curso 11–13: exposición, activación y reclasificación', 'Cartas de curso 11–13', [183, 184, 185]),
    ('Periparto', 'Periparto', [189, 190]),
    ('Sustancias, chemsex y patología dual', 'Sustancias y patología dual', [191, 192, 193, 196, 197, 198]),
    ('Comorbilidad psiquiátrica, médica y de la personalidad', 'Comorbilidad', [194, 195, 199]),
    ('Contexto social: estrés de minorías y emoción expresada', 'Contexto social', [200, 201]),
    # 9 · Poblaciones
    ('Trastorno bipolar en la infancia y la adolescencia', 'Infancia y adolescencia', [206, 207, 208, 209, 210, 217]),
    ('Trastorno bipolar en la edad avanzada', 'Edad avanzada', [211, 212, 213]),
    ('Embarazo y lactancia, comorbilidad médica y mortalidad', 'Embarazo y mortalidad', [214, 215, 216]),
    # 10 · Biología
    ('Genética: heredabilidad, gemelos y arquitectura compartida', 'Genética', [221, 222, 223, 224, 225]),
    ('Neuroimagen y marcadores en investigación', 'Neuroimagen', [226, 227, 228]),
    ('Biología del curso, microbiota y biomarcadores candidatos', 'Biomarcadores', [229, 230, 231, 232]),
    # 11 · Tratamiento: marco
    ('Cómo leer la evidencia farmacológica y qué es un estabilizador', 'Leer la evidencia', [236, 244, 245, 246, 247, 248]),
    ('Psicoterapias y ritmos sociales', 'Psicoterapias', [237, 238, 239, 240, 241, 253]),
    ('Cronoterapia', 'Cronoterapia', [242, 243]),
    ('Guías de práctica clínica, 1994–2014', 'Guías 1994–2014', [249, 250, 251, 252]),
    ('Guías actuales por fase y mapa de ediciones, 2016–2026', 'Guías actuales', [254, 255, 256, 257, 258, 259, 260]),
    # 12 · Eficacia
    ('Manía aguda: eficacia comparada', 'Manía aguda', [264, 265, 266, 267]),
    ('Depresión bipolar aguda: eficacia comparada', 'Depresión bipolar aguda', [268, 269, 270, 271, 272, 273]),
    ('Mantenimiento: polaridad prevenida y fuerza de la evidencia', 'Mantenimiento', [274, 275, 276, 277, 278, 279]),
    ('Litio y lamotrigina en el mantenimiento: cartas de curso 17–18', 'Cartas de curso 17–18', [280, 281, 282]),
    # 13 · Farmacología aplicada
    ('Mecanismos, perfil receptorial y ocupación D2', 'Mecanismos', [286, 287, 288]),
    ('Titulación, interacciones y monitorización', 'Titulación y monitorización', [289, 290, 291]),
    ('Seguridad, tolerabilidad y carga metabólica', 'Seguridad y metabolismo', [292, 293, 294, 295, 296]),
    ('Adherencia, vida cotidiana con litio y seguridad reproductiva', 'Adherencia y reproducción', [297, 298, 299]),
    ('Fichas sintéticas por fármaco y hoja longitudinal del caso', 'Fichas por fármaco', [300, 301, 302]),
    # 15 · Cursos farmacológicos
    ('Cartas de curso farmacológico 19–32', 'Cartas de curso 19–32', list(range(388, 402))),
    # 16 · Resistencia y suicidio
    ('Resistencia al tratamiento: definiciones, estrategias y clozapina', 'Resistencia', [405, 406, 407, 408, 412]),
    ('TEC, ketamina y esketamina en la depresión bipolar resistente', 'TEC y ketamina', [409, 410, 411, 413, 414]),
    ('Riesgo suicida: evaluación, epidemiología, genética y plan de seguridad', 'Riesgo suicida', [415, 416, 417, 418, 424]),
    ('Litio y suicidio: ensayos, registros, mortalidad y mitos', 'Litio y suicidio', [419, 420, 421, 422, 423]),
    # Apéndice
    ('Convenciones del atlas, glosario y cifras que circulan', 'Convenciones y glosario', [428, 429, 430, 431]),
    ('Lecturas recomendadas y material docente', 'Lecturas recomendadas', [432, 433]),
]

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    w = [x for x in re.findall(r'[a-z0-9]+', s) if x not in {'de', 'del', 'la', 'el', 'los', 'las', 'y', 'en', 'a', 'al', 'o', 'con', 'por', 'su', 'sus', 'que', 'un', 'una'}]
    return '_'.join(w[:6])

N = [json.loads(l) for l in open(SRC, encoding='utf8') if l.strip()]
if any(n['id'].startswith('ag_tema_') for n in N):
    sys.exit('Los temas ya están agrupados: regenera antes con nodos_atlas_geometrico.py --write')
BY = {n['id']: n for n in N}
AG = [n for n in N if n.get('origen') == 'atlas-geometrico']
LAM = {n['pdf']['p']: n for n in AG if n.get('pdf') and not n['id'].startswith(('ag_cap', 'ag_apendice', 'ag_mono_'))}
def chap_of(n):
    m = re.search(r'capítulo (\d+|Ap\.)', n.get('note', ''))
    return ('ag_cap%02d' % int(m.group(1))) if m and m.group(1).isdigit() else 'ag_apendice'

used = set(); MAP = {}; TEMAS = []
mode = lambda xs: collections.Counter(xs).most_common(1)[0][0]
for title, ab, pages in GROUPS:
    mem = [LAM[p] for p in pages if p in LAM]
    miss = [p for p in pages if p not in LAM]
    if miss: sys.exit(f'páginas sin lámina en «{title}»: {miss}')
    if len(mem) < 2: sys.exit(f'tema de una sola lámina: {title}')
    for m in mem:
        if m['id'] in used: sys.exit(f'lámina repetida: p. {m["pdf"]["p"]}')
        used.add(m['id'])
    mem.sort(key=lambda m: m['pdf']['p'])
    tid = 'ag_tema_' + slug(title)
    assert tid not in BY, tid
    place = mode([(m['vw'], m['sp'], m['ring']) for m in mem])
    ch = chap_of(mem[0]); chn = BY[ch]
    pp = [m['pdf']['p'] for m in mem]
    secs = []; synth = []
    for m in mem:
        own = [f for f in m.get('feats', []) if not re.match(r'^(Establecido|Propuesta|Abierto) \(E\d\)', f)]
        synth += [f for f in m.get('feats', []) if re.match(r'^(Establecido|Propuesta|Abierto) \(E\d\)', f)]
        secs.append({'t': f"{m['n']} (p. {m['pdf']['p']})", 'x': m.get('desc', ''), 'li': own, 'pdf': m['pdf']['p']})
        for s in m.get('sec', []):
            s = dict(s); s['t'] = re.sub(r'\s*\(p\. \d+\)$', '', s['t']) + f" · {m['n'][:60]}"
            secs.append(s)
    synth = list(dict.fromkeys(synth))[:8]
    refs = list(dict.fromkeys(r for m in mem for r in m.get('refs', [])))
    tags = list(dict.fromkeys(t for m in mem for t in m.get('tags', [])))
    rng = f'pp. {pp[0]}–{pp[-1]}' if pp[-1] - pp[0] == len(pp) - 1 else 'pp. ' + ', '.join(map(str, pp[:-1])) + f' y {pp[-1]}'
    capname = chn['n'].split(': ', 1)[-1] if ch != 'ag_apendice' else 'apéndice'
    desc = (f"Tema del {ATLAS} que reúne {len(mem)} láminas ({rng}) del "
            + (f"capítulo {int(ch[-2:])} ({capname})" if ch != 'ag_apendice' else 'apéndice')
            + ': ' + '; '.join(m['n'] for m in mem) + '. Cada lámina conserva abajo su idea principal, sus recuadros, la lectura de la figura y un botón que abre su página en el PDF incrustado.')
    note0 = re.sub(r'^Lámina de la p\. \d+ del', f'Láminas de las {rng} del', mem[0].get('note', ''))
    note0 = re.sub(r' Cabecera de fuentes de la lámina: .*?\. (?=En la cabecera)', ' ', note0)
    t = {'id': tid, 'n': title, 'ab': ab, 'k': mode([m['k'] for m in mem]), 'vw': place[0], 'sp': place[1], 'ring': place[2],
         'trad': mode([m.get('trad') for m in mem]), 'cs': mode([m.get('cs') for m in mem]),
         'y': max(m.get('y') or 0 for m in mem) or None, 'ev': mode([m.get('ev') for m in mem]),
         'desc': desc, 'feats': synth, 'sec': secs, 'note': note0, 'refs': refs,
         'rel': [r for m in mem for r in m.get('rel', [])], 'origen': 'atlas-geometrico',
         'pdf': dict(mem[0]['pdf']), 'tags': tags, '_ch': ch, '_p': pp[0]}
    if not t['y']: t.pop('y')
    for m in mem: MAP[m['id']] = tid
    TEMAS.append(t)

left = [n for n in LAM.values() if n['id'] not in used]
# láminas que quedan solas (si las hay) siguen como ficha propia
for n in left: n['_ch'] = chap_of(n); n['_p'] = n['pdf']['p']
fix = lambda i: MAP.get(i, i)
OUT = [n for n in N if n['id'] not in MAP] + TEMAS
IDS = {n['id'] for n in OUT}
for n in OUT:
    n['rel'] = [r for r in dict.fromkeys(fix(r) for r in n.get('rel', [])) if r != n['id'] and r in IDS]
    for s in n.get('sec', []):
        if s.get('links'):
            for L in s['links']:
                L['ids'] = [x for x in dict.fromkeys(fix(i) for i in L['ids']) if x in IDS]
            s['links'] = [L for L in s['links'] if L['ids']]
    # monografías: botón a la página de cada lámina
    if n['id'].startswith('ag_mono_'):
        for s in n.get('sec', []):
            m = re.search(r'\(p\. (\d+)\)$', s['t'])
            if m: s['pdf'] = int(m.group(1))

# capítulos: índice de temas en lugar del índice de láminas
CH = [n for n in OUT if n['id'].startswith('ag_cap') or n['id'] == 'ag_apendice']
for c in CH:
    items = sorted([n for n in OUT if n.get('_ch') == c['id']] +
                   [n for n in OUT if n['id'].startswith('ag_mono_') and c['id'] == 'ag_cap14'],
                   key=lambda n: n.get('_p') or n['pdf']['p'])
    nl = sum(len([s for s in n.get('sec', []) if s.get('pdf')]) or 1 for n in items)
    links = []
    for n in items:
        ps = [s['pdf'] for s in n.get('sec', []) if s.get('pdf')] or [n['pdf']['p']]
        links.append({'ids': [n['id']], 't': (f'pp. {ps[0]}–{ps[-1]}' if len(ps) > 1 else f'p. {ps[0]}') + f" · {len(ps)} lámina{'s' if len(ps) > 1 else ''}"})
    c['sec'] = [s for s in c['sec'] if not re.match(r'^(Láminas|Temas) del capítulo', s['t'])]
    c['sec'].append({'t': f'Temas del capítulo ({len(items)} fichas, {nl} láminas)',
                     'x': f"Las láminas del capítulo se agrupan por afinidad en fichas de tema" + (' y de monografía farmacológica' if c['id'] == 'ag_cap14' else '') + ". Cada ficha recorre sus láminas una a una, con un botón a su página del PDF; los botones «anterior» y «siguiente» de la ficha siguen el orden del libro.",
                     'links': links})
    c['rel'] = list(dict.fromkeys(c['rel'][:3] + [n['id'] for n in items] + c['rel'][3:]))
    c['rel'] = [r for r in c['rel'] if r in IDS and r != c['id']]

# serie del libro: capítulo, y después sus temas y monografías por página
order = []
for c in CH:
    order.append(c)
    order += sorted([n for n in OUT if n.get('_ch') == c['id']] + ([n for n in OUT if n['id'].startswith('ag_mono_')] if c['id'] == 'ag_cap14' else []),
                    key=lambda n: n.get('_p') or n['pdf']['p'])
for i, n in enumerate(order): n['serie'] = i
for n in OUT:
    n.pop('_ch', None); n.pop('_p', None)

mi = next(n for n in OUT if n['id'] == 'mapa_integr')
for s in mi.get('sec', []):
    if s['t'] == 'Capítulos trasladados a fichas':
        s['x'] = ('Cada capítulo del atlas tiene su ficha (pregunta, tres ideas, síntesis en tres columnas con nivel de evidencia y lo que prevalece). '
                  'Sus láminas se agrupan por afinidad en fichas de tema, que conservan lámina a lámina la idea principal, los recuadros, las fuentes resueltas '
                  'y un botón que abre la página en el PDF incrustado; las monografías farmacológicas del capítulo 14 tienen una ficha por fármaco. '
                  'Todas las fichas del atlas se recorren en el orden del libro con los botones «anterior» y «siguiente».')

with open(SRC, 'w', encoding='utf8') as f:
    for n in OUT: f.write(json.dumps(n, ensure_ascii=False) + '\n')
X = json.load(open(EXTRA, encoding='utf8'))
X['redirect'] = {k: v for k, v in X['redirect'].items() if not k.startswith('ag_')}
X['redirect'].update(MAP)
json.dump(X, open(EXTRA, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'temas {len(TEMAS)} · láminas agrupadas {len(MAP)} · sueltas {len(left)} · serie {len(order)} · nodos {len(OUT)}', file=sys.stderr)
