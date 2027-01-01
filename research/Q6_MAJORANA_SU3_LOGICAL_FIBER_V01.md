# Q6, six Majoranas, SU(3), and the logical fiber — v0.1

## Scope

This dossier extends the exact Q6/Majorana/CSS construction in PR #2011.
It does not replace the previously certified Q6 CSS logical qubit from
merged PR #1522. The source tensor order is (x1,x2,x3,x4,x5,x0); the three
active fermion modes are (x4,x5,x0), and (x1,x2,x3) are spectator sector
labels.

## Fermionic realization

For six Hermitian Clifford generators,
\[
\{\gamma_i,\gamma_j\}=2\delta_{ij}I,
\]
define three complex modes
\[
c_a=\frac{\gamma_{2a-1}+i\gamma_{2a}}2,\qquad
\{c_a,c_b^\dagger\}=\delta_{ab}I.
\]
Let \(\lambda_A\) be the eight Gell-Mann matrices and put
\[
T_A=\frac12\sum_{a,b=1}^3c_a^\dagger(\lambda_A)_{ab}c_b.
\]
The audit constructs all eight 8x8 matrices and checks
\[
[T_A,T_B]=if_{ABC}T_C
\]
with
\[
f_{ABC}=\frac{\operatorname{Tr}([\lambda_A,\lambda_B]\lambda_C)}{4i}.
\]
It also checks number conservation and total fermion-parity conservation.

## Fixed-parity decomposition

In the chosen Jordan–Wigner convention,
\[
P_f=i^3\gamma_1\cdots\gamma_6=-Z_4Z_5Z_0.
\]
The \(P_f=+1\) subspace is the odd-occupation sector:
\[
\mathcal F_+=\Lambda^1\mathbb C^3\oplus\Lambda^3\mathbb C^3
=\mathbf3\oplus\mathbf1,
\]
with dimensions \(3+1=4\). This is the defining triplet plus the determinant
singlet. It is an algebraic SU(3) representation, not a claim about QCD
gauge dynamics or physical quark states.

## Action on the existing Q6 logical fibers

The parity-fixed Q6 fibers are labelled by (x1,x2,x3,x4) and have rank two.
The active occupation x4 splits their SU(2)_{23} behavior:

- For x4=0, parity forces n2+n3=1. This is the defining doublet of
  \(SU(2)_{23}\subset SU(3)\), acting on modes 2 and 3. On this fiber,
  \[
  X_M=i\gamma_4\gamma_5=-X_5X_0=-2T_{23,x},
  \qquad
  Z_M=i\gamma_5\gamma_6=-Z_0=-2T_{23,z},
  \]
  where \(T_{23,x}=T_6\) and \(T_{23,z}=(-T_3+\sqrt3T_8)/2\).
  Thus the existing Q6 Majorana logical Pauli pair is exactly two SU(2)
  axes on this doublet, with the displayed normalization and signs.

- For x4=1, parity forces n2+n3=0 or 2. These are two distinct
  SU(2) singlets, not a defining doublet. The SU(2)_{23} generators act
  trivially on this rank-two fiber; the two-dimensional degree of freedom
  is a multiplicity space.

The audit verifies the ranks, the SU(2) commutators, the Pauli intertwiner
on x4=0, and the vanishing SU(2) action on x4=1.

## What full SU(3) does and does not preserve

All eight T_A commute with P_f and total number. They also commute with
the three spectator Q6 labels Z1,Z2,Z3, since they act only on
(x4,x5,x0).

However, the off-diagonal SU(3) generators mix mode 1 with modes 2 or 3.
Consequently full SU(3) does **not** preserve an individual x4 fiber.
It preserves the four-dimensional fixed-parity space and transports states
between the Q6 fibers. The subgroup SU(2)_{23} does preserve x4.

This is the key qualification: full SU(3) is not an operation confined to
one fixed Q6 logical qubit. On the x4=0 fiber, SU(2)_{23} acts as logical
qubit rotations; on x4=1, it acts trivially on the two singlet copies.

## CSS and topological status

The existing PR #2011 certifies
\[
X_M\mapsto-E_5X_L,\qquad Z_M\mapsto-Z_L
\]
through the Q6-to-CSS isometry. This dossier does not yet expand all eight
T_A into explicit 192-edge Pauli sums. That is a separate linear
intertwiner audit.

No Möbius transport or holonomy is asserted here. Compatibility with a
specified discrete Möbius transport remains OPEN. No physical Majorana
zero modes, QCD gauge fields, confinement, or topological protection are
claimed.

## Verification

Run:
- python scripts/audit_q6_majorana_su3_fiber.py
- python -m unittest tests.test_q6_majorana_su3_fiber -v

Epistemic status:
- SU(3) representation on three fermionic modes: **EXACT_CERTIFICATE**.
- Fixed-parity decomposition 3+1: **EXACT_CERTIFICATE**.
- SU(2)_{23} action on the existing x4=0 Q6 logical fiber: **EXACT_CERTIFICATE**.
- Full SU(3) action on an individual Q6 fiber: **OBSTRUCTED** (it mixes x4).
- Full SU(3) linear transport to all 192-edge Pauli sums: **OPEN**.
- Möbius holonomy compatibility: **OPEN**.
- Identification with physical QCD color: **NOT CLAIMED**.
