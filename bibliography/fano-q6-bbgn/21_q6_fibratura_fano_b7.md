# Dossier 21 — Q6 come fibratura Fano sulla bipiramide eptagonale B7

**Stato:** WORKING DRAFT — risultati combinatori e algebrici da sottoporre ad audit matriciale indipendente.  
**Classificazione:** EXACT_COMBINATORIAL / EXACT_ALGEBRAIC / EXACT_TOPOLOGICAL / OPEN.  
**Non dichiarato verificato:** in questa versione non sono allegati script eseguiti, output riproducibili o formalizzazione Lean.

## 1. Obiettivo e convenzioni

Si mette in relazione la decomposizione a quattro settori di
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3
\]
con la bipiramide eptagonale \(B_7\), triangolazione di \(S^2\) con 9 vertici, 21 spigoli e 14 facce.

Scriviamo
\[
L=R=\mathbb F_2^3\setminus\{0\}.
\]
I sette elementi non nulli di ciascun fattore sono i punti del piano di Fano \(PG(2,2)\). La decomposizione di \(Q_6\) è
\[
Q_6=\{(0,0)\}\sqcup(L\times\{0\})\sqcup
(\{0\}\times R)\sqcup(L\times R),
\]
con cardinalità \(1+7+7+49=64\).

## 2. Fibratura di insiemi su i nove vertici di B7

Denotiamo i vertici di \(B_7\) con
\[
V(B_7)=\{A_+,A_-\}\cup\{e_a:a\in L\}.
\]
Definiamo le fibre:
\[
F_{A_+}=\{(a,0):a\in L\},\qquad
F_{A_-}=\{(0,b):b\in R\},
\]
e, per ogni \(a\in L\),
\[
F_{e_a}=\{(a,b):b\in R\}.
\]
Allora
\[
Q_6\setminus\{(0,0)\}=
\bigsqcup_{x\in V(B_7)}F_x,\qquad |F_x|=7,
\]
e quindi \(63=9\cdot7\).

La proiezione di insiemi \(\pi:Q_6\setminus\{0\}\to V(B_7)\) è definita da
\[
\pi(a,0)=A_+,\quad \pi(0,b)=A_-,\quad
\pi(a,b)=e_a\quad(a,b\ne0).
\]

**Precisazione strutturale.** Questa è una partizione in fibre e una mappa di insiemi. Non è automaticamente una fibratura topologica, un rivestimento di grafi o una mappa cellulare. In particolare, non si deve dedurre che \(\pi\) preservi tutti gli spigoli del grafo cubico di \(Q_6\). La compatibilità con strutture cellulari superiori è un problema separato.

## 3. Modello ciclico del piano di Fano

Indicizziamo punti e rette con \(\mathbb Z/7\mathbb Z\) e scegliamo il difference set
\[
D=\{0,1,3\},\qquad
\ell_j=\{p_j,p_{j+1},p_{j+3}\}.
\]
Questa è una presentazione ciclica del piano di Fano.

La matrice d'incidenza \(N\in M_7(\mathbb Z)\), con righe indicizzate dai punti e colonne dalle rette, è
\[
N_{ij}=
\begin{cases}
1 & i-j\pmod 7\in\{0,1,3\},\\
0 & \text{altrimenti}.
\end{cases}
\]
Ogni riga e ogni colonna contiene tre 1. Due righe distinte hanno esattamente un 1 in comune; pertanto
\[
\boxed{NN^T=2I_7+J_7},
\]
dove \(J_7\) è la matrice di tutti 1.

Gli autovalori di \(NN^T\) sono \(9\), con molteplicità 1, e \(2\), con molteplicità 6. Ne segue
\[
\det(NN^T)=9\cdot2^6=576,\qquad
\boxed{|\det N|=24}.
\]
In particolare \(N\) è invertibile su \(\mathbb R\).

Sia \(P\) la matrice di permutazione ciclica, con convenzione
\[
Pe_i=e_{i+1},\qquad P^7=I_7.
\]
La traslazione simultanea degli indici di punti e rette preserva l'incidenza; con la convenzione adottata,
\[
\boxed{PN=NP}.
\]
Queste identità sono certificati algebrici esatti della matrice definita sopra; il dossier dovrà allegare un controllo indipendente delle matrici esplicite.

## 4. Corrispondenza tra spigoli B7 e flag Fano

Indichiamo i vertici equatoriali con \(e_i\), \(i\in\mathbb Z/7\mathbb Z\). Gli spigoli sono
\[
E_i^0=(e_i,e_{i+1}),\quad
E_i^+=(A_+,e_i),\quad
E_i^-=(A_-,e_i).
\]
Definiamo
\[
\begin{aligned}
E_i^0&\longleftrightarrow(p_i,\ell_i),\\
E_i^+&\longleftrightarrow(p_{i+1},\ell_i),\\
E_i^-&\longleftrightarrow(p_{i+3},\ell_i).
\end{aligned}
\]
Per ogni \(i\), i tre spigoli corrispondono ai tre punti incidenti alla retta \(\ell_i\). La corrispondenza è quindi una biiezione tra i 21 spigoli di \(B_7\) e i 21 flag punto-retta del piano di Fano.

La costruzione è equivarante rispetto all'azione ciclica \(C_7\) che trasla gli indici. Non si afferma equivarianza rispetto all'intero \(GL(3,2)\), né rispetto a tutto \(D_7\times C_2\), gruppo di automorfismi della bipiramide. La corrispondenza dipende dalla scelta del difference set e delle etichettature: non è canonica senza ulteriori dati.

## 5. Sheaf costante di rango 7: modello piatto di riferimento

Associamo a ogni cella di \(B_7\) lo stesso spazio \(E=\mathbb R^7\), con tutte le mappe di restrizione uguali all'identità. È lo sheaf costante di rango 7.

Poiché \(B_7\) ha 9 vertici, 21 spigoli e 14 triangoli,
\[
C^0(B_7;E)\cong\mathbb R^{63},\quad
C^1(B_7;E)\cong\mathbb R^{147},\quad
C^2(B_7;E)\cong\mathbb R^{98}.
\]
I cobordi sono sette copie dei cobordi simpliciali ordinari di \(B_7\). Essendo \(B_7\) una triangolazione di \(S^2\), per il complesso simpliciale reale ordinario
\[
\operatorname{rank}d_0=9-1=8,\qquad
\operatorname{rank}d_1=14-1=13.
\]
Pertanto, per sette copie,
\[
\boxed{\operatorname{rank}D_0=56,\qquad
\operatorname{rank}D_1=91,\qquad D_1D_0=0.}
\]
La coomologia è
\[
\boxed{\dim H^0=7,\qquad \dim H^1=0,\qquad \dim H^2=7.}
\]
Questi numeri sono conseguenze esatte della topologia di \(S^2\) e della scelta dello sheaf costante; non costituiscono ancora un risultato sul trasporto Fano non banale.

## 6. Distinzione tra sheaf piatto e trasporto con olonomia

Consideriamo separatamente un modello di trasporto sulle fibre identificate con \(\mathbb R^7\):
\[
T_{A_+\to e_i}=I_7,\qquad
T_{A_-\to e_i}=I_7,\qquad
T_{e_i\to e_{i+1}}=P,
\]
con trasporti inversi sugli spigoli orientati al contrario.

Per il triangolo orientato \((A_\pm,e_i,e_{i+1})\), il prodotto dei trasporti lungo il bordo è
\[
H_{\tau_i^\pm}
=T_{e_{i+1}\to A_\pm}
 T_{e_i\to e_{i+1}}
 T_{A_\pm\to e_i}
=P.
\]
Dunque \(H_{\tau_i^\pm}\ne I_7\), e il difetto rispetto al trasporto identico è \(P-I_7\).

Questo è un modello scelto di trasporto con olonomia non banale, non una connessione dedotta canonicamente dalla proiezione \(\pi\). Inoltre, in presenza di tale olonomia, il cobordo covariante costruito ingenuamente dai trasporti non è in generale un differenziale: il suo quadrato può essere non nullo. Non si deve quindi chiamare il risultato un complesso di co-catene senza specificare una costruzione che assicuri \(D_1^\nabla D_0^\nabla=0\).

Per confronto:
- **modello piatto:** tutti i trasporti sono identità, olonomia identica e complesso di co-catene ben definito;
- **modello curvo scelto:** i trasporti equatoriali sono \(P\), l'olonomia triangolare è \(P\), e la chiusura del cobordo covariante richiede un'analisi ulteriore.

## 7. Confronto con i modelli B7 già presenti nel programma

Il modello costante di rango 7 qui definito ha dimensioni \((63,147,98)\). Va tenuto distinto da:
- sheaf scalare pesato su \(B_7\), con dimensioni \((9,21,14)\);
- modello BGTD di rango 2 su \(B_7\), con dimensioni \((18,42,28)\).

Non è dimostrata una riduzione naturale del rango 7 Fano al rango 2 BGTD. Un eventuale morfismo di sheaf, sottosheaf, quoziente o decomposizione in rappresentazioni deve essere costruito e verificato, non dedotto dal solo confronto delle dimensioni.

## 8. Stato epistemico e verifiche richieste

| Affermazione | Stato | Precisazione |
|---|---|---|
| Partizione di \(Q_6\setminus\{0\}\) in nove fibre di cardinalità 7 | EXACT_COMBINATORIAL | Partizione di insiemi |
| Corrispondenza tra 21 spigoli B7 e 21 flag Fano | EXACT_COMBINATORIAL | Dipende dalle etichettature; \(C_7\)-equivariante |
| \(NN^T=2I+J\), \(|\det N|=24\), \(P^7=I\), \(PN=NP\) | EXACT_ALGEBRAIC | Da allegare controllo matriciale indipendente |
| Cohomologia dello sheaf costante di rango 7: \((7,0,7)\) | EXACT_TOPOLOGICAL | Segue da \(B_7\simeq S^2\) |
| Sheaf non costante che realizzi naturalmente l'incidenza Fano | OPEN | Richiede mappe di restrizione compatibili |
| Confronto strutturale rango 7 Fano / rango 2 BGTD | OPEN | Nessuna riduzione canonica dimostrata |
| Compatibilità con complemento antipodale di \(Q_6\) | OPEN | Da definire a livello di fibre e mappe |
| Sollevamento globale Spin(7) | OPEN | Un singolo trasporto in \(SO(7)\) non basta a stabilire una struttura globale |
| Curvatura e difetto \(D_1^\nabla D_0^\nabla\) del trasporto ciclico | OPEN | Richiede matrici covarianti esplicite |

### Piano minimo di audit

1. Generare esplicitamente \(N\) e \(P\) su \(\mathbb Z\), verificando \(NN^T=2I+J\), \(|\det N|=24\), \(P^7=I\) e \(PN=NP\).
2. Enumerare i 21 spigoli B7 e i 21 flag Fano e verificare biiettività e \(C_7\)-equivarianza.
3. Costruire i cobordi del modello costante di rango 7 e verificare esattamente \(D_1D_0=0\), ranghi 56 e 91 e dimensioni coomologiche 7, 0, 7.
4. Definire senza ambiguità orientazioni, trasporti e convenzione di composizione per il modello ciclico; calcolare \(D_1^\nabla D_0^\nabla\) e confrontarlo con le olonomie.
5. Solo dopo questi controlli valutare un confronto con BGTD, complemento \(J(v)=63-v\) e sollevamenti Spin.

**Conclusione provvisoria.** La relazione \(63=9\cdot7\) realizza una fibratura di insiemi naturale rispetto alla decomposizione \(1+7+7+49\), e la scelta ciclica del piano di Fano mette in corrispondenza i 21 spigoli della bipiramide con i 21 flag Fano. Il passaggio da questa struttura combinatoria a uno sheaf non costante o a una connessione BBGN è un problema matematico ulteriore, ancora aperto.


## 9. Audit riproducibile nel repository

È stato aggiunto lo script indipendente, senza dipendenze esterne:

- `scripts/audits/q6_fano_b7_audit.py`

Esegue controlli esatti con aritmetica intera e razionale su:
- matrice d'incidenza Fano e identità (NN^T=2I+J);
- determinante intero di (N);
- (P^7=I) e (PN=NP);
- biiezione ciclica edge–flag;
- matrici cellulari simpliciali di B7, (d_1d_0=0), ranghi e coomologia del modello costante di rango 7.

Comando:
```bash
python3 scripts/audits/q6_fano_b7_audit.py
```

È stato aggiunto anche `.github/workflows/q6-fano-b7-audit.yml`, che esegue lo script su pull request con modifiche pertinenti e su richiesta manuale.

**Stato CI:** i file sono stati committati sul branch della PR, ma al momento della stesura non è stato restituito alcun workflow run associato ai commit. Pertanto lo script è predisposto, non dichiarato eseguito né superato. Il workflow aggiunto nella stessa PR potrà essere attivato automaticamente solo quando GitHub lo riconoscerà nella configurazione del repository; in assenza di un run, il risultato resta NON VERIFICATO.

Lo script non copre ancora il trasporto curvo: olonomie, definizione del cobordo covariante e difetto (D_1^\nabla D_0^\nabla) restano OPEN.


## 10. Audit esatto del trasporto curvo ciclico

È stato aggiunto lo script:

- `scripts/audits/q6_b7_curved_transport_audit.py`

e il workflow GitHub Actions è stato aggiornato per eseguirlo dopo l'audit combinatorio.

### Convenzione matriciale

Le facce sono orientate come
[
(A_+,e_i,e_{i+1}),qquad (A_-,e_i,e_{i+1}).
]
Le co-catene sugli spigoli orientati (u\to v) hanno valori nella fibra al vertice terminale. Si definiscono
[
(D_0^\nabla x)_{uv}=x_v-T_{uv}x_u,
]
e, per una faccia orientata ((a,b,c)),
[
(D_1^\nabla y)_{abc}
=T_{bc}y_{ab}+y_{bc}-y_{ac}.
]
Questa convenzione rende il difetto di composizione
[
(D_1^\nabla D_0^\nabla x)_{abc}
=(T_{ac}-T_{bc}T_{ab})x_a.
]
Nel modello scelto (T_{A_\pm e_i}=I), (T_{e_i e_{i+1}}=P), quindi ogni faccia ha olonomia (H=P) e
[
(D_1^\nabla D_0^\nabla x)_{	au_i^\pm}
=(I-P)x_{A_\pm}.
]

### Certificati algebrici attesi e controllati dallo script

Per (P) ciclica di ordine 7:
[
\operatorname{rank}(I-P)=6.
]
Le matrici hanno dimensioni (D_0^\nabla:147\times63), (D_1^\nabla:98\times147), e il loro prodotto (98\times63). L'audit calcola i ranghi su (mathbb Q) con eliminazione esatta e verifica:
[
\boxed{
\operatorname{rank}D_0^\nabla=62,\quad
\operatorname{rank}D_1^\nabla=91,\quad
\operatorname{rank}(D_1^\nabla D_0^\nabla)=12.
}
]
Inoltre,
[
\boxed{
\|D_1^\nabla D_0^\nabla\|_F^2=196,
\qquad
\|D_1^\nabla D_0^\nabla\|_F=14.
}
]
Il rango 12 è la somma dei due difetti indipendenti sugli apici, ciascuno di rango 6. Il nucleo di (D_0^\nabla) è unidimensionale: sono le sezioni parallele nel sottospazio fissato da (P).

**Interpretazione:** il trasporto ciclico scelto non produce un complesso di co-catene, perché (D_1^\nabla D_0^\nabla\ne0). Il prodotto è precisamente il certificato discreto della curvatura triangolare, non un errore numerico né una violazione accidentale di una relazione di bordo.

**Stato epistemico:** la formula del difetto e i valori sopra sono risultati esatti del modello matriciale specificato; il loro stato operativo resta NON VERIFICATO fino all'esecuzione riuscita dello script in GitHub Actions. Non sono trasferiti automaticamente a una connessione BBGN canonica, che richiede ancora una costruzione geometrica indipendente.
