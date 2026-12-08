# Difference families of block size 6 over non-abelian groups: data and programs

This repository accompanies the paper *Difference families of block size 6 over non-abelian groups*,
[arXiv:2612.11212](https://arxiv.org/abs/2612.11212).
Theorem and section numbers refer to the paper. It contains (1) the designs and a program that checks them,
(2) the programs for the non-existence results, (3) the computation of the possible numbers $`(f,s)`$ of
short and full base blocks, and (4) the check of the automorphisms of odd prime order with Lemmas B.1 and B.2 (the table is `automorphisms/odd_automorphisms_table.md`). The programs used to search for the designs and certificates are not included.

| folder | contents |
|---|---|
| `designs/` | all 33 designs of the paper (the 32 new designs and the point-regular $`S(2,6,111)`$ of Example A.1): as printed in the paper (`paper/`), all base blocks of the difference families (`df/`), and the Steiner systems $`S(2,6,v)`$ as lists of blocks (`bibd/`); SageMath programs that compute and check them (`expand.sage`, `develop.sage`) and a checker for the block lists that needs no SageMath (`check_bibd.py`); in addition, the base blocks of the 1-rotational $`S(2,6,5146)`$ of Subsection 5.1 ($`q = 343`$), built from Example A.34 with the checker `check_5146.py`; see `designs/README.md` |
| `extensions/` | Theorems 1.4 and 1.5 (the recursive construction of Section 5): certificates for the difference families with only full base blocks, the nonexistence check for $`(A,q) = (\mathbb{Z}_5, 7)`$, and exact verification of the constructions in Section 5 |
| `possible_sf/` | the possible numbers $`(f,s)`$ of short and full base blocks (`possible_sf_pairs.md`) and the possible groups for each of the 41 orders of Section 6, with the groups that carry a known design marked (`possible_groups.md`); `cand.g` (GAP) computes $`\nu(G)`$ (`cand_groups.txt`), `centres.g` the centres (`centres.txt`), `design_groups.txt` the SmallGroup ids of the 32 designs; `sf.py` lists the pairs $`(f,s)`$ allowed by Corollary 2.6 and Lemma 3.3 for each group, `sf2.py` adds the bound on the centre from Corollary 2.6, and both check that the pairs of the known designs pass; `python3 mkgroups.py` (which uses them) rebuilds `possible_groups.md` |
| `automorphisms/` | `odd_automorphisms.sage` (GAP in SageMath): for each group of Section 4 and each odd prime $`p`$ dividing $`\vert \mathrm{Aut}(G) \vert`$, which classes of automorphisms of order $`p`$ fixing $`N`$ are excluded by Lemmas B.1 and B.2 (Appendix B of the paper; table in `odd_automorphisms_table.md`); output in `odd_automorphisms_output.txt` |
| `nonexistence/v61` | Supplementary independent computer checks of the known nonexistence of point-regular and 1-rotational $`S(2,6,61)`$, cited in Section 6 |
| `nonexistence/v81` | Proposition 6.3: no point-regular $`S(2,6,81)`$ over the seven groups of order 81 with $`\nu(G) \ge 4`$ |
| `nonexistence/v106` | Proposition 6.4: no 1-rotational $`S(2,6,76)`$ or $`S(2,6,106)`$ over the respective candidate groups |
| `nonexistence/q25_theta` | Remark after the proof of Proposition 4.5 (Appendix B): no $`\theta`$-invariant $`(G,Q,6,1)`$ difference family over $`\mathbb{Z}_5 \times (\mathbb{F}_{25} \rtimes \mathbb{Z}_3)`$ |

The full automorphism groups of the 32 developed Steiner systems are computed in `automorphisms/full_automorphisms.py`
using Traces (the `dreadnaut` command from nauty/Traces). The SageMath script `automorphisms/full_automorphisms.sage`
verifies the candidate groups by their generators and compares their orders with the computed full-group orders.
The SageMath script also has a native Sage graph-automorphism backend. Run the following commands from `automorphisms/`.

    python3 full_automorphisms.py --jobs 6
    sage full_automorphisms.sage --order-file full_automorphisms_orders.txt
    sage full_automorphisms.sage --backend sage 861

The exact orders and the verified group descriptions are in `full_automorphisms_orders.txt` and `full_automorphisms_output.txt`.
The SageMath script without `--order-file` recomputes the group orders before checking the generators.

Each non-existence result was obtained by two independent programs (v61: `exact.py` and `brute.py`; v81: `brute81.c`
and `gen81.py` + `cover81.c`; v76 and v106: `brute1r.c` and `gen1r.py` + `cover1r.c`), which produce the same catalogues of
admissible blocks and find no exact cover. The $`q = 25`$ search (`decide.c`) has so far been run by one program only.

Requirements: SageMath (version 10.9 was used) for `*.sage`, GAP (included in SageMath) for `*.g`, Python 3
(standard library) and a C compiler (`cc -O3 x.c -o x`) for the non-existence programs. Group tables, row files and binaries are not stored; the drivers (`run*.sh`) and the
READMEs in the folders say how to regenerate them.

License: MIT (see `LICENSE`). To cite these data and programs, cite the paper (see `CITATION.cff`).
