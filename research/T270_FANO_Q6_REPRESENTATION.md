# T270 — Ponte rappresentazionale Fano–Q6

**Stato:** `PASS_FANO_Q6_REPRESENTATION_BRIDGE`.
**Branch:** `research/devin-t270-fano-q6-representation` · **Base:** `research/devin-t267-heawood-c60-incidence` · **Collegamenti:** #1606 (T267), #1607 (T268), #1605 (T266), issue #398.

## 1. Azione di A5 su Q6 come rappresentazione

L'azione di A5 sulle 6 assi C5 (rappresentazione di permutazione a 6 lettere) induce l'azione sui 64 vertici del 6-cube = **somma esterna** `⊕_{k=0}^{6} Λ^k V` con `V = 1 ⊕ 5`.

Decomposizione in irriducibili di A5 (dimensioni `1, 3a, 3b, 4, 5`; le due classi di ordine 5 danno valori uguali sui caratteri di permutazione, quindi `3a+3b` riportate insieme):

| Spazio | Dim | 1 | 4 | 5 | 3+3̄ |
|---|---|---|---|---|---|
| Λ⁰ | 1 | 1 | 0 | 0 | 0 |
| Λ¹ | 6 | 1 | 0 | 1 | 0 |
| Λ² | 15 | 1 | 1 | 2 | 0 |
| Λ³ | 20 | 2 | 2 | 2 | 0 |
| Λ⁴ | 15 | 1 | 1 | 2 | 0 |
| Λ⁵ | 6 | 1 | 0 | 1 | 0 |
| Λ⁶ | 1 | 1 | 0 | 0 | 0 |

**Il sottospazio a 3 dimensioni di A5 non appare in nessun peso**: la rappresentazione di permutazione di A5 su 6 punti e le sue potenze esterne restano nel span di `{1,4,5}`.

## 2. Restrizioni ad A4 (con isomorfismo esplicito verificato)

Le tre azioni di A4 (C60, Heawood, Q6) sono rappresentazioni di permutazione diverse dello stesso gruppo astratto; l'allineamento usa un **isomorfismo A4→A4 verificato come omomorfismo su tutte le 144 coppie** (costruito per parole in generatori).

Caratteri di permutazione (punti fissi) decomposti negli irriducibili di A4 (`1, ω, ω², 3`):

| Modulo | dim | 1 banale | 3-dim | ciascuna 1-dim |
|---|---|---|---|---|
| C60 | 60 | 5 | 15 | 5 |
| Heawood | 14 | 4 | 2 | 2 |
| Q6 | 64 | 12 | 12 | 8 |

Costituenti comuni via A4: il banale è presente ovunque; la 3-dim compare in tutte e tre (molteplicità 15/2/12); le due 1-dim non banali compaiono ovunque.

## 3. Lato PSL(2,7)/Fano

Il carattere di permutazione di Heawood sotto A4 è il dato di confronto; la decomposizione completa rispetto agli irriducibili di PSL(2,7) (dimensioni `1,3,3̄,6,7,8`) resta **OPEN** (richiede i dati di classe sulle 168 collineazioni). **Nessuna identificazione A5=PSL(2,7)** è fatta o suggerita.

## Etichette epistemiche

`EXACT_CERTIFICATE`: decomposizione degli spazi peso, molteplicità A4, isomorfismo verificato.
`OPEN`: decomposizione PSL(2,7) completa, interpretazione geometrica delle molteplicità.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t270_fano_q6_representation.py --output research/T270_FANO_Q6_REPRESENTATION.json
PYTHONPATH=. python3 -m unittest tests.test_t270_fano_q6_representation -v
```
