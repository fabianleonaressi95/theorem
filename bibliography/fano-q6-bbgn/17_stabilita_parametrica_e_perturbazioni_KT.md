# Dossier 17: Stabilità Parametrica, Classificazione delle Perturbazioni, Simmetrie $O(6)$ e Confronto Clifford per $K_T$

**Script riproducibile:** `scripts/audits/q6_kt_stability_perturbations_symmetry_audit.py`  
**Output certificato:** `audits/Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json`

---

## 1. Dipendenza da $\tau \in \mathbb{R}$ (`EXACT_CERTIFICATE`)

Per $H_\tau = \tau(e_{012} - e_{345})$, vale esattamente $K_\tau = \tau K_1$ e $K_\tau^2 = \tau^2 K_1^2$:
- Per **ogni $\tau \neq 0$** (verificato su $\tau \in \{-2, -1, 0.5, 1, 3\}$): $\operatorname{rank}(K_\tau) = \mathbf{28}$, $\dim\ker(K_\tau) = \mathbf{36}$, spettro $\{-\sqrt{2}|\tau|\,(2), -|\tau|\,(12), 0\,(36), +|\tau|\,(12), +\sqrt{2}|\tau|\,(2)\}$, polinomio minimo $K_\tau(K_\tau^2-\tau^2 I)(K_\tau^2-2\tau^2 I)=0$, $\|S_\Lambda K_\tau S_\Lambda^T + K_\tau\|_F = 0$.
- Caso degenere $\tau = 0$: $K_0 = 0$ ($\operatorname{rank} = 0$, $\dim\ker = 64$).

---

## 2. Classificazione delle Perturbazioni $H = H_\tau + \Delta H \in \Lambda^3(\mathbb{R}^6)$ (`EXACT_CERTIFICATE` / `NUMERIC`)

| Perturbazione $H$ | $\operatorname{rank}(K)$ | $\dim\ker(K)$ | $\|S_\Lambda K S_\Lambda^T + K\|_F$ | Err. pol. min. $(1,2)$ |
|---|---:|---:|---:|---:|
| Base $e_{012} - e_{345}$ | **28** | **36** | **`0.00`** | **`0.00`** |
| Tipo I asimmetrica $e_{012} - 2e_{345}$ | **28** | **36** | $5.66$ (rotta) | $67.9$ (rotto) |
| Tipo I simmetrica $e_{012} + e_{345}$ | **28** | **36** | $11.3$ (rotta) | **`0.00`** |
| Tipo I degenere $e_{012}$ (decomponibile) | **16** | **48** | $5.66$ (rotta) | **`0.00`** (su fattori) |
| Tipo II mista $e_{012} - e_{345} + 0.25\,e_{013}$ | **28** | **36** | $1.41$ (rotta) | $0.709$ (rotto) |
| Tipo II mista *exchange-odd* $e_{012} - e_{345} + 0.25(e_{013}-e_{034})$ | **28** | **36** | **`0.00`** | $1.04$ (rotto) |

**Teorema strutturale di rigidità (`PROVED` + `NUMERIC`):**
1. Poiché $H_\tau = e_{012} - e_{345}$ appartiene all'**orbita aperta generica** di $GL(6,\mathbb{R})$ su $\Lambda^3(\mathbb{R}^6)$ (somma di due 3-forme decomponibili disgiunte), **$\operatorname{rank}(K) = 28$ e $\dim\ker(K) = 36$ sono stabili sotto piccole perturbazioni generiche** (salvo degenerazioni verso l'orbita decomponibile $\operatorname{rank}=16$, o verso $0$).
2. Tuttavia, il **polinomio minimo a 5 autovalori** $K(K^2-I)(K^2-2I)=0$ e la **caratterizzazione bigraduata fissa** $\ker = \Lambda^{1,2}(V_L)\otimes\Lambda^{1,2}(V_R)$ **si rompono** appena si esce da $H = \pm(e_{012} \pm e_{345})$ o si aggiungono termini misti $(2,1)\oplus(1,2)$.
3. L'**anticommutazione** $S_\Lambda K S_\Lambda^T = -K$ sopravvive esattamente sse $\Delta H$ è *exchange-odd*.

---

## 3. Simmetrie in $O(6)$ che Preservano $H_\tau$ e Compatibilità Fano (`PROVED` + `NUMERIC`)

- **Sottogruppo che preserva separatamente $V_L, V_R$ e $H_\tau$:** $SO(3) \times SO(3)$ (verificato su matrici casuali con $\det A = \det B = +1$: $H_\tau \mapsto H_\tau$).
- **Con $\det A = \det B = -1$:** $M = \mathrm{diag}(A, B)$ manda $H_\tau \mapsto -H_\tau$; componendo con lo scambio $S$, **$S \circ \mathrm{diag}(A,B)$ preserva esattamente $H_\tau$**. Il gruppo di invarianza esatta di $H_\tau$ in $(O(3)\times O(3))\rtimes \mathbb{Z}_2$ è quindi $(SO(3)\times SO(3))\rtimes \mathbb{Z}_2$.
- **Compatibilità con $GL(3,2)$ / Fano (`PROVED`):** $GL(3,2)$ (ordine $168$) **non** ammette alcuna rappresentazione reale fedele tridimensionale (la più piccola rappresentazione reale fedele ha dimensione $6$, su $\mathbf{1}^\perp \subset \mathbb{R}^7$). Solo il suo sottogruppo $S_4$ (ordine $24$, stabilizzatore di un punto in $PG(2,2)$) si immerge in $O(3)$ (e $A_4 \subset SO(3)$ preserva $e_{012}$). Pertanto la simmetria $SO(3)\times SO(3)$ di $H_\tau$ su $\Lambda^*(\mathbb{R}^6)$ va tenuta **concettualmente distinta** dall'azione di $GL(3,2)\times GL(3,2)$ sui $1+7+7+49$ stati di $\mathbb{F}_2^6$.

---

## 4. Confronto con l'Operatore Locale $K(T^\alpha_t)$ su $B_7$ (`PROVED` + `NUMERIC`)

Su $\Lambda^*(\mathbb{R}^2)$ ($\dim=4$), per una $1$-forma $v = T^\alpha_t \in \mathbb{R}^2$, $K(v) = \varepsilon(v)+\varepsilon(v)^*$ soddisfa la **vera identità di Clifford** $K(v)^2 = \|v\|^2 I_4$ (errore `1.69e-18`), ha **rango pieno $4$** per ogni $v \neq 0$ (autovalori $\pm \|v\|$ ciascuno di molteplicità $2$) ed è **stabile sotto qualsiasi perturbazione** $v + \delta v \neq 0$. Al contrario, $K_T$ su $\Lambda^*(\mathbb{R}^6)$ è generato da una **$3$-forma**, quindi $K_T^2 \not\propto I_{64}$ (3 autovalori distinti $\{0,1,2\}$) e solo il rango $28$ è stabile nell'orbita aperta.
