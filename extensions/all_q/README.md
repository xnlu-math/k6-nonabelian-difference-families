# Difference families with only full base blocks for $`q \equiv 1 \pmod{60}`$ (trivial $`A`$)

These certificates prove the finite part of Theorem 1.4 for trivial $`A`$ and $`q \equiv 1 \pmod{60}`$. The character-sum
bounds in its proof cover the fields with $`q \ge 20{,}952{,}263`$.

Run the independent verifier from this directory with the Python standard library:

    python3 verify_all_pr.py

It checks the original numerical character-sum constants, verifies coverage of every prime $`q \equiv 1 \pmod{60}`$
below the bound (82,858 fields), and checks the 279 minimal proper prime powers $`p^d`$, where $`d`$ is the multiplicative
order of $`p`$ modulo 60. The other prime powers follow from Lemma 5.3 and Proposition 5.4. The class conditions of
Lemma 5.8 and the bounds in the proof of Proposition 5.12 are checked by `../verify_simple_constructions.py`.

- `pr_prime_certificates.csv`: $`q, g, w, r, v, s`$. The mixed block uses $`x_a = s r^a`$, and the second block has field
  coordinates $`\langle w \rangle`$ and $`v \langle w \rangle`$. A zero $`r`$ or $`v`$ indicates an exceptional construction.
- `pr_exception_certificates.csv`: $`q, g, w, x_0, x_1, x_2, y_0, \ldots, y_5`$ for the original index-6/index-30
  construction. For $`q = 541`$, use $`w = 129`$, $`(x_0,x_1,x_2) = (2,6,70)`$, and $`v = 525`$ in the two-cube-root-orbit
  construction.
- `pr_power_certificates.json`: field models and corresponding parameters for the minimal proper prime powers.
- `pr_power_exception_certificates.json`: alternative index-6/index-30 constructions for the indicated fields.
- `pr_w_orbit_certificates.json`: alternative constructions for $`q = 121`$ and $`361`$. Develop the listed blocks by
  representatives of $`\langle w \rangle`$ in the subgroup of index 40. The verifier expands these blocks and counts
  every difference.

The proof uses only the exact certificates, which the verifier checks with exact finite-field arithmetic. The programs
that found the certificates are not included.

## The 1-rotational difference families ($`A = \mathbb{Z}_5`$) for $`q \equiv 13 \pmod{24}`$

An alternative index-4 construction for this congruence class applies by the character-sum estimate for
$`q \ge 7{,}938{,}049`$. The file `one_r_index4_certificates.csv` gives $`q`$, $`g`$, $`w`$, and the two six-tuples of field
coordinates for every admissible prime below the bound (67,010 primes). Run

    python3 verify_1r_index4.py

to check coverage and all ordinary difference classes independently. Lemma 5.3 and Proposition 5.4 extend the
prime-field result to all odd powers of these primes.

## The excluded field $`q = 7`$

For $`A = \mathbb{Z}_5`$ and $`q = 7`$, the 45 inverse pairs outside $`A \times \mathbb{Z}_3`$ would have to be partitioned
into three sets of size 15. Every admissible block has six distinct field coordinates. In `check_q7.c`, translate one
point to the identity, choose the missing nonzero field coordinate, and exhaust the remaining five $`\mathbb{Z}_{15}`$
coordinates. This gives 564,120 admissible normalized blocks and 93,996 distinct inverse-difference masks. There are
no three pairwise disjoint masks covering all 45 inverse pairs. The independent program `search_q7.c` instead
translates the missing field coordinate to zero and normalizes the $`\mathbb{Z}_5`$ coordinate of the point with field
coordinate one. It gives the same 93,996 masks and finds no partition.

Compile each with a C compiler, for example `cc -O3 check_q7.c -o check_q7`, and run the executable.
