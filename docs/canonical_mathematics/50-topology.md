# Canone — topologia e topologia algebrica

### CANON-TOP-001 — Spazio topologico (schema)
- status: AX
- requires: set-theory
- depends: CANON-SET-001
- statement: Una topologia su un insieme $X$ è una famiglia $\tau$ di sottoinsiemi (aperti) contenente $\varnothing$, $X$, chiusa per unioni arbitrarie e intersezioni finite.
- source: Definizione standard.
- notes: Schema, non teorema.

### CANON-TOP-002 — Separazione di Hausdorff
- status: E
- requires: topology
- depends: CANON-TOP-001
- statement: Uno spazio topologico è di Hausdorff se due punti distinti hanno intorni disgiunti; equivalenti: limiti unici, diagonale chiusa in $X\times X$.
- source: Hausdorff.
- notes: Condizione necessaria per molti teoremi (metrizzabilità, compattezza di successioni).

### CANON-TOP-003 — Compattezza: definizioni equivalenti
- status: E
- requires: topology
- depends: CANON-TOP-001
- statement: Per uno spazio topologico, compattezza equivale a: ogni ricoprimento aperto ha un sottoricoprimento finito; ogni famiglia di chiusi con proprietà di intersezione finita ha intersezione non vuota; ogni net ha un punto di accumulazione.
- source: Alexandroff, Urysohn.
- notes: In spazi metrici coincide con "chiuso e limitato" solo in dimensione finita.

### CANON-TOP-004 — Teorema di Tychonoff
- status: E
- requires: topology, choice-axiom
- depends: CANON-TOP-003, CANON-SET-006
- statement: Un prodotto arbitrario di spazi compatti è compatto (nella topologia prodotto).
- source: Tychonoff 1935.
- notes: Equivalente all'assioma della scelta in ZF.

### CANON-TOP-005 — Teorema di Heine–Cantor
- status: E
- requires: metric-space, compact-space
- depends: CANON-TOP-003
- statement: Una funzione continua da un compatto a uno spazio metrico è uniformemente continua.
- source: Heine, Cantor.
- notes: Fondamento dell'analisi su compatti.

### CANON-TOP-006 — Connessione e connessione per archi
- status: E
- requires: topology
- depends: CANON-TOP-001
- statement: Uno spazio è connesso se non è unione disgiunta di due aperti non vuoti; è connesso per archi se ogni due punti sono uniti da un cammino continuo.
- source: Classico.
- notes: La connessione per archi implica la connessione, non viceversa.

### CANON-TOP-007 — Teorema di propagazione della connessione
- status: E
- requires: topology
- depends: CANON-TOP-006
- statement: Se uno spazio è unione di insiemi connessi che si intersecano a due a due, è connesso; se è unione di insiemi connessi per archi che si intersecano a due a due, è connesso per archi.
- source: Classico.
- notes: Utile per costruire spazi connessi.

### CANON-TOP-008 — Teorema di Jordan
- status: E
- requires: topology, euclidean-plane
- depends: CANON-TOP-006
- statement: Una curva di Jordan (immagine continua di $S^1$ in $\mathbb R^2$) divide il piano in esattamente due componenti connesse: interno ed esterno.
- source: Jordan 1887; dimostrazione di Veblen.
- notes: Fondamento della topologia del piano.

### CANON-TOP-009 — Invarianza del dominio di Brouwer
- status: E
- requires: topology, euclidean-space
- depends: CANON-TOP-002
- statement: Se $U\subseteq\mathbb R^n$ è aperto e $f:U\to\mathbb R^n$ è continua e iniettiva, allora $f(U)$ è aperto.
- source: Brouwer 1912.
- notes: Fondamento della topologia delle varietà.

### CANON-TOP-010 — Teorema di punto fisso di Brouwer
- status: E
- requires: topology, compact-space
- depends: CANON-TOP-009
- statement: Ogni applicazione continua di un disco chiuso in sé ha un punto fisso.
- source: Brouwer 1910.
- notes: Generalizza a bolle chiuse in $\mathbb R^n$.

### CANON-TOP-011 — Teorema di Borsuk–Ulam
- status: E
- requires: topology, euclidean-space
- depends: CANON-TOP-010
- statement: Per ogni funzione continua $f:S^n\to\mathbb R^n$ esistono due punti antipodali con lo stesso valore.
- source: Borsuk 1933; Ulam.
- notes: Fondamento della topologia algebrica e della teoria dei giochi.

### CANON-TOP-012 — Teorema del riccio (hairy ball)
- status: E
- requires: topology, euclidean-space
- depends: CANON-TOP-011
- statement: Non esiste un campo di vettori tangenti continuo e ovunque non nullo sulla sfera $S^2$.
- source: Conseguenza di Borsuk–Ulam.
- notes: Generalizza a $S^{2n}$; fallisce su $S^1$ e $S^{2n+1}$.

### CANON-TOP-013 — Gruppo fondamentale e rivestimenti
- status: E
- requires: topology
- depends: CANON-TOP-006
- statement: Il gruppo fondamentale $\pi_1(X,x)$ classifica i rivestimenti connessi di $X$; un rivestimento è universale se $\pi_1=0$.
- source: Poincaré; teoria dei rivestimenti.
- notes: Fondamento della topologia algebrica.

### CANON-TOP-014 — Teorema di sollevamento
- status: E
- requires: topology
- depends: CANON-TOP-013
- statement: Un'applicazione continua $f:Y\to X$ si solleva al rivestimento $\tilde X$ se e solo se $f_*\pi_1(Y)\subseteq p_*\pi_1(\tilde X)$.
- source: Teoria dei rivestimenti.
- notes: Fondamento della classificazione delle mappe.

### CANON-TOP-015 — Teorema di van Kampen
- status: E
- requires: topology
- depends: CANON-TOP-013
- statement: Se $X=U\cup V$ con $U,V$ aperti connessi e $U\cap V$ connesso, $\pi_1(X)$ è il prodotto libero amalgamato di $\pi_1(U)$ e $\pi_1(V)$ su $\pi_1(U\cap V)$.
- source: van Kampen 1933.
- notes: Strumento per calcolare gruppi fondamentali.

### CANON-TOP-016 — Omologia singolare: assiomi di Eilenberg–Steenrod
- status: E
- requires: topology, cell-complex
- depends: CANON-TOP-001
- statement: L'omologia singolare è l'unica teoria omologica su spazi topologici che soddisfa i assiomi di Eilenberg–Steenrod (funttorialità, omotopia, esattezza, additività).
- source: Eilenberg–Steenrod 1952.
- notes: Fondamento della topologia algebrica.

### CANON-TOP-017 — Sequenza esatta lunga di omologia
- status: E
- requires: topology, cell-complex
- depends: CANON-TOP-016
- statement: Per una coppia $(X,A)$ c'è una sequenza esatta lunga $\cdots\to H_n(A)\to H_n(X)\to H_n(X,A)\to H_{n-1}(A)\to\cdots$.
- source: Eilenberg–Steenrod.
- notes: Strumento per calcolare omologia relativa.

### CANON-TOP-018 — Teorema di Brouwer di non retrazione
- status: E
- requires: topology, euclidean-space
- depends: CANON-TOP-010
- statement: Non esiste una retraction continua della sfera $S^n$ sul suo emisfero o sull'equatore; equivalentemente, $S^n$ non è un retratto di $D^{n+1}$.
- source: Brouwer.
- notes: Fondamento della teoria del grado.

### CANON-TOP-019 — Teorema di classificazione delle superfici
- status: E
- requires: topology, cell-complex
- depends: CANON-TOP-016
- statement: Ogni superficie compatta connessa è omeomorfa a una sfera con $g$ maniglie (genere $g$) o a una sfera con $n$ croci (genere non orientabile).
- source: Classificazione classica; Poincaré.
- notes: Fondamento della topologia delle superfici.

### CANON-TOP-020 — Teorema di uniformizzazione
- status: E
- requires: riemannian-manifold, complex-field
- depends: CANON-ANA-053
- statement: Ogni superficie di Riemann semplicemente connessa è conforme alla sfera, al piano o al disco di Poincaré.
- source: Poincaré, Koebe, uniformizzazione.
- notes: Fondamento della geometria conforme.

### CANON-TOP-021 — Teorema di Poincaré (congettura, dimostrata)
- status: E
- requires: riemannian-manifold
- depends: CANON-TOP-016, CANON-TOP-019
- statement: Ogni 3-varietà compatta semplicemente connessa è omeomorfa a $S^3$.
- source: Perelman 2003; dimostrata tramite il flusso di Ricci.
- notes: Risolta positivamente; una delle congetture più famose.

### CANON-TOP-022 — Teorema di classificazione delle varietà 1-dimensionali
- status: E
- requires: topology, smooth-manifold
- depends: CANON-TOP-019
- statement: Ogni 1-varietà compatta connessa è omeomorfa a $S^1$.
- source: Classico.
- notes: Caso base della classificazione delle varietà.

### CANON-TOP-023 — Teorema di Urysohn
- status: E
- requires: topology, normal-space
- depends: CANON-TOP-002
- statement: In uno spazio normale, due chiusi disgiunti sono separati da una funzione continua a valori in $[0,1]$.
- source: Urysohn 1935.
- notes: Fondamento della teoria degli spazi normali.

### CANON-TOP-024 — Teorema di Tietze
- status: E
- requires: topology, normal-space
- depends: CANON-TOP-023
- statement: In uno spazio normale, ogni funzione continua definita su un chiuso si estende a tutto lo spazio.
- source: Tietze 1915.
- notes: Fondamento dell'estensione di funzioni continue.

### CANON-TOP-025 — Teorema di Stone–Čech
- status: E
- requires: topology, compact-space
- depends: CANON-TOP-003
- statement: Ogni spazio di Tychonoff ha una compattificazione di Stone–Čech $\beta X$ universale per mappe in compatti di Hausdorff.
- source: Stone, Čech.
- notes: Fondamento della topologia generale.

### CANON-TOP-026 — Teorema di Alexandroff (compattificazione)
- status: E
- requires: topology
- depends: CANON-TOP-025
- statement: La compattificazione di uno spazio localmente compatto di Hausdorff aggiungendo un punto è compatta e di Hausdorff.
- source: Alexandroff.
- notes: Esempio: $S^n$ è la compattificazione di $\mathbb R^n$.

### CANON-TOP-027 — Teorema di Banach–Alaoglu
- status: E
- requires: banach-space, topology
- depends: CANON-TOP-003
- statement: La palla unitaria chiusa del duale di uno spazio di Banach è compatta nella topologia debole-*.
- source: Banach, Alaoglu.
- notes: Fondamento dell'analisi funzionale.

### CANON-TOP-028 — Teorema di Eberlein–Šmulian
- status: E
- requires: banach-space
- depends: CANON-TOP-027
- statement: In uno spazio di Banach, un sottoinsieme è debolmente compatto sse è debolmente sequenzialmente compatto.
- source: Eberlein, Šmulian.
- notes: Caratterizza la compattezza debole.

### CANON-TOP-029 — Teorema di Arzelà–Ascoli (versione topologica)
- status: E
- requires: topology, compact-space
- depends: CANON-ANA-026
- statement: Una famiglia equicontinua di funzioni da uno spazio di Baire a uno spazio metrico compatto è relativamente compatta in topologia compatta-aperta.
- source: Arzelà, Ascoli.
- notes: Fondamento della teoria delle funzioni continue.

### CANON-TOP-030 — Teorema di Baire per spazi localmente compatti
- status: E
- requires: topology, compact-space
- depends: CANON-ANA-029
- statement: In uno spazio localmente compatto di Hausdorff, l'intersezione di una successione di aperti densi è densa.
- source: Baire; Osgood.
- notes: Fondamento della topologia e dell'analisi.

### CANON-TOP-031 — Teorema di Tychonoff per spazi completamente regolari
- status: E
- requires: topology
- depends: CANON-TOP-004
- statement: Un prodotto di spazi completamente regolari è completamente regolare; un prodotto di spazi normali è normale se tutti tranne al più uno sono compatti.
- source: Tychonoff; Dowker.
- notes: Proprietà di separazione preservate dai prodotti.

### CANON-TOP-032 — Teorema di Urysohn (metrizzazione)
- status: E
- requires: topology, second-countable
- depends: CANON-TOP-023
- statement: Uno spazio topologico di Hausdorff, normale e a base numerabile è metrizzabile.
- source: Urysohn 1935.
- notes: Fondamento della teoria della metrizzazione.

### CANON-TOP-033 — Teorema di Nagata–Smirnov
- status: E
- requires: topology
- depends: CANON-TOP-032
- statement: Uno spazio è metrizzabile sse è regolare e ha una base $\sigma$-localmente finita.
- source: Nagata 1950; Smirnov 1951.
- notes: Caratterizzazione completa della metrizzabilità.

### CANON-TOP-034 — Teorema di Tietze–Urysohn (estensione)
- status: E
- requires: topology, normal-space
- depends: CANON-TOP-024
- statement: In uno spazio normale, ogni funzione continua limitata definita su un chiuso si estende a tutto lo spazio con la stessa norma.
- source: Tietze, Urysohn.
- notes: Fondamento dell'estensione di funzioni continue.

### CANON-TOP-035 — Teorema di invarianza della dimensione
- status: E
- requires: topology, euclidean-space
- depends: CANON-TOP-009
- statement: $\mathbb R^m$ e $\mathbb R^n$ non sono omeomorfi se $m\neq n$.
- source: Brouwer 1911; invarianza della dimensione.
- notes: Fondamento della teoria della dimensione.

### CANON-TOP-036 — Teorema di invarianza della frontiera
- status: E
- requires: topology, euclidean-space
- depends: CANON-TOP-035
- statement: Se $U\subseteq\mathbb R^n$ è aperto e limitato con frontiera non vuota, $\partial U$ non è omeomorfo a un sottoinsieme di $\mathbb R^{n-1}$.
- source: Brouwer.
- notes: Fondamento della topologia delle varietà con bordo.
