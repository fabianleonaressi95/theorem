# Informazione mutua del canale binoculare — PR #1385

Script: `scripts/audit_binocular_mutual_information.py` →
`audits/BINOCULAR_MI.json`.

## Il canale vero

```
S = (h_c, v_c, δ)  stimolo: devianza ciclopica + disparità
    ↓  proiezione per occhio + rumore gaussiano indipendente
Z = (z_L, z_R) ∈ T×T   64 stati
```

Matrice di confusione 1617 stimoli × 64 etichette,
8 repliche bootstrap, convergenza in n_obs verificata.

## Risultati

| Quantità | Valore |
|----------|--------|
| **I(S; Z₆₄) binoculare** | **2.975 ± bit** |
| I(S; Z₈) monoculare | 1.998 bit |
| **Guadagno secondo occhio** | **+0.98 bit** |
| I(S; settore-4) | 0.748 bit |
| **Guadagno struttura fine** | **+2.23 bit** |

Convergenza: 3.05 → 2.96 bit con n_obs 60→900 (bias MC
in diminuzione, stabile).

## Le due misure che mancavano

1. **Il secondo occhio aggiunge ~1 bit** di informazione
   mutua — misurato, non assunto.
2. **I 49 modi misti contano**: la struttura fine oltre i
   4 settori ANOVA porta 2.23 bit — i settori da soli
   catturano solo una frazione del canale.

## Precisazioni oneste

- La MI è la **capacità del canale** sotto questo modello
  di rumore — NON la prestazione dell'ideal observer
  (richiede compito decisionale + funzione di perdita)
- Le soglie delle zone restano quantiliche sulla scena
  sintetica
- Copertura: 32/64 stati raggiunti = "prodotto
  binoculare parzialmente esplorato", non completo

## Collegamento

Questo è il test che collega la mappa geometrica alla
ricostruzione stereoscopica: la disparità δ è parte
dello stimolo, il secondo occhio ha un guadagno
misurato, e la struttura fine (non solo i settori)
porta informazione.

## Aggiornamento v2 — correzioni della review applicate

Script: `scripts/audit_binocular_mi_v2.py` →
`audits/BINOCULAR_MI_V2.json`.

### I quattro fix

1. **MI per settore isolata**: `I(S;Z|C=c)` calcolata con
   condizionamento proprio per ciascun settore.
2. **Bootstrap vero**: 200 repliche a livello stimolo
   sulle distribuzioni empiriche memorizzate.
3. **Convergenza sul set completo** (2025 stimoli, non
   sottoinsieme).
4. **Disparità 2D**: stimolo `(h_c,v_c,δ_h,δ_v)` —
   ricostruzione binoculare completa, non solo orizzontale.

### Risultati v2

| Quantità | v1 | v2 |
|----------|-----|-----|
| I(S;Z₆₄) | 2.975 | **3.020 bit** [CI 2.999–3.031] |
| Guadagno 2° occhio | +0.98 | **+1.01 bit** |
| **I(S;Z\|C=49)** | — | **2.825 bit** [CI 2.800–2.848] |
| I(S;Z\|C=7_L) | — | 1.031 bit |
| I(S;Z\|C=7_R) | — | 1.042 bit |

**La regola di catena verificata esattamente**:
`I(S;C) + Σ_c p(c)·I(S;Z|C=c) = I(S;Z)`.

### Il finding decisivo

**Il settore 49 da solo trasporta 2.83 bit** — il 94%
dell'informazione del canale binoculare (3.02 bit). I
settori 7_L/7_R portano ~1 bit ciascuno *quando attivi*,
ma la struttura fine del 49 è il canale dominante.

**Risposta alla domanda della review**: i 49 modi misti
NON sono solo "dimensione algebrica" — trasportano
informazione statistica distinguibile e prevalente.
La codifica a 64 stati non è ridondante: la maggior parte
del segnale vive nella struttura fine del settore 49.

Convergenza piena: 3.08 → 3.02 bit (n_obs 60→250),
bias MC decrescente, stabile.
