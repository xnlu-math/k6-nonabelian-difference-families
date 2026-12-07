#!/usr/bin/env python3
"""Independently verify the auxiliary relative difference family certificates.

Uses only the Python standard library. For the large auxiliary fields, checks
cyclotomic classes exactly using field arithmetic instead of expanding millions
of base blocks. For every 1-rotational auxiliary field, counts all ordinary
differences of the complete relative family.
"""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json


def prime_divisors(n):
    divisors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            divisors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        divisors.append(n)
    return divisors


class Field:
    """Polynomial-basis arithmetic; coefficients are encoded in base p."""

    def __init__(self, certificate):
        self.p = certificate['p']
        self.degree = certificate['k']
        self.q = certificate['q']
        self.modulus = certificate['modulus']
        assert prime_divisors(self.p) == [self.p]
        assert self.q == self.p ** self.degree
        if self.degree > 1:
            assert len(self.modulus) == self.degree + 1
            assert self.modulus[-1] == 1
        self.factors = prime_divisors(self.q - 1)
        candidate = certificate['scalar_generator']
        if not self.is_primitive(candidate):
            candidate = next(x for x in range(2, self.q) if self.is_primitive(x))
        self.generator = candidate
        # An element of order q-1 in this q-element quotient ring shows that
        # every nonzero element is a unit. This also proves irreducibility.
        assert self.is_primitive(self.generator)
        self.w = certificate['w']
        assert self.w != 1 and self.power(self.w, 3) == 1
        self.w_powers = [1, self.w, self.mul(self.w, self.w)]

    def digits(self, value):
        result = []
        for _ in range(self.degree):
            result.append(value % self.p)
            value //= self.p
        assert value == 0
        return result

    def encode(self, coefficients):
        result = 0
        for coefficient in reversed(coefficients):
            result = result * self.p + coefficient % self.p
        return result

    def add(self, x, y):
        if self.degree == 1:
            return (x + y) % self.p
        return self.encode([a + b for a, b in zip(self.digits(x), self.digits(y))])

    def sub(self, x, y):
        if self.degree == 1:
            return (x - y) % self.p
        return self.encode([a - b for a, b in zip(self.digits(x), self.digits(y))])

    def mul(self, x, y):
        if self.degree == 1:
            return x * y % self.p
        a, b = self.digits(x), self.digits(y)
        product = [0] * (2 * self.degree - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                product[i + j] += ai * bj
        for i in range(len(product) - 1, self.degree - 1, -1):
            coefficient = product[i] % self.p
            for j in range(self.degree):
                product[i - self.degree + j] -= coefficient * self.modulus[j]
        return self.encode(product[:self.degree])

    def power(self, x, n):
        result = 1
        while n:
            if n & 1:
                result = self.mul(result, x)
            x = self.mul(x, x)
            n //= 2
        return result

    def is_primitive(self, x):
        return self.power(x, self.q - 1) == 1 and all(
            self.power(x, (self.q - 1) // r) != 1 for r in self.factors
        )

    def character(self, index):
        assert (self.q - 1) % index == 0
        exponent = (self.q - 1) // index
        root = self.power(self.generator, exponent)
        values = {self.power(root, i): i for i in range(index)}
        assert len(values) == index

        def chi(x):
            assert 0 < x < self.q
            return values[self.power(x, exponent)]

        return chi


def differences(field, m, block):
    """Use (t,x) for (t mod 5,x,t mod 3) if m=15, or (x,t) if m=3."""
    assert len(block) == len(set(block)) == 6
    return [
        ((b - a) % m, field.mul(field.w_powers[-a % 3], field.sub(y, x)))
        for (a, x), (b, y) in permutations(block, 2)
    ]


def verify_point_regular(certificate):
    field = Field(certificate)
    assert field.q % 60 == 1
    chi = field.character(30)
    assert chi(field.sub(0, 1)) == 0
    mixed = [(a, z) for a, x in enumerate(certificate['mixed_coordinates'])
             for z in (x, field.sub(0, x))]
    kernel = [(0, y) for y in certificate['kernel_coordinates']]
    d_mixed = differences(field, 3, mixed)
    d_kernel = differences(field, 3, kernel)
    for diff in (d_mixed, d_kernel):
        assert len(diff) == len(set(diff)) == 30
        assert all(z != 0 for _, z in diff)
        assert all((a, field.sub(0, z)) in diff for a, z in diff)
    mixed_classes = {a: Counter(chi(z) % 6 for b, z in d_mixed if b == a)
                     for a in range(3)}
    assert mixed_classes[1] == mixed_classes[2] == Counter({j: 2 for j in range(6)})
    assert len(mixed_classes[0]) == 3 and set(mixed_classes[0].values()) == {2}
    remaining = set(range(6)) - set(mixed_classes[0])
    target = {j: 2 for j in range(30) if j % 6 in remaining}
    assert Counter(chi(z) for _, z in d_kernel) == Counter(target)
    mixed_count = (field.q - 1) // 12
    kernel_count = (field.q - 1) // 60
    assert 30 * (mixed_count + kernel_count) == 3 * (field.q - 1)
    print(f"PR auxiliary F_{field.p}^{field.degree}: passed ({mixed_count + kernel_count} full base blocks)")


def expand_one_rotational(certificate):
    field = Field(certificate)
    e = certificate['e']
    scalars = sorted({field.power(x, e) for x in range(1, field.q)})
    assert len(scalars) == (field.q - 1) // e
    blocks = []
    if 'special' in certificate:
        representatives = [x for x in scalars if x < field.sub(0, x)]
        assert len(representatives) * 2 == len(scalars)
        for labels, coordinates in certificate['special']:
            B = [(t, z) for t, x in zip(labels, coordinates)
                 for z in (x, field.sub(0, x))]
            blocks.extend([(t, field.mul(s, z)) for t, z in B] for s in representatives)
        templates = certificate['generic']
    else:
        templates = zip(certificate['quotient'], certificate['y'])
    for labels, coordinates in templates:
        blocks.extend([(t, field.mul(s, y)) for t, y in zip(labels, coordinates)]
                      for s in scalars)
    return field, blocks


def verify_one_rotational(certificate):
    field, blocks = expand_one_rotational(certificate)
    result = Counter(g for block in blocks for g in differences(field, 15, block))
    expected = Counter({(t, x): 1 for t in range(15) for x in range(1, field.q)})
    assert result == expected
    assert 2 * len(blocks) == field.q - 1
    print(f"1R auxiliary F_{field.q}: passed ({len(blocks)} full base blocks)")
    return field, blocks


def verify_example_extension(certificate):
    """Use the paper's q=13 example and extend to q=169.

    Represent the additive group of F_169 by F_13^2. Check every partial
    difference of the resulting (G,Q,6,1) family, including the short block.
    """
    field, auxiliary = expand_one_rotational(certificate)
    p = field.q
    assert p == 13
    seed = [
        [(0,0,0),(0,6,2),(1,8,1),(2,10,1),(4,0,1),(4,7,1)],
        [(0,0,0),(0,7,0),(1,3,2),(2,9,1),(3,8,1),(3,11,2)],
        [(0,0,0),(0,9,2),(2,3,1),(3,7,2),(4,10,2),(4,11,2)],
        [(0,0,0),(1,1,2),(1,7,1),(1,11,2),(3,9,1),(4,1,1)],
        [(0,0,0),(1,10,2),(2,4,1),(2,10,0),(3,0,1),(3,11,1)],
        [(0,0,0),(2,1,2),(2,3,0),(2,4,0),(2,8,1),(3,5,0)],
        [(0,0,0),(1,7,2),(0,0,1),(1,8,0),(0,0,2),(1,11,1)],
    ]
    seed = [[(next(t for t in range(15) if t % 5 == c and t % 3 == a), x, 0)
             for c, x, a in B] for B in seed]
    lifted = [[(t, i * u % p, y) for i, (t, y) in enumerate(B)]
              for B in auxiliary for u in range(p)]
    result = Counter()
    for block in seed + lifted:
        delta = Counter()
        for (a, x, y), (b, v, z) in permutations(block, 2):
            multiplier = pow(field.w, -a % 3, p)
            delta[((b-a) % 15, multiplier*(v-x) % p, multiplier*(z-y) % p)] += 1
        # Compute the stabilizer by testing all possible left translations
        # carrying the first point of the block to a point of the block.
        a, x, y = block[0]
        stabilizer = 0
        for b, v, z in block:
            t = (b-a) % 15
            multiplier = pow(field.w, t % 3, p)
            u, r = (v-multiplier*x) % p, (z-multiplier*y) % p
            translated = {((t+c)%15, (u+multiplier*w)%p, (r+multiplier*s)%p)
                          for c, w, s in block}
            stabilizer += translated == set(block)
        assert all(v % stabilizer == 0 for v in delta.values())
        for g, v in delta.items():
            result[g] += v // stabilizer
    expected = Counter({(t, x, y): 1 for t in range(15) for x in range(p) for y in range(p)
                        if t % 3 != 0 or (x, y) != (0, 0)})
    assert result == expected
    print('1R S(2,6,2536) over C5 x (F_169 : C3): every partial difference passed')


def main():
    data = json.loads(Path(__file__).with_name('certificates.json').read_text())
    for certificate in data['point_regular_auxiliary']:
        verify_point_regular(certificate)
    for certificate in data['one_rotational_auxiliary']:
        verify_one_rotational(certificate)
    verify_example_extension(data['one_rotational_auxiliary'][0])
    print('All certificates passed.')


if __name__ == '__main__':
    main()
