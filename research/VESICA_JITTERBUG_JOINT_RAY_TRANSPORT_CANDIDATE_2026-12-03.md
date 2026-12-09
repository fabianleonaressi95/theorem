# Candidate shortest-arc transport on the Vesica/Jitterbug point-joint cycle

**Date:** 3 December 2026  
**Status:** NUMERICALLY VERIFIED AS A GEOMETRIC CONVENTION; PHYSICAL INTERPRETATION OPEN

## 1. Motivation

The six selected panel contacts in the Vesica C6 sector are point joints, not shared edges. A point joint does not determine a unique mechanical hinge axis. The earlier frame-to-frame matrices (R_a^T R_b) have a cycle product that telescopes identically and therefore cannot diagnose physical holonomy.

This note tests one independent, explicit geometric transport convention built from the joint and the two incident panel centroids. It is a candidate discrete connection on the contact cycle, not a connection derived from the Jitterbug mechanics.

## 2. Definition

For an ordered contact (a\to b), let (x_{ab}(s)) be its unique shared vertex and let (c_a(s),c_b(s)) be the centroids of the two rigid triangular panels. Define the two unit rays
[
n_a^{(ab)}(s)=\frac{c_a(s)-x_{ab}(s)}{\|c_a(s)-x_{ab}(s)\|},\qquad
n_b^{(ab)}(s)=\frac{c_b(s)-x_{ab}(s)}{\|c_b(s)-x_{ab}(s)\|}.
]
Define (U_{ab}(s)\in SO(3)) as the unique shortest-arc rotation satisfying
[
U_{ab}(s)n_a^{(ab)}(s)=n_b^{(ab)}(s).
]
For non-antipodal unit vectors (a,b), with (v=a\times b), (c=a\cdot b), and (K=[v]_\times), the implementation uses
[
U=I+K+\frac{K^2}{1+c}.
]
Antipodal rays are rejected because the shortest-arc rotation is not unique.

For column vectors and path-ordered composition, the next link multiplies on the left. The candidate cycle transporter is therefore
[
H_{C_6}(s)=U_{p_5p_0}(s)\cdots U_{p_1p_2}(s)U_{p_0p_1}(s),
]
with the six link maps applied successively in the ordered cycle. The reported angle is
[
\theta_H(s)=\arccos\!\left(\frac{\operatorname{tr}H_{C_6}(s)-1}{2}\right).
]

## 3. Numerical results

GitHub Actions run **47138079323** completed successfully. It ran the exact C6 audit, the prior 3D frame audit, the candidate transport at three continuation steps, and the complete Vesica/Jitterbug regression suite (9 tests passed).

| Continuation step | Initial cycle angle | Maximum sampled angle | Final cycle angle |
|---:|---:|---:|---:|
| 0.02 | 0 | 3.076236 rad | 0.711770 rad |
| 0.01 | 0 | 3.109527 rad | 0.712157 rad |
| 0.005 | 0 | 3.124520 rad | 0.712253 rad |

The final angle is converging under refinement: the difference between the 0.01 and 0.005 results is about (9.63\times10^{-5}) rad. The sampled maximum moves toward \(\pi\) as the step is refined; it is therefore not reported as a converged maximum. It may be associated with a near-half-turn region and needs a dedicated local refinement and conditioning audit.

### Noncanonical edge-ray comparator

A second local rule was added to expose the underdetermination of point-joint transport. At each contact it selects the lowest-index non-joint vertex in each incident panel and maps the two joint-to-vertex edge rays by a shortest-arc rotation. This is deliberately label-dependent and is not proposed as the physical rule.

Its final cycle angle under refinement is:
- ds=0.02: 2.055862 rad;
- ds=0.01: 2.055482 rad;
- ds=0.005: 2.055387 rad.

The centroid-ray rule gives 0.712253 rad at ds=0.005. The two well-defined conventions therefore yield materially different endpoint cycle angles (difference about 1.34313 rad). This is a concrete demonstration that the point-joint incidence alone does not select a unique transport. The edge-ray comparator is a sensitivity test, not a competing physical prediction.

At the initial configuration all six source/target ray dot products equal (-1/3), and each shortest-arc link angle is (\arccos(-1/3)\approx1.910633) rad. Despite these nontrivial individual link rotations, the ordered six-link product is the identity at that symmetric initial configuration. Along the Gray continuation it becomes nontrivial.

The maximum residuals for the ds=0.02 candidate audit were:
- ray mapping: (1.08\times10^{-15});
- SO(3) orthogonality: (1.51\times10^{-15});
- determinant error: (1.11\times10^{-15}).

## 4. Interpretation and limits

What is established:
- the shortest-arc link maps are well-defined over the sampled path (no antipodal source/target ray pair);
- each link is a proper rotation and maps its source centroid ray to its target ray to floating-point precision;
- the resulting ordered cycle product is not an algebraic telescoping identity;
- the endpoint angle is numerically stable under the tested continuation refinements.

What is not established:
- that this centroid-ray convention is selected by the point-joint mechanics;
- that it is the physical hinge transport or the unique admissible connection;
- that the resulting angle is Cartan curvature, spacetime curvature, or an experimentally measurable observable;
- convergence of the entire holonomy profile, especially the near-\(\pi\) maximum;
- a variational principle, action, or constitutive law selecting this transport.

The correct epistemic label is **GEOMETRIC CONNECTION CANDIDATE / NUMERICALLY VERIFIED UNDER DECLARED CONVENTION**. The second local rule produces a different endpoint holonomy, confirming that the transport convention is underdetermined by point-joint incidence. The next test is to compare this rule against alternative natural joint-local constructions (for example, transports using the two panel-edge rays at the shared joint) and determine whether any invariant survives those choices. A physical interpretation requires independent kinematic or variational justification.
