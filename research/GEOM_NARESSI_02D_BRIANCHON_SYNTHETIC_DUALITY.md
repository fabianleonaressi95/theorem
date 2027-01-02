# GEOM-NARESSI-02D — Brianchon sintetico: quadrangolo, armonicità e dualità

## 1. Obiettivo e ipotesi

Sia \(\Pi\) un piano proiettivo su un campo commutativo \(K\), con
\(\operatorname{char}K\ne 2\), e sia \(\mathcal C\) una conica non degenere.
Siano \(\tau_1,\ldots,\tau_6\) sei tangenti distinte a \(\mathcal C\), in
posizione non degenere. Poniamo
\[
V_i=\tau_i\cap\tau_{i+1},\qquad
d_1=V_1V_4,\quad d_2=V_2V_5,\quad d_3=V_3V_6
\]
con indici modulo 6.

Vogliamo dimostrare sinteticamente che \(d_1,d_2,d_3\) sono concorrenti.
La dimostrazione qui formalizzata è la duale proiettiva di Pascal. Non si
pretende ancora di derivare tutta la teoria della conica dai soli assiomi
originari di Hilbert.

## 2. Quarto armonico dal quadrangolo completo

Siano \(A,B,C\) tre punti distinti di una retta \(r\), sia \(P\notin r\), e
si scelga \(Q\in PC\), con \(Q\ne P,C\). Si costruiscano
\[
R=(QA)\cap(PB),\qquad S=(QB)\cap(PA),\qquad H=(RS)\cap r.
\]
La configurazione del quadrangolo completo dà
\[
(A,B;C,H)=-1.
\]
Quindi \(H\) è il coniugato armonico di \(C\) rispetto ad \(A,B\).
La costruzione usa soltanto incidenza e unicità delle intersezioni.
L'ordine dei punti sulla retta non entra nella definizione.

**Avvertenza:** il punto ausiliario \(Q\) è essenziale. Non va sostituito
direttamente con \(C\).

## 3. Polarità e costruzione mediante secanti

Per una conica non degenere è associata una polarità. Indichiamo con \(p(P)\)
la polare del punto \(P\). La legge di reciprocità di La Hire è
\[
Q\in p(P)\quad\Longleftrightarrow\quad P\in p(Q).
\]

Una costruzione della polare di \(P\), quando si scelgono due secanti distinte
per \(P\), è la seguente. Siano
\[
AB,\ DE
\]
due secanti della conica passanti per \(P\), con \(A,B,D,E\in\mathcal C\).
Siano \(\tau_A,\tau_B,\tau_D,\tau_E\) le tangenti nei quattro punti e si
definiscano
\[
T_{AB}=\tau_A\cap\tau_B,\qquad
T_{DE}=\tau_D\cap\tau_E.
\]
Il punto \(T_{AB}\) è il polo della corda \(AB\), e \(T_{DE}\) è il polo
della corda \(DE\). Poiché \(P\in AB\) e \(P\in DE\), La Hire implica
\[
T_{AB}\in p(P),\qquad T_{DE}\in p(P).
\]
Se i due punti sono distinti,
\[
\boxed{p(P)=T_{AB}T_{DE}.}
\]
La stessa argomentazione mostra l'indipendenza dalla scelta delle due
secanti: ogni polo di una corda passante per \(P\) appartiene alla medesima
polare \(p(P)\). Questa costruzione è la realizzazione per incidenza della
polarità; la caratterizzazione armonica è la sua descrizione intrinseca
tramite il quadrangolo completo.

La reciprocità può essere controllata nel modello normalizzato
\[
\mathcal C:\ XZ-Y^2=0,\qquad
M=\begin{pmatrix}0&0&1/2\\0&-1&0\\1/2&0&0\end{pmatrix}.
\]
Per vettori omogenei \(P,Q\), \(Q\in p(P)\) equivale a \(Q^TMP=0\).
Poiché \(M=M^T\), ciò equivale a \(P^TMQ=0\), cioè \(P\in p(Q)\).
Questo controllo coordinale è una verifica esatta nel modello; non viene
spacciato per una derivazione assiomatica indipendente della polarità.

## 4. Passaggio al piano duale

Nel piano duale \(\Pi^*\):
- ogni retta \(\tau_i\) di \(\Pi\) è un punto \(T_i^*\);
- ogni punto \(V_i\) di \(\Pi\) è una retta \(V_i^*\);
- l'incidenza è preservata.

Poiché \(\tau_i\) sono tangenti a \(\mathcal C\), i punti \(T_i^*\) appartengono
alla conica duale \(\mathcal C^*\). Inoltre, da
\(V_i=\tau_i\cap\tau_{i+1}\) segue che \(V_i^*\) è la retta
\(T_i^*T_{i+1}^*\).

Applichiamo Pascal all'esagono duale
\(T_1^*T_2^*\cdots T_6^*\) inscritto in \(\mathcal C^*\). I tre punti di
Pascal sono
\[
\begin{aligned}
X_1^*&=V_1^*\cap V_4^*,\\
X_2^*&=V_2^*\cap V_5^*,\\
X_3^*&=V_3^*\cap V_6^*.
\end{aligned}
\]
Per definizione di dualità, l'intersezione \(V_1^*\cap V_4^*\) è il punto
duale della retta \(V_1V_4=d_1\); analogamente \(X_2^*=d_2^*\) e
\(X_3^*=d_3^*\).

Pascal afferma che \(X_1^*,X_2^*,X_3^*\) sono allineati. La retta duale
comune corrisponde a un punto \(C\in\Pi\). L'incidenza duale si traduce in
\[
C\in d_1,\qquad C\in d_2,\qquad C\in d_3.
\]
Pertanto
\[
\boxed{d_1,d_2,d_3\text{ sono concorrenti}.}
\]
Questo è il teorema di Brianchon.

## 5. Che cosa è stato dimostrato e che cosa resta aperto

- **PROVED (condizionale al teorema di Pascal):** Brianchon segue da Pascal
  applicato alla conica duale, per dualità proiettiva.
- **PROVED:** il quarto armonico è costruibile con il quadrangolo completo
  mediante la costruzione del §2.
- **PROVED nel modello normalizzato:** la reciprocità di La Hire segue dalla
  simmetria della matrice della polarità.
- **PROVED sotto la polarità standard della conica:** la costruzione della
  polare mediante due secanti è indipendente dalla scelta, per La Hire.
- **OPEN:** derivare la polarità e La Hire esclusivamente dagli assiomi
  d'incidenza e ordine di Hilbert, esplicitando ogni lemma armonico.
- **OPEN:** una dimostrazione interamente sintetica di Pascal a partire
  dall'apparato assiomatico Hilbert fissato nel dossier 01.
- **OPEN:** il trattamento separato della caratteristica 2 e delle
  configurazioni degeneri.

## 6. Collegamento con i certificati 02B–02C

Il dossier 02B certifica simbolicamente la collinearità di Pascal sulla
conica normalizzata. Il dossier 02C certifica le formule delle diagonali
principali, la loro proporzionalità alle polari dei punti di Pascal e il
determinante identicamente nullo. Il presente dossier fornisce la lettura
sintetica proiettiva di quel risultato: la concorrenza è la collinearità
nel piano duale.

La prova duale non sostituisce la certificazione simbolica: ne chiarisce
la ragione geometrica. Viceversa, il certificato simbolico non sostituisce
la derivazione assiomatica ancora aperta.
