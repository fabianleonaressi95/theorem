# AX-POINT-001 — Esiste almeno un punto

- **ID**: `AX-POINT-001`
- **Tipo**: assioma geometrico primitivo
- **Stato**: ATTIVO — fondamento del programma deduttivo
- **Formalizzazione**: `formalization/Point/AXPoint.lean`

## 1. Linguaggio e dominio

Il linguaggio fondazionale adottato è:

```
ℒ₀ = { Point }
```

La formalizzazione Lean usa un dominio generale `U` e un predicato primitivo `Point`:

```lean
universe u

axiom U : Type u
axiom Point : U → Prop
axiom AX_POINT_001 : ∃ x : U, Point x
```

Interpretazione:

- `U : Type u` dichiara il carrier degli oggetti del discorso. Il livello Lean `u` è un livello di universo dei tipi, non una dimensione geometrica.
- `Point : U → Prop` è il simbolo predicativo primitivo del linguaggio.
- `AX_POINT_001` è l'unico assioma geometrico iniziale: almeno un oggetto del dominio soddisfa il predicato `Point`.

La dichiarazione di `U` e quella di `Point` fissano la firma tipata del linguaggio; non affermano da sole che `U` sia non vuoto né che esista un punto. L'esistenza è affermata da `AX_POINT_001`.

## 2. Universo non vuoto: teorema, non assioma geometrico

Da `AX_POINT_001` si ricava:

```lean
theorem universe_nonempty : Nonempty U := by
  obtain ⟨x, _hx⟩ := AX_POINT_001
  exact ⟨x⟩
```

L'universo è non vuoto perché contiene almeno un punto. Non viene introdotto un secondo assioma di non-vuotezza.

## 3. Insieme dei punti non vuoto: definizione e teorema

L'insieme dei punti è rappresentato dal sottotipo:

```lean
abbrev PointSet : Type u :=
  {x : U // Point x}
```

Un elemento di `PointSet` è una coppia costituita da un oggetto `x : U` e da una prova `Point x`. La non-vuotezza è un teorema:

```lean
theorem pointSet_nonempty : Nonempty PointSet := by
  obtain ⟨x, hx⟩ := AX_POINT_001
  exact ⟨⟨x, hx⟩⟩

theorem pointSet_has_element : ∃ p : PointSet, True := by
  obtain ⟨p⟩ := pointSet_nonempty
  exact ⟨p, True.intro⟩
```

Per compatibilità con il vocabolario d'incidenza, `PointCarrier` è un alias di `PointSet`; non è un secondo tipo primitivo e non introduce un secondo universo.

## 4. Registro formale: assiomi, definizioni, teoremi

| Nome Lean | Categoria | Contenuto |
|---|---|---|
| `U` | dichiarazione del carrier | dominio degli oggetti |
| `Point` | dichiarazione del predicato primitivo | selezione dei punti in `U` |
| `AX_POINT_001` | assioma geometrico | esiste almeno un punto |
| `PointSet` | definizione | sottotipo degli oggetti che sono punti |
| `PointCarrier` | alias definitorio | nome compatibile per `PointSet` |
| `universe_nonempty` | teorema | `U` è non vuoto |
| `pointSet_nonempty` | teorema | il sottotipo dei punti è non vuoto |
| `pointSet_has_element` | teorema | esiste un elemento di `PointSet` |

Quindi la catena deduttiva è:

```
AX_POINT_001
    ├── universe_nonempty
    └── PointSet := {x : U // Point x}
            └── pointSet_nonempty
                    └── pointSet_has_element
```

Le dichiarazioni `U` e `Point` fanno parte della firma tipata del sistema; la sola ipotesi geometrica di esistenza è `AX_POINT_001`.

## 5. Cosa non segue

Dal solo `AX_POINT_001` non seguono:

- unicità del punto o esistenza di due punti distinti;
- esistenza di rette, piani o sfere;
- incidenza, ordine, adiacenza o parallelismo;
- distanza, metrica, norma o raggio;
- coordinate, dimensione, topologia o orientazione;
- un campo numerico o operazioni aritmetiche.

Ogni struttura successiva deve essere introdotta come definizione costruita su dati già disponibili oppure come estensione assiomatica esplicita. In particolare, nessun assioma d'incidenza o di distanza è incluso in AX-POINT-001.

## 6. Stato epistemico e verifica

Le dimostrazioni Lean di `universe_nonempty`, `pointSet_nonempty` e `pointSet_has_element` sono prove formali condizionate al solo assioma `AX_POINT_001` e alle dichiarazioni della firma.

La modifica documentale non costituisce di per sé un'esecuzione del kernel Lean. Lo stato di compilazione deve essere registrato solo dopo un'esecuzione verificabile con il toolchain del progetto.
## 7. Vocabolario d'incidenza: estensione parametrica

Il file Lean definisce il carrier delle rette come sottotipo di `U`, parametrizzato da un predicato esplicito:

```lean
abbrev LineCarrier (Line : U → Prop) : Type u :=
  {l : U // Line l}
```

L'incidenza è parametrizzata separatamente:

```lean
def Incides (Incident : U → U → Prop)
    (p : PointCarrier) (l : LineCarrier Line) : Prop :=
  Incident p.1 l.1
```

Non viene introdotta una struttura aggregata `IncidenceVocabulary`: predicato delle rette e relazione d'incidenza restano parametri espliciti. Questa scelta evita di imporre al carrier fondazionale un ulteriore livello di universo per il solo raggruppamento dei predicati. La definizione non afferma che esistano rette né che vi sia alcuna incidenza.

`incidence_is_well_typed` è una riscrittura definizionale (`Iff.rfl`), non un assioma geometrico.
