# Non-identificabilità della mappa Q6–shear dalla sola Vesica Piscis

**Stato:** audit matematico di non-identificabilità; nessuna mappa fisica Q6–shear certificata.

## 1. Dato planare fissato

Per due cerchi di raggio (R), con centri a distanza (R), poniamo
[
C_\pm=(\pm R/2,0),\qquad P_\pm=(0,\pm\sqrt3R/2).
]
La Vesica determina larghezza (R), altezza \(\sqrt3R\) e due triangoli equilateri. Il dato è bidimensionale.

## 2. Perché non determina una mappa a sei componenti

Per mandare i sei coefficienti dei modi FEEC in \(\operatorname{Sym}(3)\) occorre scegliere una mappa \(Q:\mathbb R^6_{\rm FEEC}\to\operatorname{Sym}(3)\). Anche limitandoci alle mappe ortogonali, la Vesica planare non seleziona un frame nello spazio dei sei modi.

Sia
[
t=(1,1,1,0,0,0)^T/\sqrt3,\qquad P_0=I-tt^T.
]
Per ogni mappa ortogonale \(Q\), la mappa trace-free \(P_0Q\) ha rango cinque e kernel generato da \(Q^Tt\).

Prendiamo due scelte entrambe ortogonali: \(Q_A=I_6\) e \(Q_B=R_{01}(\pi/4)\), dove \(R_{01}\) ruota il piano delle prime due coordinate. I kernel \(\operatorname{span}(Q_A^Tt)\) e \(\operatorname{span}(Q_B^Tt)\) sono distinti. Entrambe rispettano la stessa geometria planare, perché essa non contiene informazione che distingua quei frame nel dominio FEEC.

Lo script scripts/audit_vesica_q6_map_nonidentifiability.py verifica il rapporto \(\sqrt3\), l'ortogonalità delle due mappe, il rango cinque e la diversa direzione dei kernel.

## 3. Conseguenza

**La Vesica Piscis, da sola, non determina quale combinazione dei sei modi FEEC debba essere rimossa dalla traccia.** Non basta imporre il rapporto \(\sqrt3\), né scegliere una parametrizzazione tridimensionale a posteriori.

Le estensioni 3D della Vesica richiedono scelte costruttive ulteriori: estrusione cilindrica, superfici sferiche/coniche oppure piegatura isometrica in una D-form. Sono costruzioni distinte, non un'unica immersione canonica.

## 4. Dati necessari per identificare Q

1. Un'immersione tridimensionale o una 3-varietà discreta esplicita.
2. Un frame geometrico canonico e la sua azione sui modi FEEC.
3. Una regola naturale, indipendente dai risultati spettrali, che associa i sei modi alle sei componenti di \(\operatorname{Sym}(3)\).
4. Una verifica di equivarianza rispetto alle simmetrie dichiarate del Q6.

Il ponte verso lo shear relativistico resta aperto. Prima di confrontare le triplette con Raychaudhuri o con la curvatura estrinseca, bisogna fissare la geometria tridimensionale e derivare Q da essa. Non è corretto attribuire al kernel un significato fisico finché questa scelta non è determinata.
