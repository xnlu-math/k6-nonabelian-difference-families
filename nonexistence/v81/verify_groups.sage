# Verify the group structures in the list used for the order-81 nonexistence proof.
from itertools import product
from sage.libs.gap.libgap import libgap


def semidirect_group(moduli, action):
    """Regular permutation representation of (product Z_m) semidirect Z_3."""
    points = list(product(*(range(m) for m in moduli), range(3)))
    index = {g: i + 1 for i, g in enumerate(points)}
    permutations = []
    for j, modulus in enumerate(moduli):
        images = []
        for g in points:
            h = list(g)
            h[j] = (h[j] + 1) % modulus
            images.append(index[tuple(h)])
        permutations.append(libgap.PermList(images))
    images = []
    for g in points:
        h = tuple(x % m for x, m in zip(action(*g[:-1]), moduli))
        images.append(index[h + ((g[-1] + 1) % 3,)])
    permutations.append(libgap.PermList(images))
    return libgap.Group(permutations)


def nu(G):
    center = G.Centre()
    return sum(g.Order() == 3 and g not in center for g in G.Elements()) // 2


# The direct product with the Heisenberg group at i=12 is represented by
# Z_3 x ((Z_3 x Z_3) semidirect Z_3), with the first coordinate fixed.
structures = [
    (3, (9, 3), lambda x, y: (x, x+y)),
    (7, (3, 3, 3), lambda x, y, z: (x, x+y, y+z)),
    (8, (9, 3), lambda x, y: (x+3*y, x+y)),
    (9, (9, 3), lambda x, y: (x+3*y, 2*x+y)),
    (12, (3, 3, 3), lambda z, x, y: (z, x, x+y)),
    (13, (3, 9), lambda z, x: (z, 4*x)),
    (14, (9, 3), lambda x, y: (x+3*y, y)),
]

eligible = {i: nu(libgap.SmallGroup(81, i)) for i in range(1, int(libgap.NumberSmallGroups(81)) + 1)}
assert {i for i, count in eligible.items() if count >= 4} == {i for i, _, _ in structures}
for i, moduli, action in structures:
    G = semidirect_group(moduli, action)
    assert list(G.IdGroup()) == [81, i]
    assert nu(G) == eligible[i]
    print(f'SmallGroup(81,{i}): nu(G)={nu(G)}, |Z(G)|={G.Centre().Size()}')
