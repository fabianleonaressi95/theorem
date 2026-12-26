# Dossier 18: Connessione Covariante Accoppiata tra Fascio di Rango 2 e Torsione di Cartan su $B_7$

**Script riproducibile:** `scripts/audits/b7_covariant_cartan_sheaf_connection.py`  
**Output certificato:** `audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json`

---

## 1. Costruzione dell'Operatore Accoppiato $D_1^{\alpha,\kappa}$ e dell'Operatore di Dirac–Hodge–Cartan $\mathcal{D}^{\alpha,\kappa}$

Sul fibrato associato $\mathcal{E} = \mathcal{F}_{q^*} \otimes \mathbb{R}^2$ ($C^0 \oplus C^1 \oplus C^2 \cong \mathbb{R}^{18} \oplus \mathbb{R}^{42} \oplus \mathbb{R}^{28} = \mathbb{R}^{88}$), per ciascuna delle $14$ facce $t$ con vettore di torsione di Cartan $T^\alpha_t = (T_{t,x}, T_{t,y})^T \in \mathbb{R}^2$, definiamo la matrice di accoppiamento conforme-rotazionale $CO(2)$:
$$\mathbf{K}(T^\alpha_t) = \begin{pmatrix} T_{t,x} & -T_{t,y} \\ T_{t,y} & T_{t,x} \end{pmatrix}, \qquad \mathbf{K}(T^\alpha_t)^T \mathbf{K}(T^\alpha_t) = \|T^\alpha_t\|^2 I_2.$$
L'operatore di cobordo di grado $1$ accoppiato alla torsione di Cartan (parametro $\kappa \in \mathbb{R}$) e l'operatore simmetrico di Dirac–Hodge–Cartan $88 \times 88$ sono:
$$D_1^{\alpha,\kappa} = \Bigl(I_{28} + \kappa\,\mathrm{diag}_{t=1}^{14}\mathbf{K}(T^\alpha_t)\Bigr) D_1^\alpha, \qquad \mathcal{D}^{\alpha,\kappa} = \begin{pmatrix} 0 & (D_0^\alpha)^T & 0 \\ D_0^\alpha & 0 & (D_1^{\alpha,\kappa})^T \\ 0 & D_1^{\alpha,\kappa} & 0 \end{pmatrix}.$$

---

## 2. Risultati nei 7 Regimi Certificati

| Regime | $\kappa$ | $\|T^\alpha\|_F$ | $\|D_1^{\alpha,\kappa} D_0^\alpha\|_F$ | $\dim\ker \mathcal{D}^{\alpha,\kappa}$ | $\Delta_1^{\alpha,\kappa}$ $[\lambda_{\min}, \lambda_{\max}]$ | $\lambda_{\min}(F_1^{\alpha,\kappa})$ |
|---|---:|---:|---:|---:|---|---:|
| **0. Piatto** ($\alpha=0$) | $0$ | $3.2469$ | **$0.0000$** | **4** | $[18.0000,\ 398.00]$ | **$+2.00$** |
| **1. Cerniera pura** ($\eta$) | $0$ | **$0.0000$** | $270.7778$ | **4** | $[17.0223,\ 481.00]$ | $-132.05$ |
| **2. Cerniera pura** ($\eta$) | $1$ | **$0.0000$** | $270.7778$ | **4** | $[17.0223,\ 481.00]$ | $-132.05$ |
| **3. BGTD Levi-Civita** | $0$ | $0.6706$ | $187.1618$ | **4** | $[16.7488,\ 434.42]$ | $-77.56$ |
| **4. BGTD Levi-Civita** | $1$ | $0.6706$ | $210.0448$ | **4** | **$[21.0326,\ 475.69]$** | $-94.00$ |
| **5. BGTD + $\tau_{\text{apex-anti}}$** | $0$ | $1.4753$ | $275.3667$ | **4** | $[10.1656,\ 506.24]$ | $-161.13$ |
| **6. BGTD + $\tau_{\text{apex-anti}}$** | $1$ | $1.4753$ | $288.4191$ | **4** | $[10.4901,\ 682.71]$ | $-180.00$ |

---

## 3. Teoremi e Osservazioni Principali

1. **Invarianza della cerniera pura (`PROVED` + `EXACT_CERTIFICATE`):** poiché $T^\eta = 0$ identicamente su tutte le $14$ facce, $\|D_1^{\eta,1} - D_1^{\eta,0}\|_F = 9.74\times 10^{-15}$: la connessione $\eta$ è insensibile all'accoppiamento di torsione $\kappa$.
2. **Invarianza dell'indice analitico di $\mathcal{D}^{\alpha,\kappa}$ (`PROVED`):** poiché $\mathcal{D}^{\alpha,\kappa}$ è un operatore dispari fra $C^0 \oplus C^2$ ($\dim = 46$) e $C^1$ ($\dim = 42$), il suo indice è $46 - 42 = 4$, garantendo $\dim\ker \mathcal{D}^{\alpha,\kappa} = 4$ in tutti e $7$ i regimi (anche quando $D_1^{\alpha,\kappa} D_0^\alpha \neq 0$).
3. **Effetto spettrale di $\kappa = 1$ (`NUMERIC`):** in presenza dell'offset BGTD $\lambda$ ($T^{\alpha^{LC}} \neq 0$), l'accoppiamento di Cartan alza il gap spettrale di $\Delta_1$ (`16.7488 -> 21.0326` su $\alpha^{LC}$) e amplifica l'ostruzione covariante $\|D_1^{\alpha,\kappa} D_0^\alpha\|_F$.
