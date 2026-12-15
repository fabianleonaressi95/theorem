# Q6 dinamico — stato esteso (q_t, Δq_t)

Script: `scripts/audit_q6_dynamic_transition.py` →
`audits/Q6_DYNAMIC_TRANSITION.json`.
Audit indipendente dalla #1395 (posizionamento soglie):
**nulla cambia** — stessi edge certificati, stesso
pinhole, stessa dinamica B0–B4, stesso alfabeto a 64
stati.

## La costruzione

La mappa zona→T certificata (nota 28) identifica l'indice
di zona z∈{0..7} con un vettore F₂³ (band_hi, band_lo,
v_sign). La variazione per occhio è allora la differenza
canonica in F₂³:

```
d_e(t) = z_e(t) XOR z_e(t+1)   ∈ {0..7}
```

d_e = 0 ⇔ zona invariata. La coppia (dL,dR) vive nello
**stesso** alfabeto T×T e eredita la **stessa**
dezione settoriale 1+7+7+49:

| Settore di d | Significato |
|--------------|-------------|
| 1 | (0,0): entrambi gli occhi fermi — persistenza |
| 7_L / 7_R | un solo occhio cambia etichetta F₂³ |
| 49 | entrambi cambiano: i modi misti 7×7 |

**Biiezione**: z[t+1] = z[t] XOR d[t], quindi
(q_t, d_t) ↔ (q_t, q_{t+1}): lo stato esteso *è* una
coppia ordinata di configurazioni consecutive. Questo
**consente** di costruire il predittore del secondo
ordine P(q_{t+2} | q_t, q_{t+1}); **non dimostra** che il
processo sia Markoviano di secondo ordine — l'ordine di
Markov andrebbe verificato confrontando distribuzioni
condizionate su storie di lunghezza diversa (non fatto
qui, resta OPEN).

**Partizione ≠ ANOVA**: la classificazione degli eventi
(dL,dR) in {1, 7_L, 7_R, 49} è una partizione esatta dei
64 eventi, **non** la decomposizione ortogonale
R⁶⁴ = V₀⊕V_L⊕V_R⊕V_M che richiede i proiettori
J⊗J, Q⊗J, J⊗Q, Q⊗Q. «7_L/7_R vuoti» dice che nessun
*evento osservato* cade in quelle classi; non afferma che
le componenti ANOVA V_L, V_R siano nulle — la proiezione
dei dati è demandata al follow-up (#1398).

## I cinque test

### T1 — Copertura

| Traj | q distinti | d distinti | (q,d) estesi | transizioni q→q' |
|------|-----------|-----------|-------------|------------------|
| A  | 5 | 4 | 9  | 5 |
| B  | 7 | 6 | 12 | 7 |
| Am | 4 | 3 | 6  | 4 |
| Bm | 6 | 5 | 9  | 6 |

L'estensione moltiplica gli stati osservati (~2×) ma restano
un'esigua minoranza del supporto possibile.

### T2 — Decomposizione dei settori di d

Su A: settore `1` (persistenza) = **99.67%** degli step;
`49` = 0.33%; **7_L e 7_R = 0 esatto** — non è mai stato
osservato un cambiamento di zona di un solo occhio.
H(settore)=0.032 bit, H(d|settore)=0.005 bit: il
contenuto informativo della dinamica discreta è
concentrato quasi interamente nel *se* cambia, non nel
*come*.

### T3 — Accoppiamento nel 49

Eventi M49 per traiettoria: A=5, B=3, Am=3, Bm=1.
Con n≤5, MI(dL;dR|M49) = 0.92–1.52 bit è **formalmente
positiva ma statisticamente priva di significato** —
non si può distinguere accoppiamento reale da rumore di
campionamento. La tabella settore→settore mostra che da
M49 si torna sempre a M1 (persistenza): i cambi sono
isolati, mai a raffica.

### T4 — Predizione (12 coppie leave-one-out)

| Predittore | acc globale (media) | acc sui cambiamenti (media) |
|------------|--------------------|------------------------------|
| persistenza | 0.997 | 0.000 (per definizione) |
| Maggioritario | 0.573 | 0.248 |
| Markov P(q'\|q) | 0.837 | 0.365 |
| **Esteso P(q''\|q,q')** | 0.837 | 0.337 |

- L'estensione **non migliora**: P2≈P1 (0.8369 vs
  0.8369; sui cambi 0.337 vs 0.365, leggermente peggio).
- 16% dei campioni test cadono in stati estesi (q,d)
  mai visti in training → backoff su P1; l'accuracy
  "coperta grezza" è 0.999 ma si applica al 84% circa.
- Entrambi Markov ed esteso superano il maggioritario
  sui cambiamenti (0.34–0.37 vs 0.25), ma su 3–7 cambi
  coperti per coppia la statistica resta esigua.

### T5 — Generalizzazione

Le 12 coppie (incluse le specchiate) sono in
`T4_prediction.pairs`: nessuna differenza sistematica
fra A→B e B→A o fra originali e specchiate — il
fallimento è uniforme, non un artefatto di direzione.

## La quantità centrale

La formula richiesta I(Δq'; M49 | M1, M_L, M_R)
**degenera**: i quattro settori *partizionano*
l'alfabeto delle variazioni, quindi note tre settori il
quarto è determinato. È segnalato esplicitamente nel
JSON. La batteria non degenere (pooled, 6496 transizioni):

| Quantità | bit |
|----------|-----|
| I(d'; d) | 0.010 |
| I(d'; q') | 0.028 |
| I(d'; settore di d) | 0.008 |
| I(d'; settore di q) | 0.008 |
| **I(d'; (q,d) esteso)** | **0.029** |
| I(d'; 1[M49]) | 0.005 |

Il guadagno del dato aggiuntivo d_t — la storia della
transizione precedente — è **~0.001 bit**: lo stato
esteso aggiunge praticamente nulla oltre allo stato
corrente. I 49 modi misti non mostrano evidenza di
informazione predittiva aggiuntiva *nelle traiettorie
testate*.

## Conclusione onesta

1. **La codifica dinamica è ben definita e canonica**:
   (q_t,Δq_t) con Δ in F₂³ non richiede coefficienti e
   preserva la dezione 1+7+7+49.
2. **Ma l'esperimento conferma il quadro precedente**:
   la dinamica discreta osservata è ~99.7% persistenza;
   i rari eventi di cambiamento (0.2–0.4%) sono tutti
   nel settore 49 *come partizione degli eventi* — nessun
   evento 7_L/7_R è stato osservato. Questo non prova che
   le componenti ANOVA V_L,V_R siano nulle (vanno
   proiettati i dati, v. #1398), né che i due osservatori
   siano fisicamente vincolati: potrebbe essere
   correlazione geometrica della traiettoria o perdita di
   risoluzione della quantizzazione.
3. **Nessuna evidenza di informazione aggiuntiva**:
   MI estesa ≈ MI di primo ordine; il predittore del
   secondo ordine non batte il primo.
4. La generalizzazione A↔B e originali↔specchiate è
   uniforme: il limite è nella **povertà dei
   cambiamenti osservati** (3–7 per traiettoria), non
   nella geometria della codifica.

Status: **CODIFICA DINAMICA CANONICA — CONTENUTO
PREDITTIVO NON DIMOSTRATO; collo di bottiglia =
cambiamenti osservati, non rappresentazione**.
