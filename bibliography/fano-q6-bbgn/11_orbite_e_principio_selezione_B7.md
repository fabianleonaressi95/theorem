# Classificazione delle Orbite sotto $\mathrm{Aut}(B_7)$ e Principio di Selezione di $q^*$

**Script:** `scripts/audits/b7_orbits_and_selection_principle.py`  
**Output certificato:** `audits/B7_ORBITS_AND_SELECTION_AUDIT.json`  
**Perimetro:** fascio scalare su $B_7$ (nessuna connessione BGTD, nessuna torsione BBGN).

---

## 1. Orbite sotto $\mathrm{Aut}(B_7) \cong D_7 \times C_2$ vs Equivalenza di Gauge

Ogni vettore di pesi positivi $q \in \mathbb{R}_{>0}^9$ appartiene alla stessa classe di **equivalenza di gauge** (medesimi Betti $(1,0,1)$), ma solo i vettori nella medesima **orbita sotto $\mathrm{Aut}(B_7)$** sono **metricamente isometrici** (medesimo spettro di $L_0, L_1, L_2$, medesima traccia $\operatorname{Tr}(L_0)=1646$ e medesimo multinsieme di curvature di Forman $F_1$).
- Poiché $|\mathrm{Aut}(B_7)| = 28$ e $|\mathrm{Stab}(q^*)| = 4$, l'orbita metrica di $q^*$ ha cardinalità **$[28 : 4] = 7$** (corrispondente ai $7$ scorrimenti ciclici dell'equatore di $(1,6,11,8,11,6,1; 3,3)$).

---

## 2. Teorema di Impossibilità per Pesi $C_7$-Invarianti (`PROVED` + `EXACT_CERTIFICATE`)

**Teorema.** *Nessun vettore di pesi $C_7$-invariante $(1,\dots,1; r, r)$ ($r > 0$) può avere curvatura di Forman–Bochner $F_1(e) \ge 0$ su tutti i $21$ spigoli di $B_7$.*

*Dimostrazione esatta:* per simmetria $C_7$ e $A \leftrightarrow B$, su un raggio $a_i = [A, v_i]$ si ha $(L_1)_{a_i, a_i} = r^2 + 1 + 1 + 1 = r^2 + 3$, mentre i $5$ vicini paralleli ($4$ raggi dall'apice $A$ con estremi non condivisi di peso $1$ e il raggio opposto $b_i$ con estremi non condivisi $A, B$ di peso $r$) contribuiscono esattamente $4\cdot (1\cdot 1) + 1\cdot r^2 = 4 + r^2$. Pertanto:
$$F_1(a_i) = (r^2 + 3) - (4 + r^2) = -1 < 0 \qquad (\forall r > 0),$$
mentre sugli spigoli equatoriali $F_1(e_i) = 2 r^2 > 0$. Verificato esattamente su $\mathbb{Q}$ per $r \in \{1,2,3,5,10\}$. $\square$

**Conseguenza:** imporre $F_1(e) > 0$ su tutti i $21$ spigoli **costringe a rompere la simmetria ciclica $C_7$**!

---

## 3. Selezione di $q^*$ nella Famiglia $C_2 \times C_2$-Invariante (`EXACT_CERTIFICATE`)

Ricerca esaustiva sulla griglia intera $C_2 \times C_2$-simmetrica $(1, b, c, d, c, b, 1; r, r)$ con $b \in [1,9]$, $c \in [1,12]$, $d \in [1,11]$, $r \in [1,5]$ ($5{,}940$ vettori):

- **Solo $3$ vettori** soddisfano $F_1(e) > 0$ su tutti i $21$ spigoli:
  1. **`(1, 6, 11, 8, 11, 6, 1; 3, 3)`** ($\sum q = 50$, $\min F_1 = 2$, $\max F_1 = 194$, $\operatorname{Tr}(L_0)=1646$) — **unico minimo per somma dei pesi $\sum q$**!
  2. `(1, 6, 11, 8, 11, 6, 1; 4, 4)` ($\sum q = 52$, $\min F_1 = 2$, $\max F_1 = 194$)
  3. `(1, 6, 11, 8, 11, 6, 1; 5, 5)` ($\sum q = 54$, $\min F_1 = 2$, $\max F_1 = 194$)
- **Controesempi adiacenti che falliscono ($F_1 \le 0$):**
  - `q_alt_v3_9` (`d = 9`): $\min F_1 = -4$;
  - `(1, 5, 9, 7, 9, 5, 1; 3, 3)`: $\min F_1 = -3$;
  - `(1, 4, 7, 5, 7, 4, 1; 2, 2)`: $\min F_1 = -5$.

**Conclusione:** sebbene $q^*$ non sia determinato dalla topologia (Betti $(1,0,1)$), la richiesta di **stretta positività di Forman $F_1 > 0$ ovunque + simmetria residua $C_2 \times C_2$ + minimalità della norma $\ell_1$ dei pesi interi** seleziona **univocamente $q^*$** (a meno della sua orbita di ordine $7$ sotto $\mathrm{Aut}(B_7)$) sulla griglia esaminata.
