# Verdetti finali — tutte le etichette del deck

Sintesi self-contained del programma di verifica. Riferimenti:
`00_registro_etichette.md` (PR #1345) per il catalogo completo;
singoli PR per le verifiche: binoculare #1346, dinamica #1347,
Fibonacci–Q6 #1348, C60↔A5 #1349.

## MODELLO DA VERIFICARE — esiti

| # | Etichetta | Esito | Dove |
|---|-----------|-------|------|
| M1 | Pallone, due occhi (setup) | Corretto come cornice | audit precedente |
| M2 | Disparità e convergenza | **PROVED/EXACT**: θ = 2·arctan(b/2D) esatto; δ = 0 sull'orottero di Vieth–Müller (cerchio per E_L, E_R, F); legge δ ≈ b(1/Z−1/D) verificata | `01_verifica_binoculare.md` |
| M3 | Dominanza oculare w_L+w_R=1 | **OPEN-ESPERIMENTO**: modello formalizzato, pesi da misurare | `01` |
| M4 | Integrazione binoculare pesata | **EXACT** come combinazione convessa; fusione reale fuori modello | `01` |
| M5 | Zernike base su disco | **STANDARD**: base corretta, non 4D (dichiarato) | `01` |
| M6 | Confronto coefficienti a^L/a^R | **OPEN-ESPERIMENTO**: serve metodo di correlazione + dati reali | `01` |
| M7 | Sette modi per canale | **NON GIUSTIFICATO**: nessun troncamento Zernike canonico dà 7 (n≤2→6, n≤3→10); il 7 coincide col settore Q6 | `01` |
| M8 | Fibonacci G_F/G_Z ↔ Q6 | **CONDITIONAL→OPEN**: la partizione è esattamente Zeckendorf single/multi-term; nessuna mappa canonica; serve proposta esplicita | `03_verifica_fibonacci_q6.md` |
| M9 | 64 = 1+7+7+49 canali | **EXACT** come partizione (PR #1342); canali = interpretazione | `audits/q6_deviation_partition.json` |
| M10 | Campionare traiettoria | Corretto (descrittivo) | `02_verifica_dinamica.md` |
| M11 | Modello dinamico pallone | **STANDARD + parametro libero**: F_D corretta; k di Magnus = massa efficace | `02` |
| M12 | Effetto Magnus | **CONDITIONAL**: direzione esatta, ma legge lineare k(ω×v) approssimata (k_eff varia ~194% in volo); serve forma ½ρC_L(S)Av² | `02` |
| M13 | Impulso Δp = ∫F dt = m·v₀ | **PROVED** | `02` |
| M14 | 60 vertici ↔ A₅ | **COSTRUITA**: azione regolare, biiezione esplicita `c60_a5_bijection.csv`; classi 1+15+20+24 verificate | `04_corrispondenza_c60_a5.md` |
| M15 | Metafora calcistica | Non-argomento (dichiarato) | — |
| M16 | Leggi di conservazione | Fisica standard; applicazione al modello = ipotesi | `02` |
| M17 | Momento angolare | **PROVED con precisazione**: L orbitale ∝ braccio; S conservato solo sistema isolato | `02` |
| M18 | Quadrimomenti N^μ, T^μν | Formalizzabile come momenti di f; applicazione = modello | `02` |
| M19 | Dinamica collettiva | Descrittivo, nessuna pretesa | — |
| M20 | Sintesi fluidi relativistici | Aperto — ricondotto a M16–M18 | — |
| M21 | Tre centri δ = d/R₀ | **OPEN-ESPERIMENTO** | — |

## IPOTESI FISICA — restano tali

F1 olografia/Orch OR · F2 parallelismo concettuale · F3–F6
PSU–Anti-Twin (settori, gola, riflesso, scambio) · F7 δ = d/R₀.
Nessuna è stata promossa: nessuna equazione di campo è stata
verificata, e il registro lo dice esplicitamente.

## Correzioni al deck segnalate dalla verifica

1. **Super-aurea**: q = ψ−1 ≈ 0.465571; la tavola riporta
   0.682328 — errore già autocorretto nel testo, ma la tavola
   resta sbagliata.
2. **"24 rotazioni di ordine 5"**: conteggio esatto, ma in A₅
   formano **due classi coniugate da 12** (non una sola come in S₅).
3. **Orontera**: la slide "δ cresce allontanandosi da F" è vera
   localmente; il luogo completo a δ=0 è il cerchio di
   Vieth–Müller, non il solo punto F.
4. **"7 modi Zernike"**: non è un taglio naturale — se si vuole
   mantenere, va giustificato con una mappa esplicita (es. al
   settore 7 di Q6), non presentato come fatto fisiologico.

## Cosa resta genuinamente aperto

- **M8** Fibonacci↔Q6: serve una mappa proposta (quale stato di T
  ↔ quale numero/insieme Zeckendorf).
- **M3, M6, M21**: misure sperimentali — fuori dalla portata
  computazionale; il registro li marca OPEN-ESPERIMENTO.
- **F1–F7**: ipotesi fisiche — servono equazioni di campo e
  verifica sperimentale; nessun PR le promuove.
