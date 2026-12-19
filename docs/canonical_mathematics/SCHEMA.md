# Canon — schema del registro dei teoremi noti

**Scopo.** `docs/canonical_mathematics/` cataloga i teoremi matematici esistenti (il canone)
come risorse riutilizzabili dal programma fondato su `AX-POINT-001`
(`axioms/AX-POINT-001.md`). Il canone non è "derivato" dall'assioma del
punto: è **importato** con etichetta epistemica esplicita. La derivazione
di strutture specifiche (piano euclideo, sfera, proiezione Q) resta un
lavoro separato che deve dichiarare quali voci del canone e quali
estensioni assiomatiche usa.

## Etichette epistemiche

| Status | Significato |
|---|---|
| `E` | Established — teorema pubblicato e accettato dalla comunità matematica. |
| `AX` | Schema/assioma — principio primitivo di una teoria (non un teorema). |
| `D` | Derived here — dimostrato all'interno di questo repository. |
| `N` | Numerically verified — verificato computazionalmente, non un teorema. |
| `C` | Conjectural bridge — congettura o ponte non dimostrato. |
| `O` | Open — problema aperto o derivazione mancante. |

`E` è la norma per il canone importato. `D`/`N` compaiono solo quando la
voce cita un risultato già dimostrato/verificato nel repository (con
riferimento al file).

## Formato di una voce

Ogni voce sta in un file `docs/canonical_mathematics/NN-<dominio>.md` ed ha la forma:

```markdown
### CANON-XXX-NNN — Titolo
- status: E
- requires: prerequisite-tag, ...
- depends: CANON-YYY-NNN, ...
- statement: Enunciato in una riga (formule LaTeX inline ammese).
- source: Riferimento bibliografico opzionale.
- notes: Note opzionali (ipotesi mancanti, casi limite, stato nel repo).
```

Regole:

- `id`: `CANON-<DOM>-<NNN>`, DOM ∈ {LOG, SET, ARI, ALG, LIN, GEO, ANA,
  TOP, NUM, PRO, DIF, COM, SYS}; NNN progressivo per dominio.
- `status`: uno dei valori della tabella sopra.
- `requires`: tag separati da virgola dallo [vocabolario
  prerequisiti](#vocabolario-dei-prerequisiti). Vuoto = solo logica.
- `depends`: ID di altre voci canon o `AX-POINT-001`. Deve essere vuoto
  solo per gli schemi logici puri.
- `statement`: una riga, non vuota.
- `source`, `notes`: opzionali.

## Vocabolario dei prerequisiti

I tag `requires` usano questo vocabolario controllato (definito anche in
`docs/canonical_mathematics/PREREQUISITES.json`):

```json
{
  "additive-combinatorics": "combinatoria additiva",
  "affine-space": "spazio affine",
  "algebra": "algebra associativa",
  "algebraic-closure": "chiusura algebrica",
  "algebraic-geometry": "geometria algebrica",
  "banach-space": "spazio di Banach",
  "bicomplex": "numeri bicomplessi",
  "causal-order": "relazione d'ordine causale",
  "cell-complex": "complesso cellulare",
  "characteristic-classes": "classi caratteristiche",
  "choice-axiom": "assioma della scelta",
  "classical-logic": "logica classica",
  "clifford-algebra": "algebra di Clifford",
  "cohomology": "teoria della coomologia",
  "combinatorics": "combinatoria",
  "commutative-ring": "anello commutativo",
  "compact-space": "spazio compatto",
  "complex-field": "campo dei complessi",
  "complex-manifold": "varietà complessa",
  "computable-reals": "reali calcolabili",
  "connection": "connessione (gauge o affine)",
  "constructive-logic": "logica costruttiva",
  "continuous-functions": "spazi di funzioni continue",
  "dependent-type-theory": "teoria dei tipi dipendenti",
  "differential-equations": "equazioni differenziali",
  "differential-forms": "forme differenziali",
  "diophantine": "geometria/problemi diophantini",
  "distribution": "distribuzione (geometria differenziale)",
  "dual-numbers": "numeri duali",
  "dynamical-systems": "sistemi dinamici",
  "elliptic-operators": "operatori ellittici",
  "ergodic-theory": "teoria ergodica",
  "euclidean-metric": "spazio metrico euclideo",
  "euclidean-plane": "piano euclideo (E^2 con metrica)",
  "euclidean-space": "spazio euclideo E^n",
  "fiber-bundle": "fibrato",
  "field": "campo (generico)",
  "finite-field": "campo finito F_q",
  "finite-group": "gruppo finito",
  "finite-set": "insieme finito",
  "first-order-logic": "logica del primo ordine con uguaglianza",
  "formal-series": "serie formali",
  "galois-representation": "rappresentazioni di Galois",
  "geometric-measure-theory": "teoria geometrica della misura",
  "graph": "grafo",
  "group-theory": "teoria dei gruppi",
  "hahn-series": "serie di Hahn",
  "hausdorff-space": "spazio di Hausdorff",
  "hilbert-space": "spazio di Hilbert",
  "hyperreal-field": "iperreali *R",
  "implicit-function-theorem": "teorema delle funzioni implicite",
  "index-theory": "teoria dell'indice",
  "information-theory": "teoria dell'informazione",
  "inner-product-space": "spazio con prodotto interno",
  "int-ring": "anello degli interi",
  "interval-arithmetic": "aritmetica a intervalli / ball certificate",
  "lattice-theory": "teoria dei reticoli",
  "lie-algebra": "algebra di Lie",
  "lie-group": "gruppo di Lie",
  "lorentzian-structure": "metrica di firma lorentziana",
  "matrix-ring": "anello delle matrici",
  "matroid-theory": "teoria dei matroidi",
  "measure-space": "spazio di misura",
  "metric-space": "spazio metrico",
  "module": "modulo su un anello",
  "non-euclidean-geometry": "geometria non euclidea",
  "nonarchimedean": "metrica/anello non archimedeo",
  "normal-space": "spazio normale",
  "normed-space": "spazio normato",
  "number-theory": "teoria dei numeri",
  "octonions": "ottetti O",
  "operator-algebra": "algebra di operatori",
  "ordered-field": "campo ordinato",
  "padic-field": "campo p-adico Q_p",
  "partial-differential-equations": "equazioni alle derivate parziali",
  "peano-arithmetic": "assiomi di Peano / numeri naturali",
  "point": "un punto primitivo (AX-POINT-001)",
  "polynomial-ring": "anello dei polinomi",
  "poset": "insieme parzialmente ordinato",
  "principal-bundle": "fibrato principale",
  "probability-space": "spazio di probabilità",
  "projective-geometry": "geometria proiettiva",
  "projective-plane": "piano proiettivo",
  "quadratic-forms": "forme quadratiche",
  "quaternions": "quaternioni H",
  "ramsey-theory": "teoria di Ramsey",
  "random-variable": "variabile aleatoria",
  "rat-field": "campo dei razionali",
  "real-field": "campo dei reali (completezza di Dedekind o equivalente)",
  "recurrence": "successioni ricorrenti",
  "representation-theory": "teoria delle rappresentazioni",
  "riemannian-manifold": "varietà riemanniana",
  "second-countable": "spazio a base numerabile",
  "set-theory": "teoria degli insiemi (ZFC o equivalente)",
  "sigma-algebra": "σ-algebra",
  "simplicial-complex": "complesso simpliciale",
  "smooth-manifold": "varietà differenziale liscia",
  "spin-structure": "struttura di spin",
  "split-complex": "numeri split-complex",
  "standard-borel": "spazio di Borel standard",
  "statistics": "statistica matematica",
  "stochastic-calculus": "calcolo stocastico",
  "sub-riemannian-geometry": "geometria sub-riemanniana",
  "surface": "superficie",
  "surreal-field": "surreali (classe propria)",
  "symplectic-manifold": "varietà simplettica",
  "topology": "spazio topologico",
  "tropical-semiring": "semianello tropicale",
  "valued-field": "campo con valore assoluto",
  "variational-principles": "principi variazionali",
  "vector-fields": "campi di vettori",
  "vector-space": "spazio vettoriale"
}
```

Un tag `requires` significa: «la voce assume che questa struttura sia
stata introdotta (come definizione derivata o come estensione
assiomatica dichiarata)». Non implica che la struttura sia derivabile da
`AX-POINT-001`.

## Generazione del registro

`scripts/build_canon_register.py` legge tutti i `docs/canonical_mathematics/NN-*.md` (esclusi
`MASTER_REGISTER.*` e `SCHEMA.md`) e produce:

- `docs/canonical_mathematics/MASTER_REGISTER.csv` — una riga per voce;
- `docs/canonical_mathematics/MASTER_REGISTER.json` — voci + archi di dipendenza;
- `docs/canonical_mathematics/MASTER_REGISTER.md` — tabella leggibile raggruppata per dominio.

I file generati sono committati; la CI (`canon-register-reproducibility`)
verifica che la rigenerazione sia identica.
