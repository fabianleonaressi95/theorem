# Teorema di decomposizione ANOVA e compatibilità stratificata per Q6

**Stato: CERTIFICATO** — `scripts/audit_q6_stratified_theorem.py` →
`audits/Q6_STRATIFIED_THEOREM.json` (tutti i controlli EXACT).
Consolida i risultati delle PR #1351, #1354, #1355.

## Enunciato

Sia `T = F₂³` (8 elementi) e `H = T_L × T_R` (64 stati).
Sullo spazio delle funzioni `F = C^H` con prodotto scalare
uniforme valgono tre livelli distinti.

### Livello I — simmetrie compatibili

| Struttura | Gruppo di automorfismi | Ordine | Verifica |
|-----------|------------------------|--------|----------|
| `(T,+)` somma in F₂³ | `Aut(+) = GL(3,2)` | 168 | esaustivo su 8! |
| `(T,d_H)` metrica di Hamming | `Aut(d_H) = B₃ = Z₂³⋊S₃` | 48 | esaustivo su 8! |
| entrambe | `Aut(+,d_H) = S₃` | 6 | intersezione |

**Non esiste un gruppo più grande che preservi entrambe le
strutture.** La simmetria esatta della struttura arricchita
`(T,+,d_H)` è solo S₃.

### Livello II — decomposizione canonica

`C[T] = 1 ⊕ V` con `dim V = 7` (funzioni a media zero), e
quindi, per il prodotto tensoriale:

```
F = C[T×T] = 1 ⊕ V_L ⊕ V_R ⊕ (V_L ⊗ V_R)
64 = 1 + 7 + 7 + 49
```

I proiettori ANOVA (media globale, medie marginali) sono
ortogonali, idempotenti e **canonici**: non dipendono dalla
scelta di base dei 7 stati non nulli. La decomposizione è
unica per la struttura prodotto + misura uniforme.

### Livello III — raffinatezza di GL(3,2)

GL(3,2) fissa 0 e agisce in modo **2-transitivo** sui 7 vettori
non nulli (verificato su tutte le 42 coppie ordinate). Ne segue:

```
C[T]   = 2·1 ⊕ V₆        (non 1+7 irriducibile)
C[D]   = 1 ⊕ V₆          (sui devianti)
```

Ogni settore da 7 si raffina come `7 = 1+6`, e il misto:

```
49 = (1+6_L) ⊗ (1+6_R) = 1 + 6_L + 6_R + 36
```

con `V₆_L ⊠ V₆_R` irriducibile di dimensione 36 per il gruppo
prodotto. Il quadro completo sotto `GL(3,2)_L × GL(3,2)_R`:

```
64 = 4·1 + 2·V₆_L + 2·V₆_R + (V₆⊠V₆)  =  4 + 12 + 12 + 36
```

**Il risultato più forte**: le orbite di `GL(3,2)×GL(3,2)` su
T×T sono esattamente `{49, 7, 7, 1}` — **la partizione di
deviazione coincide con la partizione orbitale** del gruppo
naturale. Non è un'analogia: è la stessa partizione.

## Tabella delle orbite (certificata)

| Gruppo | su T | su T×T |
|--------|------|--------|
| GL(3,2) | {1, 7} | — |
| B₃ | {8} | {64} |
| S₃ | {1,1,3,3} | 16 orbite (taglie 9,9,9,9,3×8,1×4) |
| GL×GL | — | **{49,7,7,1}** |
| B₃×B₃ | — | {64} |

## Regola di Leibniz (livello IIIb — operazioni)

Per le differenze finite `Δ_i f(x) = f(x+e_i) − f(x)` su F₂³:

```
Δ_i(fg) = (Δ_i f)·g + f·(Δ_i g) + (Δ_i f)·(Δ_i g)
```

esatta (errore ~1e-15). È la regola attorta caratteristica del
differenziale finito — **non** il termine nullo del continuo.
Il difetto `(Δf)(Δg)` si distribuisce sui settori secondo la
tabella di #1355: non è confinato al 49.

## Cosa il teorema NON dice (vincoli permanenti)

1. `1+7+7+49` è canonica rispetto a prodotto e media — **non** è
   una scomposizione in irriducibili per un gruppo qualsiasi.
2. La regola di Leibniz è quella delle differenze finite.
3. Il teorema **non seleziona** tra GL(3,2) e B₃: sono i gruppi
   di due strutture diverse della stessa struttura arricchita.
   La scelta richiede un principio esterno (incidenza vs metrica).
4. La geometria binoculare e la Tetraktys **non generano** questa
   struttura (escluso in #1352, #1353): sono visualizzazioni o
   modelli fisici possibili, non generatori.

## Conseguenza per la presentazione

La tesi a strati diventa teorema: la costruzione non cerca una
simmetria universale; separa struttura algebrica (GL(3,2)),
metrica (B₃) e statistico-tensoriale (ANOVA), e dimostra le
compatibilità esatte dove esistono. I ponti non costruiti
(Eisenstein→Q6, FEEC→settori, Zeckendorf→stati) restano
problemi aperti dichiarati.
