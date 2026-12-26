# Audit Autonomo su $B_7$: Classificazione delle Metriche, Curvatura sulle Celle Parallele e Simmetrie

**Script riproducibile:** `scripts/audits/b7_gauge_curvature_symmetry_audit.py`  
**Output certificato:** `audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json`  
**Perimetro:** esclusivamente fascio scalare su $B_7$ (nessuna connessione BGTD, nessuna torsione BBGN).

---

## 1. Classificazione delle Metriche: Invarianti di Gauge vs Quantità Dipendenti da $q$

Sotto il cambio di coordinate diagonale $(S_0, S_1, S_2)$ ($S_0 = \mathrm{diag}(q_v^{-1})$, $S_1 = \mathrm{diag}((q_u q_v)^{-1})$, $S_2 = \mathrm{diag}((q_u q_v q_w)^{-1})$) verificato su `q_star`, `q_unif` ($q\equiv 1$), `q_asym` ($(2,5;1,\dots,7)$) e `2*q_star`:

| Quantità | Stato | Valori certificati |
|---|---|---|
| Identità $D_1 D_0 = 0$ e $42/42$ quadrati commutativi | **Invariante di gauge** (`PROVED` + `EXACT_CERTIFICATE`) | `True` per ogni $q \in \mathbb{Q}_{>0}^9$ |
| Ranghi $(\operatorname{rk} D_0, \operatorname{rk} D_1)$ e Betti $(H^0, H^1, H^2)$ | **Invariante di gauge** (`PROVED` + `EXACT_CERTIFICATE`) | `(8, 13)` e `[1, 0, 1]` per tutte e 4 le scelte |
| Tracce $\operatorname{Tr}(L_0, L_1, L_2)$ nella metrica euclidea standard | **Dipendente da $q$** (`EXACT_CERTIFICATE`) | `q_star`: `(1646, 3292, 1646)`; `q_unif`: `(42, 84, 42)`; `q_asym`: `(763, 1526, 763)`; `2*q_star`: `(6584, 13168, 6584)` |
| Autovalori non nulli di $L_0, L_1, L_2$ (es. $\lambda_1(L_0)$) | **Dipendente da $q$** (`NUMERIC`) | `q_star`: `53.9249`; `q_unif`: `2.7530`; `q_asym`: `35.3175`; `2*q_star`: `215.6995` |
| Curvatura di Forman/sheaf-Ricci $F_1(e)$ | **Dipendente da $q$** (`EXACT_CERTIFICATE`) | Vedi Sezione 2 |

*(Nota: $F_1$ e gli spettri sono invarianti solo se si trasforma anche il prodotto interno sugli stalks tramite $M_k = S_k^T S_k$; nella metrica euclidea standard sugli stalks cambiano con $q$).*

---

## 2. Ricostruzione Esatta della Curvatura sulle Celle Parallele (Esempio 5.3 Riprodotto!)

Sia $L_1 = D_0 D_0^T + D_1^T D_1$ il Laplaciano di Hodge di grado $1$. Il residuo diagonale di **Bochner–Forman** su ciascuno dei $21$ spigoli è:
$$F_1(e) = (L_1)_{e,e} - \sum_{e' \neq e} |(L_1)_{e,e'}|.$$

**Verifica combinatoria per tipo di spigolo:**
1. Ogni spigolo $e = [u,v]$ ha termine diagonale $(L_1)_{e,e} = q_u^2 + q_v^2 + q_{z_1}^2 + q_{z_2}^2$ (dove $z_1, z_2$ sono i vertici opposti nelle due facce incidenti).
2. Per gli spigoli **trasversali** (che condividono sia un vertice sia una faccia triangolare con $e$), i contributi di $D_0 D_0^T$ e $D_1^T D_1$ hanno segno opposto e **si cancellano identicamente** in $(L_1)_{e,e'}$.
3. Sopravvivono **esattamente** gli spigoli **paralleli** $e' \parallel e$ (vertice comune $w$, nessuna faccia triangolare comune): se $e=[w,a]$ e $e'=[w,b]$, il blocco fuori diagonale è $(L_1)_{e,e'} = \pm q_a q_b$ (prodotto dei **due estremi non condivisi** $a, b$, **non** $q_w q_b$ come nella vecchia formula abbreviata!).

Con questa legge esatta derivata direttamente da $L_1$:
- **Spigoli equatoriali $e_0,\dots,e_6$** ($2$ vicini paralleli ciascuno):
  $$F_1(e_i) = [38,\ 116,\ 34,\ 34,\ 116,\ 38,\ 8].$$
- **Raggi superiori $a_0,\dots,a_6$** ($5$ vicini paralleli ciascuno):
  $$F_1(a_i) = [2,\ 2,\ 12,\ 194,\ 12,\ 2,\ 2].$$
- **Raggi inferiori $b_0,\dots,b_6$** ($5$ vicini paralleli ciascuno):
  $$F_1(b_i) = [2,\ 2,\ 12,\ 194,\ 12,\ 2,\ 2].$$

**Risultato (`EXACT_CERTIFICATE`):** tutti e $21$ i valori della tabella dell'Esempio 5.3 sono **riprodotti esattamente** da $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}|(L_1)_{e,e'}|$ (spiegando al contempo perché la vecchia formula abbreviata $-\sum q_x q_y$ falliva producendo `-12` e `-64`).

---

## 3. Audit Esaustivo delle Simmetrie ($|\mathrm{Aut}(B_7)| = 28$ vs $|\mathrm{Stab}(q^*)| = 4$)

Enumerando tutte le permutazioni dei vertici che preservano gli apici $\{A,B\}$ (grado $7$) e l'equatore $\{v_0,\dots,v_6\}$ (grado $4$) insieme ai $21$ spigoli e alle $14$ facce:
- **Ordine di $\mathrm{Aut}(B_7)$:** **$28$** ($D_7 \times C_2$).
- **Ordine di $\mathrm{Stab}_{\mathrm{Aut}(B_7)}(q^*)$:** **$4$** ($\mathbb{Z}_2 \times \mathbb{Z}_2$, indice $[28:4] = 7$), costituito esattamente dai $4$ elementi:
  1. $(A, B;\ v_0, v_1, v_2, v_3, v_4, v_5, v_6)$ (identità);
  2. $(A, B;\ v_6, v_5, v_4, v_3, v_2, v_1, v_0)$ (riflessione equatoriale);
  3. $(B, A;\ v_0, v_1, v_2, v_3, v_4, v_5, v_6)$ (scambio apici);
  4. $(B, A;\ v_6, v_5, v_4, v_3, v_2, v_1, v_0)$ (composizione).

Questo certifica in modo esaustivo che $q^*$ non è determinato da $\mathrm{Aut}(B_7)$: fissa solo un sottogruppo di ordine $4$ su $28$.
