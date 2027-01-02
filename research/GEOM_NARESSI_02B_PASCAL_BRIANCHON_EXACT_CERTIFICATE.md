# GEOM-NARESSI-02B — Pascal–Brianchon: certificato simbolico esatto

## Scopo e ipotesi

Questo dossier certifica la collinearità di Pascal in coordinate omogenee per la conica
\[
\mathcal C: XZ-Y^2=0,\qquad A(t)=[1:t:t^2].
\]
Il campo è commutativo. Per la parte di polarità/Brianchon si assume inoltre
\(\operatorname{char}(F)\ne2\), così la conica ha polarità simmetrica non degenere
nella convenzione del dossier GEOM-NARESSI-02A.

La prova algebrica di Pascal qui sotto usa soltanto somme e prodotti nel campo; non
usa una metrica né un'identificazione con Q6.

## 1. Corde

Per due parametri distinti \(u,v\), la corda è
\[
L_{uv}:uvX-(u+v)Y+Z=0.
\]
Il suo vettore di coefficienti è \(\ell(u,v)=(uv,-u-v,1)\).
L'intersezione di due rette è rappresentata dal prodotto vettoriale dei loro vettori
di coefficienti, operazione lecita perché il campo è commutativo.

Poniamo
\[
P_1=L_{t_1t_2}\cap L_{t_4t_5},\quad
P_2=L_{t_2t_3}\cap L_{t_5t_6},\quad
P_3=L_{t_3t_4}\cap L_{t_6t_1}.
\]

## 2. Coordinate omogenee esplicite

Scegliendo il prodotto vettoriale nell'ordine indicato, otteniamo:
\[
\begin{aligned}
P_1={}&[t_4+t_5-t_1-t_2:\
& t_4t_5-t_1t_2:\
& t_1t_2(t_1+t_2-t_4-t_5)+t_4t_5(t_1+t_2)], 
\end{aligned}
\]
equivalentemente, per l'ultima coordinata,
\[
(P_1)_Z=-t_1t_2(t_4+t_5)+t_4t_5(t_1+t_2).
\]
Analogamente,
\[
\begin{aligned}
P_2={}&[t_5+t_6-t_2-t_3:\
& t_5t_6-t_2t_3:\
&-t_2t_3(t_5+t_6)+t_5t_6(t_2+t_3)],\\
P_3={}&[t_1-t_3-t_4+t_6:\
& t_1t_6-t_3t_4:\
& t_1t_6(t_3+t_4)-t_3t_4(t_1+t_6)].
\end{aligned}
\]

Le terne sono non nulle quando i rispettivi lati opposti sono distinti; per sei
parametri distinti sulla conica non degenere, nessuna retta contiene tre punti della
conica, quindi le due corde disgiunte che definiscono ciascun \(P_i\) sono distinte.

## 3. Identità determinantal

Sia \(N\) la matrice le cui righe sono le tre terne omogenee:
\[
N=\begin{pmatrix}
(P_1)_X&(P_1)_Y&(P_1)_Z\\
(P_2)_X&(P_2)_Y&(P_2)_Z\\
(P_3)_X&(P_3)_Y&(P_3)_Z
\end{pmatrix}.
\]
La sostituzione delle coordinate esplicite dà l'identità polinomiale
\[
\boxed{\det N\equiv0\in\mathbb Z[t_1,t_2,t_3,t_4,t_5,t_6].}
\]
Il certificato riproducibile è lo script
\texttt{scripts/audit_naressi_02b_pascal.py}: costruisce le tre corde,
calcola i prodotti vettoriali simbolici e verifica esattamente che il determinante
espanso sia il polinomio nullo. Non usa campioni numerici né aritmetica floating point.

Quindi \(\operatorname{rank}N\le2\), e i tre punti \(P_1,P_2,P_3\) sono
collineari. Questo è il teorema di Pascal per sei punti distinti della conica nella
carta affine scelta.

## 4. Parametro all'infinito e casi degeneri

La parametrizzazione completa è
\[
\nu([s:t])=[s^2:st:t^2].
\]
La corda fra \(\nu([s:t])\) e \(\nu([u:v])\) è
\[
tvX-(sv+tu)Y+suZ=0.
\]
Questa formula comprende il parametro infinito. Su un campo infinito, una
trasformazione proiettiva della retta dei parametri può scegliere un punto
all'infinito che non coincida con nessuno dei sei parametri distinti; la trasformazione
indotta sulla conica preserva incidenza e collinearità. Pertanto la prova nella carta
finita dimostra il caso proiettivo completo.

Se alcuni dei sei punti coincidono, la configurazione è limite/degenerata e alcune
intersezioni di lati possono non essere definite come intersezioni di rette distinte.
Non si dichiara qui un teorema degenerato senza specificare la convenzione di limite
o la configurazione tangenziale appropriata.

## 5. Brianchon per dualità

Per \(\operatorname{char}(F)\ne2\), la matrice della polarità è
\[
M=\begin{pmatrix}0&0&1/2\\0&-1&0\\1/2&0&0\end{pmatrix},
\qquad \det M=1/4\ne0.
\]
La reciprocità polare trasforma la collinearità di tre punti in concorrenza delle
tre rette polari. Sei punti distinti della conica diventano sei tangenti; i lati
dell'esagono circoscritto sono tali tangenti e i vertici consecutivi sono le loro
intersezioni. Le tre rette polari dei punti di Pascal diventano le diagonali principali
che congiungono i vertici opposti dell'esagono circoscritto. Sono dunque concorrenti.

Questo è Brianchon, ottenuto come duale proiettivo di Pascal. La prova non afferma
che un esagono arbitrario sia circoscritto: i sei lati devono essere tangenti alla
stessa conica.

## 6. Stato epistemico e limiti

- **EXACT_CERTIFICATE:** coordinate dei tre punti ottenute da prodotti vettoriali.
- **EXACT_CERTIFICATE:** identità simbolica \(\det N=0\), verificata dallo script.
- **PROVED:** Pascal per sei punti distinti della conica, con estensione proiettiva al parametro infinito.
- **PROVED:** Brianchon per dualità, sotto la non-degenerazione della polarità.
- **OPEN / fuori ambito:** costruzione sintetica a partire dai soli assiomi di Hilbert;
  trattamento sistematico delle configurazioni degeneri con punti coincidenti;
  interpretazione della conica come parte della futura costruzione sferica/Vesica.

## Riproduzione

\`python scripts/audit_naressi_02b_pascal.py\`

Dipendenza: SymPy. Tutti i coefficienti sono interi e il controllo è esatto.
