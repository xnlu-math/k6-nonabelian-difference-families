# gen.g: export SmallGroup(n,i) and the candidate automorphisms theta of order 2 and 4 for the symmetric search.
# usage:  sage --gap -q -c 'n:=915;; i:=1;; onerot:=true;;' gen.g      (run in this directory)
#         optional: ORDERS:=[3,6];; KOFF:=100;;  (orders of theta; offset of the indices k)
# Writes gen/g_<n>_<i>.txt (the table) and, for every class of subgroups Q of order 5 under Aut(G) (1R) or Q = 1 (PR)
# and every conjugacy class of elements theta of order 2 or 4 in the stabilizer of Q in Aut(G), up to inversion,
# gen/a_<n>_<i>_<qidx>_<k>.txt (Q, theta), and a line in gen/list_<n>_<i>.txt.
if not IsBound(ORDERS) then ORDERS := [2, 4]; fi;
if not IsBound(KOFF) then KOFF := 0; fi;     # offset of the theta indices (so that runs with other ORDERS do not collide)
nu := function(R) local s; s := Filtered(List(ConjugacyClassesSubgroups(SylowSubgroup(R,3)), Representative), H -> Size(H) = 3);
  return Number(Union(List(s, H -> ConjugateSubgroups(R, H))), H -> not IsNormal(R, H)); end;;
G := SmallGroup(n, i);;
els := ShallowCopy(Elements(G));;
p := Position(els, One(G));; t := els[1];; els[1] := els[p];; els[p] := t;;
pos := function(x) return Position(els, x) - 1; end;;
N := Length(els);;
f := OutputTextFile(Concatenation("gen/g_", String(n), "_", String(i), ".txt"), false);; SetPrintFormattingStatus(f, false);;
PrintTo(f, N, "\n");;
for x in els do for y in els do AppendTo(f, pos(x*y), " "); od; AppendTo(f, "\n"); od;;
CloseStream(f);;
A := AutomorphismGroup(G);;
lst := OutputTextFile(Concatenation("gen/list_", String(n), "_", String(i), "_", String(KOFF), ".txt"), false);; SetPrintFormattingStatus(lst, false);;
AppendTo(lst, "# SmallGroup(", n, ",", i, ") = ", StructureDescription(G), ", |Aut| = ", Size(A), "\n");;
if onerot then
  subs := Filtered(List(ConjugacyClassesSubgroups(G), Representative), H -> Size(H) = 5);;
  allQ := Union(List(subs, H -> ConjugateSubgroups(G, H)));;
  orbs := Orbits(A, allQ, function(H, a) return Image(a, H); end);;
  Qs := List(orbs, o -> o[1]);;
else
  Qs := [TrivialSubgroup(G)];;
fi;
for qi in [1..Length(Qs)] do
  Q := Qs[qi];;
  if onerot then St := Stabilizer(A, Q, function(H, a) return Image(a, H); end); qidx := qi; else St := A; qidx := 0; fi;
  cc := ConjugacyClasses(St);;
  reps := Filtered(List(cc, Representative), a -> Order(a) in ORDERS);;
  done := [];; k := KOFF;;
  for a in reps do
    if ForAny(done, b -> IsConjugate(St, a^-1, b)) then continue; fi;
    Add(done, a);; k := k + 1;;
    fa := OutputTextFile(Concatenation("gen/a_", String(n), "_", String(i), "_", String(qidx), "_", String(k), ".txt"), false);;
    SetPrintFormattingStatus(fa, false);;
    for x in Elements(Q) do AppendTo(fa, pos(x), " "); od; AppendTo(fa, "\n");;
    for x in els do AppendTo(fa, pos(Image(a, x)), " "); od; AppendTo(fa, "\n");;
    CloseStream(fa);;
    fix := Number(els, x -> Image(a, x) = x);;
    fix2 := Number(els, x -> Image(a^2, x) = x);;
    nus := [];;
    if Order(a) mod 3 = 0 then
      a3 := a^(Order(a)/3);; Gam := SemidirectProduct(Group(a3), G);; al := Image(Embedding(Gam, 1), a3);;
      nus := List(Filtered(NormalSubgroups(Gam), R -> Index(Gam, R) = 3 and not al in R), nu);;
      fix2 := Number(els, x -> Image(a3, x) = x);;
    fi;
    AppendTo(lst, "Q ", qidx, " (normal ", IsNormal(G, Q), ", |Stab| ", Size(St), ") theta ", k, ": order ", Order(a),
             ", fixed points ", fix, ", of theta^2 or of the order-3 part ", fix2, ", nu of the regular subgroups ", nus, "\n");;
  od;
od;
CloseStream(lst);;
QUIT;
