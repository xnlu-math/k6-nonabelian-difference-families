"""Compare methods A and B for point-regular S(2,6,81): catalogue sizes and exact-cover counts."""
import re, glob
print(f'{"group":>6} {"full A":>8} {"full B":>8} {"short A":>7} {"short B":>7} {"covers A":>8} {"covers B":>8}')
ok = True
for i in range(1, 16):
    g = f'81_{i}'
    A, B = open(f'logs/A_{g}.log').read(), open(f'logs/B_{g}.log').read()
    sa = dict(map(int, p) for p in re.findall(r'\((\d+), (\d+)\)', A))
    fa, sha = sa.get(1, 0), sum(v for k, v in sa.items() if k > 1)
    fb, shb = map(int, re.search(r'(\d+) full, (\d+) short', B).groups())
    ca = re.search(r'exact covers: (\d+)', A); cb = re.search(r'exact covers found: (\d+)', B)
    ca = int(ca.group(1)) if ca else None; cb = int(cb.group(1)) if cb else None
    ok &= fa == fb and sha == shb and ca == cb == 0
    print(f'{g:>6} {fa:>8} {fb:>8} {sha:>7} {shb:>7} {str(ca):>8} {str(cb):>8}')
print('A and B agree, no exact cover in any group' if ok else 'MISMATCH or incomplete')
