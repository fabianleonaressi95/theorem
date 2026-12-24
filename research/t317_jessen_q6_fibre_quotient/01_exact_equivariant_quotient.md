# T317 — An explicit 2:1 S4-equivariant fibre quotient Jessen → Q6

**Status:** exact finite-set certificate; cellular and sheaf transport remain OPEN.

## 1. Construction

Let
\[
V_J=\{(\pm2,\pm1,0)\text{ with all coordinate permutations}\},
\qquad |V_J|=24.
\]
The proper signed coordinate permutations act freely and transitively on this set. Their action on the four tetrahedral directions
\[
(1,1,1),\ (1,-1,-1),\ (-1,1,-1),\ (-1,-1,1)
\]
induces the standard permutation group \(S_4\).

On the target use the T314 natural/contragredient action of
\[
H=\{g\in GL(3,2):g e_1=e_1\},\qquad |H|=24,
\]
on \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\):
\[
g\cdot(x,y)=(gx,(g^{-1})^T y).
\]
The audit constructs an explicit abstract isomorphism \(\rho:S_4\to H\) by matching Coxeter generators and checks its multiplication table.

Choose the target seed \(q_0=(2,1)\), with each three-bit vector encoded as an integer in \(\{0,\ldots,7\}\). Its orbit has size 12 and its stabilizer has order 2. Define
\[
\boxed{ f(v)=\rho(\sigma_v)\cdot q_0 },
\]
where \(\sigma_v\in S_4\) is the unique tetrahedral permutation induced by the proper rotation carrying \((2,1,0)\) to \(v\).

This is well-defined because the source action is regular. It is surjective onto \(H\cdot q_0\), and every fibre has cardinality
\[
|\operatorname{Stab}_H(q_0)|=24/12=2.
\]
Equivariance is checked exhaustively for all 24 source group elements and all 24 source vertices.

## 2. Exact conclusions

- **EXACT_FINITE_CERTIFICATE:** a specified S4-equivariant surjection from the 24 source labels to a 12-state Q6 orbit exists.
- **EXACT_FINITE_CERTIFICATE:** all 12 fibres have exactly two source labels.
- **EXACT_FINITE_CERTIFICATE:** the map is equivariant for the explicit isomorphism \(\rho\) implemented by the audit.
- This is a genuine improvement over the T316 non-injectivity obstruction: it constructs a concrete equivariant quotient rather than merely proving that an injection cannot exist.

## 3. What is not yet proved

The source data here are **vertex labels**. The map is not yet a cellular map between the geometric Jessen/Jitterbug complex and the standard cubical Q6 complex.

In particular, this audit does not claim:
- that the two vertices in each fibre are adjacent or non-adjacent in the Jessen polyhedron;
- that source edges map to Q6 edges;
- that source faces descend to Q6 squares;
- that the quotient is a covering, regular cell quotient, or subdivision;
- that a cellular sheaf, its restrictions, cohomology, or curvature can be transported through this map.

Those questions require an explicit source edge/face incidence list and a target cell map. The S4 action used on Q6 state labels is not presumed to preserve the standard Hamming cube cells.

## 4. Reproduction

Run:
python3 scripts/audits/t317_jessen_q6_fibre_quotient.py

The script uses only the Python standard library. It reconstructs the source rotation group, the target subgroup, the explicit S4 isomorphism, the 12-state orbit, all 12 two-element fibres, and all 576 equivariance checks.

## 5. Next admissible test

Once the authoritative Jessen/Jitterbug edge and face incidence data are supplied or recovered from the earlier audits, test whether the equivalence relation
\[
v\sim w\iff f(v)=f(w)
\]
is compatible with incidence. If it is not, the correct object is a correspondence with fibres rather than a quotient cellular complex. Only after that test may one define stalks and restriction maps on the quotient and check all face-flag compositions.
