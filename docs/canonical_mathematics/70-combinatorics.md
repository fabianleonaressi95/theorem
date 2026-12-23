# Canone — combinatoria e teoria dei grafi

### CANON-COM-001 — Principio dei cassetti (pigeonhole)
- status: E
- requires: set-theory, finite-set
- depends: CANON-SET-002
- statement: Se $n+1$ oggetti sono distribuiti in $n$ scatole, almeno una scatola contiene almeno due oggetti.
- source: Dirichlet; principio classico.
- notes: Fondamento di molti argomenti di esistenza.

### CANON-COM-002 — Formula di inclusione-esclusione
- status: E
- requires: set-theory, finite-set
- depends: CANON-SET-001
- statement: $|\bigcup A_i|=\sum|A_i|-\sum|A_i\cap A_j|+\cdots$ alternando.
- source: Classico; Eulero.
- notes: Generalizza a misure e probabilité.

### CANON-COM-003 — Teorema di Hall (matrimonio)
- status: E
- requires: graph, finite-set
- depends: CANON-COM-001
- statement: Un grafo bipartito ha un matching che copre il lato sinistro sse ogni sottoinsieme $S$ del lato sinistro ha $|N(S)|\geq|S|$.
- source: Hall 1935.
- notes: Fondamento della teoria dei matching e dell'ottimizzazione.

### CANON-COM-004 — Teorema di König
- status: E
- requires: graph
- depends: CANON-COM-003
- statement: In un grafo bipartito, la dimensione massima del matching uguale la dimensione minima della copertura dei vertici.
- source: König 1931.
- notes: Principio di dualità per grafi bipartiti.

### CANON-COM-005 — Teorema max-flow min-cut
- status: E
- requires: graph
- depends: CANON-COM-004
- statement: In una rete di flusso, il flusso massimo uguale la capacità minima di un taglio.
- source: Ford–Fulkerson 1956; Edmonds–Karp.
- notes: Fondamento dell'ottimizzazione su reti.

### CANON-COM-006 — Teorema di Menger
- status: E
- requires: graph
- depends: CANON-COM-003
- statement: Il numero massimo di cammini internamente disgiunti tra due vertici uguale il numero minimo di vertici (o archi) la cui rimozione li separa.
- source: Menger 1927.
- notes: Fondamento della teoria della connettività.

### CANON-COM-007 — Formula di Eulero per grafi planari
- status: E
- requires: graph, euclidean-plane
- depends: CANON-GEO-022
- statement: Per un grafo planare connesso: $V-E+F=2$ dove $F$ è il numero di facce.
- source: Eulero; formula classica.
- notes: Fondamento della teoria dei grafi planari.

### CANON-COM-008 — Teorema dei quattro colori
- status: E
- requires: graph, euclidean-plane
- depends: CANON-COM-007
- statement: Ogni mappa (grafo planare) è colorabile con 4 colori.
- source: Appel–Haken 1976; dimostrazione computer-assisted.
- notes: Primo grande teorema dimostrato con computer; verificato formalmente in Coq (Gonthier 2005).

### CANON-COM-009 — Teorema di Brooks
- status: E
- requires: graph
- depends: CANON-COM-007
- statement: Un grafo connesso ha numero cromatico $\leq\Delta$ dove $\Delta$ è il grado massimo, a meno che sia completo o ciclo dispari.
- source: Brooks 1941.
- notes: Limita il numero cromatico in termini del grado.

### CANON-COM-010 — Teorema di Dirac
- status: E
- requires: graph
- depends: CANON-COM-006
- statement: Se ogni vertice di un grafo ha grado $\geq n/2$, il grafo ha un ciclo hamiltoniano.
- source: Dirac 1952.
- notes: Condizione sufficiente per l'hamiltonianità.

### CANON-COM-011 — Teorema di Ramsey
- status: E
- requires: ramsey-theory, finite-set
- depends: CANON-COM-001
- statement: Per ogni $k,r$ esiste $R(k,r)$ tale che ogni grafo con $R(k,r)$ vertici contiene un clique di $k$ o un insieme indipendente di $r$.
- source: Ramsey 1930.
- notes: Fondamento della teoria di Ramsey.

### CANON-COM-012 — Teorema di van der Waerden (combinatoria)
- status: E
- requires: ramsey-theory, combinatorics
- depends: CANON-COM-011
- statement: Per ogni $k,r$ esiste $W(k,r)$ tale che ogni $r$-colorazione di $\{1,\dots,W(k,r)\}$ contiene una progressione aritmetica monocromatica di lunghezza $k$.
- source: van der Waerden 1927.
- notes: Fondamento della teoria di Ramsey aritmetica.

### CANON-COM-013 — Teorema di Szemerédi (combinatoria)
- status: E
- requires: additive-combinatorics
- depends: CANON-COM-012
- statement: Ogni sottoinsieme di $\mathbb N$ di densità superiore positiva contiene progressioni aritmetiche arbitrariamente lunghe.
- source: Szemerédi 1975.
- notes: Risolve la congettura di Erdős–Turán.

### CANON-COM-014 — Teorema di Green–Tao
- status: E
- requires: additive-combinatorics, number-theory
- depends: CANON-COM-013
- statement: I primi contengono progressioni aritmetiche arbitrariamente lunghe.
- source: Green–Tao 2004.
- notes: Estende Szemerédi ai primi.

### CANON-COM-015 — Funzioni generatrici
- status: E
- requires: formal-series, combinatorics
- depends: CANON-ANA-023
- statement: La funzione generatrice $G(x)=\sum a_n x^n$ codifica la successione $a_n$; operazioni su successioni corrispondono a operazioni sulle funzioni generatrici.
- source: Classico; Euler.
- notes: Fondamento della combinatoria analitica.

### CANON-COM-016 — Numeri di Catalan
- status: E
- requires: combinatorics
- depends: CANON-COM-015
- statement: $C_n=\frac{1}{n+1}\binom{2n}{n}$ conta oggetti combinatori (cammini di Dyck, alberi binari, triangolazioni).
- source: Euler; classico.
- notes: Fondamento della combinatoria enumerativa.

### CANON-COM-017 — Teorema di Prüfer
- status: E
- requires: graph
- depends: CANON-COM-015
- statement: Gli alberi etichettati su $n$ vertici sono $n^{n-2}$; la codifica di Prüfer dà una corrispondenza con successioni di lunghezza $n-2$.
- source: Prüfer 1918; Cayley.
- notes: Fondamento della teoria degli alberi.

### CANON-COM-018 — Formula di Cayley per gli alberi
- status: E
- requires: graph
- depends: CANON-COM-017
- statement: Il numero di alberi etichettati su $n$ vertici è $n^{n-2}$.
- source: Cayley 1889.
- notes: Fondamento della teoria degli alberi.

### CANON-COM-019 — Teorema di Kirchhoff (alberi ricoprenti)
- status: E
- requires: graph, matrix-ring
- depends: CANON-COM-018
- statement: Il numero di alberi ricoprenti di un grafo connesso è qualsiasi cofattore della matrice laplaciana.
- source: Kirchhoff 1847.
- notes: Fondamento della teoria spettrale dei grafi.

### CANON-COM-020 — Teorema spettrale dei grafi
- status: E
- requires: graph, matrix-ring
- depends: CANON-LIN-012
- statement: Gli autovalori della matrice di adiacenza e del laplaciano codificano proprietà del grafo (connettività, espansione, cammini).
- source: Teoria spettrale dei grafi; Fiedler.
- notes: Fondamento dell'analisi spettrale dei grafi.

### CANON-COM-021 — Teorema di Mantel
- status: E
- requires: graph
- depends: CANON-COM-008
- statement: Un grafo con $n$ vertici e più di $n^2/4$ archi contiene un triangolo.
- source: Mantel 1907.
- notes: Caso base della teoria di Turán.

### CANON-COM-022 — Teorema di Turán
- status: E
- requires: graph
- depends: CANON-COM-021
- statement: Il numero massimo di archi in un grafo $K_{r+1}$-free è $\left(1-\frac{1}{r}\right)\frac{n^2}{2}$.
- source: Turán 1941.
- notes: Generalizza Mantel; fondamento della teoria di Turán.

### CANON-COM-023 — Teorema di Erdős–Szekeres
- status: E
- requires: combinatorics
- depends: CANON-COM-011
- statement: Ogni sequenza di $(r-1)(s-1)+1$ numeri reali distinti contiene una sottosuccessione crescente di lunghezza $r$ o decrescente di lunghezza $s$.
- source: Erdős–Szekeres 1935.
- notes: Fondamento della teoria di Ramsey.

### CANON-COM-024 — Teorema di Dilworth
- status: E
- requires: poset, combinatorics
- depends: CANON-COM-003
- statement: In un poset finito, la dimensione massima di una catena uguale la dimensione minima di una copertura per antichain.
- source: Dilworth 1950.
- notes: Fondamento della teoria degli ordinamenti.

### CANON-COM-025 — Teorema di Sperner
- status: E
- requires: combinatorics, finite-set
- depends: CANON-COM-002
- statement: La dimensione massima di una famiglia di sottoinsiemi di un insieme di $n$ elementi in cui nessun insieme contiene un altro è $\binom{n}{\lfloor n/2\rfloor}$.
- source: Sperner 1928.
- notes: Fondamento della teoria dei sistemi di insiemi.

### CANON-COM-026 — Teorema di Hall–Paige
- status: E
- requires: group-theory, combinatorics
- depends: CANON-COM-003
- statement: Un gruppo finito ha una decomposizione completa in trasversali di Sylow sse la sua commutatorità e il 2-Sylow soddisfano condizioni esplicite.
- source: Hall–Paige 1955.
- notes: Fondamento della teoria dei gruppi e dei disegni.

### CANON-COM-027 — Teorema di Rado
- status: E
- requires: combinatorics, matroid-theory
- depends: CANON-COM-003
- statement: In un matroide, l'intersezione di una famiglia di insiemi indipendenti massimali ha la stessa cardinalità.
- source: Rado 1942.
- notes: Fondamento della teoria dei matroidi.

### CANON-COM-028 — Teorema di Whitney (matroide)
- status: E
- requires: matroid-theory
- depends: CANON-COM-027
- statement: Le funzioni rango di un matroide soddisfano gli assiomi di rango; ogni funzione rango determina un matroide.
- source: Whitney 1935.
- notes: Fondamento della teoria dei matroidi.
