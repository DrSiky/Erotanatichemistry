#!/usr/bin/env python3
"""Lleva a los nodos vigentes lo que cambia entre dos ediciones del atlas geométrico, sin tocar lo demás.

Uso: python3 trabajo/fusionar_version.py <anterior.jsonl> <nueva.jsonl> [--write]
Las dos entradas son salidas de ampliacion_ordenada.py (AG_SALIDA) con la edición incrustada y con la nueva.
Fusión a tres bandas por nodo y campo: si el nodo vigente conserva el valor anterior, pasa al nuevo; en las listas
se sustituyen o añaden solo los elementos que cambian. Si un campo se editó después y además cambia, avisa y para.
"""
import json, sys, collections
from os.path import join, dirname
SRC = join(dirname(__file__), '..', 'src', 'data', 'nodes.jsonl')
load = lambda f: collections.OrderedDict((n['id'], n) for n in map(json.loads, open(f, encoding='utf8')))
A, B, C = load(sys.argv[1]), load(sys.argv[2]), load(SRC)
ST, BAD = collections.Counter(), []
J = lambda o: json.dumps(o, ensure_ascii=False, sort_keys=True)

def bloque(i, a, b, c):
    """Apartados: el bloque que difiere entre a y b se sustituye en c en su sitio."""
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]: k += 1
    z = 0
    while z < min(len(a), len(b)) - k and a[-1 - z] == b[-1 - z]: z += 1
    old, new = a[k:len(a) - z], b[k:len(b) - z]
    if old:
        at = [p for p in range(len(c) - len(old) + 1) if c[p:p + len(old)] == old]
        if len(at) != 1: BAD.append((i, 'sec', len(at))); return c
        return c[:at[0]] + new + c[at[0] + len(old):]
    # solo hay añadidos: tras el apartado anterior; si no hay ninguno, antes de las láminas de otra obra
    if k and a[k - 1] in c: p = c.index(a[k - 1]) + 1
    else: p = next((q for q, s in enumerate(c) if s['t'].startswith('Láminas de «')), len(c))
    return c[:p] + new + c[p:]
def lista(i, k, a, b, c):
    """Referencias y enlaces: cada elemento cambiado se sustituye en su lugar y los nuevos van al final."""
    quit_, add = [x for x in a if x not in b], [x for x in b if x not in a]
    out = list(c)
    if k == 'refs' and len(a) == len(b):
        for x, y in zip(a, b):
            if x != y and x in out: out[out.index(x)] = y
    else:
        out = [x for x in out if x not in quit_]
    return out + [x for x in add if x not in out]
for i in B:
    if i not in A: BAD.append((i, 'nodo nuevo')); continue
    a, b, c = A[i], B[i], C.get(i)
    if c is None: BAD.append((i, 'falta en los nodos vigentes')); continue
    ch = []
    for k in b:
        if a.get(k) == b[k]: continue
        if J(c.get(k)) == J(a.get(k)): c[k] = b[k]
        elif k == 'sec': c[k] = bloque(i, a.get(k, []), b[k], c.get(k, []))
        elif k in ('refs', 'rel'): c[k] = lista(i, k, a.get(k, []), b[k], c.get(k, []))
        elif k == 'pdf' and a.get(k) is None: ST['pdf conservado'] += 1; continue
        else: BAD.append((i, k, c.get(k))); continue
        ch.append(k); ST[k] += 1
    if ch: ST['nodos'] += 1
    for s in c.get('sec', []):
        if s.get('pdf') and not s.get('doc') and s not in b['sec']: BAD.append((i, 'lámina que no está en la edición nueva', s['pdf']))
print(dict(ST))
for x in BAD: print('REVISAR', str(x)[:300])
if BAD: sys.exit(1)
if '--write' in sys.argv:
    with open(SRC, 'w', encoding='utf8') as f:
        for n in C.values(): f.write(json.dumps(n, ensure_ascii=False) + '\n')
