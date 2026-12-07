# Group tables and holes for 1-rotational S(2,6,v): G of order v-1, hole Q of order 5.
# Writes tab_<name>.txt ("n one" then the n x n table, x*y at row x, column y) and
# hole_<name>.txt (elements of Q), one hole per Aut(G)-class of subgroups of order 5.
import json
out = {}
for (n, i) in [(105, 1), (105, 2), (65, 1), (75, 2)]:
    G = libgap.SmallGroup(n, i)
    try: desc = str(G.StructureDescription())
    except Exception: desc = '?'
    E = list(G.AsList()); idx = {e: k for k, e in enumerate(E)}
    T = [[int(idx[a * b]) for b in E] for a in E]
    one = idx[G.Identity()]
    A = G.AutomorphismGroup()
    subs5 = [S for S in G.AllSubgroups() if S.Size() == 5]
    reps = []
    for S in subs5:
        if not any(A.RepresentativeAction(S, R, libgap.OnSets if False else libgap.function_factory('function(S,a) return Image(a,S); end')) != libgap.fail for R in reps):
            reps.append(S)
    name = f'{n}_{i}'
    with open(f'tab_{name}.txt', 'w') as f:
        f.write(f'{n} {one}\n' + '\n'.join(' '.join(map(str, r)) for r in T) + '\n')
    holes = []
    for j, S in enumerate(reps):
        Q = sorted(idx[x] for x in S.AsList()); holes.append([int(q) for q in Q])
        with open(f'hole_{name}' + (f'_{j}' if len(reps) > 1 else '') + '.txt', 'w') as f:
            f.write(' '.join(map(str, Q)) + '\n')
    out[name] = {'desc': desc, 'n': int(n), 'one': int(one), 'holes': holes, 'mul': T}
    print(name, desc, 'subgroups of order 5:', len(subs5), 'up to Aut:', len(reps), 'normal:', [bool(G.IsNormal(S)) for S in reps], flush=True)
json.dump(out, open('tables1r.json', 'w'))
