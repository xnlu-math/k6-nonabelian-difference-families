"""Row types of each 741 action and the integer feasibility of the column counts and the (f,s) profile.
A row with |Gamma_B| = s and |G_B| = g gives m*g/s G-orbits, short iff g = 3.  Full masters: (0 non-free, 15 free),
m full G-orbits.  Need: every column type covered exactly, 3f + s_short = (v-1)/10, s_short in the allowed set."""
import sys, os, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symprep import Sym, special_rows

def analyse(n, q, w, uc, ux, allowed_s, onerot=False):
    S = Sym(n, q, w, uc, ux, onerot)
    rows = special_rows(S, log=lambda *a: None)
    tvals = sorted(set(S.t))
    ty = Counter()
    for sup, (B, s, gb, kind) in rows.items():
        key = (s, gb) + tuple(sum(1 for c in sup if S.t[c] == t) for t in tvals)
        ty[key] += 1
    need = tuple(S.t.count(t) for t in tvals)
    types = sorted(ty)
    full = (1, 1) + tuple(15 if t == 1 else 0 for t in tvals)
    alltypes = types + [full]
    target = S.target
    sols = []
    bounds = [min(need[i] // max(1, ty_[2 + i]) if ty_[2 + i] else 99 for i in range(len(tvals))) for ty_ in alltypes]
    def rec(i, cnt, acc):
        if i == len(alltypes):
            if acc != need: return
            sshort = sum(c * S.m * ty_[1] // ty_[0] for c, ty_ in zip(cnt, alltypes) if ty_[1] == 3)
            ffull = sum(c * S.m * ty_[1] // ty_[0] for c, ty_ in zip(cnt, alltypes) if ty_[1] == 1)
            if sshort in allowed_s and 3 * ffull + sshort == target:
                sols.append(tuple(cnt))
            return
        ty_ = alltypes[i]
        for c in range(bounds[i] + 1):
            a2 = tuple(a + c * ty_[2 + j] for j, a in enumerate(acc))
            if any(x > y for x, y in zip(a2, need)): break
            rec(i + 1, cnt + [c], a2)
    rec(0, [], tuple(0 for _ in tvals))
    print(f'G=({n} x F{q}:C3) theta=({uc}c,{ux}x,a) m={S.m}: columns by t {dict(zip(tvals, need))}')
    for ty_ in types: print(f'    type (|Gamma_B|,|G_B|,' + ','.join(f'#t{t}' for t in tvals) + f') {ty_}: {ty[ty_]} rows')
    print(f'    feasible type counts (types above + full masters): {len(sols)}' + (f', e.g. {sols[:4]}' if sols else '  -> IMPOSSIBLE'))
    return S, rows, alltypes, sols

if __name__ == '__main__':
    n, q, w, uc, ux = map(int, sys.argv[1:6])
    allowed = tuple(map(int, sys.argv[6].split(',')))
    analyse(n, q, w, uc, ux, allowed, len(sys.argv) > 7 and sys.argv[7] == '1r')
