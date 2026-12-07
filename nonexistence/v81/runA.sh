#!/bin/sh
# Method A: catalogue (gen81.py) + short-first exact-cover count (cover81), 6 cores.
mkdir -p logs rows
printf '%s\n' 81_7 81_8 81_9 81_10 81_11 81_12 81_13 81_14 81_15 111_1 | xargs -P 6 -I{} sh -c 'python3 -I gen81.py tables81.json {} rows/{}.rows > logs/A_{}.log 2>&1'
for g in $(seq 1 15 | sed 's/^/81_/') 111_1; do ./cover81 rows/$g.rows 1000000 >> logs/A_$g.log 2>&1; done
./brute81 tab_111_1.txt 1 > logs/B_111_1.log 2>&1
echo ALL DONE
