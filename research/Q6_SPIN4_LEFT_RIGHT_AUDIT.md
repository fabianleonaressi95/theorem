# Q6–Spin(4): left/right quaternionic audit

**Status:** research audit; exact finite-group certificate plus an analytic rotation identity.  
**Scope:** reuses the quaternionic fibre and Sp(1) link construction merged in PR #676 and the active-plane Dirac audit in PR #1679. It does not redefine either construction.

## 1. The mathematical question

The real quaternion algebra is
\[
\mathbb H\cong\mathbb R^4.
\]
Unit quaternions act from the left and right. The standard Spin(4) action is
\[
q\mapsto u_L q u_R^{-1},\qquad (u_L,u_R)\in SU(2)_L\times SU(2)_R,
\]
with kernel \(\{(1,1),(-1,-1)\}\). Hence
\[
SO(4)\cong (SU(2)_L\times SU(2)_R)/\mathbb Z_2.
\]
The two factors commute as actions on \(\mathbb H\).

## 2. Exact finite certificate

The accompanying standard-library audit restricts both factors to
\[
Q_8=\{\pm1,\pm i,\pm j,\pm k\}.
\]
It constructs 4-by-4 integer matrices for left and right multiplication and checks orthogonality, determinant +1, left/right commutation, the diagonal central kernel, closure, and the image order \(64/2=32\). These are exact integer-matrix checks, not numerical approximations.

## 3. Where 22.5 degrees enters

Write
\[
u_L=\cos\alpha+i\sin\alpha,\qquad
u_R=\cos\beta+i\sin\beta.
\]
For \(q=a+bi+cj+dk\), the action \(q\mapsto u_Lq u_R^{-1}\) rotates the two orthogonal coordinate planes by
\[
(a,b):\ \alpha-\beta,\qquad
(c,d):\ \alpha+\beta.
\]
The signs follow the stated basis convention \((1,i,j,k)\).

Taking \(\alpha=\beta=\pi/16\) gives plane angles \(0\) and \(\pi/8\). Taking \(\alpha=-\beta=\pi/16\) gives \(\pi/8\) and \(0\). Thus 22.5 degrees can arise as a sum or difference of two Spin(4) parameters of 11.25 degrees. This is an exact analytic identity; it does not show that Q6, the Vesica, or the Jitterbug dynamically selects these parameters.

## 4. Relation to Q6: known and unknown

The Q6 state space is
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3,\qquad |Q_6|=64.
\]
Its two three-bit factors provide discrete left/right labels. The existing quaternionic construction from PR #676 instead uses a real module decomposed blockwise as \(\mathbb H^{16}\). The Sp(1) link connection acts by right quaternionic multiplication and commutes with the left quaternionic fibre action. PR #1679 studies a further active-plane covariant Dirac-type matrix.

These results make Spin(4) a natural comparison framework, but do not identify the Q6 left/right factors with the two Spin(4) factors. In particular, Q6 is a 64-point finite set, while \(\mathbb H\) is a four-dimensional real vector space and \(\mathbb H^{16}\) is a 64-dimensional real module. No canonical map \(\Phi:Q_6\to\mathbb H\), nor an equivariant linear identification, is asserted.

## 5. The next equivariance problem

The appropriate next object is a representation-level map between explicitly specified modules. One must specify (i) the acting group on the Q6 left/right factors, (ii) the precise real or complex Q6 module, (iii) the Spin(4) representation on the target, and then test
\[
\Phi\rho_{Q6}(g)=\rho_{Spin(4)}(g)\Phi.
\]
Only then can existence, rank, kernel, image, and equivariance be certified. The known obstruction to a graph-factor-only quaternionic triple commuting with the full six-bit Dirac operator remains in force; an internal-fibre extension is a different representation.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| Left and right quaternionic multiplications commute | **EXACT_CERTIFICATE** |
| Finite Q8 × Q8 image in SO(4) has order 32 | **EXACT_CERTIFICATE** |
| Spin(4) plane angles are alpha minus beta and alpha plus beta | **ANALYTIC_EXACT** |
| pi/8 arises from two pi/16 parameters | **ANALYTIC_EXACT** |
| Q6 left/right channels are identified with Spin(4) factors | **OPEN** |
| Q6 twist is physically selected or dynamically generated | **OPEN** |
| A 4D portal or physical extra dimension follows | **NOT ESTABLISHED** |

## 7. Reproducibility

Run the script at audits/q6_spin4_left_right_audit.py and the focused test at tests/test_q6_spin4_left_right_audit.py. The finite-group certificate uses only the Python standard library and no floating-point arithmetic.
