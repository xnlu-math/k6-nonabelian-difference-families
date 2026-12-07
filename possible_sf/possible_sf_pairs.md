# Possible pairs (f, s) for the 41 orders of Section 6

Here s and f are the numbers of short and full base blocks of the (G,N,6,1) difference family of a point-regular
(PR, N = 1, |G| = v) or 1-rotational (1R, |N| = 5, |G| = v − 1) S(2,6,v), for the 41 orders v < 1000 with
v ≡ 21 or 16 (mod 30) for which some group of order |G| has a non-normal subgroup of order 3 (Section 6 of the paper; the largest possible s for each order is at the end of this file).
Result numbers refer to the current version of the paper.

## 1. Where the pairs come from

Every pair below follows from results that are already in the paper, together with one GAP computation:

1. **Corollary 2.6:** 30f + 10s = |G| − |N|, that is, 3f + s = t with t = (|G| − |N|)/10. Hence s ≡ t (mod 3),
   and f = (t − s)/3 ≥ 0.
2. **Theorem 1.1:** s ≥ 1, because |G| ≢ |N| (mod 30). So s ≡ 2 (mod 3) for PR (s ≥ 2), and
   s ≡ 1 (mod 3) for 1R (s ≥ 1).
3. **Corollary 2.6:** 2s ≤ ν(G), where ν(G) is the number of non-normal subgroups of order 3.
4. **Lemma 3.3:** if 9 ∤ |G|, then s ≤ |G|/12.
4a. **Corollary 2.6 (last inequality):** central elements never occur in a short block, so 30f ≥ |Z(G) \ N|. The lists use the
   bound that holds for every choice of N: |Z(G) \ N| ≥ |Z(G)| − 5 if Z(G) has elements of order 5 (Q may be
   central), and |Z(G)| − 1 otherwise. It removes the pairs with f = 0 for the groups with nontrivial centre; its only
   effect on the largest s of an order is 81: 8 → 5, 171: 17 → 14, 226: 22 → 19, 351: 35 → 32, 676: 67 → 64,
   711: 71 → 68, 981: 98 → 95. For 441 the pair (0,44) survives over (Z7 ⋊ Z3)², whose centre is trivial.
5. **The values ν(G)** for all groups of each order come from the SmallGroups library of GAP (`cand.g`,
   output `cand_groups.txt`). By Lemma 3.1, ν(G) is half the number of non-central elements of order 3.
   Groups with ν(G) too small for the least possible s (ν < 4 for PR, ν < 2 for 1R) admit no pair and are not listed.

So, for a group G of order |G|, the possible pairs are exactly
  **s ≡ t (mod 3), 1 ≤ s ≤ s_max(G), f = (t − s)/3**, where s_max(G) = min(t, ⌊ν(G)/2⌋, and ⌊|G|/12⌋ if 9 ∤ |G|, and t − 3⌈|Z(G)∖N|/30⌉).
The pairs of an order are the union over its groups. The only exception is the exact count in the proof of Lemma 3.3, which removes the single pair (f, s) = (3, 43) over SmallGroup(525,5); this does not change the pairs of the order 525.

## 2. Summary

"s" gives the range of s over all groups of the order (step 3), and "#" is the number of possible pairs (union over
the groups).

| v | type | \|G\| | t = 3f+s | groups SmallGroup(\|G\|, i) with ν | s | # | realized (f,s) / status |
|---|---|---|---|---|---|---|---|
| 21 | PR | 21 | 2 | 1 (ν=7) | none | 0 | no S(2,6,21) exists |
| 81 | PR | 81 | 8 | 3 (ν=9), 7 (ν=21), 8 (ν=12), 9 (ν=30), 12 (ν=36), 13 (ν=9), 14 (ν=12) | 2..5 step 3 | 2 | none (Prop 6.3, search) |
| 111 | PR | 111 | 11 | 1 (ν=37) | 2..8 step 3 | 3 | exists [AB, AG]; (f,s) not recorded here |
| 171 | PR | 171 | 17 | 3 (ν=19), 4 (ν=57) | 2..14 step 3 | 5 | exists [AM]; (f,s) not recorded here |
| 201 | PR | 201 | 20 | 1 (ν=67) | 2..14 step 3 | 5 | (2,14) over (201,1), Table 1 |
| 231 | PR | 231 | 23 | 1 (ν=7) | 2..2 step 3 | 1 | (7,2) over (231,1), Table 1 |
| 291 | PR | 291 | 29 | 1 (ν=97) | 2..23 step 3 | 8 | (3,20) over (291,1), Table 1 |
| 351 | PR | 351 | 35 | 3 (ν=39), 4 (ν=39), 5 (ν=39), 8 (ν=120), 10 (ν=12), 12 (ν=13), 13 (ν=117) | 2..32 step 3 | 11 | (11,2) over (351,3), Table 1 |
| 381 | PR | 381 | 38 | 1 (ν=127) | 2..29 step 3 | 10 | (4,26) over (381,1), Table 1 |
| 441 | PR | 441 | 44 | 3 (ν=147), 9 (ν=112), 10 (ν=21), 11 (ν=147), 12 (ν=147) | 2..44 step 3 | 15 | (12,8) over (441,9), [BHR2] |
| 471 | PR | 471 | 47 | 1 (ν=157) | 2..38 step 3 | 13 | (11,14) over (471,1), Table 1 |
| 621 | PR | 621 | 62 | 3 (ν=12) | 2..5 step 3 | 2 | (20,2) over (621,3), Table 1 |
| 651 | PR | 651 | 65 | 1 (ν=7), 2 (ν=31), 3 (ν=217), 4 (ν=217) | 2..53 step 3 | 18 | (7,44) over (651,3), Table 1 |
| 711 | PR | 711 | 71 | 3 (ν=237) | 2..68 step 3 | 23 | (22,5) over (711,3), Table 1 |
| 741 | PR | 741 | 74 | 1 (ν=13), 2 (ν=19), 3 (ν=247), 4 (ν=247) | 2..59 step 3 | 20 | (23,5) over (741,2), Table 1 |
| 831 | PR | 831 | 83 | 1 (ν=277) | 2..68 step 3 | 23 | (10,53) over (831,1), Table 1 |
| 861 | PR | 861 | 86 | 1 (ν=7) | 2..2 step 3 | 1 | (28,2) over (861,1), Table 1 |
| 891 | PR | 891 | 89 | 3 (ν=9), 7 (ν=21), 8 (ν=12), 9 (ν=30), 12 (ν=36), 13 (ν=9), 14 (ν=12) | 2..17 step 3 | 6 | (29,2) over (891,12), Table 1 |
| 921 | PR | 921 | 92 | 1 (ν=307) | 2..74 step 3 | 25 | (19,35) over (921,1), Table 1 |
| 981 | PR | 981 | 98 | 3 (ν=109), 4 (ν=327) | 2..95 step 3 | 32 | (30,8) over (981,4), Table 1 |
| 76 | 1R | 75 | 7 | 2 (ν=25) | 1..4 step 3 | 2 | none ([BHR1], search) |
| 106 | 1R | 105 | 10 | 1 (ν=7) | 1..1 step 3 | 1 | none (Prop 6.4, search) |
| 136 | 1R | 135 | 13 | 3 (ν=12), 4 (ν=3) | 1..4 step 3 | 2 | (4,1) over (135,3), [BHR1], 11 designs; (4,1) over (135,4), Mills, see [BHR1] |
| 196 | 1R | 195 | 19 | 1 (ν=13) | 1..4 step 3 | 2 | (6,1) over (195,1), Table 2 |
| 226 | 1R | 225 | 22 | 5 (ν=75) | 1..19 step 3 | 7 | (4,10) over (225,5), [BHR2] |
| 286 | 1R | 285 | 28 | 1 (ν=19) | 1..7 step 3 | 3 | (8,4) over (285,1), Table 2 |
| 316 | 1R | 315 | 31 | 3 (ν=21) | 1..10 step 3 | 4 | (9,4) over (315,3), Table 2 |
| 376 | 1R | 375 | 37 | 2 (ν=25), 6 (ν=25) | 1..10 step 3 | 4 | (11,4) over (375,6), Table 2 |
| 406 | 1R | 405 | 40 | 3 (ν=9), 6 (ν=3), 7 (ν=21), 8 (ν=12), 9 (ν=30), 10 (ν=3), 12 (ν=36), 13 (ν=9), 14 (ν=12), 15 (ν=40) | 1..19 step 3 | 7 | (12,4) over (405,15), Table 2 |
| 466 | 1R | 465 | 46 | 1 (ν=31), 3 (ν=31) | 1..13 step 3 | 5 | (14,4) over (465,3), Table 2 |
| 526 | 1R | 525 | 52 | 1 (ν=7), 3 (ν=7), 4 (ν=25), 5 (ν=175) | 1..40 step 3 | 14 | (17,1) over (525,1), Table 2 |
| 556 | 1R | 555 | 55 | 1 (ν=37) | 1..16 step 3 | 6 | (15,10) over (555,1), Table 2 |
| 586 | 1R | 585 | 58 | 3 (ν=39) | 1..19 step 3 | 7 | (18,4) over (585,3), Table 2 |
| 646 | 1R | 645 | 64 | 1 (ν=43) | 1..19 step 3 | 7 | (20,4) over (645,1), Table 2 |
| 676 | 1R | 675 | 67 | 3 (ν=12), 4 (ν=3), 8 (ν=75), 9 (ν=75), 11 (ν=3), 12 (ν=228), 14 (ν=12), 15 (ν=3), 16 (ν=225) | 1..64 step 3 | 22 | (8,43) over (675,12), Table 2 |
| 736 | 1R | 735 | 73 | 1 (ν=49), 3 (ν=7), 4 (ν=49), 5 (ν=49) | 1..22 step 3 | 8 | (21,10) over (735,4), Table 2 |
| 826 | 1R | 825 | 82 | 4 (ν=25) | 1..10 step 3 | 4 | (27,1) over (825,4), Table 2 |
| 856 | 1R | 855 | 85 | 3 (ν=19), 4 (ν=57) | 1..28 step 3 | 10 | (28,1) over (855,4), Table 2 |
| 916 | 1R | 915 | 91 | 1 (ν=61), 3 (ν=61) | 1..28 step 3 | 10 | (27,10) over (915,3), Table 2 |
| 946 | 1R | 945 | 94 | 3 (ν=21), 4 (ν=21), 5 (ν=21), 7 (ν=3), 8 (ν=66), 10 (ν=12), 11 (ν=3), 12 (ν=63) | 1..31 step 3 | 11 | (26,16) over (945,12), Table 2 |
| 976 | 1R | 975 | 97 | 1 (ν=13), 3 (ν=13), 4 (ν=25), 5 (ν=325) | 1..79 step 3 | 27 | (29,10) over (975,4), Table 2 |

## 3. Details by order

For each group: ν(G), |Z(G)|, the bound on f from Corollary 2.6, the largest possible s and the number of pairs;
then the union of the possible pairs (f,s) and the known designs.

### v = 21 (PR, |G| = 21, |N| = 1, 3f + s = 2, 9 ∤ |G|: s ≤ 1 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (21,1) | C7 : C3 | 7 | 1 | 0 | — | 0 |

Possible pairs (f,s): **none**.

Realized: no S(2,6,21) exists.

### v = 81 (PR, |G| = 81, |N| = 1, 3f + s = 8, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (81,3) | (C9 x C3) : C3 | 9 | 9 | 1 | 2 | 1 |
| (81,7) | (C3 x C3 x C3) : C3 | 21 | 3 | 1 | 5 | 2 |
| (81,8) | (C9 x C3) : C3 | 12 | 3 | 1 | 5 | 2 |
| (81,9) | (C9 x C3) : C3 | 30 | 3 | 1 | 5 | 2 |
| (81,12) | C3 x ((C3 x C3) : C3) | 36 | 9 | 1 | 5 | 2 |
| (81,13) | C3 x (C9 : C3) | 9 | 9 | 1 | 2 | 1 |
| (81,14) | (C9 x C3) : C3 | 12 | 9 | 1 | 5 | 2 |

Possible pairs (f,s): (2,2), (1,5).

Realized: none (Prop 6.3, search).

### v = 111 (PR, |G| = 111, |N| = 1, 3f + s = 11, 9 ∤ |G|: s ≤ 9 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (111,1) | C37 : C3 | 37 | 1 | 0 | 8 | 3 |

Possible pairs (f,s): (3,2), (2,5), (1,8).

Realized: (2,5) over (111,1), Example A.1 of the paper (an S(2,6,111) is also given in [AG]).

### v = 171 (PR, |G| = 171, |N| = 1, 3f + s = 17, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (171,3) | C19 : C9 | 19 | 1 | 0 | 8 | 3 |
| (171,4) | C3 x (C19 : C3) | 57 | 3 | 1 | 14 | 5 |

Possible pairs (f,s): (5,2), (4,5), (3,8), (2,11), (1,14).

Realized: exists [AM]; (f,s) not recorded here.

### v = 201 (PR, |G| = 201, |N| = 1, 3f + s = 20, 9 ∤ |G|: s ≤ 16 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (201,1) | C67 : C3 | 67 | 1 | 0 | 14 | 5 |

Possible pairs (f,s): (6,2), (5,5), (4,8), (3,11), (2,14).

Realized: (2,14) over (201,1), Table 1.

### v = 231 (PR, |G| = 231, |N| = 1, 3f + s = 23, 9 ∤ |G|: s ≤ 19 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (231,1) | C11 x (C7 : C3) | 7 | 11 | 1 | 2 | 1 |

Possible pairs (f,s): (7,2).

Realized: (7,2) over (231,1), Table 1.

### v = 291 (PR, |G| = 291, |N| = 1, 3f + s = 29, 9 ∤ |G|: s ≤ 24 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (291,1) | C97 : C3 | 97 | 1 | 0 | 23 | 8 |

Possible pairs (f,s): (9,2), (8,5), (7,8), (6,11), (5,14), (4,17), (3,20), (2,23).

Realized: (3,20) over (291,1), Table 1.

### v = 351 (PR, |G| = 351, |N| = 1, 3f + s = 35, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (351,3) | C9 x (C13 : C3) | 39 | 9 | 1 | 17 | 6 |
| (351,4) | C13 : (C9 : C3) | 39 | 3 | 1 | 17 | 6 |
| (351,5) | C13 : (C9 : C3) | 39 | 3 | 1 | 17 | 6 |
| (351,8) | C13 : ((C3 x C3) : C3) | 120 | 3 | 1 | 32 | 11 |
| (351,10) | C13 x ((C3 x C3) : C3) | 12 | 39 | 2 | 5 | 2 |
| (351,12) | (C3 x C3 x C3) : C13 | 13 | 1 | 0 | 5 | 2 |
| (351,13) | C3 x C3 x (C13 : C3) | 117 | 9 | 1 | 32 | 11 |

Possible pairs (f,s): (11,2), (10,5), (9,8), (8,11), (7,14), (6,17), (5,20), (4,23), (3,26), (2,29), (1,32).

Realized: (11,2) over (351,3), Table 1.

### v = 381 (PR, |G| = 381, |N| = 1, 3f + s = 38, 9 ∤ |G|: s ≤ 31 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (381,1) | C127 : C3 | 127 | 1 | 0 | 29 | 10 |

Possible pairs (f,s): (12,2), (11,5), (10,8), (9,11), (8,14), (7,17), (6,20), (5,23), (4,26), (3,29).

Realized: (4,26) over (381,1), Table 1.

### v = 441 (PR, |G| = 441, |N| = 1, 3f + s = 44, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (441,3) | C3 x (C49 : C3) | 147 | 3 | 1 | 41 | 14 |
| (441,9) | (C7 : C3) x (C7 : C3) | 112 | 1 | 0 | 44 | 15 |
| (441,10) | C21 x (C7 : C3) | 21 | 21 | 1 | 8 | 3 |
| (441,11) | C3 x ((C7 x C7) : C3) | 147 | 3 | 1 | 41 | 14 |
| (441,12) | C3 x ((C7 x C7) : C3) | 147 | 3 | 1 | 41 | 14 |

Possible pairs (f,s): (14,2), (13,5), (12,8), (11,11), (10,14), (9,17), (8,20), (7,23), (6,26), (5,29), (4,32), (3,35), (2,38), (1,41), (0,44).

Realized: (12,8) over (441,9), [BHR2].

### v = 471 (PR, |G| = 471, |N| = 1, 3f + s = 47, 9 ∤ |G|: s ≤ 39 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (471,1) | C157 : C3 | 157 | 1 | 0 | 38 | 13 |

Possible pairs (f,s): (15,2), (14,5), (13,8), (12,11), (11,14), (10,17), (9,20), (8,23), (7,26), (6,29), (5,32), (4,35), (3,38).

Realized: (11,14) over (471,1), Table 1.

### v = 621 (PR, |G| = 621, |N| = 1, 3f + s = 62, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (621,3) | C23 x ((C3 x C3) : C3) | 12 | 69 | 3 | 5 | 2 |

Possible pairs (f,s): (20,2), (19,5).

Realized: (20,2) over (621,3), Table 1.

### v = 651 (PR, |G| = 651, |N| = 1, 3f + s = 65, 9 ∤ |G|: s ≤ 54 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (651,1) | C31 x (C7 : C3) | 7 | 31 | 1 | 2 | 1 |
| (651,2) | C7 x (C31 : C3) | 31 | 7 | 1 | 14 | 5 |
| (651,3) | C7 : (C31 : C3) | 217 | 1 | 0 | 53 | 18 |
| (651,4) | C7 : (C31 : C3) | 217 | 1 | 0 | 53 | 18 |

Possible pairs (f,s): (21,2), (20,5), (19,8), (18,11), (17,14), (16,17), (15,20), (14,23), (13,26), (12,29), (11,32), (10,35), (9,38), (8,41), (7,44), (6,47), (5,50), (4,53).

Realized: (7,44) over (651,3), Table 1.

### v = 711 (PR, |G| = 711, |N| = 1, 3f + s = 71, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (711,3) | C3 x (C79 : C3) | 237 | 3 | 1 | 68 | 23 |

Possible pairs (f,s): (23,2), (22,5), (21,8), (20,11), (19,14), (18,17), (17,20), (16,23), (15,26), (14,29), (13,32), (12,35), (11,38), (10,41), (9,44), (8,47), (7,50), (6,53), (5,56), (4,59), (3,62), (2,65), (1,68).

Realized: (22,5) over (711,3), Table 1.

### v = 741 (PR, |G| = 741, |N| = 1, 3f + s = 74, 9 ∤ |G|: s ≤ 61 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (741,1) | C19 x (C13 : C3) | 13 | 19 | 1 | 5 | 2 |
| (741,2) | C13 x (C19 : C3) | 19 | 13 | 1 | 8 | 3 |
| (741,3) | C13 : (C19 : C3) | 247 | 1 | 0 | 59 | 20 |
| (741,4) | C13 : (C19 : C3) | 247 | 1 | 0 | 59 | 20 |

Possible pairs (f,s): (24,2), (23,5), (22,8), (21,11), (20,14), (19,17), (18,20), (17,23), (16,26), (15,29), (14,32), (13,35), (12,38), (11,41), (10,44), (9,47), (8,50), (7,53), (6,56), (5,59).

Realized: (23,5) over (741,2), Table 1.

### v = 831 (PR, |G| = 831, |N| = 1, 3f + s = 83, 9 ∤ |G|: s ≤ 69 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (831,1) | C277 : C3 | 277 | 1 | 0 | 68 | 23 |

Possible pairs (f,s): (27,2), (26,5), (25,8), (24,11), (23,14), (22,17), (21,20), (20,23), (19,26), (18,29), (17,32), (16,35), (15,38), (14,41), (13,44), (12,47), (11,50), (10,53), (9,56), (8,59), (7,62), (6,65), (5,68).

Realized: (10,53) over (831,1), Table 1.

### v = 861 (PR, |G| = 861, |N| = 1, 3f + s = 86, 9 ∤ |G|: s ≤ 71 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (861,1) | C41 x (C7 : C3) | 7 | 41 | 2 | 2 | 1 |

Possible pairs (f,s): (28,2).

Realized: (28,2) over (861,1), Table 1.

### v = 891 (PR, |G| = 891, |N| = 1, 3f + s = 89, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (891,3) | C11 x ((C9 x C3) : C3) | 9 | 99 | 4 | 2 | 1 |
| (891,7) | C11 x ((C3 x C3 x C3) : C3) | 21 | 33 | 2 | 8 | 3 |
| (891,8) | C11 x ((C9 x C3) : C3) | 12 | 33 | 2 | 5 | 2 |
| (891,9) | C11 x ((C9 x C3) : C3) | 30 | 33 | 2 | 14 | 5 |
| (891,12) | C33 x ((C3 x C3) : C3) | 36 | 99 | 4 | 17 | 6 |
| (891,13) | C33 x (C9 : C3) | 9 | 99 | 4 | 2 | 1 |
| (891,14) | C11 x ((C9 x C3) : C3) | 12 | 99 | 4 | 5 | 2 |

Possible pairs (f,s): (29,2), (28,5), (27,8), (26,11), (25,14), (24,17).

Realized: (29,2) over (891,12), Table 1.

### v = 921 (PR, |G| = 921, |N| = 1, 3f + s = 92, 9 ∤ |G|: s ≤ 76 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (921,1) | C307 : C3 | 307 | 1 | 0 | 74 | 25 |

Possible pairs (f,s): (30,2), (29,5), (28,8), (27,11), (26,14), (25,17), (24,20), (23,23), (22,26), (21,29), (20,32), (19,35), (18,38), (17,41), (16,44), (15,47), (14,50), (13,53), (12,56), (11,59), (10,62), (9,65), (8,68), (7,71), (6,74).

Realized: (19,35) over (921,1), Table 1.

### v = 981 (PR, |G| = 981, |N| = 1, 3f + s = 98, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (981,3) | C109 : C9 | 109 | 1 | 0 | 53 | 18 |
| (981,4) | C3 x (C109 : C3) | 327 | 3 | 1 | 95 | 32 |

Possible pairs (f,s): (32,2), (31,5), (30,8), (29,11), (28,14), (27,17), (26,20), (25,23), (24,26), (23,29), (22,32), (21,35), (20,38), (19,41), (18,44), (17,47), (16,50), (15,53), (14,56), (13,59), (12,62), (11,65), (10,68), (9,71), (8,74), (7,77), (6,80), (5,83), (4,86), (3,89), (2,92), (1,95).

Realized: (30,8) over (981,4), Table 1.

### v = 76 (1R, |G| = 75, |N| = 5, 3f + s = 7, 9 ∤ |G|: s ≤ 6 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (75,2) | (C5 x C5) : C3 | 25 | 1 | 0 | 4 | 2 |

Possible pairs (f,s): (2,1), (1,4).

Realized: none ([BHR1], search).

### v = 106 (1R, |G| = 105, |N| = 5, 3f + s = 10, 9 ∤ |G|: s ≤ 8 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (105,1) | C5 x (C7 : C3) | 7 | 5 | 0 | 1 | 1 |

Possible pairs (f,s): (3,1).

Realized: none (Prop 6.4, search).

### v = 136 (1R, |G| = 135, |N| = 5, 3f + s = 13, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (135,3) | C5 x ((C3 x C3) : C3) | 12 | 15 | 1 | 4 | 2 |
| (135,4) | C5 x (C9 : C3) | 3 | 15 | 1 | 1 | 1 |

Possible pairs (f,s): (4,1), (3,4).

Realized: (4,1) over (135,3), [BHR1], 11 designs; (4,1) over (135,4), Mills, see [BHR1].

### v = 196 (1R, |G| = 195, |N| = 5, 3f + s = 19, 9 ∤ |G|: s ≤ 16 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (195,1) | C5 x (C13 : C3) | 13 | 5 | 0 | 4 | 2 |

Possible pairs (f,s): (6,1), (5,4).

Realized: (6,1) over (195,1), Table 2.

### v = 226 (1R, |G| = 225, |N| = 5, 3f + s = 22, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (225,5) | C3 x ((C5 x C5) : C3) | 75 | 3 | 1 | 19 | 7 |

Possible pairs (f,s): (7,1), (6,4), (5,7), (4,10), (3,13), (2,16), (1,19).

Realized: (4,10) over (225,5), [BHR2].

### v = 286 (1R, |G| = 285, |N| = 5, 3f + s = 28, 9 ∤ |G|: s ≤ 23 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (285,1) | C5 x (C19 : C3) | 19 | 5 | 0 | 7 | 3 |

Possible pairs (f,s): (9,1), (8,4), (7,7).

Realized: (8,4) over (285,1), Table 2.

### v = 316 (1R, |G| = 315, |N| = 5, 3f + s = 31, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (315,3) | C15 x (C7 : C3) | 21 | 15 | 1 | 10 | 4 |

Possible pairs (f,s): (10,1), (9,4), (8,7), (7,10).

Realized: (9,4) over (315,3), Table 2.

### v = 376 (1R, |G| = 375, |N| = 5, 3f + s = 37, 9 ∤ |G|: s ≤ 31 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (375,2) | ((C5 x C5) : C5) : C3 | 25 | 5 | 0 | 10 | 4 |
| (375,6) | C5 x ((C5 x C5) : C3) | 25 | 5 | 0 | 10 | 4 |

Possible pairs (f,s): (12,1), (11,4), (10,7), (9,10).

Realized: (11,4) over (375,6), Table 2.

### v = 406 (1R, |G| = 405, |N| = 5, 3f + s = 40, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (405,3) | C5 x ((C9 x C3) : C3) | 9 | 45 | 2 | 4 | 2 |
| (405,6) | C5 x (C27 : C3) | 3 | 45 | 2 | 1 | 1 |
| (405,7) | C5 x ((C3 x C3 x C3) : C3) | 21 | 15 | 1 | 10 | 4 |
| (405,8) | C5 x ((C9 x C3) : C3) | 12 | 15 | 1 | 4 | 2 |
| (405,9) | C5 x ((C9 x C3) : C3) | 30 | 15 | 1 | 13 | 5 |
| (405,10) | C5 x (C3 . ((C3 x C3) : C3) = (C3 x C3) . (C3 x C3)) | 3 | 15 | 1 | 1 | 1 |
| (405,12) | C15 x ((C3 x C3) : C3) | 36 | 45 | 2 | 16 | 6 |
| (405,13) | C15 x (C9 : C3) | 9 | 45 | 2 | 4 | 2 |
| (405,14) | C5 x ((C9 x C3) : C3) | 12 | 45 | 2 | 4 | 2 |
| (405,15) | (C3 x C3 x C3 x C3) : C5 | 40 | 1 | 0 | 19 | 7 |

Possible pairs (f,s): (13,1), (12,4), (11,7), (10,10), (9,13), (8,16), (7,19).

Realized: (12,4) over (405,15), Table 2.

### v = 466 (1R, |G| = 465, |N| = 5, 3f + s = 46, 9 ∤ |G|: s ≤ 38 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (465,1) | C31 : C15 | 31 | 1 | 0 | 13 | 5 |
| (465,3) | C5 x (C31 : C3) | 31 | 5 | 0 | 13 | 5 |

Possible pairs (f,s): (15,1), (14,4), (13,7), (12,10), (11,13).

Realized: (14,4) over (465,3), Table 2.

### v = 526 (1R, |G| = 525, |N| = 5, 3f + s = 52, 9 ∤ |G|: s ≤ 43 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (525,1) | C25 x (C7 : C3) | 7 | 25 | 1 | 1 | 1 |
| (525,3) | C5 x C5 x (C7 : C3) | 7 | 25 | 1 | 1 | 1 |
| (525,4) | C7 x ((C5 x C5) : C3) | 25 | 7 | 1 | 10 | 4 |
| (525,5) | (C5 x C5) : (C7 : C3) | 175 | 1 | 0 | 40 | 14 |

Possible pairs (f,s): (17,1), (16,4), (15,7), (14,10), (13,13), (12,16), (11,19), (10,22), (9,25), (8,28), (7,31), (6,34), (5,37), (4,40).

Realized: (17,1) over (525,1), Table 2.

### v = 556 (1R, |G| = 555, |N| = 5, 3f + s = 55, 9 ∤ |G|: s ≤ 46 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (555,1) | C5 x (C37 : C3) | 37 | 5 | 0 | 16 | 6 |

Possible pairs (f,s): (18,1), (17,4), (16,7), (15,10), (14,13), (13,16).

Realized: (15,10) over (555,1), Table 2.

### v = 586 (1R, |G| = 585, |N| = 5, 3f + s = 58, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (585,3) | C15 x (C13 : C3) | 39 | 15 | 1 | 19 | 7 |

Possible pairs (f,s): (19,1), (18,4), (17,7), (16,10), (15,13), (14,16), (13,19).

Realized: (18,4) over (585,3), Table 2.

### v = 646 (1R, |G| = 645, |N| = 5, 3f + s = 64, 9 ∤ |G|: s ≤ 53 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (645,1) | C5 x (C43 : C3) | 43 | 5 | 0 | 19 | 7 |

Possible pairs (f,s): (21,1), (20,4), (19,7), (18,10), (17,13), (16,16), (15,19).

Realized: (20,4) over (645,1), Table 2.

### v = 676 (1R, |G| = 675, |N| = 5, 3f + s = 67, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (675,3) | C25 x ((C3 x C3) : C3) | 12 | 75 | 3 | 4 | 2 |
| (675,4) | C25 x (C9 : C3) | 3 | 75 | 3 | 1 | 1 |
| (675,8) | C9 x ((C5 x C5) : C3) | 75 | 9 | 1 | 37 | 13 |
| (675,9) | (C5 x C5) : (C9 : C3) | 75 | 3 | 1 | 37 | 13 |
| (675,11) | (C5 x C5) : (C9 : C3) | 3 | 3 | 1 | 1 | 1 |
| (675,12) | (C5 x C5) : ((C3 x C3) : C3) | 228 | 3 | 1 | 64 | 22 |
| (675,14) | C5 x C5 x ((C3 x C3) : C3) | 12 | 75 | 3 | 4 | 2 |
| (675,15) | C5 x C5 x (C9 : C3) | 3 | 75 | 3 | 1 | 1 |
| (675,16) | C3 x C3 x ((C5 x C5) : C3) | 225 | 9 | 1 | 64 | 22 |

Possible pairs (f,s): (22,1), (21,4), (20,7), (19,10), (18,13), (17,16), (16,19), (15,22), (14,25), (13,28), (12,31), (11,34), (10,37), (9,40), (8,43), (7,46), (6,49), (5,52), (4,55), (3,58), (2,61), (1,64).

Realized: (8,43) over (675,12), Table 2.

### v = 736 (1R, |G| = 735, |N| = 5, 3f + s = 73, 9 ∤ |G|: s ≤ 61 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (735,1) | C5 x (C49 : C3) | 49 | 5 | 0 | 22 | 8 |
| (735,3) | C35 x (C7 : C3) | 7 | 35 | 1 | 1 | 1 |
| (735,4) | C5 x ((C7 x C7) : C3) | 49 | 5 | 0 | 22 | 8 |
| (735,5) | C5 x ((C7 x C7) : C3) | 49 | 5 | 0 | 22 | 8 |

Possible pairs (f,s): (24,1), (23,4), (22,7), (21,10), (20,13), (19,16), (18,19), (17,22).

Realized: (21,10) over (735,4), Table 2.

### v = 826 (1R, |G| = 825, |N| = 5, 3f + s = 82, 9 ∤ |G|: s ≤ 68 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (825,4) | C11 x ((C5 x C5) : C3) | 25 | 11 | 1 | 10 | 4 |

Possible pairs (f,s): (27,1), (26,4), (25,7), (24,10).

Realized: (27,1) over (825,4), Table 2.

### v = 856 (1R, |G| = 855, |N| = 5, 3f + s = 85, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (855,3) | C5 x (C19 : C9) | 19 | 5 | 0 | 7 | 3 |
| (855,4) | C15 x (C19 : C3) | 57 | 15 | 1 | 28 | 10 |

Possible pairs (f,s): (28,1), (27,4), (26,7), (25,10), (24,13), (23,16), (22,19), (21,22), (20,25), (19,28).

Realized: (28,1) over (855,4), Table 2.

### v = 916 (1R, |G| = 915, |N| = 5, 3f + s = 91, 9 ∤ |G|: s ≤ 76 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (915,1) | C61 : C15 | 61 | 1 | 0 | 28 | 10 |
| (915,3) | C5 x (C61 : C3) | 61 | 5 | 0 | 28 | 10 |

Possible pairs (f,s): (30,1), (29,4), (28,7), (27,10), (26,13), (25,16), (24,19), (23,22), (22,25), (21,28).

Realized: (27,10) over (915,3), Table 2.

### v = 946 (1R, |G| = 945, |N| = 5, 3f + s = 94, 9 | |G|)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (945,3) | C45 x (C7 : C3) | 21 | 45 | 2 | 10 | 4 |
| (945,4) | C5 x (C7 : (C9 : C3)) | 21 | 15 | 1 | 10 | 4 |
| (945,5) | C5 x (C7 : (C9 : C3)) | 21 | 15 | 1 | 10 | 4 |
| (945,7) | C5 x (C7 : (C9 : C3)) | 3 | 15 | 1 | 1 | 1 |
| (945,8) | C5 x (C7 : ((C3 x C3) : C3)) | 66 | 15 | 1 | 31 | 11 |
| (945,10) | C35 x ((C3 x C3) : C3) | 12 | 105 | 4 | 4 | 2 |
| (945,11) | C35 x (C9 : C3) | 3 | 105 | 4 | 1 | 1 |
| (945,12) | C3 x C15 x (C7 : C3) | 63 | 45 | 2 | 31 | 11 |

Possible pairs (f,s): (31,1), (30,4), (29,7), (28,10), (27,13), (26,16), (25,19), (24,22), (23,25), (22,28), (21,31).

Realized: (26,16) over (945,12), Table 2.

### v = 976 (1R, |G| = 975, |N| = 5, 3f + s = 97, 9 ∤ |G|: s ≤ 81 by Lemma 3.3)

| SmallGroup | structure | ν(G) | \|Z(G)\| | f ≥ (Cor 2.6) | largest s | pairs |
|---|---|---|---|---|---|---|
| (975,1) | C25 x (C13 : C3) | 13 | 25 | 1 | 4 | 2 |
| (975,3) | C5 x C5 x (C13 : C3) | 13 | 25 | 1 | 4 | 2 |
| (975,4) | C13 x ((C5 x C5) : C3) | 25 | 13 | 1 | 10 | 4 |
| (975,5) | (C5 x C5) : (C13 : C3) | 325 | 1 | 0 | 79 | 27 |

Possible pairs (f,s): (32,1), (31,4), (30,7), (29,10), (28,13), (27,16), (26,19), (25,22), (24,25), (23,28), (22,31), (21,34), (20,37), (19,40), (18,43), (17,46), (16,49), (15,52), (14,55), (13,58), (12,61), (11,64), (10,67), (9,70), (8,73), (7,76), (6,79).

Realized: (29,10) over (975,4), Table 2.

## Largest possible s for each order 

For the 41 orders v < 1000 with v ≡ 16 or 21 (mod 30) for which some group of order v − 1, respectively v, has a
non-normal subgroup of order 3: t = 3f + s = (|G| − |N|)/10, and "max s" is the largest number of short base blocks
allowed by Corollary 2.6, Corollary 2.6 and Lemma 3.3 over all groups of the given order. The last column
gives the source of a known design, or the reason why there is none.

| v (1-rotational, v ≡ 16) | t | max s | design |
|---|---|---|---|
| 76 | 7 | 4 | none [BHR1] |
| 106 | 10 | 1 | none, Prop. 6.4 |
| 136 | 13 | 4 | Z5 x Heis, (4,1), [BHR1] |
| 196 | 19 | 4 | this paper (Table 2) |
| 226 | 22 | 19 | Z3 x (F25:Z3), (4,10), [BHR2] |
| 286 | 28 | 7 | this paper (Table 2) |
| 316 | 31 | 10 | this paper (Table 2) |
| 376 | 37 | 10 | this paper (Table 2) |
| 406 | 40 | 19 | this paper (Table 2) |
| 466 | 46 | 13 | this paper (Table 2) |
| 526 | 52 | 40 | this paper (Table 2) |
| 556 | 55 | 16 | this paper (Table 2) |
| 586 | 58 | 19 | this paper (Table 2) |
| 646 | 64 | 19 | this paper (Table 2) |
| 676 | 67 | 64 | this paper (Table 2) |
| 736 | 73 | 22 | this paper (Table 2) |
| 826 | 82 | 10 | this paper (Table 2) |
| 856 | 85 | 28 | this paper (Table 2) |
| 916 | 91 | 28 | this paper (Table 2) |
| 946 | 94 | 31 | this paper (Table 2) |
| 976 | 97 | 79 | this paper (Table 2) |

| v (point-regular, v ≡ 21) | t | max s | design |
|---|---|---|---|
| 21 | 2 | - | no S(2,6,21) |
| 81 | 8 | 5 | none, Prop. 6.3 |
| 111 | 11 | 8 | F37:Z3, [AB, AG] |
| 171 | 17 | 14 | Z19:Z9, Z3 x (F19:Z3), [AM] |
| 201 | 20 | 14 | this paper (Table 1) |
| 231 | 23 | 2 | this paper (Table 1) |
| 291 | 29 | 23 | this paper (Table 1) |
| 351 | 35 | 32 | this paper (Table 1) |
| 381 | 38 | 29 | this paper (Table 1) |
| 441 | 44 | 44 | (F7:Z3)^2, (12,8), [BHR2] |
| 471 | 47 | 38 | this paper (Table 1) |
| 621 | 62 | 5 | this paper (Table 1) |
| 651 | 65 | 53 | this paper (Table 1) |
| 711 | 71 | 68 | this paper (Table 1) |
| 741 | 74 | 59 | this paper (Table 1) |
| 831 | 83 | 68 | this paper (Table 1) |
| 861 | 86 | 2 | this paper (Table 1) |
| 891 | 89 | 17 | this paper (Table 1) |
| 921 | 92 | 74 | this paper (Table 1) |
| 981 | 98 | 95 | this paper (Table 1) |
