"""Search for a point-regular S(2,6,v) invariant under Gamma = G x| <theta> (G = C_n x (F_q x| C3)), stdlib + ./symjoin.

usage: python3 symsearch.py n q w uc ux s-list seconds seed [kjoin]
 1. special rows (symprep.special_rows) and the feasible row-type counts (feasible.py logic);
 2. repeat: randomized exact cover of the non-free columns by special rows (minimum-remaining-rows column first,
    free columns at most once, type counts kept inside some feasible count vector), until the type counts equal a
    feasible vector; the residual is then 15F free columns for F full masters;
 3. F - kjoin random full masters (hexads through 0 on distinct residual columns), then ./symjoin on the last
    15*kjoin columns (complete catalogue + exact cover);
 4. on success: develop all masters under Gamma, check every pair exactly once, write sol_<v>_<uc>_<ux>_<seed>.txt.
"""
import itertools, os, random, subprocess, sys, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symprep import Sym, special_rows
import feasible

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    n, q, w, uc, ux = map(int, sys.argv[1:6])
    allowed = tuple(map(int, sys.argv[6].split(',')))
    secs, seed = float(sys.argv[7]), int(sys.argv[8])
    kjoin = int(sys.argv[9]) if len(sys.argv) > 9 else 3
    rng = random.Random(seed)
    t0 = time.time()
    S, rows, alltypes, sols = feasible.analyse(n, q, w, uc, ux, allowed)
    if not sols:
        print('no feasible type counts: nothing to search', flush=True); return
    tvals = sorted(set(S.t))
    full = alltypes[-1]
    types = alltypes[:-1]
    tid = {ty: i for i, ty in enumerate(types)}
    maxc = [max(s[i] for s in sols) for i in range(len(types))]
    nonfree = [c for c in range(S.ncol) if S.t[c] > 1]
    R = []          # (mask, type index, block)
    for sup, (B, s, gb, kind) in rows.items():
        key = (s, gb) + tuple(sum(1 for c in sup if S.t[c] == t) for t in tvals)
        i = tid[key]
        if maxc[i] == 0:
            continue
        R.append((sum(1 << c for c in sup), i, B))
    by = {c: [r for r in R if r[0] >> c & 1] for c in nonfree}
    nfmask = sum(1 << c for c in nonfree)
    freecols = [c for c in range(S.ncol) if S.t[c] == 1]
    print(f'search: {len(R)} usable special rows, {len(nonfree)} non-free columns, {len(sols)} feasible count vectors',
          flush=True)
    with open(os.path.join(HERE, f'table_{S.N}.txt'), 'w') as f:
        f.write(f'{S.N}\n' + ''.join(' '.join(map(str, r)) + '\n' for r in S.T))
    leaves = joins = 0
    stats = Counter()
    while time.time() - t0 < secs:
        # --- primary: randomized greedy-with-MRV descent (restart on dead end)
        used, cnt, chosen = 0, [0] * len(types), []
        while used & nfmask != nfmask:
            best, opts = None, None
            for c in nonfree:
                if used >> c & 1:
                    continue
                o = [r for r in by[c] if not (r[0] & used) and cnt[r[1]] < maxc[r[1]]]
                if best is None or len(o) < best:
                    best, opts = len(o), o
                    if best == 0:
                        break
            if not best:
                break
            r = rng.choice(opts)
            used |= r[0]; cnt[r[1]] += 1; chosen.append(r)
        if used & nfmask != nfmask:
            stats['dead'] += 1
            continue
        match = [s for s in sols if all(s[i] == cnt[i] for i in range(len(types)))]
        if not match:
            stats['counts'] += 1
            continue
        F = match[0][-1]
        res = [c for c in freecols if not (used >> c & 1)]
        assert len(res) == 15 * F, (len(res), F)
        leaves += 1
        # --- random full masters down to kjoin
        prefix, resset = [], set(res)
        ok = True
        for _ in range(max(0, F - kjoin)):
            B = random_full(S, resset, rng)
            if B is None:
                ok = False; break
            prefix.append(B)
            resset -= {S.pcol(p, r) for p, r in itertools.combinations(B, 2)}
        if not ok:
            stats['nofull'] += 1
            continue
        rl = sorted(resset)
        pos = {c: i for i, c in enumerate(rl)}
        mp = os.path.join(HERE, f'map_{S.N}_{seed}.txt')
        with open(mp, 'w') as f:
            f.write(f'{len(rl)}\n' + ' '.join(str(-1 if g == 0 else pos.get(S.col[S.cls[g]], -1)) for g in range(S.N)) + '\n')
        out = subprocess.run([os.path.join(HERE, 'symjoin'), os.path.join(HERE, f'table_{S.N}.txt'), mp, str(seed)],
                             capture_output=True, text=True).stdout
        joins += 1
        cat = out.split('\n')[0]
        if 'SOLVED' not in out:
            stats['joinfail'] += 1
            print(f'  leaf {leaves}: F={F}, join {cat} -> no cover  ({time.time()-t0:.0f}s, {dict(stats)})', flush=True)
            continue
        fullm = [list(map(int, l.split()[1:])) for l in out.split('\n') if l.startswith('M ')]
        masters = [list(r[2]) for r in chosen] + prefix + fullm
        ok, nb = develop_check(S, masters)
        print(f'  leaf {leaves}: F={F}, join {cat} -> SOLVED; design check: {ok} ({nb} blocks)', flush=True)
        if ok:
            fn = os.path.join(HERE, f'sol_{S.N}_{uc}_{ux}_{seed}.txt')
            with open(fn, 'w') as f:
                f.write(f'# PR S(2,6,{S.N}) over C{n} x (F{q}:C3), w={w}, theta(c,x,a)=({uc}c,{ux}x,a); '
                        f'point id = {3*q}c + {q}a + x; masters developed by p -> g*theta^j(p)\n')
                for B in masters:
                    f.write('M ' + ' '.join(map(str, B)) + '\n')
            print('SOLVED', fn, flush=True)
            os.remove(mp)
            return
    print(f'TIMEOUT after {time.time()-t0:.0f}s: leaves {leaves}, joins {joins}, {dict(stats)}', flush=True)


def random_full(S, resset, rng, tries=20000):
    cand = [g for g in range(1, S.N) if S.col[S.cls[g]] in resset]
    for _ in range(tries):
        B, cols = [0], set()
        for _ in range(400):
            if len(B) == 6:
                break
            g = rng.choice(cand)
            if g in B:
                continue
            cs = [S.pcol(p, g) for p in B]
            if len(set(cs)) == len(cs) and all(c in resset and c not in cols for c in cs):
                B.append(g); cols |= set(cs)
        if len(B) == 6:
            return B
    return None


def develop_check(S, masters):
    """develop the masters under Gamma (plus {oo} u gQ, oo = N, in the 1-rotational case); every pair exactly once?"""
    blocks = set()
    for B in masters:
        for j in range(S.m):
            for g in range(S.N):
                blocks.add(frozenset(S.T[g][S.thp[j][p]] for p in B))
    if S.onerot:
        for g in range(S.N):
            blocks.add(frozenset([S.N] + [S.T[g][x] for x in S.Q]))
    V = S.N + (1 if S.onerot else 0)
    seen = set()
    for B in blocks:
        if len(B) != 6:
            return False, len(blocks)
        for pr in itertools.combinations(sorted(B), 2):
            if pr in seen:
                return False, len(blocks)
            seen.add(pr)
    return len(seen) == V * (V - 1) // 2, len(blocks)


if __name__ == '__main__':
    main()
