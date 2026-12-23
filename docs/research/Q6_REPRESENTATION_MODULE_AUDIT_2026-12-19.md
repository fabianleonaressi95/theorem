# Q6-REP-001 — permutation module and quotient: replay record (2026-12-19)

**Status:** EXACT COMPUTATIONAL OBSERVATION (user-run GAP session); mathematical interpretation qualified below.  
**Repository branch:** `research/q6-representation-audit`  
**Field:** \\(\mathbb F_2\\)

## 1. Scope and conventions

Let \\(H=GL(3,2)\\), \\(G=H\times H\\), and
\\[
X=\mathbb F_2^3\times\mathbb F_2^3,\qquad |X|=64.
\\]
The action is the product action on the two coordinates. Let
\\[
R=\mathbb F_2[X]
\\]
be the 64-dimensional permutation module. The orbit-indicator fixed submodule is denoted by \\(Inv\\), and
\\[
Q=R/Inv.
\\]

The GAP construction used row-vector right actions and the four generators of the direct product. The reconstructed permutation group had order 28224, with generator orders `[2,3,2,3]` and orbit sizes `[1,7,7,49]`. The representation was built with the local Peter Webb `reps.g` implementation at `/home/fabianleo/gap-local/reps.g`.

This record reports the commands and outputs explicitly pasted from the user's GAP session on 2026-12-19. No claim is made that this repository commit itself executes GAP or independently reruns the session.

## 2. Module dimensions and fixed points

Construction and outputs:

- `Size(H) = 168`
- `Size(G64) = 28224`
- four action generators, of orders `[2,3,2,3]`
- orbit sizes on 64 points: `[1,7,7,49]`
- `R64.dimension = 64`
- `Length(FixedPoints(R64)) = 4`
- `Inv.dimension = 4`
- `Q.dimension = 60`
- `Length(FixedPoints(Inv)) = 4`
- `Length(FixedPoints(Q)) = 0`

The quotient is formed by:

```gap
Inv := SubmoduleRep(R64, fp);;
Q := QuotientRep(R64, fp);;
```

## 3. Equivariant splitting certificate

The four orbit-indicator basis vectors were assembled into `inc` (4×64), and the retraction matrix was set to `p := TransposedMat(inc)` (64×4).

Observed checks:

- `DimensionsMat(inc) = [4,64]`
- `DimensionsMat(p) = [64,4]`
- `RankMat(inc) = 4`
- `RankMat(p) = 4`
- `inc*p = IdentityMat(4,F)` is `true`
- `64-RankMat(p) = 60`

Equivariance was tested generator by generator:

```gap
eqChecks := [];;
for k in [1..4] do
    Add(eqChecks,
        R64.genimages[k] * p = p * Inv.genimages[k]);
od;;
Print("Equivariance checks = ", eqChecks, "\\n");
Print("All equivariant = ", ForAll(eqChecks, x -> x), "\\n");
```

Output:

```text
Equivariance checks = [ true, true, true, true ]
All equivariant = true
```

Thus the session supplies an explicit G-equivariant retraction of the 64-dimensional permutation module onto the 4-dimensional invariant submodule. In particular, the short exact sequence splits, and the complementary kernel has dimension 60, matching \\(Q\\). This is an explicit splitting certificate; it does not rely on Maschke's theorem (the characteristic divides \\( |G|=168^2\\)).

## 4. Decomposition of the 60-dimensional quotient

The user reran:

```gap
decQ := Decompose(Q);;
Print("Component dimensions = ",
      List(decQ, Length), "\\n");

compsQ := List(decQ, b -> SubmoduleRep(Q,b));;
Print("Reconstructed dimensions = ",
      List(compsQ, r -> r.dimension), "\\n");

Print("Endomorphism dimensions = ",
      List(compsQ, r -> Length(HomBasis(r,r))), "\\n");
```

Output:

```text
Component dimensions = [ 6, 6, 6, 6, 36 ]
Reconstructed dimensions = [ 6, 6, 6, 6, 36 ]
Endomorphism dimensions = [ 1, 1, 1, 1, 1 ]
```

The pairwise Hom-dimension matrix was:

```text
[ [ 1, 0, 0, 1, 0 ],
  [ 0, 1, 1, 0, 0 ],
  [ 0, 1, 1, 0, 0 ],
  [ 1, 0, 0, 1, 0 ],
  [ 0, 0, 0, 0, 1 ] ]
```

The nonzero off-diagonal Hom spaces are exactly between components 1 and 4, and between components 2 and 3. Representative maps in both indicated directions were tested for full rank:

```gap
RankMat(HomBasis(compsQ[1],compsQ[4])[1]);  # 6
RankMat(HomBasis(compsQ[2],compsQ[3])[1]);  # 6
```

Both outputs were 6. Hence the observed block decomposition has the isomorphism pattern
\\[
Q\cong C_1\oplus C_2\oplus C_3\oplus C_4\oplus C_5,
\qquad C_1\cong C_4,\quad C_2\cong C_3,
\\]
with dimensions `[6,6,6,6,36]`. The one-dimensional endomorphism spaces certify that each of these five reconstructed blocks is indecomposable: a nontrivial direct-sum decomposition would yield a non-scalar idempotent endomorphism. They do **not** certify simplicity.

## 5. Composition factors: corrected log-based classification

### 5.1 Run-dependent MeatAxe submodule choices

The helper `ProperSubmodule` is not deterministic at the level of the selected proper submodule. In separate user-run sessions, applying it to the 36-dimensional indecomposable block `compsQ[5]` returned a proper submodule of dimension 9 in one run and dimension 18 in another. Both choices can occur and lead to different filtrations of the same block.

Consequently, names such as `subQ[5]`, `sub27`, or a list called `simple9` assembled from one particular descent must not be treated as canonical composition factors. A reported candidate list with dimensions `[18,9,0,9]` was an invalid assembly and is superseded by the four independently constructed `qFactors` of dimensions 9.

The dimension-18 descent in the current replay remains a valid filtration choice:
- the 36-dimensional block has a selected 18-dimensional submodule and an 18-dimensional quotient;
- each of those two 18-dimensional modules has a selected 9-dimensional submodule;
- this yields four 9-dimensional composition-factor candidates.

But this does **not** establish a unique order of the four simple factors in a radical series.

### 5.2 Corrected 9-dimensional factor identification

The earlier log already contains the corrected `GroupHomBasisFixed` computation. The first implementation error was traced to the fact that GAP's `NullspaceMat` returns a left kernel; the corrected construction uses `NullspaceMat(TransposedMat(v))` when solving the intertwining equations. The corrected routine independently reproduces the relevant Hom data.

For the four 9-dimensional `qFactors`, the reported Hom-dimension matrix against the four tensor candidates is:

```text
homDims = [
  [0,0,0,1],
  [0,1,0,0],
  [0,0,1,0],
  [1,0,0,0]
]
```

The full-rank intertwiner checks are:

```text
isoChecks = [
  [1,4,9,true],
  [2,2,9,true],
  [3,3,9,true],
  [4,1,9,true]
]
```

With
`tensorCandidates = [natL⊗natR, natL⊗dualR, dualL⊗natR, dualL⊗dualR]`,
the identification is:

| Factor | Isomorphic tensor candidate |
|---|---|
| `qFactors[1]` | `dualL ⊗ dualR` |
| `qFactors[2]` | `natL ⊗ dualR` |
| `qFactors[3]` | `dualL ⊗ natR` |
| `qFactors[4]` | `natL ⊗ natR` |

The four tensor candidates are reported absolutely irreducible. Therefore each nonzero intertwiner of rank 9 gives an isomorphism, and the reported checks identify all four 9-dimensional factors. The corrected `GroupHomBasisFixed` calculation is an independent intertwiner computation from the `HomBasis` method used in the representation audit.

### 5.3 The 3-dimensional factors and tensor-square consistency check

The corrected `GroupHomBasisFixed` routine also reproduces the 8×8 Hom-dimension matrix for the eight 3-dimensional composition factors, with 16 nonzero intertwiner checks of rank 3. This corroborates the pairing and identifications recorded in the earlier log.

As an independent consistency check, the natural 3-dimensional module for each `GL(3,2)` factor has composition factors (1,T,T^*,1). Tensoring the two four-factor series predicts:
- four trivial factors;
- each of (T_L,T_L^*,T_R,T_R^*) with multiplicity two;
- each of the four products (T_L^{(!*,)}\otimes T_R^{(!*,)}) once.

The total dimension is
[
4+4(2cdot3)+4(3cdot3)=4+24+36=64,
]
in agreement with the reported composition-factor profile of the 64-dimensional permutation module. This is a consistency check on multiplicities and dimensions, not a substitute for the explicit intertwiner certificates.

## 6. Equivariant splitting and provenance corrections

The splitting calculation has two reported equivalent checks:
- `eqChecks = [true,true,true,true]` for the four generator-wise equations
  `R64.genimages[k] * p = p * Inv.genimages[k]`;
- `ForAll(R64.genimages, g -> g*p = p)` is also reported `true`, since the action on the invariant orbit-indicator module is trivial.

The left inverse check `inc*p = IdentityMat(4,F)` is `true`.

The user reports the environment as GAP 4.11.1 and the SHA-256 of the local `reps.g` as `d2f421ff…47f8`. The abbreviated hash is preserved as supplied; the complete digest should be added when recovered. The definition of `ctG1` was also recovered in the earlier log.

## 7. Current status and remaining open items

**Established by the combined user-run logs and current replay:**
- the 64-point action, orbit sizes `[1,7,7,49]`, and the 64-dimensional permutation module;
- the 4-dimensional invariant submodule and 60-dimensional quotient;
- the explicit equivariant splitting checks;
- the quotient's `[6,6,6,6,36]` indecomposable-block dimensions, endomorphism dimensions, pairwise Hom matrix, and two full-rank 6-dimensional isomorphisms;
- the composition-factor dimension profile of eight 3-dimensional and four 9-dimensional factors;
- the corrected 9-dimensional factor-to-tensor-candidate identification via full-rank intertwiner checks;
- the corrected 8×8 Hom computation for the 3-dimensional factors, with 16 rank-3 intertwiner checks;
- the tensor-square dimension/multiplicity consistency check.

The epistemic status remains **EXACT COMPUTATIONAL OBSERVATION**, based on user-run GAP/MeatAxe computations and the recovered log. This is not yet a standalone reproducibility certificate because the complete clean script and all pinned inputs are not yet in the repository.

**Still open:**

1. **Order and duality of the four 9-dimensional factors in the radical/socle series of \\(W_{36}\\). CLOSED for the captured GAP filtration.** The current replay identifies the radical layers in order and matches them with the socle factors by full-rank intertwiners; it also verifies the reverse-order duality. See Section 9. This closes the order/duality comparison for this run, not the separate autonomous-reproducibility item.
2. **Autonomous reproducibility script.** A single clean `.g` script is still needed, with deterministic basis choices, the corrected `GroupHomBasisFixed` implementation, explicit assertions, and version/hash provenance. In particular, do not hard-code run-dependent `ProperSubmodule` choices as if canonical.
3. **600-cell / binary icosahedral calculation.** The status and contents of `binary_icosahedral_600_cell.g` have not yet been inspected in this audit.

The earlier proposed final-step check of `IsIrreducibleRep` and `IsAbsolutelyIrreducibleRep` should be understood in light of the corrected historical log: the user reports that the four 9D tensor candidates are already absolutely irreducible and that the corrected intertwiner checks identify the `qFactors`. The autonomous script should reproduce these predicates and intertwiner certificates rather than treating them as wholly unverified.

## 8. Next requested output

The requested radical/socle comparison and duality checks have now been supplied in the 2026-12-19 GAP replay. Their outputs and interpretation are recorded in Section 9. Remaining work is the autonomous reproducibility script and inspection of `binary_icosahedral_600_cell.g`.


## 9. Radical–socle order and duality: completed GAP replay (2026-12-19)

The current GAP session retained the representation records for the radical and socle series of the 36-dimensional indecomposable block (W_{36}=C_5). The radical-series factor records were obtained as `radFactors := radW36[2]`; their dimensions were `[9,18,9]`. The middle 18-dimensional radical layer decomposed under `Decompose` into two 9-dimensional direct summands, reconstructed as `radMiddleComps`. Thus the four simple radical factors, in the order used for this comparison, were:

```gap
radSimpleFactors := [
    radFactors[1],
    radMiddleComps[1],
    radMiddleComps[2],
    radFactors[3]
];;
```

Their dimensions were `[9,9,9,9]`, and the four MeatAxe irreducibility checks returned:

```text
radSimpleIrred = [ true, true, true, true ]
```

The socle factors were ordered as the first, two middle direct summands, and last factor:

```gap
socleFactors := [
    socW36[2][1],
    middleComps[1],
    middleComps[2],
    socW36[2][3]
];;
```

They also had dimensions `[9,9,9,9]` and all four MeatAxe irreducibility checks returned true.

### 9.1 Socle-to-radical matching

Using the corrected `GroupHomBasisFixed` routine, the Hom-dimension matrix (rows: socle factors; columns: radical factors in the order above) was:

```text
socRadHom = [
  [1,0,0,0],
  [0,1,0,0],
  [0,0,1,0],
  [0,0,0,1]
]
```

The nonzero intertwiners had ranks:

```text
socRadIsoChecks = [
  [1,1,9],
  [2,2,9],
  [3,3,9],
  [4,4,9]
]
```

Therefore the socle and radical simple factors match in the same captured order: (S_i\cong R_i) for (i=1,2,3,4). In particular, the middle semisimple layer has the same two nonisomorphic simple summands in both decompositions; their ordering is the ordering returned by the corresponding `Decompose` calls.

### 9.2 Explicit duality matching

The duals of the four radical simple factors were constructed with `List(radSimpleFactors, DualRep)`. The Hom-dimension matrix (rows: socle factors; columns: dual radical factors in radical order) was:

```text
socDualRadHom = [
  [0,0,0,1],
  [0,0,1,0],
  [0,1,0,0],
  [1,0,0,0]
]
```

The nonzero intertwiners had full rank:

```text
socDualRadIsoChecks = [
  [1,4,9],
  [2,3,9],
  [3,2,9],
  [4,1,9]
]
```

Consequently, the verified duality correspondence is:
[
S_1\cong R_4^*,\qquad
S_2\cong R_3^*,\qquad
S_3\cong R_2^*,\qquad
S_4\cong R_1^*.
]
Equivalently, the dual of the radical factor sequence is identified with the socle factor sequence in reverse order. These are actual module isomorphisms, not merely equalities of dimensions: every displayed nonzero Hom space has a computed rank-9 intertwiner.

### 9.3 Tensor labels of the ordered socle/radical factors

The independently reconstructed tensor candidates were ordered as
[
(T_L\otimes T_R,\ T_L\otimes T_R^*,\ T_L^*\otimes T_R,\ T_L^*\otimes T_R^*).
]
The socle-to-tensor Hom matrix was:
```text
[
  [1,0,0,0],
  [0,0,1,0],
  [0,1,0,0],
  [0,0,0,1]
]
```
with full-rank checks:
```text
socleTensorIsoChecks = [
  [1,1,9],
  [2,3,9],
  [3,2,9],
  [4,4,9]
]
```
Since the socle and radical factors match in the same order, this also labels the ordered radical factors:
[
(R_1,R_2,R_3,R_4)\cong
(T_L\otimes T_R,\
 T_L^*\otimes T_R,\
 T_L\otimes T_R^*,\
 T_L^*\otimes T_R^*).
]
The two middle factors are nonisomorphic, as already confirmed by the diagonal 2×2 Hom matrix for the two middle socle summands and their one-dimensional endomorphism spaces.

### 9.4 Epistemic status

**EXACT COMPUTATIONAL OBSERVATION (user-run GAP 4.11.1 / MeatAxe replay).** This closes the factor-order and duality comparison for the recorded radical/socle decompositions of (W_{36}). It does not by itself provide a standalone proof independent of the GAP implementation, a deterministic clean replay script, or a Lean formalization. The exact basis-level decomposition of the 18-dimensional middle semisimple layer is tied to the recorded `Decompose` outputs; the isomorphism types and duality pairings are independently checked by the corrected intertwiner solver.


### 9.5 Assignment of the four simple modules to head, middle, and socle

The final direct comparison was performed using the independently reconstructed tensor candidates in the fixed order
`[natL⊗natR, natL⊗dualR, dualL⊗natR, dualL⊗dualR]`.
The radical factors were assembled in the order `[radFactors[1], radMiddleComps[1], radMiddleComps[2], radFactors[3]]`. Their dimensions were `[9,9,9,9]`, and the MeatAxe irreducibility results were `[true,true,true,true]`.

The user-run GAP output for the direct radical-to-tensor comparison was:

```text
radTensorHom = [
  [1,0,0,0],
  [0,0,1,0],
  [0,1,0,0],
  [0,0,0,1]
]

radTensorIsoChecks = [
  [1,1,9],
  [2,3,9],
  [3,2,9],
  [4,4,9]
]
```

Every nonzero Hom space therefore supplied a rank-9 intertwiner, establishing the following isomorphisms in the recorded factor order:
[
R_1\cong T_L\otimes T_R,\quad
R_2\cong T_L^*\otimes T_R,\quad
R_3\cong T_L\otimes T_R^*,\quad
R_4\cong T_L^*\otimes T_R^*.
]

The radical series basis dimensions were `[36,27,9,0]`, and the radical factor dimensions were `[9,18,9]`. With the standard convention that the radical factors are listed from the head (top) toward the socle (bottom), the resulting Loewy layers are therefore:

[
\operatorname{head}(W_{36})\cong T_L\otimes T_R,
]
[
\operatorname{middle}(W_{36})\cong
(T_L^*\otimes T_R)\oplus(T_L\otimes T_R^*),
]
[
\operatorname{soc}(W_{36})\cong T_L^*\otimes T_R^*.
]

This assignment is independently consistent with the socle-to-tensor matrix and rank checks in Section 9.3, and with the identity socle-to-radical Hom matrix in Section 9.1. The middle summands are nonisomorphic simples; the 2×2 Hom matrix between them is diagonal with diagonal entries 1, and each has a one-dimensional endomorphism space.

The reverse-order duality from Section 9.2 is also explicit:
[
S_1\cong R_4^*,\quad S_2\cong R_3^*,\quad
S_3\cong R_2^*,\quad S_4\cong R_1^*.
]
Thus the factor assignment predicted by the hand-derived (U_L\boxtimes U_R) explanation is now **verified at the level of the Loewy simple factors and their tensor labels**. This does not yet prove the stronger module isomorphism (W_{36}\cong U_L\boxtimes U_R); that requires an explicit full-module intertwiner or an independent structural proof.



## 10. Full 36-dimensional tensor-product isomorphism

The final user-run GAP computation constructs the two 6-dimensional factor modules from the already reconstructed quotient summands. The generator-triviality tests identify `compsQ[2]` as nontrivial on the left factor and trivial on the right, and `compsQ[1]` as trivial on the left factor and nontrivial on the right. Thus the chosen modules are:

```gap
UL := compsQ[2];;
UR := compsQ[1];;
W36 := compsQ[5];;
U36 := TensorProductRep(UL,UR);;
```

The dimensions printed by GAP were `UL=6`, `UR=6`, `W36=36`, and `U36=36`. The corrected intertwiner solver was then applied:

```gap
WtoU := GroupHomBasisFixed(W36,U36);;
Print("dim Hom(W36,U36) = ", Length(WtoU), "\\n");
Print("Ranks of Hom basis = ", List(WtoU, RankMat), "\\n");

P := WtoU[1];;
Print("Selected intertwiner rank = ", RankMat(P), "\\n");

generatorChecks := List([1..4],
    k -> W36.genimages[k] * P =
         P * U36.genimages[k]);;
Print("Generator equations = ", generatorChecks, "\\n");
Print("All generator equations hold = ",
      ForAll(generatorChecks, x -> x), "\\n");
```

User-reported output:

```text
dim Hom(W36,U36) = 1
Ranks of Hom basis = [ 36 ]
Invertible intertwiner indices = [ 1 ]
Selected intertwiner rank = 36
Generator equations = [ true, true, true, true ]
All generator equations hold = true
```

Therefore the unique nonzero element of the one-dimensional Hom space is invertible, and it intertwines all four generators. Since the scalar field is \\(\mathbb F_2\\), its only nonzero scalar is 1; the isomorphism is consequently unique as a linear intertwiner in this fixed pair of representation bases. In particular, this establishes the full module isomorphism
[
\boxed{W_{36}\cong U_L\boxtimes U_R}
]
for the captured GAP representation records, not merely an agreement of composition factors or Loewy layers.

**Epistemic status: EXACT COMPUTATIONAL OBSERVATION.** The full-rank intertwiner and all four generator equations were computed in the user's GAP 4.11.1 session with the corrected `GroupHomBasisFixed` routine. The actual 36×36 entries of `P` were not printed in the supplied transcript, so this record preserves the exact construction and rank/equivariance checks but not a serialized matrix. A clean deterministic replay script that reconstructs and asserts these results remains required for autonomous reproducibility. This computation does not, by itself, establish a formal Lean proof.


## 11. Autonomous replay script added (execution pending)

The repository now contains a full replay path for the 36-dimensional tensor
isomorphism:

- `scripts/audits/q6_representation_full_audit.g` reconstructs the
  (GL(3,2)\times GL(3,2)) Cartesian action, the 64-dimensional permutation
  module, its 4-dimensional fixed submodule and 60-dimensional quotient,
  selects the factor-supported 6-dimensional modules by their generator
  actions, reconstructs the 36-dimensional tensor product, and solves the
  intertwining equations directly.
- `scripts/audits/run_q6_representation_full_audit.sh` checks the
  user-reported SHA-256 of the external Peter Webb source before launching
  GAP 4.11.1.
- The GAP script performs small-module Hom sanity checks, asserts
  (dim\operatorname{Hom}_G(W_{36},U_L\boxtimes U_R)=1), asserts rank 36,
  checks all four generator equations, and writes the actual matrix to
  `research/q6_representation_audit/Q6_REP_001_intertwiner_P.g`.

Run from the repository root:

```sh
bash scripts/audits/run_q6_representation_full_audit.sh
```

The launcher defaults to `$HOME/gap-local/reps.g`; set `Q6_REPS_GAP` to
override the path. It currently pins the supplied digest
`d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8`.

**Replay status: PASSED by the user in GAP 4.11.1 (2026-12-19).** The launcher
completed with `status=PASS_FULL_36D_TENSOR_ISOMORPHISM`; it reported
`dim_Hom_W36_U36=1`, `Hom_basis_ranks=[36]`, `intertwiner_rank=36`, and
`generator_equations=[true,true,true,true]`. The external `reps.g` checksum
matched the pinned digest. The generated matrix file was subsequently supplied
as an upload and inspected: 11,185 bytes, one `Q6_P` assignment, 36 rows of
36 entries over GF(2), and a terminating `];;`. Its SHA-256 is
`5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`. The matrix bytes are not yet committed in this repository; the
hash and structural inspection are recorded here pending a repository-side
file upload.


## 12. Serialized intertwiner: supplied artifact and digest

The user supplied the exact output `Q6_REP_001_intertwiner_P.g` generated by the successful replay. Inspection of the uploaded bytes found:

- size: `11185` bytes;
- one assignment, `Q6_P := ... ;;`;
- matrix shape: `36 × 36` (36 rows, each with 36 GF(2) entries);
- SHA-256: `5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`.

The file contains GAP finite-field entries `Z(2)^0` and `0*Z(2)`. The digest is computed over the exact uploaded bytes. The serialized matrix is supplied for archival, but this repository copy is pending because the GitHub file-writing interface available in this session accepts text content rather than a local upload path.
