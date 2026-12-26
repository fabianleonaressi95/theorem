# Dossier 20: Teorema sul Difetto di Nilpotenza, Invertibilità di $M_{\alpha,\kappa}$ e Deformazioni Torsionali su $B_7$

**Script riproducibile:** `scripts/audits/b7_nilpotency_defect_theorem_audit.py`  
**Output certificato:** `audits/B7_NILPOTENCY_DEFECT_THEOREM.json`

---

## 1. Teorema — Trasformazione del Difetto di Nilpotenza (`PROVED` + `EXACT_CERTIFICATE`)

Siano $R^\alpha := D_1^\alpha D_0^\alpha$ e $D_1^{\alpha,\kappa} = M_{\alpha,\kappa} D_1^\alpha$, con $M_{\alpha,\kappa} = I_{28} + \kappa\,\mathrm{diag}_{t=1}^{14}\mathbf{K}(T^\alpha_t)$. Per associatività:
$$R^{\alpha,\kappa} := D_1^{\alpha,\kappa} D_0^\alpha = M_{\alpha,\kappa} R^\alpha.$$
Ciascun blocco $2\times 2$ di $M_{\alpha,\kappa}$ ha determinante esatto (verificato anche su $\mathbb{Q}$):
$$\det M_t = (1 + \kappa T_{t,x})^2 + \kappa^2 T_{t,y}^2 \ge 0,$$
che è strettamente positivo salvo il caso particolare $T_{t,y}=0$ e $\kappa = -1/T_{t,x}$. Quando tutti i $14$ blocchi $M_t$ sono invertibili, vale esattamente:
$$R^{\alpha,\kappa} = 0 \iff R^\alpha = 0, \qquad \operatorname{rank}(R^{\alpha,\kappa}) = \operatorname{rank}(R^\alpha).$$

---

## 2. Verifica nei Regimi di Dossier 18 + Complesso Piatto Deformato

| Regime | $\kappa$ | $\min_t \det M_t$ | $\operatorname{rank}(R^\alpha)$ | $\operatorname{rank}(R^{\alpha,\kappa})$ | $\|R^\alpha\|_F \to \|R^{\alpha,\kappa}\|_F$ |
|---|---:|---:|---:|---:|---|
| **0. Piatto** ($\alpha=0$) | $0$ | $1.0000$ | **0** | **0** | $0.00 \to 0.00$ |
| **0b. Piatto deformato** ($\alpha=0$) | $1$ | $1.2206$ | **0** | **0** | **$0.00 \to 0.00$** (complesso conservato) |
| **1–2. Cerniera pura** ($\eta$) | $0 \to 1$ | $1.0000$ | **14** | **14** | $270.78 \to 270.78$ ($T^\eta=0, R^\eta\neq 0$) |
| **3–4. BGTD Levi-Civita** ($\alpha^{LC}$) | $0 \to 1$ | $1.2595$ | **14** | **14** | $187.16 \to 210.04$ |
| **5–6. BGTD + $\tau_{\text{apex-anti}}$** | $0 \to 1$ | $0.8447$ | **14** | **14** | $275.37 \to 288.42$ |

---

## 3. Indipendenza Logica e Deformazioni Coerenti (`PROVED`)

1. **Indipendenza tra torsione di Cartan $T^\alpha$ e nilpotenza $R^\alpha$:**
   - Nel regime $\eta$ (*pure hinge*), $T^\eta = 0$ ma $\operatorname{rank}(R^\eta) = 14$ ($T^\eta=0 \not\implies D_1^\eta D_0^\eta = 0$).
   - Nel regime $\alpha = 0$, $\|T^0\|_F = 3.2469 \neq 0$ ma $\operatorname{rank}(R^0) = 0$ ($D_1^0 D_0^0 = 0$).
2. **Deformazioni coerenti $(\widetilde D_0, \widetilde D_1)$:**
   - Nessuna coniugazione invertibile $(G_0, G_1, G_2)$ può annullare un difetto $R^\alpha \neq 0$ ($\widetilde D_1 \widetilde D_0 = G_2 R^\alpha G_0^{-1}$ ha lo stesso rango).
   - Al contrario, applicando la deformazione torsionale $M_{0,\kappa}$ al complesso piatto (o a una sua coniugazione di gauge $(G_1 D_0^0 G_0^{-1}, M_\kappa G_2 D_1^0 G_1^{-1})$), si ottiene un **autentico complesso nilpotente deformato** ($\widetilde D_1 \widetilde D_0 = 0$, verificato in `0b` per $\kappa=1$).
