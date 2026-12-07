# Possible groups for the 41 orders of Section 6

For each order v < 1000 with v ≡ 21 (mod 30) (point-regular, |G| = v, N = 1) or v ≡ 16 (mod 30) (1-rotational,
|G| = v − 1, |N| = 5) for which some group has a non-normal subgroup of order 3, this file lists every group G of
order |G| that passes the necessary conditions of the paper, and marks the groups over which a design is known.

**A group is listed as possible** if at least one pair (f, s) passes all of the following:
- Corollary 2.6: 3f + s = t := (|G| − |N|)/10, s ≡ t (mod 3), s ≥ 1, and 2s ≤ ν(G), where ν(G) is the
  number of non-normal subgroups of order 3.
- Corollary 2.6: 30f ≥ |Z(G) \ N|. The bound used here holds for every choice of N, i.e. |Z(G)| − 5 if Z(G) has
  elements of order 5, and |Z(G)| − 1 otherwise.
- Lemma 3.3: s ≤ |G|/12 if 9 ∤ |G|, together with the exact count in its proof.

The values ν(G) and |Z(G)| were computed with GAP (`cand.g`, `cand_groups.txt`, `centres.txt` in
`github/possible_sf/`). Groups with ν(G) = 0, and all abelian groups, are impossible by Theorem 1.1 and are not
listed; the column "groups" gives how many groups of order |G| there are in total.

**Marks:**
- **✓ design**: a design is known over this group. The source is "this paper" (Tables 1 and 2; the SmallGroup ids were
  checked with GAP's IdGroup on the groups built from the design files) or a reference.
- **✗**: no design exists over this group (exhaustive search).
- no mark: possible, and no design is known over this group.

For the possible pairs (f, s) of each group see `possible_sf_pairs.md`.

## Summary

| v | type | \|G\| | groups | possible groups (SmallGroup ids) | known design over |
|---|---|---|---|---|---|
| 21 | PR | 21 | 2 | — | no S(2,6,21) exists |
| 81 | PR | 81 | 15 | 3, 7, 8, 9, 12, 13, 14 | ✗ none for every group (Proposition 6.3, exhaustive search) |
| 111 | PR | 111 | 2 | **1** | (111,1) [AG] (Handbook); this paper, Example A.1 |
| 171 | PR | 171 | 5 | **3**, **4** | (171,3) or (171,4) [AM] |
| 201 | PR | 201 | 2 | **1** | (201,1) this paper (Table 1) |
| 231 | PR | 231 | 2 | **1** | (231,1) this paper (Table 1) |
| 291 | PR | 291 | 2 | **1** | (291,1) this paper (Table 1) |
| 351 | PR | 351 | 14 | **3**, 4, 5, 8, 10, 12, 13 | (351,3) this paper (Table 1) |
| 381 | PR | 381 | 2 | **1** | (381,1) this paper (Table 1) |
| 441 | PR | 441 | 13 | 3, **9**, 10, 11, 12 | (441,9) [BHR2] |
| 471 | PR | 471 | 2 | **1** | (471,1) this paper (Table 1) |
| 621 | PR | 621 | 5 | **3** | (621,3) this paper (Table 1) |
| 651 | PR | 651 | 5 | 1, 2, **3**, 4 | (651,3) this paper (Table 1) |
| 711 | PR | 711 | 4 | **3** | (711,3) this paper (Table 1) |
| 741 | PR | 741 | 5 | 1, **2**, 3, 4 | (741,2) this paper (Table 1) |
| 831 | PR | 831 | 2 | **1** | (831,1) this paper (Table 1) |
| 861 | PR | 861 | 2 | **1** | (861,1) this paper (Table 1) |
| 891 | PR | 891 | 15 | 3, 7, 8, 9, **12**, 13, 14 | (891,12) this paper (Table 1) |
| 921 | PR | 921 | 2 | **1** | (921,1) this paper (Table 1) |
| 981 | PR | 981 | 5 | 3, **4** | (981,4) this paper (Table 1) |
| 76 | 1R | 75 | 3 | 2 | ✗ none for every group ([BHR1], exhaustive search) |
| 106 | 1R | 105 | 2 | 1 | ✗ none for every group (Proposition 6.4, exhaustive search) |
| 136 | 1R | 135 | 5 | **3**, **4** | (135,3) [BHR1], 11 designs; (135,4) Mills, see [BHR1] |
| 196 | 1R | 195 | 2 | **1** | (195,1) this paper (Table 2) |
| 226 | 1R | 225 | 6 | **5** | (225,5) [BHR2] |
| 286 | 1R | 285 | 2 | **1** | (285,1) this paper (Table 2) |
| 316 | 1R | 315 | 4 | **3** | (315,3) this paper (Table 2) |
| 376 | 1R | 375 | 7 | 2, **6** | (375,6) this paper (Table 2) |
| 406 | 1R | 405 | 16 | 3, 6, 7, 8, 9, 10, 12, 13, 14, **15** | (405,15) this paper (Table 2) |
| 466 | 1R | 465 | 4 | 1, **3** | (465,3) this paper (Table 2) |
| 526 | 1R | 525 | 6 | **1**, 3, 4, 5 | (525,1) this paper (Table 2) |
| 556 | 1R | 555 | 2 | **1** | (555,1) this paper (Table 2) |
| 586 | 1R | 585 | 4 | **3** | (585,3) this paper (Table 2) |
| 646 | 1R | 645 | 2 | **1** | (645,1) this paper (Table 2) |
| 676 | 1R | 675 | 17 | 3, 4, 8, 9, 11, **12**, 14, 15, 16 | (675,12) this paper (Table 2) |
| 736 | 1R | 735 | 6 | 1, 3, **4**, 5 | (735,4) this paper (Table 2) |
| 826 | 1R | 825 | 5 | **4** | (825,4) this paper (Table 2) |
| 856 | 1R | 855 | 5 | 3, **4** | (855,4) this paper (Table 2) |
| 916 | 1R | 915 | 4 | 1, **3** | (915,3) this paper (Table 2) |
| 946 | 1R | 945 | 13 | 3, 4, 5, 7, 8, 10, 11, **12** | (945,12) this paper (Table 2) |
| 976 | 1R | 975 | 6 | 1, 3, **4**, 5 | (975,4) this paper (Table 2) |

## Details by order

Groups of order |G| with 0 < ν(G) that fail the conditions are listed with "impossible".

### v = 21 (PR, |G| = 21, t = 2; 2 groups of order 21)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (21,1) | C7 : C3 | 7 | 1 | none | impossible (Lemma 3.3) |

### v = 81 (PR, |G| = 81, t = 8; 15 groups of order 81)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (81,3) | (C9 x C3) : C3 | 9 | 9 | 2..2 (step 3) | ✗ no design (exhaustive search) |
| (81,7) | (C3 x C3 x C3) : C3 | 21 | 3 | 2..5 (step 3) | ✗ no design (exhaustive search) |
| (81,8) | (C9 x C3) : C3 | 12 | 3 | 2..5 (step 3) | ✗ no design (exhaustive search) |
| (81,9) | (C9 x C3) : C3 | 30 | 3 | 2..5 (step 3) | ✗ no design (exhaustive search) |
| (81,12) | C3 x ((C3 x C3) : C3) | 36 | 9 | 2..5 (step 3) | ✗ no design (exhaustive search) |
| (81,13) | C3 x (C9 : C3) | 9 | 9 | 2..2 (step 3) | ✗ no design (exhaustive search) |
| (81,14) | (C9 x C3) : C3 | 12 | 9 | 2..5 (step 3) | ✗ no design (exhaustive search) |

### v = 111 (PR, |G| = 111, t = 11; 2 groups of order 111)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (111,1) | C37 : C3 | 37 | 1 | 2..8 (step 3) | ✓ design: [AG] (Handbook); this paper, Example A.1 |

### v = 171 (PR, |G| = 171, t = 17; 5 groups of order 171)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (171,3) | C19 : C9 | 19 | 1 | 2..8 (step 3) | ✓ design: [AM], over (171,3) or (171,4) |
| (171,4) | C3 x (C19 : C3) | 57 | 3 | 2..14 (step 3) | ✓ design: [AM], over (171,3) or (171,4) |

The point-regular S(2,6,171) of [AM] is over one of the groups (171,3), (171,4); the paper (Section 6) names both.

### v = 201 (PR, |G| = 201, t = 20; 2 groups of order 201)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (201,1) | C67 : C3 | 67 | 1 | 2..14 (step 3) | ✓ design: this paper (Table 1) |

### v = 231 (PR, |G| = 231, t = 23; 2 groups of order 231)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (231,1) | C11 x (C7 : C3) | 7 | 11 | 2..2 (step 3) | ✓ design: this paper (Table 1) |

### v = 291 (PR, |G| = 291, t = 29; 2 groups of order 291)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (291,1) | C97 : C3 | 97 | 1 | 2..23 (step 3) | ✓ design: this paper (Table 1) |

### v = 351 (PR, |G| = 351, t = 35; 14 groups of order 351)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (351,3) | C9 x (C13 : C3) | 39 | 9 | 2..17 (step 3) | ✓ design: this paper (Table 1) |
| (351,4) | C13 : (C9 : C3) | 39 | 3 | 2..17 (step 3) |  |
| (351,5) | C13 : (C9 : C3) | 39 | 3 | 2..17 (step 3) |  |
| (351,8) | C13 : ((C3 x C3) : C3) | 120 | 3 | 2..32 (step 3) |  |
| (351,10) | C13 x ((C3 x C3) : C3) | 12 | 39 | 2..5 (step 3) |  |
| (351,12) | (C3 x C3 x C3) : C13 | 13 | 1 | 2..5 (step 3) |  |
| (351,13) | C3 x C3 x (C13 : C3) | 117 | 9 | 2..32 (step 3) |  |

### v = 381 (PR, |G| = 381, t = 38; 2 groups of order 381)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (381,1) | C127 : C3 | 127 | 1 | 2..29 (step 3) | ✓ design: this paper (Table 1) |

### v = 441 (PR, |G| = 441, t = 44; 13 groups of order 441)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (441,3) | C3 x (C49 : C3) | 147 | 3 | 2..41 (step 3) |  |
| (441,9) | (C7 : C3) x (C7 : C3) | 112 | 1 | 2..44 (step 3) | ✓ design: [BHR2] |
| (441,10) | C21 x (C7 : C3) | 21 | 21 | 2..8 (step 3) |  |
| (441,11) | C3 x ((C7 x C7) : C3) | 147 | 3 | 2..41 (step 3) |  |
| (441,12) | C3 x ((C7 x C7) : C3) | 147 | 3 | 2..41 (step 3) |  |

### v = 471 (PR, |G| = 471, t = 47; 2 groups of order 471)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (471,1) | C157 : C3 | 157 | 1 | 2..38 (step 3) | ✓ design: this paper (Table 1) |

### v = 621 (PR, |G| = 621, t = 62; 5 groups of order 621)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (621,3) | C23 x ((C3 x C3) : C3) | 12 | 69 | 2..5 (step 3) | ✓ design: this paper (Table 1) |

### v = 651 (PR, |G| = 651, t = 65; 5 groups of order 651)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (651,1) | C31 x (C7 : C3) | 7 | 31 | 2..2 (step 3) |  |
| (651,2) | C7 x (C31 : C3) | 31 | 7 | 2..14 (step 3) |  |
| (651,3) | C7 : (C31 : C3) | 217 | 1 | 2..53 (step 3) | ✓ design: this paper (Table 1) |
| (651,4) | C7 : (C31 : C3) | 217 | 1 | 2..53 (step 3) |  |

### v = 711 (PR, |G| = 711, t = 71; 4 groups of order 711)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (711,3) | C3 x (C79 : C3) | 237 | 3 | 2..68 (step 3) | ✓ design: this paper (Table 1) |

### v = 741 (PR, |G| = 741, t = 74; 5 groups of order 741)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (741,1) | C19 x (C13 : C3) | 13 | 19 | 2..5 (step 3) |  |
| (741,2) | C13 x (C19 : C3) | 19 | 13 | 2..8 (step 3) | ✓ design: this paper (Table 1) |
| (741,3) | C13 : (C19 : C3) | 247 | 1 | 2..59 (step 3) |  |
| (741,4) | C13 : (C19 : C3) | 247 | 1 | 2..59 (step 3) |  |

### v = 831 (PR, |G| = 831, t = 83; 2 groups of order 831)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (831,1) | C277 : C3 | 277 | 1 | 2..68 (step 3) | ✓ design: this paper (Table 1) |

### v = 861 (PR, |G| = 861, t = 86; 2 groups of order 861)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (861,1) | C41 x (C7 : C3) | 7 | 41 | 2..2 (step 3) | ✓ design: this paper (Table 1) |

Only one group is possible; the forced numbers are (f, s) = (28, 2), and they are realized in this paper (Table 1).

### v = 891 (PR, |G| = 891, t = 89; 15 groups of order 891)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (891,3) | C11 x ((C9 x C3) : C3) | 9 | 99 | 2..2 (step 3) |  |
| (891,7) | C11 x ((C3 x C3 x C3) : C3) | 21 | 33 | 2..8 (step 3) |  |
| (891,8) | C11 x ((C9 x C3) : C3) | 12 | 33 | 2..5 (step 3) |  |
| (891,9) | C11 x ((C9 x C3) : C3) | 30 | 33 | 2..14 (step 3) |  |
| (891,12) | C33 x ((C3 x C3) : C3) | 36 | 99 | 2..17 (step 3) | ✓ design: this paper (Table 1) |
| (891,13) | C33 x (C9 : C3) | 9 | 99 | 2..2 (step 3) |  |
| (891,14) | C11 x ((C9 x C3) : C3) | 12 | 99 | 2..5 (step 3) |  |

### v = 921 (PR, |G| = 921, t = 92; 2 groups of order 921)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (921,1) | C307 : C3 | 307 | 1 | 2..74 (step 3) | ✓ design: this paper (Table 1) |

### v = 981 (PR, |G| = 981, t = 98; 5 groups of order 981)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (981,3) | C109 : C9 | 109 | 1 | 2..53 (step 3) |  |
| (981,4) | C3 x (C109 : C3) | 327 | 3 | 2..95 (step 3) | ✓ design: this paper (Table 1) |

### v = 76 (1R, |G| = 75, t = 7; 3 groups of order 75)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (75,2) | (C5 x C5) : C3 | 25 | 1 | 1..4 (step 3) | ✗ no design (exhaustive search) |

### v = 106 (1R, |G| = 105, t = 10; 2 groups of order 105)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (105,1) | C5 x (C7 : C3) | 7 | 5 | 1..1 (step 3) | ✗ no design (exhaustive search) |

### v = 136 (1R, |G| = 135, t = 13; 5 groups of order 135)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (135,3) | C5 x ((C3 x C3) : C3) | 12 | 15 | 1..4 (step 3) | ✓ design: [BHR1], 11 designs |
| (135,4) | C5 x (C9 : C3) | 3 | 15 | 1..1 (step 3) | ✓ design: Mills, see [BHR1] |

### v = 196 (1R, |G| = 195, t = 19; 2 groups of order 195)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (195,1) | C5 x (C13 : C3) | 13 | 5 | 1..4 (step 3) | ✓ design: this paper (Table 2) |

### v = 226 (1R, |G| = 225, t = 22; 6 groups of order 225)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (225,5) | C3 x ((C5 x C5) : C3) | 75 | 3 | 1..19 (step 3) | ✓ design: [BHR2] |

### v = 286 (1R, |G| = 285, t = 28; 2 groups of order 285)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (285,1) | C5 x (C19 : C3) | 19 | 5 | 1..7 (step 3) | ✓ design: this paper (Table 2) |

### v = 316 (1R, |G| = 315, t = 31; 4 groups of order 315)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (315,3) | C15 x (C7 : C3) | 21 | 15 | 1..10 (step 3) | ✓ design: this paper (Table 2) |

### v = 376 (1R, |G| = 375, t = 37; 7 groups of order 375)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (375,2) | ((C5 x C5) : C5) : C3 | 25 | 5 | 1..10 (step 3) |  |
| (375,6) | C5 x ((C5 x C5) : C3) | 25 | 5 | 1..10 (step 3) | ✓ design: this paper (Table 2) |

### v = 406 (1R, |G| = 405, t = 40; 16 groups of order 405)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (405,3) | C5 x ((C9 x C3) : C3) | 9 | 45 | 1..4 (step 3) |  |
| (405,6) | C5 x (C27 : C3) | 3 | 45 | 1..1 (step 3) |  |
| (405,7) | C5 x ((C3 x C3 x C3) : C3) | 21 | 15 | 1..10 (step 3) |  |
| (405,8) | C5 x ((C9 x C3) : C3) | 12 | 15 | 1..4 (step 3) |  |
| (405,9) | C5 x ((C9 x C3) : C3) | 30 | 15 | 1..13 (step 3) |  |
| (405,10) | C5 x (C3 . ((C3 x C3) : C3) = (C3 x C3) . (C3 x C3)) | 3 | 15 | 1..1 (step 3) |  |
| (405,12) | C15 x ((C3 x C3) : C3) | 36 | 45 | 1..16 (step 3) |  |
| (405,13) | C15 x (C9 : C3) | 9 | 45 | 1..4 (step 3) |  |
| (405,14) | C5 x ((C9 x C3) : C3) | 12 | 45 | 1..4 (step 3) |  |
| (405,15) | (C3 x C3 x C3 x C3) : C5 | 40 | 1 | 1..19 (step 3) | ✓ design: this paper (Table 2) |

### v = 466 (1R, |G| = 465, t = 46; 4 groups of order 465)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (465,1) | C31 : C15 | 31 | 1 | 1..13 (step 3) |  |
| (465,3) | C5 x (C31 : C3) | 31 | 5 | 1..13 (step 3) | ✓ design: this paper (Table 2) |

### v = 526 (1R, |G| = 525, t = 52; 6 groups of order 525)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (525,1) | C25 x (C7 : C3) | 7 | 25 | 1..1 (step 3) | ✓ design: this paper (Table 2) |
| (525,3) | C5 x C5 x (C7 : C3) | 7 | 25 | 1..1 (step 3) |  |
| (525,4) | C7 x ((C5 x C5) : C3) | 25 | 7 | 1..10 (step 3) |  |
| (525,5) | (C5 x C5) : (C7 : C3) | 175 | 1 | 1..40 (step 3) |  |

### v = 556 (1R, |G| = 555, t = 55; 2 groups of order 555)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (555,1) | C5 x (C37 : C3) | 37 | 5 | 1..16 (step 3) | ✓ design: this paper (Table 2) |

### v = 586 (1R, |G| = 585, t = 58; 4 groups of order 585)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (585,3) | C15 x (C13 : C3) | 39 | 15 | 1..19 (step 3) | ✓ design: this paper (Table 2) |

### v = 646 (1R, |G| = 645, t = 64; 2 groups of order 645)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (645,1) | C5 x (C43 : C3) | 43 | 5 | 1..19 (step 3) | ✓ design: this paper (Table 2) |

### v = 676 (1R, |G| = 675, t = 67; 17 groups of order 675)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (675,3) | C25 x ((C3 x C3) : C3) | 12 | 75 | 1..4 (step 3) |  |
| (675,4) | C25 x (C9 : C3) | 3 | 75 | 1..1 (step 3) |  |
| (675,8) | C9 x ((C5 x C5) : C3) | 75 | 9 | 1..37 (step 3) |  |
| (675,9) | (C5 x C5) : (C9 : C3) | 75 | 3 | 1..37 (step 3) |  |
| (675,11) | (C5 x C5) : (C9 : C3) | 3 | 3 | 1..1 (step 3) |  |
| (675,12) | (C5 x C5) : ((C3 x C3) : C3) | 228 | 3 | 1..64 (step 3) | ✓ design: this paper (Table 2) |
| (675,14) | C5 x C5 x ((C3 x C3) : C3) | 12 | 75 | 1..4 (step 3) |  |
| (675,15) | C5 x C5 x (C9 : C3) | 3 | 75 | 1..1 (step 3) |  |
| (675,16) | C3 x C3 x ((C5 x C5) : C3) | 225 | 9 | 1..64 (step 3) |  |

### v = 736 (1R, |G| = 735, t = 73; 6 groups of order 735)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (735,1) | C5 x (C49 : C3) | 49 | 5 | 1..22 (step 3) |  |
| (735,3) | C35 x (C7 : C3) | 7 | 35 | 1..1 (step 3) |  |
| (735,4) | C5 x ((C7 x C7) : C3) | 49 | 5 | 1..22 (step 3) | ✓ design: this paper (Table 2) |
| (735,5) | C5 x ((C7 x C7) : C3) | 49 | 5 | 1..22 (step 3) |  |

### v = 826 (1R, |G| = 825, t = 82; 5 groups of order 825)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (825,4) | C11 x ((C5 x C5) : C3) | 25 | 11 | 1..10 (step 3) | ✓ design: this paper (Table 2) |

### v = 856 (1R, |G| = 855, t = 85; 5 groups of order 855)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (855,3) | C5 x (C19 : C9) | 19 | 5 | 1..7 (step 3) |  |
| (855,4) | C15 x (C19 : C3) | 57 | 15 | 1..28 (step 3) | ✓ design: this paper (Table 2) |

### v = 916 (1R, |G| = 915, t = 91; 4 groups of order 915)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (915,1) | C61 : C15 | 61 | 1 | 1..28 (step 3) |  |
| (915,3) | C5 x (C61 : C3) | 61 | 5 | 1..28 (step 3) | ✓ design: this paper (Table 2) |

### v = 946 (1R, |G| = 945, t = 94; 13 groups of order 945)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (945,3) | C45 x (C7 : C3) | 21 | 45 | 1..10 (step 3) |  |
| (945,4) | C5 x (C7 : (C9 : C3)) | 21 | 15 | 1..10 (step 3) |  |
| (945,5) | C5 x (C7 : (C9 : C3)) | 21 | 15 | 1..10 (step 3) |  |
| (945,7) | C5 x (C7 : (C9 : C3)) | 3 | 15 | 1..1 (step 3) |  |
| (945,8) | C5 x (C7 : ((C3 x C3) : C3)) | 66 | 15 | 1..31 (step 3) |  |
| (945,10) | C35 x ((C3 x C3) : C3) | 12 | 105 | 1..4 (step 3) |  |
| (945,11) | C35 x (C9 : C3) | 3 | 105 | 1..1 (step 3) |  |
| (945,12) | C3 x C15 x (C7 : C3) | 63 | 45 | 1..31 (step 3) | ✓ design: this paper (Table 2) |

### v = 976 (1R, |G| = 975, t = 97; 6 groups of order 975)

| SmallGroup | structure | ν(G) | \|Z(G)\| | possible s | mark |
|---|---|---|---|---|---|
| (975,1) | C25 x (C13 : C3) | 13 | 25 | 1..4 (step 3) |  |
| (975,3) | C5 x C5 x (C13 : C3) | 13 | 25 | 1..4 (step 3) |  |
| (975,4) | C13 x ((C5 x C5) : C3) | 25 | 13 | 1..10 (step 3) | ✓ design: this paper (Table 2) |
| (975,5) | (C5 x C5) : (C13 : C3) | 325 | 1 | 1..79 (step 3) |  |

