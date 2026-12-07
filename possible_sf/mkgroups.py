import os
import re
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sf2.py')).read().split("import json")[0])
NUM = {21: 2}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cand_groups.txt')):
    m = re.match(r'DONE (\d+) (\d+)', l)
    if m: NUM[int(m.group(1))] = int(m.group(2))
OURS = {int(v): int(i) for v, n, i in (l.split() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'design_groups.txt')))}
CITED = {111: [(1, '[AG] (Handbook); this paper, Example A.1')], 136: [(3, '[BHR1], 11 designs'), (4, 'Mills, see [BHR1]')],
         226: [(5, '[BHR2]')], 441: [(9, '[BHR2]')], 171: [(3, '[AM], one of (171,3), (171,4)'), (4, '[AM], one of (171,3), (171,4)')]}
NONE = {21: 'no S(2,6,21) exists', 81: 'none for every group (Proposition 6.3, exhaustive search)',
        76: 'none for every group ([BHR1], exhaustive search)', 106: 'none for every group (Proposition 6.4, exhaustive search)'}
PR = [21, 81, 111, 171, 201, 231, 291, 351, 381, 441, 471, 621, 651, 711, 741, 831, 861, 891, 921, 981]
R1 = [76, 106, 136, 196, 226, 286, 316, 376, 406, 466, 526, 556, 586, 646, 676, 736, 826, 856, 916, 946, 976]
L = []
P = L.append
P('''# Possible groups for the 41 orders of Section 6

For each order v < 1000 with v ≡ 21 (mod 30) (point-regular, |G| = v, N = 1) or v ≡ 16 (mod 30) (1-rotational,
|G| = v − 1, |N| = 5) for which some group has a non-normal subgroup of order 3, this file lists every group G of
order |G| that passes the necessary conditions of the paper, and marks the groups over which a design is known.

**A group is listed as possible** if at least one pair (f, s) passes all of the following:
- Corollary 2.6: 3f + s = t := (|G| − |N|)/10, s ≡ t (mod 3), s ≥ 1, and 2s ≤ ν(G), where ν(G) is the
  number of non-normal subgroups of order 3.
- Corollary 2.6: 30f ≥ |Z(G) \\ N|. The bound used here holds for every choice of N, i.e. |Z(G)| − 5 if Z(G) has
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

| v | type | \\|G\\| | groups | possible groups (SmallGroup ids) | known design over |
|---|---|---|---|---|---|''')
detail = []
for v in PR + R1:
    kind, n, N, t, res = analyse2(v)
    poss = [r for r in res if r[6]]
    excl = [r for r in res if not r[6]]
    marks = {}
    if v in OURS: marks[OURS[v]] = 'this paper (Table %d)' % (1 if v % 30 == 21 else 2)
    for i, src in CITED.get(v, []): marks[i] = src
    ids = ', '.join(('**%d**' % r[0]) if r[0] in marks else str(r[0]) for r in poss) or '—'
    known = '; '.join('(%d,%d) %s' % (n, i, src) for i, src in marks.items()) or NONE.get(v, '—')
    if v in (81, 76, 106): known = '✗ ' + NONE[v]
    if v == 21: known = NONE[21]
    if v == 171: known = '(171,3) or (171,4) [AM]'
    P('| %d | %s | %d | %d | %s | %s |' % (v, kind, n, NUM[v], ids, known))
    d = ['### v = %d (%s, |G| = %d, t = %d; %d groups of order %d)' % (v, kind, n, t, NUM[v], n), '',
         '| SmallGroup | structure | ν(G) | \\|Z(G)\\| | possible s | mark |', '|---|---|---|---|---|---|']
    for i, desc, nu, z, fz, ok, ok2 in res:
        ss = sorted(s for s, f in ok2)
        srange = ('%d..%d (step 3)' % (ss[0], ss[-1])) if ss else 'none'
        if i in marks:
            mark = '✓ design: ' + ('[AM], over (171,3) or (171,4)' if v == 171 else marks[i])
        elif v in (81, 76, 106) and ss:
            mark = '✗ no design (exhaustive search)'
        elif not ss:
            mark = 'impossible (' + ('Corollary 2.6' if ok else ('Lemma 3.3' if n % 9 else 'Corollary 2.6')) + ')'
        else:
            mark = ''
        d.append('| (%d,%d) | %s | %d | %d | %s | %s |' % (n, i, desc, nu, z, srange, mark))
    if v == 171:
        d += ['', 'The point-regular S(2,6,171) of [AM] is over one of the groups (171,3), (171,4); the paper (Section 6) names both.']
    if v == 861:
        d += ['', 'Only one group is possible; the forced numbers are (f, s) = (28, 2), and they are realized in this paper (Table 1).']
    d.append('')
    detail.append('\n'.join(d))
P('\n## Details by order\n')
P('Groups of order |G| with 0 < ν(G) that fail the conditions are listed with "impossible".\n')
L += detail
md = '\n'.join(L) + '\n'
for p in [os.path.join(os.path.dirname(os.path.abspath(__file__)), 'possible_groups.md')]:
    open(p, 'w').write(md)
print(md[md.index('## Summary'):md.index('## Details')])
