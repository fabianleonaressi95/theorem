# Pellis Correspondence: operator-theoretic research specification

**Prepared for discussion with Stergios Pellis — 3 December 2026**  
**Status:** research specification and evidence map. This document does not claim that a complete Pellis–RGS operator equivalence has been proved.

## 1. Objective and levels of correspondence

The proposed correspondence is not a single assertion. We distinguish:

1. **Combinatorial correspondence:** a map between finite state sets or cell complexes.
2. **Representation intertwining:** a linear map intertwines specified group actions.
3. **Operator intertwining:** the map also intertwines specified operators, including their domains.
4. **Continuum equivalence:** a sequence of discrete operators converges to a specified continuum operator.
5. **Physical identification:** observables, units, dynamics and empirical calibration are independently supplied.

Evidence at one level does not imply the next.

## 2. Pellis-side object: what is currently defined

The source under review is Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance* (11 September 2025), DOI [10.13140/RG.2.2.35410.00968](https://doi.org/10.13140/RG.2.2.35410.00968), also listed as SSRN 5473588. The repository audit distinguishes the fixed expression
\[
P_{\rm core}(x)=360x^{-2}-2x^{-3}+(3x)^{-5}
\]
from general sparse/hierarchical expansions \(P_{\mathbf a}(x)=\sum_{k\in S}a_kx^{-k}\). The latter are not uniquely predictive until the index set, coefficient space, convergence conditions and coefficient-selection rule are fixed.

At \(x=\phi=(1+\sqrt5)/2\), the core expression reduces exactly to
\[
P_{\rm core}(\phi)=\frac{264373-88447\sqrt5}{486}
=137.0359991647656393\ldots.
\]
This is an exact algebraic evaluation, not a derivation of the fine-structure constant. The source's quoted numerical comparisons and arithmetic discrepancies are documented in [04_pellis_functions_golden_spheres_resonance.md](04_pellis_functions_golden_spheres_resonance.md).

## 3. RGS-side objects and finite results

The relevant finite structures currently available in the repository are:

- \(Q_6\), the Boolean six-cube with 64 vertices, 192 edges and 240 square faces;
- the antipodal involution \(J(x)=x+\mathbf1\) on \((\mathbb Z_2)^6\), with 32 two-element orbits;
- the associated projections \(P_\pm=(I\pm J)/2\) on a complexified finite state space;
- a six-state D6 orbit on which a Fibonacci–Q6 correspondence has been established;
- a separate Fibonacci–Fricke recurrence result.

The involution is an explicit finite permutation, hence unitary for the counting inner product. It is not, without further construction, the geometric two-sheeted covering or a continuum physical sheet-exchange operator.

## 4. What the existing intertwining results do and do not say

The earlier repository audit records:

- T149: Fibonacci–Fricke period-3/6 statements proved on their declared domains.
- T150: D6-equivariant Fibonacci–Q6 correspondence proved on a six-state sub-orbit.
- The extension from that six-state orbit to the full 64-state Q6 Laplacian is not established.
- No complete Pellis physical-operator intertwiner is established.

The target equations are
\[
U\rho_P(g)=\rho_R(g)U,\qquad
UA_PU^{-1}=A_R,
\]
where the second equation is meaningful only after specifying dense domains and proving \(U D(A_P)=D(A_R)\). For unbounded operators, the correct statement is equivalently \(UA_P\psi=A_RU\psi\) for every \(\psi\in D(A_P)\), together with domain equality.

## 5. Required data before a theorem can be stated

Pellis side:
- a named Hilbert space \(\mathcal H_P\), measure and inner product;
- a densely defined operator \(A_P\), exact domain and boundary/interface conditions;
- the group or symmetry representation \(\rho_P\);
- spectral projections and a state-selection principle.

RGS side:
- a named Hilbert space \(\mathcal H_R\), inner product and completion;
- the operator \(A_R\), domain and boundary conditions;
- the representation \(\rho_R\);
- a precise map from the finite Q6/D6 construction to the proposed Pellis modes.

Bridge:
- an explicit bounded unitary (or a stated weaker class of map) \(U\);
- proof of equivariance and domain preservation;
- spectral-projection compatibility;
- a continuum approximation theorem if a continuum claim is intended.

## 6. Golden and supergolden scaling

The algebraic numbers \(\phi\) and \(\psi\), where \(\psi^3-\psi^2-1=0\), define distinct algebraic scaling candidates. Their simultaneous use is a two-parameter ansatz until a distinguished operator, functional equation, or variational principle selects the scales and coefficients. Convergence, analyticity and uniqueness must be proved for the specific coefficient class.

## 7. Minimal theorem programme

**T-P1 (finite equivariance).** Specify the six-state D6 orbit and prove the group intertwining there. Existing T150 is the starting record; do not extend its scope by notation alone.

**T-P2 (operator restriction).** Identify a Q6-invariant subspace for the chosen operator and prove that the restriction is self-adjoint on its induced domain.

**T-P3 (Pellis operator).** Define \(A_P\) completely and prove self-adjointness independently of the proposed correspondence.

**T-P4 (unitary equivalence).** Construct \(U\) and prove both group and operator intertwining, including domains.

**T-P5 (continuum limit).** State the approximating spaces, embeddings/restrictions, energy forms and prove the appropriate Mosco or resolvent convergence.

Until T-P3 and T-P4 are complete, “Pellis correspondence” denotes a research programme, not an established equivalence.

## 8. Source map

See [01_exact_scalar_spectrum_poincare_sphere.md](01_exact_scalar_spectrum_poincare_sphere.md), [03_geometric_self_adjoint_operators.md](03_geometric_self_adjoint_operators.md), [04_pellis_functions_golden_spheres_resonance.md](04_pellis_functions_golden_spheres_resonance.md), and [05_q6_green_kubo_liouville_golden_synthesis.md](05_q6_green_kubo_liouville_golden_synthesis.md).