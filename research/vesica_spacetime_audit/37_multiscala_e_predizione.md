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
# Raffinamento multiscala e predizione — audit corretto

Script: `scripts/audit_q6_multiscale_dynamics.py` → `audits/Q6_MULTISCALE.json`.

## Disegno e cardinalità

Le soglie L0 sono mantenute. L1 divide tutte le bande L0 usando il rapporto φ. L2 ora raffina **tutte le bande L1** sul dominio completo `[0,π/2]`, reinserendo esplicitamente gli estremi del dominio.

| Livello | Bande per occhio | Zone per occhio | Stati di coppia |
|---|---:|---:|---:|
| L0 | 4 | 8 | 64 |
| L1 | 8 | 16 | 256 |
| L2 | 16 | 32 | 1024 |

La versione precedente dichiarava L2=784, ma la costruzione effettiva non preservava il dominio completo e la cardinalità dichiarata non corrispondeva al numero di soglie. Il nuovo L2 è una raffinazione annidata esplicita, ma cambia il livello rispetto alla precedente simulazione: i risultati L2 qui sotto sono ricalcolati e non vanno confrontati come se fossero lo stesso esperimento.

## Risultati ricalcolati

| Livello | Stati visitati A | Copertura reale | Self-loop A | Predizione B | Persistenza B | Accuratezza sui cambi |
|---|---:|---:|---:|---:|---:|---:|
| L0 (64) | 5 | 7.8125% | 99.67% | 98.40% | 99.60% | 14.29% (7 cambi) |
| L1 (256) | 7 | 2.7344% | 99.53% | 60.86% | 99.37% | 9.09% (11 cambi) |
| L2 (1024) | 10 | 0.9766% | 99.33% | 0.057% | 99.20% | 7.14% (14 cambi) |

La copertura usa ora il denominatore effettivo del livello (64, 256, 1024), non 64 per tutti. La persistenza supera il predittore Markov a tutti i livelli. Le accuratezze globali sono dominate dai self-loop; per valutare la previsione dinamica è più informativa la metrica condizionata ai cambi, che resta bassa nel protocollo testato.

## Audit di 7_L / 7_R ed eye-swap

Le etichette 7_L e 7_R sono ora conteggiate separatamente. La traiettoria A centrata è simmetrica: entrambi i settori sono nulli, quindi il suo eye-swap non era un test discriminante.

Sulla traiettoria B asimmetrica:
- prima dello scambio: `7_R = 1.3135%`, `7_L = 0%`;
- dopo lo scambio degli occhi: `7_L = 1.3135%`, `7_R = 0%`;
- i settori 1 e 49 restano invariati;
- residuo massimo del controllo di scambio: 0.

Questo verifica la covarianza delle **etichette** sotto permutazione degli occhi. Non dimostra un'asimmetria fisiologica né una dinamica biologica. Il test di scambio ora è esplicito e non confonde più le due classi 7.

## Conclusione epistemica

1. Il raffinamento aumenta la cardinalità da 64 a 256 a 1024, mentre la copertura della singola traiettoria diminuisce.
2. Nel protocollo sintetico, il predittore Markov non supera la persistenza; sui cambi effettivi ottiene 14.29%, 9.09% e 7.14%.
3. L'eye-swap scambia esattamente 7_L e 7_R nella traiettoria asimmetrica B: è un controllo di coerenza della codifica.
4. Le soglie φ/ψ sono scelte geometriche del modello, non una legge dinamica dimostrata.
5. Il risultato è NUMERIC e circoscritto alle traiettorie, parametri, passo temporale e quantizzazione implementati. Non autorizza una conclusione universale sulla capacità predittiva di Q6.
