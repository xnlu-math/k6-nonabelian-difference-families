# Full automorphism groups of the developed Steiner systems (SageMath).
# Usage: sage full_automorphisms.sage [v ...] [--backend traces|sage]
#        sage full_automorphisms.sage --order-file full_automorphisms_orders.txt
# The default backend is the exact Traces computation in full_automorphisms.py.
# The Sage backend computes the same order using Graph.automorphism_group().
# In both cases Sage verifies that the explicitly generated group preserves
# every block, then compares its order with the order of the full group.
from pathlib import Path
import argparse
import sys

HERE = Path(sys.argv[0]).resolve().parent
DESIGNS = HERE.parent / 'designs'
sys.path.insert(0, str(HERE))
from full_automorphisms import traces_order
load(str(DESIGNS / 'groups.sage'))


def generating_elements(G):
    generators = []
    reached = {G.one}
    while len(reached) < G.order():
        generators.append(next(g for g in G.elements() if g not in reached))
        reached = {G.one}
        queue = [G.one]
        for x in queue:
            for g in generators:
                y = G.mul(x, g)
                if y not in reached:
                    reached.add(y)
                    queue.append(y)
    return generators


def candidate_group(v, G, head, blocks):
    regular = head['type'] == 'point-regular'
    index = G.index()
    points = sorted(G.elements(), key=index.__getitem__)
    assert len(points) == (v if regular else v - 1)
    labels = (DESIGNS / 'bibd' / f'{v}_points.txt').read_text().splitlines()
    assert labels[:len(points)] == [f'{i} {G.fmt(g)}' for i, g in enumerate(points)]
    if not regular:
        assert labels[-1] == f'{v-1} oo'
    maps = [[int(index[G.mul(g,x)]) for x in points] for g in generating_elements(G)]
    if not regular:
        for p in maps:
            p.append(v-1)
    theta_order = 1
    if head['rule'].split()[0] in ('theta-orbits', 'theta-mu-rows'):
        p = [int(index[G.apply(head.get('sigma', head.get('theta')),x)]) for x in points]
        if not regular:
            p.append(v-1)
        theta_order = Permutation([x+1 for x in p]).order()
        maps.append(p)
    block_set = set(blocks)
    for p in maps:
        assert sorted(p) == list(range(v))
        assert all(tuple(sorted(p[x] for x in B)) in block_set for B in blocks)
    A = PermutationGroup([Permutation([x+1 for x in p]) for p in maps], domain=list(range(1,v+1)))
    assert A.order() == G.order() * theta_order
    return A, theta_order


def sage_order(v, blocks, regular):
    n = v + len(blocks)
    graph = Graph(sparse=True)
    graph.add_vertices(range(n))
    graph.add_edges((x, v+i) for i,B in enumerate(blocks) for x in B)
    partition = [[0], list(range(1,v)), list(range(v,n))] if regular else [list(range(v)), list(range(v,n))]
    order = graph.automorphism_group(partition=partition, order=True, return_group=False)
    return int(order) * v if regular else int(order)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='*', type=int)
    parser.add_argument('--backend', choices=('traces','sage'), default='traces')
    parser.add_argument('--order-file', type=Path)
    args = parser.parse_args()
    orders = args.orders or sorted(int(p.stem) for p in (DESIGNS/'paper').glob('*.txt'))
    known = {}
    if args.order_file:
        known = {int(line.split()[0]):int(line.split()[1]) for line in args.order_file.read_text().splitlines() if line.strip() and not line.startswith('#')}
    for v in orders:
        head,_ = read_data(str(DESIGNS/'paper'/f'{v}.txt'))
        G = make_group(head['group'])
        blocks = [tuple(map(int,line.split())) for line in (DESIGNS/'bibd'/f'{v}.txt').read_text().splitlines() if line and not line.startswith('#')]
        A, theta_order = candidate_group(v,G,head,blocks)
        regular = head['type'] == 'point-regular'
        if v in known:
            order = known[v]
        elif args.backend == 'sage':
            order = sage_order(v,blocks,regular)
        else:
            order = traces_order(v,blocks,root=0) * v if regular else traces_order(v,blocks)
        assert A.order() <= order and order % A.order() == 0
        if A.order() == order:
            symbol = 'sigma' if theta_order == 2 else 'theta'
            structure = 'G' if theta_order == 1 else f'G : <{symbol}>, |{symbol}|={theta_order}'
            print(f'{v:4d}  |Aut|={order:5d}  Aut={structure}  generators checked',flush=True)
        else:
            print(f'{v:4d}  |Aut|={order:5d}  candidate subgroup order={A.order()}  larger group',flush=True)


if __name__ == '__main__':
    main()
