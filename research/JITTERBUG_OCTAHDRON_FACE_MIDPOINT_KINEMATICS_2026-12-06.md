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

L'area del triangolo M (equivalente a C) è A_△ = 1082.5318 mm²; l'area
dell'**overlap centrale** (esagono interno dell'esagramma) è
A_ov = 481.1252 mm² = **4/9 di A_△** esatto; l'area della stella è
A_★ = 1202.8131 mm². Il rapporto 4/9 è la costante dell'esagramma
regolare; la vesica piscis canonica (due cerchi di raggio R, centri a
distanza R) ha rapporto lente/cerchio = (2π/3 − √3/2)/π ≈ 0.391 —
diverso da 4/9 ≈ 0.444: la struttura Jitterbug è un **esagramma
rettilineo**, non una sovrapposizione di vesiche circolari. La
corrispondenza con i moduli vesica del repository è quindi analogica
(stella a sei punte, simmetria D6) e non identità geometrica.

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

**Risultato onesto negativo**: nessuna delle due connessioni ambientali
riproduce il difetto angolare atteso di 120° per vertice (totale 720°,
Gauss–Bonnet). Il trasporto naïf sull'asse dello spigolo in coordinate
ambientali **non è** la connessione di Levi-Civita del politopo: lo
sviluppo planare richiede trasporti espressi nel sistema di riferimento
della faccia già sviluppata (composizione frame-relative). Il
frame-landing residuo massimo è 22.0 — le basi locali (ex,ey,n) non
sono ruotate dall'olonomia di bordo. Questo è il prossimo problema
matematico aperto, insieme alla chiusura Φ(q)=0.

## 7. Ponte Q6

Le 8 facce del Jitterbug ↔ i suffix t ∈ {0,1}³ = Q3 nella costruzione
esistente delle 64 tetraaedri Q6 (`audit_q6_octahedral_star_64_tetrahedra`,
`audit_q6_connected_octahedral_chain_64_tetrahedra`): ogni prefix
s ∈ {0,1}³ cona un ottaedro le cui 8 facce sono indicizzate dal suffix.
La valenza 4 dei vertici (circuito 8R) e la simmetria Oh ≅ S4×Z2 sono
già certificate dagli audit `audit_jitterbug_octahedral_trigram_symmetry`
e `audit_t156_jitterbug_incidence`. La nuova identità geometrica
 verificata qui — esagono = stella M∪C — fornisce il candidato naturale
per mappare i collegamenti estesi su etichette Q6: i 6 vertici
dell'esagono (3 M + 3 C) vs i 6 qubit di Q6 resta **ipotesi di lavoro,
non dimostrata**.

## 8. Cosa resta aperto

1. Sviluppo planare frame-relative → olonomia = difetto angolare 120°
   (verifica della connessione di Levi-Civita discreta).
2. Chiusura simultanea Φ(T_1,…,T_50)=0 e rank DΦ = 293.
3. Ramo 1-DOF con pseudo-arclength e residui controllati.
4. Collisioni/ingombri (Kiper avverte: i bracci limitano il moto).
5. Mappa esagono→qubit e mobilità→deformazione metrica g_{μν}(q).
