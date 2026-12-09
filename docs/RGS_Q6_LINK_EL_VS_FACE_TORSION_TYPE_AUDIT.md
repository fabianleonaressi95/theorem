# Link Euler–Lagrange residual versus transported face torsion: type audit

**Status:** direct identification is NOT DEFINED by the current discretization. This is a structural obstruction to claiming equality, not a proof that no suitable discrete Cartan identity can be built.

## 1. The two objects currently implemented

The independent connection variable is one link
\[
U_e\in SL(2,\mathbb C)
\]
per canonical edge \(e\in Q_6^1\). Its left-trivialized variation is
\[
\delta U_e=X_eU_e,\qquad X_e\in\mathfrak{sl}(2,\mathbb C).
\]
The connection Euler–Lagrange covector is therefore
\[
K_e[X]=\left.\frac{d}{dt}
S_h(E,\ldots,\exp(tX)U_e,\ldots)\right|_{t=0},
\]
a linear functional on a six-real-dimensional Lorentz Lie algebra, attached to an edge.

The current torsion diagnostic is instead a transported closure defect on a square face:
\[
T_f=E_{01}+\operatorname{Ad}_{U_{01}}E_{12}
+\operatorname{Ad}_{U_{01}U_{12}}E_{23}
+\operatorname{Ad}_{U_{01}U_{12}U_{23}}E_{30}.
\]
It is a four-vector (Hermitian \(2\times2\) matrix) attached to a 2-cell.

These are not the same type of discrete object:
- \(K_e\): edge 1-cochain with values in \(\mathfrak{sl}(2,\mathbb C)^*\);
- \(T_f\): face 2-cochain with values in the Lorentz vector representation.

There is no canonical pointwise equality \(K_e=T_f\), nor a canonical map between them in the current data model.

## 2. What the continuum Palatini equation actually says

For an independent Lorentz connection \(\omega\) and coframe \(e\), variation of
\[
S[e,\omega]=\int \varepsilon_{abcd}\,
e^a\wedge e^b\wedge F^{cd}(\omega)
\]
with respect to \(\omega\), after integration by parts and with the usual boundary assumptions, gives
\[
D_\omega(e^a\wedge e^b)=0.
\]
Using \(T^a=D_\omega e^a\) and the graded Leibniz rule, this is equivalent (up to the fixed index/sign convention) to
\[
e^{[a}\wedge T^{b]}=0,
\]
or its internal-dual form
\[
\varepsilon_{abcd}\,e^c\wedge T^d=0.
\]
It is not the bare statement \(T_f=0\) on every square. The equivalence to vanishing torsion additionally uses an invertible coframe (and the relevant dimension/signature assumptions); degenerate coframes require separate treatment.

## 3. Correct discrete degree

On a cubical cochain complex, an edge coframe is a 1-cochain \(E\), its covariant coboundary is a face 2-cochain \(T=D_AE\), and a discrete wedge product must be supplied. The Cartan connection equation has degree three:
\[
D_A(E\wedge_h E)=0
\quad\Longleftrightarrow\quad
E\wedge_h T \ \text{(antisymmetrized)}=0,
\]
where \(\wedge_h\) is a specified cubical/Whitney product and all parallel transports and base frames must be fixed.

Thus the appropriate torsion-side object is a 3-cochain on the 160 Q6 coordinate 3-cells, not the isolated face closure defect \(T_f\). To compare it with \(K_e\), one must also define the discrete pairing, dual-cell/Hodge map and the adjoint incidence operator that moves the 3-cell equation to the edge variation space.

## 4. Why the current action does not yet supply that map

The present cell action uses:
1. directional coframes averaged from transported edge data;
2. face curvature reconstructed from \(\operatorname{Log}(H_f)\);
3. one-point cell quadrature over the 60 coordinate 4-cubes;
4. path transports that themselves depend on the varied link.

Consequently, its exact link derivative contains both:
- derivatives of the face logarithms/curvature;
- derivatives of the transported coframe averages and their spanning paths.

A formal continuum integration-by-parts analogy does not eliminate these terms. The 80-term logarithm polynomial also has its own exact derivative, which is what the current analytic module differentiates.

A legitimate discrete Cartan theorem therefore needs:
- a declared cubical wedge product \(\wedge_h\);
- a covariant incidence/coboundary on all relevant cells;
- a cell-to-edge duality/pairing and boundary convention;
- a reconstruction of the action as a discrete pairing of \(E\wedge_h E\) with curvature;
- proof that differentiating the actual action yields the adjoint covariant incidence residual;
- treatment of the path-transport and logarithm-differential contributions;
- a nondegeneracy condition before inferring \(T=0\).

## 5. Conclusion of the comparison

**Current verdict: not equal as currently defined; equivalence remains OPEN because the required discrete map is absent.**

This does not refute the continuum Palatini identity. It rules out the shortcut “link equation = face closure defect” and identifies the missing mathematical object: an incidence- and pairing-aware 3-cochain \(D_A(E\wedge_h E)\), together with its edge-dual Euler–Lagrange representation.

A useful next theorem is:

**Discrete Cartan integration-by-parts theorem (target).** For a specified cubical product, pairing and boundary operator, prove
\[
\langle E\wedge_h E,\ D_A\delta A\rangle_{Q_6^{(4)}}
=
\langle D_A(E\wedge_h E),\ \delta A\rangle_{\text{dual}}
+\text{boundary term},
\]
then compare this exact residual with the derivative of the implemented \(\operatorname{Log}(H_f)\)-based action. The theorem must explicitly state whether the equality is exact, small-curvature/linearized, or only asymptotic under refinement.

## 6. Reproducible status of the derivative implementation

The analytic directional derivative and representative-cell checks are in [PR #691](https://github.com/fabianleonaressi95/theorem/pull/691). GitHub Actions run #18 passes on the tested code commit. The tests cover one representative coordinate 4-cell; exhaustive 60-cell gradient arrays, the global discrete wedge/adjoint construction and the Cartan equivalence theorem remain open.
