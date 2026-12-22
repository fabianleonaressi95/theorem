# Q6-REP-002: ordinary complex character audit for PSL(2,7) ~= L3(2)
# Run with GAP 4.x:
#   gap -q scripts/audits/q6_psl27_character_atlas.g
#
# This script uses the GAP character table library. It does NOT reconstruct
# the characteristic-two Q6 modules or lift them to characteristic zero.

tbl := CharacterTable("L3(2)");
if tbl = fail then
  Error("GAP character table L3(2) was not found");
fi;

irr := Irr(tbl);
dims := List(irr, chi -> chi[1]);
expected := [1, 3, 3, 6, 7, 8];
if SortedList(dims) <> expected then
  Error("Unexpected irreducible degree multiset: ", dims);
fi;

Print("Group: PSL(2,7) ~= L3(2); order = ", Size(tbl), "\n");
Print("Irreducible degrees (sorted): ", SortedList(dims), "\n");
Print("Sum of squared degrees: ",
      Sum(dims, d -> d^2), "\n");

# Verify every tensor-product character decomposes integrally and
# reconstructs the product character exactly from the irreducible basis.
for i in [1..Length(irr)] do
  for j in [i..Length(irr)] do
    prod := irr[i] * irr[j];
    mults := List(irr, chi -> ScalarProduct(tbl, chi, prod));
    if not ForAll(mults, m -> m >= 0 and IsInt(m)) then
      Error("Invalid tensor multiplicity for pair ", i, ", ", j);
    fi;
    reconstructed := 0 * irr[1];
    for k in [1..Length(irr)] do
      reconstructed := reconstructed + mults[k] * irr[k];
    od;
    if reconstructed <> prod then
      Error("Character reconstruction failed for pair ", i, ", ", j);
    fi;
    terms := [];
    for k in [1..Length(irr)] do
      if mults[k] > 0 then
        Add(terms, Concatenation(String(mults[k]), " x ", String(dims[k])));
      fi;
    od;
    Print("tensor(", dims[i], ",", dims[j], ") = ",
          JoinStringsWithSeparator(terms, " + "), "\n");
  od;
od;

# For G = PSL(2,7)_L x PSL(2,7)_R, irreducibles are outer
# tensor products rho_i (x) rho_j. Their degrees are d_i*d_j.
productDegrees := [];
for d1 in dims do
  for d2 in dims do
    Add(productDegrees, d1*d2);
  od;
od;
if Sum(productDegrees, d -> d^2) <> Size(tbl)^2 then
  Error("Direct-product degree-square check failed");
fi;
Print("Direct-product irreducible count: ", Length(productDegrees), "\n");
Print("Direct-product order: ", Size(tbl)^2, "\n");
Print("Direct-product sum of squared degrees: ",
      Sum(productDegrees, d -> d^2), "\n");
Print("PASS: ordinary character and tensor-product checks completed.\n");
QUIT;
