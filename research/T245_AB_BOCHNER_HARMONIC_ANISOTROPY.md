# T245 Passaggi 2, 3, 4 — Firma Bochner–Forman, Coarse-Graining Armonico e Dinamica Anisotropa (A vs B)

**Data:** 2026-12-23  
**Script:** `scripts/audits/t245_ab_bochner_harmonic_anisotropy.py`  
**Output JSON:** `reports/T245_AB_BOCHNER_HARMONIC_ANISOTROPY.json`  
**Test:** `tests/test_t245_ab_bochner_harmonic_anisotropy.py`

## 1. Passaggio 2 — Firma di Curvatura Bochner–Weitzenböck (`NUMERIC`)

Costruendo per ciascun settore $s \in \{A, B\}$:
- il **Laplaciano di Bochner anisotropo di grado 0** $L_{0, s}$ ($192 \times 192$) con $M_{e,s} = y_{s,e} y_{s,e}^T + 0.05 I_3$ e $W_e = R_{\text{SO(3)}, e}$;
- il **Laplaciano di Hodge covariante pesato di grado 1** $\Delta_{1, s} = D_{0,s} D_{0,s}^T + D_{1,s}^T D_{1,s}$ ($576 \times 576$);

otteniamo la decomposizione $\Delta_{1, s} = B_{1, s} + F_{1, s}$ (`arXiv:2610.28455v3`):

| Settore | $\dim \ker(L_{0,s})$ | $\lambda_{\min}(B_{1,s})$ | $\lambda_{\min}(F_{1,s})$ | $\operatorname{mean}(F_{1,s})$ | $\operatorname{tr}(F_{1,s})$ | $\|F_{1,s}\|_F$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | `1` | `32.4117` | `-126.7618` | `-88.8597` | `-51183.19` | `2175.49` |
| **B** | `1` | `29.8899` | `-148.2738` | `-91.3242` | `-52602.73` | `2256.81` |

La distanza di Frobenius tra i due tensori di curvatura di Forman di grado 1 è **$\|F_{1,A} - F_{1,B}\|_F = 479.7556$**.

## 2. Passaggio 3 — Coarse-Graining Armonico $Q_6 \to Q_3$ (`NUMERIC`)

Proiettando i segnali nodali e le transizioni pesate sulle 8 macro-fibre di $Q_3$ (`arXiv:2604.08386v2`):

- **Proiezione assi `(0, 1, 2)`:** $\|P_A^{\text{macro}} - P_B^{\text{macro}}\|_F = \mathbf{0.2937}$
- **Proiezione assi `(3, 4, 5)`:** $\|P_A^{\text{macro}} - P_B^{\text{macro}}\|_F = \mathbf{0.1831}$

I due settori producono **due dinamiche coarse-grained distinguibili** sotto entrambe le proiezioni ipercubiche canoniche.

## 3. Passaggio 4 — Dinamica Anisotropa su $V(Q_6) \times \mathbb{S}^2$ (`NUMERIC`)

Con la legge di transizione $P_{vu, s} = D_{v,s}^{-1/2} M_{vu,s} D_{v,s}^{-1/2}$ e trasporto $W_{vu} = R_{\text{SO(3)}, e}$:

| Settore | Gap spettrale $\lambda_1^+(\Delta_{B,s})$ | Frustrazione $\eta_{B,s}$ ($\mathbb{S}^2$) | Hitting time antipodale (media / mediana) | Err. somma prob. |
| :---: | :---: | :---: | :---: | :---: |
| **A** | `0.1137` | `0.1003` | `103.87` / `71.0` | `6.04e-14` |
| **B** | `0.1096` | `0.1303` | `101.63` / `82.0` | `6.85e-14` |

## 4. Stato Epistemico

- **`EXACT_CERTIFICATE`:** SHA-256 dei bundle.
- **`NUMERIC`:** decomposizione Bochner–Forman, spettri, proiezioni coarse-grained $8\times 8$, frustrazione $\mathbb{S}^2$ e simulazione Monte Carlo su $V(Q_6)\times \mathbb{S}^2$.
- **`OPEN`:** verifica completa dei Teoremi di Cheeger 4.2–4.4 con grafo companion e sincronizzazione $O(3)$.
