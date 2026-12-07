"""Symmetric (Gamma = G x| <theta>) analysis for point-regular S(2,6,v) over G = C_n x (F_q x| C3), and (onerot=True)
for 1-rotational S(2,6,v) over K = C_n x (F_q x| C3) + oo, 5 | n, with Q = the order-5 subgroup of C_n x 0 (a (K,Q,6,1) difference family; the classes
inside Q are no columns, the blocks {oo} u gQ are added at the end), stdlib only.

Group: (c,x,a)(d,y,b) = (c+d, x + w^a y, a+b), c in Z_n, x in F_q, a in Z_3; id = 3q*c + q*a + x.
theta(c,x,a) = (uc*c, ux*x, a) (an automorphism for any units uc, ux); m = order of theta.
Gamma acts on the points G by p -> g * theta^j(p).  Pair orbits of Gamma = theta-orbits on inverse classes
{d, d^-1}; such an orbit of length l has pair stabilizer t = m/l.  A block B with |Gamma_B| = s covers every pair
orbit it meets exactly once iff it contains exactly s/t pairs of it (admissible).  Columns: the pair orbits; rows:
admissible blocks, one per distinct column support.

Special blocks (s > 1): Gamma_B contains an element of order 3 (in G, since m is a power of 2) or an involution (all
conjugate to theta^(m/2) since the Sylow 2-subgroup is cyclic); elements of order 4 are conjugate to theta or
theta^-1 (|G| odd).  So it suffices to enumerate blocks invariant under one order-3 subgroup K of each G-conjugacy
class (if KB = B then gKg^-1 fixes gB, a block with the same column support), under theta (m = 4) and under
theta^(m/2) (pruned for s = 2, the only stabilizer containing neither an order-3 element nor theta), and to compute
the actual stabilizer of each.  For n prime to 3 every order-3 subgroup is conjugate to H = {(0,0,a)}; for 3 | n
there are more classes (<(n/3,0,1)>, <(2n/3,0,1)>, the central <(n/3,0,0)>); they are found from the table
(sym711, 2026-11-09; sym741 and sym1r had n prime to 3).
"""
import itertools, sys
from collections import Counter


# matrices (a, b, c, d) = [[a, b], [c, d]] over F3 for the Heisenberg mode (ux = index)
MATS = {1: (1, 0, 0, 1), 2: (2, 0, 0, 2), 3: (1, 0, 0, 2), 4: (0, 2, 1, 0)}   # I, -I, diag(1,-1), J (order 4)


class Sym:
    def __init__(self, n, q, w, uc, ux, onerot=False):
        """q > 0: G = C_n x (F_q x| C3) as before.  q = 0 (sym621_861, 2026-11-10): G = C_n x Heis27 in symplectic
        coordinates (c,x,y,z), law (c+d, x+u, y+v, z+t+2(xv-yu)) mod (n,3,3,3), id = 27c + 9z + 3y + x;
        theta = (uc*c, M(x,y), det(M) z) with M = MATS[ux] (an automorphism for every M in GL(2,3))."""
        self.n, self.q, self.w = n, q, w
        self.onerot = onerot
        generic = q == -1
        if generic:
            # sym_rest (2026-11-11): any group and automorphism, written by gen.g:  n = |G|, ux = 100*i + qidx for
            # SmallGroup(n,i) and its qidx-th class of subgroups Q of order 5 (qidx = 0: point-regular), uc = index of
            # theta.  Files gen/g_<n>_<i>.txt (n, then the table x*y, identity = 0) and
            # gen/a_<n>_<i>_<qidx>_<uc>.txt (line 1: ids of Q, line 2: theta as a permutation).
            import os
            here = os.path.dirname(os.path.abspath(__file__))
            gi, qidx = divmod(ux, 100)
            with open(os.path.join(here, 'gen', f'g_{n}_{gi}.txt')) as f:
                self.N = N = int(f.readline())
                Tg = [list(map(int, f.readline().split())) for _ in range(N)]
            with open(os.path.join(here, 'gen', f'a_{n}_{gi}_{qidx}_{uc}.txt')) as f:
                self.Q = sorted(map(int, f.readline().split()))
                thg = list(map(int, f.readline().split()))
            assert N == n and self.Q[0] == 0 and len(self.Q) == (5 if onerot else 1)
            self.target = (N - len(self.Q)) // 10
            self.el = list(range(N))
            self.id = lambda g: g
            self.el_of = lambda e: e
            mul = lambda g, h: Tg[g][h]
            thf = lambda g: thg[g]
        elif q == 0:
            assert not onerot
            self.N = N = 27 * n
            self.Q = [0]
            self.target = (N - 1) // 10
            self.el = [(c, x, y, z) for c in range(n) for z in range(3) for y in range(3) for x in range(3)]
            self.id = lambda g: 27 * g[0] + 9 * g[3] + 3 * g[2] + g[1]
            self.el_of = lambda e: (e // 27, e % 3, (e // 3) % 3, (e // 9) % 3)
            mul = lambda g, h: ((g[0] + h[0]) % n, (g[1] + h[1]) % 3, (g[2] + h[2]) % 3,
                                (g[3] + h[3] + 2 * (g[1] * h[2] - g[2] * h[1])) % 3)
            a, b, c_, d = MATS[ux]
            det = (a * d - b * c_) % 3
            thf = lambda g: ((uc * g[0]) % n, (a * g[1] + b * g[2]) % 3, (c_ * g[1] + d * g[2]) % 3, (det * g[3]) % 3)
        else:
            assert pow(w, 3, q) == 1 and w != 1
            self.N = N = 3 * q * n
            if onerot:
                assert n % 5 == 0 and q % 5 and N % 2
            # 1R hole Q = the order-5 subgroup of C_n (central, so theta-invariant); sym856: n = 15 (was n = 5 only)
            self.Q = [3 * q * c for c in range(0, n, n // 5)] if onerot else [0]     # ids of (c,0,0), c in (n/5)Z
            self.target = (N - len(self.Q)) // 10                        # 3f + s
            self.el = [(c, x, a) for c in range(n) for a in range(3) for x in range(q)]
            self.id = lambda g: 3 * q * g[0] + q * g[2] + g[1]
            self.el_of = lambda e: (e // (3 * q), e % q, (e % (3 * q)) // q)
            W = [1, w, w * w % q]
            mul = lambda g, h: ((g[0] + h[0]) % n, (g[1] + W[g[2]] * h[1]) % q, (g[2] + h[2]) % 3)
            thf = lambda g: ((uc * g[0]) % n, (ux * g[1]) % q, g[2])
        self.T = T = [[0] * N for _ in range(N)]
        for g in self.el:
            ig = self.id(g)
            for h in self.el:
                T[ig][self.id(h)] = self.id(mul(g, h))
        self.inv = inv = [0] * N
        for g in range(N):
            inv[g] = T[g].index(0)
        th = [0] * N
        for g in self.el:
            th[self.id(g)] = self.id(thf(g))
        for g in range(N):              # automorphism check
            for h in range(0, N, 7):
                assert th[T[g][h]] == T[th[g]][th[h]]
        self.thp = [list(range(N))]
        while True:
            nxt = [th[p] for p in self.thp[-1]]
            if nxt == list(range(N)):
                break
            self.thp.append(nxt)
        self.m = m = len(self.thp)
        # inverse classes and columns
        self.cls = cls = [-1] * N
        k = 0
        for g in range(1, N):
            if cls[g] < 0:
                cls[g] = cls[inv[g]] = k
                k += 1
        self.ncls = k
        rep = [None] * k
        for g in range(1, N):
            if rep[cls[g]] is None:
                rep[cls[g]] = g
        self.col = col = [-1] * k
        self.t = []
        nc = 0
        Qset = set(self.Q)
        for c in range(k):
            if col[c] >= 0:
                continue
            if rep[c] in Qset:          # difference inside Q: no column (1-rotational)
                col[c] = -2
                continue
            orb, g = set(), rep[c]
            for j in range(m):
                orb.add(cls[self.thp[j][g]])
            for cc in orb:
                col[cc] = nc
            self.t.append(m // len(orb))
            nc += 1
        for c in range(k):
            if col[c] == -2:
                col[c] = -1
        self.ncol = nc
        self.pcol = lambda p, r: col[cls[T[inv[p]][r]]]

    def stab(self, B):
        """Gamma_B as a list of (g, j); g*theta^j maps B onto itself"""
        Bs, b0, out = set(B), B[0], []
        for j in range(self.m):
            tb0 = self.thp[j][b0]
            itb0 = self.inv[tb0]
            for b in B:
                g = self.T[b][itb0]
                if all(self.T[g][self.thp[j][p]] in Bs for p in B):
                    out.append((g, j))
        return out

    def row(self, B):
        """(support, s, |G_B|) if B is admissible, else None"""
        st = self.stab(B)
        s = len(st)
        cnt = Counter(self.pcol(p, r) for p, r in itertools.combinations(B, 2))
        if -1 in cnt:
            return None
        for c, mlt in cnt.items():
            if mlt * self.t[c] != s:
                return None
        return frozenset(cnt), s, sum(1 for g, j in st if j == 0)


SKIP_SIX = False     # fast3.py: skip the blocks of six alpha-fixed points


def order3_classes(S):
    """one order-3 subgroup [0, k, k^2] of G from each G-conjugacy class (the one with the least generator)"""
    T, inv = S.T, S.inv
    subs = sorted({frozenset((0, g, T[g][g])) for g in range(1, S.N) if T[T[g][g]][g] == 0},
                  key=lambda K: sorted(K)[1])
    seen, reps = set(), []
    for K in subs:
        if K in seen:
            continue
        reps.append(sorted(K))
        for g in range(S.N):
            seen.add(frozenset(T[T[g][k]][inv[g]] for k in K))
    return reps


def order3_gamma(S):
    """sym_rest 2026-11-11 (theta of order 3 or 6): one generator (g, j) of each Gamma-conjugacy class of subgroups of
    order 3 of Gamma that are not inside G (j != 0); the element acts by p -> g * theta^j(p).
    (h,i)(g,j)(h,i)^-1 = (h * theta^i(g) * theta^j(h)^-1, j)."""
    T, inv, m, thp, N = S.T, S.inv, S.m, S.thp, S.N
    if m % 3:
        return []
    J = (m // 3, 2 * m // 3)
    elems = [(g, j) for j in J for g in range(N) if T[T[g][thp[j][g]]][thp[(2 * j) % m][g]] == 0]
    parent = {e: e for e in elems}
    def find(e):
        while parent[e] != e:
            parent[e] = parent[parent[e]]
            e = parent[e]
        return e
    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[max(a, b)] = min(a, b)
    for (g, j) in elems:
        union((g, j), (T[g][thp[j][g]], (2 * j) % m))            # the square: same subgroup
        union((g, j), (thp[1][g], j))                            # conjugation by theta
        for h in range(N):                                       # conjugation by h
            union((g, j), (T[T[h][g]][inv[thp[j][h]]], j))
    return sorted({find(e) for e in elems})


def special_rows(S, log=print):
    rows = {}

    def add(B, kind):
        r = S.row(list(B))
        if r is not None:
            sup, s, gb = r
            if sup not in rows:
                rows[sup] = (tuple(B), s, gb, kind)

    N, T, q = S.N, S.T, S.q
    # (a) K-invariant for one order-3 subgroup K per G-conjugacy class: unions of two orbits K*g
    for K in order3_classes(S):
        seen, orbs = set(), []
        for g in range(N):
            if g not in seen:
                o = tuple(sorted({T[h][g] for h in K}))
                seen.update(o)
                orbs.append(o)
        for o1, o2 in itertools.combinations(orbs, 2):
            add(o1 + o2, 'K' + str([S.el_of(k) for k in K if k][0]))
        log(f'  after K = <{S.el_of(K[1])}>-invariant: {len(rows)} rows')
    # (a') order-3 subgroups of Gamma outside G (m divisible by 3): unions of orbits of gamma = (g, j)
    for (g0, j0) in order3_gamma(S):
        gam = [T[g0][S.thp[j0][p]] for p in range(N)]
        fixed = [p for p in range(N) if gam[p] == p]
        seen, cyc = set(fixed), []
        for p in range(N):
            if p not in seen:
                o = (p, gam[p], gam[gam[p]])
                seen.update(o)
                cyc.append(tuple(sorted(o)))
        for o1, o2 in itertools.combinations(cyc, 2):
            add(o1 + o2, f'G3({g0},{j0})')
        if fixed:
            # gamma has a fixed point, so its class contains alpha = theta^j0 (g0 = identity for the least
            # representative); Fix = C_G(alpha) =: C is a subgroup, and left translations by C commute with alpha:
            # a block with a fixed point is translated to contain the identity.
            assert g0 == 0 and 0 in fixed, (g0, j0)
            C = [p for p in fixed if p != 0]
            for a_, b_ in itertools.combinations(C, 2):
                if S.pcol(0, a_) < 0 or S.pcol(0, b_) < 0 or S.pcol(a_, b_) < 0:
                    continue
                for o in cyc:
                    add((0, a_, b_) + o, f'G3fix3({j0})')
            log(f'  alpha = theta^{j0}: {len(fixed)} fixed points, {len(cyc)} cycles; after 3 fixed + cycle: {len(rows)} rows')
            if len(C) > 130 or SKIP_SIX:
                log('  WARNING: blocks of six alpha-fixed points NOT enumerated (too many fixed points, or SKIP_SIX): screen incomplete')
            else:
                tt_ = S.t
                for smax in (3, 6, 9, 12, 18):
                    def dfs6(i, cur, cnt):
                        if len(cur) == 6:
                            add(tuple(cur), f'G3fix6({j0})'); return
                        for k in range(i, len(C)):
                            p = C[k]
                            ok, new = True, []
                            for r in cur:
                                c = S.pcol(r, p)
                                if c < 0 or (cnt.get(c, 0) + 1) * tt_[c] > smax:
                                    ok = False; break
                                cnt[c] = cnt.get(c, 0) + 1; new.append(c)
                            if ok:
                                dfs6(k + 1, cur + [p], cnt)
                            for c in new:
                                cnt[c] -= 1
                    dfs6(0, [0], {})
                log(f'  after six alpha-fixed points: {len(rows)} rows')
        log(f'  after gamma = ({S.el_of(g0)}, theta^{j0})-invariant: {len(rows)} rows')
    # (b) theta-invariant (m = 4): unions of theta-orbits
    def orbits_of(perm_list):
        seen, out = set(), []
        for g in range(N):
            if g not in seen:
                o = tuple(sorted({p[g] for p in perm_list}))
                seen.update(o)
                out.append(o)
        return out
    if S.m == 4:
        # only |Gamma_B| = 4 is needed here (a stabilizer of order 12 contains an order-3 element: found in (a)),
        # so every column meets B in at most 4/t pairs; a block with a theta-fixed point is translated (by that
        # point's inverse, which commutes with theta) to contain the identity.
        torbs = [o for o in orbits_of(S.thp) if len(o) <= 6]
        tfix = {o[0] for o in torbs if len(o) == 1}
        def ok4(cur, new):
            cnt = Counter()
            for p, r in itertools.combinations(cur + new, 2):
                c = S.pcol(p, r)
                if c < 0:
                    return False
                cnt[c] += 1
                if cnt[c] * S.t[c] > 4:
                    return False
            return True
        def dfs(i, cur, pool, allow_fixed):
            if len(cur) == 6:
                add(cur, 'theta'); return
            for k in range(i, len(pool)):
                o = pool[k]
                if not allow_fixed and len(o) == 1:
                    continue
                if len(cur) + len(o) <= 6 and ok4(cur, list(o)):
                    dfs(k + 1, cur + list(o), pool, allow_fixed)
        if 0 in tfix:
            dfs(0, [0], [o for o in torbs if o != (0,)], True)
        dfs(0, [], [o for o in torbs if len(o) > 1], False)
        log(f'  after theta-invariant: {len(rows)} rows')
    # (c) sigma = theta^(m/2)-invariant with s = 2: sigma-orbits (size 1, 2); pruned
    sig = S.thp[S.m // 2]
    sorbs = orbits_of([list(range(N)), sig])
    fixed = [o for o in sorbs if len(o) == 1]
    two = [o for o in sorbs if len(o) == 2]
    tt = S.t
    def ok_partial(cur, new):
        """s = 2: t=4 (and t > 2) forbidden; t = 2 at most once; t = 1 at most twice"""
        cnt = Counter()
        pts = cur + new
        for p, r in itertools.combinations(pts, 2):
            c = S.pcol(p, r)
            if c < 0 or tt[c] > 2:
                return False
            cnt[c] += 1
            if cnt[c] * tt[c] > 2:
                return False
        return True
    # canonical: contains the identity (a sigma-fixed point) or contains the sigma-orbit of some (0,y,0)
    ident = 0
    nodes = 0
    def dfs2(i, cur, pool):
        nonlocal nodes
        nodes += 1
        if len(cur) == 6:
            add(cur, 'sigma'); return
        for k in range(i, len(pool)):
            o = pool[k]
            if len(cur) + len(o) <= 6 and ok_partial(cur, list(o)):
                dfs2(k + 1, cur + list(o), pool)
    if sig[ident] == ident:
        pool = [o for o in fixed if o[0] != ident] + two
        dfs2(0, [ident], pool)
    log(f'  after sigma-invariant through the identity: {len(rows)} rows ({nodes} nodes)')
    # no sigma-fixed point: translate by C = Fix(sigma) (left translations by C commute with sigma) so that the block
    # contains the sigma-orbit of the least element of some coset C*b.  (Until 2026-11-09 only the orbits with
    # c = 0 = a were used, which is complete only when sigma fixes the C_n-coordinate.)
    C = [p for p in range(N) if sig[p] == p]
    rep_of = {}
    for b in range(N):
        if b not in rep_of:
            cos = {T[f][b] for f in C}
            r0 = min(cos)
            for e in cos:
                rep_of[e] = r0
    starts = [o for o in two if rep_of[o[0]] in o]
    log(f'  sigma: |Fix| = {len(C)}, {len(starts)} start orbits')
    for o in starts:
        dfs2(0, list(o), [x for x in two if x != o])
    log(f'  after sigma-invariant without fixed points: {len(rows)} rows ({nodes} nodes)')
    return rows


def summary(S, rows):
    tc = Counter(S.t)
    print(f'v={S.N} m={S.m}: {S.ncls} classes, {S.ncol} columns by t: {dict(sorted(tc.items()))}')
    kinds = Counter((s, gb) for (_, s, gb, _) in rows.values())
    print('  special rows by (|Gamma_B|, |G_B|):', dict(sorted(kinds.items())))
    hit = Counter()
    for sup in rows:
        for c in sup:
            if S.t[c] > 1:
                hit[c] += 1
    nonfree = [c for c in range(S.ncol) if S.t[c] > 1]
    print(f'  non-free columns {len(nonfree)}; rows per non-free column: min {min((hit[c] for c in nonfree), default=0)}'
          f', zero for {sum(1 for c in nonfree if hit[c] == 0)}')


if __name__ == '__main__':
    n, q, w, uc, ux = map(int, sys.argv[1:6])
    S = Sym(n, q, w, uc, ux, onerot=len(sys.argv) > 6 and sys.argv[6] == '1r')
    rows = special_rows(S)
    summary(S, rows)
