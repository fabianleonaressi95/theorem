# TCREST-001 — Teorema di costruzione relazionale dello spazio-tempo

> **Nota**: la specifica completa a tre percorsi + prova condizionata
> + piano di verifica è in `research/TCREST-001-relational-spacetime.md`.
> La controparte vesica/diamante causale è in
> `research/TCREST-VESICA-001.md`.

**Stato**: teorema **candidato OPEN** — nessuna parte è dimostrata
come tesi unitaria; i lemmi hanno stati misti.
**Collegamento**: issue #1332; `axioms/AX-POINT-001.md`,
`axioms/AX-IDENTITY-002.md`, `axioms/EXTENSIONS.md`.

## Enunciato candidato

> Una struttura spazio-temporale può essere costruita a partire
> dall'esistenza dei punti, dalla loro identità o distinzione e da
> relazioni di separazione, introducendo condizioni precise che
> permettano di definire distanza, tempo ed eventi.

Versione condizionata:

```
Relazioni tra punti + struttura di separazione
  + ordine temporale + informazione di scala
      ⇒  Struttura spazio-temporale
```

## I quattro lemmi

| Lemma | Contenuto | Stato |
|---|---|---|
| **A — Distinzione** | `x=y ∨ x≠y` | **PROVED** (logica classica; `identity_or_distinction` in `AXPoint.lean`) |
| **B — Separazione** | condizioni affinché la relazione tra punti generi una distanza `d` | **CONDITIONAL** — richiede EXT-GEOM-*; `d(x,y)=0 ⇔ x=y` è una proprietà da imporre, non un teorema |
| **C — Temporalità** | quando una relazione orientata tra eventi definisce un ordine temporale | **OPEN** — vedi sotto, tre candidati |
| **D — Ricostruzione** | strutture precedenti + ipotesi ⇒ geometria lorentziana | **CONDITIONAL/OPEN** — Malament (CANON-DIF-052) copre il caso causale→conforme; la parte "dal punto" resta da dimostrare |

## Tre candidati per l'origine del tempo (da confrontare)

Nessuno escluso a priori:

1. **Distanza + successione**: `Δt = d(P,Q)/v` — il tempo come
   tempo di percorrenza; semplice ma non universale.
2. **Tempo di luce**: `Δt = d(P,Q)/c` — legato alla costante `c`;
   richiede già una nozione di luce/velocità massima.
3. **Ordine causale**: relazione `≺` tra eventi senza metrica
   iniziale — la via di Malament–Zeeman; la più generale, ma
   richiede condizioni di distinguibilità (CANON-DIF-055).

La strategia è **confrontare i tre**: se una costruzione produce una
geometria equivalente a Lorentz, è un risultato; se produce qualcosa
di più generale, è un contributo; se sono incompatibili, la
mappa delle incompatibilità è comunque un risultato.

## Il ruolo di Malament (CANON-DIF-052)

Il teorema di Malament (1977) è il risultato consolidato più
vicino: sotto forte causalità, iperbolicità globale,
distinguibilità e orientabilità temporale, la **struttura causale
determina la geometria conforme**. Non determina la scala metrica:
serve una misura di volume (CANON-DIF-054).

TCREST-001 non ripete Malament: la domanda è se la struttura
causale (o le relazioni di separazione) possa essere *costruita*
dalle relazioni tra punti, invece di assunta.

## Cosa NON si assume

- la formula di Lorentz non è il punto di partenza: è un output
  candidato da ricostruire;
- nessuna simulazione è una dimostrazione;
- il continuo di eventi non è conseguenza del solo assioma:
  richiede la struttura continua (livello 1–2);
- la metrica non è una conseguenza della sola distinzione.

## Struttura della verifica

- **PROVED**: teoremi già dimostrabili nella logica e nella
  geometria standard (es. Lemma A).
- **CONDITIONAL**: validi solo con ipotesi geometriche/causali
  aggiuntive (es. Lemma B con EXT-GEOM-*; Malament con le sue
  quattro condizioni).
- **OPEN**: la tesi unitaria — la costruzione completa a partire
  dal punto.

## Catena aggiornata

```
AX-POINT-001      ∃ x ∈ U : Point(x)                    [fatto]
AX-IDENTITY-002   ∀ x y : x=y ∨ x≠y                     [logica]
GEO-DISTANCE      d(x,y), d=0⇔=                          [estensione]
TIME-STRUCTURE    Δt: 3 candidati (d/v, d/c, causale)    [OPEN]
EVENT-SPACETIME   E=(P,t), intervallo                    [estensione]
LORENTZ           invarianza / Malament                  [estensione]
MULTISCALE        sfere, scala, frattali                 [POM-001]
```

## Prossimi passi concreti

1. Formalizzare il Lemma B: quali relazioni `R(x,y)` generano una
   metrica (condizioni di simmetria, positività, disuguaglianza
   triangolare) — candidata: assiomi di una "pre-metrica".
2. Formalizzare il Lemma C per ciascuno dei tre candidati e
   confrontare i modelli.
3. Verificare se la "informazione di scala" di Malament può essere
   lett come una struttura aggiuntiva al canone (misura di volume).
