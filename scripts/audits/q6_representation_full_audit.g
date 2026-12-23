#############################################################################
# Q6-REP-001: full 36-dimensional tensor-product intertwiner replay.
#
# Run from repository root through:
#   scripts/audits/run_q6_representation_full_audit.sh
#
# The wrapper loads the externally maintained Peter Webb reps.g file first
# and verifies its recorded SHA-256. This script uses no random submodule
# selection: it identifies the 6D summands by their factor actions and the
# 36D summand by dimension.
#############################################################################

Q6_Assert := function(condition, message)
    if not condition then
        Error(Concatenation("Q6-REP-001 FAIL: ", message));
    fi;
end;;

Q6_Assert(IsBoundGlobal("Rep") and IsBoundGlobal("PermutationRep") and
          IsBoundGlobal("FixedPoints") and IsBoundGlobal("SubmoduleRep") and
          IsBoundGlobal("QuotientRep") and IsBoundGlobal("Decompose") and
          IsBoundGlobal("TensorProductRep"),
          "Peter Webb reps.g was not loaded before this script");

Q6_Assert(GAPInfo.Version = "4.11.1",
          Concatenation("Expected GAP 4.11.1, got ", GAPInfo.Version));

Q6_F := GF(2);;
Q6_V := Q6_F^3;;
Q6_H := GL(3,2);;
Q6_glgens := GeneratorsOfGroup(Q6_H);;
Q6_nGLgens := Length(Q6_glgens);;

Q6_Assert(Size(Q6_H) = 168, "GL(3,2) has unexpected order");
Q6_Assert(Q6_nGLgens = 2, "Expected the recorded two-generator GL(3,2) presentation");

# Build the 64-point Cartesian product action. The order of the four
# generators is left-factor generators followed by right-factor generators.
Q6_vectors := Elements(Q6_V);;
Q6_points := Cartesian(Q6_vectors, Q6_vectors);;
Q6_Assert(Length(Q6_points) = 64, "Cartesian point set does not have size 64");

Q6_leftPerms := List(Q6_glgens, Q6_g ->
    PermList(List(Q6_points, Q6_pair ->
        Position(Q6_points, [Q6_pair[1] * Q6_g, Q6_pair[2]]))));;

Q6_rightPerms := List(Q6_glgens, Q6_g ->
    PermList(List(Q6_points, Q6_pair ->
        Position(Q6_points, [Q6_pair[1], Q6_pair[2] * Q6_g]))));;

Q6_perms := Concatenation(Q6_leftPerms, Q6_rightPerms);;
Q6_permGroup := Group(Q6_perms);;
Q6_G := DirectProduct(Q6_H, Q6_H);;
Q6_gens := GeneratorsOfGroup(Q6_G);;

Q6_Assert(Length(Q6_gens) = 4, "Direct product does not have four recorded generators");
Q6_Assert(List(Q6_gens, Order) = [2,3,2,3],
          "Direct-product generator order differs from recorded [2,3,2,3]");
Q6_Assert(Size(Q6_G) = 28224, "Direct product has unexpected order");
Q6_Assert(Size(Q6_permGroup) = 28224, "Cartesian action is not faithful");

Q6_orbits := Orbits(Q6_permGroup, [1..64]);;
Q6_orbitSizes := SortedList(List(Q6_orbits, Length));;
Q6_Assert(Q6_orbitSizes = [1,7,7,49], "Unexpected product-action orbit sizes");

Q6_R := PermutationRep(Q6_G, Q6_perms, Q6_F);;
Q6_Assert(Q6_R.dimension = 64, "Permutation module is not 64-dimensional");

Q6_fp := FixedPoints(Q6_R);;
Q6_Assert(Length(Q6_fp) = 4, "Fixed subspace does not have dimension four");

Q6_Inv := SubmoduleRep(Q6_R, Q6_fp);;
Q6_Q := QuotientRep(Q6_R, Q6_fp);;
Q6_Assert(Q6_Inv.dimension = 4, "Invariant submodule has wrong dimension");
Q6_Assert(Q6_Q.dimension = 60, "Permutation quotient has wrong dimension");
Q6_Assert(Length(FixedPoints(Q6_Q)) = 0,
          "The 60D quotient unexpectedly has fixed vectors");

# Reconstruct the quotient summands. Their ordering is not assumed below.
Q6_decQ := Decompose(Q6_Q);;
Q6_compsQ := List(Q6_decQ, Q6_basis ->
    SubmoduleRep(Q6_Q, Q6_basis));;
Q6_componentDims := SortedList(List(Q6_compsQ, Q6_rep -> Q6_rep.dimension));;
Q6_Assert(Q6_componentDims = [6,6,6,6,36],
          "Quotient decomposition does not have dimensions 6,6,6,6,36");

Q6_Windices := Filtered([1..Length(Q6_compsQ)],
    Q6_i -> Q6_compsQ[Q6_i].dimension = 36);;
Q6_sixIndices := Filtered([1..Length(Q6_compsQ)],
    Q6_i -> Q6_compsQ[Q6_i].dimension = 6);;
Q6_Assert(Length(Q6_Windices) = 1, "Could not uniquely select the 36D block");
Q6_Assert(Length(Q6_sixIndices) = 4, "Could not select four 6D blocks");

Q6_isTrivialOn := function(Q6_rep, Q6_genIndices)
    return ForAll(Q6_genIndices, Q6_k ->
        Q6_rep.genimages[Q6_k] =
            IdentityMat(Q6_rep.dimension, Q6_F));
end;;

Q6_leftIndices := Filtered(Q6_sixIndices, Q6_i ->
    not Q6_isTrivialOn(Q6_compsQ[Q6_i], [1..Q6_nGLgens]) and
        Q6_isTrivialOn(Q6_compsQ[Q6_i],
            [Q6_nGLgens+1..2*Q6_nGLgens]));;

Q6_rightIndices := Filtered(Q6_sixIndices, Q6_i ->
    Q6_isTrivialOn(Q6_compsQ[Q6_i], [1..Q6_nGLgens]) and
    not Q6_isTrivialOn(Q6_compsQ[Q6_i],
            [Q6_nGLgens+1..2*Q6_nGLgens]));;

Q6_Assert(Length(Q6_leftIndices) = 2,
          "Expected two 6D components supported on the left factor");
Q6_Assert(Length(Q6_rightIndices) = 2,
          "Expected two 6D components supported on the right factor");

# Either member of each isomorphism pair is a valid choice. Choosing the
# first returned component fixes the basis convention for this replay.
Q6_UL := Q6_compsQ[Q6_leftIndices[1]];;
Q6_UR := Q6_compsQ[Q6_rightIndices[1]];;
Q6_W36 := Q6_compsQ[Q6_Windices[1]];;
Q6_U36 := TensorProductRep(Q6_UL, Q6_UR);;

Q6_Assert(Q6_UL.dimension = 6 and Q6_UR.dimension = 6,
          "The selected factor modules are not both 6-dimensional");
Q6_Assert(Q6_W36.dimension = 36 and Q6_U36.dimension = 36,
          "The target and source modules are not both 36-dimensional");

# Correct right-action Hom solver.
# For row-vector actions, a morphism X:M->N satisfies M_g X = X N_g.
# The equations are assembled as E*x^T=0 for row-major vec(X).
# GAP NullspaceMat returns a LEFT nullspace, so use NullspaceMat(E^T).
Q6_GroupHomBasisFixed := function(Q6_M, Q6_N)
    local Q6_m, Q6_n, Q6_r, Q6_Fld, Q6_equations,
          Q6_g, Q6_i, Q6_j, Q6_a, Q6_b, Q6_row,
          Q6_index, Q6_kernel, Q6_v;

    if Q6_M.group <> Q6_N.group then
        Error("Hom solver: representations have different groups");
    fi;
    if Q6_M.field <> Q6_N.field then
        Error("Hom solver: representations have different fields");
    fi;

    Q6_m := Q6_M.dimension;
    Q6_n := Q6_N.dimension;
    Q6_r := Length(Q6_M.genimages);
    Q6_Fld := Q6_M.field;

    if Q6_m = 0 or Q6_n = 0 then
        return [];
    fi;
    if Length(Q6_N.genimages) <> Q6_r then
        Error("Hom solver: generator list lengths differ");
    fi;

    Q6_equations := [];
    for Q6_g in [1..Q6_r] do
        for Q6_i in [1..Q6_m] do
            for Q6_j in [1..Q6_n] do
                Q6_row := List([1..Q6_m*Q6_n],
                    Q6_x -> Zero(Q6_Fld));

                # Coefficients of (M_g X)[i,j].
                for Q6_a in [1..Q6_m] do
                    Q6_index := (Q6_a-1)*Q6_n + Q6_j;
                    Q6_row[Q6_index] :=
                        Q6_row[Q6_index] +
                        Q6_M.genimages[Q6_g][Q6_i][Q6_a];
                od;

                # Subtract coefficients of (X N_g)[i,j].
                for Q6_b in [1..Q6_n] do
                    Q6_index := (Q6_i-1)*Q6_n + Q6_b;
                    Q6_row[Q6_index] :=
                        Q6_row[Q6_index] -
                        Q6_N.genimages[Q6_g][Q6_b][Q6_j];
                od;

                Add(Q6_equations, Q6_row);
            od;
        od;
    od;

    Q6_kernel := NullspaceMat(TransposedMat(Q6_equations));;
    return List(Q6_kernel, Q6_v ->
        List([1..Q6_m], Q6_i ->
            Q6_v{[(Q6_i-1)*Q6_n+1..Q6_i*Q6_n]}));
end;;

# Small-module sanity checks: the identity maps must span each
# endomorphism space, while the two factor-supported modules are distinct.
Q6_ULend := Q6_GroupHomBasisFixed(Q6_UL, Q6_UL);;
Q6_URend := Q6_GroupHomBasisFixed(Q6_UR, Q6_UR);;
Q6_crossHom := Q6_GroupHomBasisFixed(Q6_UL, Q6_UR);;
Q6_Assert(Length(Q6_ULend) = 1 and RankMat(Q6_ULend[1]) = 6,
          "Left 6D module endomorphism-space sanity check failed");
Q6_Assert(Length(Q6_URend) = 1 and RankMat(Q6_URend[1]) = 6,
          "Right 6D module endomorphism-space sanity check failed");
Q6_Assert(Length(Q6_crossHom) = 0,
          "Left and right 6D modules unexpectedly have a nonzero Hom");

Q6_HomBasis := Q6_GroupHomBasisFixed(Q6_W36, Q6_U36);;
Q6_homDim := Length(Q6_HomBasis);;
Q6_homRanks := List(Q6_HomBasis, RankMat);;

Print("Q6-REP-001 FULL TENSOR INTERTWINER REPLAY\n");
Print("GAP_version=", GAPInfo.Version, "\n");
Print("field=GF(2)\n");
Print("group_order=", Size(Q6_G), "\n");
Print("orbit_sizes=", Q6_orbitSizes, "\n");
Print("quotient_component_dimensions=",
      List(Q6_compsQ, Q6_rep -> Q6_rep.dimension), "\n");
Print("left_6D_component_indices=", Q6_leftIndices, "\n");
Print("right_6D_component_indices=", Q6_rightIndices, "\n");
Print("W36_component_index=", Q6_Windices, "\n");
Print("dim_Hom_W36_U36=", Q6_homDim, "\n");
Print("Hom_basis_ranks=", Q6_homRanks, "\n");

Q6_Assert(Q6_homDim = 1,
          "Expected one-dimensional Hom(W36,U_L tensor U_R)");
Q6_Assert(Q6_homRanks = [36],
          "The unique Hom basis map is not invertible");

Q6_P := Q6_HomBasis[1];;
Q6_generatorChecks := List([1..Length(Q6_gens)], Q6_k ->
    Q6_W36.genimages[Q6_k] * Q6_P =
        Q6_P * Q6_U36.genimages[Q6_k]);;

Print("intertwiner_rank=", RankMat(Q6_P), "\n");
Print("generator_equations=", Q6_generatorChecks, "\n");

Q6_Assert(RankMat(Q6_P) = 36, "Intertwiner matrix does not have rank 36");
Q6_Assert(ForAll(Q6_generatorChecks, Q6_ok -> Q6_ok),
          "At least one generator intertwining equation failed");

# Save the actual matrix as executable GAP data, not merely its rank.
# Run this script from the repository root.
PrintTo("research/q6_representation_audit/Q6_REP_001_intertwiner_P.g",
        "Q6_P := ", Q6_P, ";;\n");

Print("saved_intertwiner=research/q6_representation_audit/Q6_REP_001_intertwiner_P.g\n");
Print("status=PASS_FULL_36D_TENSOR_ISOMORPHISM\n");
