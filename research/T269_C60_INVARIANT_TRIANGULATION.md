# T269 — Triangolazione invariante di C60: ostruzione e soluzione baricentrica

**Stato:** `PASS_INVARIANT_TRIANGULATION_AUDIT`.
**Branch:** `research/devin-t269-c60-invariant-triangulation` · **Base:** `research/devin-t267-heawood-c60-incidence` · **Collegamenti:** #1606 (T267), #1605 (T266), issue #398.

## 1. Ostruzione PROVED: nessuna triangolazione I-invariante sui 60 vertici originali

- Lo stabilizzatore di ogni pentagono in I è **C5** (ordine 5, verificato).
- C5 agisce **transitivamente** sulle 5 diagonali del pentagono (un'unica orbita, verificata).
- Le diagonali invarianti sotto C5 sono solo `∅` o `tutte e 5`; una triangolazione del pentagono richiede esattamente **2** diagonali non incrociate → impossibile.
- Le 5 diagonali del pentagono si incrociano a stella (pentagramma): non sono una triangolazione.

**Conclusione:** ogni triangolazione I-invariante deve aggiungere vertici (non può vivere sull'insieme dei 60 vertici originali).

## 2. Suddivisione baricentrica canonica: I-invariante

Costruzione canonica (invariante per costruzione, verificata numericamente su tutte le 60 rotazioni):

| Elemento | Numero |
|---|---|
| Vertici | 182 = 60 originali + 90 punti medi spigoli + 32 centroidi facce |
| Spigoli | 540 |
| Triangoli | 360 (10 per pentagono, 12 per esagono) |
| Eulero | 2 ✓ |

Verifica: per ciascuna delle 60 rotazioni l'azione indotta su vertici/archi/facci mappa l'insieme dei 360 triangoli in sé stesso → **invarianza completa**.

## 3. Stato

- `PROVED`: ostruzione C5-pentagono.
- `EXACT_CERTIFICATE`: conteggi e Eulero della suddivisione.
- `NUMERIC_CERTIFICATE`: invarianza sotto tutte le 60 rotazioni.
- `OPEN`: raffinamenti invarianti con meno punti di Steiner (es. suddivisione senza centroidi di faccia); triangolazione invariante del solo 1-scheletro con vertici aggiunti solo su spigoli.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t269_c60_invariant_triangulation.py --output research/T269_C60_INVARIANT_TRIANGULATION.json
PYTHONPATH=. python3 -m unittest tests.test_t269_c60_invariant_triangulation -v
```
