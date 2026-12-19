# Operatori marginali e settore misto 1+7+7+49 in Q6

## Scopo

Formalizzare e verificare la decomposizione del prodotto
\(Q_6=T\times T\), con \(T=\{0,\ldots,7\}\), mediante due operatori
di media marginale. Il test chiarisce cosa segue dall'algebra del prodotto
e cosa **non** segue ancora in termini di ottica biologica.

## Spazio e decomposizione

Sia
\[
\mathcal H=\mathbb R^8\otimes\mathbb R^8
\]
con prodotto scalare euclideo e
\[
\mathbb R^8=\langle\mathbf1\rangle\oplus V_7,
\qquad
V_7=\{x\in\mathbb R^8:\sum_i x_i=0\}.
\]
Allora
\[
\mathcal H=
(\langle\mathbf1\rangle\otimes\langle\mathbf1\rangle)
\oplus(V_7\otimes\langle\mathbf1\rangle)
\oplus(\langle\mathbf1\rangle\otimes V_7)
\oplus(V_7\otimes V_7),
\]
con dimensioni \(1+7+7+49=64\).

## Proiettori marginali

Sia \(J=\frac18\mathbf1\mathbf1^T\), il proiettore ortogonale sulle
costanti in \(\mathbb R^8\). Definiamo
\[
E_L=I_8\otimes J,\qquad E_R=J\otimes I_8,
\qquad P_0=J\otimes J.
\]
Per \(f:T\times T\to\mathbb R\), nella convenzione di indicizzazione
\((a,b)\):
\[
(E_Lf)(a,b)=\frac18\sum_{j=0}^7f(a,j),\qquad
(E_Rf)(a,b)=\frac18\sum_{i=0}^7f(i,b).
\]
Sono proiettori ortogonali, commutano e soddisfano
\[
E_LE_R=E_RE_L=P_0.
\]

## Differenza marginale e spettro

Poniamo \(D=E_L-E_R\) e \(H=D^TD\). Poiché i proiettori sono
autoaggiunti e commutanti,
\[
H=E_L+E_R-2P_0.
\]
La sua azione sui quattro addendi della decomposizione è:

| Sottospazio | Dimensione | Autovalore di \(H\) |
|---|---:|---:|
| Costanti | 1 | 0 |
| \(V_7\otimes\langle\mathbf1\rangle\) | 7 | 1 |
| \(\langle\mathbf1\rangle\otimes V_7\) | 7 | 1 |
| \(V_7\otimes V_7\) | 49 | 0 |

Pertanto
\[
\operatorname{Spec}(H)=\{0^{(50)},1^{(14)}\},\qquad
\operatorname{rank}(D)=\operatorname{rank}(H)=14.
\]
In particolare,
\[
\ker D=
(\langle\mathbf1\rangle\otimes\langle\mathbf1\rangle)
\oplus(V_7\otimes V_7).
\]

## Proiettore misto

Definiamo
\[
M=(I-E_L)(I-E_R).
\]
Dalla commutatività segue che \(M\) è un proiettore ortogonale e
\[
M=P_{V_7}\otimes P_{V_7},\qquad
\operatorname{rank}(M)=49.
\]
Il suo spettro è
\[
\operatorname{Spec}(M)=\{0^{(15)},1^{(49)}\}.
\]
Quindi i 49 modi misti sono precisamente la componente a somma nulla
rispetto a entrambi i fattori; vengono annullati da entrambe le medie
marginali. Non sono “49 disparità ottiche” per definizione.

## Osservazione congiunta

Per l'applicazione \(Af=(E_Lf,E_Rf)\), l'operatore normale è
\[
A^*A=E_L+E_R.
\]
Il suo spettro è
\[
\operatorname{Spec}(A^*A)=\{0^{(49)},1^{(14)},2^{(1)}\}.
\]
Il modo costante è contato da entrambe le marginali; i due settori puri
sono visti da una marginale ciascuno; il settore misto è nel nucleo.

## Confine interpretativo: Q6 e stereoscopia

Questa costruzione è un certificato algebrico sullo spazio prodotto
\(T\times T\). Gli operatori \(E_L,E_R\) sono **medie marginali**, non
matrici di camera prospettica, non mappe retiniche calibrate e non modelli
della fusione nell'area di Panum.

La geometria stereoscopica richiede invece due mappe di proiezione
calibrate \(\Pi_L,\Pi_R:\mathbb R^3\to\mathbb R^2\), corrispondenze
fra punti immagine e una procedura di triangolazione. Il ponte fra queste
mappe continue e gli operatori discreti Q6 resta da costruire: in
particolare, non è dimostrato che il settore misto di dimensione 49
coincida con il segnale di disparità o con la stereopsi.

La relazione con la vesica piscis è quindi, allo stato attuale, una
motivazione geometrica e non un'identificazione dimostrata.

## Risultati e stato

- **EXACT_CERTIFICATE:** decomposizione ortogonale \(1+7+7+49\).
- **EXACT_CERTIFICATE:** identità dei proiettori, commutatività e rango 49 di \(M\).
- **EXACT_CERTIFICATE:** spettri di \(H\), \(M\) e \(A^*A\).
- **OPEN:** identificazione di \(E_L,E_R\) con operatori ottici fisiologici.
- **OPEN:** costruzione e verifica di proiezioni prospettiche discrete su Q6.
- **OPEN:** relazione quantitativa con Panum, disparità retinica e vesica.

## Riproducibilità

Eseguire:

~~~bash
python3 scripts/audit_q6_product_marginal_projectors.py
~~~

Lo script genera il file JSON Q6_PRODUCT_MARGINAL_PROJECTORS.json e fallisce
se una delle identità o molteplicità spettrali attese non è verificata.
