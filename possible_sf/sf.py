import os
import re, sys
from functools import lru_cache
rows = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cand_groups.txt')):
    m = re.match(r'(PR|1R) (\d+) (\d+) (\d+) (\d+) \[([^\]]*)\] (.*)', l.strip())
    if m:
        kind, v, n, i, nu = m.group(1), *map(int, m.group(2, 3, 4, 5)), 
        rows.setdefault(int(m.group(2)), []).append((m.group(1), int(m.group(3)), int(m.group(4)), int(m.group(5)), m.group(7)))
rows[21] = [('PR', 21, 1, 7, 'C7 : C3')]
VALS = (0, 10, 16, 18, 22, 24)

@lru_cache(None)
def rep(D, f):           # D = sum of exactly f values from VALS ?
    if f == 0:
        return D == 0
    return any(D - c >= 0 and rep(D - c, f - 1) for c in VALS)

def analyse(v):
    kind = rows[v][0][0]
    n = v if kind == 'PR' else v - 1
    N = 1 if kind == 'PR' else 5
    t = (n - N) // 10
    out = []
    for _, n_, i, nu, desc in rows[v]:
        smax_nu = nu // 2
        res = []
        for s in range(1, t + 1):
            if (t - s) % 3:
                continue
            f = (t - s) // 3
            if 2 * s > nu:
                continue
            tag = 'ok'
            if n % 9:
                D = 2 * n // 3 - 8 * s
                if D < 0:
                    tag = 'K'        # s > |G|/12
                elif not rep(D, f):
                    tag = 'K*'       # excluded only by the exact count
            res.append((s, f, tag))
        out.append((i, desc, nu, res))
    return kind, n, N, t, out

REAL = {  # v: list of (s, f, group id, source)
 201: [(14, 2, 1, 'Table 1')], 231: [(2, 7, 1, 'Table 1')], 291: [(20, 3, 1, 'Table 1')],
 351: [(2, 11, 3, 'Table 1')], 381: [(26, 4, 1, 'Table 1')], 441: [(8, 12, 9, '[BHR2]')],
 471: [(14, 11, 1, 'Table 1')], 621: [(2, 20, 3, 'Table 1')], 651: [(44, 7, 3, 'Table 1')],
 711: [(5, 22, 3, 'Table 1')], 741: [(5, 23, 2, 'Table 1')], 831: [(53, 10, 1, 'Table 1')],
 861: [(2, 28, 1, 'Table 1')], 891: [(2, 29, 12, 'Table 1')], 921: [(35, 19, 1, 'Table 1')], 981: [(8, 30, 4, 'Table 1')],
 136: [(1, 4, 3, '[BHR1], 11 designs'), (1, 4, 4, 'Mills, see [BHR1]')], 196: [(1, 6, 1, 'Table 2')],
 226: [(10, 4, 5, '[BHR2]')], 286: [(4, 8, 1, 'Table 2')], 316: [(4, 9, 3, 'Table 2')],
 376: [(4, 11, 6, 'Table 2')], 406: [(4, 12, 15, 'Table 2')], 466: [(4, 14, 3, 'Table 2')],
 526: [(1, 17, 1, 'Table 2')], 556: [(10, 15, 1, 'Table 2')], 586: [(4, 18, 3, 'Table 2')],
 646: [(4, 20, 1, 'Table 2')], 676: [(43, 8, 12, 'Table 2')], 736: [(10, 21, 4, 'Table 2')],
 826: [(1, 27, 4, 'Table 2')], 856: [(1, 28, 4, 'Table 2')], 916: [(10, 27, 3, 'Table 2')],
 946: [(16, 26, 12, 'Table 2')], 976: [(10, 29, 4, 'Table 2')],
}
STATUS = {21: 'no S(2,6,21) exists', 81: 'none (Prop 6.3, search)', 76: 'none ([BHR1], search)',
          106: 'none (Prop 6.4, search)', 111: 'exists [AG]; (2,5) over (111,1), Example A.1',
          171: 'exists [AM]; (f,s) not recorded here'}

# sanity: every realized pair must pass the filters for its group
for v, L in REAL.items():
    kind, n, N, t, out = analyse(v)
    for s, f, gid, src in L:
        ids = [int(x) for x in str(gid).split(' or ')]
        for g in ids:
            res = [r for (i, d, nu, rr) in out if i == g for r in rr]
            assert (s, f, 'ok') in res, (v, s, f, g, res)
print('all realized pairs pass the filters')
import json
json.dump({v: analyse(v) for v in rows}, open('sf.json', 'w'))
for v in sorted(rows):
    kind, n, N, t, out = analyse(v)
    k = [(i, [(s, f) for s, f, tag in rr if tag == 'K*']) for i, d, nu, rr in out]
    k = [x for x in k if x[1]]
    if k: print(v, 'excluded only by exact count:', k)
print(len(rows), 'orders')
