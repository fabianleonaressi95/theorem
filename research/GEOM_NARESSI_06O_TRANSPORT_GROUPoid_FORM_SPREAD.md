# GEOM-NARESSI-06O — groupoide di trasporto della coppia forma–spread

## 1. Dati

Sia (V=GF(2^{12})\), visto come spazio vettoriale su (GF(2)), e sia
\[
q(x)=q_{\rm poly}(x)=\sum_{j=0}^{5}x_jx_{j+6}.
\]
Sia (mathcal S\) la spread Desarguesiana fissa in 585 piani Fano. Per ogni punto QArena (y\in GF(2^{12})^*\), la specifica fornisce una matrice invertibile (H_y\in GL(V)).

Definiamo la forma trasportata
\[
q_y(v)=q(H_yv),
\]
e la spread trasportata all'indietro
\[
\mathcal S_y=H_y^{-1}(\mathcal S).
\]

L'oggetto geometrico completo è
\[
\mathcal X_y=(V,q_y,\mathcal S_y).
\]

## 2. Frecce esatte

Per ogni coppia di indici (y,z\), definiamo
\[
A_{z\leftarrow y}=H_z^{-1}H_y.
\]

Allora, per ogni (v,w\in V\),
\[
q_z(A_{z\leftarrow y}v)
=q(H_zH_z^{-1}H_yv)
=q(H_yv)
=q_y(v),
\]
e
\[
A_{z\leftarrow y}(\mathcal S_y)
=H_z^{-1}H_y(H_y^{-1}\mathcal S)
=H_z^{-1}\mathcal S
=\mathcal S_z.
\]

Quindi (A_{z\leftarrow y}\) è un isomorfismo esatto fra gli oggetti (mathcal X_y\) e (mathcal X_z\).

Le identità e la composizione sono:
\[
A_{y\leftarrow y}=I,
\]
\[
A_{w\leftarrow z}A_{z\leftarrow y}
=(H_w^{-1}H_z)(H_z^{-1}H_y)
=H_w^{-1}H_y
=A_{w\leftarrow y}.
\]

La legge di cociclo è quindi **esatta**:
\[
\boxed{
A_{w\leftarrow z}A_{z\leftarrow y}=A_{w\leftarrow y}.
}
\]

## 3. Che cosa misurano i 142 profili 06N

Il profilo 06N confronta (q_y\) con la spread fissa (mathcal S\):
\[
\Pi_y=\Pi(q_y,\mathcal S).
\]
I 142 profili distinti misurano il disallineamento relativo quando la spread è mantenuta fissa.

Nel gruppoide completo, invece, la spread viene trasportata insieme alla forma:
\[
\Pi(q_y,\mathcal S_y)
=\Pi(q,\mathcal S).
\]
Questa uguaglianza è conseguenza diretta di (H_y\) ed è una semplice equivalenza di coordinate. Non contraddice i 142 profili: sono due confronti diversi.

## 4. Interpretazione geometrica

Il risultato 06L esclude una forma quadratica identica comune ai 4095 twist; 06M esclude simmetrie non banali nel normalizzatore di Singer; 06N mostra 142 profili di posizione relativa rispetto alla spread fissa.

Il quadro corretto non è dunque un unico gruppo che lascia invariati separatamente forma e spread. È una famiglia di oggetti collegati da isomorfismi di trasporto:
\[
\mathcal X_y
\xrightarrow{\ A_{z\leftarrow y}\ }
\mathcal X_z.
\]

Questa è la struttura minima esatta per parlare di **equivarianza della coppia** forma–spread.

## 5. Limite topologico: nessuna monodromia automatica

Il gruppoide appena costruito è il gruppoide-pair completo sugli indici QArena e il cociclo (A_{z\leftarrow y}\) è una cobordatura (gauge trivial): ogni freccia deriva da una scelta globale di frame (H_y\).

Per ottenere una monodromia non banale, per esempio una classe (mathbb Z_2\) del Möbiuson, occorre aggiungere dati ulteriori:
- un grafo di trasporto con archi selezionati;
- una connessione discreta indipendente o una regola di parallel transport;
- un insieme di difetti rimosso, se si vuole un ciclo non contrattile;
- un audit che mostri che il prodotto lungo un ciclo non è banalizzato dal gauge globale.

Non si può dedurre una monodromia Möbius o uno spin holonomy dal solo cociclo (H_z^{-1}H_y\): esso ha prodotto identità su ogni ciclo chiuso.

## Stato epistemico

- **PROVED:** le formule definiscono isomorfismi esatti fra ((V,q_y,\mathcal S_y)\).
- **PROVED:** la legge di composizione/cociclo è esatta e telescopica.
- **EXACT_CERTIFICATE (dati QArena):** i 4095 (H_y\) sono invertibili e i 142 profili relativi rispetto alla spread fissa sono stati calcolati in 06N.
- **OPEN:** scelta geometrica non arbitraria del grafo di trasporto; connessione non piatta o difetti; monodromia Möbius (mathbb Z_2\); intertwiners con Q6 CSS e Majorana.
