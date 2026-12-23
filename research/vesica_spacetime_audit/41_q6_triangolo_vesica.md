# Q6: triangolo binoculare e vesica piscis — audit geometrico

**Scopo.** Separare la geometria continua della triangolazione binoculare dalla successiva quantizzazione in otto zone per occhio e dalla codifica Q6. Questo audit non modifica le soglie né attribuisce alla vesica un ruolo fisiologico non dimostrato.

## 1. Triangolo di osservazione

Poniamo i centri oculari
\[
E_L=(-B/2,0),\qquad E_R=(B/2,0)
\]
e il punto osservato
\[
P=(X,Z),\quad Z>0.
\]
I tre lati del triangolo sono
\[
r_L=\sqrt{(X+B/2)^2+Z^2},\quad
r_R=\sqrt{(X-B/2)^2+Z^2},\quad B.
\]
L'area è esattamente \(BZ/2\). Se \(\gamma\) è l'angolo al vertice P,
\[
\cos\gamma=\frac{r_L^2+r_R^2-B^2}{2r_Lr_R},\qquad
\sin\gamma=\frac{BZ}{r_Lr_R}.
\]

Per assi di camera paralleli e focale normalizzata \(f=1\):
\[
u_L=\frac{X+B/2}{Z},\quad
u_R=\frac{X-B/2}{Z},\quad
d=u_L-u_R=\frac{B}{Z}.
\]
Quindi
\[
Z=\frac{B}{d},\qquad
X=\frac{Z}{2}(u_L+u_R).
\]
Con focale fisica f, la disparità in pixel è \(d_{px}=fB/Z\) nelle coordinate immagine coerenti. La ricostruzione richiede calibrazione, corrispondenze e baseline nota.

## 2. Quando compare davvero la vesica

Una vesica classica è l'intersezione di due dischi di uguale raggio R con centri separati da B. Esiste se \(0<B\leq2R\). La semialtezza della corda comune è
\[
h=\sqrt{R^2-(B/2)^2},
\]
e l'area della lente è
\[
A=2R^2\arccos\!\left(\frac{B}{2R}\right)
-\frac B2\sqrt{4R^2-B^2}.
\]
La configurazione classica impone **B=R**: i due punti d'intersezione formano con i centri due triangoli equilateri, con \(h=\sqrt3R/2\) e
\[
A=\left(\frac{2\pi}{3}-\frac{\sqrt3}{2}\right)R^2.
\]

Il triangolo binoculare generico non è una vesica. Il punto P giace sulle circonferenze di uguale raggio centrate negli occhi soltanto se \(r_L=r_R\), che per B>0 equivale a \(X=0\). Per un target eccentrico \(X\ne0\), in generale \(r_L\ne r_R\): la geometria corretta è il triangolo con due raggi diversi, non la vesica classica.

## 3. Sweep numerico

Lo script usa baseline \(B=0.065\,m\), focale normalizzata a 1 e una griglia dichiarata di profondità/eccentricità. Non introduce nuove soglie Q6. Verifica numericamente che la triangolazione inversa ricostruisca X e Z entro tolleranza floating-point.

Il caso vesica classico è isolato scegliendo R=B; non si assume che la distanza effettiva del target sia sempre B. I valori dello sweep sono quindi controlli geometrici, non misure fisiologiche né dati sperimentali umani.

## 4. Ponte verso Q6: cosa resta da testare

1. Conservare le coordinate continue \((u_L,u_R)\) e gli angoli per ciascun occhio.
2. Applicare separatamente la mappa certificata zona→T a ciascun occhio.
3. Confrontare geometria continua e codifica discreta per target centrali ed eccentrici.
4. Calcolare sia la partizione degli eventi \(1+7+7+49\), sia le proiezioni ortogonali ANOVA \(P_0,P_L,P_R,P_M\), senza confonderle.
5. Verificare se perturbazioni eccentriche indipendenti rendono osservabili componenti monoculari prima presenti in continuo ma perse nella quantizzazione.

La geometria predice che un'eccentricità X rompe la simmetria dei due raggi. Non predice da sola che la mappa a otto zone debba popolare i settori \(7_L\) e \(7_R\): questo dipende dalle soglie, dalla convenzione di coordinate e dalle traiettorie campionate.

## 5. Limiti e status

- **EXACT_CERTIFICATE:** formule del triangolo, disparità pinhole, condizione d'intersezione e formule della vesica.
- **NUMERIC:** sweep riproducibile con baseline fissata e ricostruzione floating-point.
- **OPEN:** identificazione della vesica con una struttura fisiologica dell'occhio; rapporto causale con i 49 modi Q6; capacità predittiva della codifica.
- **Non dimostrato:** che la vesica sia generata dagli occhi in ogni osservazione, che il settore 49 sia una dinamica fisica o che la geometria continua implichi la decomposizione Q6.

## Riproducibilità

Eseguire lo script Python scripts/audit_q6_triangle_vesica_geometry.py. Il JSON risultante è audits/Q6_TRIANGLE_VESICA_GEOMETRY.json.
