# T237 — Q6 Johnson-to-torus homology obstruction

**Status:** EXACT_CERTIFICATE (algebraic no-go for homology-faithful maps).  
**Depends on:** [T228](T228-nonorientable-johnson-surface.md), [T235](T235-cellular-psu-throat-target.md).  
**Audit:** \`audits/q6_t237_johnson_to_torus_homology_obstruction.py\`.  
**Tests:** \`tests/test_q6_t237_johnson_to_torus_homology_obstruction.py\`.

The T228 Johnson surface has integral first homology \(\mathbb Z^{11}\oplus\mathbb Z/2\), whereas the T235 throat interface \(T^2\times[0,1]\) has first homology \(\mathbb Z^2\). Consequently no continuous map, cellular map, or chain map inducing homology can be injective on \(H_1\).

Limitation: no edge-level graph obstruction is claimed; the no-go concerns injectivity on first homology only.

## 1. Exact input groups

T228 supplies a connected closed nonorientable triangulated surface \(\Sigma_J\) with the Johnson graph \(J(6,3)\) as 1-skeleton and
\[
H_1(\Sigma_J;\mathbb Z)\cong\mathbb Z^{11}\oplus\mathbb Z/2.
\]
The torsion factor is certified by the Smith invariants of the face-boundary matrix: fifty-nine unit factors and one factor \(2\).

T235 supplies the cellular throat collar
\[
P=T^2\times[-1,1]\times[0,1],
\]
whose common interface is
\[
I_P=T^2\times\{0\}\times[0,1]\simeq T^2.
\]
Thus
\[
H_1(I_P;\mathbb Z)\cong H_1(P;\mathbb Z)\cong\mathbb Z^2.
\]

## 2. No-go theorem

Let
\[
f:H_1(\Sigma_J;\mathbb Z)\longrightarrow H_1(I_P;\mathbb Z)
\]
be any homomorphism. Its restriction to the free summand is a homomorphism
\[
\mathbb Z^{11}\longrightarrow\mathbb Z^2,
\]
so its kernel has rank at least \(11-2=9\). Moreover every homomorphism from \(\mathbb Z/2\) to the torsion-free group \(\mathbb Z^2\) is zero. Therefore
\[
\ker f\ \text{contains a subgroup isomorphic to}\ 
\mathbb Z^9\oplus\mathbb Z/2.
\]
In particular, \(f\) cannot be injective.

Every continuous map \(\Sigma_J\to I_P\), every cellular map, and every integral chain map between their cellular chain complexes induces such an \(f\). Hence none can be homology-faithful on all Johnson-surface 1-cycles.

## 3. What the obstruction does and does not rule out

The theorem does **not** rule out:
- an edge-injective map of the 90-edge Johnson graph whose cycle classes are filled or identified in higher target cells;
- a map that preserves a selected rank-two quotient of the free homology;
- a larger PSU interface with \(H_1\) of rank at least eleven and suitable torsion;
- a different source pair in which the Johnson interface is retained as a separate subcomplex rather than passed through a homology quotient.

It does rule out the stronger target claim that the complete T228 surface homology embeds in the rank-two T235 torus interface. Subdividing the torus or adding contractible 1–2 cell pairs cannot remove this obstruction, because such subdivisions and elementary expansions preserve \(H_1\).

## 4. Design constraint for the next comparison

A viable faithful-interface construction must change at least one of the following inputs:

1. replace the T235 torus interface by a target whose \(H_1\) can receive \(\mathbb Z^{11}\oplus\mathbb Z/2\) injectively (in particular, it must contain the order-two torsion and have free rank at least eleven); or
2. state explicitly which quotient of the Johnson-surface homology is physically retained, and prove that the discarded subgroup is exactly the intended kernel.

The existing T236 wall-period map remains an exact rank-one comparison. T237 is a separate obstruction on the proposed full-surface-to-torus-interface strengthening; it does not change T236's chain map or its \(-30\) period.

**Scope:** this is an integral homology obstruction between finite topological models. It is not a Lorentzian metric, Cartan connection, Einstein solution, or physical wormhole theorem.
