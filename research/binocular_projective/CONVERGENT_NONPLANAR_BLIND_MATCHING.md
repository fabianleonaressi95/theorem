# Matching binoculare cieco: camere convergenti e curva non planare

**Stato epistemico:** NUMERIC_SYNTHETIC. Il test non usa immagini reali e non è una validazione fisiologica.

## Scopo

Superare i limiti del benchmark con camere parallele e conica planare. Qui i centri oculari/camera sono a +/-6 cm e gli assi ottici convergono verso (0,0,4). I punti appartengono a una curva spaziale non planare:
[
P(t)=(0.72cos t,;0.48sin t,;4+0.34sin t+0.16sin 2t).
]
La profondità varia lungo la curva; non esiste un piano unico né un'omografia globale che descriva tutte le corrispondenze.

## Protocollo

- 56 punti, 40 semi, rumore gaussiano nelle coordinate immagine normalizzate.
- Occlusioni casuali, 12 distrattori nella vista destra e permutazione casuale.
- Nessun ordine ciclico, indice o abbinamento vero fornito ai matcher.
- Pose e calibrazione delle camere note.
- Stesse osservazioni rumorose per A, B e C.

## Modelli

**A — disparità ingenua:** usa la differenza orizzontale e un prior di profondità da camere parallele. È un controllo deliberatamente limitato, non un concorrente geometrico calibrato.

**B — geometria calibrata:** matrice fondamentale costruita dalle pose; residuo di Sampson; raggi visuali con profondità positiva; distanza minima tra i raggi; prior debole di profondità.

**C — geometria + orientazione:** identico a B, più compatibilità tra tangenti locali non orientate, stimate separatamente con PCA dei vicini in ciascuna immagine. Non è il kernel/PDE originale di Citti–Sarti.

## Risultati

Run di riferimento riprodotto localmente con le stesse formule dello script, 40 semi, rumore 0.001, occlusione 20%, 12 distrattori:

| Modello | Precisione | Recall | F1 | Falsi match medi |
|---|---:|---:|---:|---:|
| A: disparità parallela ingenua | 0.0000 | 0.0000 | 0.0000 | 43.800 |
| B: epipolare + raggi | 0.9264 | 0.9302 | 0.9282 | 3.250 |
| C: B + tangenti locali | **0.9364** | **0.9418** | **0.9390** | **2.825** |

Il risultato A nullo non significa che ogni metodo basato sulla disparità fallisca: è il controllo volutamente ingenuo che applica la formula di profondità da camere parallele a camere convergenti senza compensare la disparità di fissazione. Il confronto informativo è soprattutto B contro C: C guadagna circa 0.0108 F1 assoluto e riduce i falsi abbinamenti medi di 0.425.

### Sensibilità F1: B contro C

| Perturbazione | Livello | B | C |
|---|---:|---:|---:|
| Rumore | 0.0005 | 0.9662 | 0.9681 |
| Rumore | 0.0010 | 0.9282 | 0.9390 |
| Rumore | 0.0025 | 0.7937 | 0.8091 |
| Occlusione | 0% | 0.9355 | 0.9485 |
| Occlusione | 20% | 0.9282 | 0.9390 |
| Occlusione | 40% | 0.9171 | 0.9255 |
| Distrattori | 0 | 0.9435 | 0.9520 |
| Distrattori | 12 | 0.9282 | 0.9390 |
| Distrattori | 24 | 0.9133 | 0.9203 |

In questa configurazione C supera B in tutti i livelli degli sweep, ma la differenza resta contenuta (circa 0.002–0.015 F1). È evidenza sintetica condizionata alla scena, ai parametri e alla PCA locale, non una legge generale.

## Interpretazione

Il residuo epipolare è quello generale di Sampson, non la semplice differenza verticale valida per camere parallele. La triangolazione tramite raggi è coerente con pose convergenti. La disparità A è soltanto baseline di controllo e non va interpretata come confronto con un algoritmo moderno di stereo calibrato.

La curva non planare rende non applicabile una singola omografia di piano. Pascal non è usato: il campione non è una conica piana, quindi non si deve invocare il teorema di Pascal come vincolo di matching per questa scena.

## Limiti

- Pose e calibrazione perfette: non è incluso errore di calibrazione.
- Una singola curva spaziale, non una scena volumetrica con superfici e texture.
- Matching greedy uno-a-uno.
- Nessun descrittore fotometrico o modello di occlusione realistico.
- C è un surrogato locale orientazionale, non la neurogeometria originale.
- Nessuna conclusione fisiologica.

## Riproduzione

`python scripts/audits/binocular_convergent_nonplanar_benchmark.py`

`python -m unittest tests.test_binocular_convergent_nonplanar_benchmark -v`

I test vanno considerati non certificati fino a un workflow CI associato al commit.
