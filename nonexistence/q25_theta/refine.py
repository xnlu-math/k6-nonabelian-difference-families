"""Refined feasibility: split the non-free columns by KIND, the way the pair stabilizer acts on a pair of that column
(for each j with theta^j preserving the class: does theta^j fix d or send it to d^-1).  Kind is a Gamma-invariant of the
pair orbit, so every row covers a fixed number of columns of each kind, and an exact cover must match per kind.
usage: python3 refine.py n q w uc ux s-list [1r]      (uses rows_<v>_<uc>_<ux>.pkl if present, else computes the rows)
"""
import os, pickle, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symprep import Sym, special_rows



def kinds_of(S):
    rep = {}
    for g in range(1, S.N):
        if S.col[S.cls[g]] >= 0:
            rep.setdefault(S.col[S.cls[g]], g)
    kind = {}
    for c in range(S.ncol):
        d, sig = rep[c], []
        for j in range(1, S.m):
            e = S.thp[j][d]
            if e == d: sig.append((j, 'fix'))
            elif e == S.inv[d]: sig.append((j, 'inv'))
        kind[c] = (S.t[c],) + tuple(sig)
    return kind


def refined(S, rows, allowed):
    """rows: list of (B, support).  Returns kinds, need, types, ty (Counter), sols, typeof(B, sup) -> index"""
    kind = kinds_of(S)
    kinds = sorted(set(kind.values()))
    need = tuple(sum(1 for c in range(S.ncol) if kind[c] == k) for k in kinds)
    def key(B, sup):
        st = S.stab(list(B))
        return (len(st), sum(1 for g, j in st if j == 0)) + tuple(sum(1 for c in sup if kind[c] == k) for k in kinds)
    ty = Counter(key(B, sup) for B, sup in rows)
    types = sorted(ty)
    full = (1, 1) + tuple(15 if k == (1,) else 0 for k in kinds)
    allt = types + [full]
    target = S.target
    sols = []
    def rec(i, cnt, acc):
        if i == len(allt):
            if acc != need: return
            sh = sum(c * S.m * t[1] // t[0] for c, t in zip(cnt, allt) if t[1] == 3)
            fu = sum(c * S.m * t[1] // t[0] for c, t in zip(cnt, allt) if t[1] == 1)
            if sh in allowed and 3 * fu + sh == target: sols.append(tuple(cnt))
            return
        t, c = allt[i], 0
        while True:
            a2 = tuple(a + c * x for a, x in zip(acc, t[2:]))
            if any(x > y for x, y in zip(a2, need)): break
            rec(i + 1, cnt + [c], a2)
            c += 1
            if not any(t[2:]): break
    rec(0, [], tuple(0 for _ in kinds))
    tindex = {t: i for i, t in enumerate(types)}
    return kinds, need, types, ty, sols, (lambda B, sup: tindex[key(B, sup)])


if __name__ == '__main__':
    n, q, w, uc, ux = map(int, sys.argv[1:6])
    allowed = tuple(map(int, sys.argv[6].split(',')))
    onerot = len(sys.argv) > 7 and sys.argv[7] == '1r'
    S = Sym(n, q, w, uc, ux, onerot)
    pk = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'rows_{S.N}_{uc}_{ux}{"_1r" if onerot else ""}.pkl')
    if os.path.exists(pk):
        rows = [(B, sup) for B, i, sup in pickle.load(open(pk, 'rb'))['rows']]
        src = 'cache (usable types only)'
    else:
        rows = [(B, sup) for sup, (B, s, gb, kd) in special_rows(S, log=lambda *a: None).items()]
        src = 'computed'
    kinds, need, types, ty, sols, _ = refined(S, rows, allowed)
    print(f'G=({n} x F{q}:C3) theta=({uc}c,{ux}x,a) m={S.m}; rows from {src}')
    print('  column kinds (t, (j, fix|inv)...): ' + ', '.join(f'{k}: {x}' for k, x in zip(kinds, need)))
    for t in types: print(f'  row type (|Gamma_B|, |G_B|, per kind) {t}: {ty[t]}')
    print(f'  refined feasible vectors: {len(sols)}' + (f', e.g. {sols[:6]}' if sols else '  -> IMPOSSIBLE'), flush=True)
