"""decide_c.py n uc ux [1r] : export the instance of a theta-symmetric search with exactly one free full master
(vector with F = 1) for decide.c: group table, free-column index of every element, and the special rows by type
(|Gamma_B|, |G_B|) with their masks on the non-free and on the free columns.

Output: decide_<n>_<uc>_<ux>.txt
  N nfree nnon
  N lines: the multiplication table
  inv (N numbers), colpos (N numbers; -1 = not in a free column)
  then for every row type: "T |Gamma_B| |G_B| count" and count lines "nonfree_mask free_mask b0..b5"."""
import pickle, sys
from collections import defaultdict
from symprep import Sym
n, uc, ux = map(int, sys.argv[1:4]); onerot = len(sys.argv) > 4
S = Sym(n, -1, 0, uc, ux, onerot)
D = pickle.load(open(f'rows_{S.N}_{uc}_{ux}' + ('_1r' if onerot else '') + '.pkl', 'rb'))
free = [c for c in range(S.ncol) if S.t[c] == 1]; fpos = {c: i for i, c in enumerate(free)}
nonfree = [c for c in range(S.ncol) if S.t[c] > 1]; npos = {c: i for i, c in enumerate(nonfree)}
rows = defaultdict(list)
for B, i, sup in D['rows']:
    fm = sum(1 << fpos[c] for c in sup if c in fpos); nm = sum(1 << npos[c] for c in sup if c in npos)
    st = S.stab(list(B))
    rows[(len(st), sum(1 for g, j in st if j == 0))].append((nm, fm, B))
colpos = [-1] * S.N
for g in range(1, S.N):
    c = S.col[S.cls[g]]
    if c in fpos: colpos[g] = fpos[c]
with open(f'decide_{n}_{uc}_{ux}.txt', 'w') as f:
    f.write(f'{S.N} {len(free)} {len(nonfree)}\n')
    for r in S.T: f.write(' '.join(map(str, r)) + '\n')
    f.write(' '.join(map(str, S.inv)) + '\n'); f.write(' '.join(map(str, colpos)) + '\n')
    for k in sorted(rows):
        f.write(f'T {k[0]} {k[1]} {len(rows[k])}\n')
        for nm, fm, B in rows[k]: f.write(f'{nm} {fm} ' + ' '.join(map(str, B)) + '\n')
print({k: len(v) for k, v in rows.items()}, 'free', len(free), 'nonfree', len(nonfree))
