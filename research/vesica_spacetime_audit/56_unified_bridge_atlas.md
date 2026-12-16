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
L_F = δ_F* δ_F  →  split B + F (Bochner–Weitzenböck, esatto)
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
| B4 | Q6 → S² | **nessuna mappa canonica** | — | PR #1415 griglia celeste a 64 celle esiste come candidato | OPEN — vietato inventare proiezione |
| B5 | Q6 → S² via D6→H3 cut-and-project | bit→{±1}⁶→v·P→direzione radiale | proiezione ortogonale 6×6 (PR #1439) | **proiezione DEGENERE 2→1**: 32 direzioni distinte, molteplicità 2 — verificato a 30 cifre; il certificato "64 distinte" di #1439 era un artefatto sympy (confronto strutturale) | FAIL — commento pubblicato su #1439 |
| B6 | Q6 → E8 → M^{3,1} | x(v)=A_E8·T_iso·L⁻¹v, T_iso isometria esatta Q(√5) | intertwiner D6–E8 (PR #1440) | 64/64 punti distinti, metrica conservata, equivarianza H3, versione integrale esiste | EXACT_CERTIFICATE (lati E8); proiezione su U_τ → S² celeste **OPEN** |

### C. Sheaf, Hodge, Bochner–Weitzenböck, Forman

| Ponte | Oggetti | Mappa | Evidenza | Stato |
|---|---|---|---|---|
| C1 | osservazioni → cochain | disparità (dh,dv) trasportata nel frame di stato | (n,128) | implementato | NUMERIC |
| C2 | cochain → Laplaciano | L_F = δ_F*δ_F, 192 edge, stalk R² | test esplicito δ (384×128) | EXACT_CERTIFICATE (identità) |
| C3 | L_F → B + F | block_bochner_weitzenboeck | ricostruzione 0.0 | EXACT_CERTIFICATE (identità); **interpretazione OPEN** |
| C4 | F → "curvatura" | olonomia 240 facce, T=B⁻¹A | olonomia media 0.97, trasporti scala ~2.1 | NUMERIC — F **indefinita**, block-diagonale |
| C5 | sheaf-features → predizione | +2 coordinate filtrate su testa CE | full-corpus: learned +0.028, shared +0.031, forman +0.043 (CI esclusi 0) | NUMERIC |

### D. Geometria differenziale e difetti

| Ponte | Oggetti | Stato |
|---|---|---|
| D1 | Weitzenböck ↔ Cartan | identità operatoriale ≠ curvatura di Cartan; torsione oculare fisiologica, curvatura di superficie e curvatura di connessione sono tre nozioni distinte | OPEN |
| D2 | dislocazione/disclinazione cristallina ↔ difetti binoculari | analogia qualitativa solo | ANALOGY |
| D3 | teleparallelismo ↔ binoculare | nessuna costruzione con unità/trasformazioni | OPEN |

### F. Reticoli eccezionali e Lorentz (PR #1440)

| Ponte | Oggetti | Mappa | Evidenza | Stato |
|---|---|---|---|---|
| F1 | H3 in W(E10) | β₁=R₂R₀, β₂=R₁R₃, β₃=R₈R₄ | relazioni di Coxeter esatte, chiusura 120, A5 orientation-preserving | EXACT_CERTIFICATE |
| F2 | D6 parabolico ⊂ E10 | nodi {0,1,2,3,4,8}, complemento Lorentziano | firma (3,1) esatta, base primitiva, azione di riflessione | EXACT_CERTIFICATE |
| F3 | E8 parabolico ⊂ E10 | nodi I_E8, t=(6,12,10,8,6,4,2,1,8,4)ᵀ, tᵀSt=−2 | M^{3,1}=U_τ⊕Rt invariante, H3 agisce su U_τ e fissa t | EXACT_CERTIFICATE |
| F4 | A5 → S² celeste | azione icosaedrale su U_τ (proiettivizzata: cono nullo futuro) | rappresentazione ortogonale + aggiunta coordinata temporale | EXACT_CERTIFICATE (astratta); **non** è l'azione del parabolico D6 (che fissa il complemento) — chiarito in #1440 §8.4/9 |
| F5 | Q6 → E8 | trasporto dei 64 vertici {±1}⁶ | iniettività, isometria, equivarianza, orbite 12+12+20+20 | EXACT_CERTIFICATE |
| F6 | II_{9,1} Coxeter splitting | 4 possibili R^{3,1}⊕R⁶ spettrali | gcd esatti: nessun autovalore radice di unità → non coniugabile al Coxeter D6 | EXACT_CERTIFICATE (ostruzione); splitting spettrale NUMERIC |

**Distinct structures, non confondere** (da #1440): le quattro costruzioni
D6→R³⊕R³, il ponte Minkowski (2,4), il rank-8 cyclotomic R²⊕R⁶ e il
nuovo II_{9,1} sono oggetti diversi; la dimensione 6 condivisa è una
traccia di ricerca, non un'identificazione. Le orbite H3 12+12+20+20
**non** sono la graduazione 1+7+7+49.

**Incrocio con il programma sheaf (uso concreto, non solo atlas):**
i 64 punti E8 forniscono una metrica esatta e intrinseca sui stati
Q6. I `state_frames` usati oggi per i trasporti LC sferici sono medie
empiriche (h,v) — una scelta di chart CONDITIONAL. Proiettando i
punti E8 sullo spazio U_τ si otterrebbero direzioni celesti canoniche
per stato: frame intrinseci per le restriction maps sheaf, senza
passare dalla sfera gaussiana dei dati. È il candidato naturale per
sostituire/upgradare B1–B2 e per costruire un Laplaciano sheaf la
cui geometria non dipende dalla proiezione (h,v)→S².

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
- **LOCALITÀ STRUTTURALE delle varianti M5 esistenti**: la cochain ha
  supporto solo sul blocco dello stato corrente, quindi
  `sheaf_block_features` vede esclusivamente il blocco 2×2 diagonale
  del filtro — i blocchi extra-diagonali di L_F non entrano mai.
  Ogni variante filtrata (graph/spherical/learned/forman) è
  intrinsecamente locale; solo le varianti `field_*` (campo medio denso
  per stato, fit_rows only) e `*_div` rendono visibile la struttura
  relazionale. Questo rende i controlli Forman attesi e definisce il
  test relazionale corretto.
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
- La proiezione radiale D6→H3 **non** è iniettiva (32 direzioni, 2→1).
- Le orbite H3 12+12+20+20 **non** sono i settori 1+7+7+49.
- Il complemento del parabolico D6 in E10 **non** porta un'azione
  lorentziana non banale (fissato puntualmente); quella di #1440 §9
  usa il parabolico E8 — costruzioni diverse.
- I 64 punti in E8 **non** sono una sezione di modello quasicristallo:
  finestra di accettazione e regola di campionamento ancora OPEN.

## 6. Gerarchia dei risultati

| Etichetta | Contenuto |
|---|---|
| PROVED | algebra Q6=F₂⁶, 1+7+7+49, identità polinomiali Zernike/Leibniz parziali |
| EXACT_CERTIFICATE | L_F=δ^Tδ (test esplicito), L_F=B+F (errore 0.0), matrici Zernike esatte, estensione Dürer→Q6, H3⊂W(E10), parabolici D6/E8 in E10, M^{3,1}=U_τ⊕Rt, intertwiner D6–E8, trasporto 64 stati in E8, obstruzione gcd Coxeter |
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
2. **Relazionale beyond-F** (implementato, run in corso):
   `field_*` (stessi filtri su campo medio denso — i blocchi
   off-diagonal contano), `learned_div`/`graph_div` (divergenza dei
   residui edge A_e μ_u − B_e μ_v per stato), `nbr_raw` (media
   dei vicini senza parametri). Se nessuna batte `learned_forman`,
   la componente relazionale è morta; `combo4`/`combo8` verificano
   la capacità matched.
3. **Stabilità**: split per seed (24-ensemble), task, settore,
   distribuzione dei diff per soggetto (frac_positive nel JSON).
4. **Capacità matched**: `combo4` = cochain_raw + field_learned,
   `combo8` = + nbr_raw + learned_div — confrontati con le varianti
   a 2 feature.
5. **Q6→S²**: la proiezione radiale di #1439 è degenere (32 dir.,
   2→1). Prossimo candidato: proiettare i 64 punti E8 di #1440 sullo
   spazio U_τ a 3 dimensioni e normalizzare — se le 64 direzioni
   sono distinte E si allineano ai frame (h,v) reali
   (alignment_report + permutation null già implementati in
   src/q6_sign_s2.py), il ponte passa a NUMERIC; altrimenti resta
   OPEN. La griglia a 64 celle di #1415 è il candidato alternativo.
6. **Cartan**: nessun esperimento finché non esiste una costruzione
   con unità e trasformazioni — l'audit bibliografico di PR #1441
   (nota 54) è la base teorica esistente.
7. **Cut-and-project completo II_{9,1}**: finestra di accettazione
   e patch finita (gate G5 di #1440) prima di qualunque traduzione
   quasicristallo dei dati oculari.
