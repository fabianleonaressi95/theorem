# Specifica matematica del generatore delle matrici Q6

Questa nota esplicita in linguaggio matematico ciò che il programma Python costruisce. Il codice non introduce operatori empirici: enumera le celle del cubo, applica le formule di cobordo e usa il prodotto esterno dell'algebra di Grassmann.

## 1. Codifica delle celle

Si identifica l'insieme dei vertici con
\[
V=\{0,1\}^6.
\]
Il codice intero di \(v=(v_1,\ldots,v_6)\) è
\[
\nu(v)=\sum_{i=1}^{6}v_i2^{i-1}.
\]
Le coordinate del codice sono quindi ordinate dal bit meno significativo al più significativo. Per un insieme crescente \(I\subseteq\{1,\ldots,6\}\), la cella \((v,I)\) esiste se \(v_i=0\) per ogni \(i\in I\). Essa è il cubo ottenuto facendo variare le coordinate in \(I\), mantenendo fisse le altre.

Le basi cellulari sono ordinate per codice intero crescente e, a parità di vertice, per tupla crescente degli indici di direzione. Ne segue
\[
\#C_0=64,\quad \#C_1=6\cdot2^5=192,\quad
\#C_2=\binom62 2^4=240,\quad
\#C_3=\binom63 2^3=160.
\]

## 2. Definizione dei cobordi

Si orienta la cella \((v,\{i_1<\cdots<i_k\})\) con l'orientazione
\(e_{i_1}\wedge\cdots\wedge e_{i_k}\). Le matrici sono quelle dell'operatore di cobordo, scritto nelle basi cellulari duali.

Per una funzione \(f\in C^0\):
\[
(D_0f)(v,i)=f(v+e_i)-f(v).
\]
Per un 1-cochain \(\alpha\):
\[
(D_1\alpha)(v,i,j)=
\alpha(v+e_i,j)-\alpha(v,j)
-\alpha(v+e_j,i)+\alpha(v,i).
\]
Per un 2-cochain \(\beta\):
\[
\begin{aligned}
(D_2\beta)(v,i,j,k)={}&
\beta(v+e_i,j,k)-\beta(v,j,k)\\
&-\beta(v+e_j,i,k)+\beta(v,i,k)\\
&+\beta(v+e_k,i,j)-\beta(v,i,j).
\end{aligned}
\]
Queste formule determinano ogni elemento delle matrici senza scelte numeriche. Le identità
\[
D_1D_0=0,\qquad D_2D_1=0
\]
sono la traduzione matriciale di \(d^2=0\).

## 3. Laplaciani discreti

Con il prodotto scalare euclideo standard sulle basi cellulari, l'aggiunto di una matrice è la sua trasposta. Pertanto:
\[
\Delta_0=D_0^{\mathsf T}D_0,
\qquad
\Delta_1=D_0D_0^{\mathsf T}+D_1^{\mathsf T}D_1.
\]
Sul 2-scheletro, non essendoci 3-celle, il Laplaciano in grado 2 è
\[
\Delta_2^{(2)}=D_1D_1^{\mathsf T}.
\]
Nel complesso cubico che include le 3-celle, invece,
\[
\Delta_2^{(3)}=D_1D_1^{\mathsf T}+D_2^{\mathsf T}D_2.
\]
Il secondo addendo è il contributo delle 3-celle; non può essere inserito nel Laplaciano del 2-scheletro.

## 4. Algebra esterna e mappe di Lefschetz sul toro

Si usa
\[
H^*(T^6;\mathbb Q)\cong\Lambda^*(a_1,\ldots,a_6),\qquad
\omega=a_1\wedge a_2+a_3\wedge a_4+a_5\wedge a_6.
\]
La base di \(\Lambda^k\) è indicizzata dai sottoinsiemi crescenti
\(I=(i_1<\cdots<i_k)\), con monomio \(a_I=a_{i_1}\wedge\cdots\wedge a_{i_k}\).

Il prodotto di due monomi di base è nullo se hanno un indice in comune. Altrimenti:
\[
a_I\wedge a_J=(-1)^{N(I,J)}a_{\operatorname{sort}(I\cup J)},
\quad
N(I,J)=\#\{(i,j)\in I\times J:i>j\}.
\]
Questo è esattamente il segno di Koszul implementato dalla funzione di prodotto esterno.

Posto \(L(x)=\omega\wedge x\), il generatore costruisce, per ogni \(k=0,1,2,3\), la matrice di
\[
L^{3-k}:H^k(T^6;\mathbb Q)\longrightarrow H^{6-k}(T^6;\mathbb Q).
\]
Le dimensioni delle basi sono \(\binom6k\) e \(\binom6{6-k}\). L'invertibilità è certificata dal rango pieno e dai determinanti riportati nel JSON.

## 5. Che cosa certifica il programma

Con aritmetica esatta su interi e razionali, il controllo verifica:
\[
\operatorname{rank}D_0=63,\quad
\operatorname{rank}D_1=129,\quad
\operatorname{rank}D_2=111,
\]
oltre alle due identità di complesso. Quindi
\[
b_2(Q_6^{(2)})=240-129=111,
\]
mentre il contributo delle 3-celle rende
\[
b_2(Q_6^{(3)})=240-129-111=0.
\]
Qui \(Q_6^{(3)}\) indica il 3-scheletro: il calcolo stabilisce già l'annullamento di \(H^2\); non pretende di certificare i gruppi in gradi superiori.

Per il toro, i determinanti delle quattro mappe sono rispettivamente
\[
6,\quad64,\quad-2,\quad1.
\]
Sono certificati di Hard Lefschetz per \(T^6\), non per la coomologia ordinaria del 2-scheletro.

Il programma costruisce anche i quattro Laplaciani indicati sopra e li esporta come CSV. La loro presenza nell'artefatto rende esplicito il passaggio dalle matrici di cobordo agli operatori di Hodge.

## 6. Limiti dichiarati

Il generatore non certifica:
- Hard Lefschetz ordinario per \(Q_6^{(2)}\);
- le firme di Hodge–Riemann degli anelli barycentrici nei casi ancora aperti;
- lo stabilizzatore T217 con azione esterna segnata esaustiva;
- una struttura di coomologia d'intersezione finché non sia fissata la stratificazione pertinente.
