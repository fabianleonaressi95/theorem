# Canone — algebra lineare

### CANON-LIN-001 — Spazio vettoriale e base (schema)
- status: AX
- requires: field, set-theory
- depends: CANON-ALG-001
- statement: Uno spazio vettoriale su un campo $F$ è un gruppo abeliano con azione di $F$ distributiva; una base è un insieme massimale di vettori linearmente indipendenti.
- source: Definizione standard.
- notes: L'esistenza della base in dimensione infinita usa AC.

### CANON-LIN-002 — Teorema di rango-nullo
- status: E
- requires: field, matrix-ring
- depends: CANON-LIN-001
- statement: Per un operatore lineare $T:V\to W$ su spazi di dimensione finita, $\dim V=\dim\ker T+\dim\operatorname{im}T$.
- source: Teorema classico.
- notes: Vale anche per $\dim$ infinite con cardinali se si usa AC.

### CANON-LIN-003 — Teorema di Cayley–Hamilton
- status: E
- requires: field, matrix-ring
- depends: CANON-LIN-001
- statement: Ogni matrice quadrata $A$ su un campo soddisfa il proprio polinomio caratteristico: $p_A(A)=0$.
- source: Cayley 1858; Hamilton 1853.
- notes: Vale su anelli commutativi per matrici a coefficienti nell'anello.

### CANON-LIN-004 — Teorema spettrale per operatori autaggiunti
- status: E
- requires: inner-product-space, real-field
- depends: CANON-LIN-001
- statement: Un operatore autaggiunto su uno spazio euclideo di dimensione finita è diagonalizzabile in una base ortonormale con autovalori reali.
- source: Spettrale classico.
- notes: Versione hermitiana su $\mathbb C^n$: autovalori reali, autovettori ortonormali.

### CANON-LIN-005 — Forma normale di Jordan
- status: E
- requires: field, algebraic-closure
- depends: CANON-LIN-001
- statement: Ogni matrice su un campo algebricamente chiuso è simile a una matrice di Jordan (blocchi con autovalore sulla diagonale e 1 sulla sovradiagonale).
- source: Jordan.
- notes: La forma di Jordan esiste solo se il campo contiene gli autovalori.

### CANON-LIN-006 — Decomposizione ai valori singolari (SVD)
- status: E
- requires: inner-product-space, real-field
- depends: CANON-LIN-004
- statement: Ogni matrice reale $A$ si scrive $A=U\Sigma V^{T}$ con $U,V$ ortogonali e $\Sigma$ diagonale con valori singolari $\geq0$.
- source: Teorema classico; Golub–Kahan.
- notes: Fondamento dell'algebra lineare numerica.

### CANON-LIN-007 — Gram–Schmidt
- status: E
- requires: inner-product-space
- depends: CANON-LIN-001
- statement: Ogni insieme di vettori linearmente indipendenti può essere ortonormalizzato con il procedimento di Gram–Schmidt.
- source: Classico.
- notes: In dimensione finita è un algoritmo esatto; in numerica richiede stabilizzazione (MGS/Householder).

### CANON-LIN-008 — Determinante: proprietà e volume
- status: E
- requires: field, matrix-ring
- depends: CANON-LIN-001
- statement: Il determinante è l'unica forma $n$-lineare alternante normalizzata; $|\det A|$ è il fattore di volume di $A$; $A$ è invertibile sse $\det A\neq0$.
- source: Classico.
- notes: Geometria delle aree/volumi.

### CANON-LIN-009 — Disuguaglianza di Cauchy–Schwarz
- status: E
- requires: inner-product-space
- depends: CANON-LIN-001
- statement: $|\langle x,y\rangle|\leq\|x\|\,\|y\|$ con uguaglianza sse $x,y$ linearmente dipendenti.
- source: Classico.
- notes: Base della disuguaglianza triangolare.

### CANON-LIN-010 — Polinomio minimo e diagonalizzabilità
- status: E
- requires: field, matrix-ring
- depends: CANON-LIN-003
- statement: Un operatore è diagonalizzabile sse il suo polinomio minimo ha radici semplici; in generale la dimensione di ciascun autospazio è al più la molteplicità algebrica.
- source: Classico.
- notes: Criterio pratico per la diagonalizzazione.

### CANON-LIN-011 — Disuguaglianza di Gershgorin
- status: E
- requires: complex-field, matrix-ring
- depends: CANON-LIN-005
- statement: Ogni autovalore di una matrice $A$ sta nell'unione dei dischi di Gershgorin centrati sugli elementi diagonali con raggi la somma dei moduli dei fuori-diagonali.
- source: Gershgorin 1931.
- notes: Utile per la localizzazione spettrale.

### CANON-LIN-012 — Teorema di Perron–Frobenius
- status: E
- requires: matrix-ring, real-field
- depends: CANON-LIN-004
- statement: Una matrice quadrata con entrate non negative e irriducibile ha un autovalore reale positivo semplice (autovalore di Perron) con autovettore strettamente positivo.
- source: Perron 1907; Frobenius 1912.
- notes: Base della teoria delle catene di Markov e dell'economia matematica.

### CANON-LIN-013 — Teorema spettrale per operatori compatti
- status: E
- requires: hilbert-space
- depends: CANON-LIN-004
- statement: Un operatore compatto autoaggiunto su uno spazio di Hilbert ha spettro formato da autovalori reali che tendono a 0, con autovettori che formano una base hilbertiana del suo chiuso.
- source: Teoria spettrale classica.
- notes: Fondamento dell'analisi armonica e della meccanica quantistica.

### CANON-LIN-014 — Teorema di Riesz–Fischer
- status: E
- requires: hilbert-space
- depends: CANON-LIN-013
- statement: Uno spazio di Hilbert è isometrico a $\ell^2$; ogni successione ortonormale completa è una base hilbertiana.
- source: Riesz, Fischer.
- notes: Caratterizzazione degli spazi di Hilbert separabili.

### CANON-LIN-015 — Dualità e spazi duali
- status: E
- requires: field, vector-space
- depends: CANON-LIN-001
- statement: Per uno spazio vettoriale $V$ di dimensione finita, $V^*\cong V$ non canonicamente; per spazi di Banach, il biduale $V^{**}$ contiene $V$ isometricamente.
- source: Classico.
- notes: In dimensione infinita la dualità non è simmetrica.

### CANON-LIN-016 — Tensori e prodotti tensoriali
- status: E
- requires: field, vector-space
- depends: CANON-LIN-001
- statement: Il prodotto tensoriale $V\otimes_F W$ è il funtore bilineare universale; le mappe bilineari $V\times W\to U$ corrispondono alle mappe lineari $V\otimes W\to U$.
- source: Classico.
- notes: Base di geometria differenziale, meccanica quantistica e teoria delle rappresentazioni.

### CANON-LIN-017 — Teorema di decomposizione primaria
- status: E
- requires: field, matrix-ring
- depends: CANON-LIN-005
- statement: Ogni operatore su uno spazio di dimensione finita si decompone in somma diretta di componenti generalizzate per autovalore; su campo alg. chiuso coincide con la forma di Jordan.
- source: Algebra lineare classica.
- notes: Utile per l'analisi spettrale e la teoria dei sistemi.

### CANON-LIN-018 — Valutazione di matrici e polinomi di matrici
- status: E
- requires: field, matrix-ring
- depends: CANON-LIN-003
- statement: Se $p$ è il polinomio minimo di $A$, ogni polinomio $q(A)$ dipende solo da $q\bmod p$; gli autovalori di $q(A)$ sono $q(\lambda_i)$.
- source: Classico.
- notes: Permette di calcolare funzioni di matrici (esponenziale, logaritmo).
