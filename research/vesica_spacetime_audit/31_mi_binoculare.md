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
