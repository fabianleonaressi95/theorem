# Dossier 23 — Supplement E: binocular relative-frame fibration, Fano/Singer cocycle and BBGN torsion

**Parent:** PR #2019, Hodge-compatible singlet-pair code.  
**Inputs reused:** Vieth–Müller/Panum binocular geometry; T303e–T303i two-Fano-frame results; T306 local S4-valued cocycle; T381 Fano–Singer torsion reduction; T386.13 parallel BBGN torsion; Zernike-to-Q6 modal bridge.  
**Status:** exact equivariant local-frame and torsion identities; 24-fibre 192-qubit Pauli audit is executable in the companion script. A single fixed-code action of all GL(3,2), and measured Zernike equivariance, remain OPEN.

## 1. The geometric variable already exists: Vieth–Müller and Panum

For symmetric eye centres
\[
C_L=(-b/2,0,0),\qquad C_R=(b/2,0,0),
\]
and fixation point \(F=(0,0,f)\), the ideal Vieth–Müller horopter is the circle
\[
x^2+(z-c)^2=R^2,\quad y=0,
\qquad
c=\frac{f^2-(b/2)^2}{2f},\quad
R=\frac{f^2+(b/2)^2}{2f}.
\]
The existing audit verifies zero binocular disparity on the visible front arc and nonzero disparity off it. The Panum region is not the horopter: it is the inverse image of a tolerance region in disparity space, modelled by
\[
\delta(X)^T\Sigma^{-1}\delta(X)\leq k^2.
\]
The same repository audit verifies two-ray triangulation numerically to machine precision. The baseline is indispensable; relative eye orientation alone does not determine depth.

Let \(R_L,R_R\in SO(3)\) be the two eye frames. Their common-frame invariant is
\[
Q_{\rm bin}=R_L^{-1}R_R.
\]
This is the relative-frame coordinate used below. It is not a new independent degree of freedom added to the existing six Majoranas: it is a geometric parameter over which the already-existing two-channel representation is fibred.

## 2. Two Fano copies and the local S4 cocycle

Use the existing base
\[
Q_6=\mathbb F_2^3{}_L\oplus\mathbb F_2^3{}_R.
\]
The two Fano factors are separately tagged. Their independent combinatorial action is
\[
G_L\times G_R=GL(3,2)_L\times GL(3,2)_R.
\]
For a single Fano factor, T306 chooses a section \(s(u)\) of the transitive seven-point orbit and the order-24 point stabilizer
\[
H=\operatorname{Stab}_{GL(3,2)}(e_1)\cong AGL(2,2)\cong S_4.
\]
The faithful local proper-rotation representation \(\rho:H\hookrightarrow SO(3)\) gives the state-dependent cocycle
\[
c(g,u)=\rho\!\left(s(gu)^{-1}g s(u)\right)\in SO(3),
\]
with exact identity
\[
\boxed{c(g_1g_2,u)=c(g_1,g_2u)c(g_2,u).}
\]
T306 exhaustively checks all \(168^2\cdot8=225,792\) group-pair/state triples, and the two-channel construction checks eye exchange on all \(168^2\cdot8^2=1,806,336\) cases.

This is how the full Fano group acts without contradicting
\[
GL(3,2)\not\hookrightarrow SO(3).
\]
It acts on the seven-point base and is represented on each local frame by an S4-valued cocycle. It is **not** a single faithful three-dimensional rotation representation of the whole 168-element group.

For two eyes, use independent cocycles \(A_L=c(g_L,u)\) and \(A_R=c(g_R,v)\). The relative-frame coordinate transforms by
\[
\boxed{Q\longmapsto Q'=A_L Q A_R^T.}
\]
Because the local image is the octahedral rotation group \(S_4\), the 24-element set of proper signed-permutation matrices is closed under this action.

## 3. Relative Hodge complex structure

For any \(Q\in SO(3)\), define on the six Majorana directions
\[
\boxed{
J_Q=
\begin{pmatrix}
0&-Q\\
Q^T&0
\end{pmatrix}.
}
\]
Then
\[
J_Q^T=-J_Q,\qquad J_Q^2=-I_6.
\]
At \(Q=I\), this is exactly the previously certified Hodge pairing
\[
J_H\gamma_i=\gamma_{i+3},\qquad
J_H\gamma_{i+3}=-\gamma_i.
\]
For the convention \(Q'=A_LQA_R^T\), direct block multiplication gives
\[
\boxed{
\operatorname{diag}(A_L,A_R)J_Q
\operatorname{diag}(A_L,A_R)^T=J_{Q'}.
}
\]
Thus independent local frame changes do not destroy the complex structure: they transport it to the corresponding fibre.

The associated paired Majoranas are
\[
\widetilde\gamma_{R,i}(Q)=\sum_j Q_{ij}\gamma_{j+3},
\qquad
c_i(Q)=\frac12\left(\gamma_i+i\widetilde\gamma_{R,i}(Q)\right),
\]
and the commuting involutions are
\[
K_i(Q)=i\gamma_i\widetilde\gamma_{R,i}(Q).
\]
They define rank-one vacuum and filled projectors
\[
P_0(Q)=\prod_i\frac{I-K_i(Q)}2,\qquad
P_3(Q)=\prod_i\frac{I+K_i(Q)}2.
\]
Their sum is a rank-two fibre. The diagonal/twisted-diagonal stabilizer of a fixed \(Q\) preserves this pair; independent left/right rotations move the pair covariantly from \(Q\) to \(Q'\).

This is a genuine relative-frame fibration, rather than a claim that two arbitrary triplets are automatically physical eyes.

## 4. The BBGN torsion is preserved by the same local cocycle

The BBGN 3-form is
\[
H=e^{012}-e^{345}
=\operatorname{vol}_L-\operatorname{vol}_R,
\qquad
K_T=\varepsilon(H)+\varepsilon(H)^*.
\]
For every \((A_L,A_R)\in SO(3)_L\times SO(3)_R\),
\[
\operatorname{vol}_L\mapsto\det(A_L)\operatorname{vol}_L
=\operatorname{vol}_L,
\]
\[
\operatorname{vol}_R\mapsto\det(A_R)\operatorname{vol}_R
=\operatorname{vol}_R.
\]
Therefore
\[
\boxed{H\mapsto H,\qquad K_T\mapsto K_T.}
\]
Every T306 local cocycle pair lies in this product rotation group, so the BBGN torsion is preserved by the two-channel Fano/Singer bundle action. This is compatible with T386.13, which already proves parallelism of \(K_T\) for its metric Cartan transports, with
\[
K_T^*=K_T,\qquad \operatorname{rank}K_T=28,
\qquad \operatorname{tr}(K_T^2)=32.
\]
Eye exchange swaps the two volume forms:
\[
\tau H\tau^{-1}=-H,\qquad
\tau K_T\tau^{-1}=-K_T.
\]
Hence the torsion is equivariant as an **exchange-odd line**, not invariant as a signed 3-form under eye exchange. This sign is part of the binocular structure and must not be discarded.

T381 separately proves the Fano incidence/Singer reduction for the uniform B7 cap torsion, including \(MR=RM\) and \(Mt_\pm=\pm(3\varepsilon/7){\bf1}\). That scalar incidence reduction and the Q6 exterior-operator torsion are compatible pieces of the programme, but they are not yet one identified chain-level torsion object.

## 5. The 192-qubit stabilizer sub-fibration

At \(Q=I\), Supplement C already certifies a 192-qubit stabilizer code of rank 191. For \(Q\) in the 24-element proper signed-permutation subgroup supplied by T306, every \(\widetilde\gamma_{R,i}(Q)\) is a signed existing Majorana generator. Thus each \(K_i(Q)\), and the two constraints
\[
K_1(Q)K_2(Q)=+I,\qquad K_2(Q)K_3(Q)=+I,
\]
have Pauli representatives in the existing 192-qubit dictionary.

The companion audit tests all 24 relative-frame fibres against the unchanged 189 CSS/spectator checks. It checks pairwise commutation and exact total stabilizer rank 191 in each fibre. This establishes a 24-fibre Pauli-compatible sub-fibration. It does **not** establish that every element of the full 168-element \(GL(3,2)\) normalizes one fixed Pauli stabilizer group. The global group acts by moving the base and transporting the fibre; that is the correct bundle-level statement.

## 6. Where the two-eye Zernike data enter

The existing Zernike bridge already has the correct non-forced interface. For each eye, retain its own coefficient map
\[
A_L,A_R\in\mathbb R^{8\times K},
\]
and a calibrated modal transport \(T(Q)\). For a binocular state \((l,r)\), form
\[
e_{(l,r)}=a_L(l)-T(Q)a_R(r),\qquad
E=(e_{(l,r)})_{(l,r)\in Q_6},
\]
and the positive semidefinite coupling
\[
K_Z=EE^T\succeq0.
\]
Double Zernike is pupil-coordinate × field-coordinate expansion **within each optical channel**. The binocular construction therefore retains two separate coefficient tensors \(C^L_{\alpha\beta}\) and \(C^R_{\alpha\beta}\), one for each eye; it does not identify Double Zernike with a left-pupil × right-pupil tensor product. A calibrated cross-eye modal transport \(T_{DZ}:V_R\to V_L\) is then required before residuals can be compared. Equivariance requires the measured coefficient maps and this transport to intertwine the local cocycle actions. The precise metric Gram kernel and covariance law are specified in GEOM-BB-18.

Three cautions are essential:
1. Zernike counts through radial order \(N\) are \((N+1)(N+2)/2\), giving 3, 6, 10, 15, 21 for \(N=1,2,3,4,5\); there is no natural seven-mode truncation.
2. The repository's first-64-mode Zeckendorf/Zernike bijection is a positional indexing convention, not an intertwiner: it does not preserve XOR, Hamming adjacency, Fano incidence or the \(1+7_L+7_R+49\) sectors.
3. Without measured/calibrated \(A_L,A_R,T(Q)\), Zernike-to-Fano/Singer covariance remains OPEN. The Gaussian Panum covariance is also a model parameter, not a universal physiological constant.

## 7. Epistemic ledger

| Claim | Status |
|---|---|
| Vieth–Müller zero-disparity locus and Panum disparity tube in the stated ideal model | PROVED / NUMERIC as in existing audit |
| Full Fano action via local S4-valued cocycle | EXACT_CERTIFICATE (T306) |
| Relative Hodge structure \(J_Q\) and its independent-frame covariance | EXACT_CERTIFICATE (block identities) |
| BBGN \(H\) and \(K_T\) preserved by local \(SO(3)_L\times SO(3)_R\) cocycle | PROVED |
| BBGN torsion odd under eye exchange | EXACT_CERTIFICATE |
| Rank-191 192-qubit Pauli fibre at all 24 local S4 relative frames | EXACT_CERTIFICATE if companion CI passes |
| Full \(GL(3,2)\) as automorphisms of one fixed physical Pauli code | OPEN |
| Identification of B7 T381 torsion with Q6 exterior \(K_T\) at chain level | OPEN |
| Measured double-Zernike coefficient equivariance | OPEN |
| Biological interpretation of the two Majorana triplets as the two eyes | CONDITIONAL |

## 8. Reproduction

\`\`\`bash
python scripts/audit_q6_binocular_hodge_fano_torsion.py
python scripts/audit_q6_singlet_pair_code.py
python scripts/audit_t306_fano_stabilizer_frame_cocycle.py
python scripts/audits/q6_bgn_parallel_torsion.py
\`\`\`

No merge is requested by this supplement.
