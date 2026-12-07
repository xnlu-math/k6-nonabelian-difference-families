# Extensions and infinite families

The directories `all_q/` and `symmetry/` give the certificates and independent checkers for the complete spectrum
in Theorem 1.4: the $`(A \times (\mathbb{F}_q \rtimes \mathbb{Z}_3), A \times \mathbb{Z}_3, 6, 1)`$ difference families
with only full base blocks. With the recursive construction of Lemma 5.3 and Proposition 5.4, they give the infinite
families of Theorem 1.5 from the examples.

Run the following program to check the blocks of the two types $`B_r`$ and $`D_v`$, all the class conditions of
Lemmas 5.8–5.11, the exact Fourier sums, and the bounds on $`q`$ (the table in the proof of Proposition 5.12). It also
expands one difference family of Lemma 5.8, for $`q = 1021`$ (not printed in the paper), and counts every difference.

```sh
python3 verify_simple_constructions.py
```

The certificates in `all_q/` and `symmetry/` give explicit difference families, from cyclotomic constructions of a
similar kind, for every field below the bounds of Proposition 5.12. These are the following fields (proof of
Theorem 1.4; $`p^\delta`$ with $`\delta`$ the multiplicative order of $`p`$ modulo $`30/|A|`$).

| $`A`$ | Fields | Range | Number of fields |
|---|---|---|---:|
| trivial | primes $`q \equiv 1 \pmod{60}`$ | $`q < 20{,}952{,}263`$ | 82,858 |
| trivial | primes $`q \equiv 31 \pmod{60}`$ | $`q < 1{,}282{,}258`$ | 6,202 |
| trivial | $`q = p^\delta`$ with $`\delta > 1`$ | $`q < 20{,}952{,}263`$ | 238 |
| $`\mathbb{Z}_5`$ | primes $`q \equiv 7 \pmod{12}`$ | $`7 < q < 688{,}968`$ | 13,949 |
| $`\mathbb{Z}_5`$ | primes $`q \equiv 1 \pmod{12}`$ | $`q < 833{,}364`$ | 16,531 |
| $`\mathbb{Z}_5`$ | $`q = p^2`$ with $`p \equiv 5 \pmod 6`$ | $`q < 833{,}364`$ | 79 |
| $`\mathbb{Z}_5`$ | $`q = 49, 343`$ | | 2 |

In Lemmas 5.10 and 5.11, one choice of the primitive element gives $`[w]_6`$ equal to $`0`$ or $`2`$ throughout.

The certificates below give further explicitly verified difference families with only full base blocks.

- `certificates.json` contains the field models, multipliers and blocks of the nine point-regular
  difference families (trivial $`A`$) and the eleven 1-rotational difference families ($`A = \mathbb{Z}_5`$).
- `verify_certificates.py` checks the certificates using exact finite-field arithmetic and the
  Python standard library.

Run the verification from this directory with

```sh
python3 verify_certificates.py
```

A field element is encoded by its base-$`p`$ digits, with the coefficients of the monic polynomial
`modulus` listed in increasing degree order. The program verifies the field arithmetic and the
multiplier of order $`3`$. For the point-regular difference families, `mixed_coordinates` and
`kernel_coordinates` specify the blocks of the earlier index-6/index-30 construction, also used for exceptional
finite fields. The program checks all their ordinary differences and the cyclotomic class conditions, which verify
the full scalar development without enumerating the large difference families.

For the 1-rotational difference families, a label $`t`$ represents the pair $`(t \bmod 5, t \bmod 3)`$. The field
coordinates and labels specify the blocks before scalar multiplication. `e` is the index $`e`$ of the scalar subgroup
$`C_0^{(e)}`$ of the paper. Generic blocks are multiplied by all elements of $`C_0^{(e)}`$. For the sign-paired blocks
(the `special` entries for $`q = 49`$), one representative of each pair $`\lbrace m, -m \rbrace`$ in $`C_0^{(e)}`$ is used.
For $`q = 25`$, the polynomial model is $`\lambda^2 + \lambda + 1`$, as in the paper. The program expands these difference
families and verifies that each element outside $`\mathbb{Z}_5 \times \mathbb{Z}_3`$ (field coordinate $`0`$) occurs exactly once as
a difference.

The verifier additionally checks every partial difference in the 1-rotational $`S(2,6,2536)`$
over $`\mathbb{Z}_5 \times (\mathbb{F}_{169} \rtimes \mathbb{Z}_3)`$, obtained from the difference family of order 195
(Example A.17) by Lemma 5.3 and Proposition 5.4.
