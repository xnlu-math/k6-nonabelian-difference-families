#!/bin/bash
# Exhaustive point-regular S(2,6,81) check over all 15 groups of order 81, two independent methods.
#   A: gen81.py (blocks by growth / coset unions) + dlx (dancing links, no node limit = exhaustive)
#   B: brute81 (all 6-subsets tested directly) + Algorithm X counting every exact cover by profile
# Logs: logs/A_81_i.log, logs/B_81_i.log.  Uses at most 6 cores.
mkdir -p logs rows
G=$(seq 1 15 | sed 's/^/81_/')
printf '%s\n' $G | xargs -P 6 -I{} sh -c './brute81 tab_{}.txt > logs/B_{}.log 2>&1'
printf '%s\n' $G | xargs -P 6 -I{} sh -c 'python3 -I gen81.py tables81.json {} rows/{}.rows > logs/A_{}.log 2>&1 && ./dlx rows/{}.rows 1 9000000000000000000 1e12 rows/sol_A_{}.txt >> logs/A_{}.log 2>&1'
echo ALL DONE
