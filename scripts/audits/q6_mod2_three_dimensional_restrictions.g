# Q6-REP-005: characteristic-two restrictions of the four 3D simple types
# Run from repository root:
#   gap -q scripts/audits/q6_mod2_three_dimensional_restrictions.g
#
# The four types T_L, T_L*, T_R, T_R* are the natural/dual 3D modules
# supported on one factor of GL(3,2)_L x GL(3,2)_R. This script restricts
# their defining 3D matrix modules to embedded S4, S3 and 7:3 subgroups.
# It enumerates every GF(2)-subspace and tests generator invariance exactly.
#
# This is a modular restriction audit, not a characteristic-zero lift.

BindGlobal("Q6REP005_Run", function()
  local g, allSubgroupClasses, subgroupReps, FindSubgroupOfOrder,
        targets, target, h, V, subspaceDomain, gens,
        IsInvariant, AuditRepresentation, matrices, labels,
        repLabel, invSpaces, dimProfile, totalSubspaces;

  g := GL(3,2);
  if Size(g) <> 168 then
    Error("GL(3,2) does not have order 168");
  fi;

  V := GF(2)^3;
  subspaceDomain := Subspaces(V);
  totalSubspaces := Size(subspaceDomain);
  if totalSubspaces <> 16 then
    Error("GF(2)^3 should have exactly 16 subspaces; got ",
          totalSubspaces);
  fi;

  allSubgroupClasses := ConjugacyClassesSubgroups(g);
  subgroupReps := List(allSubgroupClasses, Representative);

  FindSubgroupOfOrder := function(n)
    local candidates;
    candidates := Filtered(subgroupReps, h -> Size(h) = n);
    if Length(candidates) = 0 then
      Error("No subgroup representative of order ", n, " found");
    fi;
    return candidates[1];
  end;

  targets := [
    rec(label := "S4", order := 24),
    rec(label := "S3", order := 6),
    rec(label := "7:3", order := 21)
  ];

  IsInvariant := function(U, matrices)
    local basisVectors, mat;
    basisVectors := BasisVectors(Basis(U));
    return ForAll(matrices, mat ->
      ForAll(basisVectors, v -> (v * mat) in U));
  end;

  AuditRepresentation := function(label, matrices)
    local invariantSpaces, profile;
    invariantSpaces := Filtered(AsList(subspaceDomain),
      U -> IsInvariant(U, matrices));
    profile := SortedList(List(invariantSpaces, Dimension));
    Print("    ", label, " invariant-subspace dimensions: ",
          profile, "\n");
    Print("    ", label, " invariant-subspace counts by dimension: ",
      List([0..3], d -> Number(invariantSpaces, U -> Dimension(U)=d)),
      "\n");
    if not (0 in profile and 3 in profile) then
      Error("Zero/full invariant subspace missing for ", label);
    fi;
    return invariantSpaces;
  end;

  for target in targets do
    h := FindSubgroupOfOrder(target.order);
    if not IsSubgroup(g, h) or Size(h) <> target.order then
      Error("Invalid embedded subgroup for ", target.label);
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
    Print("\nRestriction to embedded ", target.label,
          " (order ", target.order, ") over GF(2):\n");

    AuditRepresentation("T_L (natural)", matrices);
    AuditRepresentation("T_R (natural)", matrices);

    matrices := List(gens, x -> TransposedMat(x^-1));
    AuditRepresentation("T_L* (dual)", matrices);
    AuditRepresentation("T_R* (dual)", matrices);
  od;

  Print("\nPASS: all GF(2) subspaces enumerated and invariance tested exactly.\n");
end);

Q6REP005_Run();
QUIT;
