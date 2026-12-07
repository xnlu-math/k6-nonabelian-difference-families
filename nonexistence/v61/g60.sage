# 1-rotational S(2,6,61): (G,Q,6,1) DF, |G| = 60, |Q| = 5.  Necessary conditions:
#  11 = 6f + 3a + 2t + c + r   (a: stabilizer C2, t: C3, c: C6, r: S3)
#  every involution lies outside Q and is covered exactly once:
#     class C: |C| = 3 a_C + c_C + 3 r_C ; a C2-block covers 3 conjugate involutions (non-central)
#  C3-blocks need non-normal C3's, all attached subgroups pairwise trivially intersecting:
#     2t + c + r <= #C3 subgroups, 2t <= #non-normal C3, c <= #C6, r <= #S3, ...
from itertools import product
for i in range(1, 14):
    G = libgap.SmallGroup(60, i)
    name = G.StructureDescription()
    invcl = [c for c in G.ConjugacyClasses() if c.Representative().Order() == 2]
    sizes = [int(c.Size()) for c in invcl]
    c3 = G.Subgroups if False else None
    subs3 = [H for H in libgap.Set([G.Subgroup([x]) for x in G.Elements() if x.Order() == 3])]
    nn3 = [H for H in subs3 if not G.IsNormal(H)]
    subs6 = [H for H in libgap.Set([G.Subgroup([x]) for x in G.Elements() if x.Order() == 6])]
    S3s = [H for H in G.AllSubgroups() if H.Size() == 6 and not H.IsAbelian()]
    # involution of each C6, class index
    def clidx(x):
        for j, c in enumerate(invcl):
            if x in c: return j
    c6cls = [clidx([y for y in H.Elements() if y.Order() == 2][0]) for H in subs6]
    s3cls = [clidx([y for y in H.Elements() if y.Order() == 2][0]) for H in S3s]
    sols = []
    for f, a, t, c, r in product(range(2), range(4), range(6), range(12), range(12)):
        if 6*f + 3*a + 2*t + c + r != 11: continue
        if 2*t > len(nn3) or 2*t + c + r > len(subs3): continue
        # distribute a, c, r over involution classes
        ok = False
        k = len(sizes)
        def rec(j, A, Cc, R):
            if j == k:
                return A == 0 and Cc == 0 and R == 0
            for aj in range(A + 1):
                for rj in range(R + 1):
                    cj = sizes[j] - 3*aj - 3*rj
                    if cj < 0 or cj > Cc: continue
                    if aj > 0 and sizes[j] < 3: continue
                    if cj > c6cls.count(j): continue
                    if rj > 0 and s3cls.count(j) == 0: continue
                    if rec(j + 1, A - aj, Cc - cj, R - rj): return True
            return False
        if rec(0, a, c, r):
            sols.append((f, a, t, c, r))
    print(i, name, 'inv classes', sizes, '#C3', len(subs3), 'nonnormal', len(nn3), '#C6', len(subs6), '#S3', len(S3s), '->', sols if sols else 'EXCLUDED')
