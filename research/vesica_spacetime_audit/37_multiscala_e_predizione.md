# Raffinamento multiscala e predizione — esperimento

Script: `scripts/audit_q6_multiscale_dynamics.py` →
`audits/Q6_MULTISCALE.json`.

## Disegno

Soglie derivate da φ (sezione aurea) e ψ (sezione
superaurea) — **non adattate ai dati**:
- L0: 4 bande → 8 zone/occhio → 64 stati (certificato)
- L1: suddivisione con rapporto 1/φ → 16 zone → 256 stati
- L2: ulteriore con ψ → 28 zone → 784 stati

Stessa struttura `zone = band*2 + sign(v)` a ogni livello.

## Risultati

| Livello | Stati | Self-loop | MI(q;fase) | Pred B | Pred su cambi |
|---------|-------|-----------|------------|--------|----------------|
| L0 (64) | 5 | 99.7% | 0.20 | 98.4% | **14.3%** |
| L1 (256) | 7 | 99.5% | 0.21 | 60.9% | 9.1% |
| L2 (784) | 8 | 99.5% | 0.20 | 96.7% | 9.1% |

Baseline persistenza su B: ~99.4–99.7% — **il predittore
Markov non batte "resta nello stesso stato"** e sui
cambiamenti reali azzecca ~10–14% (vicino al caso).

## Tre ipotesi sul 7_L mancante (T3)

| Ipotesi | Test | Esito |
|---------|------|-------|
| H1 dinamica | traiettoria mirror (y,z invertiti) | ancora nessun 7_L → **non è lanci di lancio** |
| H2 geometria | eye-swap | nessun effetto (simmetrico) |
| H3 campionamento | copertura stati | **confermata**: ~8% degli stati visitati — la famiglia di traiettorie è troppo povera |

## Conclusione onesta

1. **Raffinare con φ/ψ non aiuta la predizione**: più
   stati → matrici più sparse → peggio, non meglio.
   La geometria aurea fornisce una scala elegante ma
   non una legge dinamica.
2. **La predizione Q6 fallisce contro la persistenza**:
   serve stato aumentato (posizione+velocità+spin) —
   una posizione discreta da sola non è uno stato
   dinamico sufficiente (come anticipato).
3. **Il 7_L mancante è un problema di campionamento**,
   non di geometria: servono traiettorie più diverse.

La lezione: **Q6 descrive configurazioni, non ancora
dinamica**. Il ponte funziona come codifica percettiva;
per la previsione serve o uno stato continuo sottostante
o una codifica delle *variazioni*, non delle posizioni.
