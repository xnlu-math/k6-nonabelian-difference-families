"""Independent block generation: all 6-subsets containing the identity, tested directly."""
import json, sys
from itertools import combinations
T = json.load(open(sys.argv[1]))[sys.argv[2]]
mul, one, N = T['mul'], T['one'], set(T['N'])
n = len(mul)
inv = [next(j for j in range(n) if mul[i][j] == one) for i in range(n)]
others = [x for x in range(n) if x != one]
found = set()
for rest in combinations(others, 5):
    B = (one,) + rest
    cnt = {}
    bad = False
    for x in B:
        ix = inv[x]
        for y in B:
            if x != y:
                d = mul[ix][y]
                if d in N: bad = True; break
                cnt[d] = cnt.get(d, 0) + 1
        if bad: break
    if bad: continue
    s = sum(1 for g in B if all(mul[g][x] in B for x in B))
    if all(c == s for c in cnt.values()):
        found.add((min(tuple(sorted(mul[inv[x]][y] for y in B)) for x in B), s))
from collections import Counter
print(sys.argv[2], 'brute force: admissible blocks up to translation by stabilizer order:', sorted(Counter(s for _, s in found).items()))
