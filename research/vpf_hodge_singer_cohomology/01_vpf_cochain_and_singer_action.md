# VPF: complesso hodgeano, 13 classi di coomologia e azione di Singer

**Stato:** costruzione algebrica esatta nel modello definito qui; verifica automatica/CI non ancora eseguita.  
**Classificazione epistemica:** PROVED (identità lineari e dimensioni, sotto le ipotesi dichiarate); OPEN (equivarianza cellulare cubica naturale).

## 1. Convenzioni e dati

Si considera il cubo (Q_6), con 64 vertici, 192 spigoli e 240 quadrati. Siano

- (B_6\in\mathbb R^{192\times64}) la matrice di incidenza orientata vertice-spigolo;
- (L_6=B_6^TB_6=6I-A_6) il Laplaciano del grafo cubico;
- (P\in\{0,1\}^{64\times7}) la matrice che seleziona le sette fibre non nulle della mappa (A(u,v)=u+v\in\mathbb F_2^3), replicando ciascun punto su una fibra di cardinalità 8;
- (M\in\{0,1\}^{7\times7}) la matrice d'incidenza Fano, con righe indicizzate dai sette punti e colonne dalle sette rette;
- (N=PM\in\{0,1\}^{64\times7});
- (B_7\in\mathbb R^{7\times7}) la matrice d'incidenza orientata del ciclo (C_7), con (B_7^TB_7=L_7).

Le identità di fibra sono
\[
P^TP=8I_7,\qquad P^T\mathbf1_{64}=8\mathbf1_7,
\qquad N^T\mathbf1_{64}=24\mathbf1_7.
\]

La fibra nulla di (A) è esclusa da (P): non è uno degli oggetti-punto del piano di Fano.

## 2. Complesso di cochain VPF

Per pesi \(\lambda,\mu,\nu\geq0\), poniamo
\[
C^0_{VPF}=\mathbb R^{64},\qquad
C^1_{VPF}=\mathbb R^{192}\oplus\mathbb R^7_F\oplus\mathbb R^7_C,
\qquad C^2_{VPF}=\mathbb R^{240}.
\]

Il primo cobordo è
\[
d_0^{VPF}f=
\begin{pmatrix}
\sqrt\lambda B_6f\\
\sqrt\mu N^Tf\\
\sqrt\nu B_7P^Tf
\end{pmatrix}.
\]

Il secondo cobordo agisce solo sulla componente cubica:
\[
d_1^{VPF}(e,a,b)=d_1^Q(e),
\]
dove (d_1^Q) è il cobordo cubico spigoli-quadrati. Poiché (d_1^QB_6=0),
\[
d_1^{VPF}d_0^{VPF}=0.
\]
Si ottiene dunque un complesso di cochain finito-dimensionale.

### Laplaciano di grado zero

\[
\begin{aligned}
\Delta_0^{VPF}
&=(d_0^{VPF})^*d_0^{VPF}\\
&=\lambda B_6^TB_6+\mu NN^T+\nu PB_7^TB_7P^T\\
&=\boxed{\lambda L_6+\mu NN^T+\nu PL_7P^T}
=H_{VPF}.
\end{aligned}
\]

Pertanto l'operatore energetico VPF è esattamente il Laplaciano hodgeano di grado zero di questo complesso esteso.

Gli altri Laplaciani sono
\[
\Delta_1=d_0d_0^*+d_1^*d_1,\qquad
\Delta_2=d_1d_1^*.
\]
Sono simmetrici e semidefiniti positivi. In dimensione finita, i nuclei dei Laplaciani rappresentano le classi di coomologia.

**Precisazione:** questo è un complesso esteso con canali ausiliari Fano e circolare; non è il solo complesso cellulare di (Q_6).

## 3. Nucleo e numeri di Betti

Assumiamo
\[
\lambda>0,\qquad\mu>0,\qquad\nu\geq0.
\]
Se \(\Delta_0f=0\), allora
\[
0=\langle\Delta_0f,f\rangle
=\lambda\|B_6f\|^2+\mu\|N^Tf\|^2+\nu\|B_7P^Tf\|^2.
\]
Da (B_6f=0) e dalla connessione di (Q_6), segue (f=c\mathbf1_{64}). Quindi
\[
N^Tf=24c\mathbf1_7=0,
\]
e (c=0). Dunque
\[
\ker\Delta_0=0,\qquad H^0_{VPF}=0,
\qquad \operatorname{rank}d_0^{VPF}=64.
\]

Per il 2-scheletro cubico si usano i ranghi
\[
\operatorname{rank}d_0^Q=63,\qquad
\operatorname{rank}d_1^Q=129,
\]
e (H^1(Q_6)=0), (\dim H^2(Q_6)=111). Il secondo cobordo esteso ha ancora rango 129, perché agisce solo sulla componente cubica.

Ne segue
\[
\dim\ker d_1^{VPF}= (192-129)+7+7=77,
\]
e
\[
\dim H^1_{VPF}=77-64=13,
\qquad
\dim H^2_{VPF}=240-129=111.
\]
Pertanto
\[
\boxed{(\beta_0,\beta_1,\beta_2)_{VPF}=(0,13,111).}
\]

Questi numeri di Betti appartengono al complesso VPF esteso. Per il solo 2-scheletro cubico, i numeri sono invece \((1,0,111)\).

## 4. Identificazione esplicita delle 13 classi

Poiché (Q_6) è semplicemente connesso,
\[
\ker d_1^Q=\operatorname{im}B_6.
\]
Quindi
\[
\ker d_1^{VPF}
=\operatorname{im}B_6\oplus\mathbb R_F^7\oplus\mathbb R_C^7.
\]

La componente cubica di un cociclo può essere eliminata sottraendo un cobordo. La funzione che realizza tale eliminazione è unica a meno di una costante. Per una costante:
\[
d_0(c\mathbf1_{64})
=(0,24c\sqrt\mu\mathbf1_7,0),
\]
poiché (B_7\mathbf1_7=0). Per \(\mu>0\), l'unica direzione ausiliaria esatta è quindi quella uniforme Fano.

Si ottiene l'isomorfismo
\[
\boxed{
H^1_{VPF}\cong
\big(\mathbb R_F^7/\langle\mathbf1_7\rangle\big)
\oplus\mathbb R_C^7
\cong\mathbb R^6\oplus\mathbb R^7.
}
\]

Siano (e_1,\ldots,e_7) la base canonica Fano e (c_1,\ldots,c_7) quella circolare. Una base esplicita è
\[
F_i=[(0,e_i-e_7,0)],\quad i=1,\ldots,6,
\]
\[
C_j=[(0,0,c_j)],\quad j=1,\ldots,7.
\]
Le prime sei classi rappresentano il quoziente Fano; le ultime sette il canale circolare. La base (e_i-e_7) non è ortogonale in generale.

## 5. Singer: numerazione coerente di punti e rette

Sia
\[
\mathbb F_8=\mathbb F_2[\alpha]/(\alpha^3+\alpha+1),
\]
con \(\alpha\) primitivo. Numeriamo i punti (p_k=\alpha^k), con indici modulo 7. Scegliamo
\[
L_k=\{p_k,p_{k+1},p_{k+3}\}.
\]
Queste sono rette perché
\[
\alpha^k(1+\alpha+\alpha^3)=0.
\]
Il Singer manda (p_k\mapsto p_{k+1}) e (L_k\mapsto L_{k+1}).

Nella convenzione in cui le colonne sono le immagini dei vettori di base, la permutazione ciclica è
\[
R=
\begin{pmatrix}
0&0&0&0&0&0&1\\
1&0&0&0&0&0&0\\
0&1&0&0&0&0&0\\
0&0&1&0&0&0&0\\
0&0&0&1&0&0&0\\
0&0&0&0&1&0&0\\
0&0&0&0&0&1&0
\end{pmatrix},
\qquad R^7=I_7.
\]

Con righe di (M) indicizzate dai punti e colonne dalle rette, la numerazione coerente dà
\[
MR=RM.
\]
Il lift lineare (T_0(u,v)=(Su,Sv)) soddisfa (A(T_0x)=S(Ax)). Pertanto il canale delle fibre e l'incidenza Fano sono compatibili con le permutazioni cicliche, con la convenzione di indici fissata sopra.

## 6. Matrice indotta sulle sei classi Fano

Usiamo la base del quoziente
\[
F_i=[e_i-e_7],\quad i=1,\ldots,6.
\]
Poiché (R e_i=e_{i+1}) per (i<7) e (R e_7=e_1), si ha
\[
R(e_i-e_7)=
\begin{cases}
(e_{i+1}-e_7)-(e_1-e_7),&i=1,\ldots,5,\\
-(e_1-e_7),&i=6.
\end{cases}
\]
La matrice corretta nella base ordinata ((F_1,\ldots,F_6)) è
\[
\boxed{
\overline R_F=
\begin{pmatrix}
-1&-1&-1&-1&-1&-1\\
1&0&0&0&0&0\\
0&1&0&0&0&0\\
0&0&1&0&0&0\\
0&0&0&1&0&0\\
0&0&0&0&1&0
\end{pmatrix}.
}
\]
Questa precisazione corregge la matrice riportata in una precedente esposizione, che non era coerente con la base (e_i-e_7).

Sul canale circolare l'azione è (R). Quindi sulla coomologia:
\[
\boxed{
T_{H^1}=\operatorname{diag}(\overline R_F,R)\in GL(13,\mathbb R),
\qquad T_{H^1}^7=I_{13}.
}
\]

Il polinomio caratteristico è
\[
\boxed{
\chi_{T_{H^1}}(t)
=(t^7-1)^2/(t-1)
=(t-1)(t^6+t^5+\cdots+t+1)^2.
}
\]
La decomposizione reale è
\[
H^1_{VPF}\cong
\mathbb R\oplus2V_1\oplus2V_2\oplus2V_3,
\]
dove (V_m) è il piano reale associato alla coppia di frequenze complesse (m) e (7-m). Il modo uniforme proviene dal canale circolare; il quoziente Fano non contiene il modo uniforme.

Il carattere vale 13 sull'identità e -1 su ciascuna potenza non identità del gruppo ciclico di ordine 7.

## 7. Limite di equivarianza: il canale cubico

L'azione di ordine 7 è ben definita sulle componenti ausiliarie e sulla coomologia identificata. Tuttavia, il lift lineare (T_0) su (mathbb F_2^6) non è una permutazione delle coordinate cubiche e non preserva in generale la distanza di Hamming.

Quindi non è un automorfismo del grafo cubico nella struttura standard. Non si può concludere, da quanto sopra, che esista una permutazione degli spigoli cubici che renda commutativo l'intero diagramma di cochain.

Resta OPEN costruire, oppure dimostrare impossibile, un chain/cochain map cubico naturale compatibile con (d_0^{VPF}) e con la struttura hodgeana. Una possibile realizzazione tramite cammini sulle celle o suddivisioni richiederebbe una costruzione separata e una verifica di compatibilità.

## 8. Checklist di verifica automatica

La futura verifica esatta (ad esempio in GAP, Sage o Lean) deve controllare almeno:

1. (R^7=I_7).
2. (\overline R_F^7=I_6).
3. (T_{H^1}^7=I_{13}).
4. Il polinomio caratteristico indicato sopra.
5. (MR=RM) nella convenzione di numerazione scelta.
6. (P^TP=8I_7), (N=PM).
7. (d_1^{VPF}d_0^{VPF}=0).
8. ((d_0^{VPF})^*d_0^{VPF}=H_{VPF}).
9. I ranghi (\operatorname{rank}d_0^{VPF}=64) e (\operatorname{rank}d_1^{VPF}=129), sotto le ipotesi sui pesi.
10. La dimensione 13 e la base esplicita di (H^1_{VPF}).

**Nessun test software o CI è dichiarato superato in questo documento.**

## 9. Sintesi epistemica

| Affermazione | Stato |
|---|---|
| Costruzione del complesso VPF | PROVED |
| Identità (Delta_0=H_{VPF}) | PROVED |
| (H^0=0) per \(\lambda,\mu>0\) | PROVED |
| (H^1\cong\mathbb R^6\oplus\mathbb R^7) | PROVED sotto le ipotesi dichiarate |
| Base delle 13 classi | PROVED |
| Rappresentazione ciclica di Singer su (H^1) | PROVED |
| Decomposizione di Fourier | PROVED |
| Equivarianza cubica cellulare naturale | OPEN |
| Interpretazione geometrica/fisica delle 13 classi | OPEN |

