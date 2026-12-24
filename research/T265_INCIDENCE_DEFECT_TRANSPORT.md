# T265 — Incidenza di rettificazione e trasporto dei difetti

**Stato:** `PASS_INCIDENCE_TRANSPORT_CERTIFICATES`.
**Branch:** `research/devin-t265-incidence-defect-transport` · **Base:** `main` · **Collegamenti:** #1603 (T264), #1602 (T263), issue #398, T262.

## Incidenza trovata (certificata)

### 1. Rettificazione O → CO per direzione

La corrispondenza non è un'analogia: è la direzione dei punti di direzione.

| Elemento O | → | Elemento CO | Cardinalità |
|---|---|---|---|
| vertice (direzione) | → | centro faccia quadrata | 6 → 6 |
| punto medio spigolo (direzione) | → | vertice | 12 → 12 |
| centroide faccia (direzione) | → | centroide faccia triangolare | 8 → 8 |

Tutte le corrispondenze sono biiettive con residuo direzionale `0.0` (`<1e-9`). Coerente con la rettificazione: `V'=E=12`, `E'=2E=24`, `F'=V+F=14`.

### 2. Incidenza tripla sullo sign-triple `{±1}³`

Lo stesso insieme di 8 etichette indicizza:
- le 8 facce triangolari dell'ottaedro O;
- gli 8 pannelli Stachel (ricostruzione HEUREKA M_O, `reconstruct(0.5)` → `face_geometry`, chiavi = triple di segni);
- le 8 facce triangolari del cubottaedro CO.

Biiezione certificata: `octahedron_face ↔ stachel_panel_label ↔ cuboctahedron_triangle_face`.

### 3. Ostruzione spettrale CO → I

Gli spettri delle distanze coniugate delle 12 direzioni di vertice CO e delle 12 direzioni di vertice I **non coincidono**: nessuna rotazione porta l'insieme delle direzioni CO su quello I. Conseguenza: ogni corrispondenza di vertici CO→I è **cinematica** e deve derivare dalla legge del moto — non esiste un'identificazione di simmetria. Etichetta: `NUMERIC_CERTIFICATE_STRONG`.

## Cariche di Frank

| Complesso | Vertici | Difetto per vertice | Totale |
|---|---|---|---|
| O | 6 | `2π/3` | `4π` |
| CO | 12 | `π/3` | `4π` |
| I | 12 | `π/3` | `4π` |

Gauss–Bonnet verificato sulle tre costruzioni. La carica totale si conserva; **la regola di trasporto della carica lungo le mappe non è dimostrata**.

## Etichette epistemiche

`EXACT_CERTIFICATE`: incidenza di rettificazione O→CO, incidenza tripla sign-triple.
`NUMERIC_CERTIFICATE_STRONG`: ostruzione spettrale CO→I.
`NUMERIC_EXACT_FORMULA`: cariche Frank.
`OPEN`: regola di trasporto carica, Burgers, mappe cinematiche su tutti i rami, Jessen, sei-settori↔otto-pannelli.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t265_incidence_defect_transport.py --output research/T265_INCIDENCE_DEFECT_TRANSPORT.json
PYTHONPATH=. python3 -m unittest tests.test_t265_incidence_defect_transport -v
```

## Prossimo passo

T266: immersione nel Q6 e confronto con Möbius/Anti-Twin; la regola di trasporto Frank→Burgers richiede il complesso raffinito e una legge di moto esplicita.
