"""Check the class prescriptions of Lemmas 5.8-5.11 and the bounds in the proof of Proposition 5.12 of the paper."""

from collections import Counter
from itertools import permutations, product
from math import isqrt, lcm


def sign_differences(labels, c, u, s, j, b, modulus):
    """Class counts of the ordinary differences of a sign-paired block."""
    counts = Counter()
    for i, k in permutations(range(6), 2):
        a, sign_i = divmod(i, 2)
        d, sign_k = divmod(k, 2)
        low, high = sorted((a, d))
        if a == d:
            index = b + a * c
        elif sign_i == sign_k:
            index = low * c + u
            if high - low == 2:
                index += u + 3
        else:
            index = low * c + (2 * u if high - low == 2 else u + 3)
        index = (index + s - j * labels[a]) % 6
        counts[(labels[d] - labels[a]) % modulus, index] += 1
    return counts, 6, 2


def triple_differences(labels, classes, s, j, z, e, h, modulus):
    """Class counts for the two normalized triples of cube roots."""
    c, *u = classes

    def field_difference(i, k):
        if i // 3 == k // 3:
            index = (i % 3) * j
            if (k - i) % 3 == 2:
                index += z + 2 * j
            if i >= 3:
                index += c
            return index
        if i < 3:
            return i * j + u[(k - i) % 3]
        return z + field_difference(k, i)

    counts = Counter()
    for i, k in permutations(range(6), 2):
        index = (field_difference(i, k) + s - j * labels[i]) % e
        counts[(labels[k] - labels[i]) % modulus, index] += 1
    return counts, e, h


def verify_partition(blocks, modulus):
    e = lcm(*(index for _, index, _ in blocks))
    for counts, _, h in blocks:
        assert sum(counts.values()) == 30
        assert all(n % h == 0 for n in counts.values())
    for d, c in product(range(modulus), range(e)):
        assert sum(counts[d, c % index] // h for counts, index, h in blocks) == 1


# For q = 31 mod 60, the class tuples and scalar exponents at c = 1.
PR31 = (
    (3, 2, 4, 3, 4),
    (3, 2, 9, 2, 1),
    (3, 7, 4, 2, 6),
    (3, 7, 9, 3, 9),
    (8, 4, 2, 3, 4),
    (8, 4, 7, 2, 6),
    (8, 9, 2, 2, 1),
    (8, 9, 7, 3, 9),
)

# For A = Z5 and q = 7 mod 12, one common ratio for all three blocks.
ONE_R_7_MOD_12 = {
    0: ((2, 0, 2, 4), (
        ((0, 14, 11, 1, 1, 9), 0),
        ((0, 12, 14, 8, 8, 3), 1),
        ((0, 13, 12, 9, 0, 8), 2),
    )),
    2: ((0, 2, 4, 0), (
        ((0, 6, 13, 14, 14, 3), 0),
        ((0, 4, 3, 13, 13, 11), 0),
        ((0, 2, 14, 5, 5, 9), 4),
    )),
}

# For A = Z5 and q = 1 mod 12, two sign-paired blocks and two triples.
ONE_R_1_MOD_12 = {
    0: (((0, 5, 11), 2, 2, 0), ((0, 7, 10), 2, 0, 1),
        ((0, 4, 12, 10, 11, 13), (2, 1, 1, 0), 2)),
    2: (((0, 4, 8), 4, 2, 0), ((0, 3, 9), 4, 2, 3),
        ((0, 5, 10, 1, 3, 2), (0, 0, 0, 0), 0)),
}


def verify_prescriptions():
    pr1_tuples = set(permutations((2, 4, 6, 8)))
    # Lemma 5.8: [w]_6 in {0, 2}, c = 4, u = 2.
    for j, b in product((0, 2), range(6)):
        c = 4
        s = (1 - b) % 2
        sign = sign_differences((0, 1, 2), c, 2 * c, s, j, b, 3)
        for classes in pr1_tuples:
            triples = triple_differences((0,) * 6, classes, 0, 0, 0, 10, 6, 3)
            verify_partition((sign, triples), 3)

    pr31_tuples = set()
    for c in (1, 3, 7, 9):
        for row in PR31:
            u0, u1, u2, s, t = (c * x % 10 for x in row)
            classes = (c, u0, u1, u2)
            e = (0, 0, 0, 1, 1, 1)
            f = (0, 2, 1, 0, 2, 1)
            verify_partition((
                triple_differences(e, classes, 0, 0, 5, 10, 3, 3),
                triple_differences(e, classes, s, 0, 5, 10, 3, 3),
                triple_differences(f, classes, t, 0, 5, 10, 3, 3),
            ), 3)
            u = (u0, u1, u2)
            for i in range(3):
                pr31_tuples.add((c,) + u[i:] + u[:i])

    for j, (classes, rows) in ONE_R_7_MOD_12.items():
        verify_partition([triple_differences(labels, classes, s, j, 3, 6, 1, 15)
                          for labels, s in rows], 15)

    for j, (first, second, third) in ONE_R_1_MOD_12.items():
        labels, classes, s = third
        generic = triple_differences(labels, classes, s, j % 3, 0, 3, 1, 15)
        for b in range(6):
            verify_partition((sign_differences(*first, j, b, 15),
                              sign_differences(*second, j, b, 15), generic), 15)

    print("All four cyclotomic constructions verified.", flush=True)
    return pr1_tuples, pr31_tuples


def sign_orbit(c, u, b):
    orbit = set()
    t = (c, u, (u + 3) % 6, 2 * u % 6)
    for _ in range(4):
        c, u, v, h = t
        orbit.update((t, (c, v, u, h)))
        t = tuple(x % 6 for x in (u - v, b - v, b + c - v, b + h - 2 * v))
    return orbit


def ratio_orbit(t, j):
    orbit = set()
    for _ in range(3):
        c, u0, u1, u2 = t
        orbit.add(t)
        orbit.add(tuple(x % 6 for x in (-c, u0 + 3 - c, u2 + 3 + j - c,
                                        u1 + 3 + 2 * j - c)))
        t = ((c + j) % 6, u1, u2, u0)
    return orbit


def integer_sum(allowed):
    """Weighted Fourier sum for the two unit-invariant index-10 sets."""
    total = 0
    for h in product(range(10), repeat=4):
        if not any(h):
            continue
        counts = Counter(sum(x * y for x, y in zip(h, a)) % 10 for a in allowed)
        assert len({counts[i] for i in (1, 3, 7, 9)}) == 1
        assert len({counts[i] for i in (2, 4, 6, 8)}) == 1
        value = counts[0] - counts[5] + counts[1] - counts[2]
        total += abs(value) * (sum(bool(x) for x in h) - 1)
    assert total % len(allowed) == 0
    return total // len(allowed)


def radical_sum(allowed, degrees):
    """Return the exact normalized Fourier sum as coefficients of square roots."""
    roots = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    total = Counter()
    for h in product(range(6), repeat=4):
        if not any(h):
            continue
        terms = [roots[sum(x * y for x, y in zip(h, a)) % 6] for a in allowed]
        x = sum(a for a, _ in terms)
        y = sum(b for _, b in terms)
        norm = x * x + x * y + y * y
        if not norm:
            continue
        factor = isqrt(norm)
        while norm % (factor * factor):
            factor -= 1
        radicand = norm // (factor * factor)
        weight = sum(d for d, x in zip(degrees, h) if x) - 1
        total[radicand] += factor * weight
    assert all(v % len(allowed) == 0 for v in total.values())
    return {i: v // len(allowed) for i, v in total.items() if v}


def verify_bounds(pr1, pr31):
    assert len(pr1) == 24 and integer_sum(pr1) == 4577
    assert len(pr31) == 96 and integer_sum(pr31) == 1132

    sign_sums = ({1: 799}, {1: 381, 3: 190, 7: 76})
    for c, u, b in product((2, 4), range(6), range(6)):
        allowed = sign_orbit(c, u, b)
        assert len(allowed) == 8
        assert radical_sum(allowed, (1, 1, 1, 2)) in sign_sums
    expected = {0: {1: 337, 3: 168}, 2: {1: 745, 3: 48}}
    for j, (classes, _) in ONE_R_7_MOD_12.items():
        allowed = ratio_orbit(classes, j)
        assert len(allowed) == 6
        assert radical_sum(allowed, (1, 1, 1, 1)) == expected[j]

    # Rational upper bounds for the exact radicals.
    assert 1733 ** 2 > 3 * 1000 ** 2 and 2646 ** 2 > 7 * 1000 ** 2
    assert 381 * 1000 + 190 * 1733 + 76 * 2646 < 912 * 1000
    assert max(337 * 1000 + 168 * 1733, 745 * 1000 + 48 * 1733) < 829 * 1000
    assert sum(sum(bool(x) for x in h) - 1
               for h in product(range(3), repeat=4) if any(h)) == 136

    # (index, number of tuples, total degree, upper bound on L, threshold).
    for e, n, d, L, q in ((6, 8, 5, 912, 833364), (10, 24, 4, 4577, 20952263),
                          (10, 96, 4, 1132, 1282258), (6, 6, 4, 829, 688968),
                          (3, 1, 4, 136, 19139)):
        assert n * q > d * e ** 4
        assert (n * q - d * e ** 4) ** 2 > (n * L) ** 2 * q
    print("All orbit sizes, exact Fourier sums, and sufficient bounds verified.")



def verify_example_1021():
    """Expand the difference family of Lemma 5.8 for q = 1021 (not printed in the paper) and count every difference in F_q : Z_3."""
    q, g, w, r, v, s = 1021, 10, 368, 622, 49, 0
    log = {pow(g, a, q): a for a in range(q - 1)}
    assert pow(w, 3, q) == 1 and w != 1 and log[w] % 6 == 2 and log[2] % 6 == 3
    assert tuple(log[x % q] % 6 for x in (r, r - 1, r + 1, r * r + 1)) == (4, 2, 5, 4)
    inv = pow(w - 1, q - 2, q)
    assert tuple(log[x % q] % 10 for x in (v, (v - 1) * inv, (w * v - 1) * inv, (w * w * v - 1) * inv)) == (6, 2, 4, 8)
    first = [(pow(g, s, q) * e * pow(r, i, q) % q, i) for i in range(3) for e in (1, q - 1)]
    second = [(pow(w, i, q) * inv % q, 0) for i in range(3)] + [(v * pow(w, i, q) * inv % q, 0) for i in range(3)]

    def representatives(e, subgroup):
        seen, reps = set(), []
        for k in range((q - 1) // e):
            m = pow(g, e * k, q)
            if m not in seen:
                reps.append(m)
                seen.update(m * h % q for h in subgroup)
        return reps

    assert representatives(6, (1, q - 1)) == [pow(g, 6 * t, q) for t in range(85)]
    assert representatives(10, [pow(w, a, q) * e % q for a in range(3) for e in (1, q - 1)]) == [pow(g, 10 * t, q) for t in range(17)]
    assert pow(r, 2, q) == 946 and inv == 217 and sorted(x for x, _ in second) == [126, 217, 218, 423, 472, 586]
    # the blocks: g^(6t) B, 0 <= t <= 84, and g^(10t) D, 0 <= t <= 16
    blocks = [[(pow(g, 6 * t, q) * x % q, z) for x, z in first] for t in range(85)]
    blocks += [[(pow(g, 10 * t, q) * x % q, z) for x, z in second] for t in range(17)]
    assert len(blocks) == 102
    counts = Counter()
    for block in blocks:
        for (x, a), (y, b) in permutations(block, 2):
            counts[pow(w, (3 - a) % 3, q) * (y - x) % q, (b - a) % 3] += 1
    assert len(counts) == 3 * (q - 1) and set(counts.values()) == {1}
    assert all(x for x, _ in counts)
    print("Lemma 5.8, q = 1021, verified: 102 base blocks, every element outside Z3 once.")


if __name__ == "__main__":
    verify_bounds(*verify_prescriptions())
    verify_example_1021()
