# Campionamento ottimale: k-means vs regola ad-hoc — PR #1369

Script: `scripts/audit_optimal_sampling_q6.py` →
`audits/OPTIMAL_SAMPLING_Q6.json`.

## Esperimento

Partizione di Voronoi/quantizzazione ottimale (Lloyd
pesato) dello spazio delle devianze `(h,v)` in 8 zone per
occhio, a confronto con la regola ad-hoc di PR #1364.

## Risultati — e il finding inaspettato

| Metrica | ad-hoc (#1364) | ottimale (k-means) |
|---------|---------------|---------------------|
| Settore 7_L | 99 | **677** ✓ |
| Settore 49 | 3344 | 2718 |
| Settore 1 | 406 | 50 |
| zone-match vicino orottero | **0.953** | 0.264 ✗ |
| zone-match lontano | 0.253 | 0.195 |

## Interpretazione

- La regola ottimale **elimina l'asimmetria 7_L=0** —
  l'artefatto era davvero della regola ad-hoc.
- Ma **distrugge la coerenza con Panum**: il k-means
  compatta le zone per densità di segnale, ignorando la
  geometria di corrispondenza. Le zone "corrispondenti"
  non si allineano più sull'orottero.

**Conclusione scientifica**: la zone-rule giusta non è
quella che compatta meglio il segnale — è quella che
**rispetta la geometria di fusione**. La funzione di costo
corretta deve includere il vincolo oroptero/Panum, non
solo la densità. La regola ad-hoc vinceva *perché* le sue
bande erano definite sulla devianza — esattamente la
variabile che misura la disparità.

## Stato

La canonicalità della zone-rule richiede una **funzione di
costo informativa** che includa: densità del segnale +
geometria di corrispondenza + tolleranza Panum. La scelta
è ora un problema di ottimizzazione dichiarato, non di
gusto.

## Aggiornamento — test decisivo (branch devin/zone-rule-pareto)

La domanda delle quattro condizioni ha una risposta
computazionale: **sì, esiste una zone-rule che le soddisfa
quasi tutte**.

Riformulazione decisiva: le zone devono essere definite su
**coordinate ciclopiche** (direzione media dei due occhi),
poi tirate indietro per corrispondenza — non partizionate
per occhio indipendentemente.

| Regola | J_quant | zone-match vicino orottero |
|--------|---------|---------------------------|
| k-means indipendente | 22.24 | 0.361 |
| **zone ciclopiche** | 23.95 | **1.000** |

La corrispondenza binoculare è **costruita nella scelta del
sistema di coordinate**, non appresa. Costo: ~8% di errore
di quantizzazione in più — il prezzo esatto della
coerenza percettiva.

Restano aperti: stabilità (testata parzialmente), mappa
zona→T esplicita, rappresentabilità da trasduttore finito.
