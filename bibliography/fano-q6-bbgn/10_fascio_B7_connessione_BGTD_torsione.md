# Collegamento del Fascio $B_7$ alla Connessione BGTD: Spazio delle Sezioni e Calcolo della Torsione

**Script riproducibile:** `scripts/audits/b7_bgtd_sheaf_torsion_bridge.py`  
**Output certificato:** `audits/B7_BGTD_SHEAF_TORSION.json`  
**Perimetro:** fascio di rango $2$ su $B_7$ accoppiato alla connessione metrica discreta BGTD (`Braune et al. 2025`, `DOI:10.1145/3731197`); nessuna estensione su $Q_6$ in questa nota.

---

## 1. Definizione Formale dello Spazio delle Sezioni su $B_7$

Poiché il fascio scalare dell'Esempio 5.3 ha fibre $\mathcal{F}(\sigma) = \mathbb{R}$ (gruppo di struttura $O(1)$, componente connessa banale), una connessione $SO(2)$ agisce fedelmente sul fibrato associato:
$$\mathcal{E}(\sigma) = \mathcal{F}(\sigma) \otimes \mathbb{R}^2 \cong \mathbb{R}^2 \qquad (\forall \sigma \in B_7).$$
Gli spazi delle cocatene / sezioni discrete sono:
$$C^0(B_7; \mathcal{E}) \cong \mathbb{R}^{18}\ (9\times 2), \qquad C^1(B_7; \mathcal{E}) \cong \mathbb{R}^{42}\ (21\times 2), \qquad C^2(B_7; \mathcal{E}) \cong \mathbb{R}^{28}\ (14\times 2).$$
Fissata una 1-cocatena di connessione duale $\alpha \in C^1(B_7^*; \mathbb{R})$, i trasporti $R_e = \exp(\alpha_e J) \in SO(2)$ definiscono gli operatori di cobordo twistati $D_0^\alpha : C^0(\mathcal{E}) \to C^1(\mathcal{E})$ e $D_1^\alpha : C^1(\mathcal{E}) \to C^2(\mathcal{E})$, e i Laplaciani:
$$\Delta_0^\alpha = (D_0^\alpha)^T D_0^\alpha, \qquad \Delta_1^\alpha = D_0^\alpha (D_0^\alpha)^T + (D_1^\alpha)^T D_1^\alpha.$$
Lo spazio delle **sezioni globali parallele** (a energia covariante nulla) è $\ker D_0^\alpha = \ker \Delta_0^\alpha$.

---

## 2. Calcolo della Torsione BGTD su $B_7$ e Confronto tra i 4 Regimi

Scriviamo $\alpha = \alpha^{LC} + \tau_{BGTD}$, dove $\alpha^{LC}$ è la connessione di riferimento Levi-Civita BGTD sul duale baricentrico ($\sum_v K_v = 4\pi$). L'olonomia di torsione su ciascuna faccia duale (stella del vertice $w \in \{A, B, v_0,\dots,v_6\}$) è la somma orientata di $\tau_{BGTD}$ lungo il bordo duale di $w$.

| Regime su $B_7$ | Olonomia torsione $(A, B, v_i)$ | $\dim \ker \Delta_0^\alpha$ | $\dim \ker \Delta_1^\alpha$ | $\|D_1^\alpha D_0^\alpha\|_F$ | Spettro $\Delta_1^\alpha$ $[\lambda_{\min}, \lambda_{\max}]$ | $\lambda_{\min}(F_1^\alpha)$ (Bochner–Forman) |
|---|---|---:|---:|---:|---|---:|
| **0. Limite piatto** ($\alpha = 0$) | $(0,\ 0,\ 0)$ | **2** ($q^*\otimes\mathbb{R}^2$) | 0 | $0.0000$ | $[18.0000,\ 398.0000]$ | **$+2.0000$** (`EXACT_CERTIFICATE`) |
| **1. BGTD Levi-Civita** ($\alpha=\alpha^{LC},\ \tau=0$) | $(0,\ 0,\ 0)$ | **0** | 0 | $187.1618$ | $[16.7488,\ 434.4209]$ | **$-77.5572$** (`NUMERIC`) |
| **2. BGTD + $\tau_{\text{eq}}$** ($\tau(e_i)=0.25$) | $(0,\ 0,\ 0)$ (gauge puro) | **0** | 0 | $187.1618$ | $[16.7488,\ 434.4209]$ | **$-77.5572$** (`NUMERIC`) |
| **3. BGTD + $\tau_{\text{apex-anti}}$** ($\tau(a_i)=+0.25,\ \tau(b_i)=-0.25$) | $(+1.75,\ -1.75,\ -0.50)$ | **0** | 0 | **$275.3667$** | $[10.1656,\ 506.2361]$ | **$-161.1289$** (`NUMERIC`) |

---

## 3. Risultati Principali e Distinzioni Critiche

1. **Sezioni globali e curvatura (`PROVED` + `NUMERIC`)**: nel limite piatto ($\alpha=0$), $\dim\ker \Delta_0^0 = 2$ (due copie del nucleo $q^*$ dell'Esempio 5.3) e $F_1^0$ raddoppia esattamente i 21 valori positivi di Forman (`F1_traces(e) = [76, 232, 68, 68, 232, 76, 16]`). Introducendo la curvatura BGTD $\alpha^{LC}$, le olonomie non banali distruggono le sezioni globali parallele ($\dim\ker\Delta_0^{\alpha^{LC}} = 0$, $\lambda_{\min}(\Delta_0) = 10.5640$).
2. **Torsione equatoriale uniforme vs torsione antisimmetrica sui raggi (`EXACT` + `NUMERIC`)**: una torsione uniforme sugli spigoli equatoriali ($\tau(e_i)=0.25$) ha **olonomia nulla** su tutte le 9 stelle duali ed è spettro-equivalente a $\tau=0$ (puro cambio di gauge locale). Al contrario, la torsione antisimmetrica tra gli apici ($\tau(a_i)=+0.25, \tau(b_i)=-0.25$) produce torsione duale non nulla ($+1.75$ su $A$, $-1.75$ su $B$, $-0.50$ su $v_i$, somma $0$), aumenta $\|D_1^\alpha D_0^\alpha\|_F$ a $275.3667$ e abbassa il gap di $\Delta_1^\alpha$ da $16.7488$ a $10.1656$.
3. **Risultato negativo sulla positività di Forman (`NUMERIC`)**: mentre nel fascio scalare piatto dell'Esempio 5.3 il residuo di Bochner–Forman $F_1$ è strettamente positivo su tutti i 21 spigoli ($\lambda_{\min} = +2$), sotto connessione curva BGTD ($D_1^\alpha D_0^\alpha \neq 0$) i blocchi trasversali non si cancellano più esattamente e $F_1^\alpha$ diventa **indefinito** ($\lambda_{\min} = -77.56$ per $\tau=0$; $-161.13$ per $\tau_{\text{apex-anti}}$), pur restando $\Delta_1^\alpha \succ 0$.
