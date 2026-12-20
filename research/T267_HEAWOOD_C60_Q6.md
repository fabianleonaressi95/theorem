# T267 — Heawood–C60–Q6: ponte di incidenza equivarante

**Stato:** `PASS_HEAWOOD_C60_Q6_EQUIVARIANT_AUDIT`.
**Branch:** `research/devin-t267-heawood-c60-incidence` · **Base:** `research/devin-t266-c60-rotational-structure` (stack su T266) · **Collegamenti:** #1605 (T266), #1604 (T265), issue #398, T262.

## 1. Grafo di Heawood / piano di Fano

Ricostruito come grafo di incidenza del piano di Fano su `F_2^3`:
- 7 punti + 7 rette, 21 archi, 3-regolare, bipartito, girth 6.
- Assiomi di Fano verificati da `_fano_axioms` (ogni coppia di punti su una sola retta, ogni coppia di rette in un solo punto).
- Collineazioni `PGL(3,2) ≅ PSL(2,7)`: **168**, preservano la bipartizione; autogrupo pieno: **336** (inclusa la polarità/duale).
- Orbite: due orbite da 7 (punti/rette); stabilizzatore di punto: **24 ≅ S4**.

## 2. Ostruzione di gruppo (PROVED)

`|A5| = 60` non divide né `336` né `168`. Poiché A5 è semplice, ogni omomorfismo `A5 → Aut(Heawood)` o `A5 → PSL(2,7)` è **banale**. Non esiste azione non banale di A5 su Heawood.

**Sottogruppo comune massimo: A4 (ordine 12).**
- In A5: sottogruppo tetraedrale (chiusura di una rotazione C3 e una C2; ordini elementi `[1, 2,2,2, 3×8]` verificati).
- In PSL(2,7): sottogruppo alterno del stabilizzatore di punto S4 (permessazioni pari sulle 4 rette non incidenti).
- Orbite A4: Heawood `[1,3,4,6]`; vertici C60 `[12×5]`; 6 assi C5 `[6]`; Q6 `[1,1,3,3,4,4,6,6,6,6,12,12]`.

## 3. Mappe C60 → Heawood

A5 agisce **regolarmente** sui 60 vertici di C60 (T266) e **solo banalmente** su Heawood → l'unica mappa equivarante è **costante**. La corrispondenza Heawood come ponte di incidenza è **REFUTED**; mappe non equivarianti che preservino incidenza: OPEN.

## 4. Triangolazione di C60

Fan canonico: pentagono→3 triangoli, esagono→4 → **116 triangoli, 84 diagonali, 174 spigoli, Eulero 2**, diagonali disgiunte dagli spigoli originali.
- **Non I-invariante**: preservazione media delle diagonali sotto le 59 rotazioni non banali ≈ `0.34`, max `0.67`.
- Esistenza di una triangolazione I-invariante: **OPEN** (l'aritmetica delle orbite non la esclude).
- Piano di Fano dentro la triangolazione: **OPEN** per la versione non equivariante; la versione equivariante è **REFUTED** dall'ostruzione di gruppo.

## 5. Q6 = ipercubo a 6 bit

Confermato dal modello esistente (`audit_c60_q6_vertex_bijection.py`): 64 vertici, adiacenza Hamming-1, 192 spigoli, autogrupo `B6` ordine 46080.
- **A5 ↪ B6**: azione esotica di A5 sulle 6 assi C5 (= azione su 6 punti di S6) → azione su coordinate del cubo → aut_roomorfismi genuini del cubo (peso di Hamming preservato, verificato su tutti i 64×60).
- **Orbite di A5 sui 64 vertici: `[1,1,6,6,10,10,15,15]`** — vertici fissi `{0,63}` (i due poli), nessuna orbita da 60.
- Ipotesi "orbita 60 + 4 fissati": **REFUTED**.
- Orbite A4 su Q6: `[1,1,3,3,4,4,6,6,6,6,12,12]` — massima orbita 12.

## 6. Canale Fano 7+7 di Q6

La partizione `1+7+7+49` contiene due blocchi da 7 = parti di Heawood; l'identificazione canonica resta **OPEN** (l'audit esistente non la asserisce). Le 8 etichette sign-triple di T265 sono una struttura diversa: nessuna corrispondenza 7↔8 imposta.

## 7. Jitterbug

C60 condivide I_h con icosaedro/cubottaedro/Jessen, ma la triangolazione canonica non è covariante → nessuna azione canonica del Jitterbug sulle incidenze Fano: **OPEN**.

## Etichette epistemiche

`PROVED`: ostruzione A5 in Aut(Heawood) e PSL(2,7) (Lagrange + semplicità).
`EXACT_CERTIFICATE`: Heawood/Fano, autogrupi e orbite, A4 comune, triangolazione, azione A5 su Q6.
`REFUTED`: azione non banale A5→Heawood; mappe equivarianti C60→Heawood; ipotesi 60+4 su Q6.
`OPEN`: triangolazione I-invariante, piano di Fano non equivariante in C60, mappa canonica Q6-Fano, sollevamento Jitterbug.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t267_heawood_c60_incidence.py --output research/T267_HEAWOOD_C60_Q6.json
PYTHONPATH=. python3 -m unittest tests.test_t267_heawood_c60_incidence -v
```

## Conclusione scientifica

**Heawood non risolve l'ostruzione d'incidenza**: il suo autogrupo (336/168) non contiene A5, e l'azione di A5 su Q6-6-cube ha orbite massime 20, non 60. La parte dell'ostruzione che resta: la simmetria rotazionale A5 vive su C60 e (parzialmente, via A4) su Heawood, ma non esiste ponte equivarante; il canale Fano 7+7 di Q6 è compatibile solo attraverso il sottogruppo comune A4 o mappe non equivarianti ancora da classificare.
