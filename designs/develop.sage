# develop.sage -- develop a difference family into the blocks of a BIBD and check it with SageMath.
#
#   sage develop.sage            all files df/<v>.txt except df/5146.txt (see check_5146.py)
#   sage develop.sage 201 676    selected orders
#
# develop(G, base_blocks, Q) is general: G is any group object with elements(), mul() and one (see
# groups.sage), base_blocks a list of lists of elements, and Q a subgroup (list of elements) for a
# 1-rotational design (the blocks {oo} u gQ are added) or None for a point-regular one.
# Output: bibd/<v>.txt (blocks as 6 point numbers 0..v-1, one block per line) and bibd/<v>_points.txt
# (point number -> element of G in the notation of the paper; the point v-1 is oo for 1-rotational designs).
import os, sys
HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
load(os.path.join(HERE, 'groups.sage'))

INFINITY = 'oo'


def develop(G, base_blocks, Q=None):
    blocks = set()
    for B in base_blocks:
        for g in G.elements():
            blocks.add(frozenset(G.mul(g, x) for x in B))
    if Q is not None:
        for g in G.elements():
            blocks.add(frozenset([INFINITY] + [G.mul(g, x) for x in Q]))
    return blocks


def main(orders):
    os.makedirs(os.path.join(HERE, 'bibd'), exist_ok=True)
    for v in orders:
        G, base, Q = load_df(os.path.join(HERE, 'df', '%d.txt' % v))
        blocks = develop(G, base, Q)
        idx = dict(G.index())
        if Q is not None:
            idx[INFINITY] = G.order()
        assert len(idx) == v
        rows = sorted(sorted(idx[x] for x in B) for B in blocks)
        D = IncidenceStructure(v, rows)
        ok = D.is_t_design(t=2, v=v, k=6, l=1)
        assert ok, v
        with open(os.path.join(HERE, 'bibd', '%d.txt' % v), 'w') as out:
            out.write('# S(2,6,%d): %d blocks on the points 0..%d\n' % (v, len(rows), v - 1))
            out.writelines(' '.join(str(p) for p in B) + '\n' for B in rows)
        with open(os.path.join(HERE, 'bibd', '%d_points.txt' % v), 'w') as out:
            names = {i: (G.fmt(g) if g != INFINITY else INFINITY) for g, i in idx.items()}
            out.writelines('%d %s\n' % (i, names[i]) for i in range(v))
        print('%4d  %5d blocks  S(2,6,%d) checked by SageMath (IncidenceStructure.is_t_design)' % (v, len(rows), v))
        sys.stdout.flush()


# df/5146.txt (Subsection 5.1, q = 343) is checked by check_5146.py instead (group R = F7 x F49, 882539 blocks)
orders = [int(a) for a in sys.argv[1:]] or sorted(int(f[:-4]) for f in os.listdir(os.path.join(HERE, 'df'))
                                                  if f.endswith('.txt') and f != '5146.txt')
main(orders)
