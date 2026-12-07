# Remark after the proof of Proposition 4.5 (Appendix B), $`q = 25`$: no $`\theta`$-invariant $`(G,Q,6,1)`$ difference family over $`G = \mathbb{Z}_5 \times (\mathbb{F}_{25} \rtimes \mathbb{Z}_3)`$

$`G`$ = SmallGroup(375,6), $`Q`$ a subgroup of order $`5`$ (class 1), $`\theta`$ the automorphism of order $`4`$ of class 10 in
the list written by `gen.g` ($`\theta(c,x,a) = (-c, ix, a)`$ in the coordinates of the paper). By the proof of
Proposition 4.5 and the remark after it (Appendix B), a $`\theta`$-invariant difference family has $`f = 9`$ full and
$`s = 10`$ short base blocks. The search was set up with the older case list $`n_6 = 1`$, $`n_2 = 0`$, and
$`(n_3,n_1) \in \lbrace (2,1),(5,0) \rbrace`$, which contains this case and the case $`(f,s) = (5,22)`$ excluded by
Corollary 2.6.

Pipeline:
1. `gen.g` (GAP) writes the group table `gen/g_375_6.txt` and the automorphisms `gen/a_375_6_<qidx>_<k>.txt`
   (`gen/a_375_6_1_10.txt` is included).
2. `symsearch2.py prep1r` (with the bundled helper `symsearch.py` and `symprep.py`) lists the blocks by their
   stabilizer type in $`G \rtimes \langle \theta \rangle`$ and the feasible type vectors (`refine.py`, `feasible.py`).
   `decide_c.py` exports the instance for `decide.c`.
3. `decide.c` decides the instance completely: step 1 stores the supports of all candidate free full blocks
   (838,424,064 six-sets through the identity), step 2 runs over all choices of the special blocks; the third
   argument tests the shape $`(k,b) = (5,0)`$. Log of the run: `decide_q25.log` (0 solutions).

Run the following commands from this directory.

    sage --gap -q -c 'n:=375;; i:=6;; onerot:=true;;' gen.g
    python3 -I symsearch2.py prep1r 375 -1 0 10 601 1,4,7,10
    python3 decide_c.py 375 10 601 1r
    cc -O3 -o decide decide.c && ./decide decide_375_10_601.txt && ./decide decide_375_10_601.txt 3 short
