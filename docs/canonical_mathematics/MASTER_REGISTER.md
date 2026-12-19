# Canone matematico — registro generato

Generato da `scripts/build_canon_register.py` — non modificare a mano.

| Status | Significato |
|---|---|
| `E` | Established — teorema pubblicato |
| `AX` | Schema/assioma |
| `D` | Derived here — dimostrato nel repository |
| `N` | Numerically verified |
| `C` | Conjectural bridge |
| `O` | Open |

## ALG — Algebra

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-ALG-001 | Definizione di campo | AX | — | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-002 | Teorema fondamentale dell'algebra | E | CANON-ALG-001, CANON-ANA-050 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-003 | Chiusura algebrica esiste e contiene ogni campo | E | CANON-ALG-001 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-004 | Teorema di Galois (corrispondenza) | E | CANON-ALG-001, CANON-ALG-003 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-005 | Criterio di risolubilità per radicali | E | CANON-ALG-004 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-006 | Teorema di Hilbert sui zeri (Nullstellensatz) | E | CANON-ALG-001 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-007 | Teorema della base di Hilbert | E | CANON-ALG-001 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-008 | Lemma di Nakayama | E | CANON-ALG-007 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-009 | Teorema di Jordan–Hölder | E | CANON-ALG-007 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-010 | Teorema di Artin–Wedderburn | E | CANON-ALG-001 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ALG-011 | Teorema di Wedderburn sui corpi finiti | E | CANON-ALG-010 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |

## ANA — Analisi

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-ANA-001 | Completezza di Dedekind dei reali | E | CANON-ARI-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-002 | Teorema di Bolzano–Weierstrass | E | CANON-ANA-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-003 | Teorema di Heine–Borel | E | CANON-ANA-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-004 | Teorema dei valori intermedi (IVT) | E | CANON-ANA-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-005 | Teorema di Weierstrass (estremo) | E | CANON-ANA-003 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-006 | Teorema del valore medio (Lagrange) | E | CANON-ANA-004 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-007 | Formula di Taylor con resto | E | CANON-ANA-006 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-008 | Teorema di Rolle e conseguenze | E | CANON-ANA-006 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-009 | Teorema di L'Hôpital | E | CANON-ANA-006 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-010 | Teorema della funzione inversa | E | CANON-ANA-006 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-011 | Teorema delle funzioni implicite | E | CANON-ANA-010 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-012 | Teorema di esistenza e unicità di Picard–Lindelöf | E | CANON-ANA-010 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-013 | Teorema di Peano (esistenza) | E | CANON-ANA-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-014 | Disuguaglianza di Gronwall | E | CANON-ANA-012 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-015 | Teorema fondamentale del calcolo (I) | E | CANON-ANA-006 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-016 | Teorema fondamentale del calcolo (II) | E | CANON-ANA-015 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-017 | Formula di integrazione per parti | E | CANON-ANA-015 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-018 | Teorema di Fubini–Tonelli | E | CANON-ANA-016 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-019 | Teorema di convergenza dominata | E | CANON-ANA-018 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-020 | Teorema di convergenza monotona | E | CANON-ANA-018 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-021 | Lemma di Fatou | E | CANON-ANA-019 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-022 | Criterio di Cauchy per successioni | E | CANON-ANA-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-023 | Serie: criteri di convergenza | E | CANON-ANA-022 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-024 | Serie di potenze e raggio di convergenza | E | CANON-ANA-023 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-025 | Convergenza uniforme e teorema di Weierstrass M | E | CANON-ANA-023 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-026 | Teorema di Arzelà–Ascoli | E | CANON-ANA-003 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-027 | Teorema di Stone–Weierstrass | E | CANON-ANA-025 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-028 | Teorema di punto fisso di Banach | E | CANON-ANA-010 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-029 | Teorema di Baire | E | CANON-ANA-028 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-030 | Teorema di Sard | E | CANON-ANA-011, CANON-DIF-001 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-031 | Formula di cambiamento di variabili | E | CANON-ANA-018 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-032 | Disuguaglianza di Hölder | E | CANON-ANA-018 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-033 | Disuguaglianza di Minkowski | E | CANON-ANA-032 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-034 | Completezza degli $L^p$ | E | CANON-ANA-019, CANON-ANA-033 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-035 | Teorema di rappresentazione di Riesz | E | CANON-ANA-034 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-036 | Teorema di Hahn–Banach | E | CANON-ANA-028 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-037 | Teoremi di Banach: aperto, grafo chiuso, uniformemente limitato | E | CANON-ANA-036 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-038 | Teorema spettrale per operatori normali | E | CANON-LIN-013 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-039 | Serie di Neumann | E | CANON-ANA-028 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-040 | Teorema di Cauchy–Riemann | E | CANON-ANA-011 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-041 | Teorema integrale di Cauchy | E | CANON-ANA-016, CANON-ANA-040 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-042 | Formula integrale di Cauchy | E | CANON-ANA-041 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-043 | Teorema di Liouville | E | CANON-ANA-042 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-044 | Teorema del massimo modulo | E | CANON-ANA-042 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-045 | Principio dell'argomento | E | CANON-ANA-042 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-046 | Teorema dei residui | E | CANON-ANA-045 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-047 | Teorema di Rouché | E | CANON-ANA-045 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-048 | Teorema di identità | E | CANON-ANA-042 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-049 | Prolungamento analitico | E | CANON-ANA-048 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-050 | Teorema di Liouville (versione complessa) | E | CANON-ANA-043 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-051 | Serie di Laurent | E | CANON-ANA-024, CANON-ANA-049 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-052 | Classificazione delle singolarità isolate | E | CANON-ANA-051 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-053 | Teorema di Riemann sulla mappatura conforme | E | CANON-ANA-042 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-054 | Lemma di Schwarz | E | CANON-ANA-044, CANON-ANA-053 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-055 | Teorema di Cauchy–Schwarz (analitico) | E | CANON-LIN-009 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-056 | Teorema di Plancherel | E | CANON-ANA-038 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-057 | Teorema di convoluzione | E | CANON-ANA-018 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-058 | Teorema di approssimazione di Stone–Weierstrass (versione trigonometrica) | E | CANON-ANA-027 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-059 | Teorema di convergenza delle serie di Fourier | E | CANON-ANA-058 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-060 | Teorema di approssimazione di Weierstrass (polinomi) | E | CANON-ANA-027 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-061 | Polinomi di Zernike e aberrazioni ottiche | E | CANON-ANA-060 | `docs/canonical_mathematics/40-analysis.md` |
| CANON-ANA-062 | Funzioni di sensibilità spettrale e color matching functions | E | CANON-ANA-001 | `docs/canonical_mathematics/40-analysis.md` |

## ARI — Aritmetica

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-ARI-001 | Assiomi di Peano (secondo ordine) | AX | CANON-SET-002 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-002 | Principio di induzione matematica | E | CANON-ARI-001 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-003 | Teorema fondamentale dell'aritmetica | E | CANON-ARI-001, CANON-ARI-005 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-004 | Esistenza di infiniti primi | E | CANON-ARI-001 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-005 | Lemma di Euclide e identità di Bézout | E | CANON-ARI-003 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-006 | Teorema cinese dei resti | E | CANON-ARI-005 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-007 | Piccolo teorema di Fermat ed Eulero–Fermat | E | CANON-ARI-003 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-008 | Teorema di Dirichlet sulle progressioni aritmetiche | E | CANON-ARI-007 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-009 | Legge di reciprocità quadratica | E | CANON-ARI-007 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |
| CANON-ARI-010 | Teorema di Zeckendorf | E | CANON-ARI-003 | `docs/canonical_mathematics/10-arithmetic-algebra.md` |

## COM — Combinatoria

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-COM-001 | Principio dei cassetti (pigeonhole) | E | CANON-SET-002 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-002 | Formula di inclusione-esclusione | E | CANON-SET-001 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-003 | Teorema di Hall (matrimonio) | E | CANON-COM-001 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-004 | Teorema di König | E | CANON-COM-003 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-005 | Teorema max-flow min-cut | E | CANON-COM-004 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-006 | Teorema di Menger | E | CANON-COM-003 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-007 | Formula di Eulero per grafi planari | E | CANON-GEO-022 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-008 | Teorema dei quattro colori | E | CANON-COM-007 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-009 | Teorema di Brooks | E | CANON-COM-007 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-010 | Teorema di Dirac | E | CANON-COM-006 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-011 | Teorema di Ramsey | E | CANON-COM-001 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-012 | Teorema di van der Waerden (combinatoria) | E | CANON-COM-011 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-013 | Teorema di Szemerédi (combinatoria) | E | CANON-COM-012 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-014 | Teorema di Green–Tao | E | CANON-COM-013 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-015 | Funzioni generatrici | E | CANON-ANA-023 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-016 | Numeri di Catalan | E | CANON-COM-015 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-017 | Teorema di Prüfer | E | CANON-COM-015 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-018 | Formula di Cayley per gli alberi | E | CANON-COM-017 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-019 | Teorema di Kirchhoff (alberi ricoprenti) | E | CANON-COM-018 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-020 | Teorema spettrale dei grafi | E | CANON-LIN-012 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-021 | Teorema di Mantel | E | CANON-COM-008 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-022 | Teorema di Turán | E | CANON-COM-021 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-023 | Teorema di Erdős–Szekeres | E | CANON-COM-011 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-024 | Teorema di Dilworth | E | CANON-COM-003 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-025 | Teorema di Sperner | E | CANON-COM-002 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-026 | Teorema di Hall–Paige | E | CANON-COM-003 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-027 | Teorema di Rado | E | CANON-COM-003 | `docs/canonical_mathematics/70-combinatorics.md` |
| CANON-COM-028 | Teorema di Whitney (matroide) | E | CANON-COM-027 | `docs/canonical_mathematics/70-combinatorics.md` |

## DIF — Geometria differenziale

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-DIF-001 | Varietà differenziale liscia (schema) | AX | CANON-TOP-001 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-002 | Spazio tangente e fibrato tangente | E | CANON-DIF-001 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-003 | Campi di vettori e flusso | E | CANON-DIF-002 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-004 | Derivata di Lie | E | CANON-DIF-003 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-005 | Forme differenziali e derivata esterna | E | CANON-DIF-002 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-006 | Lemma di Cartan | E | CANON-DIF-004, CANON-DIF-005 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-007 | Teorema di de Rham | E | CANON-DIF-005 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-008 | Teorema di Stokes | E | CANON-DIF-005 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-009 | Metrica riemanniana | E | CANON-DIF-001 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-010 | Connessione di Levi-Civita | E | CANON-DIF-009 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-011 | Geodetiche e mappa esponenziale | E | CANON-DIF-010 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-012 | Curvatura sezionale, di Ricci, scalare | E | CANON-DIF-010 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-013 | Identità di Bianchi | E | CANON-DIF-012 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-014 | Teorema di Gauss–Bonnet | E | CANON-DIF-012 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-015 | Teorema di Hopf–Rinow | E | CANON-DIF-011 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-016 | Teorema di Cartan–Hadamard | E | CANON-DIF-015 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-017 | Teorema di Myers | E | CANON-DIF-012 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-018 | Teorema di Bonnet–Myers | E | CANON-DIF-017 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-019 | Campi di Killing e isometrie | E | CANON-DIF-010 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-020 | Teorema di Frobenius | E | CANON-DIF-004 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-021 | Teorema di Darboux | E | CANON-DIF-020 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-022 | Teorema di Noether | E | CANON-DIF-021 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-023 | Gruppo di Lie e algebra di Lie | E | CANON-DIF-003 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-024 | Mappa esponenziale di Lie | E | CANON-DIF-023 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-025 | Teorema di Cartan–Killing | E | CANON-DIF-023 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-026 | Classificazione delle algebre di Lie semisemplici | E | CANON-DIF-025 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-027 | Teorema di Ado | E | CANON-DIF-023 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-028 | Teorema di Lie (terzo) | E | CANON-DIF-023 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-029 | Teorema di Mal'cev | E | CANON-DIF-028 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-030 | Teorema di Chow–Rashevskii | E | CANON-DIF-010 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-031 | Teorema di Nash–Moser | E | CANON-ANA-011 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-032 | Teorema di Whitney | E | CANON-DIF-001 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-033 | Teorema di Sard (versione geometrica) | E | CANON-ANA-030 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-034 | Teorema di tubular neighborhood | E | CANON-DIF-009 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-035 | Teorema di Poincaré–Hopf | E | CANON-DIF-019 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-036 | Teorema di Gauss–Bonnet (versione generale) | E | CANON-DIF-014 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-037 | Teorema di Chern–Weil | E | CANON-DIF-010 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-038 | Teorema di Riemann–Roch | E | CANON-DIF-007 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-039 | Teorema di Hirzebruch–Riemann–Roch | E | CANON-DIF-038 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-040 | Teorema di Atiyah–Singer | E | CANON-DIF-037 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-041 | Spazio di Minkowski (schema) | AX | CANON-DIF-009, CANON-GEO-037 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-042 | Trasformazioni di Lorentz | E | CANON-DIF-041 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-043 | Invarianza dell'intervallo | E | CANON-DIF-042 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-044 | Struttura causale e cono luce | E | CANON-DIF-041 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-045 | Cinematica relativistica: dilatazione e contrazione | E | CANON-DIF-043 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-046 | Teorema di reversibilità temporale | E | CANON-DIF-043 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-047 | Relatività generale: varietà lorentziane | E | CANON-DIF-041 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-048 | Equazioni di campo di Einstein | E | CANON-DIF-047, CANON-DIF-013 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-049 | Teorema di Penrose–Hawking (singolarità) | E | CANON-DIF-048 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-050 | Compatibilità frattale–Lorentz: domanda aperta | O | CANON-DIF-042, CANON-GEO-052 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-051 | Spazio causale (schema) | AX | CANON-DIF-044 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-052 | Teorema di Malament | E | CANON-DIF-051 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-053 | Teorema di Zeeman | E | CANON-DIF-044 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-054 | Ricostruzione della metrica da causale + volume | E | CANON-DIF-052 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-055 | Condizioni di distinguibilità causale | E | CANON-DIF-051 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-056 | Teorema di Penrose: struttura causale e singolarità | E | CANON-DIF-049, CANON-DIF-051 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-057 | Intervallo di Alexandrov (diamante causale) | E | CANON-DIF-051 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-058 | Topologia di Alexandrov | E | CANON-DIF-057 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-059 | Coni di luce e superficie di Cauchy | E | CANON-DIF-044, CANON-DIF-057 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-060 | Intervallo nullo e separazione lorentziana | E | CANON-DIF-043, CANON-DIF-044 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-061 | Superfici minime in S³ e superficie di Lawson ξ_{m,k} | E | CANON-DIF-001 | `docs/canonical_mathematics/90-differential-geometry.md` |
| CANON-DIF-062 | Metodo DPW e curva spettrale per superfici a curvatura media costante | E | CANON-DIF-061 | `docs/canonical_mathematics/90-differential-geometry.md` |

## GEO — Geometria

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-GEO-001 | Postulati di Euclide (schema) | AX | CANON-LIN-001, CANON-ARI-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-002 | Indipendenza del quinto postulato | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-003 | Somma degli angoli interni di un triangolo | E | CANON-GEO-001, CANON-GEO-010 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-004 | Teorema di Talete | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-005 | Teorema di Pitagora | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-006 | Teorema di Talete sulla circonferenza (angolo iscritto) | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-007 | Potenza di un punto rispetto a una circonferenza | E | CANON-GEO-006 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-008 | Asse radicale e circonferenze ortogonali | E | CANON-GEO-007 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-009 | Similitudine, omotetia e inversione | E | CANON-GEO-001, CANON-GEO-004 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-010 | Teoremi di Ceva e Menelao | E | CANON-GEO-005, CANON-GEO-006 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-011 | Teoremi di Desargues e Pappo | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-012 | Teorema di Pascal e Brianchon | E | CANON-GEO-011 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-013 | Sezione aurea | E | CANON-GEO-005 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-014 | Circonferenza: area e circonferenza | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-015 | Formula di Erone e formula dell'area | E | CANON-GEO-005 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-016 | Teoremi della mediana e di Apollonio | E | CANON-GEO-005 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-017 | Retta di Eulero e cerchio dei nove punti | E | CANON-GEO-010, CANON-GEO-006 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-018 | Teoremi di Ceva metrico e trigonometrico | E | CANON-GEO-010 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-019 | Teorema di Carnot e di Fagnano | E | CANON-GEO-006, CANON-GEO-015 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-020 | Coniche: classificazione e proprietà focali | E | CANON-GEO-001, CANON-GEO-013 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-021 | Teorema di Pitagora generalizzato (spazi euclorei) | E | CANON-GEO-005, CANON-LIN-009 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-022 | Formula di Eulero per i poliedri | E | CANON-GEO-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-023 | Classificazione dei solidi platonici | E | CANON-GEO-022, CANON-GEO-013 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-024 | Teorema di Pick | E | CANON-GEO-022 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-025 | Formula dello shoelace | E | CANON-GEO-024 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-026 | Vesica piscis: definizione e costruzione | E | CANON-GEO-007, CANON-GEO-008 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-027 | Vesica piscis: area esatta | E | CANON-GEO-026, CANON-GEO-014 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-028 | Vesica piscis: proprietà proiettive e invertive | E | CANON-GEO-026, CANON-GEO-009 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-029 | Vesica a tre cerchi: omotetia aurea | N | CANON-GEO-026, CANON-GEO-013, CANON-GEO-028 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-030 | Vesica piscis e sezione aurea | E | CANON-GEO-026, CANON-GEO-013 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-031 | Geometria proiettiva: dualità | E | CANON-GEO-011, CANON-GEO-012 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-032 | Invariante cross-ratio | E | CANON-GEO-031 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-033 | Geometria analitica: coordinate e distance | E | CANON-GEO-001, CANON-LIN-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-034 | Geometria affine: baricentro e convessità | E | CANON-GEO-001, CANON-LIN-001 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-035 | Geometria euclidea tridimensionale: solidi platonici e tassellazioni | E | CANON-GEO-023, CANON-GEO-022 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-036 | Teorema di Dehn: impossibilità della duplicazione del cubo | E | CANON-GEO-005 | `docs/canonical_mathematics/30-classical-geometry.md` |
| CANON-GEO-037 | Spazio metrico puntato (schema) | AX | CANON-TOP-001 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-038 | Ingrandimento (rescaling) di uno spazio metrico | E | CANON-GEO-037 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-039 | Cono tangente (tangent cone) | E | CANON-GEO-038 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-040 | Convergenza di Gromov–Hausdorff | E | CANON-GEO-037 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-041 | Spazi doppi (doubling) | E | CANON-GEO-037 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-042 | Misure di Ahlfors regolari | E | CANON-GEO-041 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-043 | Dimensione di Hausdorff | E | CANON-GEO-037 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-044 | Dimensione box-counting | E | CANON-GEO-043 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-045 | Insieme autosimile | E | CANON-GEO-043 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-046 | Sistema di funzioni iterate (IFS) | E | CANON-GEO-045 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-047 | Condizione dell'insieme aperto (OSC) | E | CANON-GEO-046 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-048 | Formula di Hutchinson–Moran | E | CANON-GEO-047 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-049 | Curva di Koch | E | CANON-GEO-046 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-050 | Triangolo di Sierpiński | E | CANON-GEO-046 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-051 | Insieme di Cantor | E | CANON-GEO-046 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-052 | Insieme di Mandelbrot: definizione | E | CANON-ANA-023 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-053 | Insiemi di Julia e Fatou | E | CANON-GEO-052 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-054 | Autosimilarità locale di Misiurewicz | E | CANON-GEO-052 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-055 | Congettura MLC (local connectivity) | O | CANON-GEO-052 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-056 | Spazio di Gromov–Hausdorff | E | CANON-GEO-040 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-057 | Teorema di Preiss–Tišer | E | CANON-GEO-043 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-058 | Teorema di Marstrand–Mattila | E | CANON-GEO-043 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-059 | Teorema di Besicovitch | E | CANON-GEO-043 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-060 | Curvatura di Minkowski (box dimension) | E | CANON-GEO-044 | `docs/canonical_mathematics/45-metric-geometry.md` |
| CANON-GEO-061 | Intersezione di sfere e circonferenze: condizione di non vuoto | E | CANON-GEO-026 | `docs/canonical_mathematics/30-classical-geometry.md` |

## LIN — Algebra lineare

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-LIN-001 | Spazio vettoriale e base (schema) | AX | CANON-ALG-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-002 | Teorema di rango-nullo | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-003 | Teorema di Cayley–Hamilton | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-004 | Teorema spettrale per operatori autaggiunti | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-005 | Forma normale di Jordan | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-006 | Decomposizione ai valori singolari (SVD) | E | CANON-LIN-004 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-007 | Gram–Schmidt | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-008 | Determinante: proprietà e volume | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-009 | Disuguaglianza di Cauchy–Schwarz | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-010 | Polinomio minimo e diagonalizzabilità | E | CANON-LIN-003 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-011 | Disuguaglianza di Gershgorin | E | CANON-LIN-005 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-012 | Teorema di Perron–Frobenius | E | CANON-LIN-004 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-013 | Teorema spettrale per operatori compatti | E | CANON-LIN-004 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-014 | Teorema di Riesz–Fischer | E | CANON-LIN-013 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-015 | Dualità e spazi duali | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-016 | Tensori e prodotti tensoriali | E | CANON-LIN-001 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-017 | Teorema di decomposizione primaria | E | CANON-LIN-005 | `docs/canonical_mathematics/20-linear-algebra.md` |
| CANON-LIN-018 | Valutazione di matrici e polinomi di matrici | E | CANON-LIN-003 | `docs/canonical_mathematics/20-linear-algebra.md` |

## LOG — Logica e fondamenti

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-LOG-001 | Completezza di Gödel per la logica del primo ordine | E | — | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-LOG-002 | Teorema di compattezza | E | CANON-LOG-001 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-LOG-003 | Teoremi di Löwenheim–Skolem | E | CANON-LOG-002 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-LOG-004 | Indecidibilità di Church–Turing | E | CANON-LOG-005 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-LOG-005 | Incompletezze di Gödel | E | — | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-LOG-006 | Indefinibilità di Tarski | E | — | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-LOG-007 | Teorema di completezza di Gödel (versione algebrica) | E | CANON-LOG-001 | `docs/canonical_mathematics/00-logic-set-theory.md` |

## NUM — Teoria dei numeri

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-NUM-001 | Teorema dei numeri primi (PNT) | E | CANON-ARI-004, CANON-ARI-008 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-002 | Ipotesi di Riemann | O | CANON-NUM-001 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-003 | Teorema di Dirichlet sulle progressioni aritmetiche (NT) | E | CANON-ARI-008, CANON-NUM-001 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-004 | Teorema di Fermat: ultimo teorema | E | CANON-ARI-003 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-005 | Congettura di Goldbach | O | CANON-ARI-004 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-006 | Congettura dei primi gemelli | O | CANON-ARI-004 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-007 | Teorema di Wilson | E | CANON-ARI-007 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-008 | Funzione di Eulero e teorema di Eulero | E | CANON-ARI-007 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-009 | Teorema di Bézout per i polinomi | E | CANON-ALG-007 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-010 | Frazioni continue e approssimazione diofantea | E | CANON-ANA-001 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-011 | Teorema di Liouville sull'approssimazione | E | CANON-NUM-010 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-012 | Teorema di Hermite–Lindemann | E | CANON-ALG-002, CANON-NUM-011 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-013 | Teorema di Gelfond–Schneider | E | CANON-NUM-012 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-014 | Teorema di Catalan (congettura di Mihăilescu) | E | CANON-ARI-003 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-015 | Teorema di Fermat per $n=4$ e $n=3$ | E | CANON-ARI-003 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-016 | Teorema di Zsigmondy | E | CANON-ARI-007 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-017 | Teorema di Chebyshev sui primi | E | CANON-NUM-001 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-018 | Ipotesi di Riemann generalizzata (GRH) | O | CANON-NUM-002 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-019 | Teorema di Frobenius sui gruppi | E | CANON-ALG-010 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-020 | Teorema di Feit–Thompson (congettura di Burnside) | E | CANON-NUM-019 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-021 | Classificazione dei gruppi finiti semplici | E | CANON-NUM-020 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-022 | Teorema di Lagrange (gruppi finiti) | E | CANON-ALG-010 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-023 | Teorema di Cauchy (gruppi) | E | CANON-NUM-022 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-024 | Teorema di Sylow | E | CANON-NUM-023 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-025 | Teorema di Burnside (p^a q^b) | E | CANON-NUM-024 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-026 | Teorema di Hall (matrici) | E | CANON-LIN-012 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-027 | Teorema del resto cinese per polinomi | E | CANON-ARI-006, CANON-NUM-009 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-028 | Teorema di Hensel | E | CANON-NUM-027 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-029 | Teorema di Ostrowski | E | CANON-NUM-028 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-030 | Teorema di Mahler–Weyl | E | CANON-NUM-028 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-031 | Teorema di Krasner | E | CANON-NUM-029 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-032 | Teorema di Tate | E | CANON-NUM-031 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-033 | Teorema di Faltings | E | CANON-ALG-006 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-034 | Teorema di Wiles (modularità) | E | CANON-NUM-004 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-035 | Teorema di Mazur | E | CANON-NUM-034 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-036 | Teorema di Serre | E | CANON-NUM-035 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-037 | Teorema di Shimura–Taniyama–Weil | E | CANON-NUM-034 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-038 | Teorema di Langlands (corrispondenza) | E | CANON-NUM-036 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-039 | Teorema di Birch–Swinnerton-Dyer | O | CANON-NUM-035 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-040 | Teorema di Hasse–Minkowski | E | CANON-NUM-029 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-041 | Teorema di Minkowski sui reticoli | E | CANON-NUM-040 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-042 | Teorema di Thue–Siegel–Roth | E | CANON-NUM-011 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-043 | Teorema di Skolem–Mahler–Lech | E | CANON-NUM-028 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-044 | Teorema di van der Waerden | E | CANON-COM-001 | `docs/canonical_mathematics/60-number-theory.md` |
| CANON-NUM-045 | Teorema di Szemerédi | E | CANON-NUM-044 | `docs/canonical_mathematics/60-number-theory.md` |

## PRO — Probabilità e dinamica

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-PRO-001 | Assiomi di Kolmogorov (schema) | AX | CANON-TOP-001 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-002 | Legge dei grandi numeri (debole) | E | CANON-PRO-001, CANON-ANA-019 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-003 | Legge forte dei grandi numeri | E | CANON-PRO-002 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-004 | Teorema del limite centrale (CLT) | E | CANON-PRO-003 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-005 | Disuguaglianze di Chebyshev, Markov, Chernoff | E | CANON-PRO-001 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-006 | Lemmi di Borel–Cantelli | E | CANON-PRO-001 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-007 | Teorema di Bayes | E | CANON-PRO-001 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-008 | Speranza condizionata | E | CANON-PRO-007 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-009 | Teorema di convergenza delle martingale | E | CANON-PRO-008 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-010 | Teorema di arresto opzionale | E | CANON-PRO-009 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-011 | Teorema di esistenza del moto browniano | E | CANON-PRO-001 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-012 | Formula di Itô | E | CANON-PRO-011 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-013 | Equazione di Fokker–Planck | E | CANON-PRO-012 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-014 | Teorema di Kipnis–Varadhan | E | CANON-PRO-011 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-015 | Teorema di Birkhoff (ergodico) | E | CANON-PRO-008 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-016 | Teorema di Poincaré (ricorrenza) | E | CANON-PRO-015 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-017 | Teorema di Shannon (canale) | E | CANON-PRO-001 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-018 | Teorema di sorgente-codifica (rate-distortion) | E | CANON-PRO-017 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-019 | Teorema di Cramér–Wold | E | CANON-PRO-004 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-020 | Teorema di Rao–Blackwell | E | CANON-PRO-008 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-021 | Teorema di Cramér–Rao | E | CANON-PRO-020 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-022 | Teorema di Neyman–Pearson | E | CANON-PRO-005 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-023 | Teorema di de Moivre–Laplace | E | CANON-PRO-004 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-024 | Teorema di Lindeberg | E | CANON-PRO-004 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-025 | Teorema di Lévy | E | CANON-PRO-004 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-026 | Teorema di continuità di Vitali–Hahn–Saks | E | CANON-ANA-019 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-027 | Teorema di Radon–Nikodym | E | CANON-ANA-035 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-028 | Teorema di Fubini (misure) | E | CANON-ANA-018 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-029 | Teorema di disintegrazione | E | CANON-PRO-027 | `docs/canonical_mathematics/80-probability-dynamics.md` |
| CANON-PRO-030 | Teorema di Doob (decomposizione) | E | CANON-PRO-008 | `docs/canonical_mathematics/80-probability-dynamics.md` |

## SET — Insiemi e fondamenti

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-SET-001 | Assiomi ZFC (schema) | AX | CANON-SET-002 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-SET-002 | Teorema di Cantor | E | CANON-SET-001 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-SET-003 | Teorema del benordinamento | E | CANON-SET-001 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-SET-004 | Aritmetica dei cardinali | E | CANON-SET-003, CANON-SET-002 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-SET-005 | Indipendenza dell'ipotesi del continuo | E | CANON-SET-001, CANON-SET-002 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-SET-006 | Assioma della scelta: equivalenze classiche | E | CANON-SET-003 | `docs/canonical_mathematics/00-logic-set-theory.md` |
| CANON-SET-007 | Teorema di Löwenheim–Skolem generalizzato per cardinali forti | E | CANON-SET-003 | `docs/canonical_mathematics/00-logic-set-theory.md` |

## TOP — Topologia

| ID | Titolo | Stato | Dipende da | File |
|---|---|---|---|---|
| CANON-TOP-001 | Spazio topologico (schema) | AX | CANON-SET-001 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-002 | Separazione di Hausdorff | E | CANON-TOP-001 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-003 | Compattezza: definizioni equivalenti | E | CANON-TOP-001 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-004 | Teorema di Tychonoff | E | CANON-TOP-003, CANON-SET-006 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-005 | Teorema di Heine–Cantor | E | CANON-TOP-003 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-006 | Connessione e connessione per archi | E | CANON-TOP-001 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-007 | Teorema di propagazione della connessione | E | CANON-TOP-006 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-008 | Teorema di Jordan | E | CANON-TOP-006 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-009 | Invarianza del dominio di Brouwer | E | CANON-TOP-002 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-010 | Teorema di punto fisso di Brouwer | E | CANON-TOP-009 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-011 | Teorema di Borsuk–Ulam | E | CANON-TOP-010 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-012 | Teorema del riccio (hairy ball) | E | CANON-TOP-011 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-013 | Gruppo fondamentale e rivestimenti | E | CANON-TOP-006 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-014 | Teorema di sollevamento | E | CANON-TOP-013 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-015 | Teorema di van Kampen | E | CANON-TOP-013 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-016 | Omologia singolare: assiomi di Eilenberg–Steenrod | E | CANON-TOP-001 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-017 | Sequenza esatta lunga di omologia | E | CANON-TOP-016 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-018 | Teorema di Brouwer di non retrazione | E | CANON-TOP-010 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-019 | Teorema di classificazione delle superfici | E | CANON-TOP-016 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-020 | Teorema di uniformizzazione | E | CANON-ANA-053 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-021 | Teorema di Poincaré (congettura, dimostrata) | E | CANON-TOP-016, CANON-TOP-019 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-022 | Teorema di classificazione delle varietà 1-dimensionali | E | CANON-TOP-019 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-023 | Teorema di Urysohn | E | CANON-TOP-002 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-024 | Teorema di Tietze | E | CANON-TOP-023 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-025 | Teorema di Stone–Čech | E | CANON-TOP-003 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-026 | Teorema di Alexandroff (compattificazione) | E | CANON-TOP-025 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-027 | Teorema di Banach–Alaoglu | E | CANON-TOP-003 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-028 | Teorema di Eberlein–Šmulian | E | CANON-TOP-027 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-029 | Teorema di Arzelà–Ascoli (versione topologica) | E | CANON-ANA-026 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-030 | Teorema di Baire per spazi localmente compatti | E | CANON-ANA-029 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-031 | Teorema di Tychonoff per spazi completamente regolari | E | CANON-TOP-004 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-032 | Teorema di Urysohn (metrizzazione) | E | CANON-TOP-023 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-033 | Teorema di Nagata–Smirnov | E | CANON-TOP-032 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-034 | Teorema di Tietze–Urysohn (estensione) | E | CANON-TOP-024 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-035 | Teorema di invarianza della dimensione | E | CANON-TOP-009 | `docs/canonical_mathematics/50-topology.md` |
| CANON-TOP-036 | Teorema di invarianza della frontiera | E | CANON-TOP-035 | `docs/canonical_mathematics/50-topology.md` |
