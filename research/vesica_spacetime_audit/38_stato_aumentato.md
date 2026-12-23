# Stato aumentato Q6 — la predizione non migliora

Script: `scripts/audit_q6_augmented_state.py` →
`audits/Q6_AUGMENTED_STATE.json`.

## Gerarchia testata

| Livello | Stato | Spazio |
|---------|-------|--------|
| S0 | q6 (posizione) | 64 |
| S1 | q6 ⊗ direzione v̂ (8 ottanti) | 512 |
| S2 | q6 ⊗ (v̂, fascia velocità, fascia spin) | 2048 |
| S3 | S1 con storia a 2 passi | ~33k |

Binari di velocità/spin fissati a priori (5/10/20 m/s,
10/25/50 rad/s) — nessun fitting.

## Risultato — negativo e netto

| Livello | Stati A→B | Acc | Persistenza | Acc su cambi |
|---------|-----------|-----|-------------|--------------|
| S0 | 5→7 | 98.4% | 99.6% | 0% |
| S1 | 8→9 | **0%** | 99.5% | 0% |
| S2 | 9→10 | 96.7% | 99.5% | 0% |
| S3 | 13→16 | **0%** | 99.1% | 0% |

## Perché fallisce — la diagnosi corretta

L'aumentazione di stato **peggiora** la predizione, e il
motivo è strutturale: ogni stato aumentato è visitato
**una sola volta**. La traiettoria è una passeggiata
auto-evitante nello spazio degli stati, non un sistema
ricorrente. Non c'è struttura da imparare: la matrice di
transizione è quasi tutta su stati mai visti.

**La conclusione è più profonda del previsto**: il
problema non è "manca velocità nello stato" — è che la
dinamica del pallone, a questa scala di quantizzazione,
non ha ricorrenza. Serve o un sistema dinamico che
*torni* negli stessi stati (orbite, urti ripetuti,
regimi stazionari) o una codifica delle **variazioni**
(Δq), non delle posizioni.

## Cosa questo dice alla conferenza

Le "livelli di stato" del pensiero mandelbrotiano
possono essere formalizzati, ma la verifica mostra che
la gerarchia giusta non è *più* stato — è *diverso*
stato: dalle posizioni alle transizioni, dalle
transizioni ai regimi. Un pallone in volo libero non
ripete mai la stessa configurazione; un pallone in un
regime (pallacanestro, urto-rimbalzo periodico) sì.
# Stato aumentato Q6 — audit corretto di cardinalità e ricorrenza

Script: `scripts/audit_q6_augmented_state.py` → `audits/Q6_AUGMENTED_STATE.json`.

## Gerarchia effettivamente implementata

| Livello | Definizione | Spazio |
|---|---|---:|
| S0 | coppia di zone Q6 | 64 |
| S1 | Q6 × ottante della velocità (3 bit di segno) | 512 |
| S2 | Q6 × direzione × fascia velocità × fascia spin | 8192 |
| S3 | q_t × (vdir_t, vdir_{t-1}) | 4096 |

La versione precedente chiamava S2 il prodotto `q × (v_dir × speed × spin)`, ma il codice ometteva `v_dir` e implementava soltanto `q × speed × spin = 1024`. La codifica è stata corretta per includere tutti i fattori dichiarati.

S3 non è il prodotto completo `S1_t × S1_{t-1}`: è una storia compressa che conserva la configurazione Q6 corrente e gli ottanti di velocità corrente e precedente. Il suo spazio effettivo è quindi `64×8×8=4096`, non 32768 né 512².

## Risultati ricalcolati

| Livello | Stati A→B osservati | Spazio | Copertura A/B | Acc. Markov | Persistenza | Acc. sui cambi |
|---|---:|---:|---:|---:|---:|---:|
| S0 | 5→7 | 64 | 7.81% / 10.94% | 98.40% | 99.60% | 0% (7) |
| S1 | 8→9 | 512 | 1.56% / 1.76% | 0% | 99.54% | 0% (8) |
| S2 | 11→11 | 8192 | 0.134% / 0.134% | 0% | 99.43% | 0% (10) |
| S3 | 9→10 | 4096 | 0.220% / 0.244% | 0% | 99.49% | 0% (9) |

La probabilità di transizione usa ora smoothing di Dirichlet `alpha=0.5` scalato per la cardinalità effettiva del rispettivo spazio, non una costante 64 per tutti i livelli.

## Certificato di ricorrenza

La precedente affermazione «ogni stato aumentato è visitato una sola volta» è **falsa** per queste traiettorie. I conteggi per stato mostrano ripetizioni in tutti i livelli:

| Livello | Massimo visite singolo stato A/B | Stati ripetuti A/B | Stati visitati una sola volta A/B |
|---|---:|---:|---:|
| S0 | 843 / 1081 | 4 / 5 | 1 / 2 |
| S1 | 626 / 1053 | 5 / 7 | 3 / 2 |
| S2 | 439 / 541 | 8 / 9 | 3 / 2 |
| S3 | 626 / 1053 | 5 / 7 | 4 / 3 |

Quindi non è corretto descrivere le traiettorie come passeggiate auto-evitanti nello spazio degli stati. Il finding sostenibile è diverso: **la copertura dello spazio aumentato è estremamente bassa**, mentre alcuni stati vengono visitati ripetutamente. La ricorrenza esiste, ma la matrice di transizione appresa su A non generalizza a B nel protocollo testato.

## Conclusione epistemica

1. Aggiungere variabili aumenta drasticamente lo spazio di stato e riduce la copertura osservata.
2. In questo hold-out sintetico, il predittore Markov non supera la persistenza a nessun livello.
3. L'accuratezza sui cambi è 0% nei conteggi pubblicati; i campioni di cambi sono pochi (7–10), quindi non è una stima generalizzabile della dinamica fisica.
4. Non si dimostra che Q6 sia intrinsecamente non predittivo: si mostra che questa scelta di traiettorie, quantizzazione, variabili e protocollo non ha prodotto generalizzazione.
5. Il risultato è NUMERIC e circoscritto. Per un test più forte servono ensemble di traiettorie indipendenti, più regimi dinamici e validazione rolling-origin o hold-out per condizioni iniziali.
