# T303e — Fano-cap incidence intertwiner for the two parity tetrahedra

## Result

T303e gives an exact finite combinatorial model for each four-vertex sign-parity tetrahedron. It does **not** identify four vertices bijectively with all seven points of a Fano plane. Instead, it identifies the four vertices with a four-point cap (a quadrangle) in the Fano plane, namely the complement of a distinguished three-point line.

Use the Fano model
\[
P=\mathbb F_2^3\setminus\{0\},\qquad
\mathcal L=\bigl\{\{u,v,u+v\}:u\ne v\bigr\}.
\]
The selected diagonal line and cap are
\[
L_0=\{(0,1,0),(0,0,1),(0,1,1)\},\qquad
C=\{(1,x,y):x,y\in\mathbb F_2\}.
\]
No three points of C are collinear. Every pair u,v in C completes to the third point u+v in L0. The six edges of the tetrahedron are therefore grouped into three opposite-edge pairs, one pair for each point of L0.

## Two parity charts

For a sign triple epsilon, let
\[
\chi(\epsilon)=\left(1,\frac{1-\epsilon_1}{2},
                         \frac{1-\epsilon_2}{2}\right)\in C.
\]
For the positive-parity tetrahedron use chi-plus(epsilon)=chi(epsilon). For the negative-parity tetrahedron use the complement-normalized chart
\[
\chi_-(\epsilon)=\chi(-\epsilon).
\]
Each chart is a bijection from its four vertices to C. This is a declared coordinate convention, not a canonical choice of a diagonal line in the original geometry.

Under global sign complement epsilon -> -epsilon, parity is exchanged and the normalized Fano cap coordinate is unchanged. Thus, after assigning positive parity to the left channel and negative parity to the right channel, complement exchanges the two channel copies and acts as the identity on the four cap coordinates.

## Exact equivariance certificate

Consider all signed coordinate permutations
\[
(g\epsilon)_i=s_i\epsilon_{\pi(i)},\qquad
\pi\in S_3,\quad s_i\in\{\pm1\},\quad s_1s_2s_3=+1.
\]
There are exactly 3! times 4 = 24 such transformations. They preserve each parity tetrahedron. The audit constructs the induced permutation of C and finds its unique linear extension in GL(3,2).

The resulting image has order 24, hence is the full stabilizer of L0 in GL(3,2), and is isomorphic to S4. Both parity actions agree after the complement-normalized chart. Every induced matrix preserves all seven Fano lines, not merely the selected cap. The group law is checked for all 24 squared pairs.

This is an exact finite certificate for an S4-equivariant Fano-cap intertwiner. It is stronger than a point-count coincidence: it preserves the full Fano incidence relation and the tetrahedral edge-completion map.

## What this establishes — and what it does not

- **EXACT_COMBINATORIAL:** each parity tetrahedron is a four-point Fano quadrangle; its six edges are completed by the three points on the diagonal line, two opposite edges per point.
- **EXACT_FINITE_CERTIFICATE:** the 24-element parity-preserving signed-coordinate group acts faithfully through the line stabilizer in GL(3,2), with identical representations on the two normalized parity charts.
- **EXACT_AFTER_DECLARED_CHART:** sign complement swaps the two channel copies and leaves the cap coordinate fixed.
- **PARTIAL_SUBGROUP_ONLY:** this realizes an S4 subgroup inside each GL(3,2) channel. It does not intertwine the full independent GL(3,2)_L times GL(3,2)_R action of Q6.
- **NOT_CLAIMED:** the distinguished diagonal Fano line is canonical in the Jitterbug geometry; it is selected by the coordinate chart.
- **OPEN:** a canonical geometric selection of the diagonal line, an extension to the full Q6 group action, and any physical spinor/dynamical interpretation.

## Reproduction

Run: python -m unittest tests.test_t303e_fano_cap_intertwiner -v
Run: python scripts/audit_t303e_fano_cap_intertwiner.py

The audit uses only the Python standard library. It enumerates the 168 elements of GL(3,2), all 24 signed-coordinate transformations, the two parity charts, and all 576 group-composition pairs.

## Literature context

The standard vector model of the Fano plane uses the seven nonzero vectors of F2^3, with the line through distinct u,v equal to {u,v,u+v}. The line stabilizer is an order-24 subgroup isomorphic to S4. These classical facts support the ambient incidence/group model; the explicit parity-tetrahedron charts and the finite intertwiner audit above are project-specific computations, not claims attributed to the literature.


## References

- The Fano plane vector model, with points the seven nonzero vectors of F2^3 and lines {u,v,u+v}, is standard; see Jeremy L. Martin, *Lecture Notes on Algebraic Combinatorics*, section on finite projective planes: https://jlmartin.ku.edu/CombinatoricsNotes.pdf
- The order-24 line stabilizer isomorphic to S4 is also described in the Cambridge finite-group/Fano-plane exercise solution: https://ourbigbook.com/codex/past-exam-of-the-mathematics-course-of-the-university-of-cambridge/2010/iii/paper-4/3/ii/solution/-/source

These references support the classical Fano model and stabilizer fact. The chart, edge-pairing, and equivariance certificate in T303e are independently enumerated in the repository audit.
