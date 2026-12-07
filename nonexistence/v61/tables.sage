# write multiplication tables: Z61 (N trivial), A5 and C5 x A4 (N a subgroup of order 5)
import json
out = {}
for name, G in [('Z61', libgap.CyclicGroup(libgap.IsPermGroup, 61)), ('A5', libgap.SmallGroup(60, 5)), ('C5xA4', libgap.SmallGroup(60, 9))]:
    G = libgap.Image(libgap.IsomorphismPermGroup(G))
    E = list(G.Elements())
    idx = {str(e): i for i, e in enumerate(E)}
    n = len(E)
    mul = [[idx[str(E[i] * E[j])] for j in range(n)] for i in range(n)]
    one = idx[str(G.Identity())]
    if n == 61:
        N = [one]
    else:
        Q = G.SylowSubgroup(5)
        N = sorted(idx[str(x)] for x in Q.Elements())
    out[name] = {'mul': mul, 'one': one, 'N': N}
json.dump(out, open('tables.json', 'w'))
print('ok')
