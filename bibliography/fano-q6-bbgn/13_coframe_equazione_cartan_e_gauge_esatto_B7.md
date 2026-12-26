# Coframe Discreta, Equazione di Struttura di Cartan $T^\alpha = d^\alpha \theta$ e Prova Algebrica di Gauge su $B_7$

**Script riproducibile:** `scripts/audits/b7_cartan_coframe_and_exact_gauge.py`  
**Output certificato:** `audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json`

---

## 1. Prova Algebrica Esatta della Coniugazione Gauge Equatoriale (`EXACT_CERTIFICATE`)

Per trasformare il residuo numerico ($3.6\times 10^{-15}$) in una prova algebrica esatta senza arrotondamenti floating-point, utilizziamo la parametrizzazione razionale di Weierstrass $c = \frac{1-t^2}{1+t^2}, s = \frac{2t}{1+t^2} \in \mathbb{Q}$ ($c^2 + s^2 = 1$ esattamente su $\mathbb{Q}$) su tutte le $21$ matrici $R(\alpha_e) \in SO(2;\mathbb{Q})$ ($t_k = \frac{k+1}{10}$) e su $R(\delta)$ ($t = \frac{1}{5} \implies \cos\delta = \frac{12}{13}, \sin\delta = \frac{5}{13}$).

Con la trasformazione ortogonale a blocchi $(G_0, G_1, G_2)$ che applica $R(-\delta)$ ai soli frame dell'emisfero inferiore ($B$, $b_0,\dots,b_6$, $L_0,\dots,L_6$) e $I_2$ all'emisfero superiore:
- su $e_i$: $R(-\delta)\bigl(-3 R(-\alpha_i)\bigr) I_2 = -3 R(-(\alpha_i + \delta))$;
- su $b_i$: $R(-\delta) R(-\alpha_{14+i}) R(+\delta) = R(-\alpha_{14+i})$ perché $SO(2)$ è abeliano.

Verificato esattamente su $\mathbb{Q}$ (`exact_rational_verification: True`, errore zero).

---

## 2. Coframe Discreta $\theta$ ed Equazione di Struttura di Cartan $T^\alpha = d^\alpha \theta$

Su $B_7$ immersa in $\mathbb{R}^3$, ciascuna faccia triangolare $t$ possiede un frame ortonormale tangente $(e_x^t, e_y^t)$. Per ogni spigolo orientato $e = [u, v]$, la **coframe discreta** $\theta \in C^1(B_7; \mathbb{R}^2)$ è la proiezione del vettore di spostamento $p_v - p_u$ nel frame della faccia di riferimento `left(e)`:
$$\theta_e = \begin{pmatrix} (p_v - p_u)\cdot e_x^{\text{left}(e)} \\ (p_v - p_u)\cdot e_y^{\text{left}(e)} \end{pmatrix} \in \mathbb{R}^2.$$
La **prima equazione di struttura di Cartan** su ciascuna delle $14$ facce triangolari $t$ è:
$$T^\alpha_t = (d^\alpha \theta)_t = \sum_{e \prec t} [t : e]\, P_{e \to t}^\alpha \, \theta_e \in \mathbb{R}^2,$$
dove $P_{e\to t}^\alpha = I_2$ se $t = \text{left}(e)$ e $P_{e\to t}^\alpha = R(-\alpha_e)$ se $t = \text{right}(e)$.

| Connessione $\alpha$ | $\|T^\alpha\|_F$ | Media facce $U_i$ | Media facce $L_i$ | Significato geometrico |
|---|---:|---:|---:|---|
| **0. $\alpha = 0$** (piatta) | $3.246889$ | $0.867767$ | $0.867767$ | Frame 3D non allineati tra facce adiacenti |
| **1. $\alpha = \eta$** (*pure hinge*) | **$0.000000$** | **$0.000000$** | **$0.000000$** | **Torsione di Cartan primale esattamente nulla**: $\eta$ svolge isometricamente i triangoli nel piano |
| **2. $\alpha = \alpha^{LC} = \eta + \lambda$** (BGTD) | $0.670591$ | $0.179223$ | $0.179223$ | L'offset duale $\lambda$ ($\pm 7.266^\circ$ sui raggi) introduce una piccola torsione primale su $\theta$ |
| **3. $\alpha^{LC} + \tau_{\text{eq}}$** ($\theta$ non ruotata) | $1.018739$ | $0.179223$ | $0.340794$ | Se $\theta$ viene trasformata covariantemente ($G_1\theta$), $\|T\|_F$ resta invariante ($0.670591$) |
| **4. $\alpha^{LC} + \tau_{\text{apex-anti}}$** | **$1.475336$** | $0.174100$ | **$0.529749$** | La torsione antisimmetrica tra gli apici rompe la simmetria $U/L$ e raddoppia $\|T\|_F$ |

---

## 3. Sintesi delle Tre Quantità Distinte

$$D_1^\alpha D_0^\alpha \quad(\text{curvatura covariante}) \qquad\neq\qquad T^\alpha = d^\alpha \theta \quad(\text{torsione di Cartan}) \qquad\neq\qquad F_1^\alpha \quad(\text{residuo di Bochner–Forman}).$$

In particolare, la connessione di cerniera pura $\eta$ ha **$T^\eta = 0$** (torsione di Cartan primale nulla) pur avendo curvatura covariante $D_1^\eta D_0^\eta \neq 0$, a conferma definitiva che curvatura della connessione e torsione di Cartan sono oggetti matematici indipendenti.
