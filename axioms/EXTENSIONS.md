# Registro delle estensioni — roadmap del programma

Ogni struttura che non segue da `AX-POINT-001` da sola deve essere
introdotta qui come **estensione candidata**, con prerequisiti,
stato e punto di aggancio al canone. Nessuna estensione è "vera per
default": diventa parte del sistema solo quando è dichiarata,
formalizzata e verificata.

Stati: `PROPOSED` (in discussione) → `SPECIFIED` (formulazione
precisa) → `FORMALIZED` (kernel-checked) → `ACTIVE` (usata dal
motore). `REJECTED`/`SUPERSEDED` chiudono la voce.

## Mappa dei livelli

| Livello | Contenuto | Estensioni |
|---|---|---|
| 0 | `∃ x ∈ U : Point(x)` | AX-POINT-001 (fatto) |
| 0.5 | distinzione `x=y ∨ x≠y` | AX-IDENTITY-002 (logica, fatto) |
| 1 | Geometria: assi, incidenza, coordinate, distanza | EXT-GEOM-001… |
| 2 | Relatività: tempo, evento, spazio-tempo, Lorentz | EXT-REL-001… |
| 3 | Multiscala: sfere, sezioni, proiezioni, frattali | EXT-SCALE-001… (POM-001) |
| 4 | Domini numerici e quantizzazione | `NUMERIC_DOMAINS.md` |

Catena candidata del "primo grande teorema" — vedi
`research/HIERARCHICAL_SPACETIME_CONSTRUCTION.md`:

```
Punti → Identità → Distanza → Tempo → Evento → Spazio-tempo
      → Lorentz → Geometria multiscala
```

## Estensioni proposte

### EXT-GEOM-001 — Struttura di incidenza
- **Prerequisiti**: `point`, `set-theory`
- **Contenuto**: nozioni di retta/piano, relazione di incidenza
  `I(p,l)`, eventuale parallelismo.
- **Stato**: PROPOSED — da confrontare con i linguaggi di Hilbert
  e Tarski (vedi `axioms/AX-POINT-001.md`, precedenti).
- **Vincolo**: non deve incorporare di nascosto metrica o
  dimensione.

### EXT-GEOM-002 — Coordinate cartesiane e origine
- **Prerequisiti**: EXT-GEOM-001, `euclidean-plane`/`affine-space`
- **Contenuto**: scelta di assi indipendenti, intersezione comune
  come origine `O`, coordinate `(x,y,z)`, distance euclidea.
- **Stato**: PROPOSED.
- **Nota**: la sfera `x²+y²+z²=r²` è derivata *dopo* la metrica,
  non prima.

### EXT-REL-001 — Spazio di Minkowski
- **Prerequisiti**: EXT-GEOM-002, `real-field`, `smooth-manifold`
- **Contenuto**: eventi `P=(ct,x,y,z)`, intervallo
  `s²=c²Δt²−Δx²−Δy²−Δz²`, nozione di tipo temporale/spazialluce.
- **Stato**: PROPOSED — da collocare al livello 2, prima di
  eventuali strutture curvate (Kerr, gola PSU–Anti-Twin del
  repository).
- **Vincolo**: la sfera spaziale `x²+y²+z²=r²` a tempo costante
  non è una sfera euclidea 4-dimensionale né un'ipersuperficie
  di tipo Minkowski: sono oggetti distinti.

### EXT-REL-002 — Gruppo di Lorentz e osservatori
- **Prerequisiti**: EXT-REL-001
- **Contenuto**: trasformazioni di Lorentz, rapidità, invarianza
  dell'intervallo; sistemi di riferimento dei osservatori.
- **Stato**: PROPOSED.
- **Domanda aperta**: una struttura frattale locale dello
  spazio-tempo può essere compatibile con l'invarianza di Lorentz?
  Problema matematico/fisico **aperto** — non una proprietà
  dimostrata. Va affrontato come congettura da verificare, con
  possibili rotture di simmetria dichiarate (es. discrezione,
  anisotropia di scala).

### EXT-SCALE-001 — POM-001, osservabilità multiscala
- **Prerequisiti**: EXT-GEOM-002 (metrica), nozione di limite
- **Contenuto**: successioni di osservazioni locali centrate su un
  punto/evento, a scale `r_n=r_0λ^{-n}`; classificazione
  autosimilarità esatta/approssimata/statistica/assente.
- **Stato**: PROPOSED — vedi `axioms/POM-001.md`.
- **Estensione spazio-temporale**: `ℳ(P,r,Λ)` con `Λ`
  trasformazione di Lorentz — da specificare dopo EXT-REL-002.

### EXT-MASS-001 — Baricentro e risposta al gradiente
- **Prerequisiti**: spazio affine euclideo, misura positiva con
  massa finita e momenti richiesti; per il gradiente, potenziale
  differenziabile e integrabilità.
- **Contenuto**: legge esatta dei landmark pesati
  `pᵢ(τ) ∝ aᵢ exp(τ g·vᵢ)`,
  `c=Σᵢpᵢvᵢ`, `Σ=Σᵢpᵢ(vᵢ−c)(vᵢ−c)ᵀ` e
  `dc/dτ = Σg`; generatrice
  `∇log Z=c`, `∇²log Z=Σ`.
- **Stato**: SPECIFIED — identità finite esatte dimostrate
  analiticamente in `axioms/BARYCENTER-GRADIENT-001.md`;
  non ancora dichiarate kernel-checked.
- **Uso fisico**: il Sole è il sistema di riferimento per
  discretizzare la distribuzione di massa/landmark e studiare
  la risposta a un gradiente efficace. La riponderazione dei
  landmark non equivale automaticamente a una redistribuzione
  materiale della massa solare.
- **Vincolo fondazionale**: non è conseguenza di AX-POINT-001;
  richiede struttura affine, misura e gradiente.

### EXT-SCALE-002 — Rami geometrico e logico separati
- **Contenuto**: il ramo geometrico (sfere, scala, frattali) e il
  ramo logico (ricorsione, rappresentabilità, incompletezza)
  restano distinti finché non esiste un ponte formale.
- **Stato**: PRINCIPIO — nessun ponte assunto.
- **Domanda aperta**: esiste una struttura multiscala che codifica
  e risolve classi di problemi indecidibili? Da trattare come
  teorema da dimostrare, non come presupposto.

## Regole

1. Un'estensione entra in `ACTIVE` solo dopo formalizzazione
   kernel-checked e registrazione nel canone/dipendenze.
2. Le domande aperte restano `OPEN` finché non esiste dimostrazione
   o controesempio.
3. Nessuna estensione può modificare retroattivamente
   AX-POINT-001: l'assioma resta `∃ x ∈ U : Point(x)`.


## Mappa D1–D6 — livelli geometrici, fisici e osservativi

Il dossier docs/research/SIX_LEVEL_GEOMETRIC_INFORMATIONAL_FRAMEWORK.md esplicita una convenzione a sei livelli. Questa mappa è una **organizzazione di ricerca**, non una nuova sequenza di assiomi già attivi.

| Livello | Contenuto | Prerequisito / stato |
|---|---|---|
| Fondazione | AX-POINT-001: esistenza di almeno un punto | Attivo; non implica pluralità o dimensione |
| D1 | Retta affine / una dimensione spaziale | Richiede almeno due punti distinti e struttura affine |
| D2 | Piano affine / due dimensioni spaziali | Richiede due direzioni indipendenti |
| D3 | Spazio affine tridimensionale | Richiede tre direzioni indipendenti; metrica da aggiungere |
| D4 | Tempo e spazio-tempo lorentziano | Estensione relativistica con metrica e causalità |
| D5 | Campo elettromagnetico, luce e propagazione | Campo sullo spazio-tempo; non è una coordinata extra standard |
| D6 | Proiezione, misura e rappresentazione | Operatore di osservazione/problema inverso; non è una coordinata extra standard |

D5 e D6 sono per ora livelli funzionali. Un'eventuale interpretazione come quinta e sesta coordinata geometrica richiede una costruzione separata di fibre, carte, transizioni e metrica. Non si aggiungono implicitamente a EXT-REL-001.

La relazione modello è \(\mathcal O_\theta=\Pi_\theta\circ\mathcal T\), con \(\mathcal T\) che descrive generazione/trasporto del segnale e \(\Pi_\theta\) l'acquisizione dipendente dall'osservatore. La ricostruibilità va verificata tramite nucleo, rango, identificabilità e stabilità.

La connessione con Q6, in particolare la decomposizione \(64=1+7+7+49\) e l'ipotesi dei due canali binoculari, resta **OPEN**. Il dossier binoculare esistente contiene anche una struttura 6+7/42 distinta: non fonderle senza una mappa certificata.
