# Point-regular and 1-rotational $`S(2,6,61)`$: computer check

These are supplementary independent checks of the known nonexistence results cited in Section 6.
For the point-regular case see K. Chen and L. Zhu, *Des. Codes Cryptogr.* 15 (1998), 167–173.
For the 1-rotational case see T. Banakh, I. Hetman, and A. Ravsky, arXiv:2507.16009, Example 2.1.

- `g60.sage`: necessary conditions over the 13 groups of order 60; only $`A_5`$ and $`\mathbb{Z}_5 \times A_4`$ survive.
- `tables.sage`: writes `tables.json` (multiplication tables of $`\mathbb{Z}_{61}`$, $`A_5`$, $`\mathbb{Z}_5 \times A_4`$, and $`N`$).
- `exact.py tables.json <Z61|A5|C5xA4>`: exhaustive search (admissible blocks up to translation, then exact cover). All three give 0 solutions.
- `brute.py tables.json <A5|C5xA4>`: independent block generation over all 6-subsets; it agrees with `exact.py` ($`A_5`$: 4 full + 130 short; $`\mathbb{Z}_5 \times A_4`$: 624 full + 72 short).
- Solver controls: it finds the $`(31,6,1)`$ difference set, and $`(\mathrm{AGL}(1,7),\mathbb{Z}_7,6,1)`$ difference families with stabilizers of order 2 and 6.
