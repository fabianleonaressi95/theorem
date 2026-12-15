# AX-POINT-001 — Esiste almeno un punto

- **ID**: `AX-POINT-001`
- **Tipo**: assioma primitivo (non dimostrabile, non falsificabile nel sistema)
- **Fonte**: conferma esplicita dell'autore in conversazione del 13-12-2026;
  precisazioni successive dello stesso giorno; issue #1332
- **Stato**: ATTIVO — fondamento del programma deduttivo
- **Formalizzazione**: `formalization/Point/AXPoint.lean` (kernel-checked,
  senza Mathlib)

## Formulazione

```
∃ x ∈ U : Point(x)
```

 dove `U` è l'universo degli oggetti (non identificato a priori con i
punti) e `Point : U → Prop` è un predicato primitivo che seleziona i
punti. In forma tipata minima:

```
axiom U : Type            -- universo degli oggetti (infrastruttura)
axiom Point : U → Prop    -- predicato primitivo
axiom AX_POINT_001 : ∃ x : U, Point x
```

`U`, `Point` e il linguaggio `ℒ₀ = {Point}` sono **infrastruttura
formale**; `AX_POINT_001` è l'unico **assioma geometrico**.

L'assioma afferma **solo** che esiste almeno un punto. Non è
`∀ x y, Point x → Point y → x = y` (unicità), non fissa cardinalità
dell'estensione di `Point`, non privilegia alcun punto.

## Tre piani distinti

- **Linguaggio**: `ℒ₀ = {Point}` — un solo simbolo non logico. Non si
  usa il linguaggio di Hilbert (contiene già rette, piani, incidenza)
  né quello di Tarski (incorpora interposizione ed equidistanza).
- **Logica**: nucleo = logica del primo ordine classica con
  uguaglianza. Estensioni dichiarate, non invisibili: primo ordine
  intuizionista (prove costruttive), seconda ordine (quantificazione
  su proprietà/relazioni), logica libera (termini non denotanti).
- **Ontologia**: universo `U` + predicato `Point`.

## Interpretazione A (adottata) vs B (alternativa)

| | A — predicato su universo | B — tipo matematico |
|---|---|---|
| Formale | `U : Type`, `Point : U → Prop`, `∃ x, Point x` | `Point : Type`, `Nonempty Point` |
| Punto | categoria di oggetti dentro `U` | coincide con l'intero tipo |
| Apertura | `Point` non esaurisce `U`: rette, sfere, numeri, operatori possono comparire senza essere "punti" | ogni oggetto del tipo è un punto |
| Adozione | **sì** — preserva l'apertura ontologica | mantenuta nel file Lean per confronto |

## Cosa NON è imposto

- **unicità**: sono ammessi un punto solo, due o più punti;
- **cardinalità**: insiemi finiti, numerabili, non numerabili,
  strutture continue/discrete/miste restano tutti possibili;
- **relazioni**: incidenza, ordine, adiacenza non sono postulate;
- **metrica**: distanza, norma, raggio non esistono ancora;
- **struttura**: coordinate, dimensione, topologia, orientazione,
  campo scalare, spazio ambiente — tutto da costruire;
- **numeri**: nessun sistema numerico è presupposto.

La distinzione da preservare:

```
esistenza  ⇏  unicità  ⇏  limite di cardinalità
```

## Presupposto logico

L'assioma non vive nel vuoto: presuppone un linguaggio
`ℒ₀ = {Point}`, un universo `U` e una logica per interpretare
l'esistenza. La logica è il sistema di deduzione, non un secondo
assioma geometrico nascosto. Riferimento sulla distinzione
linguaggio/assomi: M. Beeson, *Foundations of Geometry*.

## Precedenti fondazionali (priorità bibliografica)

Il punto come nozione primitiva **non è nuovo**; la formulazione
"unico assioma geometrico iniziale" va confrontata con:

| Tradizione | Cosa postula | Differenza da AX-POINT-001 |
|---|---|---|
| Hilbert, *Grundlagen der Geometrie* (1899) | Punti, rette, piani primitivi + assiomi di incidenza, ordine, congruenza, parallelismo, continuità | Hilbert aggiunge subito strutture relazionali; AX-POINT-001 si ferma all'esistenza |
| Tarski, geometria elementare | Solo punti come oggetti primitivi, ma con interposizione ed equidistanza come relazioni primitive + assiomi | Un solo tipo di oggetto ≠ un solo assioma |
| Peano (1889) | Zero, successore, induzione | L'esistenza di un elemento non costruisce l'aritmetica; `P` non è uno "zero" |
| ZFC | Insieme vuoto assiomatico + assiomi di costruzione | Analogo nello spirito minimalista, ma l'oggetto è un punto geometrico, non un insieme |
| Teoria dei tipi (Lawvere, ETCS) | Tipo `Point` con operazioni | Formalizzazione alternativa, non identica a quella in logica del primo ordine |

**Valutazione**: l'idea di punto primitivo è nota; l'impostazione
"esistenza di almeno un punto come unico nucleo, da cui costruire
strutture per livelli" è una domanda di ricerca distinta e va trattata
come possibile contributo originale — senza attribuire priorità storica
non verificata.

## Argomento dei modelli (kernel-checked in Lean)

Il file `formalization/Point/AXPoint.lean` dimostra per l'interpretazione
A (predicato su universo):

- modello `M₃`: `U = {a,b,c,d}`, `Point^M = {a,b,c}` — assioma
  soddisfatto, `Point` **non** esaurisce `U` (`d` non è un punto);
- modello `M₁`: un solo punto in un universo più ampio — l'unicità
  *può* valere ma non è imposta;
- modello `M_ℕ`: punti sui pari di `ℕ` — nessuna cardinalità finita
  massima è imposta.

Per l'interpretazione B (tipo): `PUnit` è `Subsingleton`, un tipo a
tre costruttori è **non** `Subsingleton` (dimostrato
`¬ Subsingleton PointModel3T`).

Conseguenza: da AX-POINT-001 **non** si dimostrano l'unicità del punto,
l'esistenza di un secondo punto, una retta, una metrica, coordinate o
numeri.

## Architettura a livelli

| Livello | Contenuto | Estensioni |
|---|---|---|
| 0 — Fondazione | `∃ x ∈ U : Point(x)` | AX-POINT-001 (fatto) |
| 1 — Geometria | assi, incidenza, coordinate, metrica | EXT-GEOM-* (`axioms/EXTENSIONS.md`) |
| 2 — Relatività | evento spazio-temporale, metrica di Minkowski, Lorentz | EXT-REL-* |
| 3 — Multiscala | sfere, sezioni, proiezioni, frattali, POM-001 | EXT-SCALE-* |
| 4 — Domini numerici | `ℕ,ℤ,ℚ,ℝ,ℂ`, p-adici, iperreali, surreali, quaternioni, … | `NUMERIC_DOMAINS.md` |

Il continuo di eventi non è una conseguenza del solo assioma: derivadalla struttura continua aggiunta a livello 1–2. Allo stesso modo la sfera`S(P,r)={Q:d(P,Q)=r}` richiede la metrica. La domanda "struttura frattale locale compatibile con l'invarianza di Lorentz?" è un problema **aperto** registrato in `axioms/EXTENSIONS.md`.

Non tutti i livelli sono costruibili allo stesso modo: una metrica
euclidea richiede un dominio numerico adatto; una geometria su campo
finito ha proprietà differenti. Le voci del canone
(`docs/canonical_mathematics/`) dichiarano i prerequisiti strutturali
necessari (`requires`) e le dipendenze (`depends`).

## Regole del programma

1. Ogni struttura ulteriore è una **definizione derivata** dalle
   assunzioni precedenti oppure una **estensione** con nuovi assiomi
   dichiarati esplicitamente.
2. La mappa `Q : ℝ⁶ → ℝ³` e `n_G = Qx_G/‖Qx_G‖` del progetto sfera
   **non** sono conseguenze di AX-POINT-001.
3. Nessun assioma sostitutivo: nessuna riformulazione che nasconda
   ipotesi in "punto".
4. Il software non fissa il numero di punti: nuovi punti, relazioni e
   strutture possono essere aggiunti senza contraddire l'assioma.
5. La priorità va alla coerenza, minimalità e separazione del livello
   fondazionale **prima** di qualsiasi motore geometrico.

## Stato di verifica

- `formalization/Point/AXPoint.lean`: **proved** (kernel Lean 4,
  toolchain v4.35.0, nessun `sorry`, nessuna dipendenza Mathlib).
- Voci del canone: `docs/canonical_mathematics/MASTER_REGISTER.md`.
- Catalogo domini numerici: `docs/canonical_mathematics/NUMERIC_DOMAINS.md`.

## Collegamenti

- Issue: https://github.com/fabianleonaressi95/theorem/issues/1332
- Canone matematico incrociato: `docs/canonical_mathematics/`
- Registro teoremi del repository: `theorems/`, `docs/THEOREM_MASTER_REGISTER.md`
