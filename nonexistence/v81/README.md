# Point-regular $`S(2,6,81)`$: exhaustive search (Proposition 6.3 of the paper)

A point-regular $`S(2,6,81)`$ over $`G`$ is a $`(G,6,1)`$ difference family (left development, differences
$`x^{-1}y`$) with $`f`$ full and $`s`$ short base blocks, $`3f+s = 8`$ (40 classes $`\lbrace d,d^{-1} \rbrace`$; full blocks
cover 15, short blocks $`H \cup Hb`$ with $`|H| = 3`$ cover 5). All 15 groups of order 81 were searched, by two
independent methods.

| file | role |
|---|---|
| `verify_groups.sage` | verifies the explicit semidirect product descriptions, GAP identifiers, and subgroup counts of the seven groups listed in the proof |
| `tables81.sage` | writes `tables81.json` and `tab_<name>.txt` ($`n`$, identity, $`n \times n`$ table) for SmallGroup(81,1..15), $`\mathbb{Z}_{31}`$, SmallGroup(111,1) |
| `brute81.c` | method B: tests all 24,040,016 six-subsets containing 1, keeps admissible blocks (each difference exactly $`s`$ times, $`s`$ = stabilizer order) up to translation, then counts all exact covers with Algorithm X (bitmasks, branch on the lowest uncovered class) |
| `gen81.py` | method A, catalogue: full blocks grown point by point with distinct differences, short blocks as unions of cosets of subgroups of order 2, 3, 6 |
| `cover81.c` | method A, search: chooses pairwise disjoint short blocks first, then splits the remaining classes into full blocks (full blocks indexed by lowest class, last one by hash lookup); counts all covers. Suited to $`f \le 2`$ |
| `compare81.py` | compares the logs of methods A and B (catalogue sizes and numbers of exact covers) for the 15 groups |
| `verify_sol.py` | develops the "first solution" of a brute81 log and checks every pair exactly once |
| `quotient81.py`, `quotient9_all.py` | projections to quotients $`G/N`$ (not needed for the proof; see below) |
| `run81.sh`, `runA.sh` | drivers (6 local cores); logs in `logs/`, row files in `rows/` (large, regenerable) |

Regenerate: `cc -O3 -o brute81 brute81.c` (likewise `cover81`, `dlx`), then
`python3 -I gen81.py tables81.json 81_<i> rows/81_<i>.rows` and `./cover81 rows/81_<i>.rows`
(about 1 GB of row files in total for the 15 groups and 111_1; deleted after the run).

`dlx.c` (randomized DLX) was the first search stage of method A; it was stopped because it needs
several hours per group, and replaced by `cover81.c`.

## Results (2026-10-25)

Both methods give identical catalogues and no exact cover for any group:

| $`i`$ | full | short | covers |  | $`i`$ | full | short | covers |
|---|---|---|---|---|---|---|---|---|
| 1 | 789372 | 0 | 0 | | 9 | 685017 | 351 | 0 |
| 2 | 835920 | 0 | 0 | | 10 | 447525 | 27 | 0 |
| 3 | 624510 | 81 | 0 | | 11 | 946080 | 0 | 0 |
| 4 | 504630 | 0 | 0 | | 12 | 921780 | 324 | 0 |
| 5 | 825552 | 0 | 0 | | 13 | 556308 | 81 | 0 |
| 6 | 509166 | 27 | 0 | | 14 | 560196 | 108 | 0 |
| 7 | 589275 | 216 | 0 | | 15 | 1381536 | 0 | 0 |
| 8 | 513459 | 135 | 0 | | | | | |

Controls: $`\mathbb{Z}_{31}`$ (10 planar difference sets up to translation, both methods find 10 covers);
SmallGroup(111,1) $`= \mathbb{Z}_{37} \rtimes \mathbb{Z}_3`$ (both catalogues: 5,635,008 full and 666 short blocks;
brute81 finds a point-regular $`S(2,6,111)`$ with $`(f,s) = (3,2)`$, `verify_sol.py` checks all pairs of its 407 blocks,
and cover81 restricted to its two short blocks finds exactly that cover).

Hand reductions (not needed by the computation): groups without a non-normal subgroup of order 3
($`i = 1,2,4,5,11,15`$) have $`s = 0`$, impossible; $`i = 6,10`$ have $`\nu(G) = 3`$, so $`s \le 1`$ (Corollary 2.6); $`(f,s) = (0,8)`$
is impossible since central differences never occur in short blocks (Lemma 2.5). Quotient projections:
$`i = 3`$ fails already on a cyclic quotient $`\mathbb{Z}_9`$ (even with arbitrary 6-multisets as full-block images);
$`(f,s) = (1,5)`$ fails for $`i = 7,8,9`$ on $`G/Z(G)`$ (order 27, catalogue images); the profile $`(f,s) = (2,2)`$ for
$`i = 7,8,9,12,13,14`$ passes every quotient of order 9 and 27, so no quotient argument settles it.
