# GEOM-NARESSI-06AB — risposta BGTD alla deformazione da suscettibilità locale

Si applica la deformazione 06AA alla bipiramide eptagonale regolare T386.5:
\[
\dot v_i=b(g\cdot t_i)t_i+c g_z e_z,\quad b=\sin^2(2\pi/7)/9,\quad c=1/9,
\]
\[
\dot a_\pm=a(g_xe_x+g_ye_y),\quad a=2\cos^2(\pi/7)/9.
\]
Per ogni tau si ricostruiscono frame orientati, angoli ai vertici, difetti, aree duali, hinge e offset BGTD Eq. (10), quindi le 21 connessioni.

La derivata centrata usa la differenza angolare principale Arg(exp(i(alpha(+eps)-alpha(-eps))))/(2 eps), necessaria per gestire il ramo ±pi degli archi equatoriali.

Il grafo duale è C7 x K2: 14 vertici, 21 archi, rango ciclico 8. Una variazione di gauge locale alpha_dot(FG)=chi_dot(F)-chi_dot(G) deve avere somma nulla su tutti gli otto cicli fondamentali. Lo script calcola le 21 derivate e gli otto residui per g=x,y,z,(1,1,1), oltre a g=0 e Gauss–Bonnet.

Nel prototipo numerico indipendente a eps=1e-5: max modulo dei residui ciclici circa 0.2256 per g=x, 0.1706 per g=y, 0.0250 per g=z. Questi sono valori NUMERIC, da rigenerare sul commit. Il risultato indica una componente di olonomia non eliminabile mediante gauge locale.

Registro epistemico:
- EXACT_CONSTRUCTION: campo di velocità e deformazione 06AA.
- PROVED: criterio coboundary iff tutte le somme su una base integrale dei cicli sono nulle.
- NUMERIC: derivate delle 21 connessioni, otto risposte cicliche e Gauss–Bonnet.
- OPEN: derivata simbolica, risposta spettrale, gauge canonico, equivarianza completa D7.
Non si deduce alcuna equivalenza con torsione di Cartan o azione Fano S3.
