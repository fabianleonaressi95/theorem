# 56 — Atlante unificato dei ponti Q6

Stato: documento di sintesi. Ogni ponte è classificato
**PROVED / EXACT_CERTIFICATE / NUMERIC / CONDITIONAL / OPEN /
ANALOGY**. Nessun ponte senza mappa esplicita è presentato come
risultato. Baseline empirica: `audits/Q6_SHEAF_GAZEBASEVR_FULL.json`
(407 partecipanti, split per Participant ID, 122 held-out).

## 1. Diagramma dei livelli

```
Dati oculari grezzi (GazeBaseVR, 250 Hz, due occhi)
        │  mappe esplicite: deviazione da stimolo, coordinate
        │  angolari (h,v) in radianti, transizioni dt ≤ 100 ms
        ▼
Osservazioni locali  x_L(t), x_R(t)  ∈ R²
        │  certificazione: zone→T→Q6 invariata da #1432
        ▼
Codifica Q6:  q(t) = 8·T_L + T_R ∈ {0,…,63}
        │  64 = 1 + 7_L + 7_R + 49_LR  (prodotto T×T, F₂³×F₂³)
        ▼
Complessio cubico Q6: 64 vertici, 192 archi, 240 facce
        │  sheaf: stalk R², restriction maps, coboundary δ_F
        ▼
L_F = δ_F* δ_F  →  split B + F (Bochner–Weitzenböck; per trasporti ortogonali rank-2 su Q6, F=0)
        │  olonomia sulle 240 facce (NUMERIC)
        ▼
Predizione: stato successivo (change-gated), coerenza, calibrazione
```

Ponti laterali (non sul percorso dei dati): Dürer Q4→Q6, Zernike,
Zeckendorf/Fibonacci, Leibniz, cut-and-project, immagine storica.

## 2. Tabella dei ponti

### A. Struttura discreta Q6

| Ponte | Oggetti | Mappa | Ipotesi | Invarianti | Evidenza | Stato |
|---|---|---|---|---|---|---|
| A1 | Gaze (h,v) → 8 zone | zone edges radiani | sweep 2D→1D per occhio | 8 zone certificate (#1432) | 63/64 stati occupati, 5.020 registrazioni | NUMERIC |
| A2 | zone_L × zone_R → Q6 | q = 8·T_L+T_R | commutatività del prodotto | 1+7+7+49 | 63/64 stati | EXACT_CERTIFICATE (algebra) + NUMERIC (dati) |
| A3 | Q6 ↔ F₂⁶ | bit = coordinate F₂³×F₂³ | — | 64=2⁶ | ovvio | PROVED |
| A4 | graduazione 1,6,15,20,15,6,1 | bucket Hamming | — | numeri di Gauss/Krawtchouk | combinatoria | PROVED |
| A5 | Dürer 4×4 → Q6 | estensione affine a 6 bit (PR #1443) | label sum 34/130 | 1,936 2-flati affini, antipodi sommano 65 | audit esatto | EXACT_CERTIFICATE — **non** prova che Dürer intendesse Q6 |

### B. Geometria sferica e cinematica binoculare

| Ponte | Oggetti | Mappa | Ipotesi | Evidenza | Stato |
|---|---|---|---|---|---|
| B1 | (h,v) → T² tangente sfera | stereographic/tangent frame | sfera celeste ≈ direzione sguardo | usato per i trasporti | CONDITIONAL |
| B2 | trasporto LC sferico | `tangent_transport` (PR #1431) | metrica sferica standard | spherical ≡ graph sul nostro ensemble (frame troppo simili) | NUMERIC — **degenere** |
| B3 | 6 DOF binoculari | SO(3)_L × SO(3)_R | configurazione generale, non 6 DOF esplorati | audit bibliografico PR #1441 | CONDITIONAL |
| B4 | Q6 → S² | **non esiste mappa canonica** | — | PR #1415 griglia celeste a 64 celle esiste come candidato | OPEN — vietato inventare proiezione |

### C. Sheaf, Hodge, Bochner–Weitzenböck, Forman

| Ponte | Oggetti | Mappa | Evidenza | Stato |
|---|---|---|---|---|
| C1 | osservazioni → cochain | disparità (dh,dv) trasportata nel frame di stato | (n,128) | implementato | NUMERIC |
| C2 | cochain → Laplaciano | L_F = δ_F*δ_F, 192 edge, stalk R² | test esplicito δ (384×128) | EXACT_CERTIFICATE (identità) |
| C3 | L_F → B + F | block_bochner_weitzenboeck | ricostruzione 0.0 | EXACT_CERTIFICATE (identità); **interpretazione OPEN** |
| C4 | F → "curvatura" | olonomia 240 facce, T=B⁻¹A | olonomia media 0.97, trasporti scala ~2.1 | NUMERIC — F **indefinita**, block-diagonale |
| C5 | sheaf-features → predizione | +2 coordinate filtrate su testa CE | full-corpus: learned +0.028, shared +0.031, forman +0.043 (CI esclusi 0) | NUMERIC |
| C6 | E8/U_tau → S² con fibra Q6 | proiezione esatta in Q(τ), 32 direzioni positive con fibra a 2 stati; trasporti LC rank-2 ortogonali | PR #1447 merged; test dedicato #49887055301 PASS; audit binocular sheaf #49889335246 PASS | EXACT_CERTIFICATE (proiezione); PROVED/CONDITIONAL (\(L_F=B, F=0\) per trasporti ortogonali); NUMERIC (normalizzazione S², frame, trasporti e olonomia) |

### D. Geometria differenziale e difetti

| Ponte | Oggetti | Stato |
|---|---|---|
| D1 | Weitzenböck ↔ Cartan | identità operatoriale ≠ curvatura di Cartan; torsione oculare fisiologica, curvatura di superficie e curvatura di connessione sono tre nozioni distinte | OPEN |
| D2 | dislocazione/disclinazione cristallina ↔ difetti binoculari | analogia qualitativa solo | ANALOGY |
| D3 | teleparallelismo ↔ binoculare | nessuna costruzione con unità/trasformazioni | OPEN |

### E. Ponti ulteriori

| Ponte | Oggetti | Stato |
|---|---|---|
| E1 | Zernike | coefficienti di campi/traiettorie, non grandezze misurate; ottica (wavefront) ≠ eye-tracking | EXACT_CERTIFICATE (matrici esatte #1417–19); uso sui dati oculari OPEN |
| E2 | Zeckendorf/Fibonacci | codifica posizionale intera; note 14/19/24; compatibilità con F₂⁶ testata in #1416 | CONDITIONAL — nessuna corrispondenza forzata |
| E3 | Leibniz | identità polinomiali esatte su Zernike (#1416); "caratteristica universalis" non formalizzata | EXACT_CERTIFICATE parziale / OPEN |
| E4 | cut-and-project | modello 6D→3D con decorazioni Q6 (`src/q6_quasiperiodic_cut_project.py`), non la proiezione icosaedrica canonica | NUMERIC/OPEN |
| E5 | arte storica (Dürer, Piero, Van Eyck, sfera armillare) | supporto visivo/analogico, mai evidenza | ANALOGY |

## 3. Diagrammi commutativi

**Pipeline dati (tutte le mappe a sinistra sono state eseguite):**

```
recording → transitions(rec) → pack → pack_sheaf_features
   → {q, qn, ch, xL, xR, zones} → modelli → metriche change-only
```

**Sheaf (eseguito):**
```
C_ch (cochain) →[fit_rows] fit_edge_restrictions → L_F = δ^Tδ
   → filts {graph, spherical, learned, learned_shared,
            learned_bochner, learned_forman, cochain_raw, forman_perm}
   → +2 feature → CE head → T (val) → test
```

**Non-commutatività rilevata:** `graph ≡ spherical` (10 decimali) —
la mappa "sfera con metrica" non commuta con "grafo piatto" solo se i
frame di stato sono sufficientemente distinti; qui sono degenere.
Da registrare come controesempio: la geometria esiste ma non differisce.

## 4. Controesempi e condizioni di fallimento

- **Persistenza 0.887**: predittore banale; il segnale è solo sulle
  transizioni di cambiamento (change-gated). Qualsiasi modello che
  non gated viene sconfitto dal caso degenere.
- **M4s ≡ M3** (0.517 = 0.517): product-of-experts senza feature
  continue non aggiunge nulla — la struttura da sola non basta.
- **graph ≡ spherical**: trasporti LC near-identity → la metrica
  sferica è nel kernel del confronto.
- **F indefinita** (29 autovalori < 0): `I−τF` non è una diffusione;
  il filtro è una mappa di feature, non un operatore di heat.
- **forman_perm ≈ forman** (smoke n=4: +0.026 vs +0.028): se confermato
  a n=122, l'assegnazione stato→blocco non conta → segnale locale.
- **cochain_raw**: se ≈ forman, il "vantaggio sheaf" si riduce a
  "disparità locale aiuta" — il ponte relazionale non è supportato.
- **24-ensemble = 22 partecipanti**: le chiavi (round,subject)
  collassano; la lezione è che l'unità statistica è il partecipante.

## 5. Cosa NON segue dai risultati

- Forman > sheaf completa **non** implica che F sia curvatura
  geometrica (F è indefinita e block-diagonale).
- Il guadagno sheaf **non** implica validazione fisiologica della
  codifica Q6.
- La deformazione dei trasporti (~2.1) **non** è una connessione
  metrica; è un trasporto di sheaf gauge.
- L'identità `L_F = B + F` **non** è una formula di Weitzenböck in
  senso di curvatura: è una identità operatoriale esatta.
- Dürer **non** intendeva Q6; l'estensione è un nostro modello.
- Zernike sui dati oculari **non** sono aberrazioni ottiche.
- Cut-and-project 6D→3D **non** è una proiezione canonica verso S².

## 6. Gerarchia dei risultati

| Etichetta | Contenuto |
|---|---|
| PROVED | algebra Q6=F₂⁶, 1+7+7+49, identità polinomiali Zernike/Leibniz parziali |
| EXACT_CERTIFICATE | L_F=δ^Tδ (test esplicito), L_F=B+F (errore 0.0), matrici Zernike esatte, estensione Dürer→Q6 |
| NUMERIC | tutti i benchmark GazeBaseVR (24 e 407), olonomia, split B/F spettro |
| CONDITIONAL | mappa (h,v)→sfera, 6 DOF binoculari, Zeckendorf↔Q6 |
| OPEN | Q6→S² canonica, interpretazione Forman come curvatura, Cartan↔binoculare, convergenza spettrale Zernike |
| ANALOGY | arte storica, difetti cristallini, teleparallelismo |

## 7. Roadmap di esperimenti discriminanti

1. **Forman locale vs relazionale** (in corso, PR #1444):
   `cochain_raw` e `forman_perm` — se eguagliano `learned_forman`,
   il segnale è locale e il ponte "curvatura" si chiude come
   ANALOGY; se `forman` batte entrambi, resta aperto il caso
   "assegnazione stato-specifica".
2. **Informazione aggiuntiva di olonomia/residuo sheaf** oltre F:
   feature di residuo edge su facce adiacenti — se non battono F,
   la componente relazionale è morta.
3. **Stabilità**: split per seed (24-ensemble), task, settore,
   distribuzione dei diff per soggetto (frac_positive nel JSON).
4. **Capacità matched**: +2 feature grezze (dh,dv) vs +2 filtrate —
   già parzialmente coperto da cochain_raw; estendere a 4/8 feature.
5. **Q6→S²**: costruire e testare una mappa esplicita (es.
   proiezione della griglia a 64 celle di #1415) prima di qualunque
   trasporto "sferico reale".
6. **Cartan**: nessun esperimento finché non esiste una costruzione
   con unità e trasformazioni — richiede nota teorica separata.


### Aggiornamento CI del 2026-12-16

I workflow ripristinati e rieseguiti su `main` sono entrambi verdi:

- `Q6 cubical Hodge exact audit`, run [#49889341204](https://github.com/fabianleonaressi95/theorem/actions/runs/49889341204): installazione, compilazione, test cubical/Hodge, chain map C3, Fano 49, Minkowski–Hopf S² e griglia celeste a 64 celle tutti **PASS**.
- `Q6 binocular sheaf audit`, run [#49889335246](https://github.com/fabianleonaressi95/theorem/actions/runs/49889335246): test binocular/sheaf, audit riproducibile, Bochner–Weitzenböck, learned sheaf, benchmark D6, multi-seed e diagnostiche di fusione tutti **PASS**.

Il test dedicato della costruzione E8/U_tau sulla head PR #1447 è **PASS**, run [#49887055301](https://github.com/fabianleonaressi95/theorem/actions/runs/49887055301). La PR #1447 è merged nel commit `ac2350c560560e1654e11fd2bf6022d1443e8d53`. I due workflow generali sono stati poi corretti e rieseguiti su commit successivi di `main`; il loro esito verde non va retrodatato al merge commit.

Questi esiti attestano l'esecuzione positiva degli script e test elencati, non una dimostrazione fisica della corrispondenza tra percezione binoculare e geometria di Cartan.
