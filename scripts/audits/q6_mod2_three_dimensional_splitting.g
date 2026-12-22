# Q6-REP-006: invariant complements and splitting of 3D modular restrictions
# Run from repository root:
#   gap -q scripts/audits/q6_mod2_three_dimensional_splitting.g
#
# Works over GF(2), on the same embedded subgroup representatives selected
# by GAP from GL(3,2). It tests all invariant subspaces and all possible
# invariant complements. No semisimplicity is assumed.

BindGlobal("Q6REP006_Run", function()
  local g, subgroupReps, FindSubgroupOfOrder, targets, target, h, V,
        subspaceDomain, IsInvariant, AuditModule, matrices, gens,
        invariantSpaces, lineSpaces, planeSpaces, line, plane,
        lineInPlane, splitPair, dualMatrices, totalSubspaces;

  g := GL(3,2);
  if Size(g) <> 168 then
    Error("GL(3,2) does not have order 168");
  fi;

  V := GF(2)^3;
  subspaceDomain := Subspaces(V);
  totalSubspaces := Size(subspaceDomain);
  if totalSubspaces <> 16 then
    Error("GF(2)^3 should have exactly 16 subspaces; got ", totalSubspaces);
  fi;

  subgroupReps := List(ConjugacyClassesSubgroups(g), Representative);
  FindSubgroupOfOrder := function(n)
    local candidates;
    candidates := Filtered(subgroupReps, K -> Size(K) = n);
    if Length(candidates) = 0 then
      Error("No subgroup representative of order ", n);
    fi;
    return candidates[1];
  end;

  IsInvariant := function(W, mats)
    local basisVectors;
    basisVectors := BasisVectors(Basis(W));
    return ForAll(mats, A ->
      ForAll(basisVectors, v -> (v * A) in W));
  end;

  AuditModule := function(moduleLabel, mats)
    local inv, proper, W, comp, countByDim, basisW, basisZ;
    inv := Filtered(AsList(subspaceDomain),
      W -> IsInvariant(W, mats));
    proper := Filtered(inv, W -> Dimension(W) > 0 and Dimension(W) < 3);
    countByDim := List([0..3], d ->
      Number(inv, W -> Dimension(W) = d));

    Print("  ", moduleLabel, ": invariant counts [dim 0..3] = ",
          countByDim, "\n");

    for W in proper do
      basisW := BasisVectors(Basis(W));
      comp := Filtered(inv, Z ->
        Dimension(Z) = 3 - Dimension(W) and
        Dimension(Intersection(W, Z)) = 0 and
        RankMat(Concatenation(basisW, BasisVectors(Basis(Z)))) = 3);
      Print("    invariant submodule dimension ", Dimension(W),
            ": invariant complements = ", Length(comp), "\n");
    od;

    if Length(proper) = 0 then
      Print("    irreducible on restriction (no proper nonzero invariant subspace).\n");
    fi;
    return inv;
  end;

  targets := [
    rec(label := "S4", order := 24),
    rec(label := "S3", order := 6),
    rec(label := "7:3", order := 21)
  ];

  for target in targets do
    h := FindSubgroupOfOrder(target.order);
    if not IsSubgroup(g, h) or Size(h) <> target.order then
      Error("Invalid subgroup representative for ", target.label);
    fi;
    if target.label = "S4" and
       IsomorphismGroups(h, SymmetricGroup(4)) = fail then
      Error("Order-24 subgroup is not S4");
    fi;
    if target.label = "S3" and
       IsomorphismGroups(h, SymmetricGroup(3)) = fail then
      Error("Order-6 subgroup is not S3");
    fi;
    if target.label = "7:3" and
       (IsAbelian(h) or Size(DerivedSubgroup(h)) <> 7) then
      Error("Order-21 subgroup is not the expected 7:3 group");
    fi;

    gens := GeneratorsOfGroup(h);
    matrices := List(gens, x -> x);
    dualMatrices := List(gens, x -> TransposedMat(x^-1));

    Print("\nQ6-REP-006 restriction to ", target.label,
          " (order ", target.order, ") over GF(2)\n");
    invariantSpaces := AuditModule("natural T", matrices);
    AuditModule("dual T*", dualMatrices);

    if target.label = "S3" then
      lineSpaces := Filtered(invariantSpaces, W -> Dimension(W) = 1);
      planeSpaces := Filtered(invariantSpaces, W -> Dimension(W) = 2);
      if Length(lineSpaces) <> 1 or Length(planeSpaces) <> 1 then
        Error("Expected unique invariant line and plane for this S3 embedding");
      fi;
      line := lineSpaces[1];
      plane := planeSpaces[1];
      lineInPlane := ForAll(BasisVectors(Basis(line)), v -> v in plane);
      splitPair := Dimension(Intersection(line, plane)) = 0 and
        RankMat(Concatenation(BasisVectors(Basis(line)),
                              BasisVectors(Basis(plane)))) = 3;
      Print("  natural S3: unique invariant line contained in unique plane = ",
            lineInPlane, "; line+plane is direct and full = ", splitPair, "\n");

      lineSpaces := Filtered(
        Filtered(AsList(subspaceDomain), W -> IsInvariant(W, dualMatrices)),
        W -> Dimension(W) = 1);
      planeSpaces := Filtered(
        Filtered(AsList(subspaceDomain), W -> IsInvariant(W, dualMatrices)),
        W -> Dimension(W) = 2);
      if Length(lineSpaces) <> 1 or Length(planeSpaces) <> 1 then
        Error("Expected unique invariant line and plane for dual S3 restriction");
      fi;
      line := lineSpaces[1];
      plane := planeSpaces[1];
      lineInPlane := ForAll(BasisVectors(Basis(line)), v -> v in plane);
      splitPair := Dimension(Intersection(line, plane)) = 0 and
        RankMat(Concatenation(BasisVectors(Basis(line)),
                              BasisVectors(Basis(plane)))) = 3;
      Print("  dual S3: unique invariant line contained in unique plane = ",
            lineInPlane, "; line+plane is direct and full = ", splitPair, "\n");
    fi;
  od;

  Print("\nPASS: invariant complements tested by exact GF(2) subspace operations.\n");
end);

Q6REP006_Run();
QUIT;
