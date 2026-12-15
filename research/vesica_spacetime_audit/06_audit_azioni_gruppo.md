# Audit delle azioni di gruppo su Q6 — risposta alla review

Script: `scripts/audit_q6_group_actions.py` → `audits/Q6_GROUP_ACTIONS.json`.

La review (analisi esterna) ha proposto di distinguere partizione
combinatoria e decomposizione in moduli, e di calcolare orbitali,
caratteri e commutante per le azioni naturali invece di imporre
S₇. Questo audit esegue esattamente questo programma.

## 1. Il punto decisivo della review — verificato

**Ogni azione di permutazione sui 7 stati non di riferimento
rende il settore da 7 riducibile**: il vettore `u = e₁+…+e₇` è
invariato, quindi contiene il modulo banale. Verificato: nessuna
lettura "i due 7 sono irriducibili" è possibile finché l'azione è
permutazionale sulle coordinate. Conseguenza: servono azioni non
banali o si accetta la molteplicità.

## 2. Le azioni definite nel progetto

| Azione | Gruppo | Orbitali su 64 pt | Decomposizione |
|--------|--------|-------------------|----------------|
| Z₂³ regolare per fattore | Z₂³×Z₂³ (64) | 64 | 64 caratteri 1-dim; swap fonde le coppie (a,b)↔(b,a) |
| **GL(3,2) su F₂³** (i 7 devianti = punti del piano di Fano) | 168 | 5 su T | C[T] = **2·1 ⊕ V₆** |
| GL(3,2)×GL(3,2) indipendente | 28224 | 25 | **4·1 ⊕ 2(V₆,1) ⊕ 2(1,V₆) ⊕ (V₆,V₆)** = 4+12+12+36 |
| GL(3,2) diagonale | 168 | 66 | 5·1 ⊕ 6·V₆ ⊕ 1·V₇ ⊕ 2·V₈ (=64); V₆⊗V₆ = 1+2·6+7+2·8 (=36) |
| **B3 = S4×Z2** (isometria esatta del carrier, T199) | 48 | — | 4·1⁺+4·1⁻+2·2⁺+2·2⁻+6·3⁺+2·3⁻+2·3'⁺+6·3'⁻ — **nessun irriducibile di dim 7** |
| S₇×S₇ (modello ausiliario della review) | — | — | stessa aritmetica 4+12+12+36, ma irriducibili diversi |

## 3. Cosa emerge

- **La scomposizione 4+12+12+36 non è un artefatto di S₇**: qualunque
  gruppo che agisca 2-transitively sui 7 devianti (GL(3,2) è il
  candidato naturale: i 7 stati non nulli di F₂³ sono i punti del
  piano di Fano) produce la stessa allocazione di dimensioni.
  Cambiano gli irriducibili (V₆ di GL(3,2) vs standard di S₇), non
  i numeri.
- **Sotto il gruppo certificato B3** la partizione 1+7+7+49 non è
  né isotipica né decomponibile in irriducibili di dim 7: i settori
  da 7 restano sottospazi invarianti, non componenti.
- **La scelta del gruppo resta il bivio**: Z₂³ regolare dà 64
  caratteri banali; GL(3,2) dà la struttura 4+12+12+36; B3 dà la
  simmetria geometrica misurata. Nessuna azione rende i due 7
  irriducibili come moduli di permutazione.

## 4. Verifiche eseguite nello script

- GL(3,2) enumerato: 168 elementi, 6 classi {1,21,56,42,24,24}
- Tavola dei caratteri PSL(2,7): ortogonalità verificata in script
- C[T] = 2·1 ⊕ V₆ controllato per molteplicità **e** dimensioni
- Prodotto e diagonale: molteplicità via prodotti scalari di
  caratteri; check di consistenza incrociato superato
  (mult_diag = 4δ + molteplicità di V₆⊗V₆)
- Orbitali = commutante: Burnside su X×X per azione diagonale

## 5. Esito

| Voce | Stato |
|------|-------|
| Partizione 1+7+7+49 | EXACT (confermata) |
| Settori 7 irriducibili | **ESCLUSA** per ogni azione di permutazione |
| 4+12+12+36 | VERIFICATA sotto GL(3,2)×GL(3,2) e S₇×S₇ (modelli) |
| Gruppo naturale | **OPEN**: B3 è l'unico certificato; GL(3,2) è il candidato combinatorio naturale; la scelta va dichiarata, non fitta |
