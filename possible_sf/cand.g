e3 := function(H) local c; return Sum(Filtered(ConjugacyClasses(H), c -> Order(Representative(c)) = 3), Size); end;
out := OutputTextFile("cand_groups.txt", false); SetPrintFormattingStatus(out, false);
for v in [51,81..981] do   # v = 21 mod 30 : point-regular, |G| = v, N = 1
  n := v; t := (n-1)/10; 
  for i in [1..NumberSmallGroups(n)] do G := SmallGroup(n,i);
    nu := (e3(G) - e3(Centre(G)))/2;
    ss := Filtered([1..Int(nu/2)], s -> s mod 3 = t mod 3 and s <= t);
    if ss <> [] then AppendTo(out, "PR ", v, " ", n, " ", i, " ", nu, " ", ss, " ", StructureDescription(G), "\n"); fi;
  od; AppendTo(out, "DONE ", v, " ", NumberSmallGroups(n), "\n");
od;
for v in [76,106..976] do  # v = 16 mod 30 : 1-rotational, |G| = v-1, |N| = 5
  n := v-1; t := (n-5)/10;
  for i in [1..NumberSmallGroups(n)] do G := SmallGroup(n,i);
    nu := (e3(G) - e3(Centre(G)))/2;
    ss := Filtered([1..Int(nu/2)], s -> s mod 3 = t mod 3 and s <= t);
    if ss <> [] then AppendTo(out, "1R ", v, " ", n, " ", i, " ", nu, " ", ss, " ", StructureDescription(G), "\n"); fi;
  od; AppendTo(out, "DONE ", v, " ", NumberSmallGroups(n), "\n");
od;
CloseStream(out); QUIT;
