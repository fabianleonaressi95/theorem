# Canone — aritmetica e algebra

### CANON-ARI-001 — Assiomi di Peano (secondo ordine)
- status: AX
- requires: peano-arithmetic, first-order-logic, set-theory
- depends: CANON-SET-002
- statement: Esiste un elemento $0$, una funzione successore $S$ iniettiva con $0\notin\mathrm{im}(S)$, e induction: ogni insieme contenente $0$ e chiuso per $S$ contiene tutti i naturali.
- source: Peano 1889; Dedekind 1888.
- notes: La versione del primo ordine (PA) è più debole: ammette modelli non standard.

### CANON-ARI-002 — Principio di induzione matematica
- status: E
- requires: peano-arithmetic
- depends: CANON-ARI-001
- statement: Se $P(0)$ e $P(n)\Rightarrow P(n+1)$ per ogni $n$, allora $P(n)$ per ogni $n\in\mathbb N$.
- source: Conseguenza diretta degli assiomi di Peano.
- notes: Equivalente allo schema di induzione nel primo ordine.

### CANON-ARI-003 — Teorema fondamentale dell'aritmetica
- status: E
- requires: peano-arithmetic, int-ring
- depends: CANON-ARI-001, CANON-ARI-005
- statement: Ogni intero $>1$ si fattorizza in primi in modo unico a meno dell'ordine.
- source: Euclide, *Elementi* IX.7–IX.9.
- notes: Unicità usa il lemma di Euclide (CANON-ARI-005); vale in $\mathbb Z$, non in $\mathbb Z[\sqrt{-5}]$.

### CANON-ARI-004 — Esistenza di infiniti primi
- status: E
- requires: peano-arithmetic, int-ring
- depends: CANON-ARI-001
- statement: Per ogni $n$ esiste un primo $p>n$; la successione dei primi è infinita.
- source: Euclide, *Elementi* IX.20.
- notes: Dimostrazione per assurdo con $p_1\cdots p_n+1$.

### CANON-ARI-005 — Lemma di Euclide e identità di Bézout
- status: E
- requires: int-ring
- depends: CANON-ARI-003
- statement: Se $p$ primo e $p\mid ab$ allora $p\mid a$ o $p\mid b$; per ogni $a,b$ esistono $x,y$ con $ax+by=\gcd(a,b)$.
- source: Euclide; Bézout.
- notes: Generalizza a domini di Dedekind/PID; in $\mathbb Z[\sqrt{-5}]$ l'analogo fallisce.

### CANON-ARI-006 — Teorema cinese dei resti
- status: E
- requires: int-ring
- depends: CANON-ARI-005
- statement: Se $m_1,\dots,m_k$ sono a due a due coprimi, il sistema $x\equiv a_i\pmod{m_i}$ ha soluzione unica modulo $M=\prod m_i$.
- source: Sunzi Suanjing; classico.
- notes: Vale in ogni anello a ideali comaximali.

### CANON-ARI-007 — Piccolo teorema di Fermat ed Eulero–Fermat
- status: E
- requires: int-ring, finite-field
- depends: CANON-ARI-003
- statement: $a^{p-1}\equiv1\pmod p$ per $p\nmid a$ primo; più in generale $a^{\varphi(n)}\equiv1\pmod n$ per $\gcd(a,n)=1$.
- source: Fermat; Eulero.
- notes: Base dei test di primalità e della crittografia RSA.

### CANON-ARI-008 — Teorema di Dirichlet sulle progressioni aritmetiche
- status: E
- requires: real-field, complex-field
- depends: CANON-ARI-007
- statement: Per ogni $a,d$ coprimi esistono infiniti primi $p\equiv a\pmod d$.
- source: Dirichlet 1837.
- notes: Dimostrato con serie $L$; caso $a=1$ più elementare.

### CANON-ARI-009 — Legge di reciprocità quadratica
- status: E
- requires: int-ring
- depends: CANON-ARI-007
- statement: Per primi dispari distinti $p,q$: $\left(\frac pq\right)\left(\frac qp\right)=(-1)^{\frac{p-1}{2}\frac{q-1}{2}}$.
- source: Gauss 1801.
- notes: Pietra miliare della teoria algebrica dei numeri.

### CANON-ARI-010 — Teorema di Zeckendorf
- status: E
- requires: int-ring
- depends: CANON-ARI-003
- statement: Ogni intero positivo $N$ si scrive in modo unico come somma di numeri di Fibonacci non consecutivi: $N=\sum_i a_i F_i$ con $a_i\in\{0,1\}$ e $a_i a_{i+1}=0$.
- source: Zeckendorf 1972 (equivalente a L. Carlitz 1968; precedenti di Lucas).
- notes: Codifica discreta alternativa al binario; usata in ZECKENDORF-Q6-TWIN-001 per la quantizzazione dei tick relativistici.

### CANON-ALG-001 — Definizione di campo
- status: AX
- requires: set-theory, first-order-logic
- depends:
- statement: Un campo è un anello commutativo con unità in cui ogni elemento non nullo ha inverso.
- source: Definizione standard.
- notes: Schema, non teorema.

### CANON-ALG-002 — Teorema fondamentale dell'algebra
- status: E
- requires: complex-field, algebraic-closure
- depends: CANON-ALG-001, CANON-ANA-050
- statement: Ogni polinomio non costante a coefficienti complessi ha una radice in $\mathbb C$; $\mathbb C$ è algebraicamente chiuso.
- source: Gauss 1799/1816; Argand, Cauchy.
- notes: Dipende dal teorema di Liouville (CANON-ANA-050) nella prova classica.

### CANON-ALG-003 — Chiusura algebrica esiste e contiene ogni campo
- status: E
- requires: field
- depends: CANON-ALG-001
- statement: Ogni campo $F$ ammette una chiusura algebrica $\bar F$, unica a meno di isomorfismo, e ogni estensione algebrica di $F$ si immerge in $\bar F$.
- source: Steinitz 1910.
- notes: `field` è un prerequisito generico non in vocabolario: si usa `rat-field`/`real-field` come istanza.

### CANON-ALG-004 — Teorema di Galois (corrispondenza)
- status: E
- requires: field
- depends: CANON-ALG-001, CANON-ALG-003
- statement: Per un'estensione di Galois finita $L/K$, c'è una corrispondenza anti-equivalente tra sottogruppi di $\mathrm{Gal}(L/K)$ e sottocampi intermedi.
- source: Galois 1830; forma moderna Artin.
- notes: Fondamento della teoria delle equazioni.

### CANON-ALG-005 — Criterio di risolubilità per radicali
- status: E
- requires: field
- depends: CANON-ALG-004
- statement: Un'equazione irriducibile su $\mathbb Q$ è risolubile per radicali sse il suo gruppo di Galois è risolubile.
- source: Galois; Abel (grado ≥5 non risolubile).
- notes: Abel–Ruffini è il caso $S_n$.

### CANON-ALG-006 — Teorema di Hilbert sui zeri (Nullstellensatz)
- status: E
- requires: algebraic-closure, polynomial-ring
- depends: CANON-ALG-001
- statement: Per un ideale $I\subseteq k[x_1,\dots,x_n]$ con $k$ algebricamente chiuso, le soluzioni comuni di $I$ nell'affine $\mathbb A^n$ corrispondono ai massimali di $k[x]/I$; $\sqrt I$ è l'intersezione degli ideali massimali contenenti $I$.
- source: Hilbert 1893.
- notes: Base della geometria algebrica.

### CANON-ALG-007 — Teorema della base di Hilbert
- status: E
- requires: polynomial-ring
- depends: CANON-ALG-001
- statement: Se $R$ è un anello noetheriano, anche $R[x]$ lo è; in particolare $k[x_1,\dots,x_n]$ è noetheriano.
- source: Hilbert 1888.
- notes: Fondamento della terminazione di algoritmi algebrici.

### CANON-ALG-008 — Lemma di Nakayama
- status: E
- requires: module
- depends: CANON-ALG-007
- statement: Se $M$ è un $R$-modulo finitamente generato e $I\subseteq J(R)$ è un ideale nel radicale di Jacobson, allora $IM=M$ implica $M=0$.
- source: Nakayama.
- notes: Strumento centrale in geometria algebrica e teoria delle rappresentazioni.

### CANON-ALG-009 — Teorema di Jordan–Hölder
- status: E
- requires: module
- depends: CANON-ALG-007
- statement: Le serie di composizione di un modulo di lunghezza finita hanno gli stessi fattori di composizione a meno di permutazione e isomorfismo.
- source: Jordan, Hölder.
- notes: Unicità dei fattori; non l'esistenza.

### CANON-ALG-010 — Teorema di Artin–Wedderburn
- status: E
- requires: algebra
- depends: CANON-ALG-001
- statement: Ogni anello semisemplice è isomorfo a un prodotto di matrici su anelli divisionari; un'algebra simpleggiante complessa di dimensione finita è $M_n(\mathbb C)$.
- source: Artin, Wedderburn.
- notes: Base della classificazione delle rappresentazioni.

### CANON-ALG-011 — Teorema di Wedderburn sui corpi finiti
- status: E
- requires: finite-field
- depends: CANON-ALG-010
- statement: Ogni corpo finito è commutativo; per ogni primo $p$ e $n\geq1$ esiste un unico (a meno di isomorfismo) campo con $p^n$ elementi.
- source: Wedderburn 1905.
- notes: Fondamento di crittografia e codici.
