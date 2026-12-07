# Difference families with only full base blocks: the remaining certificates

The files in this directory supply the certificates for Theorem 1.4. Together with the results for
$`q \equiv 1 \pmod{60}`$ and the nonexistence check at $`q = 7`$ in the sibling directory `all_q/`, they establish the
following exact spectrum for prime powers $`q \equiv 1 \pmod 3`$.

- For trivial $`A`$, an $`(A \times (\mathbb{F}_q \rtimes \mathbb{Z}_3), A \times \mathbb{Z}_3, 6, 1)`$ difference family
  with only full base blocks exists exactly when $`q \equiv 1 \pmod{30}`$.
- For $`A = \mathbb{Z}_5`$, it exists exactly when $`q \equiv 1 \pmod 6`$ and $`q > 7`$.

Run the independent verifier using Python 3:

    python3 verify_symmetry.py

The verifier recomputes the original numerical character-sum bounds, verifies all symbolic
class prescriptions, checks the prime-field certificates and the minimal proper prime powers, and
checks every exceptional construction by exact finite-field arithmetic. It also independently
enumerates the primes to establish coverage. The extensions to nonminimal prime powers are
proved by Lemma 5.3 and Proposition 5.4 in the paper. The class conditions of Lemmas 5.9–5.11 and the bounds in the
proof of Proposition 5.12 are checked by `../verify_simple_constructions.py`.

## Trivial $`A`$, $`q \equiv 31 \pmod{60}`$

The theoretical construction uses one ratio and three blocks, developed by representatives
of the cube-root subgroup in the scalar subgroup of index 10. The character-sum bound
covers $`q \ge 1{,}282{,}258`$.

- `pr31_certificates.csv` records $`(q,g,w,r,s,t)`$ for the 6,194 prime fields with the common-ratio construction.
- `pr31_exception_certificates.csv` records $`(q,g,w,r_1,s_1,r_2,s_2,r_3,s_3)`$ for seven primes using three separate
  ratios.
- `pr31_small_blocks.csv` records three explicit blocks for $`q = 31`$, with $`w = 25`$.

## $`A = \mathbb{Z}_5`$, $`q \equiv 1 \pmod 6`$

The geometric field-coordinate pattern is $`(1,-1,r,-r,r^2,-r^2)`$.
The transformations $`r \mapsto -r`$ and $`r \mapsto (r-1)/(r+1)`$ act on its four class
conditions. Using eight admissible tuples and the Cauchy–Schwarz inequality gives the uniform theoretical
bound $`q \ge 2{,}296{,}675`$. The exact Fourier bounds can be calculated with `geo_bounds.py`.

- `geo_orbit8_recipes.csv` gives the class prescriptions for $`q \equiv 7 \pmod{12}`$.
- `cubic_nonzero_recipes.csv` gives the mixed index-6/index-3 class prescriptions for $`q \equiv 1 \pmod{12}`$. The cubic
  prescriptions for the first two blocks are lifted to even indices of index 6 for the ratio, and the two scalar
  shifts are chosen with opposite parities.
- `recipes.py` reads these two tables.
- `one_r_prime_certificates.csv` records $`(q,g,w,r_1,r_2,r_3)`$ for 84,436 prime fields.
- `one_r_power_certificates.json` records the field models and ratios for the 123 minimal proper prime powers
  (116 geometric constructions, seven exceptions).
- `one_r_previous_exceptions.json` gives certificates for further fields, including $`q = 49`$ and $`q = 343`$.
- `one_r_new_exceptions.csv` gives the 107 additional exceptional constructions. Its initial seven entries in each
  row are $`(q,p,k,c_0,c_1,g,w)`$. For quadratic fields the polynomial is $`u^2 + c_1 u + c_0`$, and field coordinates
  are encoded as the base-$`p`$ coefficients. For $`q \equiv 7 \pmod{12}`$, the remaining entries are three six-tuples.
  For $`q \equiv 1 \pmod{12}`$, they are two triples for sign-paired blocks and two six-tuples.
- The proof uses only the exact certificates; the programs that found them are not included.

The full class-checking verification covers 84,580 prime fields and all 123 minimal proper prime powers below the
bound, plus $`q = 49`$ and $`q = 343`$.
