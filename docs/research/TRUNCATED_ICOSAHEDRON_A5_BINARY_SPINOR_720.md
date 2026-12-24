# Pallone troncato, gruppo icosaedrale e sollevamento spinoriale

**Stato:** EXACT_GROUP_THEORY per i risultati di gruppo; OPEN per ogni identificazione fisica con il moto di un pallone o con il tempo storico.

## 1. Risultato strutturale: i 60 vertici sono un torsore di A5

Il gruppo delle rotazioni proprie dell'icosaedro troncato è isomorfo ad
\[
G\cong A_5,\qquad |G|=60.
\]
L'icosaedro troncato è un solido archimedeo vertex-transitive e ha 60 vertici. Per un vertice \(p_0\), l'azione di \(G\) è transitiva. Per orbita-stabilizzatore,
\[
|G|=|G\cdot p_0|\,|\operatorname{Stab}_G(p_0)|
=60\,|\operatorname{Stab}_G(p_0)|.
\]
Ne segue \(|\operatorname{Stab}_G(p_0)|=1\). Quindi
\[
\Phi:G\to P,\qquad \Phi(g)=g p_0
\]
è una biiezione equivarante. I vertici formano un **G-torsore**: dopo aver scelto \(p_0\), sono etichettabili con gli elementi di \(A_5\), ma non diventano per questo un gruppo canonico.

## 2. Il sollevamento binario: 60 diventano 120

Il rivestimento spinoriale delle rotazioni è
\[
1\longrightarrow\{\pm1\}\longrightarrow SU(2)
\xrightarrow{\;\pi\;}SO(3)\longrightarrow1.
\]
La controimmagine in \(SU(2)\) del gruppo icosaedrale \(G\cong A_5\) è il gruppo icosaedrale binario \(2I\), con
\[
1\longrightarrow C_2\longrightarrow 2I
\longrightarrow A_5\longrightarrow1,\qquad |2I|=120.
\]
Ogni rotazione di \(A_5\) ha due sollevamenti, \(q\) e \(-q\). Pertanto il sollevamento dell'insieme dei 60 vertici etichettati dal torsore ha 120 elementi (due fogli per vertice).

**Precisazione:** l'estensione binaria è non scissa. Non esiste una scelta di un sollevamento per ogni elemento di \(A_5\) che rispetti simultaneamente la moltiplicazione di gruppo. Infatti \(2I\) è perfetto, mentre \(A_5\times C_2\) non è perfetto. Dunque non si può identificare \(A_5\) con un sottogruppo complementare di \(2I\).

## 3. Che cosa significa davvero il passo di 12 gradi

Una rotazione fisica di angolo \(\theta\) attorno all'asse unitario \(\mathbf n\) agisce sullo spinore tramite
\[
U(\theta)=\exp\!\left(-\frac{i\theta}{2}\,
\mathbf n\cdot\boldsymbol\sigma\right).
\]
Per \(\theta=12^\circ\), dopo \(k\) passi:
\[
U_k=\exp\!\left(-\frac{i\,k\,6^\circ}{1^\circ}\,
\mathbf n\cdot\boldsymbol\sigma\right).
\]
Quindi \(U_{30}=-I\) (rotazione fisica 360°) e \(U_{60}=+I\) (rotazione fisica 720°). La discretizzazione in 60 passi è esatta **per costruzione**.

Ma il passo di 12° non è una rotazione di simmetria dell'icosaedro troncato. Gli elementi di \(A_5\) hanno ordini soltanto 1, 2, 3 e 5; gli angoli non banali delle rotazioni proprie sono 180°, 120° e 72° (o i loro inversi/orientazioni equivalenti). Non esiste in \(A_5\) un elemento di ordine 30 o 60 che generi 60 passi da 12°.

Perciò:
- **EXACT:** \(720^\circ/60=12^\circ\);
- **EXACT:** il gruppo rotazionale ha 60 elementi e agisce semplicemente transitivamente sui 60 vertici;
- **EXACT:** il suo sollevamento binario ha 120 elementi;
- **NOT IMPLIED:** i 60 vertici sono disposti lungo un'unica orbita di rotazioni successive da 12°;
- **OPEN:** una corrispondenza fisica fra il percorso spinoriale e una traiettoria materiale sul pallone.

## 4. Rapporto con i 40 momenti medievali

Il numero 12 compare anche nella suddivisione diurna temporaria (12 ore di luce), ma non produce da solo un'identità fisica con i 12°: ore temporarie e angoli sono grandezze diverse. La conversione dipende da latitudine, stagione e convenzione oraria. Il confronto storico va mantenuto come motivazione, non come derivazione del passo angolare.

## 5. Protocollo di verifica riproducibile

Il test computazionale allegato enumera le permutazioni pari di cinque oggetti, costruisce \(A_5\) e verifica:
- cardinalità 60;
- distribuzione degli ordini: 1 elemento di ordine 1, 15 di ordine 2, 20 di ordine 3, 24 di ordine 5;
- assenza di elementi di ordine 30 o 60.

Il test verifica la struttura astratta di \(A_5\), non genera coordinate cartesiane del pallone né dimostra una corrispondenza tra ogni vertice e un fotone o uno stato fisico. La biiezione vertici–gruppo segue invece dalla transitività sui 60 vertici e dall'ordine 60 del gruppo.

## 6. Conseguenza per Q6

La relazione \(60+4=64\) può essere registrata come possibile confronto numerico con Q6, ma non è una decomposizione canonica del cubo \(Q_6\), né identifica i quattro stati con coordinate 3+1. La partizione Q6 già adottata,
\[
64=1+7+7+49,
\]
resta distinta. Qualsiasi mappa fra il torsore \(A_5\), il rivestimento \(2I\), il pallone e Q6 richiede una definizione esplicita e test di equivarianza/iniettività/suriettività.

## 7. Registro epistemico

- **EXACT_GROUP_THEORY:** \(G\cong A_5\), azione semplicemente transitiva sui 60 vertici, \(|2I|=120\), doppio rivestimento spinoriale.
- **EXACT_BY_CONSTRUCTION:** 60 incrementi di 12° coprono 720° e danno \(U_{30}=-I\), \(U_{60}=I\).
- **OPEN:** interpretazione fisica della discretizzazione da 12°, associazione temporale con i momenti medievali, mappa a Q6 e dinamica del pallone.
