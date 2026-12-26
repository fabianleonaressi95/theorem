# Decomposizione Graduata, Algebra di Clifford e Struttura Fano dell'Operatore $K_T$

**Script riproducibile:** `scripts/audits/q6_kt_graded_clifford_fano_audit.py`  
**Output certificato:** `audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json`  
**Perimetro:** audit algebrico-spettrale di $K_T = \varepsilon(H_\tau) + \varepsilon(H_\tau)^*$ su $\Lambda^*(\mathbb{R}^6)$ ($H_\tau = e_{012} - e_{345}$) e analogo su $B_7$, senza introdurre connessioni curve su $Q_6$.

---

## 1. Decomposizione per Grado $\Lambda^*(\mathbb{R}^6) = \bigoplus_{k=0}^6 \Lambda^k(\mathbb{R}^6)$ (`EXACT_CERTIFICATE`)

Poiché $H_\tau$ ha grado $3$, $K_T$ accoppia gradi distanti $\pm 3$ e si decompone in **tre settori invarianti ortogonali** ($22 + 21 + 21 = 64$):

| Settore graduato | $\dim$ | $\operatorname{rank}(K_T)$ | $\dim\ker(K_T)$ | Spettro esatto |
|---|---:|---:|---:|---|
| **$\Lambda^0 \oplus \Lambda^3 \oplus \Lambda^6$** | $22$ | **$4$** | $18$ | $\{-\sqrt{2}\ (\text{m.}2),\ 0\ (\text{m.}18),\ +\sqrt{2}\ (\text{m.}2)\}$ |
| **$\Lambda^1 \oplus \Lambda^4$** | $21$ | **$12$** | $9$ | $\{-1\ (\text{m.}6),\ 0\ (\text{m.}9),\ +1\ (\text{m.}6)\}$ |
| **$\Lambda^2 \oplus \Lambda^5$** | $21$ | **$12$** | $9$ | $\{-1\ (\text{m.}6),\ 0\ (\text{m.}9),\ +1\ (\text{m.}6)\}$ |
| **Totale $\Lambda^*(\mathbb{R}^6)$** | **$64$** | **$28$** | **$36$** | $\{-\sqrt{2}\ (2),\ -1\ (12),\ 0\ (36),\ +1\ (12),\ +\sqrt{2}\ (2)\}$ |

Per dualità di Hodge $*$ su $\mathbb{R}^6$, i settori $\Lambda^1 \oplus \Lambda^4$ e $\Lambda^2 \oplus \Lambda^5$ sono esattamente isospettrali.

---

## 2. Identità Algebrica di $K_T^2$ e Polinomio Minimo (`PROVED` + `EXACT_CERTIFICATE`)

Poiché $\deg(H_\tau) = 3$ è dispari, $H_\tau \wedge H_\tau = -(e_{012}\wedge e_{345} + e_{345}\wedge e_{012}) = 0$, quindi:
$$\varepsilon(H_\tau)^2 = 0 \quad (\text{norma Frobenius } = 0.0).$$
Ne segue che $K_T^2$ ha la forma di un **Laplaciano di Hodge algebrico**:
$$K_T^2 = \varepsilon(H_\tau)\varepsilon(H_\tau)^* + \varepsilon(H_\tau)^*\varepsilon(H_\tau),$$
con $K_T^2(\mathbf{1}) = \|H_\tau\|^2 \mathbf{1} = 2\,\mathbf{1}$ su $\Lambda^0$ e $K_T^2(e_{012345}) = 2\,e_{012345}$ su $\Lambda^6$. Il polinomio minimo certificato (errore `0.0`) è:
$$K_T (K_T^2 - I)(K_T^2 - 2I) = K_T^5 - 3 K_T^3 + 2 K_T = 0.$$

---

## 3. Teorema del Nucleo Bigraduato rispetto a $V_L \oplus V_R$ (`PROVED` + `EXACT_CERTIFICATE`)

Sotto la fattorizzazione $\Lambda^*(\mathbb{R}^6) \cong \Lambda^*(V_L) \otimes \Lambda^*(V_R)$ ($8 \times 8 = 64$), con bigrado $(p, q)$ ($0 \le p, q \le 3$):
- Il nucleo esatto è:
  $$\ker(K_T) = \bigl(\Lambda^1(V_L) \oplus \Lambda^2(V_L)\bigr) \otimes \bigl(\Lambda^1(V_R) \oplus \Lambda^2(V_R)\bigr), \qquad \dim = 6 \times 6 = \mathbf{36}.$$
- Il complemento attivo invertibile ($\operatorname{rank} = \mathbf{28}$) è costituito esattamente dai sottospazi con **$p \in \{0,3\}$ oppure $q \in \{0,3\}$** ($64 - 36 = 28$).

**Avvertenza critica:** $\operatorname{rank}(K_T) = 28$ e $\dim\ker(K_T) = 36$ sono proprietà **algebriche** della forma $H_\tau = e_{012} - e_{345}$ su $\Lambda^*(V_L)\otimes\Lambda^*(V_R)$ (comuni a ogni $a\,e_{012} + b\,e_{345}$ con $a,b\neq 0$), **non** un'invariante di coomologia topologica di $Q_6$.

---

## 4. Analogo su $B_7$ (`NUMERIC`)

Per ciascuna faccia $t$ di $B_7$, la torsione di Cartan $T^\alpha_t \in \mathbb{R}^2$ induce su $\Lambda^*(\mathbb{R}^2)$ ($\dim=4$) l'operatore $K(T^\alpha_t) = \varepsilon(T^\alpha_t) + \varepsilon(T^\alpha_t)^*$, che soddisfa la relazione di Clifford $K(T^\alpha_t)^2 = \|T^\alpha_t\|^2 I_4$ (con norma media per faccia $\|T^{\alpha^{LC}}_t\| \simeq 0.1792$ nel caso BGTD Levi-Civita, contro $0$ nel caso di cerniera pura $\eta$).
