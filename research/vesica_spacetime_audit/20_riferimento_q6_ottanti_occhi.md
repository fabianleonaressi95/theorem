# Fissare l'origine Q6 e testare il ponte ottanti–occhi

## Risultato preliminare decisivo: la fissazione non è etichettata zero

Nella regola angolare di `audit_sampling_q6_map.py`, il punto di fissazione
(F=(0,0,4)) produce:
[
q(F)=(1,1),
]
non ((0,0)). Pertanto la decomposizione (1+7+7+49), se vuole essere
letta come riferimento + deviazione sinistra + deviazione destra + interazione,
deve essere costruita rispetto all'etichetta effettiva di fissazione.

La correzione canonica più semplice è una traslazione ciclica di etichette:
[
a'=a-a_F\pmod 8,qquad b'=b-b_F\pmod 8.
]
Qui (a_F=b_F=1), dunque (Fmapsto(0,0)). È una rietichettatura, non una
nuova osservazione fisica e non cambia la cardinalità.

## Replay numerico

Con lo stesso seed 31 e gli stessi 20.000 punti della PR #1364:

- prima della rietichettatura: 63/64, coppia mancante ((6,7));
- dopo la rietichettatura: 63/64, coppia mancante ((5,6));
- gli ottanti spaziali sono tutti popolati;
- ogni ottante contiene più di una zona oculare per ciascun occhio;
- ogni ottante contiene più di una coppia Q6.

Quindi non esiste, per questa quantizzazione, una funzione
[
\text{ottante spaziale}\to\text{unica zona oculare}
]
né una funzione
[
\text{ottante spaziale}\to\text{unico stato Q6}.
]
Il file JSON registra le tabelle complete di contingenza e le entropie
condizionate/mutue per rendere il risultato riproducibile.

## Interpretazione corretta di 1+7+7+49

La decomposizione è quella del prodotto degli spazi di funzioni:
[
\mathbb R^{T\times T}=
\langle1\rangle\oplus(U_L^0\otimes\langle1\rangle)
\oplus(\langle1\rangle\otimes U_R^0)
\oplus(U_L^0\otimes U_R^0),
]
con dimensioni (1+7+7+49), dove (U_L^0,U_R^0) sono i complementi
della costante rispetto alla misura/prodotto scelto. Dopo la rietichettatura,
il punto di fissazione è l'etichetta zero; questo rende coerente la lettura
referenziale, ma non trasforma i due sottospazi di dimensione 7 in sette
ottanti geometrici.

## Stato epistemico

- **EXACT (ricalibrazione discreta):** la traslazione ciclica porta
  esattamente (q(F)) in ((0,0)).
- **NUMERIC:** contingenze, copertura e 63/64 nel campione fissato.
- **OPEN:** scelta canonica delle soglie angolari; partizione percettiva
  fisiologicamente calibrata; costruzione di un operatore geometrico
  continuo/discreto che colleghi le coordinate ottantali alle due mappe
  oculari senza pretendere una corrispondenza uno-a-uno.

## Riproducibilità

```bash
python3 scripts/audit_q6_fixation_octant_bridge.py
```

Output: `audits/Q6_FIXATION_RELABEL_OCTANT_BRIDGE.json`.
