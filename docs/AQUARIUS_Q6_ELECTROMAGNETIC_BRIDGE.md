# Aquarius A6–A8 on Q6: Kirchhoff, Whitney wedge and quaternionic transport

**Status:** exact finite-dimensional cubical identities and numerical algebra checks. This is a proposed discrete bridge, not a derivation of electromagnetism or QED.

## 1. Cubical substrate and conventions

The six-dimensional hypercube has 64 vertices (the six-bit hexagrams), 192 canonically oriented edges and 240 square faces. The incidence matrices are

- \(D_0\in\mathbb Z^{192\times64}\), the vertex-to-edge coboundary;
- \(D_1\in\mathbb Z^{240\times192}\), the edge-to-face coboundary.

They obey \(D_1D_0=0\). In boundary-map notation \(B_1=D_0^T\) and \(B_2=D_1^T\), so \(B_1B_2=0\). Thus a face-generated current \(j=B_2b\) is divergence-free: \(B_1j=0\). The converse is not asserted; harmonic cycle components must also be considered.

## 2. A6: constant susceptibility

For a vertex scalar \(\phi\), the edge cochain \(d\phi=D_0\phi\) is exact. A6's constant-susceptibility force analogue is \(\chi_m d\phi/(2\mu_0)\). Its circulation on every square vanishes because \(D_1D_0=0\). This is the discrete exact-gradient statement corresponding to an irrotational force. It does not by itself identify \(\phi\) with \(|\mathbf B|^2\) of a physical magnetic field; that identification is a modelling choice.

## 3. A7: variable susceptibility and a face 2-cochain

For vertex fields \(\chi,\phi\), define edge differences \(a=D_0\chi\), \(b=D_0\phi\). A tensor-product cubical Whitney interpolation defines a face integral

\[
(a\wedge_W b)_f=\frac14\left[(a_b+a_t)(b_l+b_r)
 -(a_l+a_r)(b_b+b_t)\right],
\]

where \(b,t,l,r\) denote bottom, top, left and right oriented boundary edges of the square. For affine fields on each coordinate square this reproduces the exact Jacobian \(c_i p_j-c_j p_i\), the discrete counterpart of \(\partial_i\chi\,\partial_j\phi-\partial_j\chi\,\partial_i\phi\). Under the Euclidean 3D Hodge star this is related to \(\nabla\chi\times\nabla\phi\); on Q6 it remains a 2-form until a metric and a 3D projection are specified.

The implementation verifies the affine reproduction identity on all 240 faces. It does not yet prove convergence for a refining family of meshes or define a physical 3D cut-and-project map.

## 4. A8: Kirchhoff current versus Lorentz force

A face flux \(b\in C^2(Q_6)\) induces an edge current \(j=B_2b\), and \(B_1j=0\) exactly. This is a discrete conservation law. It is not yet the Lorentz force \(j\times B\): constructing that force requires a metric, a Hodge star (or compatible discrete cross product), field placement, units and an energy balance. The present result covers only the Kirchhoff part of A8.

## 5. Quaternionic/SU(2) link

A unit quaternion \(q=a+b\mathbf i+c\mathbf j+d\mathbf k\) is represented by

\[
U(q)=\begin{pmatrix}a+ib&c+id\\-c+id&a-ib\end{pmatrix}\in SU(2).
\]

The audit checks unitarity, determinant one and multiplicativity for representative unit quaternions. The next step is to place independent \(SU(2)\) transports on Q6 links and verify vertex gauge covariance and face holonomy. This is distinct from electromagnetic \(U(1)\): an embedding of \(U(1)\) as a subgroup does not identify QED with an \(SU(2)\) gauge theory.

## 6. Verification and limits

Run:

\`python -m unittest tests.test_aquarius_q6_em_bridge\`

The audit checks: (i) exact integer \(D_1D_0=0\); (ii) A6 exact-gradient circulation; (iii) A7 Whitney wedge on affine data; (iv) A8 face-current conservation; (v) the quaternion-to-\(SU(2)\) representation law.

Not established: Maxwell's equations from an action, Lorentz force on the Q6 complex, a Lorentzian continuum limit, Dirac matter, minimal coupling, renormalization, or QED. No claim is made that Aquarius derives QED from the hexagram hypercube.
