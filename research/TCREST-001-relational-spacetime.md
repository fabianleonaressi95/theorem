# TCREST-001 — Costruzione relazionale dello spazio-tempo

**Stato**: specifica completa del teorema candidato. **Nessuna parte
della tesi unitaria è PROVED**; i componenti consolidati sono
citati dal canone, i passaggi fondativi restano OPEN/CONDITIONAL.
**Collegamento**: issue #1332.

## 1. Punto di partenza

```
AX-POINT-001:  ∃ P : Point(P)
REL-IDENTITY-002:  ∀ P,Q : P=Q ∨ P≠Q   (logica classica, kernel-checked)
```

La collezione `X` di punti non ha cardinalità imposta. Tre
informazioni possibili per costruire la geometria:

- **separazione** tra punti → metrica;
- **propagazione dei segnali** → relazione spazio/tempo;
- **ordine causale** tra eventi → struttura conformale.

## 2. Percorso A — distanza tra punti

```
d : X×X → ℝ≥0
  (i)   d(P,Q) = 0  ⇔  P = Q
  (ii)  d(P,Q) = d(Q,P)
  (iii) d(P,R) ≤ d(P,Q) + d(Q,R)
```

Le tre proprietà + non negatività definiscono una metrica. Da essa:

```
S(P,r) = {Q : d(P,Q) = r}     sfera
B(P,r) = {Q : d(P,Q) ≤ r}     palla
```

**Stato**: PROVED come costruzione standard (CANON-TOP-*,
CANON-GEO-037). Il tempo non è ancora comparso — la metrica da sola
non lo produce.

## 3. Percorso B — propagazione della luce

Con `c` finita e universale:

```
Δt = d(P,Q) / c          tempo di percorrenza del segnale
```

È un **tempo di propagazione**, non il tempo proprio di un
osservatore (che richiede traiettoria + metrica spazio-temporale).

Lunghezza d'onda nulla in Minkowski:

```
c²dt² − dx² − dy² − dz² = 0   ⇒   c·dt = √(dx²+dy²+dz²)
```

**Stato**: PROVED come relazione (CANON-DIF-043/045). Richiede già
la metrica lorentziana: è un *output* della struttura, non una sua
base.

## 4. Percorso C — causalità (il più generale)

Relazione `E₁ ≼ E₂` (E₁ nel passato causale di E₂) senza metrica
iniziale. Malament (CANON-DIF-052): sotto forte causalità,
iperbolicità globale, distinguibilità e orientabilità, la
struttura causale determina la **geometria conforme**:

```
g' = Ω² g
```

La causalità recupera i coni di luce ma **non la scala**: serve
una misura di volume (CANON-DIF-054).

## 5. Prova condizionata di ricostruzione (data Malament + volume)

Ipotesi: `M` varietà spazio-temporale liscia connessa
4-dimensionale, metrica lorentziana `g`, condizioni causali di
Malament; conosciuti:

1. relazione causale tra eventi;
2. misura di volume spazio-temporale;
3. costante di conversione unità spaziali/temporali.

Allora la metrica lorentziana è ricostruita a meno di convenzioni:

- Malament fornisce la classe conforme `g' = Ω²g`;
- in 4 dimensioni `dV_{g'} = Ω⁴ dV_g` perché `det(Ω²g)=Ω⁸det g` e
  `√|det|` porta a `Ω⁴`;
- conoscendo `dV`, `Ω = (dV_{g'}/dV_g)^{1/4}` è determinato;
- `g = Ω⁻² g'`.

**Stato**: **CONDITIONAL** — dimostrato *data* Malament e la
misura di volume; **non** dimostrato che `M`, la causalità o il
volume discendano da AX-POINT-001. Quello resta il problema
fondazionale aperto.

## 6. Percorso D — ingrandimento frattale

```
r_n = r_0 λ^{-n},   λ>1
d_n(Q,R) = d(Q,R)/r_n
lim (X, d_n, P)  →  spazio tangente (se esiste)
```

Autosimilarità = proprietà da verificare, non presupposto
(POM-001, CANON-GEO-037…060). Un'intervallo nullo lorentziano
(`s²=0`, eventi distinti) **non è una metrica positiva**
(CANON-DIF-060): la "distanza" di TCREST-001 va specificata per
tipo di separazione.

## 7. Gerarchia delle componenti

| ID | Componente | Stato |
|---|---|---|
| AX-POINT-001 | esistenza di un punto | assioma |
| REL-IDENTITY-002 | identità/distinzione | logica (PROVED) |
| GEO-METRIC-003 | distanza, sfere, palle | estensione |
| LIGHT-PROP-004 | `Δt=d/c`, intervallo nullo | estensione fisica |
| CAUSAL-ORDER-005 | `≼`, coni di luce | estensione |
| LORENTZ-RECON-006 | Malament + volume → `g` | CONDITIONAL |
| FRACTAL-SCALE-007 | coni tangenti, autosimilarità | OPEN |

## 8. Piano di verifica — tre modelli da confrontare

| Modello | Informazione iniziale | Ricostruisce |
|---|---|---|
| A | distanze | geometria metrica |
| B | coni di luce | geometria conforme |
| C | causalità + volume | metrica lorentziana |

Test di degenerazione richiesti:

- due punti coincidenti;
- due punti distinti a distanza positiva;
- distanza nulla tra eventi distinti (`s²=0`);
- eventi causalmente incomparabili;
- geometrie con più scale locali;
- limiti di ingrandimento non univoci.

## 9. Tesi ambiziosa (non ancora dimostrata)

```
Esistenza → Distinzione → Relazione → Geometria → Tempo → Spazio-tempo
```

Il compito è dimostrare **quali passaggi sono inevitabili, quali
richiedono ipotesi, quali ammettono modelli alternativi** — non
ripetere Lorentz o Malament.

## 10. Implementazione nel repository

Modulo candidato: `foundations/spacetime_reconstruction/` con:

- specifiche dei tre percorsi (A/B/C) come oggetti tipizzati;
- prova condizionata §5 formalizzata come catena di implicazioni
  (Malament → conforme; volume → scala);
- test di degenerazione;
- stato per voce: PROVED / CONDITIONAL / OPEN.

La tesi completa **non** sarà marcata PROVED finché la parte
fondazionale (punto → strutture) non sarà verificata.
