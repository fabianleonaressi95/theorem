# PSU–Q6 tetrad-frame configuration: a second topological obstruction

**Date:** 10 December 2026  
**Classification:** **PROVED** under the stated frame-bundle model; extension to the complete PSU configuration space remains **OPEN**.

## 1. Geometric model being tested

Let
\[
X=\mathbb R\times S^2
\]
be the connected two-sided throat worldvolume obtained by joining the two radial half-lines at the throat. This is the topology used by the current angular throat construction; it deformation retracts onto \(S^2\).

Let
\[
G=SO^+(1,3)
\]
be the proper orthochronous Lorentz frame group, and let
\[
G\longrightarrow E\overset{p}{\longrightarrow}X
\tag{1}
\]
be any principal \(G\)-bundle of oriented, time-oriented orthonormal tetrad frames over this worldvolume. No triviality assumption on the bundle is made.

The group \(SO^+(1,3)\) deformation retracts onto \(SO(3)\), so
\[
\pi_1(G)\cong\mathbb Z_2,\qquad \pi_0(G)=0.
\]
Also \(\pi_1(X)=0\).

## 2. Theorem: the tetrad-frame bundle cannot supply six mod-two cycles

**Theorem 2.1.** For every principal bundle (1),
\[
\pi_1(E)\cong \mathbb Z_2/\operatorname{im}
\bigl(\partial:\pi_2(X)\to\pi_1(G)\bigr).
\tag{2}
\]
In particular, \(\pi_1(E)\) is either trivial or isomorphic to \(\mathbb Z_2\), and
\[
\boxed{\dim_{\mathbb F_2}H_1(E;\mathbb F_2)\leq1.}
\tag{3}
\]

**Proof.** The homotopy long exact sequence of the fibration contains
\[
\pi_2(X)\xrightarrow{\partial}\pi_1(G)
\longrightarrow\pi_1(E)
\longrightarrow\pi_1(X).
\]
Since \(\pi_1(X)=0\), the map \(\pi_1(G)\to\pi_1(E)\) is surjective, and its kernel is the image of the connecting map \(\partial\). Since \(\pi_1(G)=\mathbb Z_2\), equation (2) follows. Thus \(\pi_1(E)\) is either \(0\) or \(\mathbb Z_2\). Its mod-two abelianization has dimension at most one, proving (3). QED.

This proof does not need the frame bundle to be trivial. Different clutching classes can decide whether the residual \(\mathbb Z_2\) survives, but cannot increase the bound.

## 3. Consequence for the Q6 holonomy proposal

A regular flat holonomy action on the 64 Q6 labels by \((\mathbb Z_2)^6\) requires a surjection
\[
H_1(E;\mathbb F_2)\twoheadrightarrow\mathbb F_2^6.
\]
Theorem 2.1 makes this impossible. Therefore:

**Corollary 3.1.** The configuration space consisting only of the two-sided throat worldvolume and its proper, time-oriented tetrad-frame bundle cannot realize a regular six-generator flat \((\mathbb Z_2)^6\) holonomy action on Q6.

This strengthens the base-space obstruction: adding the tetrad orientation fiber supplies at most one mod-two homology generator, not six.

## 4. Pin and extra internal variables

The local Pin reflection used to glue the two outward tetrads is a discrete frame transition. It does not turn the connected proper Lorentz frame fiber into six independent loop directions. Passing to a disconnected Pin extension can change the number of connected components; it does not, by itself, create six independent elements of \(H_1\) in a chosen connected component.

The corollary does **not** cover a larger configuration space with additional independent internal fibers, nontrivial matter-field configuration spaces, defect sectors, non-flat transport, or a different global spacetime topology. Such variables must be explicitly defined, including their topology and action. One must not append six abstract circles or six bits merely to satisfy the lower bound.

## 5. Exact implication and open input

The two established obstructions now read:

1. Base-only throat \(X=\mathbb R\times S^2\): \(b_1(X;\mathbb F_2)=0\).
2. Tetrad-frame bundle \(E\to X\): \(b_1(E;\mathbb F_2)\leq1\).

Both are incompatible with the required rank-six surjection for a flat regular \((\mathbb Z_2)^6\) action.

The missing physical datum is therefore not another algebraic involution. It is a defined PSU internal configuration bundle (or a different global base) whose topology and connection actually provide six independent mod-two holonomy directions. Until that is supplied, the full PSU configuration-space homology and the physical six Q6 transitions remain **OPEN**.

The Q6 carrier is unchanged:
\[
64=1+7+7+49.
\]
No mixed sector is discarded.

## 6. Status table

| Claim | Status |
|---|---|
| \(SO^+(1,3)\simeq SO(3)\) | **PROVED** |
| \(\pi_1(SO^+(1,3))=\mathbb Z_2\) | **PROVED** |
| For every principal Lorentz frame bundle over \(\mathbb R\times S^2\), \(\pi_1(E)\) is a quotient of \(\mathbb Z_2\) | **PROVED** |
| \(b_1(E;\mathbb F_2)\leq1\) | **PROVED** |
| Tetrad-frame holonomy alone yields a regular \((\mathbb Z_2)^6\) action | **IMPOSSIBLE** under (1) |
| Full PSU matter/internal configuration space has six independent mod-two cycles | **OPEN** |
| Physical six-generator PSU transition law | **OPEN** |
