# GEOM-NARESSI-35 — Compensated binocular exchange: exact Spin lift and Fano-Fock invariance

## Scope and separation of representations

This dossier certifies the oriented compensator already used in the binocular construction. It does **not** identify the three-mode spinor space \(\mathbb C^8\) with the Q6 exterior Fock space \(\Lambda^*\mathbb R^6\cong\mathbb C^{64}\). The first carries six Hermitian Clifford generators; the second carries the exterior creation operator of the binocular 4-form.

## 1. Exact geometric matrix

Set
\[
M=\frac19\begin{pmatrix}
-1&-4&8\\-4&-7&-4\\8&-4&-1
\end{pmatrix},\qquad
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix}.
\]
Direct rational identities give
\[
M^T=M,\quad M^2=I_3,\quad\det M=1,
\]
and therefore
\[
E^TE=I_6,\quad E^2=-I_6,\quad\det E=1.
\]
Thus \(E\in SO(6)\) and has a Spin(6) lift. Unlike the bare three-pair transposition in GEOM-NARESSI-34, this compensated map is orientation-preserving. It has order four in \(SO(6)\).

An oriented orthonormal eigenframe is given by the columns of
\[
Q=\left(
\frac{(2,-1,2)^T}{3},\;
\frac{(1,2,0)^T}{\sqrt5},\;
\frac{(-4,2,5)^T}{3\sqrt5}
\right),\qquad
Q^TMQ=\operatorname{diag}(1,-1,-1).
\]
Write \(m=(1,-1,-1)\), and let \(\delta_j\) and \(\delta_{j+3}\) be the two Majorana triples transformed by this same \(Q\). Then the exact spin lift is
\[
\widetilde E=
\prod_{j=1}^3
\exp\!\left(\frac{m_j\pi}{4}\delta_j\delta_{j+3}\right)
=
\prod_{j=1}^3\frac{I+m_j\delta_j\delta_{j+3}}{\sqrt2}.
\]
The factors commute because they use disjoint orthogonal 2-planes.

## 2. Jordan–Wigner certificate

In the same three-mode Jordan–Wigner convention as GEOM-NARESSI-34, the 8-dimensional matrix audit verifies:
- all six Clifford generators are conjugated by \(\widetilde E\) according to the columns of \(E\);
- \(\widetilde E\) is unitary;
- with \(P_f=Z\otimes Z\otimes Z\), \([\widetilde E,P_f]=0\);
- the exact square is
\[
\boxed{\widetilde E^2=iP_f.}
\]
Hence the lift is even and preserves each fixed-parity sector. Since \(E\) has order four but \(\widetilde E^2=iP_f\), the lift has order eight on the full three-mode Fock representation.

## 3. Exact invariance of the binocular 4-form on Q6 exterior Fock space

Use the previously constructed
\[
\Xi_{\rm bino}=\frac19e_{0123}+\frac49e_{0124}
-\frac89e_{0125}-e_{0345}.
\]
The independent 64-dimensional exterior representation \(\Gamma(E)=\bigoplus_{k=0}^6\Lambda^k E\) satisfies
\[
\Gamma(E)\Xi_{\rm bino}=\Xi_{\rm bino},
\qquad
[\Gamma(E),K(\Xi_{\rm bino})]=0,
\]
where
\[
K(\Xi_{\rm bino})=\varepsilon(\Xi_{\rm bino})
+\varepsilon(\Xi_{\rm bino})^*.
\]
The exact audit also checks that \(K(\Xi_{\rm bino})\) is self-adjoint and even under exterior-degree parity. Thus the compensator preserves the already-built binocular observable. This is a separate 64-dimensional exterior action, not an assertion that the 8-dimensional spin lift equals \(\Gamma(E)\).

## 4. Möbius comparison: related, not identified

The Möbius half-turn spin element on the selected plane is
\[
U_{\rm M}=\gamma_3\gamma_4,\qquad U_{\rm M}^2=-I.
\]
The exact Jordan–Wigner audit confirms that this element is even. It also confirms that, on the full 8-dimensional spinor space, \(\widetilde E\ne U_{\rm M}\) and the two operators do not commute. Therefore the new Spin lift is **not** the Möbius holonomy itself.

Convention warning: with Hermitian Clifford generators, \((\gamma_3\gamma_4)^2=-I\), whereas \((i\gamma_3\gamma_4)^2=+I\). The square-\(-I\) Möbius Spin element is \(\gamma_3\gamma_4\), not \(i\gamma_3\gamma_4\). Any logical notation \(iZ_M\) must be connected to this convention by an explicit intertwiner.

On a fixed-parity sector, \(\widetilde E^2=\pm iI\); a sector-dependent scalar can normalize this square to \(-I\), but that alone does not establish equality with the Möbius action. The logical-fibre restriction and its intertwiner remain to be computed.

## 5. Epistemic status

- **EXACT_CERTIFICATE:** rational identities for \(M,E\); \(E\in SO(6)\); explicit Spin lift; all six Jordan–Wigner conjugation identities; unitarity; parity preservation; \(\widetilde E^2=iP_f\); 64-dimensional exterior invariance of \(\Xi_{\rm bino}\), commutation with \(K(\Xi_{\rm bino})\), self-adjointness and evenness.
- **PROVED:** the compensated transformation admits an even Spin lift and preserves fixed fermion-parity sectors.
- **NO IDENTIFICATION:** the lift is not the selected-plane Möbius Spin element on the full spinor space.
- **OPEN:** restriction to the PR #2013 logical fibre; comparison with the CSS/S3 sectors; construction of an intertwiner to the Möbius logical action; physical channel-mixing connection and its holonomy.
- **NOT CLAIMED:** the 4-form observable alone generates the Möbius holonomy. GEOM-BB-31's oriented-loop connection no-go remains in force.

## 6. Reproduction

Run:
- `python scripts/audit_geom_naressi_35_compensated_spin_lift.py`
- `python -m unittest tests.test_geom_naressi_35_compensated_spin_lift -v`

The audit uses exact SymPy arithmetic, including radicals in the orthonormal eigenframe, and independently constructs the 8-dimensional Jordan–Wigner and 64-dimensional exterior representations.
