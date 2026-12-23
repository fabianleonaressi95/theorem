# Canone — geometria differenziale e riemanniana

### CANON-DIF-001 — Varietà differenziale liscia (schema)
- status: AX
- requires: topology, smooth-manifold
- depends: CANON-TOP-001
- statement: Una varietà $M$ è uno spazio di Hausdorff con un atlante di carte a valori in $\mathbb R^n$ e cambi di coordinate $C^\infty$.
- source: Definizione standard.
- notes: Schema, non teorema.

### CANON-DIF-002 — Spazio tangente e fibrato tangente
- status: E
- requires: smooth-manifold
- depends: CANON-DIF-001
- statement: Ogni punto $p\in M$ ha uno spazio tangente $T_pM\cong\mathbb R^n$; l'unione disgiunta forma il fibrato tangente $TM$.
- source: Classico.
- notes: Fondamento della geometria differenziale.

### CANON-DIF-003 — Campi di vettori e flusso
- status: E
- requires: smooth-manifold
- depends: CANON-DIF-002
- statement: Un campo di vettori $X$ su $M$ genera un flusso locale $\phi_t$ di diffeomorfismi; il flusso esiste per tempo piccolo.
- source: Classico; teorema di esistenza e unicità.
- notes: Fondamento della teoria dei sistemi dinamici.

### CANON-DIF-004 — Derivata di Lie
- status: E
- requires: smooth-manifold
- depends: CANON-DIF-003
- statement: $\mathcal L_X Y=[X,Y]$ per campi di vettori; estende a forme differenziali e tensori.
- source: Lie.
- notes: Fondamento della geometria differenziale.

### CANON-DIF-005 — Forme differenziali e derivata esterna
- status: E
- requires: smooth-manifold, differential-forms
- depends: CANON-DIF-002
- statement: Lo spazio $\Omega^k(M)$ di $k$-forme ha una derivata esterna $d$ con $d^2=0$; $d$ soddisfa la regola di Leibniz graduata.
- source: Cartan; classico.
- notes: Fondamento della coomologia di de Rham.

### CANON-DIF-006 — Lemma di Cartan
- status: E
- requires: smooth-manifold
- depends: CANON-DIF-004, CANON-DIF-005
- statement: $\mathcal L_X=i_X d+d i_X$ per una forma differenziale e un campo di vettori.
- source: Cartan.
- notes: Collega derivata di Lie e derivata esterna.

### CANON-DIF-007 — Teorema di de Rham
- status: E
- requires: smooth-manifold, cohomology
- depends: CANON-DIF-005
- statement: La coomologia di de Rham $H^*_{dR}(M)$ è isomorfa alla coomologia di singolare $H^*(M;\mathbb R)$.
- source: de Rham 1931.
- notes: Fondamento della teoria delle forme differenziali.

### CANON-DIF-008 — Teorema di Stokes
- status: E
- requires: smooth-manifold, measure-space
- depends: CANON-DIF-005
- statement: $\int_M d\omega=\int_{\partial M}\omega$ per una forma $\omega$ di grado $n-1$ su una varietà con bordo.
- source: Stokes; generalizza il teorema fondamentale del calcolo.
- notes: Fondamento dell'integrazione sulle varietà.

### CANON-DIF-009 — Metrica riemanniana
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-001
- statement: Una metrica riemanniana è un tensore $g$ definito positivo su ogni spazio tangente; induce lunghezze, angoli, aree e volumi.
- source: Riemann 1854.
- notes: Fondamento della geometria riemanniana.

### CANON-DIF-010 — Connessione di Levi-Civita
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-009
- statement: Esiste un'unica connessione torsion-free che preserva la metrica: $\nabla g=0$ e $T=0$.
- source: Levi-Civita, Weyl.
- notes: Fondamento della teoria delle connessioni.

### CANON-DIF-011 — Geodetiche e mappa esponenziale
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-010
- statement: Le geodetiche sono curve che minimizzano localmente la lunghezza; la mappa esponenziale $\exp_p:T_pM\to M$ è un diffeomorfismo locale vicino a 0.
- source: Gauss; classico.
- notes: Fondamento della geometria locale.

### CANON-DIF-012 — Curvatura sezionale, di Ricci, scalare
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-010
- statement: La curvatura sezionale $K(\sigma)$ misura la deviazione delle geodetiche; la curvatura di Ricci $\mathrm{Ric}$ è la traccia; la curvatura scalare $R$ è la traccia di Ric.
- source: Riemann; Ricci, Levi-Civita.
- notes: Fondamento della relatività generale.

### CANON-DIF-013 — Identità di Bianchi
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-012
- statement: $\nabla_{[a}R_{bc]de}=0$ per il tensore di curvatura; la derivata covariante del tensore di Ricci è simmetrica.
- source: Bianchi 1902.
- notes: Fondamento delle equazioni di campo.

### CANON-DIF-014 — Teorema di Gauss–Bonnet
- status: E
- requires: riemannian-manifold, surface
- depends: CANON-DIF-012
- statement: Per una superficie compatta: $\int_M K\,dA=2\pi\chi(M)$ dove $\chi$ è la caratteristica di Eulero.
- source: Gauss 1827; Bonnet.
- notes: Collega geometria e topologia.

### CANON-DIF-015 — Teorema di Hopf–Rinow
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-011
- statement: Per una varietà riemanniana completa, esistenza di geodetiche minimizzanti, compattezza dei chiusi limitati e completezza metrica sono equivalenti.
- source: Hopf, Rinow 1931.
- notes: Fondamento della geometria riemanniana globale.

### CANON-DIF-016 — Teorema di Cartan–Hadamard
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-015
- statement: Una varietà riemanniana completa, semplicemente connessa con curvatura sezionale $\leq0$ è diffeomorfa a $\mathbb R^n$.
- source: Cartan 1928; Hadamard.
- notes: Fondamento della geometria delle varietà non compatte.

### CANON-DIF-017 — Teorema di Myers
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-012
- statement: Se la curvatura di Ricci è $\geq(n-1)k>0$, il diametro è $\leq\pi/\sqrt{k}$.
- source: Myers 1941.
- notes: Fondamento della geometria delle varietà compatte.

### CANON-DIF-018 — Teorema di Bonnet–Myers
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-017
- statement: Se la curvatura di Ricci è $\geq(n-1)k>0$, la varietà è compatta con diametro finito.
- source: Bonnet, Myers.
- notes: Fondamento della geometria delle varietà compatte.

### CANON-DIF-019 — Campi di Killing e isometrie
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-010
- statement: Un campo di Killing $X$ soddisfa $\mathcal L_X g=0$; genera un flusso di isometrie.
- source: Killing 1890s.
- notes: Fondamento della teoria delle simmetrie.

### CANON-DIF-020 — Teorema di Frobenius
- status: E
- requires: smooth-manifold, distribution
- depends: CANON-DIF-004
- statement: Una distribuzione involutiva è integrabile: esiste una fogliazione integrale.
- source: Frobenius 1877.
- notes: Fondamento della teoria delle distribuzioni.

### CANON-DIF-021 — Teorema di Darboux
- status: E
- requires: symplectic-manifold
- depends: CANON-DIF-020
- statement: In un intorno di ogni punto di una varietà simplettica esistono coordinate canoniche $(q,p)$ con $\omega=\sum dq_i\wedge dp_i$.
- source: Darboux 1882.
- notes: Fondamento della meccanica hamiltoniana.

### CANON-DIF-022 — Teorema di Noether
- status: E
- requires: symplectic-manifold, variational-principles
- depends: CANON-DIF-021
- statement: Ad ogni simmetria continua di un'azione corrisponde una quantità conservata.
- source: Noether 1918.
- notes: Fondamento della fisica teorica.

### CANON-DIF-023 — Gruppo di Lie e algebra di Lie
- status: E
- requires: lie-group, lie-algebra
- depends: CANON-DIF-003
- statement: Un gruppo di Lie è una varietà con struttura di gruppo; la sua algebra di Lie è lo spazio tangente in $e$ con parentesi di Lie data dal commutatore.
- source: Lie, Cartan.
- notes: Fondamento della teoria dei gruppi continui.

### CANON-DIF-024 — Mappa esponenziale di Lie
- status: E
- requires: lie-group
- depends: CANON-DIF-023
- statement: La mappa esponenziale $\exp:\mathfrak g\to G$ è un diffeomorfismo locale vicino a 0; per gruppi compatti connessi è suriettiva.
- source: Lie.
- notes: Fondamento della teoria dei gruppi di Lie.

### CANON-DIF-025 — Teorema di Cartan–Killing
- status: E
- requires: lie-algebra
- depends: CANON-DIF-023
- statement: L'algebra di Lie è semisemplice sse la sua forma di Killing è non degenere.
- source: Cartan, Killing.
- notes: Classificazione delle algebre di Lie semisemplici.

### CANON-DIF-026 — Classificazione delle algebre di Lie semisemplici
- status: E
- requires: lie-algebra
- depends: CANON-DIF-025
- statement: Ogni algebra di Lie semisemplice complessa è somma diretta di algebre di Lie semplici classiche o eccezionali.
- source: Cartan, Killing; classificazione completa.
- notes: Fondamento della teoria dei gruppi di Lie.

### CANON-DIF-027 — Teorema di Ado
- status: E
- requires: lie-algebra
- depends: CANON-DIF-023
- statement: Ogni algebra di Lie di dimensione finita su un campo di caratteristica 0 è l'algebra di Lie di un gruppo di matrici.
- source: Ado 1947.
- notes: Fondamento della teoria delle rappresentazioni.

### CANON-DIF-028 — Teorema di Lie (terzo)
- status: E
- requires: lie-group, differential-equations
- depends: CANON-DIF-023
- statement: Esiste un omeomorfismo locale tra un gruppo di Lie e il suo spazio tangente in $e$.
- source: Lie.
- notes: Fondamento della teoria dei gruppi di Lie.

### CANON-DIF-029 — Teorema di Mal'cev
- status: E
- requires: lie-group
- depends: CANON-DIF-028
- statement: Due gruppi di Lie semplicemente connessi con algebre di Lie isomorfe sono isomorfi.
- source: Mal'cev.
- notes: Fondamento della corrispondenza tra gruppi e algebre di Lie.

### CANON-DIF-030 — Teorema di Chow–Rashevskii
- status: E
- requires: sub-riemannian-geometry
- depends: CANON-DIF-010
- statement: In una varietà sub-riemanniana completa e connessa, ogni due punti sono uniti da una curva orizzontale.
- source: Chow, Rashevskii.
- notes: Fondamento della geometria sub-riemanniana.

### CANON-DIF-031 — Teorema di Nash–Moser
- status: E
- requires: smooth-manifold, implicit-function-theorem
- depends: CANON-ANA-011
- statement: Un operatore differenziale "tame" ha una soluzione locale se soddisfa un'approssimazione sufficiente.
- source: Nash 1956; Moser.
- notes: Fondamento della teoria delle equazioni alle derivate parziali.

### CANON-DIF-032 — Teorema di Whitney
- status: E
- requires: smooth-manifold
- depends: CANON-DIF-001
- statement: Ogni varietà liscia ammette un'immersione in $\mathbb R^{2n}$; per varietà compatte basta $\mathbb R^{2n-1}$.
- source: Whitney 1936.
- notes: Fondamento della teoria delle immersioni.

### CANON-DIF-033 — Teorema di Sard (versione geometrica)
- status: E
- requires: smooth-manifold
- depends: CANON-ANA-030
- statement: L'insieme dei valori critici di una mappa liscia ha misura zero.
- source: Sard.
- notes: Fondamento della teoria delle singolarità.

### CANON-DIF-034 — Teorema di tubular neighborhood
- status: E
- requires: smooth-manifold, riemannian-manifold
- depends: CANON-DIF-009
- statement: Ogni sottovarietà compatta di una varietà riemanniana ha un intorno tubolare diffeomorfo al fibrato normale.
- source: Tubular neighborhood theorem.
- notes: Fondamento della teoria delle sottovarietà.

### CANON-DIF-035 — Teorema di Poincaré–Hopf
- status: E
- requires: smooth-manifold, vector-fields
- depends: CANON-DIF-019
- statement: La somma degli indici di un campo di vettori con zeri isolati su una varietà compatta uguale la caratteristica di Eulero.
- source: Poincaré, Hopf.
- notes: Collega geometria e topologia.

### CANON-DIF-036 — Teorema di Gauss–Bonnet (versione generale)
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-014
- statement: Per una varietà riemanniana di dimensione $2n$ compatta con curvatura di Pfaff non nulla, $\int_M \mathrm{Pf}(\Omega)=(2\pi)^n\chi(M)$.
- source: Chern; generalizzazione.
- notes: Fondamento della geometria differenziale globale.

### CANON-DIF-037 — Teorema di Chern–Weil
- status: E
- requires: connection, characteristic-classes
- depends: CANON-DIF-010
- statement: Le classi caratteristiche di un fibrato posso essere rappresentate da forme differenziali costruite dalla curvatura della connessione.
- source: Chern, Weil.
- notes: Fondamento della teoria dei fibrati.

### CANON-DIF-038 — Teorema di Riemann–Roch
- status: E
- requires: complex-manifold, algebraic-geometry
- depends: CANON-DIF-007
- statement: Per una curva compatta di Riemann: $\dim H^0(L)-\dim H^1(L)=\deg L+1-g$.
- source: Riemann, Roch.
- notes: Fondamento della teoria delle curve.

### CANON-DIF-039 — Teorema di Hirzebruch–Riemann–Roch
- status: E
- requires: complex-manifold, algebraic-geometry
- depends: CANON-DIF-038
- statement: Generalizza Riemann–Roch a varietà complesse di dimensione arbitraria usando le classi di Chern.
- source: Hirzebruch 1954.
- notes: Fondamento della geometria algebrica.

### CANON-DIF-040 — Teorema di Atiyah–Singer
- status: E
- requires: index-theory, elliptic-operators
- depends: CANON-DIF-037
- statement: L'indice analitico di un operatore ellittico uguale una combinazione topologica delle sue classi caratteristiche.
- source: Atiyah–Singer 1963.
- notes: Fondamento della teoria dell'indice.

### CANON-DIF-041 — Spazio di Minkowski (schema)
- status: AX
- requires: smooth-manifold, real-field, lorentzian-structure
- depends: CANON-DIF-009, CANON-GEO-037
- statement: Lo spazio di Minkowski $\mathbb M^{1,3}$ è $\mathbb R^4$ con metrica $\eta=\mathrm{diag}(-1,+1,+1,+1)$; l'intervallo tra eventi $P,Q$ è $s^2=-c^2\Delta t^2+\Delta x^2+\Delta y^2+\Delta z^2$.
- source: Minkowski 1908; convenzione metrica.
- notes: Estensione candidata EXT-REL-001; la sfera spaziale a tempo costante non è un'ipersuperficie di tipo Minkowski.

### CANON-DIF-042 — Trasformazioni di Lorentz
- status: E
- requires: smooth-manifold, real-field
- depends: CANON-DIF-041
- statement: Le trasformazioni di Lorentz $\Lambda$ soddisfanno $\Lambda^T\eta\Lambda=\eta$; includono rotazioni spaziali e boost $x'=\gamma(x-vt)$, $t'=\gamma(t-vx/c^2)$ con $\gamma=1/\sqrt{1-v^2/c^2}$.
- source: Lorentz 1904; Einstein 1905.
- notes: Il gruppo $O(1,3)$ ha quattro componenti connesse.

### CANON-DIF-043 — Invarianza dell'intervallo
- status: E
- requires: smooth-manifold, real-field
- depends: CANON-DIF-042
- statement: L'intervallo spazio-temporale $s^2$ è invariante per trasformazioni di Lorentz: tutti gli osservatori inerziali misurano lo stesso $s^2$.
- source: Einstein 1905; teorema fondamentale della relatività speciale.
- notes: Fondamento della cinematica relativistica.

### CANON-DIF-044 — Struttura causale e cono luce
- status: E
- requires: smooth-manifold, lorentzian-structure
- depends: CANON-DIF-041
- statement: Il cono luce $s^2=0$ divide lo spazio-tempo in eventi temporalmente collegati ($s^2<0$), spazialmente collegati ($s^2>0$) e scollegati; la relazione causale è parziale.
- source: Classico; fondamento della causalità.
- notes: La sfera di Minkowski non è compatta come quella euclidea.

### CANON-DIF-045 — Cinematica relativistica: dilatazione e contrazione
- status: E
- requires: smooth-manifold, real-field
- depends: CANON-DIF-043
- statement: Il tempo proprio $\tau$ soddisfa $ds^2=-c^2d\tau^2$; una sfera in moto appare contratta di $\gamma$ lungo la direzione del moto e gli orologi in moto rallentano.
- source: Einstein 1905; conseguenze dirette.
- notes: Effetti misurati sperimentalmente (muoni, GPS).

### CANON-DIF-046 — Teorema di reversibilità temporale
- status: E
- requires: smooth-manifold
- depends: CANON-DIF-043
- statement: Le equazioni della relatività speciale sono invariate sotto $t\to-t$; la freccia del tempo non è nella cinematica ma nella termodinamica/entropia.
- source: Classico; discussione fondazionale.
- notes: Rilevante per la questione del tempo nel programma.

### CANON-DIF-047 — Relatività generale: varietà lorentziane
- status: E
- requires: smooth-manifold, lorentzian-structure
- depends: CANON-DIF-041
- statement: Una varietà lorentziana è una varietà differenziale con metrica di firma $(1,n-1)$; la curvatura è descritta dal tensore di Riemann.
- source: Einstein 1915; fondamento della relatività generale.
- notes: Estende Minkowski a spazi-tempo curvi; ponte verso Kerr/PSU–Anti-Twin.

### CANON-DIF-048 — Equazioni di campo di Einstein
- status: E
- requires: smooth-manifold, riemannian-manifold
- depends: CANON-DIF-047, CANON-DIF-013
- statement: $G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$ dove $G_{\mu\nu}$ è il tensore di Einstein.
- source: Einstein 1915.
- notes: Le soluzioni includono Schwarzschild, Kerr, FLRW.

### CANON-DIF-049 — Teorema di Penrose–Hawking (singolarità)
- status: E
- requires: smooth-manifold, lorentzian-structure
- depends: CANON-DIF-048
- statement: Sotto condizioni di energia, lo spazio-tempo lorentziano contiene singolarità geodetiche incomplete.
- source: Penrose 1965; Hawking.
- notes: Fondamento dei teoremi di singolarità.

### CANON-DIF-050 — Compatibilità frattale–Lorentz: domanda aperta
- status: O
- requires: complex-field, dynamical-systems, smooth-manifold
- depends: CANON-DIF-042, CANON-GEO-052
- statement: Una struttura frattale locale dello spazio-tempo può essere compatibile con l'invarianza di Lorentz? Possibili rotture dichiarate: discrezione, anisotropia di scala, violazione di Poincaré a scala piccola.
- source: Problema aperto del programma; vedi `axioms/EXTENSIONS.md`.
- notes: Non è una proprietà dimostrata; va trattata come congettura da verificare.

### CANON-DIF-051 — Spazio causale (schema)
- status: AX
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-044
- statement: Uno spazio causale $(X,\ll)$ è un insieme con una relazione di precedenza temporale irriflessiva, transitiva e localmente finita; $x\ll y$ indica che $y$ è nel futuro causale di $x$.
- source: Kronheimer–Penrose 1967; Malament.
- notes: Schema; la relazione causale è un dato primitivo alternativo alla metrica.

### CANON-DIF-052 — Teorema di Malament
- status: E
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-051
- statement: Per uno spazio-tempo fortemente causale, globalmente iperbolico, distinguibile e temporalmente orientabile, la struttura causale determina la geometria conforme: esiste un unico (a meno di scala costante) diffeomorfismo che preserva il cono luce.
- source: Malament 1977; Malament–Hawking–Earman.
- notes: Il risultato più vicino alla direzione "relazioni causali ⇒ geometria"; non determina la scala metrica senza ulteriore informazione (es. volume).

### CANON-DIF-053 — Teorema di Zeeman
- status: E
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-044
- statement: La topologia di un spazio-tempo lorentziano è determinata dalla sua relazione causale: gli insiemi aperti sono le unioni di futur relativamente compatti.
- source: Zeeman 1964; Zeeman–Göbel.
- notes: La causalità determina la topologia, non solo la conforme.

### CANON-DIF-054 — Ricostruzione della metrica da causale + volume
- status: E
- requires: lorentzian-structure, measure-space
- depends: CANON-DIF-052
- statement: Data la relazione causale e una misura di volume compatibile, la metrica lorentziana è determinata: la scala locale si recupera dalla misura.
- source: Malament; Hawking–King–McCarthy 1976.
- notes: Chiude il gap di scala lasciato da Malament.

### CANON-DIF-055 — Condizioni di distinguibilità causale
- status: E
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-051
- statement: Forte causalità, iperbolicità globale, distinguibilità (nessun contenimento stretto di $I^+(x)$ in $I^+(y)$ per $x\neq y$) e orientabilità temporale sono le ipotesi che rendono Malament applicabile.
- source: Malament; standard nella letteratura.
- notes: La distinguibilità è essenziale: senza di essa la metrica non è unica.

### CANON-DIF-056 — Teorema di Penrose: struttura causale e singolarità
- status: E
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-049, CANON-DIF-051
- statement: In uno spazio-tempo che soddisfa condizioni di energia e ha una superficie intrappolata, esiste una geodetica incompleta futura.
- source: Penrose 1965.
- notes: Lega la struttura causale alle singolarità.

### CANON-DIF-057 — Intervallo di Alexandrov (diamante causale)
- status: E
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-051
- statement: Per due eventi $A,B$ con $A\ll B$, l'insieme $J^+(A)\cap J^-(B)=\{X:A\leq X\leq B\}$ è il diamante causale (intervallo di Alexandrov); le sue sezioni spaziali a tempo $t$ sono palle di raggio decrescente.
- source: Alexandrov; Kronheimer–Penrose.
- notes: In Minkowski 1+1 con $A=(-T/2,0)$, $B=(T/2,0)$: sezioni $r(t)=c(T/2-|t|)$.

### CANON-DIF-058 — Topologia di Alexandrov
- status: E
- requires: lorentzian-structure, causal-order
- depends: CANON-DIF-057
- statement: La topologia indotta dalla relazione causale (base: futur/passato di aperti) coincide con la topologia di varietà per spazi-tempo fortemente causali.
- source: Alexandrov 1943; Bernal–Sánchez.
- notes: Collega ordine causale e topologia.

### CANON-DIF-059 — Coni di luce e superficie di Cauchy
- status: E
- requires: lorentzian-structure
- depends: CANON-DIF-044, CANON-DIF-057
- statement: Una superficie di Cauchy è una ipersuperficie di tipo spazio che ogni curva causale interseca esattamente una volta; la sua esistenza è equivalente alla global hyperbolicity.
- source: Leray 1953; Geroch.
- notes: Strumento per la formulazione iniziale del problema.

### CANON-DIF-060 — Intervallo nullo e separazione lorentziana
- status: E
- requires: lorentzian-structure
- depends: CANON-DIF-043, CANON-DIF-044
- statement: Due eventi distinti possono avere intervallo nullo ($s^2=0$): la separazione lorentziana non è una metrica positiva e non può essere usata come distanza in senso stretto.
- source: Conseguenza diretta della metrica di firma.
- notes: Vincolo per la costruzione di "distanze" in TCREST-001.

### CANON-DIF-061 — Superfici minime in S³ e superficie di Lawson ξ_{m,k}
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-001
- statement: Lawson (1970) costruì superfici minime compatte ξ_{m,k} ⊂ S³ per ogni m,k ≥ 1, di genere g = m·k, con gruppo di simmetrie contenente ℤ_{m+1}×ℤ_{k+1}; ξ_{m,k} ≅ ξ_{k,m}, ξ_{1,1} è il toro di Clifford. Per k grande ξ_{m,k} è una desingularizzazione di m+1 grandi sfere incidenti lungo un equatore comune.
- source: Lawson, "Complete minimal surfaces in S³", Ann. of Math. 1970; Brendle survey 2013.
- notes: Due convenzioni di indicizzazione esistono in letteratura (genere mk vs (m−1)(k−1)); verificare sempre la convenzione. Rilevante per LAWSON-VESICA-Q6-001: le simmetrie finite sono il candidato strutturale per la golatura PSU–Anti-Twin.

### CANON-DIF-062 — Metodo DPW e curva spettrale per superfici a curvatura media costante
- status: E
- requires: riemannian-manifold
- depends: CANON-DIF-061
- statement: Il metodo Dorfmeister–Pedit–Wu associa a una superficie a curvatura media costante (o minimale) un potenziale olomorfo e una curva spettrale; le superfici di Lawson ammettono questa descrizione, e la loro area è stimabile in genere g → ∞.
- source: Dorfmeister–Pedit–Wu 1998; Heller–Heller–Traizet.
- notes: Possibile ponte con connessioni e formalismo di Cartan usato nel programma Q6; connessione spettrale ≠ connessione metrica, da non confondere.
