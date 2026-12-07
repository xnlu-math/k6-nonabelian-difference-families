#!/bin/sh
# 1-rotational S(2,6,106): methods B and A over SmallGroup(105,1) = C5 x (C7:C3), hole Q = C5; 6 cores.
G=105_1
python3 -I gen1r.py tables1r.json $G rows_$G.rows > logs/A_gen_$G.log 2>&1 &
seq 0 4 | xargs -P 5 -I{} sh -c "./brute1r tab_$G.txt hole_$G.txt 1000000000 {} 5 > logs/B_${G}_{}.log 2>&1"
wait
seq 0 5 | xargs -P 6 -I{} sh -c "./cover1r rows_$G.rows 1000000000 {} 6 > logs/A_${G}_{}.log 2>&1"
echo ALL DONE
