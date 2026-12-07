"""Quotient test for point-regular S(2,6,81): for each normal subgroup N, project the difference
family to Q = G/N.  Necessary condition (group ring of Q):
   sum_full pi(Delta B) + sum_short pi(Delta S)/3 = (|N|-1)*1 + |N|*(Q - 1).
Full and short projected difference vectors are taken from the method-A catalogue.
usage: quotient81.py tables81.json NAME rows_file profiles   (profiles like 2,2:1,5)"""
import json, sys
from collections import Counter
from itertools import combinations_with_replacement as cwr
T = json.load(open(sys.argv[1]))[sys.argv[2]]; mul, one = T['mul'], T['one']; n = len(mul)
inv = [mul[i].index(one) for i in range(n)]
profiles = [tuple(map(int, p.split(','))) for p in sys.argv[4].split(':')]
def gen(gs):
    S = {one}; fr = [one]
    while fr:
        x = fr.pop()
        for g in gs:
            y = mul[x][g]
            if y not in S: S.add(y); fr.append(y)
    return frozenset(S)
subs = {gen([a]) for a in range(n)} | {gen([a, b]) for a in range(n) for b in range(a + 1, n)}
normal = sorted((S for S in subs if 1 < len(S) < n and all(mul[mul[inv[g]][h]][g] in S for g in range(n) for h in S)), key=len)
Z = [z for z in range(n) if all(mul[z][g] == mul[g][z] for g in range(n))]
full, short = [], []
for line in open(sys.argv[3]).readlines()[1:]:
    tag, *B = line.split('|')[1].split(); B = list(map(int, B))
    D = [mul[inv[x]][y] for x in B for y in B if x != y]
    (full if tag == 'F1' else short).append(D if tag == 'F1' else sorted(set(D)))
print(f'{sys.argv[2]}: |Z|={len(Z)}, normal subgroups by order {dict(Counter(map(len, normal)))}, {len(full)} full, {len(short)} short', flush=True)
for N in normal:
    if len(N) == 27: continue
    cid = [-1] * n; reps = []
    for g in range(n):
        if cid[g] < 0:
            for h in N: cid[mul[g][h]] = len(reps)
            reps.append(g)
    q = len(reps)
    def vec(D):
        v = [0] * q
        for d in D: v[cid[d]] += 1
        return tuple(v)
    VF = {vec(D) for D in full}; VS = sorted({vec(D) for D in short})
    tgt = [len(N)] * q; tgt[cid[one]] = len(N) - 1
    feas = []
    for f, s in profiles:
        ok = False
        for combo in cwr(VS, s):
            R = [tgt[i] - sum(c[i] for c in combo) for i in range(q)]
            if min(R) < 0: continue
            if f == 1: ok = tuple(R) in VF
            elif f == 2: ok = any(tuple(R[i] - v[i] for i in range(q)) in VF for v in VF)
            if ok: break
        feas.append(f'({f},{s}):{"pass" if ok else "FAIL"}')
    print(f'  |N|={len(N)} central={set(N) <= set(Z)} |Q|={q}: {len(VF)} full / {len(VS)} short vectors; ' + ' '.join(feas), flush=True)
