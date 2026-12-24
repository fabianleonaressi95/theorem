# Fano-Singer incidence benchmark over GF(2)
# GAP 4.11.1; standalone, no external packages.
#
# Convention: points/lines are indexed by Z/7Z, D={0,1,3},
# line k is k+D, and B[k,j]=1 iff j-k is in D (mod 7).

F := GF(2);
z := Zero(F);
o := One(F);

B := List([0..6], k ->
    List([0..6], j ->
        if Position([0,1,3], (j-k) mod 7) <> fail then o else z fi
    )
);

expectedB := [
 [o,o,z,o,z,z,z],
 [z,o,o,z,o,z,z],
 [z,z,o,o,z,o,z],
 [z,z,z,o,o,z,o],
 [o,z,z,z,o,o,z],
 [z,o,z,z,z,o,o],
 [o,z,o,z,z,z,o]
];
if B <> expectedB then Error("incidence matrix does not match convention"); fi;

# Matrix-vector product for a column vector represented as a list.
MatVec := function(M, v)
    local out, i, j, s;
    out := [];
    for i in [1..Length(M)] do
        s := Zero(F);
        for j in [1..Length(v)] do
            s := s + M[i][j] * v[j];
        od;
        Add(out, s);
    od;
    return out;
end;

# Enumerate all 2^7 vectors and compute the right kernel exactly.
kernelVectors := [];
for mask in [0..127] do
    v := List([0..6], j ->
        if QuoInt(mask, 2^j) mod 2 = 1 then o else z fi
    );
    if ForAll(MatVec(B, v), x -> x = z) then
        Add(kernelVectors, v);
    fi;
od;

# Extract a linearly independent basis from the enumerated kernel.
kernelBasis := [];
for v in kernelVectors do
    if RankMat(Concatenation(kernelBasis, [v])) > Length(kernelBasis) then
        Add(kernelBasis, v);
    fi;
od;

expectedKernelBasis := [
 [o,z,o,o,o,z,z],
 [o,o,o,z,z,o,z],
 [z,o,o,o,z,z,o]
];

if Length(kernelVectors) <> 8 then Error("kernel cardinality is not 8"); fi;
if RankMat(B) <> 4 then Error("incidence rank is not 4"); fi;
if Length(kernelBasis) <> 3 then Error("kernel basis dimension is not 3"); fi;
if RankMat(expectedKernelBasis) <> 3 then Error("listed kernel vectors are dependent"); fi;
if not ForAll(expectedKernelBasis, v -> ForAll(MatVec(B, v), x -> x = z)) then
    Error("a displayed kernel vector is not in the right kernel");
fi;
if RankMat(Concatenation(expectedKernelBasis, kernelBasis)) <> 3 then
    Error("displayed and computed kernels do not agree");
fi;

# Polynomial arithmetic in GF(2), coefficients in ascending degree.
PolyMul := function(a, b)
    local c, i, j;
    c := List([1..Length(a)+Length(b)-1], x -> z);
    for i in [1..Length(a)] do
        for j in [1..Length(b)] do
            c[i+j-1] := c[i+j-1] + a[i] * b[j];
        od;
    od;
    while Length(c) > 1 and c[Length(c)] = z do
        Remove(c, Length(c));
    od;
    return c;
end;

p1 := [o,o];             # t+1
p2 := [o,o,z,o];         # t^3+t+1
p3 := [o,z,o,o];         # t^3+t^2+1
factorProduct := PolyMul(PolyMul(p1,p2),p3);
if factorProduct <> [o,z,z,z,z,z,z,o] then
    Error("factorization of t^7-1 over GF(2) failed");
fi;

# Each cubic is irreducible iff it has no root in GF(2).
EvalPolyAt := function(p, a)
    local value, power, i;
    value := z;
    power := o;
    for i in [1..Length(p)] do
        value := value + p[i] * power;
        power := power * a;
    od;
    return value;
end;
if EvalPolyAt(p2,z)=z or EvalPolyAt(p2,o)=z then
    Error("t^3+t+1 is reducible");
fi;
if EvalPolyAt(p3,z)=z or EvalPolyAt(p3,o)=z then
    Error("t^3+t^2+1 is reducible");
fi;

# Verify the row/column regularity of the Fano incidence structure.
if not ForAll(B, row -> Number(row, x -> x=o) = 3) then
    Error("some line does not contain exactly three points");
fi;
if not ForAll([1..7], j -> Number([1..7], i -> B[i][j]=o) = 3) then
    Error("some point does not lie on exactly three lines");
fi;

Print("FANO_SINGER_GF2: PASS\n");
Print("rank(B) = ", RankMat(B), "\n");
Print("kernel dimension = ", Length(kernelBasis), "\n");
Print("kernel cardinality = ", Length(kernelVectors), "\n");
Print("kernel basis (rows) = ", expectedKernelBasis, "\n");
Print("factorization (ascending coefficients) = (1+t)(1+t+t^3)(1+t^2+t^3)\n");
