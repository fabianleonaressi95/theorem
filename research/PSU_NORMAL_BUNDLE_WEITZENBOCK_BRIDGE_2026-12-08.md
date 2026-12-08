# PSU: normal-bundle rotation and discrete Weitzenbock bridge

**Status: exact finite-dimensional identities + conditional geometric interpretation.** This module is a diagnostic layer for the dynamic two-sheet Q6 surface ansatz. It does not derive PSU field equations or identify a continuum limit.

## 1. Why the normal bundle is the right rotational variable

A spatial 2-surface in 3+1 spacetime has a two-dimensional Lorentzian normal plane. Choose future/past-directed null normals \(\ell^\mu,n^\mu\) with
\[
\ell^2=n^2=0,\qquad \ell\cdot n=-1.
\]
The normal-bundle connection is
\[
\varpi_A=-n_\mu\nabla_A\ell^\mu.
\]
A local boost of the null frame,
\[
\ell\mapsto e^\eta\ell,\qquad n\mapsto e^{-\eta}n,
\]
changes \(\varpi_A\mapsto\varpi_A+D_A\eta\). Its curvature is invariant. In an axisymmetric continuum setting, a suitable cycle/axial pairing of this connection is the geometric quantity entering quasi-local angular momentum. It is not identical to the angular velocity of embedded vertices.

## 2. Discrete SO(1,1) connection

For an oriented edge \((i,j)\), let \(\Lambda_{ij}\) transport frame-j components into frame i. Define
\[
a_{ij}=-n_i\cdot\Lambda_{ij}\ell_j,\qquad
b_{ij}=-n_j\cdot\Lambda_{ji}\ell_i,
\]
and
\[
\boxed{\varpi_{ij}=\frac12\log\frac{a_{ij}}{b_{ij}}.}
\]
Under independent vertex boosts it obeys the exact lattice law
\[
\varpi_{ij}\mapsto\varpi_{ij}+\eta_j-\eta_i.
\]
Therefore the oriented sum around a triangle is boost-gauge invariant. The code computes both sheets, their relative connection and relative curvature.

For a graph 1-cycle \(c\) (zero incidence boundary), the pairing
\[
J[c]=\sum_e c_e\varpi_e
\]
is also boost-gauge invariant. It is a quasi-local angular-momentum **proxy**; its physical normalization requires an axisymmetric continuum limit, a specified axial generator, and boundary conventions.

## 3. Discrete Weitzenbock diagnostic

A teleparallel edge transport \(\Lambda_{ij}\in SO^+(1,3)\) is checked to preserve the Minkowski metric. Around a triangle, the Lorentz holonomy is
\[
H_{ijk}=\Lambda_{ij}\Lambda_{jk}\Lambda_{ki}.
\]
Flatness is \(H_{ijk}=I\). Given directed coframe edge vectors \(e_{ij}\), the transported closure defect is
\[
T_{ijk}=e_{ij}+\Lambda_{ij}e_{jk}
+\Lambda_{ij}\Lambda_{jk}e_{ki}.
\]
This is a finite-complex torsion diagnostic: a flat Lorentz connection can have nonzero coframe closure defect. It expresses the key teleparallel distinction between curvature and torsion without asserting that every such defect is the continuum PSU torsion.

The implementation deliberately keeps normal-bundle connection and teleparallel torsion as separate inputs. To identify them, one must project a single covariant Lorentz connection onto the normal frame and demonstrate compatibility with the chosen tetrad and inertial spin connection. They are not equated by definition.

## 4. Two-sheet observable

For the two sheets,
\[
\Delta\varpi=\varpi_+-\varpi_-,
\qquad
\Delta\mathcal F=d\varpi_+-d\varpi_-.
\]
The cycle pairing \(J_+[c]-J_-[c]\) is invariant under independent local boosts of each sheet. This supplies a precise candidate for the PSU–Anti-Twin relative rotational degree of freedom. It can now be compared numerically with the embedding-based \(\mathbf J_{\rm rel}\) from the preceding PR, but equality is a conjecture to test, not an identity.

## 5. Required next tests before physical claims

1. Build null normals from the evolving 4D embeddings and verify orthogonality to both surface tangents.
2. Build the edge Lorentz transport from the same tetrad and inertial Weitzenbock spin connection.
3. Verify zero Lorentz curvature on every Q6 triangle and compute torsion independently.
4. Compare the normal-bundle cycle observable against the continuum Komar/quasi-local angular momentum in a Kerr-like benchmark.
5. Check the two-sheet exchange symmetry and the PSU throat matching conditions.
6. Only then derive the coupled equations and test whether relative rotation is dynamically generated from admissible initial data.

**Not established:** spontaneous rotation, Einstein equations, a Sakharov-induced Einstein-Hilbert term, or the Bekenstein-Hawking area law.
