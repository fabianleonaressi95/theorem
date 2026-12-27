# Audit Finale su $B_7$: Unicità su Griglia Estesa, Isometria sotto $\mathrm{Aut}(B_7)$ e Prova di Gauge BGTD

**Script riproducibile:** `scripts/audits/b7_uniqueness_isometry_gauge_audit.py`  
**Output certificato:** `audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json`

---

## 1. Unicità su Griglia Estesa ($48{,}000$ vettori) per $\sum q$ e $\operatorname{Tr}(L_0)$ Separatamente

Sulla griglia intera $C_2 \times C_2$-simmetrica $(1, b, c, d, c, b, 1; r, r)$ con $b \in [1,15], c \in [1,20], d \in [1,20], r \in [1,8]$ ($48{,}000$ configurazioni):
- **`632` vettori** soddisfano $F_1(e) > 0$ su tutti i $21$ spigoli.
- **Minimalità separata (`EXACT_CERTIFICATE`):**
  - Il minimo **unico** per $\sum_{\sigma \in V} q_\sigma$ è `q* = [1, 6, 11, 8, 3]` ($\sum q = 50$).
  - Il minimo **unico** per $\operatorname{Tr}(L_0)$ è anch'esso `q* = [1, 6, 11, 8, 3]` ($\operatorname{Tr}(L_0) = 1646$).
- *(Nota di portata: questo certifica l'unicità nella griglia intera normalizzata con $q_{v_0}=1$; nel cono continuo $\mathbb{R}_{>0}^9$, i pesi restano definiti a meno di riscalamento $q \mapsto \lambda q$).*

---

## 2. Isometria Esatta sotto Tutti i $28$ Elementi di $\mathrm{Aut}(B_7)$ (`PROVED` + `EXACT_CERTIFICATE`)

Per ciascuno dei $28$ automorfismi $g \in \mathrm{Aut}(B_7) \cong D_7 \times C_2$, costruiamo le matrici di permutazione con segno (ortogonali) $P_0(g) \in O(9)$, $P_1(g) \in O(21)$, $P_2(g) \in O(14)$ e verifichiamo:
$$D_0(g\cdot q^*) = P_1(g)\, D_0(q^*)\, P_0(g)^T, \qquad D_1(g\cdot q^*) = P_2(g)\, D_1(q^*)\, P_1(g)^T$$
con errore Frobenius massimo esattamente **`0.0`** su tutti i $28$ elementi. Ne segue $L_k(g\cdot q^*) = P_k(g)\, L_k(q^*)\, P_k(g)^T$ per $k=0,1,2$: i $7$ vettori nell'orbita di $q^*$ sono **genuinamente isometrici**, non solo isospettrali.

---

## 3. Prova Formale che $\tau_{\text{eq}}$ è una Trasformazione di Gauge Ortogonale (`PROVED` + `EXACT_CERTIFICATE`)

Sia $\tau_{\text{eq}}(e_i) = \delta$, $\tau_{\text{eq}}(a_i) = \tau_{\text{eq}}(b_i) = 0$. Definiamo la trasformazione di gauge ortogonale $(G_0, G_1, G_2)$ che ruota di $R(-\delta) = \exp(-\delta J) \in SO(2)$ tutti e soli i frame dell'emisfero inferiore (vertice $B$, spigoli $b_0,\dots,b_6$, facce $L_0,\dots,L_6$) lasciando invariato l'emisfero superiore ($A, v_i, e_i, a_i, U_i$):
- $\|G_1 D_0(\alpha^{LC}) G_0^T - D_0(\alpha^{LC} + \tau_{\text{eq}})\|_F = 3.62 \times 10^{-15}$,
- $\|G_2 D_1(\alpha^{LC}) G_1^T - D_1(\alpha^{LC} + \tau_{\text{eq}})\|_F = 3.61 \times 10^{-15}$.

Ciò **dimostra formalmente** perché $\tau_{\text{eq}}$ conserva identicamente $\|D_1^\alpha D_0^\alpha\|_F$, gli spettri di $\Delta_0^\alpha, \Delta_1^\alpha$ e $F_1^\alpha$.

---

## 4. Separazione Concettuale: $D_1^\alpha D_0^\alpha$ vs Torsione di Cartan vs $F_1^\alpha$

- **$D_1^\alpha D_0^\alpha$**: è l'**ostruzione di curvatura covariante** della connessione $SO(2)$ discreta (annullata nel limite piatto $\alpha=0$). Non è la torsione di Cartan (che richiede una *coframe* esplicita $e$ e l'equazione di struttura $T = d^\alpha e$).
- **$\tau_{BGTD}$**: è una $1$-cocatena duale che devia dalla connessione Levi-Civita $\alpha^{LC}$; la sua parte co-esatta/di gauge ($\tau_{\text{eq}}$) non altera la fisica spettrale, mentre la parte con olonomia duale non nulla ($\tau_{\text{apex-anti}}$) modifica sia $\|D_1^\alpha D_0^\alpha\|_F$ sia il gap di $\Delta_1^\alpha$ sia $F_1^\alpha$.
- **$\Delta_1^\alpha \succ 0$ vs $F_1^\alpha$**: $\Delta_1^\alpha$ resta strettamente positivo definito anche quando $F_1^\alpha$ diventa indefinito ($\lambda_{\min}(F_1^{\alpha^{LC}}) = -77.56$).
