"""Exact orders of the full automorphism groups of the 32 Steiner systems.

Uses Traces (dreadnaut from nauty/Traces) on the bipartite incidence graph,
with separate colours for points and blocks. For a point-regular design,
the known regular action permits fixing point 0 and multiplying the
stabilizer order by v. For a 1-rotational design, the unrooted graph is used.

Usage: python3 full_automorphisms.py [v ...] [--jobs 6]
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import re
import subprocess
import time

HERE = Path(__file__).resolve().parent
DESIGNS = HERE.parent / 'designs'


def graph_input(v, blocks, root=None):
    n = v + len(blocks)
    rows = ['At', f'n={n}', 'g']
    rows.extend(f'{i}: ' + ' '.join(map(str, B)) + ';' for i, B in enumerate(blocks, v))
    if root is None:
        partition = f'0:{v-1}|{v}:{n-1}'
    elif root == 0:
        partition = f'0|1:{v-1}|{v}:{n-1}'
    else:
        assert root == v - 1
        partition = f'{root}|0:{v-2}|{v}:{n-1}'
    rows.extend([f'f=[{partition}]', '-a', '-m', 'x', 'q'])
    return '\n'.join(rows) + '\n'


def traces_order(v, blocks, root=None):
    run = subprocess.run(['dreadnaut'], input=graph_input(v, blocks, root),
                         text=True, capture_output=True, check=True)
    match = re.search(r'grpsize=(\d+);', run.stdout)
    if match is None:
        raise RuntimeError(f'Traces did not report an exact integer order for v={v}:\n{run.stdout}\n{run.stderr}')
    return int(match.group(1))


def compute(v):
    start = time.monotonic()
    header = (DESIGNS / 'paper' / f'{v}.txt').read_text()
    regular = '\ntype point-regular\n' in header
    blocks = [tuple(map(int, line.split())) for line in (DESIGNS / 'bibd' / f'{v}.txt').read_text().splitlines()
              if line and not line.startswith('#')]
    assert len(blocks) == v * (v - 1) // 30 and len(set(blocks)) == len(blocks)
    assert all(len(set(B)) == 6 and all(0 <= x < v for x in B) for B in blocks)
    if regular:
        stabilizer = traces_order(v, blocks, root=0)
        order = v * stabilizer
        method = f'point stabilizer {stabilizer} times {v}'
    else:
        order = traces_order(v, blocks)
        method = 'unrooted incidence graph'
    return v, order, method, time.monotonic() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='*', type=int)
    parser.add_argument('--jobs', type=int, default=6)
    args = parser.parse_args()
    orders = args.orders or sorted(int(p.stem) for p in (DESIGNS / 'paper').glob('*.txt'))
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(compute, v) for v in orders]
        for future in as_completed(futures):
            v, order, method, seconds = future.result()
            print(f'{v:4d}  {order:9d}  {method}  ({seconds:.2f} s)', flush=True)


if __name__ == '__main__':
    main()
