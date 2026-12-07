# PSU–QLG–LQG: Dirac operator on the two-sheet Q6 graph

**Status: finite-matrix construction and algebraic tests; not a derived quantum-gravity model.**

## 1. Objective and scope

This change builds a four-component Dirac Hamiltonian on the 64-vertex Q6 graph, duplicated on PSU and Anti-Twin sheets. Q6 vertices are the (T\times T) configurations (8×8), not six physical spacetime dimensions. The six edge labels are combinatorial directions. Their physical spatial tangents are obtained only after supplying an embedding (X_s:V(Q6)\to\mathbb R^3).

The implemented object is an **ambient 3+1 Dirac Hamiltonian sampled on an embedded graph**. It is not the intrinsic Dirac operator of a two-dimensional horizon surface, and it is not yet a full covariant (SL(2,\mathbb C)) discretization.

## 2. Continuum starting point

For a tetrad (e^a{}_{\mu}), Lorentz connection (\omega_{\mu ab}), and Dirac spinor,
[
(i\hbar c\gamma^a e_a{}^{\mu}D_{\mu}-mc^2)\psi=0,
\qquad
D_\mu\psi=\partial_\mu\psi+\frac14\omega_{\mu ab}\gamma^{ab}\psi.
]
A spatial foliation and time gauge reduce the spatial spin connection to an (SU(2)\) connection. Its edge parallel transports are represented by (U_e\in SU(2)), lifted to the four-component Dirac representation as (S(U_e)=\mathrm{diag}(U_e,U_e)). This is the kinematical bridge to the Ashtekar–Barbero variables; it does not by itself impose the LQG Gauss, diffeomorphism, or Hamiltonian constraints.

Fermion coupling in Ashtekar–Barbero variables and reduction to the curved-space Dirac equation are established subjects; see Fragomeno–Rastgoo (2026), https://doi.org/10.1103/lhxw-fyjy, and the earlier fermion-coupling analysis https://doi.org/10.1103/PhysRevD.73.084016.

## 3. Finite Q6 Hamiltonian

For each oriented edge (e=(i,j)), (i<j), let
[
\ell_e=|X_j-X_i|,\qquad n_e=(X_j-X_i)/\ell_e,
\qquad \alpha(n_e)=\sum_{a=1}^3 n_e^a\alpha_a.
]
The link (U_e\) maps spinor components at (j) into the common tetrad at (i). With (S_e=\mathrm{diag}(U_e,U_e)), the off-diagonal kinetic block is
[
(H_{\rm kin})_{ij}=-\frac{i\hbar c}{2\ell_e}\alpha(n_e)S_e,
\qquad
(H_{\rm kin})_{ji}=(H_{\rm kin})_{ij}^{\dagger}.
]
The mass term is (mc^2\beta). The graph Wilson regulator is the positive covariant Laplacian
[
H_W=\sum_{e=(i,j)}\frac{r\hbar c}{2\ell_e}
\begin{pmatrix}
I&-S_e\\-S_e^\dagger&I
\end{pmatrix}_{i,j}.
]
Thus (H_s=H_{\rm kin,s}+mc^2\beta+H_{W,s}), a Hermitian (256\times256) matrix per sheet.

The sheet coupling is chosen as
[
H_{2s}=\begin{pmatrix}H_++\mu I&-\mu I\\-\mu I&H_-+\mu I\end{pmatrix}.
]
When (H_+=H_-=H_Q), the symmetric/antisymmetric sheet sectors are exactly (H_Q) and (H_Q+2\mu I). This is a model coupling, not a consequence of LQG.

## 4. Preservation of the 49 mixed modes

Writing a vertex as ((u,v)\in T\times T), each trigram space splits into its constant mode and its seven-dimensional zero-sum subspace:
[
\mathbb R^8=\mathbf1\oplus\mathbf7.
]
Consequently,
[
\mathbb R^{64}=(\mathbf1\otimes\mathbf1)
\oplus(\mathbf7\otimes\mathbf1)
\oplus(\mathbf1\otimes\mathbf7)
\oplus(\mathbf7\otimes\mathbf7),
\]
with dimensions (1+7+7+49). The code constructs an orthonormal basis in this order and reports all 16 sector-block Frobenius norms for each sheet and for the inter-sheet block. The 49 sector is not truncated or presumed negligible.

The graph-Dirac literature makes clear that discrete Dirac spectra and zero modes depend on graph topology and discretization choices; see *Equivalence of lattice operators and graph matrices* (2024), https://academic.oup.com/ptep/article/2024/2/023B03/7581975, and *Fermions and Zeta Function on the Graph* (2025), https://academic.oup.com/ptep/article/2025/6/063B01/8151582. Therefore no zero-mode or index theorem is asserted here.

## 5. Tests

The test suite checks:
- the Clifford algebra for (\alpha_i,\beta);
- orthonormality and dimensions (1+7+7+49);
- matrix dimension (2\times64\times4=512);
- Hermiticity for both sheets and the coupled operator;
- the (2\mu) antisymmetric sheet shift for identical sheets;
- explicit nontruncation/reporting of the 49×49 block;
- rejection of non-SU(2) links and zero-length embedded edges.

## 6. Epistemic status

**Exact finite-dimensional identities:** Clifford algebra; Q6 graph counts; orthogonal (1+7+7+49) mode split; Hermiticity by adjoint assembly; positivity of the covariant graph Laplacian; symmetric/antisymmetric sheet decomposition for identical sheets.

**Model ansätze:** ambient edge-tangent hopping; graph Wilson regulator; SU(2) spin links supplied in a common tetrad; PSU–Anti-Twin coupling (\mu(I-S)).

**Not established:** local (Spin(1,3)) covariance; intrinsic horizon Dirac operator; absence of fermion doublers; a continuum limit; a LQG physical-state solution; a Planck-area calibration; emergence of fermionic spin from PSU; a Penrose–Diósi collapse energy or Green–Kubo relaxation time.

## 7. Next mathematical gates

1. Derive the SU(2) edge links from the QLG tetrad and independent Lorentz connection, rather than supplying them.
2. Build the intrinsic 2D Dirac operator if Q6 is interpreted strictly as a horizon cross-section; keep the ambient 3D operator as a separate bulk probe.
3. Study the spectrum, spectral flow, and zero modes across controlled embeddings and link holonomies; compare with graph topology without assuming an index theorem.
4. Only after a consistent continuum and physical-state limit, define a gravitational energy-difference operator and its dynamical correlations.
