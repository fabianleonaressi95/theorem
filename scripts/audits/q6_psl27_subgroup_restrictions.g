
# Q6-REP-004: restrictions of the six ordinary PSL(2,7) irreducibles
# Run from repository root:
#   gap -q scripts/audits/q6_psl27_subgroup_restrictions.g

BindGlobal("Q6REP004_Run", function()
  local g, tblG, irrG, degreesG, allSubgroupClasses,
        subgroupReps, FindSubgroupOfOrder, targets,
        target, h, tblH, irrH, fusion, restricted,
        chi6, restricted6, multiplicities6,
        multiplicities, reconstructedDegree, i, j;

  g := GL(3,2);
  if Size(g) <> 168 then
    Error("GL(3,2) does not have order 168");
  fi;

  tblG := CharacterTable(g);
  irrG := Irr(tblG);
  degreesG := SortedList(List(irrG, chi -> chi[1]));

  if degreesG <> [1,3,3,6,7,8] then
    Error("Unexpected ordinary irreducible degrees: ", degreesG);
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

  for target in targets do
    h := FindSubgroupOfOrder(target.order);

    if not IsSubgroup(g, h) then
      Error("Selected subgroup is not embedded in GL(3,2)");
    fi;

    if Size(h) <> target.order then
      Error("Subgroup order mismatch for ", target.label);
    fi;

    if target.label = "S4" and
       IsomorphismGroups(h, SymmetricGroup(4)) = fail then
      Error("Order-24 subgroup is not isomorphic to S4");
    fi;

    if target.label = "S3" and
       IsomorphismGroups(h, SymmetricGroup(3)) = fail then
      Error("Order-6 subgroup is not isomorphic to S3");
    fi;

    if target.label = "7:3" and
       (IsAbelian(h) or Size(DerivedSubgroup(h)) <> 7) then
      Error("Order-21 subgroup does not have expected 7:3 structure");
    fi;

    tblH := CharacterTable(h);
    irrH := Irr(tblH);

    fusion := FusionConjugacyClasses(h, g);
    if fusion = fail then
      Error("Could not compute embedded class fusion for ",
            target.label);
    fi;

    restricted := RestrictedClassFunctions(irrG, h);

    chi6 := First(irrG, chi -> chi[1] = 6);
    restricted6 := RestrictedClassFunction(chi6, h);

    multiplicities6 := List(irrH,
      psi -> ScalarProduct(tblH, restricted6, psi));

    Print("\nRestriction to embedded subgroup ", target.label,
          " (order ", target.order, "):\n");

    Print("  V6 restriction multiplicities: ",
          multiplicities6, "\n");

    Print("  V6 x V6 restriction outer-product matrix: ",
      List(multiplicities6,
        a -> List(multiplicities6, b -> a*b)), "\n");

    for i in [1..Length(irrG)] do
      multiplicities := List(irrH,
        psi -> ScalarProduct(tblH, restricted[i], psi));

      if ForAny(multiplicities, m -> not (m in Integers)) then
        Error("Nonintegral restriction multiplicity for ",
              target.label);
      fi;

      if ForAny(multiplicities, m -> m < 0) then
        Error("Negative restriction multiplicity for ",
              target.label);
      fi;

      reconstructedDegree := Sum([1..Length(irrH)],
        j -> multiplicities[j] * irrH[j][1]);

      if reconstructedDegree <> irrG[i][1] then
        Error("Restriction dimension check failed for ",
              target.label);
      fi;

      Print("  PSL(2,7) irrep degree ", irrG[i][1],
            " -> multiplicities ", multiplicities, "\n");
    od;
  od;

  Print("\nPASS: subgroup restrictions decomposed by exact character inner products.\n");
end);

Q6REP004_Run();
QUIT;
