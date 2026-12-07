# odd_automorphisms.sage -- which automorphisms of odd prime order are excluded by Lemmas B.1 and B.2
# for the groups of the difference families of Section 4 (SageMath with GAP).
#
#   sage odd_automorphisms.sage            all 32 groups
#   sage odd_automorphisms.sage 621 891    selected orders
#
# For each odd prime p dividing |Aut(G)| and each class (under the stabilizer of N in Aut(G)) of
# automorphisms alpha of order p with alpha(N) = N:
#   p >= 5 (Lemma B.1): the fixed subgroup C must carry a (C, C cap N, 6, 1) difference family unless C <= N;
#     this is impossible if |C:C cap N| < 6, if |C| - |C cap N| is not divisible by 10, if C is abelian and
#     |C| - |C cap N| is not divisible by 30, if more short blocks are forced than nu(C) allows, or if
#     (|C|, |C cap N|) is (21,1), (81,1) (no S(2,6,21); Prop. 6.3) or (35,5), (65,5), (75,5), (95,5), (105,5)
#     (no 1-rotational S(2,6,v) for v = 36, 66, 76, 96 [BHR1]; Prop. 6.4).
#   p = 3 (Lemma B.2): every normal subgroup R of index 3 of G x| <alpha> without alpha carries an
#     (R, N', 6, 1) difference family; this is impossible if R is abelian or nu(R) < 2 s_min.
import os, sys
HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
load(os.path.join(HERE, '..', 'designs', 'groups.sage'))


def gap_group(G, Q):
    idx = G.index()
    n = G.order()
    def perm(g):
        return [idx[G.mul(g, x)] + 1 for x in G.elements()]
    import random
    rnd = random.Random(int(1))
    gens = []
    while True:
        gens.append(rnd.choice(G.elements()))
        P = libgap.Group([libgap.PermList(perm(g)) for g in gens])
        if P.Size() == n:
            break
    Np = libgap.Group([libgap.PermList(perm(g)) for g in (Q or [G.one])])
    return P, Np


def e3(H):
    return sum(int(c.Size()) for c in H.ConjugacyClasses() if int(c.Representative().Order()) == 3)


def nu(R):
    return (e3(R) - e3(R.Centre())) // 2


FIXED = libgap.eval('function(P, a) return Subgroup(P, Filtered(Elements(P), g -> Image(a, g) = g)); end')
ONSUB = libgap.eval('function(U, a) return Image(a, U); end')
MEMBER = libgap.eval('function(x, R) return x in R; end')


def smin(order, nsize):
    t = (order - nsize) // 10
    return [s for s in (1, 2, 3) if (t - s) % 3 == 0][0]


KNOWN_NONE = {(21, 1), (35, 5), (65, 5), (75, 5), (81, 1), (95, 5), (105, 5)}


def excluded_by_fixed(C, CN):
    c, cn = int(C.Size()), int(CN.Size())
    if c == cn:
        return False, 'fixed subgroup inside N'
    if c // cn < 6:
        return True, '|C:C^N| = %d < 6' % (c // cn)
    if (c - cn) % 10:
        return True, '|C| - |C^N| = %d not divisible by 10' % (c - cn)
    if C.IsAbelian() and (c - cn) % 30:
        return True, 'C abelian of order %d' % c
    if (c, cn) in KNOWN_NONE:
        return True, 'no system of order %d' % (c + (cn == 5))
    if (c - cn) % 30 and nu(C) < 2 * smin(c, cn):
        return True, 'nu(C) = %d too small' % nu(C)
    return False, 'C of order %d, C^N of order %d' % (c, cn)


def analyse(v):
    G, base, Q = load_df(os.path.join(HERE, '..', 'designs', 'df', '%d.txt' % v))
    P, Np = gap_group(G, Q)
    n, nN = int(P.Size()), int(Np.Size())
    A = P.AutomorphismGroup()
    AN = A.Stabilizer(Np, ONSUB)
    primes = [p for p in ZZ(A.Size()).prime_factors() if p % 2]
    out = []
    for p in primes:
        classes = [c.Representative() for c in AN.ConjugacyClasses() if int(c.Representative().Order()) == p]
        res = []
        for a in classes:
            if p >= 5:
                C = FIXED(P, a)
                ex, why = excluded_by_fixed(C, libgap.Intersection(C, Np))
            else:
                S = libgap.SemidirectProduct(libgap.Group([a]), P)
                e = S.Embedding(1)
                Rs = [R for R in S.NormalSubgroups() if int(S.Index(R)) == 3 and not bool(MEMBER(e.Image(a), R))]
                bad = [R for R in Rs if R.IsAbelian() or nu(R) < 2 * smin(n, nN)]
                ex = bool(bad)
                why = ('R abelian' if any(R.IsAbelian() for R in bad) else 'nu(R) < %d' % (2 * smin(n, nN))) if bad else \
                      'all %d subgroups R have nu(R) >= %d' % (len(Rs), 2 * smin(n, nN))
            res.append((ex, why))
        out.append((p, res))
    return n, out


orders = [int(a) for a in sys.argv[1:]] or sorted(int(f[:-4]) for f in os.listdir(os.path.join(HERE, '..', 'designs', 'df')) if f.endswith('.txt') and int(f[:-4]) not in (111, 5146))   # the 32 designs of Section 4
for v in orders:
    n, out = analyse(v)
    parts = []
    for p, res in out:
        k = sum(1 for ex, _ in res if ex)
        notes = sorted(set(why for ex, why in res if not ex))
        parts.append('p=%d: %d/%d classes excluded%s' % (p, k, len(res), (' (open: ' + '; '.join(notes) + ')') if notes else ''))
    print('%4d |G|=%3d  ' % (v, n) + ';  '.join(parts))
    sys.stdout.flush()
