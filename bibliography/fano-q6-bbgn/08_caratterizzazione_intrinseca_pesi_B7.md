# Dossier sulla Caratterizzazione Intrinseca dei Pesi su $B_7$

**Script di verifica:** `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`  
**Dati canonici:** `audits/B7_CANONICAL_SHEAF_DATA.json`  
**Perimetro:** nessuna connessione BGTD né torsione BBGN su $Q_6$.

---

## 1. Domanda Centrale e Risposta Sintetica

*La scelta di pesi*
$$(q_0,\dots,q_6) = (1, 6, 11, 8, 11, 6, 1), \qquad q_A = q_B = 3$$
*è determinata intrinsecamente dalla geometria combinatoria di $B_7$ e dalla definizione di fascio?*

**Risposta: NO.** I pesi $q^*$ **non** sono determinati intrinsecamente dalla geometria o dalla coomologia di $B_7$, ma richiedono **dati aggiuntivi** (una scelta esterna di $q \in \mathbb{Q}_{>0}^9$ che rompe la simmetria ciclica dell'equatore).

---

## 2. Analisi delle Simmetrie, Positività, Invarianti e Controesempi

1. **Gruppo di automorfismi di $B_7$ ($D_7 \times C_2$, ordine $28$)**:
   - **Riflessione equatoriale** $v_i \mapsto v_{6-i}$ (fissa $v_3$): $q^*$ è **invariante** ($1=1, 6=6, 11=11$, $q_3=8$).
   - **Scambio degli apici** $A \leftrightarrow B$: $q^*$ è **invariante** ($q_A = q_B = 3$).
   - **Rotazione ciclica equatoriale** $C_7: v_i \mapsto v_{(i+1)\bmod 7}$: $q^*$ **NON è invariante** ($1 \neq 6 \neq 11 \neq 8$). Pertanto $q^*$ **rompe esplicitamente** la simmetria $C_7$ del complesso $B_7$.

2. **Controesempio di equivalenza di gauge (debolezza della caratterizzazione coomologica)**:
   - Poiché per **qualsiasi** $q \in \mathbb{Q}_{>0}^9$ le matrici diagonali $(S_0, S_1, S_2)$ realizzano un isomorfismo di complessi di cocatene con il fascio costante su $B_7 \cong S^2$, **ogni** scelta positiva (es. il fascio uniforme $q \equiv 1$ oppure il vettore asimmetrico $(2,5; 1,2,3,4,5,6,7)$) soddisfa $D_1 D_0 = 0$, $\operatorname{rank}(D_0)=8$, $\operatorname{rank}(D_1)=13$ e $\dim H^\bullet_{\mathcal{F}} = (1,0,1)$.
   - Quindi né la condizione di fascio né la coomologia $(1,0,1)$ determinano $q^*$.

3. **Non-unicità anche rispetto alla positività e alla curvatura candidata**:
   - Ogni riscalamento $q \mapsto c\,q$ ($c > 0$) preserva tutte le proprietà di fascio, scala $L_k \mapsto c^2 L_k$ e lascia invariato il segno di qualsiasi espressione quadratica omogenea nei pesi.
   - Inoltre, perturbando $q_3 = 8 \mapsto 9$ si ottiene un altro vettore con la medesima simmetria $C_2 \times C_2$ e le stesse proprietà coomologiche.

4. **Verifica delle celle parallele e riproduzione esatta di Forman (`EXACT_CERTIFICATE` — correzione della formula abbreviata)**:
   - Su $B_7$ ricostruito da zero, gli spigoli che condividono esattamente un vertice con $e=[u,v]$ senza appartenere a una faccia triangolare comune sono: **2** per ogni spigolo equatoriale $e_i$ (`e_{i-1}, e_{i+1}`) e **5** per ogni raggio $a_i, b_i$.
   - Derivando la curvatura direttamente dal Laplaciano di Hodge $L_1 = D_0 D_0^T + D_1^T D_1$ tramite il residuo diagonale di Bochner–Forman $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}|(L_1)_{e,e'}|$ (`09_audit_metriche_curvatura_simmetrie_B7.md`), gli spigoli trasversali si cancellano identicamente e i paralleli contribuiscono con il prodotto $q_a q_b$ degli **estremi non condivisi** (non $q_x q_y$ della vecchia formula abbreviata, che produceva valori errati `-12, -64`). Con la formula esatta da $L_1$ si ottengono tutti i $21$ valori positivi dell'Esempio 5.3: `[38, 116, 34, 34, 116, 38, 8]` sugli spigoli equatoriali e `[2, 2, 12, 194, 12, 2, 2]` sui raggi.

---

## 3. Tabella Epistemica dei Risultati su $B_7$

| Affermazione | Stato Epistemico | Evidenza / Riferimento |
|---|---|---|
| Realizzazione affine razionale di $B_7$ ($V=9, E=21, F=14, \chi=2$, ordine ciclico, 14 facce di supporto stretto) | `EXACT_CERTIFICATE` | `b7_intrinsic_sheaf_exact_verify.py` su $\mathbb{Q}$ |
| Compatibilità di fascio sulle $42$ incidenze vertice–faccia e $D_1 D_0 = 0$ | `PROVED` + `EXACT_CERTIFICATE` | `b7_intrinsic_sheaf_exact_verify.py` |
| Equivalenza di gauge diagonale con $(\partial_0, \partial_1)$ e Betti $(1,0,1)$ per ogni $q \in \mathbb{Q}_{>0}^9$ | `PROVED` + `EXACT_CERTIFICATE` | Dimostrazione diagonale $(S_0, S_1, S_2)$ + RREF su $\mathbb{Q}$ |
| Invarianza di $q^*$ sotto riflessione $v_i \mapsto v_{6-i}$ e scambio $A \leftrightarrow B$; **rottura** della simmetria $C_7$ ($|\mathrm{Stab}(q^*)|=4$ su $|\mathrm{Aut}(B_7)|=28$) | `PROVED` + `EXACT_CERTIFICATE` | `b7_gauge_curvature_symmetry_audit.py` |
| Non-intrinsecità topologica di $q^*$: $q^*$ richiede una scelta metrica esterna rispetto alla sola coomologia $(1,0,1)$ | `PROVED` | Controesempi $q \equiv 1$, $q_{\text{asym}}$, riscalamenti $c\,q^*$ |
| Tracce razionali $\operatorname{Tr}(L_0)=1646, \operatorname{Tr}(L_1)=3292, \operatorname{Tr}(L_2)=1646$ e spettri numerici di $L_0, L_1, L_2$ | `EXACT_CERTIFICATE` (tracce) / `NUMERIC` (autovalori) | `B7_CANONICAL_SHEAF_DATA.json` |
| Riproduzione esatta di tutti i $21$ valori di curvatura dell'Esempio 5.3 via $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}\|(L_1)_{e,e'}\|$ | `EXACT_CERTIFICATE` | `b7_gauge_curvature_symmetry_audit.py` (`09_audit_metriche_curvatura_simmetrie_B7.md`) |
