# Q6–Spin(4): left/right quaternionic audit

**Status:** exact finite-group certificate plus an analytic rotation identity.  
**Scope:** reuses the quaternionic fibre and Sp(1) link construction merged in PR #676 and the active-plane Dirac audit in PR #1679. The natural Q6 permutation representation is further audited in [the companion no-go note](Q6_SPIN4_PERMUTATION_MODULE_NO_GO.md).

## 1. Spin(4) action

The real quaternion algebra is \(\mathbb H\cong\mathbb R^4\). Unit quaternions act from the left and right:
\[
q\mapsto u_L q u_R^{-1},\qquad (u_L,u_R)\in SU(2)_L\times SU(2)_R.
\]
The kernel is \(\{(1,1),(-1,-1)\}\), hence
\[
SO(4)\cong (SU(2)_L\times SU(2)_R)/\mathbb Z_2.
\]
The two factors commute as actions on \(\mathbb H\).

## 2. Exact finite certificate

The standard-library audit restricts both factors to
\[
Q_8=\{\pm1,\pm i,\pm j,\pm k\}.
\]
It constructs 4-by-4 integer matrices for left and right multiplication and checks orthogonality, determinant +1, left/right commutation, the diagonal central kernel, closure, and image order \(64/2=32\). These are exact integer-matrix checks.

## 3. Where 22.5 degrees enters

Write
\[
u_L=\cos\alpha+i\sin\alpha,\qquad
u_R=\cos\beta+i\sin\beta.
\]
For \(q=a+bi+cj+dk\), the action rotates the two orthogonal coordinate planes by
\[
(a,b):\ \alpha-\beta,\qquad
(c,d):\ \alpha+\beta.
\]
The signs follow the basis convention \((1,i,j,k)\).

Taking \(\alpha=\beta=\pi/16\) gives plane angles \(0\) and \(\pi/8\). Taking \(\alpha=-\beta=\pi/16\) gives \(\pi/8\) and \(0\). Thus 22.5 degrees can arise as a sum or difference of two Spin(4) parameters of 11.25 degrees. This is an exact analytic identity; it does not show that Q6, the Vesica, or the Jitterbug dynamically selects these parameters.

## 4. Relation to Q6

The state set is
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3,\qquad |Q_6|=64.
\]
Its natural product action is by \(G=GL(3,2)_L\times GL(3,2)_R\). The four state orbits have sizes \(1,7,7,49\). This orbit partition must not be confused with the irreducible decomposition of the 64-dimensional real permutation module.

The merged PR #676 uses a blockwise real module \(\mathbb H^{16}\); its right Sp(1) link action commutes with the left quaternionic fibre action. PR #1679 audits the associated active-plane covariant Dirac-type matrix.

The companion representation audit proves that the natural \(\mathbb R[Q_6]\) permutation module has decomposition
\[
4\cdot\mathbf1\oplus2W_{6,L}\oplus2W_{6,R}\oplus(W_{6,L}\otimes W_{6,R}),
\]
and admits no complex or quaternionic structure commuting with the full natural \(G\)-action. Thus there is no invertible full-\(G\)-equivariant identification of this natural permutation module with a quaternionic module carrying a commuting quaternionic structure.

This obstruction does not invalidate the enlarged \(\mathbb H^{16}\) construction in PR #676. It distinguishes that internal-fibre extension from an equivariant quaternionic realization of the natural permutation action.

## 5. Remaining intertwiner problem

A valid next step must change or restrict at least one of the structures: use a proper subgroup of \(G\), select a submodule, permit a non-invertible intertwiner, or enlarge the module with a specified internal fibre. For chosen representations, test
\[
\Phi\rho_{Q6}(g)=\rho_{\mathrm{target}}(g)\Phi
\]
and compute the exact rank, kernel, image, and commutant. The natural full-\(G\) quaternionic identification is obstructed; a restricted-subgroup or enlarged-fibre intertwiner remains open.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| Left/right quaternionic multiplications commute | **EXACT_CERTIFICATE** |
| Finite Q8 × Q8 image in SO(4) has order 32 | **EXACT_CERTIFICATE** |
| Spin(4) plane angles are alpha minus beta and alpha plus beta | **ANALYTIC_EXACT** |
| pi/8 arises from two pi/16 parameters | **ANALYTIC_EXACT** |
| Natural Q6 permutation module has no full-G-equivariant complex/quaternionic structure | **PROVED** |
| A restricted-subgroup or enlarged-fibre intertwiner exists | **OPEN** |
| Q6 dynamically selects the 22.5-degree twist | **OPEN** |
| A physical extra dimension or portal follows | **NOT ESTABLISHED** |

## 7. Reproducibility

Run `python audits/q6_spin4_left_right_audit.py` and `python -m unittest discover -s tests -p "test_q6_spin4_left_right_audit.py" -v`. The finite-group certificate uses only the Python standard library and no floating-point arithmetic.
