# Canone — probabilità, statistica e sistemi dinamici

### CANON-PRO-001 — Assiomi di Kolmogorov (schema)
- status: AX
- requires: measure-space, probability-space, sigma-algebra
- depends: CANON-TOP-001
- statement: Uno spazio di probabilità è un triplo $(\Omega,\mathcal F,P)$ con $P$ misura di probabilità su una σ-algebra; gli eventi sono gli insiemi misurabili.
- source: Kolmogorov 1933.
- notes: Schema, non teorema; fondamento di tutta la teoria.

### CANON-PRO-002 — Legge dei grandi numeri (debole)
- status: E
- requires: probability-space
- depends: CANON-PRO-001, CANON-ANA-019
- statement: Per variabili aleatorie i.i.d. con media $\mu$, la media campionaria converge in probabilità a $\mu$.
- source: Bernoulli, Khinchin.
- notes: Fondamento dell'inferenza statistica.

### CANON-PRO-003 — Legge forte dei grandi numeri
- status: E
- requires: probability-space, measure-space
- depends: CANON-PRO-002
- statement: Sotto condizioni di momento, la media campionaria converge quasi ovunque a $\mu$.
- source: Kolmogorov, Etemadi.
- notes: Versione quasi ovunque della LLN.

### CANON-PRO-004 — Teorema del limite centrale (CLT)
- status: E
- requires: probability-space
- depends: CANON-PRO-003
- statement: Per variabili i.i.d. con media e varianza finite, $\sqrt n(\bar X_n-\mu)/\sigma$ converge in distribuzione a $N(0,1)$.
- source: Lindeberg, Lévy.
- notes: Fondamento della statistica asintotica.

### CANON-PRO-005 — Disuguaglianze di Chebyshev, Markov, Chernoff
- status: E
- requires: probability-space
- depends: CANON-PRO-001
- statement: Chebyshev: $P(|X-\mu|\geq k\sigma)\leq 1/k^2$; Markov: $P(X\geq a)\leq E[X]/a$ per $X\geq0$; Chernoff: code esponenziali per somme.
- source: Classico.
- notes: Strumenti di concentrazione.

### CANON-PRO-006 — Lemmi di Borel–Cantelli
- status: E
- requires: probability-space
- depends: CANON-PRO-001
- statement: Se $\sum P(A_n)<\infty$ allora $P(A_n\ \text{i.o.})=0$; se gli eventi sono indipendenti e $\sum P(A_n)=\infty$ allora $P(A_n\ \text{i.o.})=1$.
- source: Borel, Cantelli.
- notes: Fondamento della teoria dei eventi rari.

### CANON-PRO-007 — Teorema di Bayes
- status: E
- requires: probability-space, sigma-algebra
- depends: CANON-PRO-001
- statement: $P(A|B)=\frac{P(B|A)P(A)}{P(B)}$ per $P(B)>0$; forma continua con densità condizionate.
- source: Bayes 1763; formula classica.
- notes: Fondamento dell'inferenza bayesiana.

### CANON-PRO-008 — Speranza condizionata
- status: E
- requires: probability-space, sigma-algebra
- depends: CANON-PRO-007
- statement: $E[X|\mathcal G]$ è l'unica $\mathcal G$-misurabile con $\int_A E[X|\mathcal G]dP=\int_A X\,dP$ per ogni $A\in\mathcal G$.
- source: Doob; Kolmogorov.
- notes: Fondamento della teoria dei processi stocastici.

### CANON-PRO-009 — Teorema di convergenza delle martingale
- status: E
- requires: probability-space, measure-space
- depends: CANON-PRO-008
- statement: Una martingala $L^1$-limitata converge quasi ovunque e in $L^1$ a una variabile aleatoria.
- source: Doob.
- notes: Fondamento della teoria delle martingale.

### CANON-PRO-010 — Teorema di arresto opzionale
- status: E
- requires: probability-space
- depends: CANON-PRO-009
- statement: Per una martingala e un tempo di arresto $\tau$ limitato, $E[M_\tau]=E[M_0]$.
- source: Doob.
- notes: Fondamento dei metodi di martingala.

### CANON-PRO-011 — Teorema di esistenza del moto browniano
- status: E
- requires: probability-space, measure-space
- depends: CANON-PRO-001
- statement: Esiste un processo stocastico $(B_t)_{t\geq0}$ con incrementi gaussiani indipendenti, traiettorie continue e $B_0=0$.
- source: Wiener 1923; Kolmogorov.
- notes: Fondamento della teoria dei processi di diffusione.

### CANON-PRO-012 — Formula di Itô
- status: E
- requires: probability-space, stochastic-calculus
- depends: CANON-PRO-011
- statement: Per una semimartingala $X$, $df(X_t)=f'(X_t)dX_t+\frac12 f''(X_t)d[X]_t$.
- source: Itô 1944.
- notes: Fondamento del calcolo stocastico.

### CANON-PRO-013 — Equazione di Fokker–Planck
- status: E
- requires: probability-space, partial-differential-equations
- depends: CANON-PRO-012
- statement: La densità di probabilità di un processo di diffusione soddisfa un'equazione alle derivate parziali parabolica.
- source: Fokker, Planck.
- notes: Fondamento della fisica statistica.

### CANON-PRO-014 — Teorema di Kipnis–Varadhan
- status: E
- requires: probability-space, ergodic-theory
- depends: CANON-PRO-011
- statement: Per una catena di Markov ergodica, il teorema del limite centrale vale con varianza data dal problema di Poisson.
- source: Kipnis–Varadhan 1986.
- notes: Fondamento della teoria del trasporto.

### CANON-PRO-015 — Teorema di Birkhoff (ergodico)
- status: E
- requires: measure-space, ergodic-theory
- depends: CANON-PRO-008
- statement: Per un sistema dinamico ergodico, le medie temporali convergono quasi ovunque alla media spaziale.
- source: Birkhoff 1931.
- notes: Fondamento della teoria ergodica.

### CANON-PRO-016 — Teorema di Poincaré (ricorrenza)
- status: E
- requires: measure-space, ergodic-theory
- depends: CANON-PRO-015
- statement: In un sistema dinamico che preserva la misura su uno spazio di misura finita, quasi ogni punto ritorna arbitrariamente vicino alla sua posizione iniziale.
- source: Poincaré 1890.
- notes: Fondamento della teoria ergodica.

### CANON-PRO-017 — Teorema di Shannon (canale)
- status: E
- requires: information-theory, probability-space
- depends: CANON-PRO-001
- statement: La capacità di un canale rumoroso è $C=\max_{p(x)} I(X;Y)$ dove $I$ è l'informazione mutua.
- source: Shannon 1948.
- notes: Fondamento della teoria dell'informazione.

### CANON-PRO-018 — Teorema di sorgente-codifica (rate-distortion)
- status: E
- requires: information-theory
- depends: CANON-PRO-017
- statement: Il minimo tasso di compressione per una data distorsione è dato dalla funzione rate-distortion.
- source: Shannon 1959; Berger.
- notes: Fondamento della compressione dati.

### CANON-PRO-019 — Teorema di Cramér–Wold
- status: E
- requires: probability-space
- depends: CANON-PRO-004
- statement: Una variabile aleatoria vettoriale converge in distribuzione sse ogni combinazione lineare scalare converge.
- source: Cramér, Wold.
- notes: Riduce il CLT vettoriale al caso scalare.

### CANON-PRO-020 — Teorema di Rao–Blackwell
- status: E
- requires: probability-space, sigma-algebra
- depends: CANON-PRO-008
- statement: Il stimatore condizionato ha varianza non maggiore di quella originale.
- source: Rao 1945; Blackwell 1947.
- notes: Fondamento della teoria della stima.

### CANON-PRO-021 — Teorema di Cramér–Rao
- status: E
- requires: probability-space, statistics
- depends: CANON-PRO-020
- statement: La varianza di uno stimatore non distorto è almeno l'inverso dell'informazione di Fisher.
- source: Cramér 1946; Rao 1945.
- notes: Limite inferiore per la varianza degli stimatori.

### CANON-PRO-022 — Teorema di Neyman–Pearson
- status: E
- requires: probability-space, statistics
- depends: CANON-PRO-005
- statement: Il test più potente per ipotesi semplici si basa sul rapporto di verosimiglianza.
- source: Neyman–Pearson 1933.
- notes: Fondamento della teoria dei test.

### CANON-PRO-023 — Teorema di de Moivre–Laplace
- status: E
- requires: probability-space
- depends: CANON-PRO-004
- statement: La distribuzione binomiale approssima la gaussiana per $n$ grande.
- source: De Moivre, Laplace.
- notes: Caso speciale del CLT.

### CANON-PRO-024 — Teorema di Lindeberg
- status: E
- requires: probability-space
- depends: CANON-PRO-004
- statement: Il CLT vale sotto la condizione di Lindeberg per variabili non identicamente distribuite.
- source: Lindeberg 1922.
- notes: Generalizza il CLT a campioni non i.i.d.

### CANON-PRO-025 — Teorema di Lévy
- status: E
- requires: probability-space
- depends: CANON-PRO-004
- statement: La convergenza in distribuzione equivale alla convergenza delle funzioni caratteristiche.
- source: Lévy 1925.
- notes: Strumento per dimostrare convergenze in distribuzione.

### CANON-PRO-026 — Teorema di continuità di Vitali–Hahn–Saks
- status: E
- requires: measure-space
- depends: CANON-ANA-019
- statement: Una successione di misure che converge su una classe di insiemi è uniformemente continua.
- source: Vitali, Hahn, Saks.
- notes: Fondamento della teoria della misura.

### CANON-PRO-027 — Teorema di Radon–Nikodym
- status: E
- requires: measure-space
- depends: CANON-ANA-035
- statement: Se $\mu\ll\nu$ sono misure σ-finita, esiste una densità $f=d\mu/d\nu$ con $\mu(A)=\int_A f\,d\nu$.
- source: Radon, Nikodym.
- notes: Fondamento della teoria della misura.

### CANON-PRO-028 — Teorema di Fubini (misure)
- status: E
- requires: measure-space
- depends: CANON-ANA-018
- statement: Per misure σ-fininte, l'integrazione iterata coincide con l'integrazione rispetto alla misura prodotto.
- source: Fubini.
- notes: Fondamento della teoria della misura.

### CANON-PRO-029 — Teorema di disintegrazione
- status: E
- requires: measure-space, standard-borel
- depends: CANON-PRO-027
- statement: Ogni misura su uno spazio standard Borel si decompone in misure condizionate su una σ-algebra.
- source: Rokhlin.
- notes: Fondamento della teoria della misura condizionata.

### CANON-PRO-030 — Teorema di Doob (decomposizione)
- status: E
- requires: probability-space, measure-space
- depends: CANON-PRO-008
- statement: Ogni sovramartingala limitata ammette una decomposizione di Doob–Meyer in martingala e processo prevedibile crescente.
- source: Doob 1961.
- notes: Fondamento della teoria delle martingale continue.
