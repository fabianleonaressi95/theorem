# GEOM-NARESSI-08 — Singer action on the dual B7 face differential

## 1. Why D1 is a separate problem

GEOM-NARESSI-07 established a cyclic action on the dual graph complex
\[
C^0_{\mathrm{dual}}\xrightarrow{D_0}C^1_{\mathrm{dual}}.
\]
The dual cellular differential adds nine face stalks:
\[
C^1_{\mathrm{dual}}\xrightarrow{D_1}C^2_{\mathrm{dual}}.
\]
A permutation of the 21 edges does not automatically define a geometrically local action on the nine face stalks. Face frames are based at chosen dual vertices, and changing the base frame involves connection transport.

## 2. Induced action diagnostic

Let P1 be the cyclic permutation of the 21 oriented dual-edge stalks. The audit reconstructs the fitted rank-two matrix D1_fit from the nine oriented dual face boundaries and computes the candidate induced face operator
\[
P_2^{\mathrm{ind}}=D_{1,\mathrm{fit}}P_1D_{1,\mathrm{fit}}^+,
\]
where + denotes the Moore–Penrose pseudoinverse.

This is the canonical candidate when D1_fit has full row rank. The necessary and sufficient finite-dimensional condition for it to intertwine is that P1 preserve ker(D1_fit), checked by
\[
D_{1,\mathrm{fit}}P_1=P_2^{\mathrm{ind}}D_{1,\mathrm{fit}}.
\]

The audit separately measures:
- rank of D1_fit;
- intertwining residual;
- order-seven residual of the induced face operator;
- orthogonality residual;
- deviation from the expected local cell permutation A→A, B→B, v_i→v_(i+1);
- reconstruction and equivariance in the BGTD gauge;
- all seven constant character twists.

## 3. Interpretation rule

An induced linear action on the aggregate face cochain space is not automatically a local action on individual face stalks. A dense 9-by-9 block matrix, or a non-orthogonal map, would not justify calling it a geometric rank-two face-bundle action.

The audit therefore reports locality and orthogonality independently instead of assuming them. In particular, it does not identify a face action merely by permuting the face labels.

## 4. Epistemic status

The numerical status is supplied by the reproducible output of
\`\`\`bash
python scripts/audit_naressi_08_bgtd_singer_dual_D1.py
\`\`\`

- **NUMERIC** if the matrix identities and order-seven tests pass.
- **OPEN** for a canonical local face-stalk action unless locality and orthogonality are also verified.
- **OPEN** for the primal weighted BGTD sheaf, global Hodge-star naturality, Fano incidence maps and BBGN Majorana/torsion compatibility.

No claim of a full sheaf equivalence is made here.
