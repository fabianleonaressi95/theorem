# Q6-REP-001: exact orbit checkpoint for GL(3,2) x GL(3,2).
# Run: gap -q scripts/audits/q6_representation_audit.g
#
# This tests the product action on F_2^3 x F_2^3. It does NOT compute
# irreducible constituents of the 64-dimensional permutation module.

F := GF(2);
V := VectorSpace(F, 3);
G := GeneralLinearGroup(3, F);

vectors := Elements(V);
zero := Zero(V);
nonzero := Filtered(vectors, v -> v <> zero);

orb0 := Orbit(G, zero, OnRight);
orb1 := Orbit(G, nonzero[1], OnRight);

if Length(orb0) <> 1 then
    Error("Unexpected zero-vector orbit size");
fi;
if Length(orb1) <> 7 then
    Error("Unexpected nonzero-vector orbit size");
fi;
if Set(Concatenation(orb0, orb1)) <> Set(vectors) then
    Error("The vector orbits do not partition F_2^3");
fi;

# The direct-product action is independent in the two coordinates.
# Its orbits are Cartesian products of the two one-coordinate orbits.
orbitSizes := [
    Length(orb0) * Length(orb0),
    Length(orb1) * Length(orb0),
    Length(orb0) * Length(orb1),
    Length(orb1) * Length(orb1)
];

if Sum(orbitSizes) <> 64 then
    Error("Orbit sizes do not sum to 64");
fi;
if Set(orbitSizes) <> Set([1, 7, 7, 49]) then
    Error("Unexpected product-orbit sizes");
fi;

Print("Q6-REP-001\n");
Print("field=GF(2)\n");
Print("dim_each_factor=3\n");
Print("order_GL3_2=", Size(G), "\n");
Print("vertices=64\n");
Print("product_orbit_sizes=", orbitSizes, "\n");
Print("sum_orbit_sizes=", Sum(orbitSizes), "\n");
Print("status=PASS_ORBIT_CHECK_ONLY\n");
Print("module_decomposition=NOT_COMPUTED\n");
