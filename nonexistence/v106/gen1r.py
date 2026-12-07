"""Method A, block catalogue for a (G,Q,6,1) difference family (1-rotational S(2,6,|G|+1) for |Q| = 5),
generalizing ../s81/gen81.py by a hole Q: no difference of a base block lies in Q.
The admissible base blocks (left development, ordered differences x^-1 y) up to left translation.
Full blocks are grown point by point from the identity with all differences distinct; short blocks
are unions of right cosets of a subgroup H of order 2, 3 or 6 containing H.  A block B with
stabilizer of order s is admissible if every element of Delta(B) occurs exactly s times.
Writes an exact-cover file for dlx: columns = classes {d, d^-1}, one row per block.
usage: gen1r.py tables1r.json NAME out.rows [HOLEINDEX]"""
import json, sys
from itertools import combinations
T = json.load(open(sys.argv[1]))[sys.argv[2]]
mul, one = T['mul'], T['one']
Q = set(T['holes'][int(sys.argv[4]) if len(sys.argv) > 4 else 0])
n = len(mul)
inv = [next(j for j in range(n) if mul[i][j] == one) for i in range(n)]
cls = {}
for d in range(n):
    if d not in Q: cls.setdefault(min(d, inv[d]), len(cls))
item = {d: cls[min(d, inv[d])] for d in range(n) if d not in Q}
NI = len(cls)
def canon(B):
    return min(tuple(sorted(mul[inv[x]][y] for y in B)) for x in B)
blocks = {}
def consider(B):
    s = sum(1 for g in B if all(mul[g][x] in B for x in B))
    cnt = {}
    for x in B:
        for y in B:
            if x != y:
                d = mul[inv[x]][y]; cnt[d] = cnt.get(d, 0) + 1
    if any(c != s for c in cnt.values()) or any(d in Q for d in cnt): return
    blocks.setdefault(canon(B), (sorted({item[d] for d in cnt}), s))
def grow(B, used, start):
    if len(B) == 6:
        consider(B); return
    for y in range(start, n):
        if y in B: continue
        new = []
        ok = True
        for x in B:
            for d in (mul[inv[x]][y], mul[inv[y]][x]):
                if d in Q or d in used or d in new: ok = False; break
                new.append(d)
            if not ok: break
        if ok: grow(B + [y], used | set(new), y + 1)
grow([one], set(), 0)
nfull = len(blocks)
def subgroup(gens):
    S = {one}; fr = [one]
    while fr:
        x = fr.pop()
        for g in gens:
            y = mul[x][g]
            if y not in S: S.add(y); fr.append(y)
    return frozenset(S)
subs = {S for a in range(n) for b in range(n) for S in [subgroup([a, b])] if len(S) in (2, 3, 6)}
for H in subs:
    cos = {frozenset(mul[x][b] for x in H) for b in range(n)}
    cos = [c for c in cos if one not in c]
    for extra in combinations(cos, 6 // len(H) - 1):
        B = sorted(set(H).union(*extra))
        if len(B) == 6: consider(B)
with open(sys.argv[3], 'w') as f:
    f.write(f'{NI} {len(blocks)}\n')
    for B, (items, s) in blocks.items():
        f.write(' '.join(map(str, items)) + f' | {"F" if s == 1 else "S"}{s} ' + ' '.join(map(str, B)) + '\n')
from collections import Counter
print(f'{sys.argv[2]}: {NI} classes; admissible blocks up to translation by stabilizer order: {sorted(Counter(s for _, s in blocks.values()).items())}', flush=True)
