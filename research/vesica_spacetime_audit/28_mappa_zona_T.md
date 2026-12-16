# Il ponte: mappa canonica zona→T — PR #1380

Script: `scripts/audit_zone_to_T_bridge.py` →
`audits/ZONE_TO_T_BRIDGE.json`.

## La costruzione

Se le 8 zone ciclopiche sono disposte come i **vertici di
un cubo**, l'indice di zona *è* un vettore F₂³. La mappa
canonica:

```
zone = (band_orizzontale:2bit, segno_verticale:1bit) → F₂³
```

I tre bit di T sono `(band_hi, band_lo, v_sign)` — una
struttura di prodotto, non un'etichettatura arbitraria.
I bordi delle bande orizzontali sono fissati una volta
dai quantili delle devianze (0.17, 0.33, 0.52 rad).

## Verifiche

- **B1**: biiezione zona↔F₂³ per costruzione ✓
- **B2**: i settori indotti su T×T sono **esattamente**
  `{1, 7_L, 7_R, 49}` — dimensionalmente certi
  (1,7,7,49), non fittati ✓
- **B3**: stabilità sotto perturbazione 5% di posizione:
  flip rate zone = **7.25%** — guidato dalla densità dei
  bordi, atteso ✓

## Cosa il ponte risolve e cosa no

| Problema | Esito |
|----------|-------|
| P3 mappa canonica zona→T | **RISOLTO** — mappa esplicita e canonica |
| P1 stabilità ciclopica | Parziale — flip rate misurato |
| P2 validazione Panum | Aperto — serve dato fisiologico reale |
| P4 trasduttore settori | Aperto — automa ancora da costruire |
| P5 ideal observer rumore | Aperto — modello separato |
| P6 Hodge k≥1 | Aperto — convergenza al continuo |

## Il punto

La canonicalità della mappa è raggiunta **per la struttura
di prodotto** (banda, segno)→F₂³: i settori `1+7+7+49`
seguono dalla struttura di gruppo, non da una scelta
empirica. I problemi rimanenti sono tutti a valle —
trasduttore, fisiologia, Hodge — non a monte.
