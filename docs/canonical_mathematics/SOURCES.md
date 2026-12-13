# Fonti esterne — archivi di matematica formalizzata

Il canone di `docs/canonical_mathematics/` è **incrociato** con i
seguenti archivi. Non si tratta di copiare contenuti: ogni voce del
registro può essere collegata alla fonte formale corrispondente per
verifica indipendente. Le URL sono quelle ufficiali/documentate.

## Archivi primari

### 1. Mathlib4 — Lean 4
- **Ruolo**: matematica generale e strutture (algebra, analisi,
  topologia, teoria dei numeri, geometria, strutture astratte).
- **Repository**: https://github.com/leanprover-community/mathlib4
- **Documentazione**: https://leanprover-community.github.io/mathlib4_docs
- **Copre**: la stragrande maggioranza delle voci `E` dei domini
  ARI, ALG, LIN, ANA, TOP, NUM, PRO, DIF.
- **Vantaggio**: kernel-checking, dipendenze esplicite, ecosistema
  attivo. È il motore formale di riferimento del progetto
  (`formalization/`).

### 2. Metamath `set.mm`
- **Ruolo**: fondazioni e derivazioni esplicite da ZFC.
- **Repository**: https://github.com/metamath/set.mm
- **Copre**: fondamenti insiemistici (SET), aritmetica di base,
  teoria dei numeri classica; include varianti intuitionistic.
- **Vantaggio**: assiomi espliciti, prove passo-passo, massima
  trasparenza fondazionale — il controllo indipendente ideale per
  le voci LOG/SET.

### 3. Archive of Formal Proofs — Isabelle/HOL
- **Ruolo**: teoremi formalizzati indipendenti (articoli completi).
- **Sito**: https://www.isa-afp.org/
- **Repository**: https://github.com/isabelle-prover
- **Copre**: voci specialistiche (teoremi di teoria dei numeri,
  analisi, probabilità) formalizzati in isolato.

### 4. Mathematical Components — Rocq/Coq (ex-Coq)
- **Ruolo**: algebra, gruppi finiti, campi, strutture combinatorie.
- **Repository**: https://github.com/math-comp/math-comp
- **Documentazione**: https://math-comp.github.io/
- **Copre**: ALG, NUM (gruppi finiti, teorema di Feit–Thompson,
  quattro colori), COM.

### 5. HOL Light
- **Ruolo**: analisi, geometria, dimostrazioni profonde.
- **Repository**: https://github.com/jrh13/hol-light
- **Copre**: analisi reale/complessa, geometria classica,
  formalizzazione della congettura di Keplero.

### 6. TGTP — Thousands of Geometric Problems
- **URL**: https://www.tgtp.org/
- **Ruolo**: problemi e teoremi di geometria (euclidea, proiettiva,
  inversiva) per benchmark e confronto.
- **Copre**: GEO — include la famiglia delle configurazioni di
  cerchi (vesica, arbelos, catene di Pappo).

### 7. TPTP — Thousands of Problems for Theorem Provers
- **URL**: https://www.tptp.org/
- **Ruolo**: problemi formali per sistemi di dimostrazione automatica.
- **Copre**: test di validità del motore deduttivo del progetto.

## Mappatura dominio → archivio primario

| Dominio canon | Archivio primario | Secondario |
|---|---|---|
| LOG, SET | Metamath `set.mm` | Mathlib4 (`Mathlib.Logic`, `Mathlib.SetTheory`) |
| ARI, ALG | Mathlib4 | math-comp, Metamath |
| LIN | Mathlib4 | math-comp (`mathcomp.algebra`) |
| GEO | HOL Light, TGTP | Mathlib4 (`Mathlib.Geometry`, `Mathlib.Analysis.Convex`) |
| ANA | HOL Light, Mathlib4 | Isabelle AFP |
| TOP | Mathlib4 | Isabelle AFP |
| NUM | Mathlib4, math-comp | Isabelle AFP, Metamath |
| PRO | Mathlib4 (`Mathlib.Probability`) | Isabelle AFP |
| DIF | Mathlib4 (`Mathlib.Geometry.*`, `Mathlib.Analysis.*`) | HOL Light |
| COM | math-comp, Mathlib4 | TPTP |

## Regole di cross-riferimento

1. Una voce `E` può citare la formalizzazione esterna nel campo
   `source` o `notes` quando il legame è verificato; **non** si
   inventano nomi di teoremi o moduli.
2. I sistemi non partono dagli stessi assiomi: il confronto è un
   **controllo incrociato**, non un'identificazione delle fondazioni.
   AX-POINT-001 resta l'unico assioma geometrico del progetto; gli
   archivi esterni hanno le proprie basi (ZFC per Metamath/Mathlib,
   type theory per Coq/Rocq, HOL per HOL Light/Isabelle).
3. Dove una formalizzazione esterna manca, la voce resta `E` per
   la letteratura matematica e il campo `notes` lo segnala.
4. I problemi aperti (`O`) non hanno formalizzazione: restano
  标记ati come tali finché non esiste una dimostrazione.

## Protocollo di verifica

- **kernel-check**: se una voce è formalizzata nel repo
  (`formalization/`), il file Lean deve compilare senza `sorry`.
- **controllo esterno**: per le voci `E` che aspirano a una
  formalizzazione esterna, il link al repository/teorema va
  verificato prima di essere registrato.
- **indipendenza**: una voce non è `PROVED` finché non esiste una
  prova accettata da un kernel o una dimostrazione pubblicata
  rivista.
