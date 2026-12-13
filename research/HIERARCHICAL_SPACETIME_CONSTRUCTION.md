# Costruzione gerarchica dello spazio-tempo — programma

**Stato**: programma di ricerca, nessun teorema dimostrato.
**Collegamento**: issue #1332; `axioms/AX-POINT-001.md`,
`axioms/AX-IDENTITY-002.md`, `axioms/EXTENSIONS.md`.

## Obiettivo

Il "primo grande teorema" candidato del programma:

> **Costruzione gerarchica dello spazio-tempo a partire
> dall'esistenza e dalla distinzione dei punti.**

Non è ancora dimostrato. La catena di dipendenze è precisa e ogni
anello va giustificato come teorema o come estensione dichiarata.

## Catena delle dipendenze

```
AX-POINT-001          ∃ x ∈ U : Point(x)              [fatto]
AX-IDENTITY-002       ∀ x y : x=y ∨ x≠y               [logica classica]
GEO-DISTANCE          d:P×P→ℝ≥0, d(x,y)=0⇔x=y          [estensione]
TIME-STRUCTURE        relazione temporale / Δt         [OPEN]
EVENT-SPACETIME       E=(P,t), intervallo              [estensione]
LORENTZ               invarianza dell'intervallo       [estensione]
MULTISCALE            sfere, scala, frattali           [POM-001]
```

## Cosa è già noto (onesto)

- La distinzione è logica, non geometria (kernel-checked in
  `AXPoint.lean`).
- La metrica euclidea `d(x,y)=√Σ(xᵢ−yᵢ)²` è un'estensione
  standard, non una derivazione.
- `Δt = d/v` è il tempo di percorrenza a velocità `v`: una
  *scelta* di unità, non una definizione universale del tempo.
- L'intervallo di Minkowski e l'invarianza di Lorentz sono
  strutture consolidate (CANON-DIF-041…045), non conseguenze.
- In relatività generale la relazione distanza–tempo è più
  profonda di `d/c`: dipende dalla metrica e dalla sezione
  temporale.

## Il compito dimostrativo

Per ogni freccia della catena, decidere:

1. **teorema**: segue dalle assunzioni precedenti;
2. **estensione**: richiede un nuovo assioma/struttura —
   dichiararlo in `axioms/EXTENSIONS.md`;
3. **open**: nessuna delle precedenti — registrare la domanda.

Il risultato utile non è "dimostrare tutto", ma una **mappa
verificata** di che cosa è derivabile, che cosa è scelto, che cosa
è sconosciuto.

## Tabelle dei casi (per la specifica)

Evento `E=(P,t)`:

| Spazio | Tempo | Interpretazione |
|---|---|---|
| stesso punto | stesso istante | evento coincidente |
| punti distinti | stesso istante | separazione spaziale |
| stesso punto | istanti diversi | separazione temporale |
| punti distinti | istanti diversi | separazione spazio-temporale |

La classificazione di Minkowski (`s²<0`, `=0`, `>0`) estende questa
tabella e va registrata come estensione, non come conseguenza.

## Domande aperte

- La distinzione tra punti fonda lo spazio; la distinzione tra
  eventi fonda il tempo — quale legge le lega?
- Quale numero minimo di strutture aggiuntive produce uno
  spazio-tempo coerente?
- Compatibilità frattale–Lorentz: vedi EXT-REL-002 /
  CANON-DIF-050 — OPEN.

## Regole

- Nessuna freccia viene marcata "derivata" senza dimostrazione o
  riferimento a un teorema del canone.
- Le estensioni si accumulano in `axioms/EXTENSIONS.md` con il
  loro prerequisito minimo.
- Se una costruzione richiede una scelta non canonica (es.
  convenzione di segno della metrica), la scelta va dichiarata.
