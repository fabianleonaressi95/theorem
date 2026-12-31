# ADIPRASITO_SUSPENSION_AND_SOCLE — Lemma 7.5, Lemma 9.3 & Interior Socle

**Source:** Adiprasito (2019), §§3, 7.5, 9.3–9.4; `ADIPRASITO_THEOREM_9_2_PROOF_RECONSTRUCTION.md` §§4, 33–35.

1. **Interior Socle Splitting (`CONDITIONAL`):**
   For $i$-fold suspension $\operatorname{susp}^i M$, $\mathcal{B}^*(\operatorname{susp}^i M) = \mathcal{A}^*(\operatorname{susp}^i M)/(\operatorname{Soc}^\circ)^*(\operatorname{susp}^i M)$ with
   $$(\operatorname{Soc}^\circ)^*(\operatorname{susp}^i M) \cong (\operatorname{Soc}^\circ)^*(\operatorname{susp}^{i-1} M) \oplus x_{n_i}(\operatorname{Soc}^\circ)^*(\operatorname{susp}^{i-1} M).$$
2. **Lemma 7.5 & 9.3 Conjugation (`CONDITIONAL`):**
   Setting $\vartheta = x_n - x_s$, $\vartheta^{d-2k}: \mathcal{A}^k(\pi\Sigma) \to \mathcal{A}^{d-k}(\pi\Sigma)$ conjugates via cone maps to $x_n^{d-2k-1}: \mathcal{A}^{k+1}(\operatorname{susp}\Sigma, s*\Sigma) \to \mathcal{A}^{d-k}(n*\Sigma)$.
3. **Ishida & Star-Restriction Certificates (`EXACT_CERTIFICATE` on $M_{4,3}$ & $C_4*C_3$):**
   - `adiprasipto_north_cone_star_naturality.py` (#1882): exact degree-1 square $T_{n,\sigma} R_\sigma - R_{n*\sigma} T_n = 0$ on all 63 face stars of $C_4*C_3$.
   - `adiprasito_relative_augmentation_matrix.py` (#1886): exact relative augmentation square verifier.
   - `adiprasipto_torus_c4_vertex_star_kernel*.py` (#1869, #1873, open #1876): exact degree 1, 2, 3 vertex-star kernels on $M_{4,3}$.
4. **$\ell^3: B^2 \to B^5$ on $S^6$ (`OPEN`):** Sparse degree-3 Artinian rank witness in PR #1955; full $\ell^3$ isomorphism on $B^*(S^6)$ remains `OPEN`.
