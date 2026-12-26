# Audit Quadratico della Torsione su $Q_6$, Tensore $G_T(z)$ e Operatore $K_T$ su $\Lambda^*(\mathbb{R}^6)$

**Script riproducibile:** `scripts/audits/q6_quadratic_torsion_and_kt_audit.py`  
**Output certificato:** `audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json`  
**Perimetro:** modello piatto teleparallelo $T = db$ su $Q_6$ (nessuna connessione curva introdotta su $Q_6$).

---

## 1. Audit Esatto del Ciclo $z = c_{012} - c_{345}$ e di $T = db$ (`EXACT_CERTIFICATE`)

- **Ciclo $z$:** $\partial_2 z = 0$ identicamente su $\mathbb{Z}^{192}$, $S z = -z$, supporto su $12$ facce quadrate disgiunte ($6$ in $[0;0,1,2]$, $6$ in $[0;3,4,5]$).
- **Disgiunzione antipodale:** $\operatorname{supp}(z) \cap C(\operatorname{supp}(z)) = \emptyset$ sotto $C(v) = v + \mathbf{1}$.
- **Torsione $T = db$:** $96$ facce attive ($48$ coppie antipodali), $\langle T, z \rangle = 0$ per Stokes discreto ($\partial_2 z = 0$).

---

## 2. Osservabili Quadratici $\mathcal{E}_T(z)$, $G_T(z)$, $M_T(z)$ (`EXACT_CERTIFICATE`)

| Osservabile su $Q_6$ ($\tau = 1$) | Valore / Spettro | Invarianza $O(6)$ | Comportamento sotto $S$ | Stato |
|---|---|---|---|---|
| **$\mathcal{E}_T(z) = \sum_{f\in\operatorname{supp}(z)}\|T_f\|^2$** | **$12$** ($\mathcal{E}_T(Q_6) = 96$) | **Sì** (errore $0$) | Invariante ($+12$) | `EXACT_CERTIFICATE` |
| **$G_T(z) = \sum_{f\in\operatorname{supp}(z)} T_f T_f^T$** | $\mathrm{Tr}=12$, autovalori $[2,2,2,2,2,2]$ ($2 I_6$) | **Covariante** ($Q G_T Q^T$) | **Pari** ($S G_T S^T = +G_T$) | `EXACT_CERTIFICATE` |
| **$M_T(z) = \sum_{f\in\operatorname{supp}(z)} z_f T_f T_f^T$** | **$0$** (tutti gli autovalori $= 0$) | Covariante | **Dispari** ($S M_T S^T = -M_T$) | `EXACT_CERTIFICATE` (risultato negativo) |

**Risultato strutturale:** non solo l'accoppiamento lineare $\langle T, z \rangle$ si annulla, ma anche la contrazione tensoriale *con segno* $M_T(z)$ si cancella identicamente perché le facce opposte di $c_{012}$ e $c_{345}$ hanno segni $z_f = \pm 1$ opposti e medesimo proiettore $T_f T_f^T$. L'osservabile non banale è invece l'**energia quadratica senza segno** $\mathcal{E}_T(z) = 12\,\tau^2 > 0$ (e $G_T(z) = 2\tau^2 I_6$).

**Avvertenza epistemica (`PROVED`):** $\mathcal{E}_T(z)$ dipende dal rappresentante cellulare $z$ e dalla metrica euclidea su $\mathbb{R}^6$; **non** è un invariante della sola classe di omologia $[z] \in H_2(Q_6)$.

---

## 3. Operatore Esterno $K_T = \varepsilon(H_\tau) + \varepsilon(H_\tau)^*$ su $\Lambda^*(\mathbb{R}^6)$ (`EXACT_CERTIFICATE`)

Costruito direttamente sull'algebra esterna reale $\Lambda^*(\mathbb{R}^6)$ ($\dim = 64$) per $H_\tau = e_{012} - e_{345}$:
- **Simmetria:** $K_T^T = K_T$; **anticommutazione esatta:** $\|S_{\Lambda} K_T S_{\Lambda}^T + K_T\|_F = 0.0$.
- **Rango e traccia quadratica:** $\operatorname{rank}(K_T) = \mathbf{28}$, $\operatorname{Tr}(K_T^2) = \mathbf{32}$.
- **Spettro:** $\{-\sqrt{2}\ (\text{m.}2),\ -1\ (\text{m.}12),\ 0\ (\text{m.}36),\ +1\ (\text{m.}12),\ +\sqrt{2}\ (\text{m.}2)\}$.

---

## 4. Confronto con l'Energia Quadratica di Cartan su $B_7$ (`NUMERIC`)

| Modello su $B_7$ | $\mathcal{E}_{T^\alpha}(B_7) = \sum_{t\in F} \|T^\alpha_t\|^2$ | Note |
|---|---:|---|
| Cerniera pura $\eta$ | **$0.000000$** | Torsione primale identicamente nulla |
| BGTD Levi-Civita $\alpha^{LC}$ | $0.449693$ | Indotta dall'offset duale $\lambda$; simmetrica $U/L$ |
| BGTD + $\tau_{\text{apex-anti}}$ | $2.176617$ | Rompe la simmetria $U/L$; invariante sotto gauge $O(2)$ |

**Catena matematica raggiunta:**
$$B_7 \xrightarrow{\text{Cartan } T^\alpha} Q_6 \xrightarrow{T = db,\ \langle T,z\rangle=0} \mathcal{E}_T(z)=12\tau^2\ \&\ K_T\ (\operatorname{rk}=28,\ \operatorname{Tr}K_T^2=32).$$
