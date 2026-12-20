# T263 — Gray frame transport e candidati difetto su #398/T262

**Stato:** `PASS_NUMERIC_FRAME_TRANSPORT` (certificato numerico cinematico; non un teorema di trasporto fisico).
**Branch:** `research/devin-t263-gray-frame-transport` · **Base:** `main` dopo merge di #1592 · **Collegamenti:** issue #398, programma T262 (PR #1600).

## Costruzione

Sorgente: `scripts/audit_vesica_jitterbug_stachel_reconstruction.py::reconstruct(t)` (modello analitico Stachel HEUREKA M_O) e `scripts/audits/q6_vesica_eight_panel_frame_map.py` per i frame.

Per ogni `t` in un campionamento di ~20 punti in `(0,1)` (inclusi i punti aurei `(3-√5)/2`, `(√5-1)/2`, `1/4`, `1/2`, `3/4`):

1. Otto pannelli = triple di segni `(±1,±1,±1)`; frame omogenei destrorsi `F_i(t)` (centroide, primo spigolo, normale).
2. Dodici giunti DAP; grafo di incidenza = grafo del cubo `Q3` (8 vertici, 12 archi; i lati coniugati differiscono in un solo segno).
3. Trasformazioni relative `G_ij(t)=F_i(t)^{-1}F_j(t)` su ogni giunto.
4. Olonomia normale: angolo solido sferico del poligono dei normali uscenti attorno alle 6 facce del cubo (formula di Van Oosterom–Strackee).
5. Candidati difetto: per ogni giunto, somma degli angoli delle due facce incidenti e carica di Frank candidata `2π − Σ angoli`.

## Risultati

- `panels=8`, `hinges=12`, `cube_face_cycles=6`.
- Errori di ortonormalità/determinante dei frame: `~4e-16`.
- Lipschitz dei frame e delle `G_ij` in `t`: finiti (`~4.85`, `~8.32` per unità di `t`); continuità numerica, non dimostrazione di percorso Gray globale.
- Angolo di giunto invariante: `arccos(1/3) = 1.2309594173…` rad, costante in `t` (EXACT dalla sorgente Stachel); gli angoli di rotazione relativa dei frame sono una quantità diversa e sono riportati separatamente.
- Olonomia normale: sei angoli solidi con modulo medio `≈2.094395 rad = 2π/3` (fino a segno).
- **Campo difetto candidato:** coordinazione 2 per ogni giunto; carica di Frank totale `16π` (`≈50.2655 sr`), cioè `12 × 4π/3`; riferimento sfera chiusa `4π`. I otto pannelli da soli **non** formano una triangolazione sferica chiusa: la carica di Frank in eccesso deve risiedere nel complesso raffinito (suddivisione dei rombi / celle Q6). Etichetta: `NUMERIC_CANDIDATE`; `burgers_dislocation_vector` e `refined_complex_defect_field` restano `OPEN`.

## Etichette epistemiche

| Oggetto | Stato |
|---|---|
| Grafo dei giunti = `Q3` | `EXACT_COMBINATORIAL` |
| Continuità/rigidità del campo di frame | `NUMERIC` |
| `G_ij(t)` | `NUMERIC` |
| Olonomia = angolo solido dei normali | `NUMERIC_EXACT_FORMULA` |
| Angolo di giunto `arccos(1/3)` | `EXACT_FROM_STACHEL_SOURCE` |
| Difetti Frank candidati | `NUMERIC_CANDIDATE` |
| Complesso pannelli chiuso come sfera | `FALSE_BY_CHARGE_COUNT` |
| Trasporto fisico fasi T098/T101 | `OPEN` |
| Identificazione `t` ↔ θ/γ Jitterbug | `OPEN` |
| Mappa sei settori → otto pannelli | `OPEN` |
| Vettore di Burgers / campo difetto su complesso raffinito | `OPEN` |

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t263_gray_frame_transport.py --output research/T263_GRAY_FRAME_TRANSPORT.json
PYTHONPATH=. python3 -m unittest tests.test_t263_gray_frame_transport -v
```

## Limiti

- `G_ij` su cicli chiusi telescopa a `I`; l'olonomia è misurata sull'angolo solido dei normali, invariante diverso e non banale.
- Il parametro `t` di Stachel non è identificato con gli angoli θ/γ del Jitterbug di Fuller/Gray.
- La carica di Frank candidata non prova dislocazioni; serve il complesso raffinito (rombi → triangoli → icosaedro/ottaedro) e i riferimenti Gray (1990) e Matsumoto–Segerman.
