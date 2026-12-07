# Verify the stabilizer types and sharp orbit counts for the six families over
# Z5 x (F_q : Z3) invariant under sigma or theta.
# Run: sage check_orbit_structure.sage

from collections import Counter
from pathlib import Path
import sys

root = Path(sys.argv[0]).resolve().parent
load(str(root / 'groups.sage'))


def canonical(G, B):
    idx = G.index()
    return min(tuple(sorted(idx[G.mul(G.inv(x), y)] for y in B)) for x in B)


def stabilizer_order(G, B):
    original = set(B)
    return sum({G.mul(G.mul(y, G.inv(B[0])), x) for x in B} == original for y in B)


for v in (376, 466, 646, 556, 736, 916):
    G, blocks, Q = load_df(str(root / 'df' / f'{v}.txt'))
    head, _ = read_data(str(root / 'paper' / f'{v}.txt'))
    r = 2 if 'sigma' in head else 4
    alpha = head['sigma'] if r == 2 else head['theta']
    q = (v - 1) // 15
    representatives = {canonical(G, B): B for B in blocks}
    assert len(representatives) == len(blocks)
    image = {k: canonical(G, [G.apply(alpha, x) for x in B]) for k, B in representatives.items()}
    assert set(image.values()) == set(representatives)
    stab = {k: stabilizer_order(G, B) for k, B in representatives.items()}

    orbits = []
    orbit_of = {}
    for k in representatives:
        if k in orbit_of:
            continue
        orbit = []
        cur = k
        while cur not in orbit:
            orbit.append(cur)
            cur = image[cur]
        assert cur == k and r % len(orbit) == 0
        d = r // len(orbit) * stab[k]
        assert all(stab[z] == stab[k] for z in orbit)
        j = len(orbits)
        orbits.append((orbit, d))
        for z in orbit:
            orbit_of[z] = j

    # The five G-orbits through (0,0,0) and (c,0,1).
    special = {}
    for c in range(5):
        g = G.parse(f'({c},0,1)')
        matches = [k for k, B in representatives.items()
                   if any(G.mul(G.inv(x), y) == g for x in B for y in B)]
        assert len(matches) == 1 and stab[matches[0]] == 1
        special[c] = orbit_of[matches[0]]
    assert len(set(special.values())) == (5 if r == 2 else 3)
    if r == 2:
        assert all(orbits[j][1] == 2 for j in special.values())
    else:
        assert special[1] == special[4] and special[2] == special[3]
        assert orbits[special[0]][1] == 4
        assert orbits[special[1]][1] == orbits[special[2]][1] == 2

    H = [G.parse(f'(0,0,{a})') for a in range(3)]
    short_forms = set()
    for u in G.elements():
        c, x, a = u
        if c == 0 and a == 0 and x != 0:
            mirror = G.apply('(c,-x,a)', u)
            short_forms.add(canonical(G, [G.mul(h, z) for h in H for z in (u, mirror)]))
    for orbit, d in orbits:
        if d == 6:
            assert all(k in short_forms for k in orbit)

    n = Counter(d for j, (orb, d) in enumerate(orbits) if j not in set(special.values()))
    assert set(n) <= {1, 2, 3, 6}
    f = sum(stab[k] == 1 for k in representatives)
    s = len(blocks) - f
    assert r * (n[6] + 3*n[2]) == q - 21
    assert r * (n[3] + 3*n[1]) == q - 5
    assert s == (r//2)*n[6] + r*n[3]
    assert f == 5 + (r//2)*n[2] + r*n[1]
    bound = (q+8)//3 if r == 2 else (q+17)//6
    assert len(orbits) == bound
    assert (f, s) == (((q-3)//2, 4) if r == 2 else ((q-7)//2, 10))
    print(f'v={v}: r={r}, (f,s)=({f},{s}), Gamma-orbits={len(orbits)}, (n1,n2,n3,n6)=({n[1]},{n[2]},{n[3]},{n[6]}); verified')
