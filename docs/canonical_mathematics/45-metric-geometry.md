# Canone — geometria metrica e frattali

Voci sul blow-up di strutture metriche puntate, convergenza
geometrica e autosimilarità. Servono da base matematica per POM-001
(`axioms/POM-001.md`): il principio di osservazione multiscala è
costruito *sopra* queste nozioni, non le sostituisce.

### CANON-GEO-037 — Spazio metrico puntato (schema)
- status: AX
- requires: metric-space
- depends: CANON-TOP-001
- statement: Uno spazio metrico puntato $(X,d,p)$ è uno spazio metrico con un punto base $p$; le palle $B(p,r)$ e sfere $S(p,r)$ sono definite dalla metrica.
- source: Definizione standard; Gromov.
- notes: La sfera non esiste senza `d`: il punto da solo non la contiene.

### CANON-GEO-038 — Ingrandimento (rescaling) di uno spazio metrico
- status: E
- requires: metric-space
- depends: CANON-GEO-037
- statement: Per $\lambda>0$, il riscalamento $\lambda X$ ha metrica $d_\lambda(x,y)=d(x,y)/\lambda$; la successione $r_n=r_0\lambda^{-n}$ produce una famiglia di strutture a scala decrescente.
- source: Gromov; teoria dei coni tangenti.
- notes: L'ingrandimento cambia la scala di osservazione, non il punto base.

### CANON-GEO-039 — Cono tangente (tangent cone)
- status: E
- requires: metric-space
- depends: CANON-GEO-038
- statement: Il cono tangente di $(X,d,p)$ è un limite (in senso di Gromov–Hausdorff puntato) delle riscalature $X/r$ per $r\to0$.
- source: Gromov; Kleiner.
- notes: Può non esistere o non essere unico; è una proprietà da dimostrare.

### CANON-GEO-040 — Convergenza di Gromov–Hausdorff
- status: E
- requires: metric-space
- depends: CANON-GEO-037
- statement: Una successione di spazi metrici compatti converge a un limite se esiste una successione di distorsioni che tende a zero; la convergenza puntata generalizza ai punti base.
- source: Gromov 1981; Bridson–Haefliger.
- notes: Fondamento della convergenza geometrica.

### CANON-GEO-041 — Spazi doppi (doubling)
- status: E
- requires: metric-space
- depends: CANON-GEO-037
- statement: Uno spazio metrico è doubling se ogni palla di raggio $2r$ è contenuta in un numero limitato di palle di raggio $r$.
- source: Classico; Heinonen.
- notes: Condizione per l'analisi su spazi metrici.

### CANON-GEO-042 — Misure di Ahlfors regolari
- status: E
- requires: metric-space, measure-space
- depends: CANON-GEO-041
- statement: Una misura $\mu$ su uno spazio metrico è $s$-regolare se $\mu(B(x,r))\asymp r^s$ uniformemente.
- source: Ahlfors; Jonsson.
- notes: Caratterizza la dimensione metrica di frattali.

### CANON-GEO-043 — Dimensione di Hausdorff
- status: E
- requires: metric-space
- depends: CANON-GEO-037
- statement: $\dim_H X=\inf\{s:\mathcal H^s(X)=0\}=\sup\{s:\mathcal H^s(X)=\infty\}$ dove $\mathcal H^s$ è la misura di Hausdorff $s$-dimensionale.
- source: Hausdorff 1918; Carathéodory.
- notes: Invariante per bi-Lipschitz; può essere non intera.

### CANON-GEO-044 — Dimensione box-counting
- status: E
- requires: metric-space
- depends: CANON-GEO-043
- statement: $\dim_B X=\lim_{\varepsilon\to0}\frac{\log N_\varepsilon(X)}{-\log\varepsilon}$ dove $N_\varepsilon$ è il numero minimo di palle di raggio $\varepsilon$ che coprono $X$.
- source: Minkowski, Kolmogorov.
- notes: Più facile da calcolare di $\dim_H$; coincide per molti frattali regolari.

### CANON-GEO-045 — Insieme autosimile
- status: E
- requires: metric-space
- depends: CANON-GEO-043
- statement: Un insieme $K$ è autosimile se è unione di copie di sé ridotte per similitudini $S_i$ con rapporto $r_i<1$.
- source: Hutchinson 1981; classico.
- notes: Base dei frattali self-similar.

### CANON-GEO-046 — Sistema di funzioni iterate (IFS)
- status: E
- requires: metric-space
- depends: CANON-GEO-045
- statement: Un IFS $\{S_1,\dots,S_m\}$ di contrazioni su uno spazio metrico completo ha un unico attrattore compatto $K=\bigcup S_i(K)$.
- source: Hutchinson 1981; Barnsley.
- notes: Fondamento della teoria dei frattali.

### CANON-GEO-047 — Condizione dell'insieme aperto (OSC)
- status: E
- requires: metric-space
- depends: CANON-GEO-046
- statement: Un IFS soddisfa l'OSC se esistono insiemi aperti disgiunti $U_i$ con $S_i(K)\subseteq U_i$; garantisce che le copie non si sovrappongano troppo.
- source: Schief; classico.
- notes: Sotto OSC la dimensione di Hausdorff è la soluzione di $\sum r_i^s=1$.

### CANON-GEO-048 — Formula di Hutchinson–Moran
- status: E
- requires: metric-space
- depends: CANON-GEO-047
- statement: Sotto OSC, $\dim_H K=s$ dove $s$ risolve $\sum_{i=1}^m r_i^s=1$.
- source: Hutchinson 1981; Moran 1946.
- notes: Calcola esplicitamente la dimensione di molti frattali.

### CANON-GEO-049 — Curva di Koch
- status: E
- requires: metric-space, euclidean-plane
- depends: CANON-GEO-046
- statement: La curva di Koch è l'attrattore di un IFS con 4 similitudini di rapporto 1/3; ha $\dim_H=\log4/\log3\approx1.262$ e lunghezza infinita.
- source: Koch 1904.
- notes: Esempio classico di curva non rettificabile.

### CANON-GEO-050 — Triangolo di Sierpiński
- status: E
- requires: metric-space, euclidean-plane
- depends: CANON-GEO-046
- statement: Il triangolo di Sierpiński è l'attrattore di 3 similitudini di rapporto 1/2; ha $\dim_H=\log3/\log2\approx1.585$ e misura di Lebesgue zero.
- source: Sierpiński 1915.
- notes: Esempio di frattale con misura nulla.

### CANON-GEO-051 — Insieme di Cantor
- status: E
- requires: metric-space, real-field
- depends: CANON-GEO-046
- statement: L'insieme di Cantor è l'attrattore di 2 similitudini di rapporto 1/3 su $[0,1]$; ha $\dim_H=\log2/\log3\approx0.631$ e misura di Lebesgue zero.
- source: Cantor 1883.
- notes: Esempio fondamentale di insieme perfetto e non numerabile di misura zero.

### CANON-GEO-052 — Insieme di Mandelbrot: definizione
- status: E
- requires: complex-field, dynamical-systems
- depends: CANON-ANA-023
- statement: L'insieme di Mandelbrot $M$ è l'insieme dei parametri $c\in\mathbb C$ per cui l'orbita di $0$ sotto $z_{n+1}=z_n^2+c$ resta limitata.
- source: Mandelbrot 1978; definizione classica.
- notes: Frattale con dettagli a scale arbitrarie; non è esattamente autosimile ovunque.

### CANON-GEO-053 — Insiemi di Julia e Fatou
- status: E
- requires: complex-field, dynamical-systems
- depends: CANON-GEO-052
- statement: Per un polinomio complesso $f$, l'insieme di Julia $J(f)$ è l'insieme dei punti di instabilità; l'insieme di Fatou $F(f)$ è il complemento, dove l'iterazione è stabile.
- source: Julia 1918; Fatou 1919.
- notes: Per $f_c(z)=z^2+c$, $J(f_c)=\partial M_c$ dove definito.

### CANON-GEO-054 — Autosimilarità locale di Misiurewicz
- status: E
- requires: complex-field, dynamical-systems
- depends: CANON-GEO-052
- statement: In certi punti del bordo dell'insieme di Mandelbrot (punti di Misiurewicz), l'insieme è localmente autosimile: esiste una successione di riscalamenti che converge a un limite non banale.
- source: Misiurewicz; Buff–Chéritat.
- notes: Non tutti i punti sono autosimili; l'autosimilarità è una proprietà locale da verificare.

### CANON-GEO-055 — Congettura MLC (local connectivity)
- status: O
- requires: complex-field, dynamical-systems
- depends: CANON-GEO-052
- statement: L'insieme di Mandelbrot è localmente connesso in ogni punto del suo bordo.
- source: Congettura aperta; parzialmente dimostrata per casi speciali.
- notes: Equivalente a densità di iperbolicità in molti contesti; non dimostrata in generale.

### CANON-GEO-056 — Spazio di Gromov–Hausdorff
- status: E
- requires: metric-space
- depends: CANON-GEO-040
- statement: Lo spazio dei compatti metrici modulo isometria è completo e separabile nella metrica di Gromov–Hausdorff.
- source: Gromov; Edwards.
- notes: Fondamento della convergenza di strutture metriche.

### CANON-GEO-057 — Teorema di Preiss–Tišer
- status: E
- requires: geometric-measure-theory
- depends: CANON-GEO-043
- statement: Per una misura di Hausdorff $s$-dimensionale intera, quasi ovunque esiste un piano tangente approssimato.
- source: Preiss 1987; generalizza Rademacher.
- notes: Fondamento della teoria geometrica della misura.

### CANON-GEO-058 — Teorema di Marstrand–Mattila
- status: E
- requires: geometric-measure-theory
- depends: CANON-GEO-043
- statement: Per un insieme Borel $E\subseteq\mathbb R^n$ con $\dim_H E>s$, la proiezione ortogonale su un iperpiano $(n-1)$-dimensionale ha misura di Lebesgue positiva per quasi ogni direzione.
- source: Marstrand 1954; Mattila.
- notes: Fondamento della teoria delle proiezioni.

### CANON-GEO-059 — Teorema di Besicovitch
- status: E
- requires: geometric-measure-theory
- depends: CANON-GEO-043
- statement: Un insieme piano con misura di Hausdorff 1-dimensionale finita e positiva è, a meno di un insieme di misura zero, unione di curve rettificabili e insiemi puramente non rettificabili.
- source: Besicovitch 1928.
- notes: Fondamento della teoria della misura geometrica.

### CANON-GEO-060 — Curvatura di Minkowski (box dimension)
- status: E
- requires: metric-space
- depends: CANON-GEO-044
- statement: La curvatura di Minkowski di un bordo frattale è legata alla differenza tra dimensione box e dimensione topologica.
- source: Minkowski; Lapidus–Frangu.
- notes: Strumento per analizzare bordi frattali.
