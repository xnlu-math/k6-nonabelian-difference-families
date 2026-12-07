# expand.sage -- the base blocks of the difference families of the paper, computed from the lists
# printed in the paper (paper/<v>.txt), with a complete check of the difference family property.
#
#   sage expand.sage            all designs
#   sage expand.sage 201 676    selected orders
#
# Output: df/<v>.txt, all base blocks (one G-orbit representative per line) in the notation of the paper.
# Rules (as in the lemmas of the paper):
#   blocks                the listed blocks are the base blocks
#   blocks+pairs          listed full blocks and the short blocks S(x,y) = {(w^a x,a),(w^a y,a)} for the pairs
#   mu-rows               rows L0(u)+L0(v), L0(u)+L1(v), O(u)+O(v), mu^j S(x,y), S(x,y), plus the listed full blocks,
#                         with L_i(u) = {(w^j u,i)} and O(u) = {(u,0),(w^2 u,1),(w u,2)}
#   theta-orbits          the images of the listed blocks under the powers of theta, one per G-orbit
#                         compact-masters also allows orbit j T = <theta^j>T and short h g = <h>{1,g},
#                         and short-pairs for G=(F7 x F31):Z3 gives S(x,y).
#   blocks+theta-images   the blocks of [theta-images] and their images under theta, plus the other listed blocks
#   theta-mu-rows         theta^e mu^j (B_i) for the rows B_1..B_4, e in {0,1}, j in {0,1,2}, except (i,j) = omit;
#                         optionally B5 = B4 with one point replaced, and theta(B5); plus the listed blocks
#   blocks+tau-orbits     the listed blocks, the blocks of [tau2-images] and their images under tau^2, and the
#                         blocks tau^k(M) (k = 0..3) for the blocks M of [tau-orbits]
import os, sys, re
from collections import Counter
HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
load(os.path.join(HERE, 'groups.sage'))


def canonical(G, B):
    idx = G.index()
    return min(tuple(sorted(idx[G.mul(G.inv(x), y)] for y in B)) for x in B)


def theta_powers(G, f, B):
    out, C = [list(B)], [G.apply(f, x) for x in B]
    while set(C) != set(B):
        out.append(C)
        C = [G.apply(f, x) for x in C]
    return out


def S_block(G, x, y):
    w, q = G.w, G.q
    return [((w ** a * x) % q, Integer(a)) for a in range(3)] + [((w ** a * y) % q, Integer(a)) for a in range(3)]


def L_set(G, u, i):
    return [((G.w ** j * u) % G.q, Integer(i)) for j in range(3)]


def O_set(G, u):
    return [((G.w ** ((-a) % 3) * u) % G.q, Integer(a)) for a in range(3)]


def second_coordinates(G, line):
    """Elements of the second factor, represented with first coordinate zero."""
    if isinstance(G, HeisProduct):
        return [G.parse('(0;%s)' % word) for word in line.split()]
    return [G.parse('(0,' + p[1:]) for p in re.findall(r'\([^()]*\)', line)]


def projected_blocks(G, lines):
    D = (0, 1, 3, 4, 5, 9)
    out = []
    for line in lines:
        coordinates = second_coordinates(G, line)
        assert len(coordinates) == len(D)
        out.append([(d,) + h[1:] for d, h in zip(D, coordinates)])
    return out


def paired_blocks(G, lines):
    out = []
    for d, line in enumerate(lines, 1):
        T = second_coordinates(G, line)
        assert len(T) == 4 and 1 <= d <= 5
        out.append(T + [(d,) + G.one[1:], (11-d,) + G.one[1:]])
    return out


def base_blocks(G, head, sections):
    rule = head['rule'].split()
    automorphism = head.get('sigma', head.get('theta'))
    out = []
    sec = lambda name: [l for n, ls in sections if n == name for l in ls]
    if rule[0] == 'blocks':
        out = [read_block(G, l) for n, ls in sections for l in ls]
    elif rule[0] == 'blocks+pairs':
        out = [read_block(G, l) for l in sec('full')]
        out += [S_block(G, Integer(a), Integer(b)) for a, b in (l.split() for l in sec('pairs'))]
    elif rule[0] == 'mu-rows':
        for l in sec('rows'):
            lab, data = l.split(':')
            for p in data.split():
                u, v = [Integer(t) for t in p.split(',')]
                if lab == 'L0(u)+L0(v)':
                    out.append(L_set(G, u, 0) + L_set(G, v, 0))
                elif lab == 'L0(u)+L1(v)':
                    out.append(L_set(G, u, 0) + L_set(G, v, 1))
                elif lab == 'O(u)+O(v)':
                    out.append(O_set(G, u) + O_set(G, v))
                elif lab == 'mu^j S(x,y)':
                    out += [S_block(G, (G.w ** j * u) % G.q, (G.w ** j * v) % G.q) for j in range(3)]
                elif lab == 'S(x,y)':
                    out.append(S_block(G, u, v))
                else:
                    raise ValueError(lab)
        out += [read_block(G, l) for l in sec('full')]
    elif rule[0] == 'theta-orbits':
        masters = projected_blocks(G, sec('projection-masters')) + paired_blocks(G, sec('T-masters'))
        masters += [read_block(G, l) for l in sec('masters')]
        for l in sec('compact-masters'):
            B = read_block(G, l)
            if l.startswith('short '):
                h, g = B
                H = [G.one, h, G.mul(h, h)]
                assert len(set(H)) == 3 and G.mul(H[2], h) == G.one
                B = H + [G.mul(k, g) for k in H]
            elif l.startswith('orbit '):
                step = int(l.split()[1])
                C = set(B)
                while True:
                    for _ in range(step):
                        B = [G.apply(automorphism, x) for x in B]
                    if set(B) <= C:
                        break
                    C.update(B)
                B = list(C)
            else:
                assert l.startswith('block ')
            assert len(set(B)) == 6
            masters.append(B)
        for l in sec('short-pairs'):
            xy = [G.parse(p[:-1] + ',0)') for p in re.findall(r'\([^()]*\)', l)]
            assert len(xy) == 2
            masters.append([G.mul((0,0,a), x) for x in xy for a in range(3)])
        seen = set()
        for B in masters:
            for C in theta_powers(G, automorphism, B):
                key = canonical(G, C)
                if key not in seen:
                    seen.add(key)
                    out.append(C)
    elif rule[0] == 'blocks+theta-images':
        for l in sec('theta-images'):
            B = read_block(G, l)
            out += [B, [G.apply(automorphism, x) for x in B]]
        out += [read_block(G, l) for l in sec('blocks')]
    elif rule[0] == 'theta-mu-rows':
        opts = dict(t.split('=', 1) for t in rule[1:])
        oi, oj = [int(t) for t in opts['omit'].split(',')]
        rows = [read_block(G, l) for l in sec('rows')] + projected_blocks(G, sec('projection-rows'))
        th = lambda B: [G.apply(automorphism, x) for x in B]
        mu = lambda B: [G.apply(head['mu'], x) for x in B]
        for i, B in enumerate(rows, 1):
            C = B
            for j in range(3):
                if (i, j) != (oi, oj):
                    out += [C, th(C)]
                C = mu(C)
        if 'B5' in opts:
            m = re.fullmatch(r'B(\d):(\(.*?\))->(\(.*?\))', opts['B5'])
            B4 = rows[int(m.group(1)) - 1]
            old, new = G.parse(m.group(2)), G.parse(m.group(3))
            B5 = [new if x == old else x for x in B4]
            out += [B5, th(B5)]
        out += paired_blocks(G, sec('T-blocks'))
        out += [read_block(G, l) for l in sec('blocks')]
    elif rule[0] == 'blocks+tau-orbits':
        tau = lambda B: [G.apply(head.get('theta', head.get('tau')), x) for x in B]
        out = [read_block(G, l) for l in sec('blocks')]
        for l in sec('tau2-images'):
            B = read_block(G, l)
            out += [B, tau(tau(B))]
        for l in sec('tau-orbits'):
            B = read_block(G, l)
            for k in range(4):
                out.append(B)
                B = tau(B)
    else:
        raise ValueError(rule)
    return out


def check_df(G, blocks, Q):
    """every element of G outside N occurs exactly once in the partial differences, none of N"""
    N = set(Q) if Q else {G.one}
    count, f, s = Counter(), 0, 0
    for B in blocks:
        Bs = set(B)
        assert len(Bs) == 6
        x0 = B[0]
        stab = sum(1 for y in B if set(G.mul(G.mul(y, G.inv(x0)), z) for z in B) == Bs)
        diffs = Counter(G.mul(G.inv(x), y) for x in B for y in B if x != y)
        assert all(c % stab == 0 for c in diffs.values())
        for g, c in diffs.items():
            count[g] += c // stab
        f, s = (f + 1, s) if stab == 1 else (f, s + 1)
    for g in G.elements():
        assert count[g] == (0 if g in N else 1), (G.fmt(g), count[g])
    return f, s


def main(orders):
    os.makedirs(os.path.join(HERE, 'df'), exist_ok=True)
    for v in orders:
        path = os.path.join(HERE, 'paper', '%d.txt' % v)
        head, sections = read_data(path)
        G = make_group(head['group'])
        Q = None
        if 'hole' in head:
            q = G.parse(head['hole'])
            Q, g = [G.one], q
            while g != G.one:
                Q.append(g)
                g = G.mul(g, q)
        blocks = base_blocks(G, head, sections)
        f, s = check_df(G, blocks, Q)
        lines = [l.rstrip('\n') for l in open(path) if l.split(' ')[0] in ('order', 'type', 'group', 'hole', '#')]
        lines[0] = '# %s S(2,6,%d): all base blocks of the (G,N,6,1) difference family, f = %d full, s = %d short' % (head['type'], v, f, s)
        lines.append('[base blocks]')
        lines += [' '.join(G.fmt(x) for x in B) for B in blocks]
        open(os.path.join(HERE, 'df', '%d.txt' % v), 'w').write('\n'.join(lines) + '\n')
        print('%4d  |G| = %3d  f = %2d  s = %2d  difference family checked' % (v, G.order(), f, s))
        sys.stdout.flush()


orders = [int(a) for a in sys.argv[1:]] or sorted(int(f[:-4]) for f in os.listdir(os.path.join(HERE, 'paper')) if f.endswith('.txt'))
main(orders)
