# Tetraktys → Fano: test esaustivo — FALLISCE

Script: `scripts/audit_tetraktys_fano.py` → `audits/TETRAKTYS_FANO.json`.

Proposta: la Tetraktys (1+2+3+4 = 10 punti) potrebbe generare un
riferimento + 7 punti con la struttura di incidenza del piano di
Fano, chiudendo la catena
`Tetraktys → 1+7 → F₂³ → Fano → GL(3,2)` e hence
`(1+7)×(1+7) = 1+7+7+49`.

## Test eseguito (esaustivo, non campionato)

La Tetraktys è modellata come reticolo triangolare T₄
(`{(x,y): x,y≥0, x+y≤3}`, 10 punti). Spettro delle rette
collineari del reticolo: 18 segmenti di 2, **3 rette di 3**,
**3 rette di 4** — solo **15 terne collineari** in tutto il
reticolo.

Per **tutti i 120 sottoinsiemi da 7 punti** (e tutti i
sottoinsiemi da 8, 9, 10) si verifica l'assiomatica di Fano:
7 terne, ogni coppia in esattamente una terna, ogni punto su 3
terme.

**Esito: 0 configurazioni di Fano.** Il miglior sottoinsieme da
7 contiene 8 terne collineari ma fallisce la copertura delle
coppie. Le 3+3 rette di 3 e 4 punti del reticolo non possono
produrre le 7 rette di Fano (servirebbero 7 terne distinte con
ogni punto su esattamente 3: il reticolo non ha abbastanza
struttura d'incidenza — le sue "rette" sono segmenti euclidea
e si intersecano in modi che violano l'assiomatica).

## Perché fallisce (struttura)

Il piano di Fano è una geometria **proiettiva finita**: ogni
coppia di punti determina una retta, e ogni retta contiene
esattamente 3 punti. Il reticolo triangolare ha rette di
lunghezza variabile (2, 3, 4 punti) e le sue terne collineari
condividono punti in modo non uniforme — la relazione di
collinearità euclidea non è quella di incidenza proiettiva.
Sovrapporre i due disegni è un'analogia grafica, non
un'identificazione: la Tetraktys non è un modello generatore
della struttura di Fano.

## Cosa sopravvive della catena

| Anello | Stato |
|--------|-------|
| Tetraktys → 1+7 | **ESCLUSA** come generazione canonica (test esaustivo) |
| 1+7 → F₂³ → Fano → GL(3,2) | ESATTA come costruzione algebrica diretta (PR #1351) — non serve la Tetraktys |
| (1+7)×(1+7) = 1+7+7+49 | EXACT come partizione (PR #1342) |
| **Leibniz** `d(ab)=a·db+b·da` | **SOPRAVVIVE**: la regola di Leibniz è esattamente la struttura del prodotto tensoriale — il settore misto 49 = 7×7 *è* il cross-term `a_L·db_R + b_R·da_L` della decomposizione C[T]⊗C[T]. Questo legame è algebrico, non geometrico, e non dipende dalla Tetraktys |
| Zeckendorf | strato di codifica indipendente; serve una mappa stato→intero esplicita (M8 resta OPEN) |
| Zernike | base di modi ottici; "7 modi" non è troncamento naturale (PR #1346) |

## Esito

La catena proposta si rompe al primo anello: la Tetraktys non
contiene il piano di Fano. La parte che resta solida è la
struttura algebrica `T = F₂³`, `C[T] = 2·1 ⊕ V₆`, e il prodotto
`(1+7)×(1+7) = 1+7+7+49` — che è già stata verificata senza
bisogno della Tetraktys.
