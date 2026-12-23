# Da dinamica continua a dinamica discreta Q6 — PR #1391

Script: `scripts/audit_q6_dynamics_bridge.py` →
`audits/Q6_DYNAMICS_BRIDGE.json`.

## La mappa Φ — senza coefficienti arbitrari

Ogni istante della traiettoria B0–B4 viene osservato
da due occhi (baseline 0.065 m, altezza 1.6 m):
deviazione angolare `(h,v)` per occhio → **stesse**
zone certificates del mapa zona→T (PR #1384) →
coppia `(z_L,z_R)` → stato Q6 ∈ {0,…,63}.

Nessun parametro nuovo: solo la geometria pinhole e le
soglie di zona già verificate.

## Cosa la verifica ha trovato — onestamente

| Check | Esito |
|-------|-------|
| Φ definita | **SÌ** — esatta, senza coefficienti liberi |
| Partizione 1+7+7+49 | Esplorata **parzialmente**: solo settori 1 e 49; **7_L mai visitato** |
| Stati visitati | **5–7 su 64** (~8–11%) — la traiettoria resta in poche celle |
| Self-loop | **99.7%** a dt=2ms — la dinamica è lenta rispetto alla quantizzazione |
| MI(q; fase su/giù) | **0.20–0.27 bit** — informazione dinamica debole |
| Dipendenza da dt | self-loop 99.7%→95% a dt=50ms; transizioni distinte 9→5 |
| Reversibilità | quasi simmetrica (L1=0.001) — bias temporale minimo |
| Hold-out A vs B | occupazione settori diversa (L1=0.39) — la sequenza Q6 **distingue** le traiettorie |

## Il risultato scientifico

**Il ponte esiste e funziona a livello di codifica**:
la traiettoria continua produce una sequenza Q6 che
(1) esplora la partizione, (2) distingue traiettorie
diverse, (3) ha struttura di transizione misurabile.

**Ma la risoluzione è il collo di bottiglia**: 5–7 stati
su 64 significano che la quantizzazione a 8 zone è troppo
grossa per la dinamica fine — lo stesso limite trovato
per la stereoacuità (settore 49 = 0.24 bit di disparità).
La traiettoria "vive" in una manciata di celle: Q6
cattura la posizione grossolana, non l'evoluzione.

## Cosa resta OPEN

- **Predizione**: la matrice di transizione Q6 non è
  ancora usata per *predire* q(t+Δt) — è descrittiva,
  non predittiva
- **Scala corretta**: serve una quantizzazione più fine
  (più zone, o celle adattive) per risolvere la dinamica
- **Confronto diretto**: accuratezza predittiva Q6 vs
  modello continuo B0–B4 non ancora misurata

La catena è ora completa *come codifica*: mondo →
percezione → Q6 → sequenza temporale. Il passo successivo
naturale è rendere la sequenza **predittiva**, non solo
descrittiva.
