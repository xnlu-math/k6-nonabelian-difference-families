"""Develop base blocks printed by brute1r ("first solution: {..}/s {..}/s ...") over the group of a
table file, add the blocks gQ u {oo} (one per left coset of the hole Q), and check that every pair of
the |G|+1 points lies in exactly one block.
usage: verify_1r.py tab.txt hole.txt log"""
import re, sys
from itertools import combinations
L = open(sys.argv[1]).read().split('\n'); n, one = map(int, L[0].split()); T = [list(map(int, l.split())) for l in L[1:n + 1]]
Q = list(map(int, open(sys.argv[2]).read().split()))
line = next(l for l in open(sys.argv[3]) if l.startswith('first solution'))
base = [list(map(int, b.split(','))) for b in re.findall(r'\{([\d,]+)\}', line)]
INF = n
blocks = {frozenset(T[g][x] for x in B) for B in base for g in range(n)}
blocks |= {frozenset([T[g][q] for q in Q] + [INF]) for g in range(n)}
cnt = {}
for b in blocks:
    assert len(b) == 6
    for p in combinations(sorted(b), 2): cnt[p] = cnt.get(p, 0) + 1
v = n + 1
ok = len(cnt) == v * (v - 1) // 2 and set(cnt.values()) == {1}
print(f'{len(base)} base blocks, {len(blocks)} blocks (expected {v * (v - 1) // 30}); every pair exactly once: {ok}')
