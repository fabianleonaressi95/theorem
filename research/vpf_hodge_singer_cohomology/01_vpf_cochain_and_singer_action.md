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

## 7. Sollevamento algebrico dell'azione di Singer al complesso

Questa sezione distingue una simmetria cellulare geometrica da un cochain map puramente algebrico.

Sia \\(\\tau: \\mathbb F_2^6\\to\\mathbb F_2^6\\) il lift invertibile di Singer
\\[
\\tau(u,v)=(Su,Sv).
\\]
Esso permuta i 64 stati. Indichiamo con (U_0) l'operatore di pullback sulle funzioni, ( (U_0f)(x)=f(\\tau^{-1}x) ). Allora (U_0) è invertibile, (U_0^7=I) e preserva le funzioni costanti.

Con la convenzione ciclica fissata nelle sezioni precedenti, le identità sui canali ausiliari sono
\\[
P^TU_0=RP^T,\\qquad N^TU_0=RN^T,
\\]
e, scegliendo la stessa orientazione ciclica sugli archi,
\\[
B_7RP^T=R_EB_7P^T,
\\]
dove (R_E) è la permutazione ciclica degli archi del ciclo. In particolare i due canali ausiliari ammettono il sollevamento ciclico.

### Estensione sulla componente cubica

Poiché (Q_6) è connesso e semplicemente connesso,
\\[
\\ker B_6=\\langle\\mathbf1_{64}\\rangle,
\\qquad
\\ker d_1^Q=\\operatorname{im}B_6.
\\]
Definiamo su \\(\\operatorname{im}B_6\\)
\\[
T_{1,Q}(B_6f)=B_6U_0f.
\\]
È ben definita: se (B_6f=B_6g), allora (f-g) è costante; (U_0) preserva le costanti, dunque (B_6U_0f=B_6U_0g). È inoltre invertibile e di ordine 7.

Sullo spazio dei 1-cochain estesi, definiamo (T_1) su
\\[
\\ker d_1^{VPF}
=\\operatorname{im}B_6\\oplus\\mathbb R_F^7\\oplus\\mathbb R_C^7
\\]
usando rispettivamente (T_{1,Q}), (R) e (R_E). Scegliamo poi un complemento lineare (W) di \\(\\ker d_1^{VPF}\\) in (C^1_{VPF}) e poniamo (T_1=I) su (W). Questa estensione è invertibile, preserva \\(\\ker d_1^{VPF}\\) e soddisfa (T_1^7=I).

Per definire l'azione in grado 2, su \\(\\operatorname{im}d_1^{VPF}\\) poniamo
\\[
T_2(d_1^{VPF}z)=d_1^{VPF}(T_1z).
\\]
È ben definita perché (T_1) preserva il nucleo di (d_1^{VPF}). La estendiamo come identità su un complemento di \\(\\operatorname{im}d_1^{VPF}\\) in (C^2_{VPF}). Si ottiene
\\[
T_2d_1^{VPF}=d_1^{VPF}T_1.
\\]

Per costruzione sulle tre componenti di (C^1), e per le identità di equivarianza dei canali ausiliari,
\\[
T_1d_0^{VPF}=d_0^{VPF}U_0.
\\]
Abbiamo quindi un cochain map invertibile:
\\[
\\boxed{
T_1d_0^{VPF}=d_0^{VPF}U_0,\\qquad
T_2d_1^{VPF}=d_1^{VPF}T_1.
}
\\]
In particolare esso induce effettivamente l'azione di ordine 7 sulla coomologia (H^1_{VPF}), e nella base scelta l'azione indotta è
\\[
T_{H^1}=\\operatorname{diag}(\\overline R_F,R).
\\]

**Natura della costruzione:** (T_1) e (T_2) sono estensioni lineari scelte su complementi. Il cochain map esiste algebricamente, ma non è una permutazione naturale delle celle cubiche. Non dimostra che Singer sia un automorfismo del grafo o del complesso cellulare cubico.

## 8. Limite hodgeano: il cochain map non è una simmetria metrica

Il cochain map costruito sopra non è, in generale, un'isometria per i prodotti scalari euclidei standard sulle cochain. L'operatore U_0 è una permutazione degli stati e quindi è ortogonale su C^0; tuttavia il lift di Singer non preserva la distanza di Hamming e quindi U_0 non commuta in generale con il Laplaciano cubico L_6.

Di conseguenza non abbiamo dimostrato
\\[
U_0^*H_{VPF}U_0=H_{VPF}
\\]
né la commutazione dei Laplaciani in tutti i gradi. Il risultato è un'equivarianza algebrica del complesso e un'azione indotta sulla coomologia, non una simmetria hodgeana isometrica.

La costruzione di un'azione che preservi anche i prodotti scalari e tutti i Laplaciani resta OPEN.
## 9. Checklist di verifica automatica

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
11. Le due identità di cochain map: (T_1d_0=d_0U_0) e (T_2d_1=d_1T_1), usando le estensioni lineari dichiarate.

Sono presenti due script riproducibili, entrambi senza dipendenze esterne:\n\n- `scripts/audits/vpf_singer_h1_audit.py`: verifica con aritmetica intera le identità sulle matrici 7x7, 6x6 e 13x13, il polinomio caratteristico e le tracce delle potenze non identità.\n- `scripts/audits/vpf_singer_64_state_audit.py`: verifica la matrice di moltiplicazione per \\(\\alpha\\) in \\(\\mathbb F_8\\), la permutazione dei 64 stati, l'ordine sette, le sette fibre non nulle di cardinalità 8, l'identità \\(P^TU_0=RP^T\\) su tutte le 64 funzioni di base, l'equivarianza dell'incidenza Fano e quella del cobordo del ciclo. Include inoltre un testimone esplicito del fatto che il lift non preserva il peso di Hamming.\n\nLe verifiche aritmetiche sono state riprodotte localmente durante la preparazione; non è stata eseguita una CI GitHub. I due script non costruiscono ancora le matrici complete \\(T_1,T_2\\) sulle cochain, né verificano le identità end-to-end del cochain map. Pertanto non si dichiara superata la verifica completa.

## 10. Sintesi epistemica

| Affermazione | Stato |
|---|---|
| Costruzione del complesso VPF | PROVED |
| Identità (Delta_0=H_{VPF}) | PROVED |
| (H^0=0) per \(\lambda,\mu>0\) | PROVED |
| (H^1\cong\mathbb R^6\oplus\mathbb R^7) | PROVED sotto le ipotesi dichiarate |
| Base delle 13 classi | PROVED |
| Identità matriciali Singer su 7, 6 e 13 coordinate | EXACT_CHECK (aritmetica intera locale) |
| Azione ciclica indotta da cochain map algebrico | PROVED per la costruzione con complementi |
| Sollevamento a cochain map algebrico | PROVED per la costruzione con complementi |
| Azione isometrica che commuta con tutti i Laplaciani | OPEN |
| Decomposizione di Fourier | PROVED |
| Equivarianza cubica cellulare naturale | OPEN |
| Interpretazione geometrica/fisica delle 13 classi | OPEN |



## 11. Orbite di Singer sui tripletti di punti Fano

Questa classificazione è un primo test preciso dell'ipotesi sui «tripletti anisotropi». Per ora usiamo una definizione puramente combinatoria: un tripletto di punti distinti è **Fano (zero-sum)** se la somma dei tre vettori in \\(\\mathbb F_2^3\\) è zero; è **non-Fano** se la somma è non nulla. Il termine «anisotropo» in senso quadratico richiede invece di specificare una forma quadratica e non viene assunto automaticamente.

I 35 tripletti si dividono sotto l'azione ciclica di Singer in cinque orbite, ciascuna di cardinalità 7. Con indici modulo 7, rappresentanti:

| Rappresentante | Somma in \\(\\mathbb F_8\\) | Tipo |
|---|---|---|
| \\(\\{0,1,2\\}\\) | \\(\\alpha^5\\) | non-Fano |
| \\(\\{0,1,3\\}\\) | \\(0\\) | retta Fano |
| \\(\\{0,1,4\\}\\) | \\(\\alpha^6\\) | non-Fano |
| \\(\\{0,1,5\\}\\) | \\(\\alpha^2\\) | non-Fano |
| \\(\\{0,2,4\\}\\) | \\(\\alpha^3\\) | non-Fano |

Quindi i 7 tripletti Fano costituiscono una singola orbita; gli altri 28 tripletti non-Fano costituiscono quattro orbite distinte di Singer. Il risultato è esatto e dipende soltanto dalla struttura di \\(\\mathbb F_8\\) e dall'azione ciclica.

È stato aggiunto lo script scripts/audits/fano_singer_triple_orbits.py, che enumera tutti i 35 tripletti, verifica la partizione in cinque orbite di taglia 7 e controlla la condizione di somma nulla. La logica è stata eseguita localmente con aritmetica esatta. Questo non prova ancora un'anisotropia metrica: per quella occorre dichiarare una forma quadratica, una forma bilineare o un tensore di accoppiamento sullo spazio considerato.


## 11. Tripletti di punti: orbite di Singer e anisotropia cubica

Identifichiamo i sette punti con (p_k=\\alpha^k), (k\\in\\mathbb Z/7\\mathbb Z). I 35 sottoinsiemi di tre punti si dividono sotto il ciclo di Singer in cinque orbite, ciascuna di cardinalità 7. I rappresentanti possono essere scelti come
\\[
012,\\quad 013,\\quad 014,\\quad 015,\\quad 024.
\\]
Qui, per esempio, (013) significa \\(\\{p_0,p_1,p_3\\}\\). L'orbita di (013) è precisamente quella delle sette rette di Fano, perché (1+\\alpha+\\alpha^3=0). Le altre quattro orbite sono costituite da tripletti non allineati.

Per un tripletto (T\\subset\\mathbb Z/7\\mathbb Z), \\(|T|=3\\), definiamo due statistiche distinte:

- (m(T)): numero delle tre coppie \\({i,j\\}\\subset T\\) per cui \\(p_i+p_j\\) è uno dei tre vettori di base \\((1,\\alpha,\\alpha^2)\\) di \\(\\mathbb F_8\\) visto come spazio vettoriale su \\(\\mathbb F_2\\);
- (c(T)): numero di lati del ciclo \\(C_7\\) indotti dal tripletto.

Il calcolo esatto dà, in ciascuna delle cinque orbite,
\\[
\\#\\{T:m(T)=0\\}=1,\\quad
\\#\\{T:m(T)=1\\}=3,\\quad
\\#\\{T:m(T)=2\\}=3.
\\]
La statistica (c(T)), invece, è costante sull'orbita:

| Rappresentante | Tipo Fano | (c(T)) |
|---|---:|---:|
| 012 | no | 2 |
| 013 | sì | 1 |
| 014 | no | 1 |
| 015 | no | 1 |
| 024 | no | 0 |

### Forma quadratica esatta sui vettori di fibra

Sia (x_T\\in\\mathbb R^7) il vettore indicatore del tripletto e (f_T=Px_T\\in\\mathbb R^{64}). Allora
\\[
\\|f_T\\|^2=24.
\\]
La compressione cubica sulle sette fibre non nulle è
\\[
G=P^TL_6P,\\qquad
G_{ii}=48,\\qquad
G_{ij}= \\begin{cases}
-16,&p_i+p_j\\in\\{1,\\alpha,\\alpha^2\\},\\\\
0,&\\text{altrimenti},
\\end{cases}
\\quad i\\ne j.
\\]
Ne segue
\\[
f_T^TL_6f_T=144-32m(T).
\\]
Per il canale Fano, (MM^T=2I+J), dunque
\\[
f_T^TNN^Tf_T
=64x_T^TMM^Tx_T=960,
\\]
indipendentemente dal tripletto. Per il canale circolare,
\\[
f_T^TPL_7P^Tf_T
=64x_T^TL_7x_T=64(6-2c(T)).
\\]
Quindi il quoziente di Rayleigh esatto è
\\[
\\boxed{
\\frac{\\langle f_T,H_{VPF}f_T\\rangle}{\\|f_T\\|^2}
=\\lambda\\left(6-\\frac{4m(T)}3\\right)
+40\\mu
+\\nu\\left(16-\\frac{16c(T)}3\\right).
\\]
Questo è un quoziente di Rayleigh su vettori specifici, non un autovalore del (64\\times64) operatore completo.

### Che cosa significa qui «anisotropia»

Per \\(\\lambda>0\\), il termine cubico distingue i valori (m=0,1,2), anche all'interno della stessa orbita di Singer. La distribuzione di questi tre valori è uguale in tutte e cinque le orbite, ma il valore del singolo tripletto cambia sotto Singer. Il canale Fano, in questo test, è isotropo sui 35 tripletti: contribuisce sempre con (40\\mu) al quoziente normalizzato. Il canale circolare distingue invece le tre classi (c=0,1,2).

In particolare la compressione (G=P^TL_6P) non è preservata dallo shift di Singer. Più fortemente, il lift sui 64 stati non preserva l'adiacenza cubica: lo stato zero e lo stato \\((0,0,1;0,0,0)\\) sono adiacenti, mentre le loro immagini sono a distanza di Hamming 2. Poiché i canali Fano e circolare sono Singer-equivarianti, per \\(\\lambda>0\\) segue
\\[
U_0^*H_{VPF}U_0-H_{VPF}
=\\lambda\\big(U_0^*L_6U_0-L_6\\big)\\ne0.
\\]
Questa è una dimostrazione precisa di anisotropia rispetto al lift di Singer, non una prova che i quozienti di Rayleigh siano lo spettro completo.

Lo script scripts/audits/vpf_singer_anisotropic_triples.py enumera i 35 tripletti, controlla le cinque orbite, la distinzione Fano/non-Fano, le statistiche m,c, le identità quadratiche e la mancata invarianza di G. Usa soltanto aritmetica intera e la libreria standard Python.

| Affermazione | Stato |
|---|---|
| Cinque orbite di Singer sui 35 tripletti, ciascuna di taglia 7 | EXACT_CHECK |
| Una sola orbita coincide con le rette di Fano | EXACT_CHECK |
| Distribuzione m=0,1,2 uguale a 1,3,3 in ogni orbita | EXACT_CHECK |
| Formula esatta dei tre contributi quadratici su Px_T | PROVED |
| Quoziente di Rayleigh riportato sopra | PROVED |
| Anisotropia cubica rispetto a Singer per lambda>0 | PROVED |
| Interpretazione dei quozienti come autovalori completi | NOT CLAIMED |


## 12. Riduzione spettrale esatta alle otto fibre

La domanda se i vettori-indicatore dei tripletti siano autovettori va verificata sull'operatore, non dedotta dai soli quozienti di Rayleigh. Per farlo, includiamo anche la fibra nulla.

Sia (P_8\\in\\{0,1\\}^{64\\times8}) la matrice che assegna a ciascuno stato ((u,v)\\in\\mathbb F_2^3\\times\\mathbb F_2^3) la sua fibra (a=u+v), per tutti gli otto valori (a\\in\\mathbb F_2^3). Ogni fibra ha cardinalità 8 e
\\[
P_8^TP_8=8I_8.
\\]
Indichiamo con (P_7) la matrice già usata, ottenuta eliminando la colonna della fibra nulla. Sia (L_{Q_3}) il Laplaciano del cubo sulle otto etichette (a\\in\\mathbb F_2^3), e siano \\(\\widehat{MM^T}\\) e \\(\\widehat{L_7}\\) le matrici (7\\times7) inserite nel blocco delle sette etichette non nulle, con riga e colonna nulle per (a=0).

Per una funzione costante su ogni fibra, (f=P_8y), il Laplaciano cubico soddisfa
\\[
L_6P_8=P_8(2L_{Q_3}).
\\]
Infatti, da ogni stato della fibra (a), i due flip associati a ciascuna coordinata mandano a (a+e_i). Inoltre, usando (P_7^TP_8=8[I_7\;0]), si ottiene
\\[
NN^TP_8=P_8(8\\widehat{MM^T}),\\qquad
P_7L_7P_7^TP_8=P_8(8\\widehat{L_7}).
\\]
Pertanto lo spazio delle funzioni costanti sulle otto fibre è invariante e la restrizione di (H_{VPF}), nelle coordinate (y), è esattamente
\\[
\\boxed{
H_8=2\\lambda L_{Q_3}
+8\\mu\\widehat{MM^T}
+8\\nu\\widehat{L_7}.
\\]
È una riduzione esatta di un settore invariante di dimensione 8, non un'approssimazione. Poiché (H_{VPF}) è simmetrico, anche l'ortogonale di questo settore è invariante. La riduzione non fornisce però da sola gli altri 56 autovalori.

### I vettori-indicatore dei tripletti non sono autovettori

Un tripletto (T) corrisponde al vettore (y_T=(0,x_T)\\in\\mathbb R^8), con coordinata nulla sulla fibra (a=0). Se fosse un autovettore di (H_8), tutte le coordinate di (H_8y_T) fuori da (T) dovrebbero essere nulle. Queste condizioni sono un sistema omogeneo
\\[
K_T
\\begin{pmatrix}\\lambda\\\\\\mu\\\\\\nu\\end{pmatrix}=0,
\\]
dove le righe di (K_T) sono le componenti fuori da (T) dei tre operatori (2L_{Q_3}), (8\\widehat{MM^T}), (8\\widehat{L_7}), applicati a (y_T).

Il controllo esatto del rango razionale per tutti i 35 tripletti dà:
- 28 matrici (K_T) hanno rango 3, quindi non ammettono alcun vettore di parametri non nullo;
- 7 matrici hanno rango 2, ma il loro nucleo è sempre generato da ((0,1,3)). Questi sette tripletti formano precisamente l'orbita di Singer del rappresentante 014.

Ne consegue il risultato:
\\[
\\boxed{\\lambda>0
\\quad\\Longrightarrow\\quad
P_7x_T\\text{ non è un autovettore di }H_{VPF}
\\text{ per nessuno dei 35 tripletti.}}
\\]
La conclusione vale per ogni scelta di \\(\\mu,\\nu\\) reale; in particolare vale nel regime non negativo dei pesi. I sette casi eccezionali del test fuori-supporto richiederebbero \\(\\lambda=0\\), e quindi non contraddicono il risultato.

Questo non esclude che combinazioni lineari di indicatori, o altri vettori del settore a otto fibre, siano autovettori. Per determinarli occorre diagonalizzare (H_8) per i parametri scelti. Non abbiamo ancora calcolato gli autovalori simbolici di (H_8), né lo spettro completo di (H_{VPF}).

Lo script scripts/audits/vpf_fibre_8d_spectral_audit.py costruisce le tre matrici intere che definiscono (H_8), verifica la struttura dei canali e calcola esattamente i ranghi delle 35 matrici (K_T) con eliminazione razionale. Non usa librerie esterne.

| Affermazione | Stato |
|---|---|
| Invarianza dello spazio delle funzioni costanti sulle otto fibre | PROVED |
| Formula esatta della restrizione (H_8) | PROVED |
| Rango 3 per 28 test di autovettore e rango 2 per 7 | EXACT_CHECK |
| I 7 nuclei eccezionali sono tutti \\(\\langle(0,1,3)\\rangle\\) | EXACT_CHECK |
| Nessun indicatore di tripletto è autovettore se \\(\\lambda>0\\) | PROVED |
| Diagonalizzazione simbolica di (H_8) e spettro completo (H_{VPF}) | OPEN |
