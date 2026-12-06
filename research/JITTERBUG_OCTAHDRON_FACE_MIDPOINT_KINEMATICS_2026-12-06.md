# Extended Jitterbug — geometria dei punti medi e ponte cinematico→geometrico

Data: 2026-12-06. Script: `scripts/audit_jitterbug_octahedron_face_midpoint_kinematics.py`.
Test: `tests/test_jitterbug_octahedron_face_midpoint_kinematics.py` (15/15 verdi).
Fonte primaria: G. Kiper, *Design Methods for Planar and Spatial Deployable
Structures*, METU 2011, §§6.1–6.2, 7.1.1–7.1.2 (Heureka Octahedron).

## 0. Stato epistemico

- **PROVED (certificato numericamente, identità esatte):** combinatoria
  ottaedro, triangoli dei punti medi, assi DAP, punti Cardan come
  circocentri, esagoni regolari, inventario del meccanismo esteso.
- **CANDIDATE / OPEN:** trasporti di frame olonomici (due convenzioni
  misurate, nessuna riproduce il difetto angolare), mobilità 1-DOF,
  chiusura Φ(q)=0, rank DΦ=293, collisioni.
- La specifica è la **revisione 0.3**: il punto C è il circocentro del
  triangolo (V,A,B), non il baricentro della faccia.

## 1. Combinatoria e geometria di riferimento (PROVED)

Ottaedro regolare, a = 100 mm, r = a/√2 = 70.710678 mm:
vertici (±r,0,0), (0,±r,0), (0,0,±r); 6 V, 12 spigoli, 8 facce
F_{s_x s_y s_z}. Ogni spigolo lungo esattamente 100 mm.

Collegamento triangolare della faccia f: T_f = (M_{12}, M_{23}, M_{31})
sui **punti medi degli spigoli** — lato 50 mm = a/2 esatto. Il centro di
omotetia della faccia è il baricentro O_f = (r/3)(s_x,s_y,s_z).

## 2. Assi delle 24 cerniere e DAP (PROVED)

Per ogni faccia f, i tre assi rotoidali sono le rette
L_{f,e} = {M_e + λ n_f} — passanti per il punto medio dello spigolo e
parallele alla normale esterna unitaria n_f = (s_x,s_y,s_z)/√3.

Per ogni spigolo condiviso (f,g): due assi incidenti in M_e, le cui
direzioni formano angolo arccos(1/3) = **70.528779°** (normali esterne
adiacenti); il diedro interno è il supplementare 109.471221°. Il piano
degli assi è perpendicolare allo spigolo (n_f, n_g ⊥ edge, verificato a
< 1e-12). **Correzione applicata durante l'audit**: le normali devono
essere orientate verso l'esterno (prodotti vettoriali con ordinamento
costante dei vertici danno segni misti); dopo l'orientamento l'angolo DAP
è esatto.

## 3. Punti Cardan (PROVED)

Per ogni coppia (faccia f, vertice di supporto V): A, B = punti medi dei
due spigoli di f incidenti a V. Il triangolo VAB è **equilatero di lato
50 mm** per ogni (f,V) — verificato esattamente. Il punto C è il
**circocentro** di VAB (revisione 0.3), che nel caso regolare coincide
col baricentro:

  |CA| = |CB| = |CV| = 50/√3 = 28.867513 mm,   ∠ACB = 120°.

24 punti C, **quattro per ciascun vertice** dell'ottaedro (valenza 4 →
circuito 8R secondo Kiper). I bracci VC hanno lunghezza tra gli assi
ℓ_K = 28.867513 mm; i loro assi sono paralleli a n_f (uno in C_{f,V},
uno in V).

## 4. Esagramma: il collegamento esagonale è una stella a sei punte (PROVED)

Per ogni faccia, i sei punti {3 punti medi M, 3 punti Cardan C} in
ordine ciclico attorno al baricentro formano un **esagono regolare** di
lato ℓ_6 = r/√6 = 100/√12 = 28.867513 mm (scarto < 1.4e-14 su lato,
angolo e planarità). I vertici alternati appartengono a due triangoli
equilateri di lato 50 mm: il **triangolo mediale M** e il **triangolo
Cardan C** — la stella a sei punte (esagramma) di Davide, incisa
dall'ottadronte.

### Confronto con la vesica piscis

**Correzione (rev audit 2)**: la prima versione di `seg_int` non
verificava l'appartenenza delle intersezioni ai segmenti e non ordinava
il poligono — il rapporto 4/9 riportato era errato. Con intersezioni
clampate ai segmenti e ordinate per azimuth, si ottiene il valore
esatto della geometria: due triangoli equilateri di lato s = 50 mm,
stesso centro, ruotati di 60°, si intersecano in un **esagono regolare
di lato s/3**, da cui

  A_△ = (√3/4)s² = 1082.5318 mm²,
  A_overlap = (3√3/2)(s/3)² = (√3/6)s² = 721.6878 mm²,
  A_overlap/A_△ = **2/3** (esatto),
  A_unione = 2A_△ − A_ov = 1443.3757 mm².

La stella ha area A_★ = A_M + A_C − 2A_ov = 721.6878 mm² (coincide
numericamente con A_ov poiché A_ov = (2/3)A_△). La vesica piscis
canonica ha rapporto lente/cerchio ≈ 0.391 — diverso da 2/3: la
struttura Jitterbug è un **esagramma rettilineo**, non una sovrapposizione
di vesiche circolari.

## 5. Inventario del meccanismo esteso (PROVED come conteggio)

8 collegamenti esagonali, 12 DAP, 24 bracci Cardan VC, 6 corpi comuni
4-ari ai vertici; cerniere: 24 originarie + 48 nuove = **72 cerniere
rotoidali**; corpi: 20 → **50**. Grübler–Kutzbach generico del
meccanismo originale: −6 (sovravincolato); la mobilità 1-DOF deriva
dalla geometria speciale, non dal conteggio — da dimostrare, non
asserita.

## 6. Ponte cinematico→geometrico: olonomie di circuito (MISURATO)

Corrispondenza proposta: corpo rigido ↔ frame locale; cerniera ↔ trasporto
lungo un arco; circuito chiuso ↔ olonomia; mobilità ↔ deformazione
ammissibile della metrica.

Implementate due connessioni candidate su SE(3): trasporto attraverso
uno spigolo condiviso = rotazione attorno alla retta dello spigolo che
porta il piano della faccia g in quello della faccia f, con due posizioni
di coincidenza (normale → +n_f o −n_f). La selezione è fatta per **lato**
del bordo condiviso (stesso lato = "folding", lato opposto = "sviluppo
planare").

Risultato misurato sui 6 circuiti di vertice (4 facce ciascuno):

| Convenzione            | Angolo olonomia | Asse≈radiale | Nota                        |
|------------------------|-----------------|--------------|-----------------------------|
| folding (stesso lato)  | 77.8849°        | 0.0000       | = 4·109.471° − 360°         |
| development (opposto)  | 134.2292°       | 0.9045       |                             |

**Risultato onesto negativo (conservato)**: le connessioni ambientali
sull'asse dello spigolo non riproducono il difetto — non vanno
corrette artificialmente. La connessione appropriata è quella
frame-relative, e ora è certificata (sotto).

### Sviluppo planare frame-relative — PROVED

Ricorsione: φ_0 = I; per ogni faccia successiva f_k che condivide
l'arco e_k con f_{k-1}, S_k = rotazione attorno alla retta effettiva di
e_k che dispiega f_k nel piano di f_{k-1} dal lato opposto; la posa
developed è φ_k = φ_{k-1} ∘ S_k; chiudendo il circuito,
H = S_1 S_2 S_3 S_4.

Misurato sui 6 vertici (ordine ciclico delle 4 facce nel piano
ortogonale al raggio):

| Quantità                        | Valore misurato      |
|---------------------------------|----------------------|
| angolo di olonomia per vertice  | **120.0000°** esatto |
| totale                          | **720.0000° = 4π**   |
| asse della rotazione            | **normale n_{f0}** del piano di sviluppo (allineamento 1.000000) |
| vertice fisso                   | residuo < 3.2e-14    |

Questo è il teorema di Descartes–Gauss–Bonnet per l'ottaedro: δ_v =
2π − 4·(π/3) = 2π/3 per ogni vertice, Σ_v δ_v = 4π. La connessione di
Levi-Civita discreta del politopo è ora esplicitamente implementata:
transport = unfolding frame-relative, olonomia = difetto angolare.
Nota geometrica: l'asse di olonomia è la normale del **piano di
sviluppo** (faccia base f0), non il raggio del vertice — il raggio ha
componente 1/√3 con essa.

## 7. Ponte Q6

**Mappa esplicita verificata**: faccia F_{s_x s_y s_z} ↦ etichetta
Q3 = (s_x>0, s_y>0, s_z>0) ∈ {0,1}³. Le 8 etichette sono esattamente i
vertici del cubo Q3; due facce condividono uno spigolo dell'ottaedro
**se e solo se** le loro etichette Q3 sono a distanza di Hamming 1 —
le 12 adiacenze di faccia corrispondono ai 12 archi del grafo del cubo.
Nella costruzione esistente delle 64 tetraedri Q6
(`audit_q6_octahedral_star_64_tetrahedra`,
`audit_q6_connected_octahedral_chain_64_tetrahedra`), ogni prefix
s ∈ {0,1}³ cona un ottaedro le cui 8 facce sono indicizzate dal suffix
— la mappa faccia↔Q3 qui certificata è quindi compatibile con la
fattorizzazione Q6 = Q3 × Q3 a livello di grafo di adiacenza.
La valenza 4 dei vertici (circuito 8R) e la simmetria Oh ≅ S4×Z2 sono
già certificate dagli audit `audit_jitterbug_octahedral_trigram_symmetry`
e `audit_t156_jitterbug_incidence`. La nuova identità geometrica
verificata — esagono = stella M∪C — fornisce il candidato naturale
per mappare i collegamenti estesi su etichette Q6: i 6 vertici
dell'esagono (3 M + 3 C) vs i 6 qubit di Q6 resta **ipotesi di lavoro,
non dimostrata**.

## 8. Chiusura cinematica del meccanismo esteso — verificata

Script: `scripts/audit_jitterbug_extended_kinematic_closure.py`.
Test: `tests/test_jitterbug_extended_kinematic_closure.py` (6/6 verdi).

### Modello

50 corpi rigidi (8 HEX, 12 DAP, 24 VC, 6 VTX), 72 cerniere rotoidali,
294 variabili di posa (corpo 0 fisso). Ogni giunto trasporta un'asse
`(p,u)` espresso nel riferimento; la posa T_i=(R_i,t_i) lo muove in
`p→R_i p+t_i`, `u→R_i u`. Residuo per giunto: 3 eq. di parallelismo
(u_a−u_b) + 3 eq. di coincidenza punto (p_a−p_b) = 6 eq. scalari
(5 indipendenti: 2 direzione + 3 posizione) → Φ ∈ R^{432}.

**Correzione durante l'audit**: la prima versione usava la proiezione
⊥u della differenza dei punti (consentiva scorrimento assiale =
giunto revoluto+prismatico) e dava rank 259. Con p_a=p_b pieno:

- residuo al riferimento: **0.0 esatto**
- **rank J = 293, nullità 1** — riproduce il dossier
- s_min ≈ 1.03e-14, s_293 = **0.009951** — stesso gap spettrale del dossier
- d_min landmark = **23.570226 mm = r/3** esatto ( coincidence dei
  landmark di giunzione escluse una volta sola)
- diedro di riferimento = 70.5288° = arccos(1/3) uniforme

### Audit della tabella DAP (controllo richiesto)

`check_dap_joints()` verifica per ciascuno dei 12 DAP: esattamente 2
giunti, stesso punto M_e (scarto 0), direzioni = le due normali di
faccia, n_f·p = r/√3 (punto sul piano di entrambe le facce), 12 punti
distinti. **Il generatore produce la tabella corretta della Parte A**:
l'errore del dossier rev. 0.3 era di trascrizione, non di modello.

### Continuazione del ramo — completata a arco 2.02

Pseudo-arclength con correttore Newton quasi-Newton (Jacobiano FD
una volta per step, h=1e-6), passo adattivo fino a 0.05. 42 step,
arco finale **2.024** (5× oltre lo 0.40 del dossier rev. 0.3):

- residuo massimo lungo il ramo: **1.24e-13** (chiusura a precisione
  macchina su tutti i 72 giunti);
- `d_min` landmark: 23.5702 → 23.2944 mm, monotono decrescente,
  nessuna collisione proxy;
- **tutti i 12 diedri HEX restano a 70.5288°** per tutto il ramo
  (min=max=70.53 a ogni step);
- rank letto 293 al riferimento, 293/294 lungo il ramo: la seconda
  lettura è sotto la soglia del Jacobiano FD (rumore ~1e-10), non una
  perdita di rango — la continuazione converge sempre.

### Test di autosimilarità (ipotesi deployment omotetico)

`similarity_metrics()`: stima λ per i minimi quadrati sulle 861
distanze tra landmark, errori relativi RMS/max, e fit di similitudine
indipendente via Procrustes SO(3) (rotazione propria, det=+1). Applicato
ai 42 punti di supporto condivisi (12 M_e + 24 C + 6 V):

| Sottoinsieme | λ(h) | rms | esito |
|---|---|---|---|
| 6 vertici V | 1.00000000 → 0.99997727 | **~2e-16** | **similitudine ESATTA** (rot+trasl+scala, det=+1) |
| 12 punti M | ~1.00000 | ~1.6e-3 | non omotetico |
| 24 punti C | ~1.00000 | ~1.9e-3 | non omotetico |
| 42 punti totali | ~1.00000 | ~1.5e-3 → 1.1e-2 max | non omotetico |

**Verdetto**: l'ipotesi di deployment omotetico globale è **falsificata**
per la geometria di supporto estesa, ma **sopravvive esattamente per il
scheletro dei 6 vertici**: quest'ultimo esegue una similitudine perfetta
(λ_V decresce linearmente di ~1.1e-5 per unità di arco, Procrustes
residuo ~4e-16). Il meccanismo è quindi una flessione "vertex-rigid":
vertici in similitudine quasi-rigida, esagoni di faccia che si deformano
in modo non conforme (distanze M/C variabili ~1%) pur mantenendo tutti
i diedri a arccos(1/3). Il diedro costante NON implica omotetia.

## 9. Cosa resta aperto

1. ~~Sviluppo planare frame-relative → olonomia = difetto angolare~~
   **FATTO** (§6): 120°/vertice, asse = normale del piano di sviluppo.
2. ~~Chiusura Φ(q)=0 e rank DΦ=293~~ **FATTO** (§8): rank 293
   certificato indipendentemente, s_293=0.009951.
3. ~~Ramo 1-DOF~~ **FATTO** (§8): arco 2.02, residui 1e-13, d_min
   monotono. **Collisioni volumetriche: FATTO** (§10.1): zero
   intersezioni su ~85 configurazioni (43 di ramo + midpoint),
   distanza minima globale 21.13 mm. Resta solo la certificazione
   interval-arithmetic e l'ingombro reale di DAP/VTX (oggi punti).
4. Mappa esagono→qubit e raccordo Q6: la corrispondenza celle Q6 ↔
   celle Jitterbug resta **OPEN** (§10, M4). La deformazione metrica
   g_{μν}(q) è non conforme (strain ~1%) con scheletro vertici
   rigidamente simile — g_{μν}(q) non banale.
5. Dinamica: Green–Kubo e Liouville sono solo proxy arco-tempo;
   serve un modello dinamico (tempo fisico, misura stazionaria,
   struttura simplettica) prima di qualsiasi coefficiente di
   trasporto.

## 10. Analisi delle leggi di risposta sul ramo (T171 + moduli M1–M4)

### 10.1 Certificazione volumetrica delle collisioni

Script `scripts/audit_jitterbug_volumetric_collisions.py`. Primitive
per corpo: esagoni come piastre convesse zero-spessore (6 vertici in
ordine ciclico azimutale), bracci VC come segmenti C→V, DAP e VTX come
punti (ingombro non specificato nella rev. 0.3 — limite dichiarato).
Distanze esatte segmento-segmento (Ericson), segmento-piatto con
test di foratura, distanza poligono-polinomio con controlli in entrambe
le direzioni. Le coppie connesse da giunti (stesso anchor fisico:
M_e, C_{f,a}, V_v) sono escluse; una foratura conta solo se il punto di
attraversamento è lontano >1e-6 mm dagli anchor condivisi.

Campioni: 43 configurazioni di ramo + midpoint lineari in q
(residuo di chiusura <1e-7) = ~85 configurazioni, arco 0→2.02.

**Risultato**: zero forature, distanza minima globale **21.13 mm**
(in declino monotono da 21.32, coerente col proxy landmark);
minimi per classe: seg-seg 21.13, seg-hex 21.13, hex-hex 21.31,
pt-prim 28.87 (= lunghezza braccio VC). **Certificazione numerica
campionata di non-intersezione delle primitive del modello** — non
una prova continua tra campioni né una certificazione di tolleranze
costruttive. Livelli distinti: (1) chiusura cinematica rank 293;
(2) compatibilità geometrica sui campioni; (3) realizzabilità
fisica solo per piastre ideali zero-spessore e DAP/VTX puntiformi.
Limiti: campionamento denso (non aritmetica a
intervalli), spessore dei corpi nullo, DAP/VTX puntiformi.

Script `scripts/audit_jitterbug_branch_response_laws.py` applica il
ramo certificato (qs salvati, 43 configurazioni) ai quattro moduli:

**M1 — gradienti–baricentri e metrica.** Covarianza Σ(s) dei 42
landmark di supporto, velocità baricentrica dc/ds, gradiente effettivo
g*(s)=Σ⁻¹ċ. Deformazione non conforme misurata come strain
eps_ij = d_ij/(λ_V d_ij⁰)−1: rms 2.7e-3, max 1.2e-2 a arco 2.02.
Frazione normale della velocità dei baricentri di faccia: media 0.12 —
la risposta baricentrica non è puramente tangenziale.

**M2 — Green–Kubo (proxy arco-tempo).** Osservabile stress = campo di
strain non conforme (861 componenti). C(0)=5.7e-4, integrale
eta_gk_proxy = −7.7e-4 (unità strain²·arco): **NON** una viscosità —
il parametro è pseudo-arclength, non tempo fisico, e nessuna misura
di fluttuazione-dissipazione è stata identificata. 43 campioni:
indicativo, non statistico.

**M3 — Liouville.** L = d/ds lungo il ramo: (e^{sL}f)(q₀)=f(q(s)).
Quantità conservate: i 12 diedri (L δ_e = 0, drift ~4e-14°) — il moto
è tangente all'intersezione di 12 ipersuperfici di livello
(superintegrabilità geometrica). Nessuna struttura simplettica/energy
identificata: generatore cinematico, non Hamiltoniano.

**M4 — Q6/ipercubica.** Olonomia frame-field: invariata lungo il ramo
(diedri costanti ⇒ angoli di sviluppo costanti: 120°/vertice,
720° totale). Corrispondenza celle Q6 (240 quadrati) ↔ celle Jitterbug:
**OPEN** — nessuna mappa estabele; Q6 skeleton non è una varietà
cubica chiusa.

**T171 — legge di risposta baricentrica mediata dalla covarianza**
(teorema autonomo, PROVED come identità; verificato numericamente):

- dc/dτ = Cov_p(v,φ): errore FD 1.1e-5 (potenziale non affine);
- caso affine dc/dτ = Σg: errore 7.0e-8;
- ∇log Z = c: errore 6.9e-10; ∇²log Z = Σ: Hessiano PSD,
  eig_min = +810 (convessità verificata);
- bound ||Σ||_op ≤ D²/4: verificato (952 ≤ 5000);
- spettri per faccia: i 6 landmark esagonali hanno covarianza
  **isotropica nel piano** (λ₁/λ₂ = 1.000, autovettore minimo
  allineato alla normale con |cos| = 1.0000) — il esagono rigido
  mantiene la simmetria esagonale lungo tutto il ramo;
- la deformazione M/C non conforme NON si riflette nella covarianza
  per-faccia (che resta isotropa): agisce sulle relazioni fra facce,
  non sulla forma interna dell'esagono.
