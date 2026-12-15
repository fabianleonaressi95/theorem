# Posizionamento delle soglie Q6 — uniforme vs aurea vs superaurea

Script: `scripts/audit_q6_threshold_placement.py` →
`audits/Q6_THRESHOLD_PLACEMENT.json`.

## Disegno

Dopo #1390 (ponte dinamica), #1391 (geometria oculare:
la sfera non cambia nulla) e i risultati negativi di
multiscala e stato aumentato, la domanda residua è: **a
parità di alfabeto a 64 stati, la posizione dei 3 tagli
su |h| cambia quello che Q6 vede?**

- Alfabeto invariato: 4 bande → 8 zone/occhio → 64 stati.
- Quattro famiglie di soglie, costruzione certificata:
  - `certified`: quantili dei dati ciclopici (baseline);
  - `uniform`: {1/4, 1/2, 3/4}·E;
  - `golden`: {φ⁻³, φ⁻², φ⁻¹}·E;
  - `supergolden`: {ψ⁻³, ψ⁻², ψ⁻¹}·E, ψ = rapporto
    plastico 1.465571231876768.
- Due supporti E: `FULL` (E = π/2, campo canonico) e
  `FIELD` (E = 0.5186336 rad, edge esterno certificato →
  stesso campo effettivo, cambia solo la regola).
- Ensemble di traiettorie {A, B, Am, Bm} (A/B come in
  #1390/#1391; Am/Bm specchiate (y,z)→(−y,−z)). Simulatore
  deterministico → nessun seed; la robustezza viene dalla
  diversità delle traiettorie, non da RNG. Tutte le 12
  coppie ordinate train→test.

## Controlli applicati

- **C1 righe nulle di P**: stati occupati dal test ma mai
  dal train hanno distribuzione predittiva non definita →
  flag `uncovered`, esclusi dall'accuracy coperta, mai
  contati come errori o come predizioni dello stato 0.
- **C2 baseline sui cambiamenti**: sui soli punti di
  cambiamento coperti, Markov vs casuale (1/64),
  successore maggioritario globale, persistenza (=0 per
  definizione).
- **C3 copertura**: stati visitati train/test/union,
  transizioni distinte e uniche, coverage64 — separati
  per configurazione.
- **C4 robustezza**: leave-one-trajectory-out completo
  sulle 12 coppie ordinate.

## Risultati

### Status delle affermazioni

| Status | Contenuto |
|--------|-----------|
| `EXACT_CERTIFICATE` | definizione delle 4 famiglie di soglie e loro costruzione parametro-libera |
| `NUMERIC` | risultati comparativi FULL/FIELD in `results.*` |
| `NUMERIC` | collasso osservato sulle traiettorie testate (4–9 stati su 64, self-loop >99.5%) |
| `OPEN` | capacità predittiva generalizzabile sulle transizioni reali |
| `CONDITIONAL` | insufficienza del campionamento come spiegazione principale — non provata |

### Supporto FULL (E = π/2)

Tutte le regole collassano allo stesso modo (4–5 stati su
A, self-loop ~99.7%, agreement ≥99.7% col certified): le
soglie ≥0.37 rad stanno sopra il range popolato di |h|
(mediana 0.001–0.13 rad). Non informativo.

### Supporto FIELD (E = edge certificato) — le 12 coppie

| Regola | uncovered medio | max uncovered | coverage64 union (tipico) | Markov su cambi (media) | max |
|--------|-----------------|---------------|---------------------------|--------------------------|-----|
| certified | 0.163 | 0.564 | ~0.08–0.17 | 0.146 | 1.0 |
| uniform | **0.541** | **0.997** | ~0.08–0.22 | 0.097 | 0.67 |
| golden | **0.494** | **0.997** | ~0.08–0.22 | 0.097 | 0.67 |
| supergolden | 0.164 | 0.563 | ~0.08–0.17 | 0.097 | 0.67 |

- **C1 cambia il quadro**: con le righe nulle non
  contate come errori, uniform e golden mostrano che
  **metà o più dei campioni hold-out cadono in stati mai
  visti in training** (max 99.7% per B→A). L'accuracy
  "coperta" crolla a 0.53–0.80 (vs 0.998 di certified).
- Le specchiate Am/Bm visitano stati quasi disgiunti da
  A/B: la coverage congiunta resta ~4–14 stati su 64.
- **C2**: sui cambiamenti coperti (1–5 per coppia) il
  Markov è quasi sempre a 0; i valori alti (0.5–1.0)
  ricorrono solo su n=1–4 cambiamenti — statistica
  insufficiente per rivendicare skill. Il baseline
  maggioritario è tipicamente 0–0.4, random 1/64≈0.016.

## Conclusione onesta

1. **Il posizionamento delle soglie è una scelta di
   copertura, non di discriminazione**: a parità di
   alfabeto non aggiunge informazione (MI ~0.19–0.21 bit
   ovunque) e determina *quali* stati esistono
   effettivamente. Regole diverse (uniform, aurea,
   superaurea) producono supporti di training
   incomparabili sullo stesso hold-out.
2. **La predizione sulle transizioni resta OPEN**: nessuna
   regola mostra skill sistematica sui cambiamenti coperti
   oltre i baseline, e la statistica (1–5 cambi per
   coppia) è troppo povera per concludere in un verso o
   nell'altro.
3. **L'ipotesi "campionamento" è CONDITIONAL, non
   dimostrata**: la copertura bassa (4–14/64 stati) è la
   spiegazione più parsimoniosa dei fallimenti
   osservati, ma i controlli mostrano anche che parte del
   problema è *quale* copertura ogni regola sceglie:
   serve una famiglia di traiettorie più ricca o una codifica
   delle *variazioni* per decidere.

Status: **POSIZIONAMENTO = SCELTA DI COPERTURA —
NESSUN GUADAGNO DISCRIMINATIVO; PREDIZIONE SU
TRANSIZIONI APERTA**.
