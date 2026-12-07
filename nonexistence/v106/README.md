# 1-rotational $`S(2,6,76)`$ and $`S(2,6,106)`$: exhaustive searches

Proposition 6.4 of the paper gives independent nonexistence proofs for both orders. A 1-rotational
$`S(2,6,v)`$ corresponds to a $`(G,Q,6,1)`$ difference family with $`|G| = v-1`$ and $`|Q| = 5`$, using left development
and differences $`x^{-1}y`$ outside $`Q`$. By Theorem 1.1, the group must have a non-normal subgroup of order $`3`$.

- $`v = 76`$: the only candidate is SmallGroup(75,2) $`= \mathbb{Z}_5^2 \rtimes \mathbb{Z}_3`$. Its six subgroups of
  order $`5`$ form one automorphism orbit. The possible numbers $`(f,s)`$ of full and short base blocks are $`(2,1)`$ and
  $`(1,4)`$, by Corollary 2.6 and Lemma 3.3.
- $`v = 106`$: the only candidate is SmallGroup(105,1) $`= \mathbb{Z}_5 \times (\mathbb{Z}_7 \rtimes \mathbb{Z}_3)`$.
  Its subgroup of order $`5`$ is unique, and Corollary 2.6 forces $`(f,s) = (3,1)`$.

**Results:** Two independent searches give the same numbers of admissible base blocks (up to
translation) and find no exact cover in either case.

| $`v`$ | Method | Full blocks | Short blocks | Exact covers |
|---:|---|---:|---:|---:|
| 76 | `brute1r.c` | 98,700 | 250 | 0 |
| 76 | `gen1r.py` + `cover1r.c` | 98,700 | 250 | 0 |
| 106 | `brute1r.c` | 1,307,544 | 105 | 0 |
| 106 | `gen1r.py` + `cover1r.c` | 1,307,544 | 105 | 0 |

Method B tests every six-subset containing the identity and uses Algorithm X on the inverse-pair
classes. Method A constructs admissible blocks by a separate enumeration and searches for disjoint
sets of short blocks before completing them by full blocks. The 106 search was completed on
2026-10-25 (method B in five parts and method A in six parts). Both unsplit searches for 76 were
rerun on 2026-11-30, including all 16,108,764 six-subsets containing the identity in method B.

Reproduce the searches from this directory with SageMath, Python 3 and a C compiler.

```sh
sage tables1r.sage
cc -O3 -o brute1r brute1r.c
cc -O3 -o cover1r cover1r.c
./brute1r tab_75_2.txt hole_75_2.txt
python3 -I gen1r.py tables1r.json 75_2 rows_75_2.rows
./cover1r rows_75_2.rows
mkdir -p logs
sh run106.sh
```

`verify_1r.py tab.txt hole.txt log` develops the first solution printed by `brute1r` (in the control runs) together
with the blocks $`\lbrace \infty \rbrace \cup gQ`$ and checks that every pair of points lies in exactly one block.

The group tables, holes and row files are generated locally. The control search over $`\mathbb{Z}_{65}`$ ($`v = 66`$)
found 32,848 full blocks and no exact cover by both methods. Core splitting was checked against the
unsplit runs for $`v = 76`$.
