"""Exhaustive search for (G,N,6,1) difference families (left development) over a small group.
Blocks are normalized to contain the identity; short blocks are unions of right cosets of their
stabilizer H (|H| in {2,3,6}).  Exact cover over the classes {d, d^-1} of G \\ N."""
import json, sys
from itertools import combinations
T = json.load(open(sys.argv[1]))[sys.argv[2]]
mul, one, N = T['mul'], T['one'], set(T['N'])
n = len(mul)
inv = [next(j for j in range(n) if mul[i][j] == one) for i in range(n)]
cls = {}
for d in range(n):
    if d in N: continue
    c = min(d, inv[d])
    cls.setdefault(c, len(cls))
item = {d: cls[min(d, inv[d])] for d in range(n) if d not in N}
NI = len(cls)

def diffs(B):
    return [mul[inv[x]][y] for x in B for y in B if x != y]

def canon(B):
    return min(tuple(sorted(mul[inv[x]][y] for y in B)) for x in B)

blocks = {}   # canonical block -> (mask, stabilizer order)
def consider(B):
    s = sum(1 for g in B if all(mul[g][x] in B for x in B))
    cnt = {}
    for d in diffs(B):
        if d in N: return
        cnt[d] = cnt.get(d, 0) + 1
    if any(c != s for c in cnt.values()): return
    mask = 0
    for d in cnt: mask |= 1 << item[d]
    blocks.setdefault(canon(B), (mask, s))

# full blocks: incremental, all differences distinct and outside N
def grow(B, used, start):
    if len(B) == 6:
        consider(B); return
    for y in range(start, n):
        if y in B: continue
        new = []
        ok = True
        for x in B:
            for d in (mul[inv[x]][y], mul[inv[y]][x]):
                if d in N or d in used or d in new: ok = False; break
                new.append(d)
            if not ok: break
        if ok:
            grow(B + [y], used | set(new), y + 1)
grow([one], set(), 0)
nfull = len(blocks)
# short blocks: H <= G of order 2,3,6, B = H u Hb2 u ... (contains H)
elts = range(n)
def subgroup(gens):
    S = {one}; frontier = [one]
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = mul[x][g]
            if y not in S: S.add(y); frontier.append(y)
    return frozenset(S)
subs = set()
for a in elts:
    for b in elts:
        S = subgroup([a, b])
        if len(S) in (2, 3, 6): subs.add(S)
for H in subs:
    h = len(H)
    cos = {frozenset(mul[x][b] for x in H) for b in elts}
    cos = [c for c in cos if one not in c]
    for extra in combinations(cos, 6 // h - 1):
        B = sorted(set(H).union(*extra))
        if len(B) == 6: consider(B)
print(f'{sys.argv[2]}: {NI} items, {nfull} full and {len(blocks) - nfull} short admissible blocks (up to translation)')
FULL = (1 << NI) - 1
byitem = [[] for _ in range(NI)]
for B, (m, s) in blocks.items():
    for i in range(NI):
        if m >> i & 1: byitem[i].append((m, B, s))
sols = []
def search(cov, chosen):
    if cov == FULL:
        sols.append(list(chosen)); return len(sols) < 5
    best = None
    for i in range(NI):
        if not cov >> i & 1:
            opts = [o for o in byitem[i] if not o[0] & cov]
            if best is None or len(opts) < len(best): best = opts
            if not opts: return True
    for o in best:
        chosen.append(o)
        if not search(cov | o[0], chosen): return False
        chosen.pop()
    return True
search(0, [])
print('solutions found:', len(sols))
for S in sols[:2]:
    print([(B, s) for m, B, s in S])
