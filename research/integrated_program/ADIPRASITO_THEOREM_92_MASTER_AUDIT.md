# ADIPRASITO_THEOREM_92_MASTER_AUDIT — Obligation Matrix & PR Reconciliation

**Source:** K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity* (v4, 2 July 2019, arXiv:1812.10454), Theorem 9.2, §§3, 5–9.  
**Parent Dossier:** [`research/ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md`](../ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md)  
**Status:** Proof reconstruction in progress; **Theorem 9.2 is NOT declared proved globally here**.

---

## 1. Current GitHub PR Status (`fabianleonaressi95/theorem`)

| PR | Title | Actual State | Key Artifact |
|---|---|---|---|
| #1803 | Reconstruct Adiprasito Theorem 9.2 proof chain | **MERGED** | `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` |
| #1835 | Derive Adiprasito relative cone trace normalization | **MERGED** | `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` |
| #1845 | Reuse Ishida complex for external-star suspension comparison | **MERGED** | `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` |
| #1863 | Exact relative Cone-II bases for the C4 disk | **MERGED** | `scripts/audits/adiprasipto_c4_cone_disk_envelope.py` |
| #1869 | Exact degree-one vertex-star kernel for Adiprasito restriction | **MERGED** | `scripts/audits/adiprasipto_torus_c4_vertex_star_kernel.py` |
| #1873 | Exact degree-two vertex-star kernel for Adiprasito restriction | **MERGED** | `scripts/audits/adiprasipto_torus_c4_vertex_star_kernel_degree2.py` |
| #1876 | Exact degree-three vertex-star kernel for Adiprasito restriction | **OPEN** | `scripts/audits/adiprasipto_torus_c4_vertex_star_kernel_degree3.py` |
| #1886 | Exact relative augmentation matrix verifier | **MERGED** | `scripts/audits/adiprasito_relative_augmentation_matrix.py` |

---

## 2. 13-Point Mathematical Obligation Matrix (Theorem 9.2)

| # | Obligation | Source Ref | Proof / Certificate | Residual Blocker / Next Lemma | Status |
|---|---|---|---|---|---|
| 1 | Exact hypotheses & quantifiers ("open dense" $\mathcal{R}^\circ$, $\mathcal{L}_{\mathcal{A}}$) | §9.2 | Reconstructed in `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` §1 | Generic determinant non-vanishing for general $M$ | `CONDITIONAL` |
| 2 | Relative and absolute modules $\mathcal{A}^*(\Sigma, \partial\Sigma)$ | §§3, 5 | `adiprasipto_c4_cone_disk_envelope.py` | General relative $K$-module exactness | `EXACT_CERTIFICATE` (C4) / `OPEN` |
| 3 | Interior socle $(\operatorname{Soc}^\circ)^k(M) \cong (H^{k-1})^{(d)}_{(k)}(M)$ | §§3, 9.4 | `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` §4.1 | General manifold socle basis | `CONDITIONAL` |
| 4 | Lemma 7.5 & suspension reduction (Lemma 9.3) | §§7.5, 9.3–9.4 | `ADIPRASITO_SUSPENSION_AND_SOCLE.md` | Full iterated $\Delta_i$ diagram | `CONDITIONAL` |
| 5 | Cone-I and Cone-II lemmas | §§5–6, #1863, #1882 | `adiprasipto_north_cone_star_naturality.py` (63 face stars, deg 1) | Higher-degree Cone-II squares | `EXACT_CERTIFICATE` (deg 1) / `OPEN` |
| 6 | Ishida complex & partition complexes | §3, #1845 | Reconstructed in `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` | Global partitioned image after Cone-I (#1843) | `CONDITIONAL` |
| 7 | Star restrictions & kernels $\ker^\circ_k$ | #1869, #1873, #1876 | Deg 1 & 2 merged; Deg 3 in PR #1876 (C4 torus) | General manifold formula for $\ker^\circ_k$ | `EXACT_CERTIFICATE` (C4) / `OPEN` |
| 8 | Quotient & dual module compatibility | §9.4, #1886 | `adiprasito_relative_augmentation_matrix.py` | Barred stress-image square | `EXACT_CERTIFICATE` (C4) / `OPEN` |
| 9 | Hall–Laman transport $\overline{\mathcal{K}}^{k+1} \leftrightarrow \overline{\mathcal{K}}^k$ | §§5, 9.4 | Reduced to matrix defect $D_{\mathrm{HL}}=0$ (§33.3) | Source-defined Hall–Laman square | `OPEN` |
| 10 | Manifold railway (5′)–(6′) homology injections ($H_{\le k-2}$) | §9.3 | `ADIPRASITO_S6_RAILWAY.md` | Global PL métro realization (Track A/B) | `OPEN` |
| 11 | §8 induction on links and métros | §8 | Dependency mapped | Recursive terminal-link homotopy | `OPEN` |
| 12 | Genericity & transversal-prime perturbations | §6 | C4 torus 9×9 Lefschetz witness (`T326`) | Open-dense quantifier over all $\mathcal{R}^\circ$ | `EXACT_CERTIFICATE` (witness) / `OPEN` |
| 13 | Conclusion of Theorem 9.2 ($\ell^{d-2k}: \mathcal{B}^k \to \mathcal{B}^{d-k}$) | §9.2 | Partial (T326 $M_{4,3}$ $k=1$ only) | Track A ($M_3$) & Track B ($S^6$) completion | `OPEN` |

---

## 3. Adiprasito's Five Specific Questions

1. **Applicability of hereditary §9.3 theorem to $S^6$:** Applicable to Track B ($d=7, \dim\Delta=2 \le d/2-1=2.5, k=3$), requiring $H_0$ and $H_1$ injections into $S^6$ (forcing $H_1(N_W U)=H_1(C_W)=0$). Currently `OPEN` globally (only local link screens exist).
2. **Global construction of prefix SDRs from local certificates:** Local Euler/connectedness/link-type checks do **not** imply Condition (1)'s strong deformation retraction; requires explicit simplicial collapse sequences in one common triangulation (`OPEN`).
3. **Choice between restriction maps vs interior socle / Ishida complex for $B^2$:** Tracked in #1845/#1869/#1873/#1876; vertex-star restriction kernels $\ker^\circ_k$ on $M_{4,3}$ provide exact finite tests, while Ishida/partition complexes track the general socle quotient (`CONDITIONAL`).
4. **Exact verification of $\ell^3: B^2 \to B^5$ (Track B, $S^6$):** Currently `OPEN` (see PR #1955 for sparse degree-3 Artinian rank witness on $S^6$; full $B^2 \to B^5$ matrix not yet closed).
5. **Graded comparison between AHK/Giesler and variety quotient:** Disproved as a degree-preserving isomorphism on $M_{4,3}$ ($\dim \mathcal{B}^1=9$ vs $\dim R^1_{\mathrm{Int},f}=1$, `T326` `PROVED`); only choice-dependent rank-1 paired subquotients exist so far (`T326` §4A).
