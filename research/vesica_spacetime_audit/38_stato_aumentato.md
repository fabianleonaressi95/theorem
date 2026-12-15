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
