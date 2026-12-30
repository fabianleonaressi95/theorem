# Matching binoculare su superficie curva non planare

**Stato:** NUMERIC_SYNTHETIC, esplorativo (12 semi). Nessuna validazione fisiologica.

## Domanda

Il piccolo contributo dell'orientazione locale osservato sulle curve spaziali sopravvive quando i punti campionano una superficie, anziché una sola curva? E quanto vale rispetto a una baseline di disparità correttamente rettificata?

## Geometria

- Due camere pinhole calibrate, centri a +/-6 cm, assi convergenti verso (0,0,4).
- Superficie modellata come nastro curvo non planare, 24 posizioni longitudinali × 2 trasversali = 48 punti.
- La profondità varia lungo il nastro; la larghezza trasversale è limitata, così esiste una direzione tangente dominante.
- Rumore gaussiano nelle coordinate immagine normalizzate; occlusione, distrattori e permutazione casuale della vista destra.
- Nessun ordine, indice o abbinamento vero fornito ai matcher.

## Tre modelli

**A — disparità dopo rettificazione calibrata.** Le direzioni visuali sono trasformate in un sistema stereo rettificato comune. Il matcher usa solo disparità orizzontale, profondità positiva e un prior debole a 4 m. Non usa un residuo epipolare. È una baseline più corretta del precedente controllo ingenuo per camere parallele.

**B — geometria epipolare e triangolazione.** Matrice fondamentale derivata dalle pose, residuo di Sampson, raggi con profondità positiva, distanza tra raggi e prior debole di profondità.

**C — B + trasporto orientazionale.** PCA locale non orientata nelle due immagini; la tangente sinistra viene sollevata in 3D con il Jacobiano di proiezione nel punto triangolato e riproiettata a destra con il Jacobiano della seconda camera. La differenza angolare entra nel costo.

C è un surrogato computazionale di trasporto di orientazione, non il kernel o la PDE originale di Citti–Sarti.

## Risultati riprodotti

12 semi; 48 punti; rumore 0,001; 20% di occlusione; 12 distrattori.

| Modello | Precisione | Recall | F1 | Falsi match medi |
|---|---:|---:|---:|---:|
| A — Disparità rettificata | 49,18% | 56,73% | **52,65%** | 22,00 |
| B — Epipolare + triangolazione | 46,35% | 46,57% | 46,45% | 20,33 |
| C — B + trasporto orientazionale | 46,98% | 47,44% | 47,20% | 20,17 |

La baseline A supera B e C in questo protocollo. C migliora B di circa 0,75 punti F1 assoluti, ma non supera la disparità rettificata. Quindi non c'è evidenza che l'orientazione sia già un vantaggio generale nel matching di superfici.

## Sensibilità (F1, A/B/C)

| Variazione | Livello | A | B | C |
|---|---:|---:|---:|---:|
| Rumore | 0,0005 | 53,54% | 58,55% | 58,52% |
| Rumore | 0,0010 | 52,65% | 46,45% | 47,20% |
| Rumore | 0,0025 | 38,63% | 46,67% | 46,96% |
| Occlusione | 0% | 53,99% | 47,59% | 49,77% |
| Occlusione | 20% | 52,65% | 46,45% | 47,20% |
| Occlusione | 40% | 50,70% | 45,25% | 47,26% |
| Distrattori | 0 | 57,34% | 46,70% | 47,53% |
| Distrattori | 12 | 52,65% | 46,45% | 47,20% |
| Distrattori | 24 | 48,52% | 46,01% | 47,05% |

La lettura degli sweep è condizionata alla singola parametrizzazione e ai soli 12 semi. In particolare, la disparità rettificata è competitiva nei livelli base, mentre B/C risultano relativamente migliori nel rumore basso o alto in alcuni punti dello sweep. Non è lecito estrapolare una gerarchia universale.

## Interpretazione matematica

Il trasporto usato in C è
[
v_L longmapsto J_R(P)J_L(P)^+v_L,
]
dove P è il punto 3D triangolato, J_L e J_R sono i Jacobiani delle proiezioni e J_L^+ è la pseudoinversa. È una scelta locale di sollevamento minimo-norma: non recupera in generale la componente lungo il raggio visuale e non equivale al trasporto intrinseco sulla superficie.

Il nastro ha una direzione dominante per costruzione; PCA locale ne stima una versione rumorosa. Una superficie generale bidimensionale richiede invece un frame tangente (due direzioni) o un campo di direzioni definito indipendentemente, più un trasporto che tenga conto della metrica indotta e della curvatura. Questo è il successivo problema, non una conclusione già ottenuta.

Pascal non viene applicato: la superficie non è una conica piana.

## Limiti

- Superficie stretta a nastro, non patch bidimensionale generica.
- Calibrazione e pose perfette.
- Matching greedy uno-a-uno.
- PCA sensibile a densità, rumore e distrattori.
- Il prior di profondità è centrato a 4 m.
- Nessuna texture, descrittore fotometrico, distorsione o immagine reale.
- 12 semi: esperimento esplorativo; serve aumentare semi e ripetere su più superfici.

## Riproduzione

`python scripts/audits/binocular_curved_surface_matching.py`

`python -m unittest tests.test_binocular_curved_surface_matching -v`

I test sono aggiunti, ma vanno considerati non certificati fino a un workflow CI associato al commit.
