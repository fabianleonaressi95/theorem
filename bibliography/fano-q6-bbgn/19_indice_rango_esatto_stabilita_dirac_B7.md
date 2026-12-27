# Dossier 19: Indice, Rango Esatto e Stabilità Spettrale dell'Operatore di Dirac–Hodge–Cartan su $B_7$

**Script riproducibile:** `scripts/audits/b7_dirac_index_rank_gauge_audit.py`  
**Output certificato:** `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json`

---

## 1. Blocco Rettangolare $A_{\alpha,\kappa}$ e Rango Esatto $42$ (`EXACT_CERTIFICATE` + `NUMERIC`)

L'operatore simmetrico $\mathcal{D}^{\alpha,\kappa}$ ($88 \times 88$) ha struttura di chiralità tra $C^1(\mathcal{E})$ ($\dim=42$) e $C^0(\mathcal{E})\oplus C^2(\mathcal{E})$ ($\dim=46$):
$$\mathcal{D}^{\alpha,\kappa} = \begin{pmatrix} 0 & A_{\alpha,\kappa}^T \\ A_{\alpha,\kappa} & 0 \end{pmatrix}, \qquad A_{\alpha,\kappa} = \begin{pmatrix} (D_0^\alpha)^T \\ D_1^{\alpha,\kappa} \end{pmatrix} \in M_{46 \times 42}(\mathbb{R}), \qquad \Delta_1^{\alpha,\kappa} = A_{\alpha,\kappa}^T A_{\alpha,\kappa}.$$

- **Certificato razionale nel limite piatto (`EXACT_CERTIFICATE`):** tramite RREF su $\mathbb{Q}$, $\operatorname{rank}(A_{\text{scalare}}) = 21 \implies \operatorname{rank}(A_{0,0}) = \mathbf{42}$.
- **Verifica su tutti e $7$ i regimi (`NUMERIC` con $\sigma_{\min}(A) \ge 3.1884$):** $\operatorname{rank}(A_{\alpha,\kappa}) = \mathbf{42}$ ovunque, **zero** modi accidentali in $C^1(\mathcal{E})$ e **esattamente $4$ modi zero protetti dall'indice** $\operatorname{ind}(A^T) = 46 - 42 = 4$ in $C^0(\mathcal{E})\oplus C^2(\mathcal{E})$.

| Regime | $\operatorname{rank}(A)$ | $\sigma_{\min}(A)$ | Modi $C^1$ accidentali | Frazione $C^0$ nel nucleo | Frazione $C^2$ nel nucleo |
|---|---:|---:|---:|---:|---:|
| **0. Piatto** ($\alpha=0, \kappa=0$) | **42** | $4.2426$ | $0$ | $0.500$ | $0.500$ |
| **1–2. Cerniera pura** ($\eta, \kappa=0,1$) | **42** | $4.1258$ | $0$ | $0.369$ | $0.631$ |
| **3. BGTD Levi-Civita** ($\kappa=0$) | **42** | $4.0925$ | $0$ | $0.433$ | $0.567$ |
| **4. BGTD Levi-Civita** ($\kappa=1$) | **42** | $4.5861$ | $0$ | $0.446$ | $0.554$ |
| **5. BGTD + $\tau_{\text{apex-anti}}$** ($\kappa=0$) | **42** | $3.1884$ | $0$ | $0.236$ | $0.764$ |
| **6. BGTD + $\tau_{\text{apex-anti}}$** ($\kappa=1$) | **42** | $3.2388$ | $0$ | $0.220$ | $0.780$ |

---

## 2. Sweep Continuo in $\kappa \in [-2.0, +2.0]$ su BGTD Levi-Civita (`NUMERIC`)

Su tutto l'intervallo $\kappa \in [-2.0, +2.0]$, $\operatorname{rank}(A_{\alpha^{LC}, \kappa}) = 42$ rimane invariante e $\lambda_{\min}(\Delta_1^{\alpha^{LC},\kappa})$ cresce **monotonamente** (`11.3185` a $\kappa=-2$, `16.7488` a $\kappa=0$, `21.0326` a $\kappa=+1$, `26.3123` a $\kappa=+2$).

---

## 3. Covarianza di Gauge e Formulazione Intrinseca (`PROVED` + `NUMERIC`)

- Sotto il gauge equatoriale ortogonale $(G_0, G_1, G_2)$ del Dossier 13, poiché $SO(2)$ è abeliano, $G_2$ commuta esattamente con $\mathbf{K}_{\text{blk}} = I_{28} + \kappa\,\mathrm{diag}_t \mathbf{K}(T^\alpha_t)$ (`err = 9.54e-16`), garantendo la covarianza $G_2 D_1^{\alpha,\kappa} G_1^T = \mathbf{K}_{\text{blk}} D_1^{\alpha+\tau_{\text{eq}}}$ (`err = 7.22e-15`).
- **Indipendenza dai frame locali (`PROVED`):** per qualsiasi rotazione locale di frame $g_t \in SO(2)$ sulla faccia $t$, l'abelianità di $SO(2)$ assicura $g_t \mathbf{K}(v) g_t^{-1} = \mathbf{K}(v)$; tuttavia, $D_1^{\alpha,\kappa}$ resta una **deformazione torsionale** dell'operatore di cobordo ($D_1^{\alpha,\kappa} D_0^\alpha \neq 0$), non un differenziale di complesso di cocatene.
