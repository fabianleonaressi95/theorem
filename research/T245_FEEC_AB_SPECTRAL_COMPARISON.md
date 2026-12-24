# T245 Passaggio 1 — Ricostruzione FEEC di grado 1 e confronto spettrale A vs B

**Data:** 2026-12-23  
**Script:** `scripts/audits/t245_feec_ab_spectral_comparison.py`  
**Output JSON:** `reports/T245_FEEC_AB_SPECTRAL_COMPARISON.json`  
**Test:** `tests/test_t245_feec_ab_spectral_comparison.py`

## 1. Obiettivo

Dopo aver certificato in PR #1900 che $Y_A = B_1 Q_t J_A$ e $Y_B = B_1 Q_t J_B$ non sono trasportabili l'uno nell'altro sotto nessuna delle 16 simmetrie $D_8 \times C_2$ di $Q_6$, questo Passaggio 1 confronta i due settori nel prodotto interno FEEC di grado 1:
$$G_s = Y_s^T M_1 Y_s, \qquad K_s = Y_s^T A_1 Y_s, \qquad K_s u = \lambda G_s u \quad (s \in \{A, B\}),$$
decomponendo $A_1 = L_1 = D_0 D_0^T + D_1^T D_1$ nella parte **esatta (gradiente)** $D_0 D_0^T$ e **co-esatta (rotore)** $D_1^T D_1$.

## 2. Risultati Verificati

### Certificati esatti (`EXACT_CERTIFICATE`)
- SHA-256 dei due bundle verificati prima della lettura.
- Operatori interi $D_0$ ($192 \times 64$) e $D_1$ ($240 \times 192$) ricostruiti sugli `edges` e `Q6_adjacency` dell'archivio con **$D_1 D_0 = 0$** identicamente.
- Matrici $G_s, K_s, K_{\text{grad}, s}, K_{\text{curl}, s}$ ($3 \times 3$) calcolate esattamente su $\mathbb{Q}$ tramite rappresentazione dyadica.

### Spettri generalizzati (`NUMERIC`)

| Settore | Autovalori gen. $L_1$ | Autovalori gen. $D_0 D_0^T$ (grad) | Autovalori gen. $D_1^T D_1$ (curl) | Rapporto traccia curl / grad |
| :---: | :--- | :--- | :--- | :---: |
| **A** | `[6.6370, 7.0434, 7.4342]` | `[2.8419, 2.8983, 3.2469]` | `[3.4274, 4.1461, 4.5540]` | **1.3494** |
| **B** | `[6.5655, 7.0558, 7.4153]` | `[2.8968, 3.5641, 3.6963]` | `[3.4258, 3.6630, 3.7907]` | **1.0711** |

**Osservazione quantitativa:** mentre lo spettro totale di $L_1$ appare quasi coincidente tra $A$ e $B$, la decomposizione di Hodge separa nettamente i due settori: **$A$ è significativamente più carico sulla componente co-esatta/rotazionale (`curl/grad = 1.3494`), mentre $B$ è quasi bilanciato (`1.0711`)** e ha energia di gradiente più elevata.

## 3. Passi successivi (`OPEN`)

- **Passaggio 2:** decomposizione di Bochner–Weitzenböck $L_s = L_{B,s} + F_s$ e firma di curvatura di Forman per distinguere $A$ e $B$ (`arXiv:2610.28455v3`).
- **Passaggio 3–4:** proiezioni armoniche $Q_6 \to Q_k$ (`arXiv:2604.08386v2`) e dinamica anisotropa $P_{vu} = D_v^{-1/2} M_{vu} D_v^{-1/2}$ sui due settori.
