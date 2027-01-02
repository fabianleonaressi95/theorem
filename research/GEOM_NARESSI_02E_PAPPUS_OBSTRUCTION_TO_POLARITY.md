# GEOM-NARESSI-02E — Difetto di Pappo come ostruzione alla conica e alla polarità

## 1. Scopo

Questo dossier collega il residuo non commutativo di Pappo alla costruzione della
conica e della polarità usate in GEOM-NARESSI-02B/02C/02D.

La conclusione è circoscritta ma forte: nella convenzione di coordinate destre
fissata in GEOM-NARESSI-02B (PR #2041), l'equazione commutativa
\[
XZ-Y^2=0
\]
non definisce in generale un luogo di punti del piano proiettivo su un corpo
con divisione non commutativo. La sua mancata invarianza rispetto ai
rappresentanti omogenei è controllata esattamente da un commutatore.

Non si conclude che ogni possibile teoria di coniche o ogni possibile
polarità su un piano non commutativo sia impossibile. Si dimostra che la
conica quadratica commutativa qui adottata non si estende automaticamente
alla convenzione destra non commutativa.

## 2. Convenzione e difetto di Pappo

Sia \(K\) un corpo con divisione. I punti sono rette vettoriali destre di
\(K^3\): una colonna \(x\ne0\) rappresenta lo stesso punto di \(x\lambda\)
per ogni \(\lambda\in K^\times\).

Nel riferimento fissato in GEOM-NARESSI-01G/01H e ripreso da GEOM-NARESSI-02B,
il residuo dell'ultima incidenza di Pappo è
\[
\boxed{\Delta_P(a,b)=ab-ba.}
\]
L'incidenza richiesta si verifica se e solo se \(\Delta_P(a,b)=0\).

Per \(K=\mathbb H\), \(a=i\), \(b=j\):
\[
ij=k,\qquad ji=-k,\qquad
\boxed{\Delta_P(i,j)=2k\ne0.}
\]
È un witness esatto di non-pappianità del piano desarguesiano quaternionico.

## 3. Test di buona definizione della conica

Consideriamo la forma usata nei dossier commutativi:
\[
F(X,Y,Z)=XZ-Y^2.
\]
Nel piano proiettivo destro, un'equazione omogenea deve avere una proprietà
essenziale: se \(x\) rappresenta un punto appartenente al luogo, allora
anche \(x\lambda\) deve rappresentare un punto appartenente al luogo per
ogni \(\lambda\ne0\).

Prendiamo, per \(a\in K^\times\), il vettore
\[
x_a=(1,a,a^2)^T.
\]
Con il rappresentante scritto,
\[
F(x_a)=1\cdot a^2-a^2=0.
\]
Ma lo stesso punto è rappresentato da
\[
x_a\lambda=(\lambda,a\lambda,a^2\lambda)^T.
\]
Valutando la stessa espressione:
\[
\begin{aligned}
F(x_a\lambda)
&=\lambda a^2\lambda-(a\lambda)(a\lambda)\\
&=(\lambda a-a\lambda)a\lambda\\
&=-\Delta_P(a,\lambda)\,a\lambda.
\end{aligned}
\]
Poiché \(a,\lambda\) sono non nulli e \(K\) è un corpo con divisione,
\(a\lambda\ne0\). Dunque
\[
F(x_a\lambda)=0
\quad\Longleftrightarrow\quad
a\lambda=\lambda a.
\]

Ne segue il risultato:

**Teorema 02E.1 — Ostacolo di Pappo alla conica quadratica standard.**

La condizione \(XZ-Y^2=0\), interpretata con la convenzione di coordinate
destre sopra fissata, è invariante rispetto a tutti i cambi di rappresentante
omogeneo se \(K\) è commutativo. Se \(K\) è non commutativo, esistono
\(a,\lambda\ne0\) per cui un rappresentante soddisfa l'equazione e un altro
rappresentante dello stesso punto non la soddisfa.

**Dimostrazione.** Se \(K\) è commutativo, \(F(x\lambda)=F(x)\lambda^2\),
quindi lo zero è preservato. Se \(K\) è non commutativo, scegliamo
\(a,\lambda\) con \(a\lambda\ne\lambda a\). La formula precedente dà
\(F(x_a)=0\) ma \(F(x_a\lambda)\ne0\). \(\square\)

Quindi, per questa forma e questa convenzione, la buona definizione
proiettiva per tutti i rappresentanti equivale alla commutatività di \(K\),
ossia alla condizione di Pappo nel piano desarguesiano coordinatizzato.

## 4. Certificato quaternionico esplicito

Poniamo \(a=i\), \(\lambda=j\). Il punto
\[
x=(1,i,-1)^T
\]
soddisfa
\[
F(x)=1\cdot(-1)-i^2=-1-(-1)=0.
\]
Lo stesso punto proiettivo è rappresentato da
\[
xj=(j,ij,-j)^T=(j,k,-j)^T.
\]
Per questo rappresentante:
\[
F(xj)=j(-j)-k^2=1-(-1)=\boxed{2\ne0}.
\]
Il cambiamento di rappresentante ha quindi trasformato un'equazione
soddisfatta in una non soddisfatta, senza cambiare il punto proiettivo.

La quantità che controlla il salto è il commutatore:
\[
\Delta_P(i,j)=ij-ji=2k,
\]
e infatti
\[
F(xj)=-\Delta_P(i,j)\,ij=-2k^2=2.
\]

Questo è un **EXACT_CERTIFICATE** del difetto di omogeneità proiettiva,
non un'approssimazione numerica.

## 5. Ostacolo alla polarizzazione simmetrica

Nel caso commutativo la forma quadratica si polarizza mediante
\[
B(P,Q)=\frac{p_1q_3+p_3q_1}{2}-p_2q_2.
\]
Essa è simmetrica e conduce alla matrice
\[
M=\begin{pmatrix}
0&0&1/2\\
0&-1&0\\
1/2&0&0
\end{pmatrix}.
\]
La simmetria è ciò che permette la reciprocità di La Hire:
\(Q\in p(P)\iff P\in p(Q)\).

Su \(\mathbb H\), la stessa espressione non è simmetrica in generale.
Per esempio, prendiamo
\[
P=(1,i,1)^T,\qquad Q=(2k,j,0)^T.
\]
Allora
\[
\begin{aligned}
B(P,Q)&=\frac{2k}{2}-ij=k-k=0,\\
B(Q,P)&=\frac{2k}{2}-ji=k-(-k)=2k\ne0.
\end{aligned}
\]
Questo è un witness esatto dell'asimmetria della formula bilineare
commutativa quando si sostituiscono coordinate quaternioniche.

**Precisazione logica:** poiché la forma quadratica standard non è
rappresentante-invariante, questa espressione non definisce da sola una
polarità proiettiva quaternionica. Il calcolo mostra il fallimento della
formula candidata e della sua simmetria; non va presentato come una
polarità quaternionica già ben definita che violerebbe La Hire.

## 6. Conseguenza per Brianchon

La dimostrazione di GEOM-NARESSI-02D è valida nel quadro dichiarato:
campo commutativo, conica non degenere, polarità standard e dualità
proiettiva. In tale quadro Pascal sulla conica duale implica Brianchon.

Il witness di Pappo individua il limite dell'estensione automatica:
nel piano quaternionico desarguesiano non si può importare senza modifiche
la conica \(XZ-Y^2=0\), la matrice simmetrica \(M\), o la polarità ottenuta
da quella forma. Prima di formulare un Brianchon non commutativo occorre
specificare una nozione di conica e una polarità che siano ben definite
sulle classi proiettive e verificarne la reciprocità.

Pertanto:
- **PROVED:** Brianchon nel quadro commutativo dei dossier 02B–02D.
- **EXACT_CERTIFICATE:** \(\Delta_P(i,j)=2k\ne0\) nel piano quaternionico.
- **EXACT_CERTIFICATE:** la forma \(XZ-Y^2\) cambia valore di zero sotto
  il riscalamento destro \(x\mapsto xj\) del punto \([1:i:-1]\).
- **PROVED:** per la famiglia \(x_a=(1,a,a^2)\), l'invarianza del suo
  annullamento sotto ogni riscalamento destro equivale alla commutatività.
- **EXACT_CERTIFICATE:** la polarizzazione commutativa candidata è
  asimmetrica sui due vettori quaternionici espliciti del §5.
- **OPEN:** classificare forme quadratiche/polarità proiettivamente ben
  definite su piani desarguesiani non commutativi e stabilire quali
  versioni del teorema di Brianchon sopravvivano.

## 7. Sintesi fondazionale

La catena che ora possiamo sostenere è
\[
\text{Pappo}
\Longleftrightarrow
\text{commutatività del corpo coordinatizzante}
\Longleftrightarrow
\text{buona definizione proiettiva di }XZ-Y^2
\]
dove l'ultima equivalenza è riferita precisamente alla famiglia di punti
\((1,a,a^2)\), alla convenzione destra e alla forma quadratica qui fissata.

Il difetto
\[
\Delta_P(a,\lambda)=a\lambda-\lambda a
\]
non è ancora un angolo, un'area orientata o un tensore canonico. È
un'ostruzione algebrica esatta che impedisce a questa particolare
costruzione commutativa di scendere al quoziente proiettivo non commutativo.

## Riferimenti interni

- GEOM-NARESSI-01G/01H, PR #2037: configurazione di Pappo e commutatore.
- GEOM-NARESSI-02B, PR #2041: covarianza e convenzione di coordinate destre.
- GEOM-NARESSI-02B/02C/02D, PR #2039: Pascal, Brianchon e dualità sintetica.
