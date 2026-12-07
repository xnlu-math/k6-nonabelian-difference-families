"""Like quotient81.py, but for quotients Q of order 9 every 6-multiset of Q is allowed as the image
of a full block (subject only to <= |N|-1 identity and <= |N| other differences), so a failure
does not depend on the block catalogue.  Short images are taken from the catalogue.
usage: quotient9_all.py tables81.json NAME rows_file profiles"""
import json, sys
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
subs = {gen([a, b]) for a in range(n) for b in range(n)}
normal = [S for S in subs if len(S) == 9 and all(mul[mul[inv[g]][h]][g] in S for g in range(n) for h in S)]
short = []
for line in open(sys.argv[3]).readlines()[1:]:
    tag, *B = line.split('|')[1].split()
    if tag != 'F1':
        B = list(map(int, B)); short.append(sorted({mul[inv[x]][y] for x in B for y in B if x != y}))
for N in normal:
    cid = [-1] * n; reps = []
    for g in range(n):
        if cid[g] < 0:
            for h in N: cid[mul[g][h]] = len(reps)
            reps.append(g)
    qm = [[cid[mul[reps[a]][reps[b]]] for b in range(9)] for a in range(9)]
    qi = [qm[a].index(cid[one]) for a in range(9)]
    e = cid[one]
    VF = set()
    for M in cwr(range(9), 6):
        v = [0] * 9
        for i in range(6):
            for j in range(6):
                if i != j: v[qm[qi[M[i]]][M[j]]] += 1
        if v[e] <= 8 and max(v) <= 9: VF.add(tuple(v))
    VS = sorted({tuple(sum(1 for d in D if cid[d] == c) for c in range(9)) for D in short})
    tgt = [9] * 9; tgt[e] = 8
    res = []
    for f, s in profiles:
        ok = False
        for combo in cwr(VS, s):
            R = [tgt[i] - sum(c[i] for c in combo) for i in range(9)]
            if min(R) < 0: continue
            ok = tuple(R) in VF if f == 1 else any(tuple(R[i] - v[i] for i in range(9)) in VF for v in VF)
            if ok: break
        res.append(f'({f},{s}):{"pass" if ok else "FAIL"}')
    abel = all(qm[a][b] == qm[b][a] for a in range(9) for b in range(9))
    cyc = any(len({qm[a][a], a, e, qm[qm[a][a]][a]}) and len({cid[x] for x in gen([reps[a]])}) == 9 for a in range(9))
    print(f'{sys.argv[2]} |N|=9 Q={"C9" if cyc else "C3^2"}: {len(VF)} admissible full vectors (all multisets), {len(VS)} short; ' + ' '.join(res))
