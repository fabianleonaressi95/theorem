# 57 — Narrazione per la presentazione (50 min)

Basata sull'atlante `56_unified_bridge_atlas.md`. Ogni slide indica
l'etichetta epistemica da mostrare esplicitamente.

## 0–5 min — Il problema

Domanda: lo sguardo binoculare ha una struttura matematica? Il
dato: GazeBaseVR, due occhi a 250 Hz, 407 partecipanti. Il vincolo
metodologico: **ogni affermazione porta un'etichetta** — PROVED,
EXACT_CERTIFICATE, NUMERIC, CONDITIONAL, OPEN, ANALOGY. Un ponte
senza mappa esplicita non è un ponte.

## 5–15 min — Livello 1: combinatoria (PROVED)

- 8 zone per occhio → 64 configurazioni = 8×8, isomorfa a F₂⁶.
- 1+7+7+49: il 49 è il settore "entrambi gli occhi in zone non
  centrali" — l'unico che richiede integrazione.
- Graduazione 1,6,15,20,15,6,1 = pesi di Hamming (numeri di Gauss).
- Dürer: estensione affine 4→6 bit verificata esattamente — 1.936
  2-flati, somma 130 — **ma Dürer non intendeva Q6**. È un nostro
  modello, non una scoperta storica.

## 15–25 min — Livello 2: geometria e percezione (CONDITIONAL)

- (h,v) → sfera: la mappa esiste ma è una scelta di proiezione.
- Cinematica binoculare SO(3)_L×SO(3)_R: audit bibliografico —
  la configurazione generale ha più gradi di libertà dei 6 esplorati.
- Q6 → S²: **nessuna mappa canonica**. La proiezione radiale
  D6→H3 di #1439 è degenere (32 direzioni, 2→1 — verificato);
  #1440 trasporta i 64 stati in E8 in modo isometrico ed equivariante,
  con azione icosaedrica A5 su un M^{3,1} — la proiezione su U_τ è
  il prossimo candidato, ancora OPEN.
- Reticoli eccezionali (PR #1440): H3 scritto in E10, D6 parabolico
  con complemento Lorentziano, intertwiner isometrico D6–E8 —
  tutto EXACT_CERTIFICATE, ma le orbite H3 (12+12+20+20) NON sono
  i settori 1+7+7+49.
- Zernike: si misurano coefficienti da campi/traiettorie — **mai
  "i modi di Zernike" direttamente**. Ottica (wavefront,
  aberrometro) ≠ eye-tracking (proiezione spaziale) ≠ dinamica
  (campo di velocità).

## 25–38 min — Livello 3: sheaf e predizione (NUMERIC)

Il nucleo sperimentale. Pipeline eseguita end-to-end:

| Modello | Acc | Log-loss |
|---|---|---|
| marginal | 0.284 | 1.654 |
| Markov gated (solo stati) | 0.521 | 0.941 |
| base CE (stati+feature) | 0.636 | 0.893 |
| sheaf appresa (+2 feature filtrate) | 0.664 | 0.881 |
| direction-shared (12 parametri) | 0.667 | 0.879 |
| **Forman (blocco curvatura)** | **0.679** | **0.873** |

- Δ paired per soggetto, CI95 esclusi da zero, su 122 held-out.
- Replica su VRG, PUR, RAN.
- Il controlli che contano: M4s ≡ M3 (la struttura da sola non
  basta); graph ≡ spherical (la metrica è degenere qui).

## 38–46 min — Livello 4: Weitzenböck e Forman (EXACT + OPEN)

- `L_F = δ*δ = B + F`: identità esatta (ricostruzione 0.0).
- B PSD; F **indefinita** (29 autovalori negativi), block-diagonale.
- Olonomia media 0.97; trasporti appresi scala ~2.1 — gauge, non
  metrica.
- Forman batte la sheaf completa: **ma è block-diagonale** — la
  feature nel blocco di v dipende solo dalla cochain di v.
- Controlli in corso: `cochain_raw` (stessa capacità, no filtro) e
  `forman_perm` (blocchi permutati). Se eguagliano Forman → il
  segnale è locale, il ponte "curvatura" si chiude come ANALOGY.
  Se Forman li batte → il caso "assegnazione stato-specifica"
  resta aperto.
- Slide da mostrare: il diagramma `C_ch → restrictions → L_F →
  {B,F} → features → CE`, con l'etichetta EXACT_CERTIFICATE sulla
  freccia dell'identità e OPEN sulla freccia "F = curvatura".

## 46–50 min — Cosa non segue + roadmap

- NON segue: validazione fisiologica, Q6→S² canonica, F=curvatura
  geometrica, Dürer=intento, Zernike ottici.
- Roadmap: discriminanti Forman (locale vs relazionale) → feature
  di residuo olonomia → stabilità per seed/task/settore → mappa
  Q6→S² esplicita → solo poi Cartan.
- Chiusura: Q6 non è smentito, è precisato. La domanda aperta è
  se la geometria delle relazioni tra i due occhi diventa un
  operatore apprendibile — e ora è un esperimento, non una metafora.

## Regole per il relatore

1. Mai dire "la sheaf funziona" — dire "la sheaf appresa aggiunge
   +2.8 punti a parità di input, CI escluso zero".
2. Mai dire "curvatura" per F — dire "blocco operatoriale la cui
   interpretazione geometrica è OPEN".
3. Se un numero non è nel JSON, non esiste.
4. Le etichette PROVED/EXACT/NUMERIC/CONDITIONAL/OPEN/ANALOGY vanno
   su ogni slide, non solo in appendice.
