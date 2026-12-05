#!/usr/bin/env python3
"""Rewrite the geometry embedded in index.html from tools/geometry.json.

    python3 tools/build.py            (safe to rerun: same input gives same output)

Only needed when the geometry itself changes; drawing settings live in config.js.

1. Infinite polyhedra: the page decides how much to show (config.js), so for each one this stores, besides the stored
   patch, `trust` (the radius inside which the stored faces are complete) and `T` (translations of the polyhedron
   onto itself), so the page can tile out as far as it needs. Closed faces are moved whole; infinite faces (helices,
   zigzags) as 3-edge pieces that the page joins up again (opentile.py). Checked here: tiling out with T gives every
   face out to CHECK_R. Pairs with the same skeleton that were stored turned or mirrored are turned onto each other
   first (ALIGN), so the page can show the same edges on both.
2. Drops the fields the page does not read, and orders the Pure section (PURE_ORDER).
"""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from complete import extend, face_trust, check, translations
import opentile

CHECK_R = 6.0       # tiling out with T must give every face out to this radius
# same skeleton but stored turned or mirrored: turned here onto the first (only the starting view changes). LIKE: same
# skeleton without being Petrials: the page draws it on the edges of the other's cells.
ALIGN = {'{oo,4}_.,*3': '{6,4}_6', '{oo,3}^(b)': '{oo,3}^(a)'}
LIKE = {'{oo,4}_.,*3': '{6,4}_6'}

PURE_ORDER = ['{6,6|3}', '{6,4|4}', '{4,6|4}', '{oo,6}_6,3', '{oo,4}_6,4', '{oo,6}_4,4',
              '{6,6}_4', '{4,6}_6', '{6,4}_6', '{oo,4}_.,*3', '{oo,3}^(a)', '{oo,3}^(b)']

def main(geo, page):
    S = open(page, encoding='utf-8').read()
    pat = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)
    DATA = json.load(open(geo, encoding='utf-8'))
    for pid, ref in ALIGN.items():
        M = opentile.align(DATA[pid], DATA[ref])
        assert M, pid + ': no isometry onto ' + ref
        V = opentile.verts(DATA[pid])
        DATA[pid]['V'] = [round(sum(M[i][k] * v[k] for k in range(3)), 3) for v in V for i in range(3)]
    for pid, ref in LIKE.items(): DATA[pid]['like'] = ref
    for pid, d in DATA.items():
        for f in d['F']:
            for k in ('ins', 's'): f.pop(k, None)
        for k in ('id', 'face', 'vf'): d.pop(k, None)
        if d['finite']: continue
        if d['F'][0]['c']:          # closed faces
            trust, _ = face_trust(d)
            basis = translations(d, trust)
            t = copy.deepcopy(d)
            extend(t, CHECK_R, trust)
            assert check(t, CHECK_R) == 0, pid + ': tiling out does not reach CHECK_R'
        else:                       # infinite faces: tiled out from their 3-edge pieces (opentile.py)
            q = max(opentile.degree(d))
            r0 = max(opentile.norm(v) for v in opentile.verts(d)) - 0.05
            best = None
            for trust in (opentile.piece_trust(d), r0):
                basis = opentile.translations(d, trust)
                if len(basis) < 2: continue
                V, F = opentile.tile(d, basis, trust, CHECK_R)
                if opentile.check(V, F, q, CHECK_R - 2) == 0 and (not best or len(basis) > len(best[1])):
                    best = (trust, basis)
            assert best, pid + ': no translations that tile it out'
            trust, basis = best
            d['open'] = 1
        d['trust'] = round(trust, 3)
        d['T'] = [[round(x, 3) for x in b] for b in basis]
        # the page builds the shown part (edges, colours, base vertex) itself
        for k in ('E', 'base', 'baseFaces'): d.pop(k, None)
        for f in d['F']: f.pop('col', None)
    blob = json.dumps(DATA, separators=(',', ':'), ensure_ascii=False)
    S = pat.sub(lambda m: m.group(1) + blob + m.group(3), S, count=1)
    mpat = re.compile(r'(<script type="application/json" id="meta">)(.*?)(</script>)', re.S)
    META = json.loads(mpat.search(S).group(2))
    pure = [m for m in META if m['group'] == 'Pure']
    assert sorted(m['id'] for m in pure) == sorted(PURE_ORDER)
    first = META.index(pure[0])
    META = META[:first] + sorted(pure, key=lambda m: PURE_ORDER.index(m['id']))
    S = mpat.sub(lambda m: m.group(1) + json.dumps(META, separators=(',', ':'), ensure_ascii=False) + m.group(3), S, count=1)
    open(page, 'w', encoding='utf-8').write(S)

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    args = sys.argv[1:]
    main(args[0] if args else os.path.join(here, 'geometry.json'),
         args[1] if len(args) > 1 else os.path.join(here, '..', 'index.html'))
