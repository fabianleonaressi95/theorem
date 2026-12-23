# Stabilità dell'accoppiamento Q6 — replicazione semi + ablazione

Script: `scripts/audit_q6_coupling_seed_ablation.py` →
`audits/Q6_COUPLING_SEED_ABLATION.json`.
Estende #1401 (ensemble LHS 100×10, seed 20261215).

## Parte 1 — Replicazione dei semi

Stesso ensemble, semi indipendenti {20261215, 20261216,
20261217}, 100 traiettorie ciascuno:

| Metrica | Media per seed | CI95 si sovrappongono? |
|---------|----------------|------------------------|
| L2 single-eye rate | 1.029% / 1.026% / 1.024% | **sì, tutti** |
| L4 single-eye rate | 1.856% / 1.863% / 1.844% | **sì, tutti** |
| ANOVA nonzero V_L | 13.7% / 13.7% / 13.8% | sì |
| ANOVA nonzero V_M | 64.2% / 64.1% / 63.9% | sì |
| corr Δh_L,R | 0.954 / 0.968 / 0.952 | sì |

**Il risultato dell'ensemble non è un accidente del
singolo disegno LHS**: tutti i CI bootstrap si
sovrappongono su tutte le metriche chiave. La
replicazione multi-seme chiude il caveat «un solo
disegno, un solo seed» lasciato aperto in #1401.

## Parte 2 — Ablazione mirata (dose-risposta)

La scansione Pearson di #1401 suggeriva `vz0` (r≈−0.64)
e `right_eye_dy` (r≈+0.22). Correlazioni descrittive →
sostituite da curve dose-risposta: parametro ablato
fissato per livello, altri 9 via LHS, 25 traiettorie
per livello.

### vz0 (7 livelli, 5→11 m/s) — effetto forte e monotono

| vz0 | L2 mono-occhio | L4 mono-occhio |
|-----|----------------|----------------|
| 5.0 | **1.45%** | **2.45%** |
| 7.0 | 1.11% | 2.00% |
| 9.0 | 0.94% | 1.70% |
| 11.0 | **0.72%** | **1.37%** |

Pearson livello-vs-media = **−0.99**, fold-change ≈2.0.
La velocità verticale iniziale è il **predittore
dominante** del tasso di eventi mono-occhio: lanci più
lenti → traiettoria più lunga nella regione dei bordi
di banda → più straddle differenziale fra gli occhi.

### right_eye_dy (5 livelli, ±1cm) — effetto nullo

Fold-change 1.06, andamento non monotono (0.102–0.109%
L2): la correlazione +0.22 di #1401 era **confondata**
dalle altre variabili LHS. Lo spostamento orizzontale
dell'occhio destro non controlla il fenomeno.

### right_eye_dz (5 livelli, ±3cm) — effetto non monotono

Andamento a U sul valore assoluto: minimo a dz=0
(0.70%), massimi agli estremi (1.13–1.15%), fold 1.64
ma Pearson≈0.04. Candidato: conta |asimmmetria
verticale|, non il segno — coerente con l'ipotesi che
lo shifting di v_R rispetto a v_L favorisca gli
eventi differenziali.

## Conclusione

1. **Stabilità confermata su 3 semi**: le stime
   dell'ensemble #1401 non dipendono dal disegno LHS.
2. **La sensibilità ha un'unica sorgente forte**:
   `vz0` produce una dose-risposta pulita (−0.99,
   ~2×); le asimmetrie oculari sono deboli o
   non monotone — la correlazione iniziale era
   artefatto di confondimento LHS.
3. Il fenomeno dei settori mono-occhio è quindi
   **controllabile e interpretabile**: dipende dalla
   dinamica della traiettoria (tempo di permanenza
   vicino ai bordi), non da una proprietà fissa
   dell'osservatore.

Status: **STABILE SU 3 SEMI — SENSIBILITÀ
DOMINATA DA vz0; asimmetrie oculari secondarie**.
