# GEOM-NARESSI-06AA — Deformazione indotta dalle suscettibilità delle stelle B7

## Obiettivo

Definire senza matrici libere il primo accoppiamento geometrico fra T378 e T386.5. La scelta è: usare la risposta baricentrica locale di ogni vertice come velocità di deformazione del vertice stesso, quindi ricalcolare la connessione BGTD sulla mesh deformata.

## 1. Dato locale già determinato

Sia (g\in\mathbb R^3) un gradiente uniforme, espresso nel riferimento cartesiano dell'embedding regolare
\[
v_i=R e_i,\quad e_i=(\cos\theta_i,\sin\theta_i,0),\quad
t_i=(-\sin\theta_i,\cos\theta_i,0),
\]
con apici (a_\pm=(0,0,\pm h)).

Le covarianze locali di T378 a tilt nullo sono
\[
\Sigma_{v_i}=b\,t_it_i^T+c\,e_ze_z^T,
\quad
b=\frac{R^2\sin^2(2\pi/7)}9,\quad c=\frac{h^2}9,
\]
e
\[
\Sigma_{a_\pm}=a(I-e_ze_z^T),
\quad a=\frac{2R^2\cos^2(\pi/7)}9.
\]
Quindi le velocità locali sono determinate:
\[
\dot v_i=\Sigma_{v_i}g
=b(g\cdot t_i)t_i+c g_z e_z,
\qquad
\dot a_+=\dot a_-=a(g_xe_x+g_ye_y).
\]
Non sono parametri adattati: sono esattamente le risposte Σg delle stelle locali.

## 2. Deformazione geometrica canonica al primo ordine

Definiamo la famiglia di embedding
\[
p_w(\tau)=p_w+\tau\Sigma_w g
\]
per ogni vertice (w\) della bipiramide, usando la covarianza della sua stella. È una deformazione lineare al primo ordine, con velocità completamente fissata da T378.

Per (\tau=0) si recupera esattamente B7 regolare. Per (\tau\ne0), in generale, si rompe la simmetria (D_7\) a meno che il gradiente sia scelto equivariantemente; la costruzione è comunque covariante sotto rotazioni e riflessioni simultanee di embedding e gradiente:
\[
p'_w(\tau)=Qp_w(\tau)+b_0
\]
quando (p'_w=Qp_w+b_0) e (g'=Qg). La traslazione (b_0) non altera le covarianze locali.

## 3. Frame geometrici e connessione

Su ogni faccia orientata (F=(p_0,p_1,p_2)), ricalcolare
\[
e_F^1(\tau)=\frac{p_1(\tau)-p_0(\tau)}
{\|p_1(\tau)-p_0(\tau)\|},\quad
n_F(\tau)=\frac{(p_1-p_0)\times(p_2-p_0)}
{\|(p_1-p_0)\times(p_2-p_0)\|},\quad
e_F^2=n_F\times e_F^1.
\]
Poi rieseguire l'intero algoritmo BGTD: unfolding hinge, aree duali, angoli, difetti (K_w(\tau)), offset Eq. (10) e
\[
\alpha^{LC}_{FG}(\tau)=\eta_{FG}(\tau)+\lambda_{FG}(\tau).
\]
La quantità nuova da misurare è la risposta della connessione:
\[
\dot\alpha^{LC}_{FG}(0;g)=
\left.\frac{d}{d\tau}\alpha^{LC}_{FG}(\tau;g)\right|_{\tau=0}.
\]
Per evitare ambiguità di ramo angolare, la derivata va calcolata con differenze finite centrate e unwrap locale, confrontandola poi con una derivazione analitica delle formule.

## 4. Controlli necessari

1. **Rigidità:** per (g=0), embedding e connessione non cambiano.
2. **Equivarianza euclidea:** (Q) ortogonale deve portare la risposta con (g\mapsto Qg); per riflessioni si deve trasformare anche l'orientazione delle facce, non confrontare ciecamente i segni.
3. **Traslazione:** aggiungere (b_0) a tutti i vertici lascia invariata la connessione.
4. **Regolarità:** per (\tau) sufficientemente piccolo, tutte le facce restano non degeneri e mantengono l'orientazione.
5. **Gauge:** cambiare il frame di una faccia di un angolo \(\chi_F\) deve trasformare la connessione per \(\alpha_{FG}\mapsto\alpha_{FG}+\chi_F-\chi_G\), secondo la convenzione adottata.
6. **Curvatura:** confrontare le olonomie di vertice e verificare Gauss–Bonnet (\sum_wK_w(\tau)=4\pi) finché la mesh resta una sfera triangolata orientata.
7. **Non confondere:** la 1-forma \(\dot\alpha^{LC}(0;g)\) è una risposta della connessione alla deformazione geometrica; non è la torsione BGTD \(\alpha-\alpha^{LC}\).

## 5. Che cosa questa definizione dimostra e che cosa no

- La velocità dei vertici è fissata univocamente dalle covarianze locali già provate in T378.
- La deformazione è geometrica: non introduce una matrice di trasporto scelta a mano.
- BGTD viene applicato alla mesh deformata, non dedotto dal solo spostamento dei baricentri statistici.
- Non è ancora dimostrato che la risposta \(\dot\alpha^{LC}\) abbia una forma chiusa, sia un puro gauge, o produca una classe non banale.
- Non è ancora stabilito alcun legame con (S_3), Fano, Q6 o con la torsione di Cartan.

## 6. Stato epistemico

- **EXACT_CONSTRUCTION:** campo di velocità (w\mapsto\Sigma_wg) sulle 9 stelle di B7.
- **PROVED:** covarianza euclidea della regola sotto trasformazioni simultanee di punti e gradiente.
- **CONDITIONAL:** esistenza della mesh deformata non degenere per τ sufficientemente piccolo; segue dalla non degenerazione iniziale e continuità.
- **OPEN:** calcolo e certificazione delle 21 derivate BGTD, olonomie e risposta spettrale.
- **OPEN:** confronto della risposta con gauge esatto e torsione.

## Riferimenti

- T378 — `research/fano_heptagonal_bipyramid/T378_barycentric_gradient_susceptibility.md`
- T386.1 e T386.5 — calibrazione BGTD di B7.
- GEOM-NARESSI-06Z — distinzione tra suscettibilità statistica e connessione sui frame.

La definizione è intenzionalmente minimale: la sola nuova scelta modellistica è interpretare la risposta locale Σg come velocità dei vertici; tutto ciò che segue è ricalcolato dalla geometria risultante.
