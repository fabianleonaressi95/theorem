# Campionamento → Q6: mappa di discretizzazione esplicita — PR #1364

Script: `scripts/audit_sampling_q6_map.py` →
`audits/SAMPLING_Q6_MAP.json`.

## La mappa (prima costruzione esplicita del ponte discreto)

Ogni occhio divide il campo visivo in **8 zone** (4 bande di
deviazione orizzontale × segno, con folding verticale); la
coppia di zone attivate `(zone_L, zone_R) ∈ {0..7}²` **è** lo
stato Q6 in T×T.

## Risultati

- **Suriettività**: tutti i 64 stati raggiunti su 20000 punti
  scenici casuali; 0 malformati.
- **Significato settoriale percettivo**:

| Settore | Significato |
|---------|-------------|
| 1 | `(0,0)`: zone corrispondenti → **candidata fusione** |
| 7_L | solo occhio sinistro deviato → **soppressione/dominanza** |
| 7_R | solo destro → simmetrico |
| 49 | entrambi deviati → **interazione binoculare = stereopsi** |

- **Controllo monoculare**: con un occhio solo sono raggiungibili
  solo {1, 7_L} — il settore 49 (informazione stereoscopica)
  è **inaccessibile monocularmente**, coerente con il
  meccanismo della disparità.
- **Coerenza Panum** (il risultato forte): punti entro la
  banda |δ|≤0.02 hanno tasso di `zone_L == zone_R` = **0.948**;
  punti lontani dall'orottero = **0.277**. Le zone
  "corrispondenti" si allineano esattamente dove la fusione
  è attesa — la mappa discreta rispetta la geometria continua.

## Stato

La mappa **esiste ed è verificata**; la regola delle 8 zone è
una scelta fra molte — la canonicalità resta OPEN (collegata
a M8/Zeckendorf: servirebbe una zone-rule motivata
algebricamente, non solo percettivamente).
