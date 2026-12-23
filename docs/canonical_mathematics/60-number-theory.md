# Canone — teoria dei numeri

### CANON-NUM-001 — Teorema dei numeri primi (PNT)
- status: E
- requires: real-field
- depends: CANON-ARI-004, CANON-ARI-008
- statement: $\pi(x)\sim x/\log x$ dove $\pi(x)$ conta i primi $\leq x$.
- source: Hadamard, de la Vallée Poussin 1896.
- notes: Fondamento della distribuzione dei primi; dimostrato con analisi complessa.

### CANON-NUM-002 — Ipotesi di Riemann
- status: O
- requires: complex-field
- depends: CANON-NUM-001
- statement: Gli zeri non banali della funzione zeta di Riemann hanno parte reale $1/2$.
- source: Riemann 1859; ipotesi aperta.
- notes: Uno dei problemi aperti più famosi; equivalente a stime precise sul resto del PNT.

### CANON-NUM-003 — Teorema di Dirichlet sulle progressioni aritmetiche (NT)
- status: E
- requires: real-field, complex-field
- depends: CANON-ARI-008, CANON-NUM-001
- statement: Per ogni $a,d$ coprimi, $\pi(x;a,d)\sim\frac{1}{\varphi(d)}\frac{x}{\log x}$.
- source: Dirichlet; forma quantitativa.
- notes: Generalizza il teorema di Dirichlet con densità.

### CANON-NUM-004 — Teorema di Fermat: ultimo teorema
- status: E
- requires: int-ring
- depends: CANON-ARI-003
- statement: Per $n>2$, l'equazione $x^n+y^n=z^n$ non ha soluzioni intere positive.
- source: Fermat 1637; dimostrato da Wiles 1995 (con Taylor).
- notes: Dimostrazione usando curve ellittiche e forme modulari.

### CANON-NUM-005 — Congettura di Goldbach
- status: O
- requires: int-ring
- depends: CANON-ARI-004
- statement: Ogni intero pari $>2$ è somma di due primi.
- source: Goldbach 1742; aperta.
- notes: Verificata fino a limiti enormi; non dimostrata.

### CANON-NUM-006 — Congettura dei primi gemelli
- status: O
- requires: int-ring
- depends: CANON-ARI-004
- statement: Esistono infiniti coppie di primi che differiscono di 2.
- source: Aperta; Zhang 2013 ha mostrato gap limitato.
- notes: Il gap più piccolo è 2; la congettura è su infiniti esempi.

### CANON-NUM-007 — Teorema di Wilson
- status: E
- requires: int-ring, finite-field
- depends: CANON-ARI-007
- statement: $p$ è primo sse $(p-1)!\equiv-1\pmod p$.
- source: Wilson; teorema classico.
- notes: Criterio di primalità teorico.

### CANON-NUM-008 — Funzione di Eulero e teorema di Eulero
- status: E
- requires: int-ring
- depends: CANON-ARI-007
- statement: $\varphi(n)$ conta gli interi $\leq n$ coprimi con $n$; se $\gcd(a,n)=1$ allora $a^{\varphi(n)}\equiv1\pmod n$.
- source: Eulero.
- notes: Fondamento della crittografia RSA.

### CANON-NUM-009 — Teorema di Bézout per i polinomi
- status: E
- requires: polynomial-ring, field
- depends: CANON-ALG-007
- statement: Per polinomi $f,g\in K[x]$ esistono $u,v$ con $uf+vg=\gcd(f,g)$.
- source: Classico.
- notes: Generalizza l'identità di Bézout agli interi.

### CANON-NUM-010 — Frazioni continue e approssimazione diofantea
- status: E
- requires: real-field, rat-field
- depends: CANON-ANA-001
- statement: Ogni numero irrazionale ha uno sviluppo in frazioni continue infinito e unico; i convergenti forniscono le migliori approssimazioni razionali.
- source: Lagrange, Legendre.
- notes: Fondamento della teoria dell'approssimazione diofantea.

### CANON-NUM-011 — Teorema di Liouville sull'approssimazione
- status: E
- requires: real-field
- depends: CANON-NUM-010
- statement: Un numero algebrico irrazionale non può essere approssimato da razionali meglio di $O(q^{-n})$ dove $n$ è il grado.
- source: Liouville 1844.
- notes: Fondamento della teoria dei numeri trascendenti.

### CANON-NUM-012 — Teorema di Hermite–Lindemann
- status: E
- requires: complex-field
- depends: CANON-ALG-002, CANON-NUM-011
- statement: Se $\alpha$ è algebrico non nullo, $e^\alpha$ è trascendente; in particolare $e$ e $\pi$ sono trascendenti.
- source: Hermite 1873; Lindemann 1882.
- notes: Risolve la quadratura del cerchio.

### CANON-NUM-013 — Teorema di Gelfond–Schneider
- status: E
- requires: complex-field
- depends: CANON-NUM-012
- statement: Se $\alpha$ e $\beta$ sono algebrici con $\alpha\neq0,1$ e $\beta$ irrazionale, allora $\alpha^\beta$ è trascendente.
- source: Gelfond 1934; Schneider 1934.
- notes: Generalizza Hermite–Lindemann.

### CANON-NUM-014 — Teorema di Catalan (congettura di Mihăilescu)
- status: E
- requires: int-ring
- depends: CANON-ARI-003
- statement: Le uniche potenze consecutive di interi $>1$ sono $8=2^3$ e $9=3^2$.
- source: Mihăilescu 2002; dimostrato.
- notes: Risolve una congettura vecchia di 430 anni.

### CANON-NUM-015 — Teorema di Fermat per $n=4$ e $n=3$
- status: E
- requires: int-ring
- depends: CANON-ARI-003
- statement: L'equazione $x^4+y^4=z^4$ non ha soluzioni intere positive (Fermat); $x^3+y^3=z^3$ non ha soluzioni intere primitive (Eulero).
- source: Fermat; Eulero.
- notes: Casi speciali del teorema di Fermat.

### CANON-NUM-016 — Teorema di Zsigmondy
- status: E
- requires: int-ring
- depends: CANON-ARI-007
- statement: Per $a>b>0$ coprimi, $a^n-b^n$ ha un fattore primo primitivo per ogni $n>1$ tranne casi eccezionali.
- source: Zsigmondy 1892.
- notes: Strumento nella teoria dei numeri primitivi.

### CANON-NUM-017 — Teorema di Chebyshev sui primi
- status: E
- requires: real-field
- depends: CANON-NUM-001
- statement: Esistono costanti $c_1,c_2>0$ tali che $c_1\frac{x}{\log x}<\pi(x)<c_2\frac{x}{\log x}$.
- source: Chebyshev 1850.
- notes: Prima stima quantitativa del PNT.

### CANON-NUM-018 — Ipotesi di Riemann generalizzata (GRH)
- status: O
- requires: complex-field
- depends: CANON-NUM-002
- statement: Gli $L$-funzioni di Dirichlet hanno tutti gli zeri non banali sulla linea critica $\Re(s)=1/2$.
- source: Aperta; generalizza RH.
- notes: Implica risultati forti su primi in progressioni aritmetiche.

### CANON-NUM-019 — Teorema di Frobenius sui gruppi
- status: E
- requires: finite-group, representation-theory
- depends: CANON-ALG-010
- statement: Se $p$ divide l'ordine di un gruppo finito $G$, esiste un elemento di ordine $p$ in $G$.
- source: Frobenius 1895.
- notes: Fondamento della teoria dei gruppi finiti.

### CANON-NUM-020 — Teorema di Feit–Thompson (congettura di Burnside)
- status: E
- requires: finite-group
- depends: CANON-NUM-019
- statement: Ogni gruppo finito di ordine dispari è risolubile.
- source: Feit–Thompson 1963; dimostrazione lunga ~255 pagine.
- notes: Uno dei teoremi più lunghi della matematica.

### CANON-NUM-021 — Classificazione dei gruppi finiti semplici
- status: E
- requires: finite-group
- depends: CANON-NUM-020
- statement: Ogni gruppo finito semplice è ciclico di ordine primo, alternante, di Lie di tipo noto, o uno dei 26 gruppi sporadici.
- source: Annuncio 1980s; dimostrazione collaborativa.
- notes: Uno dei più grandi risultati della matematica del XX secolo.

### CANON-NUM-022 — Teorema di Lagrange (gruppi finiti)
- status: E
- requires: finite-group
- depends: CANON-ALG-010
- statement: L'ordine di un sottogruppo divide l'ordine del gruppo.
- source: Lagrange.
- notes: Fondamento della teoria dei gruppi finiti.

### CANON-NUM-023 — Teorema di Cauchy (gruppi)
- status: E
- requires: finite-group
- depends: CANON-NUM-022
- statement: Se $p$ divide $|G|$, esiste un elemento di ordine $p$ in $G$.
- source: Cauchy 1845.
- notes: Generalizza il teorema di Frobenius.

### CANON-NUM-024 — Teorema di Sylow
- status: E
- requires: finite-group
- depends: CANON-NUM-023
- statement: Per ogni primo $p$ che divide $|G|$, esiste un $p$-sottogruppo di Sylow di ordine $p^a$ dove $p^a\mid |G|$; tutti i $p$-sottogruppi di Sylow sono coniugati.
- source: Sylow 1872.
- notes: Fondamento della teoria dei gruppi finiti.

### CANON-NUM-025 — Teorema di Burnside (p^a q^b)
- status: E
- requires: finite-group
- depends: CANON-NUM-024
- statement: Un gruppo finito di ordine $p^a q^b$ (con $p,q$ primi) è risolubile.
- source: Burnside 1904.
- notes: Caso speciale della congettura di Burnside.

### CANON-NUM-026 — Teorema di Hall (matrici)
- status: E
- requires: matrix-ring, real-field
- depends: CANON-LIN-012
- statement: Una matrice stocastica ha autovalore 1 semplice e tutti gli altri autovalori di modulo $<1$ se è irriducibile e aperiodica.
- source: Hall 1953; teoria delle catene di Markov.
- notes: Fondamento della teoria delle catene di Markov.

### CANON-NUM-027 — Teorema del resto cinese per polinomi
- status: E
- requires: polynomial-ring, finite-field
- depends: CANON-ARI-006, CANON-NUM-009
- statement: Per polinomi $m_1,\dots,m_k$ a due a due coprimi in $F[x]$, il sistema $f\equiv a_i\pmod{m_i}$ ha soluzione unica modulo $\prod m_i$.
- source: Generalizzazione del teorema cinese dei resti.
- notes: Fondamento della teoria dei codici.

### CANON-NUM-028 — Teorema di Hensel
- status: E
- requires: padic-field, polynomial-ring
- depends: CANON-NUM-027
- statement: Se un polinomio $f\in\mathbb Z_p[x]$ ha una radice semplice modulo $p$, si solleva a una radice in $\mathbb Z_p$.
- source: Hensel 1891.
- notes: Fondamento della teoria dei numeri p-adici.

### CANON-NUM-029 — Teorema di Ostrowski
- status: E
- requires: valued-field
- depends: CANON-NUM-028
- statement: Ogni valore assoluto non banale su $\mathbb Q$ è equivalente al valore assoluto usuale o a un valore p-adico.
- source: Ostrowski 1918.
- notes: Fondamento della teoria dei valori assoluti.

### CANON-NUM-030 — Teorema di Mahler–Weyl
- status: E
- requires: padic-field
- depends: CANON-NUM-028
- statement: Una serie di potenze converge in $\mathbb Q_p$ sse i suoi coefficienti tendono a 0; il raggio di convergenza è determinato dalla norma p-adica.
- source: Mahler, Weyl.
- notes: Fondamento dell'analisi p-adica.

### CANON-NUM-031 — Teorema di Krasner
- status: E
- requires: padic-field
- depends: CANON-NUM-029
- statement: Un'estensione finita di $\mathbb Q_p$ è determinata dal suo polinomio minimo; l'anello degli interi è un PID.
- source: Krasner.
- notes: Fondamento della teoria dei campi locali.

### CANON-NUM-032 — Teorema di Tate
- status: E
- requires: padic-field, cohomology
- depends: CANON-NUM-031
- statement: La coomologia di Galois di un $\mathbb Q_p$-spazio vettoriale è calcolabile tramite il complesso di Tate.
- source: Tate 1967.
- notes: Fondamento della teoria di Hodge p-adica.

### CANON-NUM-033 — Teorema di Faltings
- status: E
- requires: algebraic-geometry, diophantine
- depends: CANON-ALG-006
- statement: Una curva di genere $\geq2$ su $\mathbb Q$ ha un numero finito di punti razionali.
- source: Faltings 1983; congettura di Mordell.
- notes: Risolve la congettura di Mordell.

### CANON-NUM-034 — Teorema di Wiles (modularità)
- status: E
- requires: algebraic-geometry, number-theory
- depends: CANON-NUM-004
- statement: Ogni curva ellittica semistabile su $\mathbb Q$ è modulare; implica l'ultimo teorema di Fermat.
- source: Wiles 1995; Taylor–Wiles.
- notes: Fondamento della teoria delle curve ellittiche.

### CANON-NUM-035 — Teorema di Mazur
- status: E
- requires: algebraic-geometry
- depends: CANON-NUM-034
- statement: Il gruppo di torsione di una curva ellittica su $\mathbb Q$ è isomorfo a $\mathbb Z/N\mathbb Z$ o $\mathbb Z/2\mathbb Z\times\mathbb Z/2N\mathbb Z$ per $N\leq4$.
- source: Mazur 1977.
- notes: Classificazione dei punti di torsione.

### CANON-NUM-036 — Teorema di Serre
- status: E
- requires: galois-representation
- depends: CANON-NUM-035
- statement: Per una curva ellittica non-CM su $\mathbb Q$, la rappresentazione di Galois associata è suriettiva per tutti i primi sufficientemente grandi.
- source: Serre 1972.
- notes: Fondamento della teoria delle rappresentazioni di Galois.

### CANON-NUM-037 — Teorema di Shimura–Taniyama–Weil
- status: E
- requires: algebraic-geometry
- depends: CANON-NUM-034
- statement: Ogni curva ellittica su $\mathbb Q$ è modulare (congettura dimostrata da Wiles–Taylor–Breuil–Conrad–Diamond–Taylor).
- source: Shimura, Taniyama, Weil; dimostrato 2001.
- notes: Fondamento della corrispondenza di Langlands per GL(2).

### CANON-NUM-038 — Teorema di Langlands (corrispondenza)
- status: E
- requires: representation-theory, number-theory
- depends: CANON-NUM-036
- statement: Esiste una corrispondenza tra rappresentazioni automorfe su $GL(n)$ e rappresentazioni di Galois $n$-dimensionali.
- source: Langlands; programma in corso.
- notes: Uno dei più ambiziosi programmi della matematica moderna.

### CANON-NUM-039 — Teorema di Birch–Swinnerton-Dyer
- status: O
- requires: algebraic-geometry, number-theory
- depends: CANON-NUM-035
- statement: Il rango di Mordell–Weil di una curva ellittica è uguale all'ordine di annullamento della sua funzione L in $s=1$.
- source: Birch–Swinnerton-Dyer 1965; congettura aperta.
- notes: Uno dei problemi del millennio.

### CANON-NUM-040 — Teorema di Hasse–Minkowski
- status: E
- requires: quadratic-forms, number-theory
- depends: CANON-NUM-029
- statement: Una forma quadratica su $\mathbb Q$ rappresenta zero sse la rappresenta su tutti i completamenti ($\mathbb R$ e $\mathbb Q_p$).
- source: Hasse 1923; Minkowski.
- notes: Principio locale-globale per forme quadratiche.

### CANON-NUM-041 — Teorema di Minkowski sui reticoli
- status: E
- requires: lattice-theory, real-field
- depends: CANON-NUM-040
- statement: Se $\Lambda\subseteq\mathbb R^n$ è un reticolo con covolume $V$, ogni insieme convesso simmetrico di volume $>2^nV$ contiene un punto non nullo di $\Lambda$.
- source: Minkowski 1889.
- notes: Fondamento della geometria dei numeri.

### CANON-NUM-042 — Teorema di Thue–Siegel–Roth
- status: E
- requires: diophantine, real-field
- depends: CANON-NUM-011
- statement: Per ogni $\epsilon>0$, un numero algebrico irrazionale ha solo un numero finito di approssimazioni razionali con errore $<q^{-2-\epsilon}$.
- source: Thue 1909; Siegel 1921; Roth 1955.
- notes: Migliora il teorema di Liouville; campo di numeri algebrici.

### CANON-NUM-043 — Teorema di Skolem–Mahler–Lech
- status: E
- requires: padic-field, recurrence
- depends: CANON-NUM-028
- statement: L'insieme degli $n$ per cui una successione ricorrente lineare assume un dato valore è un'unione finita di progressioni aritmetiche e un insieme finito.
- source: Skolem 1933; Mahler 1935; Lech 1953.
- notes: Fondamento della teoria delle successioni ricorrenti.

### CANON-NUM-044 — Teorema di van der Waerden
- status: E
- requires: combinatorics, ramsey-theory
- depends: CANON-COM-001
- statement: Per ogni $k,r$ esiste $N$ tale che ogni $r$-colorazione di $\{1,\dots,N\}$ contiene una progressione aritmetica monocromatica di lunghezza $k$.
- source: van der Waerden 1927.
- notes: Fondamento della teoria di Ramsey.

### CANON-NUM-045 — Teorema di Szemerédi
- status: E
- requires: combinatorics, additive-combinatorics
- depends: CANON-NUM-044
- statement: Ogni sottoinsieme di $\mathbb N$ di densità positiva contiene progressioni aritmetiche arbitrariamente lunghe.
- source: Szemerédi 1975.
- notes: Risolve la congettura di Erdős–Turán.
