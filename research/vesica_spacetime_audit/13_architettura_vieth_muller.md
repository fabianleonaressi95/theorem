# Architettura corretta della presentazione — da Vieth–Müller a Q6

**Stato: ponte continuo VERIFICATO** —
`scripts/audit_binocular_bridge.py` → `audits/BINOCULAR_VIETH_MULLER_BRIDGE.json`.
Il ponte discreto resta un problema di modellazione aperto.

## La correzione architetturale

La sequenza corretta **non** è `Vesica → Eisenstein → Q6`.
È:

```
geometria bicircolare
  → geometria binoculare di Vieth–Müller
  → ricostruzione ottica (operatori)
  → campionamento e rappresentazione modale
  → riduzione combinatoria
  → strutture discrete e Q6
```

La Vesica e Eisenstein formano un **ramo geometrico-algebrico
parallelo** (invarianti metrici, √3, ciclotomia) che può
interagire con il ramo binoculare attraverso costruzioni
bicircolari — ma non è il ponte.

## Tre livelli epistemici (da mantenere separati)

| Livello | Contenuto | Stato |
|---------|-----------|-------|
| Geometria della configurazione | due centri, raggi, luoghi | verificato |
| Geometria della percezione | corrispondenza retinica, disparità, Panum | modello standard + verifiche numeriche |
| Struttura discreta | campionamento, coefficienti, Q6 | esatta come algebra; identificazione con la visione biologica = ipotesi |

## Risultati del bridge audit

1. **Convergenza** `θ = 2 arctan(b/2D)`: EXACT (errore 4e-16).
2. **Cerchio di Vieth–Müller**: il cerchio per E_L, E_R, F
   (centro (0,0,1.97), raggio 2.03 per b=1,D=4) è il luogo a
   **disparità nulla** sull'arco frontale: |δ| < 2.2e-16;
   fuori dal cerchio δ ≠ 0. L'arco posteriore è degenere
   (dietro gli occhi) — va escluso esplicitamente.
3. **Area di Panum**: |δ| ≤ 0.02 rad è una **banda anulare**
   attorno all'orottero (1300/14641 punti griglia, contiene
   l'orottero) — tolleranza percettiva, non il luogo ideale.
   Distinzione VM/Panum da rendere esplicita in presentazione.
4. **Triangolazione**: (α_L, α_R) → P esatta, errore max
   2.9e-14 su 200 punti casuali. La ricostruzione da due
   angoli è determinata dal baseline.
5. **Fusione**: `w_L·mis_L + w_R·mis_R`, `w_L+w_R=1` — unica
   combinazione convessa, esatta per costruzione.
6. **Zernike**: conteggi per ordine radiale `n≤N`: 3,6,10,15,21
   — nessun 7 naturale (conferma #1346).

## Il modello operatore

```
Î_L = H_L Ê,   Î_R = H_R Ê
Ê_rec = R_L Î_L + R_R Î_R = (R_L H_L + R_R H_R) Ê
condizione ideale:  R_L H_L + R_R H_R = I
```

La triangolazione esatta supporta il modello come **modello
matematico verificabile**; non si afferma che il cervello
realizzi esattamente questa fusione lineare.

## Le 10 tavole (ordine corretto)

| # | Contenuto | Funzione |
|---|-----------|----------|
| 1 | Due occhi, baseline, fissazione | geometria di base |
| 2 | Cerchio di Vieth–Müller | luogo ideale (arco frontale) |
| 3 | Disparità e Panum | ideale vs tolleranza |
| 4 | Triangolazione dei raggi | due immagini → un punto |
| 5 | Vesica vs configurazione bicircolare | confronto senza identificazione |
| 6 | Proiezioni H_L,H_R e ricostruzione | ponte operatore |
| 7 | Retina e mosaico coni | campionamento |
| 8 | Zernike e coefficienti | scena → dati |
| 9 | Riduzione combinatoria | discretizzazione |
| 10 | Q6: 1+7+7+49 | struttura discreta |

**Nota per la generazione grafica**: la Vesica e l'orottero
di Vieth–Müller vanno disegnati come oggetti distinti; le
relazioni geometriche solo dove definite. La Vesica è una
regione di intersezione di due dischi; l'orottero è un luogo
di corrispondenza — non sono lo stesso oggetto.

## Tesi per Baldi

> La geometria della Vesica Piscis e quella binoculare di
> Vieth–Müller appartengono a un programma comune di studio
> delle configurazioni bicircolari. La geometria binoculare
> consente il passaggio dalla configurazione ideale alla
> ricostruzione dello spazio mediante due proiezioni. Il
> campionamento e la rappresentazione modale introducono una
> riduzione discreta dell'informazione, studiabile attraverso
> decomposizioni tensoriali come Q6. Il problema scientifico è
> dimostrare quali strutture sono preservate in ciascun
> passaggio.

## Stato dei ponti

| Ponte | Stato |
|-------|-------|
| geometria → disparità/orottero | **VERIFICATO** |
| triangolazione → ricostruzione | **VERIFICATO** (esatto) |
| operatori R_LH_L+R_RH_R=I | modello supportato, non dimostrato per il cervello |
| campionamento → Q6 | **APERTO** — serve mappa di discretizzazione esplicita (M8/Zeckendorf) |
| Vesica/Eisenstein ↔ binoculare | ramo parallelo, isomorfismo non presupposto |
