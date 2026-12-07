"""Check the Steiner systems S(2,6,v) in bibd/<v>.txt without SageMath (Python 3, standard library):
every block has 6 distinct points in 0..v-1, there are v(v-1)/30 blocks, and every pair of points lies in
exactly one block.

    python3 check_bibd.py            all files bibd/<v>.txt
    python3 check_bibd.py 201 676    selected orders
"""
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def check(path):
    blocks = [tuple(map(int, l.split())) for l in open(path) if l.strip() and not l.startswith('#')]
    v = 1 + max(max(B) for B in blocks)
    assert len(blocks) == v * (v - 1) // 30, 'wrong number of blocks'
    seen = bytearray(v * v)
    for B in blocks:
        assert len(B) == 6 and len(set(B)) == 6 and min(B) >= 0, B
        for x, y in combinations(sorted(B), 2):
            assert not seen[x * v + y], ('pair in two blocks', x, y)
            seen[x * v + y] = 1
    assert sum(seen) == v * (v - 1) // 2, 'some pair is in no block'
    return v, len(blocks)


def main():
    d = os.path.join(HERE, 'bibd')
    orders = [int(a) for a in sys.argv[1:]] or sorted(int(f[:-4]) for f in os.listdir(d) if f[:-4].isdigit())
    for v in orders:
        w, b = check(os.path.join(d, '%d.txt' % v))
        assert w == v
        print('S(2,6,%d): %d blocks, every pair of points in exactly one block' % (v, b))


if __name__ == '__main__':
    main()
