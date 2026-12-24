# Singer-equivariant flag-to-edge transport: exact incidence obstruction

Status: **EXACT_CERTIFICATE** for the finite combinatorial statements below; **OPEN** for broader geometric interpretations.

## 1. Typed incidence structures

Let the Fano points and lines be indexed by Z/7Z:
- P_i = i;
- L_i = {i, i+1, i+3}.

The 21 flags are (i,a), with a in {0,1,2}, and incident point p(i,a)=i+s_a, where s=(0,1,3), and line L_i.

Let the heptagonal bipyramid have faces F_i^+=(N,v_i,v_{i+1}) and F_i^-=(S,v_i,v_{i+1}), and edges e_i={v_i,v_{i+1}}, t_i={N,v_i}, b_i={S,v_i}.

Write Q for the 14-by-21 incidence matrix of the Heawood graph (rows: seven points followed by seven lines; columns: Fano flags). Write B for the 14-by-21 face-edge incidence matrix of the bipyramid (rows: plus faces followed by minus faces; columns: e,t,b families).

Their column sums agree (each flag/edge has two endpoints), but this alone is not an incidence identification.

## 2. A Singer-equivariant bijection of the 21-element sets

Define
- Phi(i,0)=e_i;
- Phi(i,1)=t_(i+1);
- Phi(i,2)=b_(i+3),

with indices modulo 7.

The Singer shift sends i to i+1 simultaneously on flags, points, lines, faces, and each edge family. Therefore Phi commutes with the shift. In permutation-matrix notation:
T_E M = M T_F.

This is a genuine equivariant bijection of sets of flags and edges.

## 3. Exact obstruction to incidence preservation

The 14 Heawood vertices split into two Singer orbits: points and lines. The 14 bipyramid faces split into two Singer orbits: plus and minus faces.

Any Singer-equivariant bijection of these vertex sets must send the point orbit to one face orbit and the line orbit to the other, with a fixed cyclic offset on each orbit. Thus the two endpoint-orbit types of the image of a flag are necessarily different, independently of the offsets.

But:
- flags (i,0) map to e_i, whose incident faces are F_i^+ and F_i^- (different face orbits);
- flags (i,1) map to t_(i+1), whose incident faces are F_i^+ and F_(i+1)^+ (the same face orbit).

The first family forces the two Heawood vertex-orbits to map to different face-orbits; the second family would require both endpoint-orbits to map to the plus-face orbit. Contradiction.

Hence **there is no Singer-equivariant pair of vertex/edge bijections extending this fixed Phi and preserving the incidence matrix**. Equivalently, no Singer-equivariant row permutation can make the transported Heawood incidence matrix agree with B under this flag-to-edge bijection.

This is a precise obstruction for the specified Phi. It does not rule out other Singer-equivariant bijections of the 21-element sets, non-equivariant correspondences, linear maps that do not permute basis vectors, or a more general geometric relation.

## 4. Operator viewpoint

The two incidence operators have different typed domains:
- Q: R^(21 flags) -> R^(14 Heawood vertices);
- B: R^(21 bipyramid edges) -> R^(14 bipyramid faces).

The set bijection Phi induces a permutation matrix M on the 21-dimensional column spaces. A vertex bijection would induce a permutation matrix U on the 14-dimensional row spaces. Incidence preservation would be the exact equation:

    U Q = B M

(up to the convention for whether M or M^T transports column coordinates; the audit fixes and checks the corresponding support condition directly).

The obstruction above proves that no Singer-equivariant U satisfies this equation for the chosen Phi.

## 5. Reproducibility

Run:

    python3 scripts/audits/fano_singer_flag_edge_incidence_obstruction.py

The script uses only the Python standard library. It checks:
- both incidence matrices and their degrees;
- the explicit flag-edge bijection and its Singer equivariance;
- all 98 possible Singer-equivariant bijections of the two vertex-orbit systems (two orbit assignments and 7-by-7 cyclic offsets);
- zero incidence-preserving solutions for the fixed Phi.

No Euclidean semiray interpretation is used. A Fano flag is a finite point-line incidence, not an ordinary Euclidean ray.
