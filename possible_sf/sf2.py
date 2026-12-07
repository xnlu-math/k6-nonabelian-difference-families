import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sf.py')).read().split("# sanity")[0])
Z = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centres.txt')):
    n, i, z, o5 = map(int, l.split()); Z[(n, i)] = (z, o5)
def analyse2(v):
    kind, n, N, t, out = analyse(v)
    res = []
    for i, desc, nu, rr in out:
        z, o5 = Z[(n, i)]
        zout = z - 1 if kind == 'PR' else (z - 5 if o5 else z - 1)   # |Z(G) \ N| for every choice of N
        fz = -(-zout // 30)
        ok = [(s, f) for s, f, tag in rr if tag == 'ok']
        ok2 = [(s, f) for s, f in ok if f >= fz]
        res.append((i, desc, nu, z, fz, ok, ok2))
    return kind, n, N, t, res
import json
summ = {}
for v in sorted(rows):
    kind, n, N, t, res = analyse2(v)
    m1 = max([s for r in res for s, f in r[5]] or [0]); m2 = max([s for r in res for s, f in r[6]] or [0])
    lost = [(r[0], sorted(set(r[5]) - set(r[6]))) for r in res if set(r[5]) - set(r[6])]
    summ[v] = (m1, m2)
    if lost or m1 != m2:
        print(v, kind, 't=%d' % t, 'max s %d -> %d' % (m1, m2), 'removed:', lost, ' Z:', [(r[0], r[3], r[4]) for r in res])
json.dump({str(v): analyse2(v) for v in rows}, open('sf2.json', 'w'))
# realized pairs still allowed?
for v, L in REAL.items():
    kind, n, N, t, res = analyse2(v)
    for s, f, gid, src in L:
        for g in [int(x) for x in str(gid).split(' or ')]:
            r = [r for r in res if r[0] == g][0]
            assert (s, f) in r[6], (v, s, f, g)
print('realized pairs ok')
