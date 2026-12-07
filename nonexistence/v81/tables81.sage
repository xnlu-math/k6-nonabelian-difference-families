# Multiplication tables of all 15 groups of order 81, plus two control groups (Z31, Z37 x| Z3).
# For each group: element order from the permutation representation, the identity, the structure
# description, |Z(G)|, the number of subgroups of order 3 and how many of them are normal.
import json
out = {}
def desc(name, G0):
    try:
        return str(G0.StructureDescription())
    except Exception:
        return {'111_1': 'C37 : C3'}.get(name, '?')
groups = [(f'81_{i}', libgap.SmallGroup(81, i)) for i in range(1, 16)]
groups += [('Z31', libgap.CyclicGroup(libgap.IsPermGroup, 31)), ('111_1', libgap.SmallGroup(111, 1))]
for name, G0 in groups:
    G = libgap.Image(libgap.IsomorphismPermGroup(G0))
    E = list(G.Elements())
    idx = {str(e): i for i, e in enumerate(E)}
    n = len(E)
    mul = [[idx[str(E[i] * E[j])] for j in range(n)] for i in range(n)]
    one = idx[str(G.Identity())]
    c3 = libgap.Set([G.Subgroup([x]) for x in E if x.Order() == 3])
    nn3 = sum(1 for H in c3 if not G.IsNormal(H))
    out[name] = {'mul': mul, 'one': one, 'N': [one], 'desc': desc(name, G0),
                 'center': int(G.Centre().Size()), 'c3': len(c3), 'nonnormal_c3': int(nn3)}
    print(name, out[name]['desc'], '|Z| =', out[name]['center'], ' C3:', len(c3), 'non-normal:', nn3)
json.dump(out, open('tables81.json', 'w'))
for name in out:
    open(f'tab_{name}.txt', 'w').write(f"{len(out[name]['mul'])} {out[name]['one']}\n" + '\n'.join(' '.join(map(str, r)) for r in out[name]['mul']) + '\n')
