"""Develop base blocks printed by brute81 ("first solution: {..}/s {..}/s ...") over the group of a
table file and check that every pair of the |G| points lies in exactly one block.
usage: verify_sol.py tab.txt log"""
import re, sys
from itertools import combinations
L = open(sys.argv[1]).read().split('\n'); n, one = map(int, L[0].split()); T = [list(map(int, l.split())) for l in L[1:n + 1]]
line = next(l for l in open(sys.argv[2]) if l.startswith('first solution'))
base = [list(map(int, b.split(','))) for b in re.findall(r'\{([\d,]+)\}', line)]
blocks = {frozenset(T[g][x] for x in B) for B in base for g in range(n)}
cnt = {}
for b in blocks:
    for p in combinations(sorted(b), 2): cnt[p] = cnt.get(p, 0) + 1
ok = len(cnt) == n * (n - 1) // 2 and set(cnt.values()) == {1}
print(f'{len(base)} base blocks, {len(blocks)} blocks (expected {n * (n - 1) // 30}); every pair exactly once: {ok}')
