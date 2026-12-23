# Campionamento → Q6: mappa di discretizzazione esplicita — PR #1364

Script: `scripts/audit_sampling_q6_map.py` →
`audits/SAMPLING_Q6_MAP.json`.

## La mappa

Ogni occhio divide il campo visivo in **8 zone**; la coppia
`(zone_L, zone_R) ∈ {0..7}²) è usata come stato Q6 in T×T.
Questa è una quantizzazione angolare per occhio, non una
partizione degli ottanti spaziali.

## Risultati riprodotti

- 20.000 punti sintetici, seed 31.
- 63 stati Q6 raggiunti su 64; 0 punti malformati.
- Stato non campionato: `(6,7)`.
- `surjective=false`.

La precedente frase che dichiarava 64/64 era errata e contraddiceva
il JSON generato dallo script. Anche la descrizione della PR che
dichiarava suriettività va corretta.

## Limiti interpretativi

La classificazione in quattro settori dimensionali (1, 7_L, 7_R, 49)
è una partizione combinatoria degli indici rispetto all'etichetta 0.
Non dimostra da sola fusione fisiologica, soppressione o stereopsi.
Analogamente, il test di coerenza vicino all'orottero è un risultato
numerico su una scena sintetica, non una calibrazione dell'area di Panum.

## Prossimo livello geometrico

Vedere `19_punto_esterno_ottanti_triangolazione.md` e
`audits/Q6_EXTERNAL_REFERENCE_OCTANTS.json`: il punto esterno F
fissa il frame comune degli ottanti; i due raggi oculari consentono
la triangolazione. Gli ottanti spaziali e le otto zone angolari per
occhio restano oggetti distinti finché non viene dimostrata una mappa
fra le due partizioni.

## Stato

- **NUMERIC:** 63/64 nel campione finito originale.
- **OPEN:** suriettività generale, canonicità della quantizzazione,
  equivalenza fra ottanti e zone oculari, validazione fisiologica.
