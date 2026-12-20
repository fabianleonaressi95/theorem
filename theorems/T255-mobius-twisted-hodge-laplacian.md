# T255 — Twisted Hodge Laplacian on the Möbius double cover

**Classification:** **EXACT_CERTIFICATE** for the finite graph-Hodge model on the subdivided cycle and its deck-even/deck-odd spectral decomposition. Extension to the full Boolean order complex, higher cochains, continuum Möbiusons, and Kerr remains **OPEN**.

**Depends on:** T117, T247, T251, T252, T253, T254.

## 1. Question

T254 constructs a connected double cover
\[
p:C_{24}\longrightarrow C_{12}
\]
with deck exchange \(\tau(j)=j+12\). T255 asks whether the sign monodromy can be detected by a Hodge operator, and whether the two deck sectors have different spectra.

The answer is exact at the finite graph level.

## 2. Rank-one sign local system

Choose a trivialization along eleven oriented edges of \(C_{12}\), with transport +1, and put transport -1 on the closing edge. The product around the cycle is
\[
\operatorname{Hol}(C_{12})=-1.
\]
The twisted coboundary \(D:C^0(C_{12};\mathcal L)\to C^1(C_{12};\mathcal L)\) is the 12 by 12 integer matrix
\[
D_{i,i}=-1,\qquad
D_{i,i+1}=+1\quad(0\leq i<11),\qquad
D_{11,0}=-1,
\]
where indices are cyclic and the final formula specifies the closing edge.

The degree-zero and degree-one graph Hodge Laplacians are
\[
\Delta_0=D^*D,\qquad \Delta_1=DD^*.
\]
For this cycle model they are equal as matrices. Their characteristic polynomial is
\[
P_{\rm tw}(x)
=2\left(T_{12}(1-x/2)+1\right)
\]
\[
=x^{12}-24x^{11}+252x^{10}-1520x^9+5814x^8
-14688x^7+24752x^6-27456x^5
+19305x^4-8008x^3+1716x^2-144x+4.
\]
In particular,
\[
\det\Delta_0=4\ne0,
\]
so the twisted cohomology of the circle vanishes in degrees zero and one:
\[
H^0(C_{12};\mathcal L)=H^1(C_{12};\mathcal L)=0.
\]

## 3. Deck-sector decomposition

The ordinary graph Laplacian on \(C_{24}\) commutes with the deck exchange. Its 24-dimensional vertex space splits into two 12-dimensional invariant sectors:
\[
V=V_+\oplus V_-,\qquad \tau|_{V_\pm}=\pm I.
\]
The even sector is the ordinary periodic Laplacian on \(C_{12}\):
\[
P_+(x)=2\left(T_{12}(1-x/2)-1\right).
\]
The odd sector is exactly the twisted Laplacian above:
\[
P_-(x)=2\left(T_{12}(1-x/2)+1\right).
\]
Thus the sign local system is spectrally visible in the finite graph model. The periodic sector has a zero mode; the twisted sector does not.

The roots can also be written
\[
\lambda_k^+=2-2\cos(2\pi k/12),\qquad
\lambda_k^-=2-2\cos((2k+1)\pi/12),
\]
for \(k=0,\ldots,11\). These trigonometric expressions describe the roots; the integer characteristic polynomials above are the exact certificates.

## 4. Relation to non-orientable director fields

The physical comparison is with the non-polar director of a nematic liquid crystal, for which \(\mathbf n\sim-\mathbf n\) and the target is \(\mathbb{RP}^2\), with \(\pi_1(\mathbb{RP}^2)=\mathbb Z_2\). Möbiusons reported by Zhao, Tai, Wu and Smalyukh are localized three-dimensional liquid-crystal defect structures with Möbius-strip topology. This motivates the sign-local-system model, but T255 does not identify a particular experimental möbiuson with the discrete cycle or its Laplacian.

Reference: H. Zhao, J.-S. B. Tai, J. Wu and I. I. Smalyukh, “Liquid crystal defect structures with Möbius strip topology,” *Nature Physics* 19 (2023), DOI: 10.1038/s41567-022-01851-1.

## 5. Relation to Hodge–Weitzenböck, Lefschetz and Kerr

This result is the one-dimensional finite prototype for a twisted Hodge operator. A higher-dimensional extension would require the actual cochain differential of the relevant simplicial complex with local coefficients, a specified inner product (or mass matrices), and a verified deck action commuting with the differential and adjoint.

The Weitzenböck identity is not inferred from this graph calculation; its curvature term must be derived after a connection and metric or discrete analogue are fixed. Likewise, Adiprasito's PL-sphere Hard Lefschetz theorem concerns the face ring of a PL sphere and does not imply the twisted local system extends over all of \(S^4\). Julius Giesler's toric Hodge work is relevant methodology for algebraic/cohomological realizations, not a theorem about this Möbius cover.

Frolov–Thorne weights \(\exp[-\hbar(\omega-m\Omega_H)/(k_B T_H)]\) and Kerr quasinormal frequencies are continuum rotating-black-hole data. No identification between the finite roots \(\lambda_k^\pm\) and Kerr frequencies is made. The ringdown overtone work of Giesler et al. is a possible later spectral comparison, not a consequence of T255.

## 6. Reproduction

~~~bash
python -m pytest -q tests/test_q6_mobius_twisted_hodge_t255.py
python scripts/audits/q6_mobius_twisted_hodge_t255.py
~~~

The audit uses only the Python standard library. The test suite uses pytest.

## 7. Exact scope and open extensions

**Certified:** the signed incidence matrix; both graph Hodge Laplacians; the nonzero determinant 4; vanishing twisted cohomology in degrees zero and one; the 12+12 deck-sector decomposition; and the exact characteristic polynomials.

**OPEN:**
- construct the twisted simplicial cochain complex on the full \(B_6^\circ\), not only the cycle;
- extend the deck action to all relevant cochains and prove it commutes with the differential;
- compute higher-degree twisted Hodge spectra and harmonic dimensions;
- choose geometric or anisotropic mass matrices and derive a discrete Weitzenböck identity;
- connect the continuum director-field defects of Möbiusons to a controlled continuum limit;
- compare with Kerr quasinormal modes and Frolov–Thorne mode weights.

T255 therefore establishes a finite spectral signature of the Möbius sign holonomy, not a physical derivation of Kerr or a full Hodge theorem on the Boolean order complex.
