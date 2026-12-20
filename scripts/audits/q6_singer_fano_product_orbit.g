# Q6-REP-007: Singer cycles, Fano points, and the 49-state mixed orbit
# Run from repository root:
#   gap -q scripts/audits/q6_singer_fano_product_orbit.g
#
# Exact finite computation over GF(2). The script constructs an order-7
# Singer element in GL(3,2), finds a Frobenius normalizer of order 3,
# checks the 7:3 relation, and verifies the regular C7 x C7 action on
# the 7 x 7 mixed Q6 sector.

BindGlobal("Q6REP007_Run", function()
  local g, elements, vectors, s, r, candidate, found, i, j,
        pointPermList, singerPerm, singerOrbit, pairPermLeftList,
        pairPermRightList, pairPermLeft, pairPermRight, productGroup,
        mixedOrbit, pairIndex, decodePair, pS, pR, subgroup;

  g := GL(3,2);
  if Size(g) <> 168 then
    Error("GL(3,2) must have order 168");
  fi;

  vectors := Filtered(AsList(GF(2)^3), v -> not IsZero(v));
  if Length(vectors) <> 7 then
    Error("The Fano plane must have exactly seven nonzero vectors");
  fi;

  # Find s of order 7 and r of order 3 with r*s*r^-1 = s^2.
  elements := Elements(g);
  s := fail;
  r := fail;
  found := false;
  for candidate in elements do
    if Order(candidate) = 7 then
      r := First(elements, x ->
        Order(x) = 3 and x * candidate * x^-1 = candidate^2);
      if r <> fail then
        s := candidate;
        found := true;
        break;
      fi;
    fi;
  od;
  if not found then
    Error("Could not find Singer s and Frobenius normalizer r");
  fi;

  if Order(s) <> 7 or Order(r) <> 3 or r*s*r^-1 <> s^2 then
    Error("Singer-normalizer relations failed");
  fi;

  subgroup := Group(s, r);
  if Size(subgroup) <> 21 then
    Error("<s,r> should have order 21");
  fi;

  # Convert the row-vector action v -> v*A into permutations of
  # the seven nonzero vectors, using their positions in 'vectors'.
  pointPermList := List(vectors, v -> Position(vectors, v*s));
  singerPerm := PermList(pointPermList);
  if singerPerm = fail or Order(singerPerm) <> 7 then
    Error("The induced Singer permutation is not a 7-cycle");
  fi;
  singerOrbit := Orbit(Group(singerPerm), 1);
  if Length(singerOrbit) <> 7 then
    Error("Singer cycle does not act transitively on the seven Fano points");
  fi;

  # The mixed sector is the Cartesian product of the two Fano point sets.
  # Use independent left and right Singer generators, not the diagonal
  # single element (s,s), whose orbits would have length 7.
  pS := PermList(List(vectors, v -> Position(vectors, v*s)));
  pR := pS;

  pairIndex := function(a, b)
    return (a - 1) * 7 + b;
  end;

  decodePair := function(k)
    return [QuoInt(k - 1, 7) + 1, ((k - 1) mod 7) + 1];
  end;

  pairPermLeftList := List([1..49], k ->
    pairIndex(pS[decodePair(k)[1]], decodePair(k)[2]));
  pairPermRightList := List([1..49], k ->
    pairIndex(decodePair(k)[1], pR[decodePair(k)[2]]));
  pairPermLeft := PermList(pairPermLeftList);
  pairPermRight := PermList(pairPermRightList);

  if pairPermLeft = fail or pairPermRight = fail then
    Error("Could not construct permutations on the 49 mixed states");
  fi;

  productGroup := Group(pairPermLeft, pairPermRight);
  if Size(productGroup) <> 49 then
    Error("The two independent Singer actions should generate C7 x C7");
  fi;

  mixedOrbit := Orbit(productGroup, 1);
  if Length(mixedOrbit) <> 49 then
    Error("The C7 x C7 action is not transitive on the 49 mixed states");
  fi;

  Print("Q6-REP-007: Singer/Fano/product-orbit audit over GF(2)\n");
  Print("  |GL(3,2)| = ", Size(g), "\n");
  Print("  |s| = ", Order(s), "; |r| = ", Order(r), "\n");
  Print("  r*s*r^-1 = s^2: ", r*s*r^-1 = s^2, "\n");
  Print("  |<s,r>| = ", Size(subgroup), " (expected 21)\n");
  Print("  nonzero Fano points = ", Length(vectors), "\n");
  Print("  Singer orbit on Fano points = ", Length(singerOrbit), "\n");
  Print("  |C7_L x C7_R| = ", Size(productGroup), "\n");
  Print("  orbit on mixed 7 x 7 sector = ", Length(mixedOrbit), "\n");
  Print("  Q6 orbit partition = 1 + 7 + 7 + 49 = ",
        1 + 7 + 7 + Length(mixedOrbit), "\n");
  Print("\nPASS: Singer normalizer and the regular 49-state product orbit verified.\n");
end);

Q6REP007_Run();
QUIT;
