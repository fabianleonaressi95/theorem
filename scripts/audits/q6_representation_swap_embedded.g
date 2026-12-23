#############################################################################
# T316 embedded W36 factor-swap audit.
#
# Run after loading the SHA-pinned Peter Webb reps.g, from repository root:
#   gap -q ~/gap-local/reps.g scripts/audits/q6_representation_swap_embedded.g
#
# The full audit reconstructs Q and its 36D direct summand. We then enlarge
# the permutation action by the literal coordinate swap (x,y)->(y,x), form
# the same quotient using the SAME invariant basis, and check that the first
# four quotient generator matrices agree. This pins the quotient coordinates.
#############################################################################

Read("scripts/audits/q6_representation_full_audit.g");;

Q6_swapPerm := PermList(List(Q6_points, Q6_pair ->
    Position(Q6_points, [Q6_pair[2], Q6_pair[1]])));;
Q6_extPerms := Concatenation(Q6_perms, [Q6_swapPerm]);;
Q6_extGroup := Group(Q6_extPerms);;

Q6_Assert(Order(Q6_swapPerm) = 2,
          "The literal factor swap is not an involution");
Q6_Assert(Size(Q6_extGroup) = 56448,
          "The extended permutation group does not have order 56448");

Q6_Rext := PermutationRep(Q6_extGroup, Q6_extPerms, Q6_F);;
# Reuse the exact same invariant basis, rather than recomputing FixedPoints.
Q6_InvExt := SubmoduleRep(Q6_Rext, Q6_fp);;
Q6_Qext := QuotientRep(Q6_Rext, Q6_fp);;
Q6_Assert(Q6_Qext.dimension = 60,
          "The extended quotient does not have dimension 60");

# The quotient coordinates must agree generator-by-generator with the
# original direct-product quotient. If not, the exported S_Q is not comparable
# with the decomposition basis from Q6_decQ and the audit aborts.
Q6_Assert(Q6_Qext.genimages{[1..4]} = Q6_Q.genimages,
          "Quotient coordinate conventions differ between the two builds");

Q6_SQ := Q6_Qext.genimages[5];;
Q6_Assert(Q6_SQ * Q6_SQ = IdentityMat(60, Q6_F),
          "The induced quotient swap does not square to identity");

# Select the already identified 36D component in the original Q decomposition.
Q6_B36 := Q6_decQ[Q6_Windices[1]];;
Q6_Assert(Length(Q6_B36) = 36 and Length(Q6_B36[1]) = 60,
          "The exported W36 inclusion basis has the wrong shape");
Q6_Assert(RankMat(Q6_B36) = 36,
          "The W36 inclusion basis does not have rank 36");

# Restrict the actual quotient swap to the embedded block. GAP's row-action
# convention gives B36*S_Q = T_actual*B36.
Q6_TactualRows := List(Q6_B36, Q6_row ->
    SolutionMat(Q6_B36, Q6_row * Q6_SQ));;
Q6_Assert(ForAll(Q6_TactualRows, Q6_row -> Q6_row <> fail),
          "The embedded W36 subspace is NOT invariant under the quotient swap");
Q6_Tactual := Q6_TactualRows;;
Q6_Assert(Q6_Tactual * Q6_B36 = Q6_B36 * Q6_SQ,
          "The restricted swap matrix fails the inclusion identity");

# Independently recover the unique abstract twisted intertwiner in the same
# W36 basis and compare it with the restriction just computed.
Q6_W36swap := rec(
    group := Q6_W36.group,
    field := Q6_W36.field,
    dimension := Q6_W36.dimension,
    genimages := [Q6_W36.genimages[3], Q6_W36.genimages[4],
                  Q6_W36.genimages[1], Q6_W36.genimages[2]]
);;
Q6_THom := Q6_GroupHomBasisFixed(Q6_W36, Q6_W36swap);;
Q6_Assert(Length(Q6_THom) = 1 and RankMat(Q6_THom[1]) = 36,
          "The abstract twisted Hom space is not one-dimensional");
Q6_Assert(Q6_Tactual = Q6_THom[1],
          "The embedded quotient swap differs from the unique abstract intertwiner");

# Check that S_Q implements the factor-exchange automorphism on Q.
Q6_factorSwapChecks := [
    Q6_Q.genimages[1] * Q6_SQ = Q6_SQ * Q6_Q.genimages[3],
    Q6_Q.genimages[2] * Q6_SQ = Q6_SQ * Q6_Q.genimages[4],
    Q6_Q.genimages[3] * Q6_SQ = Q6_SQ * Q6_Q.genimages[1],
    Q6_Q.genimages[4] * Q6_SQ = Q6_SQ * Q6_Q.genimages[2]
];;
Q6_Assert(ForAll(Q6_factorSwapChecks, Q6_ok -> Q6_ok),
          "The quotient swap does not exchange the two GL(3,2) factors");

Q6_ToBitRows := function(Q6_matrix)
    return List(Q6_matrix, Q6_row ->
        Concatenation(List(Q6_row, Q6_entry -> String(IntFFE(Q6_entry)))));
end;;

# Export matrices as JSON arrays of binary strings. This avoids GAP's
# ambiguous display formatting for nested lists and is decoded independently
# by Python's _decode_bit_rows routine.
Q6_JSONBitMatrix := function(Q6_matrix)
    local Q6_rows, Q6_out, Q6_i;
    Q6_rows := Q6_ToBitRows(Q6_matrix);
    Q6_out := "[";
    for Q6_i in [1..Length(Q6_rows)] do
        if Q6_i > 1 then
            Q6_out := Concatenation(Q6_out, ",\n");
        fi;
        Q6_out := Concatenation(Q6_out, "\"", Q6_rows[Q6_i], "\"");
    od;
    return Concatenation(Q6_out, "]");
end;;
Q6_JSONBitMatrixList := function(Q6_matrices)
    local Q6_parts, Q6_out, Q6_i;
    Q6_parts := List(Q6_matrices, Q6_JSONBitMatrix);
    Q6_out := "[";
    for Q6_i in [1..Length(Q6_parts)] do
        if Q6_i > 1 then
            Q6_out := Concatenation(Q6_out, ",");
        fi;
        Q6_out := Concatenation(Q6_out, Q6_parts[Q6_i]);
    od;
    return Concatenation(Q6_out, "]");
end;;

Q6_jsonPath := "research/q6_representation_audit/independent_checker/data/Q6_REP_001_embedded_swap.json";;
# PrintTo takes a filename (not an OutputTextFile stream). Passing a stream
# object here caused GAP to serialize the JSON payload as a GAP object, which
# made the first matrix invalid JSON. Write the assembled JSON string directly.
PrintTo(
    Q6_jsonPath,
    Concatenation(
        "{\n\"B36\":", Q6_JSONBitMatrix(Q6_B36),
        ",\n\"S_Q\":", Q6_JSONBitMatrix(Q6_SQ),
        ",\n\"T_actual\":", Q6_JSONBitMatrix(Q6_Tactual),
        ",\n\"rho_Q\":", Q6_JSONBitMatrixList(Q6_Q.genimages),
        "\n}\n"
    )
);;

Print("embedded_basis_rank=", RankMat(Q6_B36), "\n");
Print("quotient_swap_square=identity\n");
Print("factor_exchange_checks=", Q6_factorSwapChecks, "\n");
Print("actual_restriction_equals_unique_twisted_intertwiner=true\n");
Print("exported=research/q6_representation_audit/independent_checker/data/Q6_REP_001_embedded_swap.json\n");
Print("status=PASS_EMBEDDED_W36_SWAP\n");
