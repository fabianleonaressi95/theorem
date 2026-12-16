# Presentazione unificata per Baldi e Guadaugnuolo — audit trasversale di tutte le PR

Data: 2026-12-16. Oggetto: `testo_estratto.txt` (1058 righe, PARTE I–X +
CONCLUSIONI + APPENDICE) letto contro **tutte** le PR aperte che toccano
Q6, esagrammi, Hodge, occhi — più i rami Vesica Piscis, Vieth–Müller,
Minkowski, Fibonacci/Zeckendorf.

Legenda stati (convenzione del registro): `PROVED`, `EXACT_CERTIFICATE`,
`NUMERIC`, `CONDITIONAL`, `MODELLO DA VERIFICARE`, `OPEN`, `IPOTESI FISICA`.

## 1. Le PR rilevanti e che cosa certificano

### Catena Q6-occhi-dinamica (la parte nuova del programma)

| PR | Oggetto | Esito certificato |
|----|---------|-------------------|
| #1384 | Mappa zona→T (F₂³) | `EXACT_CERTIFICATE` biiezione 8 zone ↔ F₂³; esplorazione 32/64 stati |
| #1385 | MI canale S→Z₆₄ | `NUMERIC` I(S;Z)=3.02 bit; δ da sola 0.24 bit |
| #1390 | Ponte dinamica→Q6 | `NUMERIC` mappa Φ senza parametri; 5–7 stati/64; self-loop 99.7%; **predizione OPEN** |
| #1391 | Occhio sferico vs pinhole | `NUMERIC` >99.9% accordo stati Q6 — **la risoluzione è il collo di bottiglia, non la geometria oculare** |
| #1395 | Posizionamento soglie | `NUMERIC`+`CONDITIONAL`: posizionamento = scelta di copertura, non guadagno discriminativo; predizione su transizioni OPEN |
| #1397 | Stato esteso (q_t,Δq_t) | `EXACT_CERTIFICATE` codifica; `NUMERIC` nessun guadagno predittivo (~0.001 bit); partizione eventi ≠ ANOVA; Markov-2 OPEN |
| #1398 | Origine accoppiamento | `NUMERIC`: 7_L/7_R **popolabili**; vuoto della #1397 = artefatto di campionamento + risoluzione; ANIMA V_L=V_R≈11%, V_M≈76% |
| #1401 | Stabilità 100 traiettorie LHS | `NUMERIC`+bootstrap: L2 1.03%, L4 1.86%; ANOVA full stabile, condizionata variabile |
| #1402 | Sweep eccentricità | `NUMERIC`: eventi 7_L/7_R sensibili al segno di eccentricità laterale; max 3/traiettoria |
| #1403 | XYZ continuo vs zone | `EXACT_CERTIFICATE` triangolazione; `FALSE_NONINJECTIVE`: 20/64 coppie di zone, collisioni metriche |
| #1404 | Replicazione semi + ablazione | `NUMERIC`: 3 semi CI sovrapposti; `vz0` dominante monotono (−0.99); `right_eye_dy` piatto; `right_eye_dz` a U |

### Ramo sheaf/Hodge D6 (appena aperto)

| PR | Oggetto | Esito |
|----|---------|-------|
| #1406 | Disparità sferica esatta (log-map) | `EXACT_CERTIFICATE` feature intrinseca; nessun claim fisiologico |
| #1407 | Benchmark 4-vie feature×connessione | `NUMERIC` multi-seme; nessun vantaggio sheaf dimostrato |
| #1408 | Bochner–Weitzenböck a blocchi | `EXACT`/`PROVED`: F=0 banale per connessioni ortogonali di grado zero |
| #1409 | Sheaf non-ortogonale appresa | `NUMERIC`: **peggiora** l'errore (+0.002, IC>0) — non è un miglioramento |
| #1410 | Sheaf vincolata direction-shared, 5 semi | `NUMERIC`: batte la edgewise ma resta sotto grafo ordinario/sheaf ortogonale |
| #1413 | Ingestione GazeBaseVR | Protocollo `OPEN`: ingestion+quality audit, **nessun benchmark su dati reali ancora** |
| #1417 | Gram pesata Zernike emisfero | `EXACT_CERTIFICATE` in Q+Q·log2; transfer Q6 OPEN |
| #1418 | Laplaciano Galerkin Zernike | `EXACT_CERTIFICATE` matrici rigidità razionali; convergenza spettrale OPEN |
| #1419 | Masse di Hodge forme 0,1,2 | `EXACT_CERTIFICATE` masse esatte; complesso di Rham finito compatibile OPEN |

### Rami trasversali

| PR/note | Oggetto | Esito |
|---------|---------|-------|
| #1399 | Triangolo binoculare vs vesica | `EXACT`: triangolo generico non è vesica (r_L≠r_R per X≠0) |
| #1400 | Atlante PL boundary G1 | `EXACT` modello combinatorio **scelto**, non canonico; Y=#¹²⁹(S¹×S²) |
| #1414 | C60 cell complex nativo + sheaf | `EXACT` (60,90,32), Eulero=2; apprendimento binoculare OPEN |
| #1415 | Griglia celeste 64 celle equi-area | `EXACT` costruttiva; vedi docs D0–D6 |
| note 13 | Architettura Vieth–Müller | ponte continuo `VERIFICATO`; orottero δ=0 ESATTO; Panum = banda; modello operatore R_LH_L+R_RH_R=I |
| note 16 | Z[ζ₁₅] in C⁴, Minkowski | `EXACT_CERTIFICATE` covolume 70.3125, disc 1265625 — **ramo parallelo, non il ponte** |
| note 14/19/24 | Zeckendorf↔Q6 | mappe costruite ma **non canoniche**; tautologia scoperta; legge di gruppo non preservata; automa OPEN |
| note 07/08 + doc esagrammi | Fano/Tetraktys/settori topologici | chiarimenti esatti; k=0 solo per quel CSS a 192 edge, non no-go generale |
| #1349 (nota 04) | C60↔A₅ | `COSTRUITA`: azione regolare + biiezione esplicita, classi 1+15+20+24 |

## 2. Stato del deck claim-per-claim

### PARTE I — Punto e costruibilità: NIENTE DA CORREGGERE
Tutto `DIMOSTRATO` è corretto (metrica, ℝ³, costruibilità di φ/√3,
non-costruibilità di ψ grado 3). Coerente con note 02/03 del ramo
vesica_piscis.

### PARTE II — Vesica: NIENTE DA CORREGGERE
L=2√(R²−d²/4), L=√3R per d=R, corda≠altezza, sfera→cerchio di
sezione: tutto esatto. **Aggiunta richiesta**: la slide "ponte tra
vesica e sfera" è una corrispondenza di costruzione — va ribadito
che **la vesica non è la geometria della disparità** (v. sotto).

### PARTE III — Due occhi: **CORREZIONE STRUTTURALE RICHIESTA**
Il deck non menziona **Vieth–Müller**, che è il cuore certificato
della geometria binoculare (nota 13, `BINOCULAR_VIETH_MULLER_BRIDGE`):

- Il luogo a **disparità nulla** non è il solo punto F: è l'**orottero**
  — il cerchio per E_L, E_R, F (|δ|<2.2e-16 sull'arco frontale).
- La slide "δ cresce allontanandosi dal punto di fissazione" è vera
  solo **localmente**; globalmente δ=0 su tutto l'arco frontale VM.
- **Panum** (|δ|≤0.02 rad) è una **banda anulare di tolleranza**, non
  il luogo ideale: la slide attuale confonde i due concetti.
- `θ = 2 arctan(b/2D)` è `EXACT` (errore 4e-16).
- Nuovo (PR #1399): il triangolo binoculare **generico non è una
  vesica** — per target eccentrico r_L≠r_R. La vesica classica
  richiede R=B. La slide "Vesica come modello della stereopsi" va
  marcata come sovrapposizione geometrica parziale, non identità.
- Dominanza oculare e integrazione pesata: restano `MODELLO DA
  VERIFICARE`/`OPEN-ESPERIMENTO` — invariato.

### PARTE IV — Zernike: AGGIORNARE
- "Non è una base 4D" — corretto, mantenere.
- **"Sette modi per canale"**: il deck dice già "scelta di modello" —
  rafforzare: **nessun troncamento canonico Zernike dà 7**
  (n≤2→6, n≤3→10; verifica #1346/nota 01). Se si tiene, va legato
  esplicitamente al settore 7 di Q6 come *scelta*, non come fatto.
- **Novità #1417–1419**: esistono ora masse Gram, rigidità Galerkin e
  masse di Hodge **esatte** per Zernike sull'emisfero stereografica
  (in Q+Q·log2 e razionali). Il ponte Zernike→Hodge è `EXACT` a livello
  di matrici finite; **convergenza spettrale e transfer a Q6 restano
  OPEN**. Il deck può citare questo come "struttura spettrale in
  costruzione", non come risultato percettivo.

### PARTE V — Fibonacci/Zeckendorf: **CORREZIONE DI STATO**
Il deck dice "il rapporto con i due settori di Q6 è un collegamento
da formalizzare". Stato reale dopo #1360/#1365/#1370 e note 14/19/24:

- Esistono **mappe costruite** (value-based, lessicografica
  V′={0,5,3,2,7,1,6,4}, codifica non-tautologica (a,b)→stringhe):
  non è più "da formalizzare" ma **"formalizzato in modi non
  canonici"**.
- **Tautologia scoperta**: la mappa ovvia riduce alla codifica
  posizionale 8a+b — va dichiarato.
- **Ostruzione nota**: nessuna codifica preserva la legge di gruppo
  (esponenti 2 vs 64); l'addizione Fibonacci non è automatica.
- Formulazione corretta: «esistono codifiche iniettive; **nessuna
  canonica compatibile con la struttura di gruppo** — OPEN».

### PARTE VI — Q6: AGGIORNARE CON LA DINAMICA
- `64=1+7+7+49` resta `EXACT_CERTIFICATE` come **partizione** — la
  slide è corretta. Aggiungere la distinzione ora obbligatoria
  (#1397/#1398): partizione degli **eventi** ≠ **decomposizione
  ANOVA** R⁶⁴=V₀⊕V_L⊕V_R⊕V_M (proiettori J⊗J, Q⊗J, J⊗Q, Q⊗Q).
- "Due canali, una struttura" / "non identifichiamo 64 con 60":
  corretto e ora **confermato dai dati** — i settori 7_L/7_R sono
  popolabili (~1% eventi, #1401) ma rari; la dinamica campionata è
  dominata dal settore 49. La slide può aggiungere: «la codifica
  binoculare osserva variazioni prevalentemente accoppiate;
  l'accoppiamento dipende da traiettoria, risoluzione e geometria».
- **Aggiungere lo stato dinamico**: la mappa zona→T è certificata
  (#1384), la traiettoria produce una sequenza Q6 descrittiva
  (#1390) — **5–7 stati su 64 visitati**, predizione OPEN.
  L'occhio sferico non cambia il quadro (#1391): il collo di
  bottiglia è la discretizzazione.

### PARTE VII — Pallone: AGGIORNARE
- Dinamica B0–B4: `STANDARD` con parametro libero (k Magnus = massa
  efficace); direzione Magnus esatta, legge lineare approssimata
  (nota 02). Il deck può restare `MODELLO DA VERIFICARE`.
- `Δp = ∫F dt = m·v₀`: `PROVED` — corretto.
- Momento angolare: `PROVED con precisazione` (L orbitale ∝ braccio;
  S conservato solo in sistema isolato).
- **Nuovo da inserire**: la catena statica del deck (parti I–VI) è ora
  chiusa *come codifica*; il pallone è il **primo test dinamico**
  (nota 27) — e i tre audit recenti (#1395/#1397/#1404) dicono:
  la codifica distingue traiettorie ma **non predice** le
  transizioni; l'informazione di fase è 0.20–0.27 bit.

### PARTE VIII — Icosaedro/A₅: **CORREZIONE — IL DECK È OBSOLETO**
La slide "Corrispondenza geometrica: non ancora dimostrata" e il
programma "Dimostrare la corrispondenza fra i 60 vertici e A₅" sono
**superati**: PR #1349 (nota 04) ha costruito azione regolare e
biiezione esplicita `c60_a5_bijection.csv`, classi 1+15+20+24
verificate. Resta aperto solo il *significato* (interpretazione
fisiologica), non l'esistenza della corrispondenza.
Inoltre: "24 rotazioni di ordine 5" formano **due classi coniugate
da 12** in A₅ (non una sola come in S₅) — la correzione del deck va
estesa oltre il conteggio.

### PARTE IX — Olografia/Orch OR: invariato, `IPOTESI FISICA`. Corretto.

### PARTE X — PSU–Anti-Twin: invariato, `IPOTESI FISICA`. Corretto.

### CONCLUSIONI — PROGRAMMA DI VERIFICA: AGGIORNARE
- ~~"Dimostrare la corrispondenza fra i 60 vertici e A₅"~~ → **FATTO**
  (#1349); resta l'interpretazione.
- ~~"Formalizzare il collegamento Fibonacci–Q6"~~ → parzialmente fatto
  (mappe non canoniche + ostruzione di gruppo documentate); resta
  OPEN la mappa canonica.
- Aggiungere: «verificare la capacità predittiva della codifica Q6
  su ensemble di traiettorie» — stato: OPEN dopo 5 audit negativi
  (#1390–#1404); l'ipotesi "campionamento insufficiente" è
  `CONDITIONAL`, non provata.
- Aggiungere: «validazione su dati oculari reali (GazeBaseVR)» —
  protocollo #1413 pronto, nessun risultato ancora.

### APPENDICE — invariata, ma aggiungere:
- Tavola **Vieth–Müller vs Panum** (orottero vs banda di tolleranza).
- Tavola **ramo parallelo Eisenstein/Minkowski**: Q(ζ₁₅) in C⁴,
  covolume certificato — **non è il ponte verso Q6** (correzione
  architetturale nota 13: la sequenza corretta è geometria
  bicircolare → Vieth–Müller → operatori → campionamento → Q6;
  Vesica/Eisenstein è un ramo geometrico-algebrico parallelo).

## 3. Le tre cose che il deck OGGI non dice e deve dire

1. **Vieth–Müller esiste ed è esatto**: il deck presenta la
   binocularità come "disparità + convergenza" generiche. La
   geometria certificata è: orottero (δ=0 esatto) ⊂ interno Panum
   (|δ|≤0.02). Senza questa distinzione la slide "δ cresce
   allontanandosi da F" è fuorviante.
2. **Q6 è una codifica, non una dinamica**: 64=1+7+7+49 è esatto come
   partizione, ma la traiettoria campionata vive in 5–7 stati, la
   predizione è OPEN, e il settore misto 49 domina gli eventi di
   cambiamento. La parte "Due canali" va presentata come struttura
   dell'alfabeto, non come statuto fisico dei canali.
3. **Hodge/esagrammi sono un ramo separato**: le masse esatte
   Zernike–Hodge (#1417–19) e la serie sheaf D6 (#1406–10) sono
   `EXACT`/`NUMERIC` come operatori, ma **nessun vantaggio
   predittivo o fisiologico è dimostrato**; l'edge-CSS k=0 non è un
   no-go sui settori topologici. Se entrano nel deck, vanno in una
   slide "struttura spettrale in costruzione" con questi limiti.

## 4. Verdetto di coerenza logica

La narrazione unificante (nota 27) resta valida e va estesa, non
riscritta: il principio di continuità strutturale + perdita
informativa copre ora anche la dinamica. La struttura a cinque
livelli diventa:

```
I   Fondamenti discreti (P₀, metrica, costruibilità)      EXACT
II  Geometria classica (circonferenze→vesica→sfere)      EXACT
III Geometria dell'osservazione (occhi→VM→Panum→triangolazione) EXACT+MODELLO
IV  Rappresentazione modale (Zernike→Hodge, masse esatte) EXACT parziale
V   Combinatoria e codifica (T×T→zone→Q6, 64=1+7+7+49)   EXACT partizione
VI  Dinamica (pallone→sequenza Q6, accoppiamento settori) NUMERIC, predizione OPEN
VII Struttura superiore (C60/A5, sheaf D6, esagrammi)      EXACT operatori, OPEN interpretazione
VIII Rami paralleli (Fibonacci/Zeckendorf, Eisenstein/Minkowski) EXACT non canonico
IX  Ipotesi (PSU–Anti-Twin, olografia/Orch OR)           IPOTESI FISICA
```

**Regola di presentazione derivata**: ogni slide che attraversa un
livello dichiara (a) quali invarianti conserva, (b) quale
informazione perde, (c) cosa resta non dimostrato — esattamente il
principio della nota 27, ora con evidenza estesa a 20+ PR.
