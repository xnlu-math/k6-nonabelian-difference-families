"""Structured symmetric search (any theta), stdlib + ./symjoin.

  python3 symsearch2.py prep n q w uc ux s-list          -> rows_<v>_<uc>_<ux>.pkl (usable special rows + feasible vectors)
  python3 symsearch2.py run  n q w uc ux s-list seconds seed [kjoin [joincap]]
  prep1r / run1r: the same for a 1-rotational S(2,6,3qn+1) over C_n x (F_q x| C3) + oo, Q = order-5 subgroup of C_n (5 | n); files *_1r
  kjoin = 0 (sym711): MIXED final cover - the rows without non-free columns (e.g. short K-blocks on free columns) are
  not placed at random but handed to ./symjoin2 as extra rows, which covers the whole residual by them and full masters
                     (joincap: seconds per symjoin call; on timeout a new prefix is drawn while time remains)

Primary: rows are grouped by (type, set of non-free columns) = signature; an exact cover of the non-free columns by
signatures (type counts inside a feasible vector, chosen at random) is found by randomized DFS, then one concrete row
per signature is drawn with pairwise disjoint free columns; rows of types without non-free columns are added at
random.  The residual is 15F free columns: F - kjoin random full masters, then ./symjoin on the last 15*kjoin.
A solution is developed under Gamma and every pair checked before it is written to sol_<v>_<uc>_<ux>_<seed>.txt.
"""
import itertools, math, os, pickle, random, subprocess, sys, time
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symprep import Sym
from symsearch import random_full, develop_check, HERE
MUTS = 2000          # mixed mode: joins per primary (one re-drawn signature row between joins)
TEMP = 0.5           # mixed mode: Metropolis temperature for the score 3 ln N + 5 ln M


def suffix(onerot):
    return '_1r' if onerot else ''


def prep(n, q, w, uc, ux, allowed, onerot=False):
    import feasible
    S, rows, alltypes, sols = feasible.analyse(n, q, w, uc, ux, allowed, onerot)
    tvals = sorted(set(S.t))
    types = alltypes[:-1]
    tid = {ty: i for i, ty in enumerate(types)}
    maxc = [max(s[i] for s in sols) for i in range(len(types))] if sols else [0] * len(types)
    usable = []
    for sup, (B, s, gb, kind) in rows.items():
        i = tid[(s, gb) + tuple(sum(1 for c in sup if S.t[c] == t) for t in tvals)]
        if maxc[i]:
            usable.append((tuple(B), i, tuple(sorted(sup))))
    fn = os.path.join(HERE, f'rows_{S.N}_{uc}_{ux}{suffix(onerot)}.pkl')
    with open(fn, 'wb') as f:
        pickle.dump(dict(types=types, sols=sols, rows=usable), f)
    print(f'wrote {fn}: {len(usable)} usable rows, {len(sols)} feasible vectors', flush=True)


def run(n, q, w, uc, ux, allowed, secs, seed, kjoin, joincap=None, onerot=False):
    t0 = time.time()
    rng = random.Random(seed)
    S = Sym(n, q, w, uc, ux, onerot)
    with open(os.path.join(HERE, f'rows_{S.N}_{uc}_{ux}{suffix(onerot)}.pkl'), 'rb') as f:
        D = pickle.load(f)
    from refine import refined
    raw = D['rows']
    kinds, needk, types, ty, sols, typeof = refined(S, [(B, sup) for B, i, sup in raw], allowed)
    rows = [(B, typeof(B, sup), sup) for B, i, sup in raw]
    rmax = int(os.environ.get('SYM_RMAX', '0'))          # mixed mode: keep only vectors whose residual is <= SYM_RMAX
    if rmax and kjoin == 0 and (1,) in kinds:
        i1 = kinds.index((1,))
        def resid(v):
            return needk[i1] - sum(c * t[2 + i1] for c, t in zip(v, types)
                                   if any(x for j, x in enumerate(t[2:]) if j != i1))
        sols = [v for v in sols if resid(v) <= rmax]
        print(f'SYM_RMAX={rmax}: {len(sols)} vectors kept', flush=True)
    print(f'refined: kinds {dict(zip(kinds, needk))}; {len(sols)} vectors {sols}', flush=True)
    if not sols:
        print('IMPOSSIBLE by the refined count'); return
    nonfree = [c for c in range(S.ncol) if S.t[c] > 1]
    nfset = set(nonfree)
    freecols = [c for c in range(S.ncol) if S.t[c] == 1]
    resv = 0             # SYM_RESERVE3=1: rows with |G_B| = 1 avoid the free columns of elements of order 3 (kept for short rows)
    if os.environ.get('SYM_RESERVE3') == '1':
        for g in range(1, S.N):
            c = S.col[S.cls[g]]
            if c >= 0 and S.t[c] == 1 and S.T[S.T[g][g]][g] == 0:
                resv |= 1 << c
        print(f'SYM_RESERVE3: {bin(resv).count("1")} free columns of order-3 elements reserved', flush=True)
    sig = defaultdict(list)                 # (type, nonfree tuple) -> [(freemask, B)]
    for B, i, sup in rows:
        nf = tuple(c for c in sup if c in nfset)
        fm = sum(1 << c for c in sup if c not in nfset)
        sig[(i, nf)].append((fm, B))
    bycol = defaultdict(list)
    zero = defaultdict(list)                # type -> signatures without non-free columns
    for key in sig:
        if key[1]:
            bycol[min(key[1])].append(key)
        else:
            zero[key[0]].append(key)
    mixed = kjoin == 0
    zrows = [(fm, B) for key in sig if not key[1] for fm, B in sig[key]]
    print(f'run: {len(rows)} rows in {len(sig)} signatures; {len(sols)} feasible vectors; kjoin {kjoin}', flush=True)
    tab = os.path.join(HERE, f'table_{S.N}.txt')
    if not os.path.exists(tab):
        with open(tab + f'.{seed}', 'w') as f:
            f.write(f'{S.N}\n' + ''.join(' '.join(map(str, r)) + '\n' for r in S.T))
        os.replace(tab + f'.{seed}', tab)
    mp = os.path.join(HERE, f'map_{S.N}_{uc}_{ux}{suffix(onerot)}_{seed}.txt')
    ex = os.path.join(HERE, f'extras_{S.N}_{uc}_{ux}{suffix(onerot)}_{seed}.txt')
    stats = defaultdict(int)
    lastp = t0
    while time.time() - t0 < secs:
        if time.time() - lastp > 600:
            lastp = time.time()
            print(f'  {time.time()-t0:.0f}s {dict(stats)}', flush=True)
        vec = rng.choice(sols)
        need = list(vec[:-1])
        F = vec[-1]
        # randomized DFS over signatures: always cover the lowest uncovered non-free column
        chosen, nodes = [], [0]
        hasnf = [any(t_[2 + j] for j, k in enumerate(kinds) if k != (1,)) for t_ in types]
        def dfs(covered, cnt):
            nodes[0] += 1
            if nodes[0] > 50000:
                return False
            unc = [c for c in nonfree if c not in covered]
            if not unc:
                return all(cnt[i] == need[i] for i in range(len(need)) if hasnf[i])
            c = unc[0]
            opts = [k for k in bycol[c] if cnt[k[0]] < need[k[0]] and not (set(k[1]) & covered)]
            rng.shuffle(opts)
            for k in opts:
                cnt[k[0]] += 1; chosen.append(k)
                if dfs(covered | set(k[1]), cnt):
                    return True
                cnt[k[0]] -= 1; chosen.pop()
            return False
        if not dfs(set(), [0] * len(need)):
            stats['nosig'] += 1; continue
        # concrete rows with disjoint free columns
        used, masters, fms, ok = 0, [], [], True
        if os.environ.get('SYM_DFSROWS') == '1':
            # randomized backtracking (most constrained signature first) instead of greedy random draws
            cand = []
            for k in chosen:
                L = [(fm, B) for fm, B in sig[k] if not (fm & resv and types[k[0]][1] == 1)]
                rng.shuffle(L); cand.append(L)
            order = sorted(range(len(chosen)), key=lambda j: len(cand[j]))
            pick, nodes2 = [None] * len(chosen), [0]
            def dfs2(d, usd):
                if d == len(order):
                    return True
                nodes2[0] += 1
                if nodes2[0] > 20000:
                    return False
                j = order[d]
                for fm, B in cand[j]:
                    if not fm & usd:
                        pick[j] = (fm, B)
                        if dfs2(d + 1, usd | fm):
                            return True
                return False
            if not dfs2(0, 0):
                stats['nofree'] += 1; continue
            for fm, B in pick:
                used |= fm; masters.append(list(B)); fms.append(fm)
        else:
            for k in chosen:
                lst = sig[k]
                for _ in range(200):
                    fm, B = lst[rng.randrange(len(lst))]
                    if not fm & used and not (fm & resv and types[k[0]][1] == 1):
                        used |= fm; masters.append(list(B)); fms.append(fm); break
                else:
                    ok = False; break
            if not ok:
                stats['nofree'] += 1; continue
        cnt = [0] * len(need)
        for k in chosen:
            cnt[k[0]] += 1
        for i in range(len(need)):           # types without non-free columns
            if mixed:
                break
            for _ in range(need[i] - cnt[i]):
                keys = zero[i]
                for _ in range(500):
                    k = keys[rng.randrange(len(keys))]
                    fm, B = sig[k][rng.randrange(len(sig[k]))]
                    if not fm & used:
                        used |= fm; masters.append(list(B)); break
                else:
                    ok = False
        if not ok:
            stats['nozero'] += 1; continue
        res = {c for c in freecols if not used >> c & 1}
        assert mixed or len(res) == 15 * F, (len(res), F)
        prefix = []
        for _ in range(0 if mixed else max(0, F - kjoin)):
            B = random_full(S, res, rng)
            if B is None:
                ok = False; break
            prefix.append(B)
            res -= {S.pcol(p, r) for p, r in itertools.combinations(B, 2)}
        if not ok:
            stats['nofull'] += 1; continue
        solved = False
        for mut in range(MUTS if mixed else 1):
            # mixed mode: after the first join, re-draw the concrete row of one random signature (free columns kept
            # disjoint) and join again on the new residual
            if time.time() - t0 >= secs:
                break
            if mut:
                ii = rng.randrange(len(chosen))
                base = used & ~fms[ii]
                lst = sig[chosen[ii]]
                for _ in range(50):
                    fm, B = lst[rng.randrange(len(lst))]
                    if not fm & base and not (fm & resv and types[chosen[ii][0]][1] == 1):
                        break
                else:
                    continue
                if fm == fms[ii]:
                    continue
                undo = (ii, fms[ii], masters[ii], used)
                used = base | fm; fms[ii] = fm; masters[ii] = list(B)
                res = {c for c in freecols if not used >> c & 1}
            rl = sorted(res); pos = {c: i for i, c in enumerate(rl)}
            with open(mp, 'w') as f:
                f.write(f'{len(rl)}\n' + ' '.join(str(-1 if g == 0 else pos.get(S.col[S.cls[g]], -1)) for g in range(S.N)) + '\n')
            cmd = [os.path.join(HERE, 'symjoin'), tab, mp, str(seed)]
            if mixed:
                ext = [(fm, B) for fm, B in zrows if not fm & used]
                with open(ex, 'w') as f:
                    f.write(f'{len(ext)}\n' + ''.join(' '.join(str(pos[c]) for c in range(S.ncol) if fm >> c & 1) + ' -1\n'
                                                       for fm, B in ext))
                cmd = [os.path.join(HERE, 'symjoin2'), tab, mp, str(seed), '0', ex]
            left = secs - (time.time() - t0)
            tj = time.time()
            try:
                out = subprocess.run(cmd, capture_output=True, text=True,
                                     timeout=max(10, min(left, joincap) if joincap else left)).stdout
            except subprocess.TimeoutExpired:
                stats['jointimeout'] += 1
                print(f'  {time.time()-t0:.0f}s join capped after {time.time()-tj:.0f}s {dict(stats)}', flush=True)
                continue
            stats['joins'] += 1
            if not mixed or stats['joins'] % 500 == 1 or 'SOLVED' in out:
                print(f'  {time.time()-t0:.0f}s join {stats["joins"]} done in {time.time()-tj:.1f}s: {out.split(chr(10))[0][:90]}',
                      flush=True)
            try:
                ncat_ = int(out.split()[1])
                stats['catsum'] += ncat_
                if mixed:
                    stats['exsum'] += len(ext)
            except (IndexError, ValueError):
                ncat_ = 0
            if 'SOLVED' not in out:
                if mixed:
                    # Metropolis on the first-moment score 3 ln N + 5 ln M (N catalogue supports, M extra rows)
                    sc = 3 * math.log(ncat_ + 1) + 5 * math.log(len(ext) + 1)
                    if mut == 0 or sc >= score or rng.random() < math.exp((sc - score) / TEMP):
                        score = sc; stats['acc'] += 1
                    else:
                        ii, fms[ii], masters[ii], used = undo
                        res = {c for c in freecols if not used >> c & 1}
                    if stats['joins'] % 500 == 1:
                        print(f'    score {score:.1f} (N ~ {ncat_}, M = {len(ext)})', flush=True)
                continue
            fullm = [list(map(int, l.split()[1:])) for l in out.split('\n') if l.startswith('M ')]
            if mixed:
                fullm += [list(ext[int(l.split()[1])][1]) for l in out.split('\n') if l.startswith('X ')]
            allm = masters + prefix + fullm
            good, nb = develop_check(S, allm)
            print(f'  join SOLVED after {stats["joins"]} joins; design check {good} ({nb} blocks)', flush=True)
            if good:
                fn = os.path.join(HERE, f'sol_{S.N}_{uc}_{ux}{suffix(onerot)}_{seed}.txt')
                with open(fn, 'w') as f:
                    kind = f'1R S(2,6,{S.N + 1}) over oo + ' if onerot else f'PR S(2,6,{S.N}) over '
                    f.write(f'# {kind}C{n} x (F{q}:C3), w={w}, theta(c,x,a)=({uc}c,{ux}x,a); '
                            f'point id = {3*q}c + {q}a + x; masters developed by p -> g*theta^j(p)'
                            + (f'; plus the blocks {{oo}} u g*Q, Q = <({n // 5},0,0)> of order 5' if onerot else '') + '\n')
                    for B in allm:
                        f.write('M ' + ' '.join(map(str, B)) + '\n')
                print('SOLVED', fn, flush=True)
                solved = True
                break
        if solved:
            break
    for f_ in (mp, ex):
        if os.path.exists(f_):
            os.remove(f_)
    print(f'END {time.time()-t0:.0f}s {dict(stats)}', flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    onerot = mode.endswith('1r')
    n, q, w, uc, ux = map(int, sys.argv[2:7])
    if mode.startswith('prep'):
        prep(n, q, w, uc, ux, tuple(map(int, sys.argv[7].split(','))), onerot)
    else:
        run(n, q, w, uc, ux, tuple(map(int, sys.argv[7].split(','))), float(sys.argv[8]), int(sys.argv[9]),
            int(sys.argv[10]) if len(sys.argv) > 10 else 5, float(sys.argv[11]) if len(sys.argv) > 11 else None,
            onerot)
