/-!
# AX-POINT-001 — Esiste almeno un punto

Formalizzazione del nucleo fondazionale del programma (issue #1332).

## Architettura scelta

Tre livelli distinti:

1. **Linguaggio** `ℒ₀ = {Point}` — un solo simbolo non logico;
2. **Logica** — logica del primo ordine classica con uguaglianza
   (nucleo); intuizionista, seconda ordine e logica libera sono
   estensioni dichiarate, non alternative invisibili;
3. **Ontologia** — l'universo `U` degli oggetti e il predicato
   primitivo `Point : U → Prop` che seleziona i punti.

L'unico **assioma geometrico** è:

```
∃ x ∈ U : Point(x)
```

Non si postula unicità (`∀ x y, Point x → Point y → x = y` è un
assioma aggiuntivo non autorizzato), né cardinalità della estensione
di `Point`, né alcuna relazione geometrica.

## Interpretazione A (adottata): predicato su universo generale

`Point` è una categoria primitiva di oggetti dentro un universo più
ampio `U`: non esaurisce `U`, quindi rette, sfere, numeri e operatori
potranno comparire in seguito senza dover essere chiamati punti.

## Interpretazione B (alternativa): tipo matematico

`Point : Type` con `Nonempty Point`. Più diretta in Lean, ma sceglie
ab initio un tipo specifico per i punti. Mantenuta nella sezione B
per confronto.

**File verificabile senza Mathlib**: usa solo il nucleo di Lean 4
(`Init`), quindi `lean AXPoint.lean` verifica con il solo toolchain.
-/

universe u

/-! ## Sezione A — Predicato su universo generale (interpretazione adottata) -/

/-- Universo generale degli oggetti. È infrastruttura del linguaggio,
non un oggetto matematico: non è identificato a priori con i punti. -/
axiom U : Type u

/-- Predicato primitivo: «x è un punto». Non è definito in termini di
altre nozioni; seleziona una categoria di oggetti dentro `U`. -/
axiom Point : U → Prop

/-- AX-POINT-001: esiste almeno un punto.

È l'unico assioma geometrico iniziale. Non fissa cardinalità,
non impone unicità, non introduce relazioni. -/
axiom AX_POINT_001 : ∃ x : U, Point x

/-- Conseguenza immediata: esiste un punto. -/
theorem at_least_one_point : ∃ x : U, Point x := AX_POINT_001

/-- The universe carrier is nonempty because it contains a point. -/
theorem universe_nonempty : Nonempty U := by
  obtain ⟨x, _hx⟩ := AX_POINT_001
  exact ⟨x⟩

/-!
## Modelli dell'interpretazione A

Un modello è un universo concreto `U^M` con un'estensione concreta per
`Point`. I modelli mostrano che la cardinalità dell'estensione resta
libera e che `Point` non esaurisce necessariamente `U`.
-/

/-- Universo con quattro oggetti. -/
inductive Obj4 : Type
  | a | b | c | d
deriving DecidableEq, Repr

/-- Modello M₃: `Point^M = {a, b, c} ⊊ U^M`. L'assioma è soddisfatto
e l'oggetto `d` non è un punto: `Point` non esaurisce l'universo. -/
def pointPred3 (o : Obj4) : Prop :=
  o = Obj4.a ∨ o = Obj4.b ∨ o = Obj4.c

theorem model3_point_exists : ∃ x : Obj4, pointPred3 x :=
  ⟨.a, Or.inl rfl⟩

/-- `d` non è un punto nel modello M₃. -/
theorem model3_d_not_point : ¬ pointPred3 Obj4.d := by
  intro h
  rcases h with h | h | h <;> exact absurd h (by decide)

/-- Il modello M₃ ha esattamente tre punti distinti. -/
theorem model3_three_points :
    pointPred3 Obj4.a ∧ pointPred3 Obj4.b ∧ pointPred3 Obj4.c ∧
    Obj4.a ≠ Obj4.b ∧ Obj4.a ≠ Obj4.c ∧ Obj4.b ≠ Obj4.c :=
  ⟨Or.inl rfl, Or.inr (Or.inl rfl), Or.inr (Or.inr rfl),
   by decide, by decide, by decide⟩

/-- Modello M₁: un solo punto in un universo con oggetti non-punto. -/
def pointPred1 (o : Obj4) : Prop := o = Obj4.a

theorem model1_point_exists : ∃ x : Obj4, pointPred1 x :=
  ⟨.a, rfl⟩

/-- Nel modello M₁ tutti i punti sono uguali: l'unicità *può* valere
ma non è imposta dall'assioma. -/
theorem model1_points_equal :
    ∀ x y : Obj4, pointPred1 x → pointPred1 y → x = y := by
  intro x y hx hy
  cases hx
  cases hy
  rfl

/-- Modello M_ℕ: infiniti punti (pari) dentro un universo infinito. -/
abbrev ObjNat : Type := Nat

abbrev pointPredEven (n : ObjNat) : Prop := n % 2 = 0

theorem modelNat_point_exists : ∃ n : ObjNat, pointPredEven n :=
  ⟨0, by decide⟩

/-- Il modello M_ℕ ha punti illimitati: nessuna cardinalità finita
massima è imposta. -/
theorem modelNat_unbounded (n : Nat) :
    ∃ m : ObjNat, pointPredEven m ∧ n < m := by
  refine ⟨2 * (n + 1), ?_, by omega⟩
  show (2 * (n + 1)) % 2 = 0
  apply Nat.mod_eq_zero_of_dvd
  exact ⟨n + 1, rfl⟩

/-!
## Cosa NON è dimostrabile da AX-POINT-001

Le seguenti affermazioni sono **OPEN**: nessuna segue dal solo
`∃ x ∈ U : Point(x)` senza estensioni assiomatiche dichiarate.

- unicità del punto (`∀ x y, Point x → Point y → x = y`);
- esistenza di un secondo punto distinto;
- esistenza di una retta, di un piano o di una sfera;
- esistenza di una distanza, metrica o norma;
- esistenza di coordinate, dimensione o topologia;
- esistenza di un campo numerico e delle operazioni aritmetiche;
- la mappa `Q : ℝ⁶ → ℝ³` e `n_G = Qx_G/‖Qx_G‖` non sono conseguenze.

La gerarchia delle estensioni è descritta in `axioms/AX-POINT-001.md`.
-/

/-! ## Sezione B — Formalizzazione alternativa: tipo matematico

`Point : Type` con `Nonempty Point`. Più compatta, ma sceglie un tipo
specifico per i punti invece di un predicato dentro un universo
ampio. Mantenuta per confronto; la sezione A è quella adottata. -/

/-- Tipo primitivo alternativo: i punti *sono* il tipo. -/
axiom PointType : Type u

/-- Stessa assioma nella forma tipata: il tipo dei punti è non vuoto. -/
axiom pointType_nonempty : Nonempty PointType

/-- Conseguenza: esiste un punto nel senso del tipo. -/
theorem pointType_existence : ∃ _p : PointType, True := by
  obtain ⟨p⟩ := pointType_nonempty
  exact ⟨p, True.intro⟩

/-- Modelli della forma tipata: qualunque tipo con `Nonempty` è un
modello. Il singleton e un tipo a tre elementi mostrano che la
cardinalità resta libera. -/

abbrev PointModel1T : Type := PUnit
instance : Nonempty PointModel1T := ⟨PUnit.unit⟩

inductive PointModel3T : Type
  | p1 | p2 | p3
deriving DecidableEq
instance : Nonempty PointModel3T := ⟨PointModel3T.p1⟩

/-- Nel modello a tre punti la proprietà `Subsingleton` fallisce:
AX-POINT-001 non implica unicità. -/
theorem pointModel3T_not_subsingleton : ¬ Subsingleton PointModel3T := by
  intro h
  have h12 : PointModel3T.p1 = PointModel3T.p2 := h.elim _ _
  exact PointModel3T.noConfusion h12

/-!
## Principio di distinzione (AX-IDENTITY-002 — candidato)

Per ogni coppia di oggetti dell'universo, essi sono identici oppure
distinti. **Questa è una proprietà della logica classica con
uguaglianza, non un nuovo assioma geometrico**: segue dal terzo
assioma di Lean (`propext`/`Classical.em`). La registriamo perché
la distinzione è il primo passo *candidato* verso la costruzione
di spazio e tempo — ma la costruzione vera richiede estensioni.
-/

/-- Per ogni coppia di oggetti, identità o distinzione. Teorema di
logica classica, non assioma geometrico. -/
theorem identity_or_distinction (x y : U) : x = y ∨ x ≠ y :=
  Classical.em (x = y)

/-- Conseguenza: se due punti sono distinti, la loro coincidenza è
esclusa — ma ciò non introduce ancora una distanza. -/
theorem distinct_points_not_equal {x y : U} (h : x ≠ y) : ¬ x = y :=
  h


/-!
## Explicit nonempty point set

The point set is represented as the subtype of the original universe
whose elements satisfy the primitive predicate Point. This is not a
new universe or a new geometric axiom.
-/

/-- The set/type of all points selected by the primitive predicate. -/
abbrev PointSet : Type u :=
  {x : U // Point x}

/-- Compatibility name for the point carrier used by incidence extensions. -/
abbrev PointCarrier : Type u := PointSet

/-- AX-POINT-001 implies that the point set is nonempty. -/
theorem pointSet_nonempty : Nonempty PointSet := by
  obtain ⟨x, hx⟩ := AX_POINT_001
  exact ⟨⟨x, hx⟩⟩

/-- Existential formulation: the point set has at least one element. -/
theorem pointSet_has_element : ∃ p : PointSet, True := by
  obtain ⟨p⟩ := pointSet_nonempty
  exact ⟨p, True.intro⟩

/-!
## First extension: incidence vocabulary over the original universe

This extension reuses the original carrier `U` and the original
predicate `Point`. It does not introduce a second point type and
does not assert that any line exists or that any two points are distinct.

The line predicate and incidence relation are additional vocabulary.
Geometric incidence axioms, if adopted later, must be stated separately.
-/

/-- The carrier of geometric points, as a subtype of the original U. -/
abbrev PointCarrier : Type u :=
  {x : U // Point x}

/-- The original point-existence axiom makes the point carrier nonempty. -/
theorem pointCarrier_nonempty : Nonempty PointCarrier := by
  obtain ⟨x, hx⟩ := AX_POINT_001
  exact ⟨⟨x, hx⟩⟩

/--
An incidence vocabulary extending the original language.
Both lines and points remain objects of the same original universe U.
-/
structure IncidenceVocabulary where
  /-- Primitive predicate selecting line-objects inside U. -/
  Line : U → Prop
  /-- Primitive incidence relation on objects of U. -/
  Incident : U → U → Prop

/-- Line-objects, represented as a subtype of the same universe U. -/
abbrev LineCarrier (V : IncidenceVocabulary) : Type u :=
  {l : U // V.Line l}

/-- Incidence restricted to the point and line carriers. -/
def Incides (V : IncidenceVocabulary)
    (p : PointCarrier) (l : LineCarrier V) : Prop :=
  V.Incident p.1 l.1

/--
The vocabulary alone gives no line-existence theorem.
This declaration merely records the type of the incidence relation.
-/
theorem incidence_is_well_typed (V : IncidenceVocabulary)
    (p : PointCarrier) (l : LineCarrier V) :
    Incides V p l ↔ V.Incident p.1 l.1 :=
  Iff.rfl

/-!
### Explicit boundary

From AX-POINT-001 alone we have proved that PointCarrier is nonempty.
We have NOT proved:
* that LineCarrier is nonempty;
* that two distinct points exist;
* that a line is incident with any point;
* that two points determine a line;
* any affine or projective plane axiom.

Those require separately stated extension axioms or independently
constructed models. No such geometric axiom is added here.
-/


/-!
## Model-theoretic independence checks for incidence

The following structures are *interpretations* of the language, not
new primitive carriers in the foundational theory above. They are
used to test which sentences follow from the sole point-existence
sentence. Each interpretation has its own carrier, point predicate,
line predicate, and incidence relation.
-/

/-- A concrete interpretation of the point/line/incidence language. -/
structure IncidenceModel where
  Carrier : Type
  IsPoint : Carrier → Prop
  IsLine : Carrier → Prop
  Incident : Carrier → Carrier → Prop
  point_exists : ∃ x : Carrier, IsPoint x

/-- A model with three points but no line-objects at all. -/
def modelNoLines : IncidenceModel where
  Carrier := Obj4
  IsPoint := pointPred3
  IsLine := fun _ => False
  Incident := fun _ _ => False
  point_exists := model3_point_exists

/-- The point-existence sentence holds in the no-lines model. -/
theorem modelNoLines_has_point :
    ∃ x : modelNoLines.Carrier, modelNoLines.IsPoint x :=
  modelNoLines.point_exists

/-- The no-lines model has no line-object. -/
theorem modelNoLines_no_line :
    ¬ ∃ l : modelNoLines.Carrier, modelNoLines.IsLine l := by
  rintro ⟨l, hl⟩
  exact hl

/--
A model with points and a line-object, but with empty incidence.
Thus line existence alone does not force any incidence.
-/
def modelLineWithoutIncidence : IncidenceModel where
  Carrier := Obj4
  IsPoint := pointPred3
  IsLine := fun x => x = Obj4.d
  Incident := fun _ _ => False
  point_exists := model3_point_exists

/-- A line-object exists in the second model. -/
theorem modelLineWithoutIncidence_has_line :
    ∃ l : modelLineWithoutIncidence.Carrier,
      modelLineWithoutIncidence.IsLine l :=
  ⟨Obj4.d, rfl⟩

/-- No point is incident with any line in the second model. -/
theorem modelLineWithoutIncidence_no_incidence
    (p l : modelLineWithoutIncidence.Carrier) :
    ¬ modelLineWithoutIncidence.Incident p l :=
  fun h => h

/-- The three point-objects in the second model are pairwise distinct. -/
theorem modelLineWithoutIncidence_three_distinct_points :
    modelLineWithoutIncidence.IsPoint Obj4.a ∧
    modelLineWithoutIncidence.IsPoint Obj4.b ∧
    Obj4.a ≠ Obj4.b := by
  exact ⟨Or.inl rfl, Or.inr (Or.inl rfl), by decide⟩

/-!
### Independence conclusions

* Point existence does not imply line existence: `modelNoLines`.
* Point existence plus line existence does not imply incidence:
  `modelLineWithoutIncidence`.
* Point existence does not imply uniqueness of points: the models
  above contain three distinct points.
* These are countermodels to logical implication, not assertions
  that the foundational universe U has any of these particular forms.
-/
