# Decomposizione tensoriale e operatore di Leibniz — PR #1355

Script: `scripts/audit_q6_leibniz_sectors.py` →
`audits/Q6_LEIBNIZ_SECTORS.json`.

## 1. Proiettori ANOVA — EXACT

Su C[T×T] (funzioni sui64 stati, T=F₂³) i proiettori classici
di ANOVA a due vie:

- `P_grand` → costanti (dim 1)
- `P_L` → effetti principali L (dim 7)
- `P_R` → effetti principali R (dim 7)
- `P_M` → interazione (dim 49)

Verificati: idempotenti (0 violazioni su 64 vettori base),
mutuamente ortogonali (prodotti ~1e-16), ricostruzione esatta.
**La decomposizione 1+7+7+49 sullo spazio delle funzioni è
ortogonale e canonica** — è l'aggiunta delle medie, non una
scelta.

## 2. Il settore 49 come C[D_L×D_R]

Sui 7 stati devianti D = F₂³\{0}: C[D] = 1 ⊕ V₆ sotto GL(3,2)
(verificato in #1351). Quindi

```
C[D×D] = (1+V6) ⊗ (1+V6) = 1 + 6 + 6 + 36 = 49
```

Il "49" della partizione di stati, visto come spazio di
funzioni, si splitta esattamente in **1+6+6+36** — la
scomposizione del modello S₇×S₇ della review, ora realizzata
dall'azione naturale GL(3,2). I 49 non sono un residuo: sono il
prodotto completo delle due famiglie di deviazioni.

## 3. Operatore di Leibniz — regola attorta, EXACT

Per l'operatore differenza `(Δ_i f)(x) = f(x+e_i) − f(x)` su
F₂³ (6 direzioni: 3 per fattore):

```
Δ_i(fg) = (Δ_i f)·g + f·(Δ_i g) + (Δ_i f)·(Δ_i g)
```

errore massimo 1.3e-15 — **EXACT**. Il difetto `(Δf)(Δg)` è il
correttore discreto: su F₂ non esiste il calcolo infinitesimale
e la regola di Leibniz classica fallisce esattamente di questo
termine.

### Dove vive il difetto (tabella settori)

| f × g | Settori occupati da (Δf)(Δg) |
|-------|------------------------------|
| 7_L × 7_L | {1, 7_L} — resta nel fattore L |
| 7_L × 7_R | ∅ — uno dei due Δ è zero |
| 7_L × 49 | {49, 7_R} |
| 49 × 49 | {1, 7_L, 7_R, 49} — tutti |

Il difetto **non** è confinato al settore misto: si distribuisce
secondo la struttura moltiplicativa. In particolare
(7_L × 7_L)→(1+7_L) mostra che il prodotto di due effetti L
resta nell'anello delle funzioni di L — coerenza con la
struttura tensoriale.

### Preservazione dei settori

Ogni Δ_i^L mappa 7_L→7_L e 49→49, uccide le costanti e **non
tocca** 7_R (Δ^L di una funzione di sola R è zero — verificato:
settori occupati vuoti). Simmetrico per Δ^R. Gli operatori
differenza preservano esattamente la decomposizione ANOVA.

## Esito

| Voce | Esito |
|------|-------|
| Proiettori 1+7+7+49 | **EXACT** ortogonali e canonici |
| 49 = 1+6+6+36 | **EXACT** sotto GL(3,2)×GL(3,2) |
| Leibniz | **EXACT** nella forma attorta; difetto tabulato per settori |
| Legame Leibniz↔49 | Parziale: la regola vale su tutta l'algebra; il difetto tocca tutti i settori secondo la tabella |
