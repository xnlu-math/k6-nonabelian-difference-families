"""Check the 1-rotational S(2,6,5146) over Z5 x (F343 : Z3) of Subsection 5.1 (q = 343).

Python 3, standard library only.  Run from this folder:  python3 check_5146.py

1. Builds the (Gbar, Lbar, 6, 1) difference family of Example A.34 from its five printed representatives
   (Gbar = Z5 x (F49 : Z3), F49 = F7(i), i^2 = -1, w = 2, Lbar = Z5 x (F7 : Z3)) and checks that every element
   of Gbar \\ Lbar occurs exactly once as a partial difference.
2. Applies Lemma 5.3 (R = F7, R' = F49, difference matrix (r u) with r = 0, ..., 5; for short blocks
   s_u = s + (u,0) and g_u = g - (w u,0), with -w = 5) to this difference family and to the
   difference family of Example A.23 (df/736.txt), and checks that the result is the list of base blocks in df/5146.txt.
3. Checks that every element of G \\ Q occurs exactly once as a partial difference of df/5146.txt, where
   G = Z5 x (V : Z3) and Q = Z5 x {(0,0)}.
4. Develops df/5146.txt and checks that every pair of the 5146 points lies in exactly one block.

Elements of G are (c, x, a) with x = (x1, x2, x3) in F7^3 standing for (x1, x2 + x3 i) in V = F7 x F49; in
df/5146.txt, x is written as the three digits x1x2x3.  The product is
(c,x,a)(d,y,b) = (c + d, x + 2^a y, a + b).  By Proposition 5.4, G is isomorphic to Z5 x (F343 : Z3).
"""
import itertools
import re
import sys

P = 7
W = 2


def mul(g, h):
    c, x, a = g
    d, y, b = h
    m = pow(W, a, P)
    return ((c + d) % 5, tuple((u + m * v) % P for u, v in zip(x, y)), (a + b) % 3)


def inv(g):
    c, x, a = g
    m = (-pow(W, (-a) % 3, P)) % P
    return ((-c) % 5, tuple(m * u % P for u in x), (-a) % 3)


def identity(dim):
    return (0, (0,) * dim, 0)


def stabilizer_size(block):
    s = set(block)
    return sum(1 for b in block if {mul(mul(b, inv(block[0])), y) for y in block} == s)


def partial_differences(blocks):
    """element -> number of occurrences, each block weighted by 1/|stabilizer| (exact: counts times 3)"""
    cnt = {}
    for B in blocks:
        st = stabilizer_size(B)
        assert st in (1, 3), st
        for p in B:
            for q in B:
                if p != q:
                    d = mul(inv(p), q)
                    cnt[d] = cnt.get(d, 0) + 3 // st
    return cnt


def check_df(blocks, elements, in_n):
    cnt = partial_differences(blocks)
    ok = all(cnt.get(g, 0) == (0 if in_n(g) else 3) for g in elements) and all(g in cnt or in_n(g) for g in elements)
    return ok and len(cnt) == sum(1 for g in elements if not in_n(g))


# ---------------------------------------------------------------- 1. the difference family of Example A.34
FULL = ['(0,0,0),(2,3+3i,2),(3,1+2i,0),(2,4+4i,1),(1,4+i,1),(0,4+5i,0)',
        '(0,0,0),(2,i,2),(0,2+2i,1),(4,3+3i,2),(2,3+5i,2),(3,5+4i,2)',
        '(0,0,0),(4,i,1),(0,1+2i,0),(1,2+3i,0),(1,3+5i,2),(3,6+4i,0)']
SHORT = [('(0,i,1)', '(1,3+4i,1)', False),      # <h>{e,g}: h, g, and whether the representative carries [sigma]
         ('(0,1+3i,1)', '(0,i,0)', True)]


def f49(s):
    """'3+4i' -> (3,4), 'i' -> (0,1), '5' -> (5,0)"""
    re_, im = 0, 0
    for t in s.replace('-', '+-').split('+'):
        if not t:
            continue
        if t.endswith('i'):
            t = t[:-1]
            im += 1 if t == '' else (-1 if t == '-' else int(t))
        else:
            re_ += int(t)
    return (re_ % P, im % P)


def elt(s):
    c, x, a = s.strip('()').split(',')
    return (int(c) % 5, f49(x), int(a) % 3)


def mu(B):
    return [(c, tuple(W * u % P for u in x), a) for c, x, a in B]


def sigma(B):
    return [(c, (x[0], (-x[1]) % P), a) for c, x, a in B]


def short_block(h, g):
    S = [identity(2), h, mul(h, h)]
    return S + [mul(t, g) for t in S]


reps = []        # (block, is_short, sigma_fixed), in the order used for df/5146.txt
for h, g, fixed in SHORT:
    reps.append((short_block(elt(h), elt(g)), True, fixed))
for line in FULL:
    reps.append(([elt(t) for t in re.findall(r'\([^()]*\)', line)], False, False))
Tbar = []        # (block, is_short)
for B, is_short, fixed in reps:
    for X in ([B] if fixed else [B, sigma(B)]):
        for k in range(3):
            Y = X
            for _ in range(k):
                Y = mu(Y)
            Tbar.append((Y, is_short))
Gbar = [(c, (u, v), a) for c in range(5) for u in range(P) for v in range(P) for a in range(3)]
nf = sum(1 for _, s in Tbar if not s)
ok1 = check_df([B for B, _ in Tbar], Gbar, lambda g: g[1][1] == 0)
# sigma-invariance of the development: sigma maps the G-orbit of the [sigma] representative to itself
Bf = reps[1][0]
orbit = {frozenset(mul(g, b) for b in Bf) for g in Gbar}
ok1s = frozenset(sigma(Bf)) in orbit
print(f'1. Example A.34: {len(Tbar)} base blocks ({nf} full, {len(Tbar) - nf} short); '
      f'(Gbar,Lbar,6,1) difference family: {ok1}; [sigma] representative fixed by sigma: {ok1s}')

# ---------------------------------------------------------------- 2. Lemma 5.3
def parse_df(path):
    blocks, on = [], False
    for line in open(path):
        line = line.split('#')[0].strip()
        if line == '[base blocks]':
            on = True
            continue
        if on and line.startswith('('):
            blocks.append(re.findall(r'\([^()]*\)', line))
    return blocks


def from736(s):
    c, x, a = s.strip('()').split(',')
    re_, im = f49(x)
    return (int(c) % 5, (re_, im, 0), int(a) % 3)       # alpha + beta i -> (alpha, beta, 0), in L = {x3 = 0}


def from5146(s):
    c, x, a = s.strip('()').split(',')
    return (int(c) % 5, tuple(int(d) for d in x), int(a) % 3)


LAM = (-W) % P                    # g_u = g - (w u, 0), as in the proof of Lemma 5.3
lifted = [[from736(t) for t in B] for B in parse_df('df/736.txt')]
for B, is_short in Tbar:
    E = [(c, (0, x[0], x[1]), a) for c, x, a in B]          # lift: first coordinate of V = F7 x F49 set to 0
    if is_short:
        s, g = E[1], E[3]
        assert s[0] == 0 and s[2] == 1 and E[0] == identity(3) and E[2] == mul(s, s)
        for u in range(P):
            su = (0, ((s[1][0] + u) % P, s[1][1], s[1][2]), 1)
            gu = (g[0], ((g[1][0] + LAM * u) % P, g[1][1], g[1][2]), g[2])
            S = [identity(3), su, mul(su, su)]
            lifted.append(S + [mul(t, gu) for t in S])
    else:
        for u in range(P):
            lifted.append([mul((0, (r * u % P, 0, 0), 0), p) for r, p in enumerate(E)])
if '--write' in sys.argv:                            # regenerate the base blocks of df/5146.txt
    head = open('df/5146.txt').read().split('[base blocks]')[0]
    fmt = lambda g: f"({g[0]},{''.join(map(str, g[1]))},{g[2]})"
    with open('df/5146.txt', 'w') as fh:
        fh.write(head + '[base blocks]\n' + ''.join(' '.join(fmt(g) for g in B) + '\n' for B in lifted))
df = [[from5146(t) for t in B] for B in parse_df('df/5146.txt')]
ok2 = lifted == df
print(f'2. Lemma 5.3 applied to Example A.34 and df/736.txt reproduces df/5146.txt ({len(df)} base blocks): {ok2}')

# ---------------------------------------------------------------- 3. the difference family over G
G = [(c, x, a) for c in range(5) for x in itertools.product(range(P), repeat=3) for a in range(3)]
nfull = sum(1 for B in df if stabilizer_size(B) == 1)
ok3 = check_df(df, G, lambda g: g[1] == (0, 0, 0) and g[2] == 0)
print(f'3. df/5146.txt: {nfull} full and {len(df) - nfull} short base blocks; (G,Q,6,1) difference family: {ok3}')

# ---------------------------------------------------------------- 4. the Steiner system
idx = {g: n for n, g in enumerate(G)}
v = len(G) + 1
INF = v - 1
seen = bytearray(v * v)
nblocks = 0
dup = False
for B in df:
    st = [h for h in G if {mul(h, b) for b in B} == set(B)] if stabilizer_size(B) > 1 else [identity(3)]
    for g in G:
        n = idx[g]
        if min(idx[mul(g, h)] for h in st) != n:
            continue                                  # one translate per left coset g*stabilizer
        pts = sorted(idx[mul(g, b)] for b in B)
        nblocks += 1
        for p, q in itertools.combinations(pts, 2):
            if seen[p * v + q]:
                dup = True
            seen[p * v + q] = 1
cosets = {frozenset(idx[mul(g, (c, (0, 0, 0), 0))] for c in range(5)) for g in G}
for C in cosets:
    pts = sorted(C) + [INF]
    nblocks += 1
    for p, q in itertools.combinations(pts, 2):
        if seen[p * v + q]:
            dup = True
        seen[p * v + q] = 1
ok4 = not dup and sum(seen) == v * (v - 1) // 2 and nblocks == v * (v - 1) // 30
print(f'4. S(2,6,{v}): {nblocks} blocks, every pair exactly once: {ok4}')
sys.exit(0 if ok1 and ok1s and ok2 and ok3 and ok4 else 1)
