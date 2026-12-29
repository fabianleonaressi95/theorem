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

I valori ufficiali sono quelli prodotti dallo script al run indicato; non inserire numeri manuali nel dossier. Riportare precisione, recall, F1 e falsi abbinamenti medi per A/B/C, più gli sweep di rumore, occlusione e distrattori.

## Interpretazione

Il residuo epipolare è ora quello generale di Sampson, non la semplice differenza verticale valida per camere parallele. La triangolazione tramite raggi è coerente con pose convergenti. La disparità A è soltanto baseline di controllo.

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
