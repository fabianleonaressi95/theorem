# Canone — analisi reale e complessa

### CANON-ANA-001 — Completezza di Dedekind dei reali
- status: E
- requires: real-field, ordered-field
- depends: CANON-ARI-001
- statement: I reali sono l'unico (a meno di isomorfismo) campo ordinato completo: ogni insieme limitato superiormente ha estremo superiore.
- source: Dedekind 1872; Cantor, assioma di completezza.
- notes: Fondamento dell'analisi; equivalenti: completezza di Cauchy, compattezza di Heine–Borel, teorema di Bolzano–Weierstrass.

### CANON-ANA-002 — Teorema di Bolzano–Weierstrass
- status: E
- requires: real-field, metric-space
- depends: CANON-ANA-001
- statement: Ogni successione limitata in $\mathbb R$ ha una sottosuccessione convergente; ogni insieme chiuso e limitato è compatto.
- source: Bolzano 1817; Weierstrass.
- notes: Caratterizzazione della compattezza in $\mathbb R^n$.

### CANON-ANA-003 — Teorema di Heine–Borel
- status: E
- requires: real-field, metric-space
- depends: CANON-ANA-001
- statement: In $\mathbb R^n$ un insieme è compatto sse è chiuso e limitato.
- source: Heine, Borel.
- notes: Fallisce in spazi a dimensione infinita.

### CANON-ANA-004 — Teorema dei valori intermedi (IVT)
- status: E
- requires: real-field
- depends: CANON-ANA-001
- statement: Se $f$ è continua su $[a,b]$ e $f(a)f(b)<0$, esiste $c\in(a,b)$ con $f(c)=0$.
- source: Bolzano 1817; Cauchy.
- notes: Fondamento dell'esistenza delle radici.

### CANON-ANA-005 — Teorema di Weierstrass (estremo)
- status: E
- requires: real-field, compact-space
- depends: CANON-ANA-003
- statement: Ogni funzione continua su un compatto assume massimo e minimo.
- source: Weierstrass.
- notes: Generalizza a spazi compatti.

### CANON-ANA-006 — Teorema del valore medio (Lagrange)
- status: E
- requires: real-field
- depends: CANON-ANA-004
- statement: Se $f$ è continua su $[a,b]$ e derivabile su $(a,b)$, esiste $c\in(a,b)$ con $f'(c)=\frac{f(b)-f(a)}{b-a}$.
- source: Lagrange; Cauchy.
- notes: Base della formula di Taylor.

### CANON-ANA-007 — Formula di Taylor con resto
- status: E
- requires: real-field
- depends: CANON-ANA-006
- statement: Se $f$ è $n+1$ volte derivabile, $f(x)=\sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x-a)^k+R_{n+1}(x)$ con $R$ di Lagrange o Peano.
- source: Taylor 1715; Lagrange.
- notes: Fondamento dell'approssimazione locale.

### CANON-ANA-008 — Teorema di Rolle e conseguenze
- status: E
- requires: real-field
- depends: CANON-ANA-006
- statement: Se $f$ è continua su $[a,b]$, derivabile su $(a,b)$ e $f(a)=f(b)$, esiste $c$ con $f'(c)=0$.
- source: Rolle 1691; teorema classico.
- notes: Base del teorema del valore medio.

### CANON-ANA-009 — Teorema di L'Hôpital
- status: E
- requires: real-field
- depends: CANON-ANA-006
- statement: Per forme indeterminate $0/0$ o $\infty/\infty$, se $f',g'$ esistono e $g'\neq0$, $\lim f/g=\lim f'/g'$ quando il secondo limite esiste.
- source: L'Hôpital 1696; attribuito a Bernoulli.
- notes: Condizioni da verificare caso per caso.

### CANON-ANA-010 — Teorema della funzione inversa
- status: E
- requires: real-field
- depends: CANON-ANA-006
- statement: Se $f$ è derivabile con $f'(a)\neq0$ e $f'$ continua in un intorno, esiste un'intorno di $a$ in cui $f$ è una biiezione con inversa derivabile.
- source: Cauchy; teorema classico.
- notes: Versione banacica in spazi di Banach.

### CANON-ANA-011 — Teorema delle funzioni implicite
- status: E
- requires: real-field
- depends: CANON-ANA-010
- statement: Se $F(x,y)=0$ con $F$ di classe $C^1$ e $\partial F/\partial y\neq0$, esiste localmente una funzione implicita $y=g(x)$ di classe $C^1$.
- source: Cauchy; teorema classico.
- notes: Fondamento della geometria differenziale.

### CANON-ANA-012 — Teorema di esistenza e unicità di Picard–Lindelöf
- status: E
- requires: real-field, metric-space
- depends: CANON-ANA-010
- statement: Per un'equazione differenziale ordinaria $y'=f(t,y)$ con $f$ lipschitziana in $y$, esiste un'unica soluzione locale.
- source: Picard 1890; Lindelöf.
- notes: Base della teoria delle equazioni differenziali.

### CANON-ANA-013 — Teorema di Peano (esistenza)
- status: E
- requires: real-field, metric-space
- depends: CANON-ANA-001
- statement: Se $f(t,y)$ è continua in un rettangolo, esiste almeno una soluzione locale dell'equazione $y'=f(t,y)$ (non necessariamente unica).
- source: Peano 1886.
- notes: L'unicità richiede la condizione di Lipschitz.

### CANON-ANA-014 — Disuguaglianza di Gronwall
- status: E
- requires: real-field
- depends: CANON-ANA-012
- statement: Se $u'(t)\leq a(t)u(t)+b(t)$ con $u(0)\leq u_0$, allora $u(t)\leq u_0 e^{\int_0^t a}+\int_0^t b(s)e^{\int_s^t a}\,ds$.
- source: Gronwall; lemma classico.
- notes: Stime di stabilità per equazioni differenziali.

### CANON-ANA-015 — Teorema fondamentale del calcolo (I)
- status: E
- requires: real-field
- depends: CANON-ANA-006
- statement: Se $F'=f$ è continua, $\int_a^b f(x)\,dx=F(b)-F(a)$.
- source: Newton, Leibniz.
- notes: Collega derivazione e integrazione.

### CANON-ANA-016 — Teorema fondamentale del calcolo (II)
- status: E
- requires: real-field, measure-space
- depends: CANON-ANA-015
- statement: Se $f$ è continua, $F(x)=\int_a^x f(t)\,dt$ è derivabile con $F'=f$.
- source: Classico.
- notes: Generalizza a funzioni assolutamente continue.

### CANON-ANA-017 — Formula di integrazione per parti
- status: E
- requires: real-field
- depends: CANON-ANA-015
- statement: $\int_a^b u\,dv=uv\big|_a^b-\int_a^b v\,du$ per funzioni di classe $C^1$.
- source: Classico.
- notes: Estensione a spazi di Sobolev.

### CANON-ANA-018 — Teorema di Fubini–Tonelli
- status: E
- requires: measure-space, real-field
- depends: CANON-ANA-016
- statement: Per funzioni misurabili $f(x,y)$, $\int\!\int f\,dx\,dy=\int\!\left(\int f\,dx\right)dy$ se $f$ è integrabile o se $f\geq0$ (Tonelli).
- source: Fubini 1907; Tonelli 1909.
- notes: Cambia l'ordine di integrazione; condizioni di integrabilità.

### CANON-ANA-019 — Teorema di convergenza dominata
- status: E
- requires: measure-space
- depends: CANON-ANA-018
- statement: Se $f_n\to f$ q.o. e $|f_n|\leq g$ con $g$ integrabile, allora $\int f_n\to\int f$.
- source: Lebesgue.
- notes: Fondamento dell'analisi funzionale.

### CANON-ANA-020 — Teorema di convergenza monotona
- status: E
- requires: measure-space
- depends: CANON-ANA-018
- statement: Se $f_n\uparrow f$ q.o. e $f_1$ è integrabile, $\int f_n\uparrow\int f$ (anche se il limite è $+\infty$).
- source: Lebesgue.
- notes: Lemma di Fatou è la versione debole.

### CANON-ANA-021 — Lemma di Fatou
- status: E
- requires: measure-space
- depends: CANON-ANA-019
- statement: $\int\liminf f_n\leq\liminf\int f_n$ per $f_n\geq0$.
- source: Fatou.
- notes: Utile per limiti inferiori.

### CANON-ANA-022 — Criterio di Cauchy per successioni
- status: E
- requires: metric-space
- depends: CANON-ANA-001
- statement: Una successione in uno spazio metrico converge sse è di Cauchy; in $\mathbb R$ converge sse è limitata e di Cauchy.
- source: Cauchy.
- notes: Fondamento della completezza.

### CANON-ANA-023 — Serie: criteri di convergenza
- status: E
- requires: real-field
- depends: CANON-ANA-022
- statement: Criterio del confronto, rapporto, radice, integrale, Leibniz per serie alternate, assoluta convergenza implica convergenza.
- source: Cauchy; classico.
- notes: Test pratici per la convergenza di serie.

### CANON-ANA-024 — Serie di potenze e raggio di convergenza
- status: E
- requires: real-field, complex-field
- depends: CANON-ANA-023
- statement: Una serie $\sum a_n(z-z_0)^n$ converge in un disco $|z-z_0|<R$ con $R=1/\limsup|a_n|^{1/n}$ (formula di Cauchy–Hadamard); dentro il disco è olomorfa.
- source: Cauchy–Hadamard.
- notes: Fondamento dell'analisi complessa.

### CANON-ANA-025 — Convergenza uniforme e teorema di Weierstrass M
- status: E
- requires: metric-space, real-field
- depends: CANON-ANA-023
- statement: Se $|f_n(x)|\leq M_n$ con $\sum M_n<\infty$, la serie $\sum f_n$ converge uniformemente; il limite uniforme di funzioni continue è continuo.
- source: Weierstrass.
- notes: Permette di scambiare limite e somma.

### CANON-ANA-026 — Teorema di Arzelà–Ascoli
- status: E
- requires: metric-space, compact-space
- depends: CANON-ANA-003
- statement: Una famiglia di funzioni equicontinue e uniformemente limitate su un compatto ha una sottosuccessione uniformemente convergente.
- source: Arzelà, Ascoli.
- notes: Fondamento dell'analisi funzionale.

### CANON-ANA-027 — Teorema di Stone–Weierstrass
- status: E
- requires: compact-space, continuous-functions
- depends: CANON-ANA-025
- statement: Un sottoalgebra di $C(K)$ che separa i punti e contiene le costanti è densa in norma uniforme.
- source: Stone 1937; Weierstrass (caso polinomiale).
- notes: Fondamento dell'approssimazione uniforme.

### CANON-ANA-028 — Teorema di punto fisso di Banach
- status: E
- requires: metric-space, banach-space
- depends: CANON-ANA-010
- statement: Un'applicazione contrattiva $T:X\to X$ su uno spazio metrico completo ha un unico punto fisso, limite delle iterazioni.
- source: Banach 1922.
- notes: Fondamento dell'analisi numerica e dei metodi iterativi.

### CANON-ANA-029 — Teorema di Baire
- status: E
- requires: metric-space, topology
- depends: CANON-ANA-028
- statement: In uno spazio metrico completo, l'intersezione di una successione di insiemi aperti densi è densa; equivalenti: teorema di Baire per spazi localmente compatti.
- source: Baire 1899.
- notes: Fondamento della topologia e dell'analisi funzionale.

### CANON-ANA-030 — Teorema di Sard
- status: E
- requires: smooth-manifold
- depends: CANON-ANA-011, CANON-DIF-001
- statement: Per una funzione $f:M\to N$ di classe $C^k$ con $k>\max(0,\dim M-\dim N)$, l'insieme dei valori critici ha misura di Lebesgue zero in $N$.
- source: Sard 1942.
- notes: Generalizza l'immagine dei punti critici; base della teoria delle singolarità.

### CANON-ANA-031 — Formula di cambiamento di variabili
- status: E
- requires: measure-space, real-field
- depends: CANON-ANA-018
- statement: Per un diffeomorfismo $\Phi$, $\int f(\Phi(x))|\det D\Phi(x)|\,dx=\int f(y)\,dy$.
- source: Classico; teorema di Fubini.
- notes: Fondamento del calcolo integrale in più variabili.

### CANON-ANA-032 — Disuguaglianza di Hölder
- status: E
- requires: measure-space
- depends: CANON-ANA-018
- statement: Per $p,q$ coniugati ($1/p+1/q=1$), $\int|fg|\leq\|f\|_p\|g\|_q$.
- source: Hölder.
- notes: Fondamento della teoria degli $L^p$.

### CANON-ANA-033 — Disuguaglianza di Minkowski
- status: E
- requires: measure-space
- depends: CANON-ANA-032
- statement: $\|f+g\|_p\leq\|f\|_p+\|g\|_p$ per $p\geq1$; completa la norma di $L^p$.
- source: Minkowski.
- notes: Fondamento degli spazi $L^p$.

### CANON-ANA-034 — Completezza degli $L^p$
- status: E
- requires: measure-space, banach-space
- depends: CANON-ANA-019, CANON-ANA-033
- statement: Gli spazi $L^p(\mu)$ sono spazi di Banach completi per $1\leq p\leq\infty$.
- source: Riesz–Fischer.
- notes: Fondamento dell'analisi funzionale.

### CANON-ANA-035 — Teorema di rappresentazione di Riesz
- status: E
- requires: measure-space, hilbert-space
- depends: CANON-ANA-034
- statement: Su uno spazio di Hilbert, ogni funzionale lineare continuo è rappresentabile come prodotto interno con un unico vettore; su $C(K)$, i funzionali sono misure di Radon.
- source: Riesz 1909; Riesz–Markov–Kakutani.
- notes: Fondamento della teoria della misura.

### CANON-ANA-036 — Teorema di Hahn–Banach
- status: E
- requires: banach-space, normed-space
- depends: CANON-ANA-028
- statement: Ogni funzionale lineare definito su un sottospazio si estende a tutto lo spazio con la stessa norma; equivalenti: teorema di separazione di insiemi convessi.
- source: Hahn 1927; Banach.
- notes: Fondamento dell'analisi funzionale e della teoria dei spazi duali.

### CANON-ANA-037 — Teoremi di Banach: aperto, grafo chiuso, uniformemente limitato
- status: E
- requires: banach-space
- depends: CANON-ANA-036
- statement: Un operatore lineare continuo suriettivo tra spazi di Banach è aperto; se il grafo è chiuso l'operatore è continuo; una famiglia di operatori puntualmente limitata è uniformemente limitata.
- source: Banach.
- notes: Tre teoremi fondamentali dell'analisi funzionale.

### CANON-ANA-038 — Teorema spettrale per operatori normali
- status: E
- requires: hilbert-space, operator-algebra
- depends: CANON-LIN-013
- statement: Un operatore normale su uno spazio di Hilbert è diagonalizzabile in una base ortonormale (teorema spettrale); il suo spettro è l'insieme degli autovalori.
- source: Teoria spettrale classica.
- notes: Fondamento della meccanica quantistica e dell'analisi armonica.

### CANON-ANA-039 — Serie di Neumann
- status: E
- requires: banach-space, operator-algebra
- depends: CANON-ANA-028
- statement: Se $\|T\|<1$ in un'algebra di Banach, $(I-T)^{-1}=\sum_{n=0}^\infty T^n$ converge in norma.
- source: Neumann.
- notes: Fondamento della teoria spettrale e dei metodi iterativi.

### CANON-ANA-040 — Teorema di Cauchy–Riemann
- status: E
- requires: complex-field, smooth-manifold
- depends: CANON-ANA-011
- statement: Una funzione complessa $f(x+iy)=u+iv$ è olomorfa sse $u,v$ sono di classe $C^1$ e soddisfano $u_x=v_y$, $u_y=-v_x$.
- source: Cauchy, Riemann.
- notes: Condizione necessaria e sufficiente per l'olomorfia.

### CANON-ANA-041 — Teorema integrale di Cauchy
- status: E
- requires: complex-field, measure-space
- depends: CANON-ANA-016, CANON-ANA-040
- statement: Per una funzione olomorfa $f$ su un dominio semplicemente connesso e una curva chiusa $\gamma$, $\oint_\gamma f(z)\,dz=0$.
- source: Cauchy 1825.
- notes: Fondamento dell'analisi complessa.

### CANON-ANA-042 — Formula integrale di Cauchy
- status: E
- requires: complex-field, measure-space
- depends: CANON-ANA-041
- statement: $f(z)=\frac{1}{2\pi i}\oint_\gamma \frac{f(\zeta)}{\zeta-z}\,d\zeta$ per $f$ olomorfa dentro $\gamma$.
- source: Cauchy.
- notes: Permette di calcolare derivate di ogni ordine.

### CANON-ANA-043 — Teorema di Liouville
- status: E
- requires: complex-field
- depends: CANON-ANA-042
- statement: Una funzione olomorfa e limitata su tutto $\mathbb C$ è costante.
- source: Liouville 1844.
- notes: Fondamento della teoria delle funzioni intere.

### CANON-ANA-044 — Teorema del massimo modulo
- status: E
- requires: complex-field
- depends: CANON-ANA-042
- statement: Il modulo di una funzione olomorfa non costante non assume massimo in un dominio aperto connesso.
- source: Classico; principio del massimo.
- notes: Generalizza il teorema di Weierstrass.

### CANON-ANA-045 — Principio dell'argomento
- status: E
- requires: complex-field
- depends: CANON-ANA-042
- statement: $\frac{1}{2\pi i}\oint_\gamma \frac{f'(z)}{f(z)}\,dz=N-P$ dove $N$ = zeri, $P$ = poli di $f$ dentro $\gamma$.
- source: Classico.
- notes: Strumento per contare zeri e poli.

### CANON-ANA-046 — Teorema dei residui
- status: E
- requires: complex-field
- depends: CANON-ANA-045
- statement: $\oint_\gamma f(z)\,dz=2\pi i\sum \operatorname{Res}(f,a_k)$ dove la somma è sui poli interni a $\gamma$.
- source: Cauchy; teorema classico.
- notes: Potente strumento di calcolo di integrali.

### CANON-ANA-047 — Teorema di Rouché
- status: E
- requires: complex-field
- depends: CANON-ANA-045
- statement: Se $|f-g|<|f|$ su $\gamma$, allora $f$ e $g$ hanno lo stesso numero di zeri dentro $\gamma$.
- source: Rouché.
- notes: Utile per la localizzazione degli zeri.

### CANON-ANA-048 — Teorema di identità
- status: E
- requires: complex-field
- depends: CANON-ANA-042
- statement: Se due funzioni olomorfe coincidono su un insieme con punto di accumulazione, coincidono ovunque nel dominio.
- source: Classico.
- notes: Fondamento dell'unicità delle prolungazioni analitiche.

### CANON-ANA-049 — Prolungamento analitico
- status: E
- requires: complex-field
- depends: CANON-ANA-048
- statement: Una funzione olomorfa può essere prolungata analiticamente lungo curve; il prolungamento è unico.
- source: Weierstrass; monodromia.
- notes: Fondamento della teoria delle funzioni analitiche.

### CANON-ANA-050 — Teorema di Liouville (versione complessa)
- status: E
- requires: complex-field
- depends: CANON-ANA-043
- statement: Una funzione intera non costante assume ogni valore complesso con al più un'eccezione (teorema di Picard); se è polinomiale è di grado finito.
- source: Liouville; Picard.
- notes: Fondamento della classificazione delle singolarità.

### CANON-ANA-051 — Serie di Laurent
- status: E
- requires: complex-field
- depends: CANON-ANA-024, CANON-ANA-049
- statement: Una funzione olomorfa in una corona $r<|z-a|<R$ si sviluppa in serie di Laurent $\sum_{n=-\infty}^{\infty} a_n(z-a)^n$.
- source: Laurent 1843.
- notes: Classifica le singolarità isolate.

### CANON-ANA-052 — Classificazione delle singolarità isolate
- status: E
- requires: complex-field
- depends: CANON-ANA-051
- statement: Una singolarità isolata è rimovibile, un polo o essenziale secondo che il limite esista, sia infinito o essenziale.
- source: Classico.
- notes: Fondamento della teoria delle funzioni meromorfe.

### CANON-ANA-053 — Teorema di Riemann sulla mappatura conforme
- status: E
- requires: complex-field, smooth-manifold
- depends: CANON-ANA-042
- statement: Ogni dominio proprio e semplicemente connesso di $\mathbb C$ è conforme al disco unitario.
- source: Riemann 1851; dimostrato da Koebe, Carathéodory.
- notes: Fondamento della teoria delle funzioni conformi.

### CANON-ANA-054 — Lemma di Schwarz
- status: E
- requires: complex-field
- depends: CANON-ANA-044, CANON-ANA-053
- statement: Se $f:\mathbb D\to\mathbb D$ olomorfa con $f(0)=0$, allora $|f(z)|\leq|z|$ e $|f'(0)|\leq1$; uguaglianza sse $f(z)=e^{i\theta}z$.
- source: Schwarz 1869.
- notes: Fondamento della teoria metrica delle funzioni conformi.

### CANON-ANA-055 — Teorema di Cauchy–Schwarz (analitico)
- status: E
- requires: inner-product-space
- depends: CANON-LIN-009
- statement: $|\langle f,g\rangle|\leq\|f\|\|g\|$ in uno spazio di Hilbert; applicato a $L^2$ dà la disuguaglianza integrale.
- source: Classico.
- notes: Fondamento della teoria degli spazi $L^2$.

### CANON-ANA-056 — Teorema di Plancherel
- status: E
- requires: hilbert-space, measure-space
- depends: CANON-ANA-038
- statement: La trasformata di Fourier è un isomorfismo isometrico di $L^2(\mathbb R)$ in sé (a meno di normalizzazione).
- source: Plancherel 1910.
- notes: Fondamento dell'analisi armonica.

### CANON-ANA-057 — Teorema di convoluzione
- status: E
- requires: measure-space
- depends: CANON-ANA-018
- statement: $(f*g)(x)=\int f(y)g(x-y)\,dy$ è commutativa, associativa e commuta con la derivazione; il teorema di Young dà $\|f*g\|_r\leq\|f\|_p\|g\|_q$.
- source: Young; classico.
- notes: Fondamento dell'analisi di segnali.

### CANON-ANA-058 — Teorema di approssimazione di Stone–Weierstrass (versione trigonometrica)
- status: E
- requires: compact-space
- depends: CANON-ANA-027
- statement: I polinomi trigonometrici sono densi in $C(\mathbb T)$ in norma uniforme.
- source: Weierstrass; Fejér.
- notes: Fondamento della teoria delle serie di Fourier.

### CANON-ANA-059 — Teorema di convergenza delle serie di Fourier
- status: E
- requires: measure-space
- depends: CANON-ANA-058
- statement: Per $f$ di classe $C^1$ o di variazione limitata, la serie di Fourier converge puntualmente a $f$; in $L^2$ converge sempre.
- source: Dirichlet, Jordan, Carleson (puntuale a.e.).
- notes: Carleson 1966 ha risolto il caso $L^2$ puntuale.

### CANON-ANA-060 — Teorema di approssimazione di Weierstrass (polinomi)
- status: E
- requires: compact-space
- depends: CANON-ANA-027
- statement: I polinomi sono densi in $C([a,b])$ in norma uniforme.
- source: Weierstrass 1885.
- notes: Casi speciali del teorema di Stone–Weierstrass.

### CANON-ANA-061 — Polinomi di Zernike e aberrazioni ottiche
- status: E
- requires: compact-space, measure-space
- depends: CANON-ANA-060
- statement: I polinomi di Zernike $Z_n^m(\rho,\theta)$ formano una base ortogonale sul disco unitario per l'ottica ondulatoria; descrivono piston, tilt, defocus, astigmatismo e aberrazioni di ordine superiore delle pupille.
- source: Zernike 1934; Born & Wolf.
- notes: Strumento standard per modellare deformazioni della pupilla; candidato per i "modi" ottici in EYE-Q6-001.

### CANON-ANA-062 — Funzioni di sensibilità spettrale e color matching functions
- status: E
- requires: measure-space, continuous-functions
- depends: CANON-ANA-001
- statement: La risposta di un fotorecettore $C_j = \int I(\lambda) S_j(\lambda) d\lambda$ con $S_j$ sensibilità spettrale (coni S/M/L, bastoncelli); le CIE color matching functions $\bar x,\bar y,\bar z$ permettono di mappare spettri in colori percettivi.
- source: CIE 1931; Stockman–Sharpe.
- notes: Base per il modello a 4 canali (3 coni + bastoncelli) di EYE-Q6-001; i canali biologici non sono dimensioni dello spaziotempo.
