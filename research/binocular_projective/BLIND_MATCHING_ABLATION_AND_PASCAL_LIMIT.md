# Ablation controllata del matching binoculare cieco

**Classificazione:** NUMERIC_SYNTHETIC. Il test è geometrico e sintetico, non fisiologico.

## Protocollo

Si riutilizza la stessa osservazione rumorosa per tutti i modelli in ciascun seme. La vista destra è permutata; si introducono occlusioni e distrattori. Nessun matcher riceve ordine ciclico o corrispondenze vere. 40 semi, 48 punti, baseline 12 cm, rumore 0.0015 nelle coordinate immagine normalizzate, 20% di occlusione, 12 distrattori.

Il prior di profondità a 4 m è esplicito e deliberatamente identico dove presente. La finestra fisica 1.5–9 m resta attiva nei modelli C senza prior, così l'ablation rimuove il prior morbido, non la condizione di profondità positiva/plausibile.

## Ablation principale

| Variante | Precisione | Recall | F1 | Falsi match medi |
|---|---:|---:|---:|---:|
| A: disparità | 0.6227 | 0.7151 | 0.6655 | 16.400 |
| B: epipolarità + prior profondità | 0.9136 | 0.7808 | 0.8412 | 2.800 |
| C: B + orientazione | **0.9247** | **0.7871** | **0.8495** | **2.425** |
| C senza epipolarità | 0.5582 | 0.6404 | 0.5961 | 19.175 |
| C senza prior morbido di profondità (finestra 1.5–9 m mantenuta) | 0.9112 | 0.7753 | 0.8370 | 2.850 |
| Solo orientazione (senza epipolarità/prior) | 0.2709 | 0.2820 | 0.2760 | 28.625 |

La componente epipolare è decisiva in questa scena. L'orientazione non sostituisce la geometria. Il piccolo incremento C−B (F1 +0.0083) non è uniforme in tutti i regimi.

## Sensibilità di F1: B contro C

| Perturbazione | Livello | B | C |
|---|---:|---:|---:|
| Rumore | 0.0005 | 0.9788 | 0.9745 |
| Rumore | 0.0015 | 0.8412 | 0.8495 |
| Rumore | 0.0030 | 0.5671 | 0.5670 |
| Occlusione | 0% | 0.8495 | 0.8645 |
| Occlusione | 20% | 0.8412 | 0.8495 |
| Occlusione | 40% | 0.8317 | 0.8313 |
| Distrattori | 0 | 0.8608 | 0.8778 |
| Distrattori | 12 | 0.8412 | 0.8495 |
| Distrattori | 24 | 0.8194 | 0.8304 |

Il contributo orientazionale è leggermente negativo al rumore minimo e quasi nullo al rumore massimo e all'occlusione del 40%. È quindi un effetto condizionale, non un miglioramento universale.

## Pascal: cosa può e non può fare

Pascal non è stato usato come criterio di matching. Per sei punti su una conica, il teorema controlla la collinearità delle tre intersezioni dei lati opposti. Applicarlo separatamente alle sei osservazioni in ciascuna immagine può controllare che il campione sia compatibile con una conica, e può aiutare a rilevare punti estranei fuori dalla conica.

Ma non risolve l'identità binoculare: se i sei punti destri sono tutti veri punti della stessa conica, qualunque loro permutazione continua a soddisfare Pascal. Quindi Pascal, da solo, non distingue una corrispondenza corretta da una permutazione errata fra punti tutti appartenenti alla conica. Per vincolare il matching occorre combinarlo con epipolarità, omografia del piano quando nota, o vincoli globali di trasporto/ordine inferiti senza oracle.

## Conclusione

- **PROVED (algebraico):** Pascal è invariante per proiettività e non codifica da solo l'identità dei punti.
- **NUMERIC_SYNTHETIC:** epipolarità domina; il prior di profondità incide molto; orientazione locale fornisce un piccolo guadagno in alcuni regimi e nessuno o un lieve danno in altri.
- **OPEN:** robustezza a camere convergenti, scene multi-profondità, matching globale, immagini reali e kernel Citti–Sarti originale.

## Riproduzione

`python scripts/audits/binocular_blind_matching_ablation.py`

`python -m unittest tests.test_binocular_blind_matching_ablation -v`

I test sono aggiunti, non certificati da CI fino a un workflow associato al commit.
