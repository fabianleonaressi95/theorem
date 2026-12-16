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
