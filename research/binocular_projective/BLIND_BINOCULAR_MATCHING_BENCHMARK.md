# Benchmark di matching binoculare cieco: epipolarità e orientazione locale

**Stato:** NUMERIC_SYNTHETIC. Non è una validazione su immagini reali né una prova fisiologica.

## Domanda

L'associazione orientazionale locale aggiunge informazione al matching geometrico binoculare quando l'ordine dei punti è ignoto? Il test precedente di denoising passava ai modelli l'adiacenza ciclica della conica; questo benchmark elimina tale informazione.

## Protocollo riproducibile

- 48 punti campionati su un'ellisse planare inclinata nello spazio, con profondità variabile.
- Due camere pinhole calibrate, parallele, baseline 12 cm.
- Coordinate angolari/proiettive normalizzate con rumore gaussiano indipendente.
- La vista destra subisce occlusione casuale, aggiunta di punti estranei e permutazione casuale.
- Nessun matcher riceve ordine ciclico, indice del punto, corrispondenza vera o omografia del piano.
- 40 semi, rumore coordinate 0.0015, occlusione 20%, 12 distrattori.

### Modelli

**A — disparità soltanto.** Usa la disparità orizzontale e un intervallo plausibile di profondità; non usa residuo epipolare verticale.

**B — geometria calibrata.** Usa positività e intervallo di profondità, residuo epipolare per camere parallele e un prior debole sulla profondità.

**C — geometria + orientazione.** Usa gli stessi vincoli di B e aggiunge la compatibilità tra tangenti locali non orientate, stimate separatamente in ciascuna immagine mediante PCA dei sei vicini più prossimi. Non usa l'ordine dei punti.

L'assegnazione finale è greedy uno-a-uno sui costi ordinati globalmente. Le corrispondenze vere vengono consultate soltanto dopo l'assegnazione, per calcolare le metriche.

## Risultato del run di riferimento

40 semi, 48 punti per conica:

| Modello | Precisione | Recall | F1 | Veri abbinamenti medi | Falsi abbinamenti medi |
|---|---:|---:|---:|---:|---:|
| A: disparità | 0.6227 | 0.7151 | 0.6655 | 27.10 | 16.40 |
| B: epipolare | 0.9136 | 0.7808 | 0.8412 | 29.60 | 2.80 |
| C: epipolare + orientazione | 0.9247 | 0.7871 | 0.8495 | 29.85 | 2.425 |

Nel run fissato, B migliora nettamente A. C supera B di circa 0.0083 in F1 assoluto (circa 0.99% relativo) e riduce i falsi abbinamenti medi di circa 0.375 per seme. Il guadagno orientazionale è piccolo e dipendente dai parametri: non va presentato come risultato generale.

## Interpretazione corretta

1. Il vincolo epipolare calibrato è il principale contributo in questa configurazione.
2. La tangente locale aggiunge un segnale discriminante modesto nel run di riferimento.
3. Il benchmark precedente con adiacenza nota e questo benchmark cieco misurano compiti diversi: denoising geometrico contro associazione.
4. Pascal non è usato nel matcher. Il teorema di Pascal è un controllo globale di incidenza per sei punti correttamente identificati su una conica; da solo non seleziona le corrispondenze.
5. C è un surrogato di associazione orientazionale, non il kernel originale né la PDE di Citti–Sarti.

## Limiti e prossimi controlli

- Camere parallele calibrate; una sola conica planare inclinata.
- Nessun descrittore fotometrico, clutter multi-oggetto, distorsione ottica o calibrazione da immagini.
- La PCA locale può fallire vicino a occlusioni, estremi e distrattori.
- Assegnazione greedy: non è un solver globale ottimo di graph matching.
- Mancano ablation dell'orientazione, sweep di rumore/occlusione/distrattori, camere convergenti e confronto con omografia nota come upper bound.
- La covarianza di Panum non è coinvolta: il matching geometrico deve precedere il gate psicofisico.

## Riproduzione

`python scripts/audits/binocular_blind_matching_benchmark.py`

`python -m unittest tests.test_binocular_blind_matching_benchmark -v`

I test sono stati aggiunti; il loro superamento va dichiarato soltanto dopo un workflow CI associato a questo commit.
