# The difference families and Steiner systems of the paper

| folder / file | contents |
|---|---|
| `paper/<v>.txt` | the design as printed in the paper: the group, `w`, the automorphisms `sigma` ($`\sigma`$, order 2), `mu` ($`\mu`$, order 3), and `theta` ($`\theta`$, order 4), the generator of the subgroup `Q` of order 5 (1-rotational designs), the rule of the lemma, and the printed lists (blocks, pairs `x y` for $`S(x,y)`$, rows) |
| `groups.sage` | the groups of the paper in the notation of the paper (SageMath; finite fields via `GF`) and `load_df(path)` for Sage users |
| `expand.sage` | computes all base blocks of each difference family from `paper/<v>.txt` and checks that every element of $`G \setminus N`$ occurs exactly once as a partial difference; writes `df/<v>.txt` |
| `df/<v>.txt` | all base blocks of the $`(G,N,6,1)`$ difference family, one $`G`$-orbit representative per line, in the notation of the paper |
| `develop.sage` | general: develops base blocks over a group into the blocks of the Steiner system (adding the blocks $`\lbrace \infty \rbrace \cup gQ`$ for 1-rotational designs) and checks it with SageMath (`IncidenceStructure.is_t_design`); writes `bibd/<v>.txt` |
| `bibd/<v>.txt` | the $`S(2,6,v)`$, one block per line as six point numbers in $`0, \ldots, v-1`$; `bibd/<v>_points.txt` gives the element of $`G`$ (or $`\infty`$) for each point number |
| `check_bibd.py` | checks the files `bibd/<v>.txt` without SageMath (Python 3, standard library): block sizes, number of blocks, every pair exactly once |
| `df/5146.txt` | all base blocks of the $`(G,Q,6,1)`$ difference family of the 1-rotational $`S(2,6,5146)`$ over $`\mathbb{Z}_5 \times (\mathbb{F}_{343} \rtimes \mathbb{Z}_3)`$ of Subsection 5.1 ($`q = 343`$), with $`\mathbb{F}_{343}`$ replaced by $`R = \mathbb{F}_7 \times \mathbb{F}_{49}`$ (Proposition 5.4) and $`x = (x_1, x_2 + x_3 i)`$ written as the digits $`x_1 x_2 x_3`$; it is not developed into `bibd/` (882,539 blocks) |
| `check_orbit_structure.sage` | for the six $`\alpha`$-invariant difference families over $`\mathbb{Z}_5 \times (\mathbb{F}_q \rtimes \mathbb{Z}_3)`$ ($`v = 376, 466, 646`$ with $`\alpha = \sigma`$ and $`v = 556, 736, 916`$ with $`\alpha = \theta`$), checks the stabilizers of the base blocks and that $`\Gamma = G \rtimes \langle \alpha \rangle`$ has $`(q+8)/3`$ or $`(q+17)/6`$ orbits, the smallest numbers allowed by Proposition 4.5 |
| `check_5146.py` | checks the construction for $`q = 343`$ in Subsection 5.1 without SageMath (Python 3, standard library): the relative difference family given by the five printed representatives, the construction of Lemma 5.3 from it and `df/736.txt`, which must give `df/5146.txt`, the difference family `df/5146.txt`, and the developed $`S(2,6,5146)`$ |

For compact presentations, `[compact-masters]` records `block` (the six points of a block), `orbit j` (the union of
the images of the listed set under the powers of $`\theta^j`$), or `short h g` (the right cosets $`\langle h\rangle`$ and
$`\langle h\rangle g`$). In order 651, `[short-pairs]` gives the coordinate pairs defining $`S(x,y)`$. In orders 891 and
826, `[projection-masters]` or `[projection-rows]` lists the second coordinates above
$`D = \lbrace 0,1,3,4,5,9 \rbrace`$, in that order, and `[T-masters]` or `[T-blocks]` lists the four elements of $`T_d`$,
in order $`d = 1, \ldots, 5`$.

The construction rule names `theta-orbits`, `theta-mu-rows`, `blocks+theta-images` and `blocks+tau-orbits` are
retained for compatibility with older data files. The automorphism formulas in the headers follow the notation of
the paper.

Usage (from this folder):

    sage expand.sage          # paper/ -> df/,  checks all 33 difference families
    sage develop.sage         # df/ -> bibd/,  checks all 33 Steiner systems with SageMath
    python3 check_bibd.py     # checks bibd/ without SageMath
    python3 check_5146.py     # checks q = 343 (Subsection 5.1) without SageMath, about 15 s

For Sage users: `load('groups.sage'); G, B, Q = load_df('df/856.txt')` gives the group (with `G.mul`,
`G.inv`, `G.elements()`), the base blocks, and the subgroup $`Q`$ (`None` for point-regular designs).

Orders: point-regular 111 (Example A.1), 201, 231, 291, 351, 381, 471, 621, 651, 711, 741, 831, 861, 891, 921, 981;
1-rotational 196, 286, 316, 376, 406, 466, 526, 556, 586, 646, 676, 736, 826, 856, 916, 946, 976.
In addition, `df/5146.txt` contains the 1-rotational $`S(2,6,5146)`$ of Subsection 5.1 ($`q = 343`$), which serves as
$`q_0 = 343`$ in Theorem 1.5 (ii). For the larger powers $`q = 7^n`$, $`n \ge 4`$, Theorem 1.5 (ii) is applied with
$`q_0 = 49`$ and $`q_1 = 7^{n-2}`$.
