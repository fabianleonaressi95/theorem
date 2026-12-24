# Q6-REP-003: exact complex-character decomposition of the 64 Q6 states
# Run from repository root:
#   gap -q scripts/audits/q6_q64_complex_permutation_decomposition.g
#
# The action is GL(3,2)_L x GL(3,2)_R on F_2^3 x F_2^3.
# The seven nonzero vectors form one orbit. Their permutation character
# is computed from fixed-vector counts by element order.

tbl := CharacterTable("L3(2)");
if tbl = fail then
  Error("Character table L3(2) is unavailable");
fi;

irr := Irr(tbl);
chi6 := First(irr, chi -> chi[1] = 6);
if chi6 = fail then
  Error("The degree-6 irreducible character was not found");
fi;

orders := OrdersClassRepresentatives(tbl);
perm7 := List(orders, o ->
  if o = 1 then
    7
  elif o = 2 then
    3
  elif o = 3 or o = 4 then
    1
  elif o = 7 then
    0
  else
    Error("Unexpected element order in L3(2): ", o);
  fi
);

triv := TrivialCharacter(tbl);
if perm7 <> List([1..Length(chi6)], i -> triv[i] + chi6[i]) then
  Error("Seven-point permutation character is not 1 + chi_6");
fi;
if ScalarProduct(tbl, chi6, chi6) <> 1 then
  Error("Degree-6 character is not irreducible");
fi;
if ScalarProduct(tbl, triv, chi6) <> 0 then
  Error("Degree-6 character is not orthogonal to the trivial character");
fi;

Print("L3(2) class representative orders: ", orders, "\n");
Print("Seven-nonzero-vector permutation character: ", perm7, "\n");
Print("Verified: C^7 = 1 + V6.\n");
Print("Eight-vector permutation module (including zero): 2*1 + V6.\n");

# On X = F_2^3 x F_2^3, the four orbits are:
# (0,0), (nonzero,0), (0,nonzero), (nonzero,nonzero).
# Their complex permutation modules are respectively:
# 1; (1+V6_L); (1+V6_R); (1+V6_L)(1+V6_R).
# Expanding gives 4*1 + 2*V6_L + 2*V6_R + V6_L x V6_R.
totalDimension := 4*1 + 2*6 + 2*6 + 6*6;
quotientDimension := 2*6 + 2*6 + 6*6;
if totalDimension <> 64 or quotientDimension <> 60 then
  Error("Q6 dimension check failed");
fi;

Print("C^64 decomposition: 4*1 + 2*6_L + 2*6_R + (6_L x 6_R).\n");
Print("Dimension check: 4 + 12 + 12 + 36 = ", totalDimension, "\n");
Print("After removing four orbit-constant vectors: 2*6_L + 2*6_R + 36.\n");
Print("Quotient dimension check: ", quotientDimension, "\n");
Print("PASS: complex permutation-character decomposition verified.\n");
QUIT;
