# T295 — Shape Power: Fano–Dirichlet Convergence Audit

**Status:** reproducible mathematical audit; no physical ether claim.  
**Repository task:** T295.  
**Branch:** `research/T295-shape-power-fano-dirichlet`.

## 1. Question

Dan A. Davidson's *Shape Power*, §1.4.4, argues that two intersecting/converging lines produce an increasingly intense interaction near their intersection and interprets this as an aetheric vortex. T295 separates the mathematically testable field-concentration statement from that physical interpretation.

The relevant source passage is identified in the book's contents as §1.4.4, “Shape Power of Two Intersecting Lines” (p. 11 in the PDF pagination). The claim about aether and vortices is an author's hypothesis, not a consequence of the geometry alone.

## 2. Continuum calculation: a wedge with a vertex cutoff

Let
[
\Omega_{a,R,\theta}=\{(r,\phi):a<r<R,\ 0<\phi<\theta\},
\qquad 0<a<R,\quad 0<\theta<\pi.
]
Take constant isotropic conductivity \(\kappa>0\), and impose Dirichlet data
\(u(r,0)=0\), \(u(r,\theta)=V\). The harmonic solution is
[
u(r,\phi)=V\frac{\phi}{\theta},\qquad
|\nabla u|=\frac{|V|}{r\theta}.
]
The Dirichlet energy is therefore
[
\mathcal E[u]=\frac{\kappa}{2}\int_a^R\int_0^\theta
|\nabla u|^2 r\,d\phi\,dr
=\frac{\kappa V^2}{2\theta}\log\frac{R}{a}.
]
Thus, **for fixed voltage and fixed positive inner cutoff**, the energy scales as
\(1/\theta\) as the wedge narrows. The local gradient also grows as
\(1/(r\theta)\). This is a standard conductivity/Laplace phenomenon.

The cutoff matters: as \(a\to0\), the idealized wedge energy diverges logarithmically. The result is not a finite-energy point-intersection theorem. Different boundary conditions (for example fixed total current rather than fixed voltage) change the scaling interpretation.

## 3. Fano plane and Heawood graph

Index the seven points and seven lines by nonzero vectors of \(\mathbb F_2^3\), using the standard dot product:
[
N_{a,b}=1\quad\Longleftrightarrow\quad a\cdot b=0,
\qquad a,b\in\mathbb F_2^3\setminus\{0\}.
]
Every row and column of \(N\) has three ones, and
[
NN^T=2I_7+J_7.
]
The Levi/incidence graph is the Heawood graph, with 14 vertices and 21 edges. The Gram identity gives adjacency eigenvalues
\(\pm3\) (once each) and \(\pm\sqrt2\) (six times each); hence its Laplacian spectrum is
[
0^{(1)},\quad 6^{(1)},\quad(3-\sqrt2)^{(6)},\quad
(3+\sqrt2)^{(6)}.
]
This is the discrete incidence/spectral side of the comparison. It does not by itself encode a physical wedge angle.

## 4. Q6 embedding and the two coordinate channels

Represent the 64 states as
\(\mathbb F_2^3\times\mathbb F_2^3\), with the Hamming graph \(Q_6\).
The sector sizes are exactly
[
1+7_L+7_R+49_{LR}=64.
]
The left and right nonzero coordinate sectors are
\((a,0)\) and \((0,b)\), respectively. The exchange
\((a,b)\mapsto(b,a)\) is an involution and commutes with the Q6 cube Laplacian.
The Q6 graph has 64 vertices, 192 edges, degree 6, and spectrum
\(2k\) with multiplicity \(\binom 6k\), for \(k=0,\ldots,6\).

The Fano incidence matrix can be labelled on the left-point/right-covector sectors by
\(a\cdot b=0\). This is an explicit **incidence overlay** on the two seven-element sectors. It is not the same as claiming that Heawood edges are Q6 cube edges, and no unproved intertwiner is asserted.

## 5. What this establishes — and what it does not

### PROVED by exact finite checks / analytic calculation
- Fano incidence degrees and \(NN^T=2I+J\).
- Heawood graph counts and Laplacian spectrum derived from that identity.
- Q6 counts, sector partition, exchange involution, and cube spectrum.
- Wedge harmonic potential and Dirichlet energy for the stated domain and boundary conditions.

### MODEL-DEPENDENT
- Interpreting \(\kappa|\nabla u|^2\) as physical energy density.
- The \(1/\theta\) law assumes fixed voltage and constant isotropic conductivity.

### OPEN
- Whether drawing two ink lines on paper produces a measurable field effect beyond ordinary material/electromagnetic effects.
- Any aether, vortex, or energy-generation interpretation.
- A canonical Fano-to-Q6 operator intertwiner beyond the stated label/incidence map.
- Any derivation of electromagnetic or gravitational energy generation.

## 6. Reproduction

Run:
```bash
python3 audits/t295_shape_power_fano_dirichlet.py
python3 -m unittest tests.test_t295_shape_power_fano_dirichlet -v
```
The audit uses only the Python standard library. The test suite checks the exact incidence and graph counts plus the analytic angle-scaling formula.


## 7. Angle-dependent Q6 operator and exchange symmetry

To make the proposed bridge explicit, define an additional weighted incidence operator on the 64 states. Let \(L_{Q6}\) be the ordinary cube Laplacian. Embed the 21 Fano incidences between the two seven-state sectors:
\[
(a,0)\longleftrightarrow(0,b)
\quad\text{when }a\cdot b=0.
\]
Let \(L_F\) be the graph Laplacian of this 21-edge overlay, extended by zero on the other 50 Q6 states, and define
\[
H(\theta)=L_{Q6}+\gamma(\theta)L_F,
\qquad \gamma(\theta)=\gamma_0/\theta,\quad \gamma_0\geq0.
\]

This is an explicit **coupling ansatz** inspired by the fixed-voltage wedge law. It is not claimed to be the unique discretization of the wedge PDE.

### Exact consequences

- \(L_F\succeq0\), since it is a graph Laplacian.
- The Fano overlay has 21 edges, trace \(\operatorname{tr}L_F=42\), and maximum degree 3.
- \(\operatorname{tr}L_{Q6}=384\), hence
  \[
  \operatorname{tr}H(\theta)=384+42\gamma_0/\theta.
  \]
- Coordinate exchange \(S(a,b)=(b,a)\) preserves both the cube edges and the Fano incidence overlay, so \([H,S]=0\).
- The exchange has 8 fixed states \((a,a)\); consequently its even and odd eigenspaces have dimensions 36 and 28. The operator splits into these two invariant blocks.
- By the min–max principle, every ordered eigenvalue of \(L_{Q6}+\gamma L_F\) is nondecreasing in \(\gamma\geq0\). This also holds separately in each exchange-parity block.
- Since \(\|L_F\|\leq2\Delta=6\), Weyl's inequality gives
  \[
  \lambda_k(L_{Q6})\leq\lambda_k(H)
  \leq\lambda_k(L_{Q6})+6\gamma.
  \]

Thus, under this declared ansatz, decreasing the wedge angle increases the coupling coefficient and cannot decrease any ordered eigenvalue. This is a rigorous spectral monotonicity statement for the constructed matrix family, not evidence that physical ink lines modify energy or that the continuum PDE forces this exact matrix family.

The script reports trace and Weyl data for sample angles and tests the exchange symmetry, overlay edge count, parity dimensions, and exact trace identities.

## References

1. Dan A. Davidson, *Shape Power*, §1.4.4, “Shape Power of Two Intersecting Lines” (source copy and table of contents: https://www.rexresearch.com/davidson/DavidsonShapePower.pdf).
2. J. A. Bondy and U. S. R. Murty, *Graph Theory*, Graduate Texts in Mathematics 244, Springer (2008), discussion of incidence graphs and the Fano/Heawood construction.
3. The Heawood graph is the Levi graph of the Fano plane; its spectral structure is also discussed in the literature on spectra of token graphs.

