# RGS–PSU–PRISM integration: structures, maps and non-claims

**Prepared for Stergios Pellis — 3 December 2026**  
**Status:** integration map. This document does not identify distinct finite complexes or physical models without explicit maps.

## 1. Three different mathematical objects

### Q6 / RGS

\[
Q_6=Q_3^{\rm lower}\square Q_3^{\rm upper}
\]
has 64 vertices, degree six, 192 edges and 240 square faces. Its graph cycle rank is 129. The filled cubical complex must be treated separately from its one-skeleton. The graph Laplacian spectrum is \((2k)\) with multiplicity \(\binom6k\).

The antipodal map \(J(x)=x+\mathbf1\) has 32 orbits and yields the two orthogonal sectors described in the companion operator note.

### PRISM

The specified five-factor product graph is
\[
G_{\rm PRISM}=C_{64}\square C_6\square C_6\square C_6\square C_5,
\qquad |V|=69,120,\quad |E|=345,600.
\]
Its standard unweighted graph Laplacian has separated spectrum
\[
\lambda(k_1,\ldots,k_5)=4\sum_{r=1}^5\sin^2(\pi k_r/n_r),
\quad(n_1,\ldots,n_5)=(64,6,6,6,5).
\]
A constructive certificate for a vertex-disjoint cover by 108 cycles of length 640 is recorded in document 02 and its audit script. This proves existence of such a cover for the declared product graph; it does not establish identity with any historically reported “distinguished” family.

### Poincaré sphere quotient

\(S^3/2I\) is a smooth spherical space form for the free left action of the binary icosahedral group of order 120. For the unit round metric and positive Laplacian, the scalar eigenvalues are \(k(k+2)\), with quotient multiplicities
\[
d_k=(k+1)[t^k]\frac{1+t^{30}}{(1-t^{12})(1-t^{20})}.
\]
The first positive eigenvalue is 168, with multiplicity 13. This is a separate continuum spectral geometry result. No canonical map from Q6 or PRISM to this quotient has been established.

## 2. The D6/Fibonacci bridge

The existing finite correspondence is limited to a six-state D6/Q6 sub-orbit. Its equivariance is a finite representation-theoretic result. It does not imply equivalence of the full Q6 Laplacian, the PRISM Laplacian, or the scalar Laplacian on \(S^3/2I\).

The Fibonacci–Fricke recurrence and the D6 intertwiner should remain separate records: a recurrence identity is not automatically an operator identity on a different state space.

## 3. PSU / Anti-Twin: disciplined interpretation

In the current finite model, the only fully specified two-sector object is the involution \(J\) on \(\ell^2(Q_6)\) and its projectors. “PSU” and “Anti-Twin” may be used as programme labels for the two sectors, but a physical interpretation requires independent definitions of:
- the two spaces or sheets and their topology;
- the metric/coframe and connection on each;
- the action of sheet exchange;
- coupling or throat/interface data;
- observables and dynamical equations.

No wormhole, traversability, black-hole, or physical two-universe conclusion follows from the finite involution alone.

## 4. Cartan geometry and the missing bridge

A future discrete Cartan construction should declare:
- vertex/edge/face incidence and orientation;
- a coframe on oriented edges;
- connection transport on edges;
- face holonomy as the curvature candidate;
- covariant coframe closure as the torsion candidate;
- gauge transformation laws;
- a discrete action and independent variations with respect to coframe and connection.

The desired continuum equations are schematically
\[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
They must emerge from the declared discrete variables and action. The Levi-Civita connection must not be imposed as a shortcut if the research question is whether an independent Cartan connection is recovered. A discrete face holonomy is not by itself a proof of the continuum Cartan equations.

## 5. Integration sequence

1. Freeze exact finite state spaces and incidence maps.
2. Prove the D6 result on its declared six-state orbit.
3. Identify invariant subspaces of the actual Q6/PRISM operators.
4. Define coframe and connection variables and their gauge laws.
5. Derive curvature and torsion from face/edge data.
6. Specify an action and vary the coframe and connection independently.
7. Prove self-adjointness of any resulting linearized operator on a stated domain.
8. Prove a refinement/convergence theorem before claiming a continuum limit.
9. Only then formulate a physical PSU/Anti-Twin interpretation.

## 6. Status table

| Claim | Status |
|---|---|
| Q6 counts and graph spectrum | Exact/proved |
| Q6 antipodal involution and 32+32 sectors | Exact/proved |
| PRISM product-graph counts and separated spectrum | Exact/proved |
| Existence of a 108-cycle, length-640 vertex-disjoint cover | Constructive proof and audit |
| Identity with historical 108 “distinguished” cycles | Open provenance |
| Scalar spectrum of \(S^3/2I\), including \(168^{(13)}\) | Representation-theoretic result with exact computational cross-check |
| D6/Fibonacci correspondence on six-state sub-orbit | Proved on declared subspace |
| Full Q6/Pellis operator equivalence | Open |
| Continuum PSU/Anti-Twin geometry and traversability | Open |
| Independent Cartan action and continuum limit | Open |

## 7. Related documents

Read with [01_exact_scalar_spectrum_poincare_sphere.md](01_exact_scalar_spectrum_poincare_sphere.md), [02_prism_kathara_kristall_multidimensional.md](02_prism_kathara_kristall_multidimensional.md), [05_q6_green_kubo_liouville_golden_synthesis.md](05_q6_green_kubo_liouville_golden_synthesis.md), and [07_GEOMETRIC_SELF_ADJOINT_OPERATORS.md](07_GEOMETRIC_SELF_ADJOINT_OPERATORS.md).