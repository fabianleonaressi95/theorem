# GEOM-NARESSI-29 — reflection-twisted noncentral logical holonomy

## Question

GEOM-NARESSI-28 found an S3-equivariant scalar class on the fully
punctured spectator cube, but applying the same scalar sign to both
logical basis states gives only -I2. Schur's lemma also says that a
holonomy commuting with the full irreducible SU(2)23 doublet must be
central.

We now test a different, explicit symmetry condition: instead of
requiring the holonomy to commute with the entire logical SU(2), require
equivariance under a residual reflection that reverses the puncture
loop and swaps the two logical basis states.

## 1. The punctured spectator geometry

Use spectator coordinates (x1,x2,x3) on each logical fibre. Remove
the two opposite square faces
\[
x_3=0,\qquad x_3=1,
\]
while retaining all twelve edges and the other four square faces
\[
x_1=0,\ x_1=1,\ x_2=0,\ x_2=1.
\]

The retained cubical surface is the side belt of the cube, topologically
a cylinder. Its exact chain counts are
\[
(V,E,F_{2,\mathrm{ret}})=(8,12,4).
\]
The graph cycle rank is
\[
\beta_1(Q_3^{(1)})=12-8+1=5.
\]
The four retained square boundaries are independent over F2, so
\[
\operatorname{rank}d_2=4,\qquad
\boxed{\dim H_1=5-4=1.}
\]
The boundary of either removed face is a generator of this one-
dimensional homology. In particular, the puncture loop is not a
boundary of a retained 2-chain.

The antipodal pair of removed faces is preserved by the reflection
\[
\rho:(x_1,x_2,x_3)\longmapsto(x_2,x_1,x_3).
\]
On the oriented square loop around x3=0, this reflection reverses
orientation:
\[
\rho(\gamma)=\gamma^{-1}.
\]

## 2. Logical reflection and exact matrix holonomy

The logical basis is the PR #2013 doublet with active occupations
010 and 001. Its exchange is represented by
\[
X_M=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Choose the holonomy around the generator \(\gamma\) to be
\[
U(\gamma)=iZ_M=
\begin{pmatrix}i&0\\0&-i\end{pmatrix}.
\]
This is an SU(2) matrix (determinant one), and
\[
U^2=-I_2,\qquad U^4=I_2.
\]
The proposed fibre action for the reflection is X_M. Important scope
qualification: the base reflection rho swaps spectator coordinates
(x1,x2), whereas PR #2013's X_M acts on active logical occupations.
The operator identity below is exact, but a bundle map over rho that
induces X_M has not yet been constructed. Thus the following is an
algebraic representation of the infinite-dihedral relation; its
identification with the geometric spectator reflection is **OPEN**.

Its equivariance condition is not commutation but
\[
X_M U(\gamma)X_M^{-1}
=U(\gamma)^{-1}
=U(\rho\gamma).
\]
The identity is exact. It defines a unitary representation of the
infinite-dihedral symmetry relation
\[
r^2=1,\qquad r\gamma r^{-1}=\gamma^{-1},
\]
with \(r\mapsto X_M\) and \(\gamma\mapsto iZ_M\).
Equivalently, it is a flat U(2) local system on the punctured cylinder
with this reflection-twisted logical equivariance. Since the retained
complex has fundamental group Z, specifying this generator
holonomy defines the flat local system up to gauge.

## 3. Logical action

Conjugation by U gives
\[
UX_MU^{-1}=-X_M,\qquad
UY_MU^{-1}=-Y_M,\qquad
UZ_MU^{-1}=Z_M.
\]
Thus the projective logical action is
\[
\boxed{[U]=[Z_M].}
\]
Unlike -I2, this is noncentral in the logical matrix algebra and
changes two Pauli observables. It is a Pauli-Z gate up to an overall
phase.

The full SU(2)23 commutant condition has therefore been relaxed. The
holonomy centralizer is the diagonal U(1); the additional reflection
normalizes that U(1) by inversion. This is the familiar O(2)-type
normalizer structure, not full SU(2) invariance.

## 4. What is exact, and what remains open

- **EXACT_CERTIFICATE:** the antipodal two-face puncture has
  \(\dim H_1=1\); its generator is reversed by the coordinate
  reflection; the Gaussian-integer matrix identities
  \(X_M U X_M^{-1}=U^{-1}\) and the Pauli conjugation rules hold.
- **PROVED:** a representation of the cylinder fundamental group
  \(\mathbb Z\) with generator holonomy U defines a flat unitary
  local system; the reflection relation is satisfied exactly.
- **CONDITIONAL:** interpreting this as a logical Z gate assumes the
  puncture-loop transport is physically implemented on the PR #2013
  logical fibre and that the combined reflection is an actual symmetry
  of the device.
- **OPEN:** a microscopic Hamiltonian and energy-minimizing defect
  core; a local edge-by-edge realization derived from the BGN/Q6
  operators rather than selected as a representation; gap and parity
  protection; Majorana zero modes; a physical braid protocol; full
  Fano GL(3,2) covariance.

This construction does **not** establish a physical Majorana braid or
a protected DQI gate. It establishes a mathematically consistent,
noncentral holonomy model with a clearly stated residual symmetry,
and identifies the exact physical assumptions still needed.

## Reproducible audit

Run:
- `python scripts/audit_geom_naressi_29_reflection_twisted_logical_holonomy.py`
- `python -m unittest tests.test_geom_naressi_29_reflection_twisted_logical_holonomy -v`

The audit uses exact F2 ranks for the cubical complex and Gaussian
integer arithmetic for all 2x2 matrix identities.
