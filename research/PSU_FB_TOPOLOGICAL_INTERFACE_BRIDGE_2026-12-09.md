# PSU–Anti-Twin: topological interfaces, higher condensation and operator-algebra bridge

**Date:** 9 December 2026  
**Branch:** research/psu-topological-interface-2026-12-09  
**Status:** research specification with exact finite-algebra lemmas; no claim that PSU/Anti-Twin is a physical topological order, condensable interface, or traversable wormhole.

## 1. Purpose and scope

This note extracts a mathematically testable route from the Facebook-discovered literature leads on (i) higher condensation and (ii) operator-algebraic construction of boundaries/defects, into the existing PSU–Anti-Twin programme.

The intended chain is
\[
\text{Q6 finite carrier}\to\text{two-sector operator algebra}
\to\text{candidate interface data}\to\text{4D Cartan/bimetric dynamics}.
\]
The arrows are research gates, not established equivalences. The Q6 six-cube is not a 2D topological stabilizer lattice and is not a 4D Lorentzian spacetime mesh. A physical throat requires a separately specified continuum geometry, action, matching conditions and stability analysis.

## 2. Source literature: what transfers and what does not

### 2.1 Higher condensation theory

Liang Kong, Zhi-Hao Zhang, Jiaheng Zhao and Hao Zheng, *Higher condensation theory*, arXiv:2403.07813 (2024), develops defect condensation in arbitrary dimensions using higher categories, higher algebras and higher representations.

Its central criterion is that a codimension-k defect A in an (n+1)-dimensional topological order must carry a condensable E_k-algebra structure. Condensation is organized as a k-step process. For an anomaly-free phase, the last two steps may be combined under the stated hypotheses.

**Potential PSU use:** if a future PSU model supplies two bona fide topological phases and a codimension-one interface, the relevant starting point is an E_1-algebra object on that interface. If the physical spacetime is four-dimensional, the interface is three-dimensional and codimension one. This is only a dimensional/category-theoretic target: the PSU fields and action have not yet been shown to define such a topological order or algebra object.

**Not licensed:** the paper does not imply that a geometric wormhole throat is automatically a condensable defect, nor that the PSU and Anti-Twin sheets are topological phases.

### 2.2 Operator algebra and algorithmic boundaries/defects

Zijian Liang, Bowen Yang, Joseph T. Iosue and Yu-An Chen, *Operator algebra and algorithmic construction of boundaries and defects in (2+1)D topological Pauli stabilizer codes*, arXiv:2410.11942 (submitted 2024; later version/publication metadata must be cited at the version actually consulted).

The work constructs gapped boundaries and defects for 2D Pauli stabilizer codes using operator algebras and Laurent-polynomial methods. Hermite and Smith normal forms are used for boundary anyons and fusion data. It treats Z_d qudits, including non-prime d, under its code and locality assumptions.

**Potential PSU use:** its operator-algebra workflow is a methodological template for a separately constructed 2D Q6-derived CSS/stabilizer complex or for a boundary subsystem algebra. It suggests concrete computations: centralizers, quotient algebras, isotropic/commuting boundary subalgebras, and integer normal forms.

**Not licensed:** Q6 has not thereby become a 2D Pauli stabilizer code. The six-cube graph/cubical complex has a different dimension and incidence structure. We must first specify a 2D cellulation or a justified dimensional reduction, CSS boundary maps, locality notion and stabilizer group. Only then can the paper's algorithm be applied.

### 2.3 Entanglement lead correction

The Facebook-linked identifier arXiv:2502.04437 is *Tripartite Haar random state has no bipartite entanglement* (Zhi Li et al.), not a general “LO distillation” theorem. Its results concern constraints on bipartite entanglement distillation in tripartite Haar-random states and related logical operators. It is therefore a possible diagnostic/comparison source, not a derivation of PSU inter-sheet entanglement. Keep it separate from the boundary-construction paper.

### 2.4 CPT cosmology comparison

Boyle, Finn and Turok, *CPT-Symmetric Universe*, Phys. Rev. Lett. 121, 251301 (2018), proposes a cosmology in which the pre- and post-Big-Bang epochs are CPT images. This is a cosmological comparison model only. CPT is a specific antiunitary spacetime/field transformation; it must not be identified with the PSU sheet swap, the Q6 antipodal map, or charge conjugation unless a field-by-field representation is constructed.

## 3. Exact two-sheet algebra already available

Let the sheet factor be H_s=C^2, with Pauli matrices tau_i. Define
\[
J_s=I_{\rm geom}\otimes\tau_1,\qquad
Q_s=q_0 I_{\rm geom}\otimes\tau_3.
\]
Then, exactly,
\[
J_s^2=I,\qquad J_sQ_sJ_s^{-1}=-Q_s,\qquad Q_s^2=q_0^2 I.
\]
The spectral projectors
\[
P_\pm=(I\pm\tau_3)/2
\]
satisfy P_\pm^2=P_\pm, P_+P_-=0, P_++P_-=I, and
\[
J_sP_+J_s^{-1}=P_-,\qquad J_sP_-J_s^{-1}=P_+.
\]
These identities establish a Z_2 exchange representation and an odd sheet charge. They do not establish a gauge anomaly, a topological order, a conserved physical charge current, or a condensable interface.

For a general sheet-diagonal operator
\[
H_0=H_+\otimes P_+ + H_-\otimes P_-,
\]
the exchange covariance condition is
\[
J_sH_0J_s^{-1}=H_0\quad\Longleftrightarrow\quad H_+=H_-,
\]
when J_s acts trivially on the geometric/matter factors. More generally, if the exchange also acts by a specified unitary U on those factors, the condition becomes H_-=UH_+U^{-1}. The action of U must be declared, not guessed.

An inter-sheet coupling has the general Hermitian form
\[
H_{\rm int}=\tau_1\otimes W_1+\tau_2\otimes W_2,
\]
with W_i=W_i^\dagger and any additional symmetry constraints stated explicitly. This is a parameterization, not a derived PSU interaction. The existing candidate Q6 mixing operator B may enter W_i only after its domain, normalization, symmetry action and physical coupling are fixed.

## 4. Conditional interface proposition

**Proposition (necessary data for a topological sheet interface).**  
Suppose a model supplies (a) two specified topological orders C_+ and C_-, (b) a codimension-one interface Sigma, (c) a declared local operator algebra A_Sigma, and (d) a candidate condensate object A in the appropriate interface/bulk category. A higher-condensation argument can be invoked only after a condensable E_1-algebra structure on A and the required anomaly/compatibility conditions have been established.

**Status:** conditional application of the framework in arXiv:2403.07813. The hypotheses (a)–(d) have not been constructed for PSU–Anti-Twin. No existence conclusion follows from the present note.

**Proof obligation for PSU:** construct C_±, Sigma, A_Sigma, and A; verify associativity/unit and the relevant separability/condensability conditions in the chosen categorical setting; compute anomalies and show that the two sides can be consistently joined. The sheet-exchange matrix J_s alone supplies none of these categorical structures.

## 5. Conditional stabilizer/operator-algebra route

To use arXiv:2410.11942, first choose a finite 2D cellulation K^(2) and define a CSS chain complex over Z_d:
\[
C_2(K;Z_d)\xrightarrow{\partial_2}C_1(K;Z_d)
\xrightarrow{\partial_1}C_0(K;Z_d),\qquad \partial_1\partial_2=0.
\]
A CSS construction additionally requires compatible X- and Z-check maps with exact commutation (the relevant product of check matrices is zero modulo d). Boundary conditions must be encoded in the maps, not appended verbally.

For a chosen boundary, compute:
1. the stabilizer/check module and its commutant;
2. the boundary operator algebra and its center;
3. the quotient describing logical/boundary sectors;
4. isotropy/commutation conditions for a candidate gapped boundary;
5. Smith/Hermite normal forms over the correct coefficient ring, with prime/non-prime d treated according to the paper's hypotheses.

**Q6 gate:** do not take the entire 6-cube as K^(2). A valid candidate must identify a 2D subcomplex, quotient, slice, or other reduction and prove that its boundary maps and locality structure are the intended ones. Any reduction must preserve the relevant PSU/Anti-Twin exchange action. The existing counts 64=1+7+7+49 are not themselves a CSS construction or a topological-code parameter set.

## 6. Interface to the existing Cartan and bimetric programme

The discrete Cartan proposal already distinguishes:
- Lorentz links L_vw in SO^+(1,3);
- edge coframes E_vw;
- face holonomy H_f, a curvature observable;
- transported coframe closure T_f, a candidate integrated torsion observable;
- internal gauge links U_vw, separate from Lorentz links.

Retain the tensor-product separation
\[
\mathcal H=\mathcal H_{\rm geom}\otimes\mathbb C^2_{\rm sheet}
\otimes\mathcal H_{\rm matter}.
\]
The sheet operator J_s acts on the middle factor. Cartan torsion is built from E,L, not from J_s. Curvature of an internal U(1) or SU(2) connection is not Lorentz curvature. The discrete Cartan construction still requires a genuine 4D refinement family; Q6 is not itself that mesh.

The two-sheet Einstein–Cartan action P3 and its P3.1/P3.2 constraint audits remain the dynamics/consistency branch. The topological-interface route does not repair the open torsionful constraint algebra, Boulware–Deser mode question, throat matching, or continuum limit. Conversely, a bimetric action does not automatically provide a topological condensate.

## 7. Executable research gates and acceptance criteria

| Gate | Required artifact | Acceptance criterion | Status |
|---|---|---|---|
| G0 | Source/version manifest for Facebook leads | Exact paper title, authors, version/date, source URL and extracted claim | PARTIAL |
| G1 | Sheet-algebra unit test | Verify J^2=I, JQJ^-1=-Q, projector identities exactly | PASS (exact finite-dimensional audit) |
| G2a | Q6 cubical 2-skeleton chain complex | Explicit cells, integer boundary matrices, partial_1 partial_2=0, CSS commutation and exact F2 ranks | PASS (abstract chain complex only) |
| G2b | Local-link obstruction and equivariant surface pilot | Certify whether raw 2-skeleton is a surface; test a complement-equivariant 2D subcomplex | RAW Q6 2-SKELETON FAIL; PILOT PASS (not a full reduction) |
| G2c | Q6 Gray-product torus | 64 vertices, 2-manifold links, equivariant free involution, exact CSS homology and canonical 49-space invariance | PASS combinatorially; PSU identification CONDITIONAL |
| G3 | CSS/operator algebra | Exact commutation, centralizer, logical quotient and boundary algebra | OPEN |
| G4 | Condensation data | Explicit category, E_1-algebra object, anomaly and condensability checks | OPEN |
| G5 | Cartan interface coupling | Gauge-invariant local action and independent variations in E,L | OPEN |
| G6 | Continuum/physical validation | 4D refinement, consistency/stability/convergence, causal and perturbative checks | OPEN |

No numerical coefficient or physical parameter is introduced by this literature bridge. Any future code must use exact arithmetic where possible and must report finite-complex results separately from continuum or experimental claims.


## 7B. G2c — Q6 Gray-product torus reduction

A stronger candidate than the two-sphere pilot is the product of two cyclic Gray Hamiltonian subgraphs in
\[
Q_6=Q_3\square Q_3.
\]
Use the cyclic Gray order
\[
000,001,011,010,110,111,101,100
\]
in each factor. Consecutive words, including the last and first, differ in one bit. The product of these two 8-cycles is a cubical torus
\[
K_{\rm tor}=C_8\square C_8\subset Q_6^{(1)}
\]
with its product square cells in the 2-skeleton. Its exact cell counts are
\[
(f_0,f_1,f_2)=(64,128,64),\qquad \chi=64-128+64=0.
\]
Every selected edge belongs to exactly two selected squares, and every vertex link is a 4-cycle. Thus this is a closed cubical 2-manifold, not merely an abstract 2-complex. It uses **all 64 Q6 vertices**.

The associated cellular boundary matrices satisfy the exact integer identity
\[
D_0D_1=0.
\]
Over \(\mathbb F_2\), the ranks are
\[
\operatorname{rank}D_0=63,\qquad \operatorname{rank}D_1=63.
\]
Putting qubits on the 128 edges gives
\[
k=128-63-63=2,
\]
as expected for a torus. This is the first candidate in this line of work with a nontrivial logical sector.

### Equivariant sheet-exchange candidate

In each Q3 factor, flip the first two bits and leave the third fixed:
\[
\rho(x_1,x_2,x_3)=(1-x_1,1-x_2,x_3).
\]
For the chosen Gray order this acts exactly by index translation \(i\mapsto i+4\). On the product torus,
\[
\sigma(i,j)=(i+4,j+4)\pmod 8.
\]
It is a free, orientation-preserving involution on vertices, edges and faces. The quotient has cell counts \((32,64,32)\), Euler characteristic zero, and is again a torus; the cover is a two-sheeted torus cover. This supplies an explicit geometric candidate for the unitary \(U\) acting on the non-sheet factor in the exchange-covariance relation \(J_s\otimes U\). It is **not** automatically the physical PSU–Anti-Twin sheet exchange: that identification must agree with the previously declared action on the Q6 trigrams and fields.

### The 49-dimensional mixed sector

At the level of the 64-dimensional vertex-function module, write
\[
\mathbb R^8=\langle\mathbf 1\rangle\oplus V_0,
\qquad V_0=\{f:\sum_{i=0}^7f(i)=0\},\quad \dim V_0=7.
\]
Then
\[
\mathbb R^{64}\cong
(\langle\mathbf1\rangle\otimes\langle\mathbf1\rangle)
\oplus(V_0\otimes\langle\mathbf1\rangle)
\oplus(\langle\mathbf1\rangle\otimes V_0)
\oplus(V_0\otimes V_0),
\]
with dimensions \(1+7+7+49\). Since the Gray-index translation permutes coordinates, it preserves constants and the zero-sum subspace in each factor; hence it preserves the 49-dimensional mixed tensor summand.

This proves preservation of the **canonical tensor decomposition**. It does not yet prove that this summand is identical to any more specifically defined 49-mode subspace in the existing Q6 representation/register; that basis/intertwiner must be checked against the prior Q6 definitions before declaring the original mixed modes preserved.

### Exact status and limitations

The executable certificate in `scripts/audits/psu_q6_interface_gates.py` constructs the torus cells, checks the boundary identity, computes the \(\mathbb F_2\) ranks, verifies the edge-incidence and free involution, and records the quotient. The CI run is the authority for the implementation status.

- **PASS (combinatorial):** 64-vertex cubical torus subcomplex of Q6; local surface links; Euler characteristic 0.
- **PASS (algebraic):** CSS chain complex with two logical qubits.
- **PASS (equivariant candidate):** free involution and torus quotient.
- **PASS (canonical module):** preservation of the \(1+7+7+49\) tensor decomposition.
- **CONDITIONAL:** identification of the chosen Q6 involution with the already intended PSU–Anti-Twin sheet swap, and identification of the canonical 49-space with the previously designated mixed-mode subspace.
- **OPEN:** boundary operator algebra, anyon/defect data, condensable \(E_1\)-algebra, anomaly checks and continuum Cartan coupling.

## 8. Immediate next steps

1. Recover the exact Facebook export records for posts 358 and 352, including title, authors, arXiv version and any corrections. This note uses the arXiv records, not the Facebook text, as the bibliographic authority.
2. Add an exact unit test for the two-sheet Pauli algebra and its tensor-factor action.
3. Inspect the Q6 cubical complex for a mathematically justified 2D subcomplex or quotient. If none preserves the needed structure, do not force a stabilizer interpretation.
4. Only after G2–G3 pass, adapt the operator-algebra boundary algorithm.
5. Only after a topological order and interface category are defined, test the E_1-condensation conditions.
6. Keep the P3/P3.1/P3.2 gravitational constraint programme independent and cross-link only at an explicitly derived interface action.

## 9. References

- L. Kong, Z.-H. Zhang, J. Zhao, H. Zheng, *Higher condensation theory*, arXiv:2403.07813 (2024), https://arxiv.org/abs/2403.07813.
- Z. Liang, B. Yang, J. T. Iosue, Y.-A. Chen, *Operator algebra and algorithmic construction of boundaries and defects in (2+1)D topological Pauli stabilizer codes*, arXiv:2410.11942, https://arxiv.org/abs/2410.11942.
- Z. Li et al., *Tripartite Haar random state has no bipartite entanglement*, arXiv:2502.04437, https://arxiv.org/abs/2502.04437.
- L. Boyle, K. Finn, N. Turok, *CPT-Symmetric Universe*, Phys. Rev. Lett. 121, 251301 (2018), https://arxiv.org/abs/1803.08928.

## 10. Repository crosswalk

Parent records:
- research/PSU_MASTER_REGISTER_2026-12-07.md
- research/PSU_RECOVERY_BACKLOG_2026-12-07.md
- research/DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md
- research/P3_TWO_SHEET_EINSTEIN_CARTAN_PSU_ANTITWIN_2026-12-03.md
- research/P3_1_CANONICAL_3PLUS1_TORSIONLESS_BIMETRIC_BRANCH_2026-12-03.md
- research/P3_2_RELATIVE_LORENTZ_AND_ADM_BIMETRIC_CONSTRAINT_AUDIT_2026-12-03.md

This document is a source-grounded research specification. It is not a theorem-register card and must not be counted as a proved PSU result.


## 7A. G1/G2 exact audit — 9 December 2026

Executable artifact: `scripts/audits/psu_q6_interface_gates.py`  
CI workflow: `.github/workflows/psu-q6-interface-gates.yml`

### G1 — two-sheet algebra: PASS

On the sheet factor `C^2`, use the exact matrices
\[
J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\widehat Q=Q/q_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\quad
P_+=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
P_-=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\]
Exact rational/integer arithmetic verifies
\[
J^2=I,\quad J\widehat QJ^{-1}=-\widehat Q,\quad
\widehat Q^2=I,
\]
\[
P_\pm^2=P_\pm,\quad P_+P_-=0,\quad P_++P_-=I,\quad
JP_\pm J^{-1}=P_\mp.
\]
For a sheet-diagonal operator \(H_0=\mathrm{diag}(H_+,H_-)\), exchange conjugation swaps the two blocks; invariance is equivalent to \(H_+=H_-\) when the exchange acts trivially on the non-sheet factors. The script exhaustively checks the scalar specialization over a finite integer test set; the block identity itself follows by direct matrix multiplication.

**Interpretation boundary:** this proves a representation-theoretic \(\mathbb Z_2\) exchange identity. It does not prove a physical charge current, a gauge symmetry, anomaly cancellation, or a PSU interaction.

### G2a — Q6 cubical 2-skeleton: PASS as an abstract chain complex

Take the 2-skeleton of the six-dimensional unit cube. Its cells are:
\[
(f_0,f_1,f_2)=(64,192,240).
\]
Orient every edge in the positive coordinate direction. For a square in directions \(i<j\), use
\[
\partial_2[I_i\times I_j]
=e_j(v+e_i)-e_j(v)-e_i(v+e_j)+e_i(v).
\]
The edge boundary is \(\partial_1 e_{vw}=w-v\). The script constructs the integer matrices
\[
D_0\in M_{64\times192}(\mathbb Z),\qquad
D_1\in M_{192\times240}(\mathbb Z)
\]
and verifies the exact integer identity \(D_0D_1=0\), not merely its reduction modulo two.

Over \(\mathbb F_2\), the exact row-reduction certificate gives
\[
\operatorname{rank}D_0=63,\qquad
\operatorname{rank}D_1=129.
\]
Putting qubits on edges, \(H_X=D_0\) and \(H_Z=D_1^T\), so
\[
H_XH_Z^T=D_0D_1=0,\qquad
k=192-63-129=0.
\]
Thus this is a valid finite CSS chain-complex construction with 192 edge qubits and **zero logical qubits**. The kernel dimension of \(D_1\) in the truncated 2-skeleton is \(240-129=111\); these are 2-cycles before adjoining 3-cells. In the full six-cube, the 3-cell boundary has rank 111 and kills this \(H_2\), consistently with contractibility.

### G2b — exact local obstruction and equivariant pilot

The raw 2-skeleton fails the local test for a 2-manifold. At each vertex of the six-cube, the six incident coordinate directions are pairwise joined in the link because every pair spans a square. Thus the vertex link is exactly \(K_6\), with six vertices, fifteen edges and degree sequence \((5,5,5,5,5,5)\). A point-link in a 2-manifold must be a circle (interior) or an interval (boundary), not \(K_6\). Equivalently, every edge of the raw 2-skeleton is incident to five square faces, whereas a surface has one or two incident 2-cells per edge. This is an exact combinatorial obstruction, not a numerical observation.

An equivariant pilot subcomplex is now constructed explicitly. Let \(S_0\) be the boundary of the 3-dimensional coordinate subcube with coordinates 0,1,2 free and coordinates (3,4,5) fixed to (0,0,0). Let \(S_1\) be its bitwise-complement partner, with (3,4,5)=(1,1,1). They are disjoint cubical 2-spheres, each with \((f_0,f_1,f_2)=(8,12,6)\) and Euler characteristic 2. Bitwise complement exchanges the two components freely. The quotient of their disjoint union by this exchange is one \(S^2\), not a torus; its first homology vanishes and the associated closed-surface CSS code has zero logical qubits.

This pilot proves that a small 2D manifold carrier with a free sheet exchange can be extracted from Q6. It does **not** preserve all 64 vertices, the 49 mixed modes, or a nontrivial topological sector; it is therefore not yet the required PSU topological reduction and cannot justify applying the (2+1)D boundary/defect algorithm to the full Q6 model. A useful reduction must additionally preserve the designated Q6 data and produce nontrivial, controlled boundary/logical algebra.

**Gate interpretation:** G2a remains PASS as an abstract chain-complex/CSS identity. The unmodified Q6 2-skeleton is explicitly rejected as a 2-manifold. The two-sphere pilot is PASS only as an exact local equivariant model. The full G2b reduction preserving the intended Q6 carrier and 49 mixed modes remains OPEN.

### Audit outcome

- G1: `PASS`
- G2a: `PASS`
- G2b raw 2-skeleton: `FAIL` as a 2-manifold; equivariant S²-pair pilot: `PASS` (local model only); full Q6-preserving reduction: `OPEN`
- G3 (nontrivial topological order, boundary algebra and logical quotient): `OPEN`
- G4 (higher-condensation \(E_1\)-algebra/anomaly data): `OPEN`

CI must rerun after the G2b extension; the prior G1/G2a CI result does not certify the new G2b audit.
