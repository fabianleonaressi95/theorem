# Q6 — complesso di Hamming Singer-invariante sui 64 stati

**Stato:** PROVED, per il modello combinatorio definito qui.  
**Avvertenza:** questo è un complesso alternativo sui 64 stati, non il 2-scheletro cubico standard di Q6.

## 1. Stati e azione

Poniamo (W=\mathbb F_2^3\oplus\mathbb F_2^3), con (|W|=64). Scriviamo gli stati come ((x,y)). Consideriamo
[
L(x,y)=(Ax,y),\quad R(x,y)=(x,By),\quad S_P(x,y)=(Py,Px),
]
con
[
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},\quad
B=\begin{pmatrix}0&0&1\\1&0&0\\0&1&1\end{pmatrix},\quad
P=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}.
]
Valgono (A^7=B^7=I), (P^2=I), (PAP=B^{-1}). Il gruppo generato da (L,R,S_P) preserva i due blocchi e li scambia.

## 2. Grafo di Hamming (H(2,8))

Definiamo
[
(x,y)\sim(x',y')
\iff (x=x'\land y\ne y')\ \lor\ (y=y'\land x\ne x').
]
Equivalentemente, la differenza appartiene a
[
C=((\mathbb F_2^3\setminus\{0\})\times\{0\})
\cup(\{0\}\times(\mathbb F_2^3\setminus\{0\})).
]
È (H(2,8)): ciascun blocco è trattato come un insieme di otto simboli, non come un cubo tridimensionale.

Ogni elemento invertibile di ciascun blocco preserva zero e nonzero; (S_P) scambia le due parti di (C). Le traslazioni preservano l'adiacenza perché essa dipende solo dalla differenza. Il grafo è dunque invariante sotto il gruppo Singer–dihedrale e sotto tutte le traslazioni di (W).

### Unicità limitata

Per un grafo semplice translation-invariant, l'insieme di connessione è un sottoinsieme dei 63 vettori nonzero. Sotto (\langle L,R,S_P\rangle) questi vettori formano esattamente due orbite: i 14 vettori con una sola componente nonzero e i 49 vettori con entrambe le componenti nonzero. Ciò segue dalla transitività dei cicli Singer (A,B) sui sette vettori nonzero di ciascun blocco e dallo scambio dei blocchi. Quindi gli unici grafi translation-invariant invarianti sono il vuoto, il grafo (H(2,8)), il grafo con connessione data dall'orbita da 49 elementi e il grafo completo. (H(2,8)) è l'unico non vuoto che usa soltanto differenze con una componente nulla. Non è un'affermazione di unicità fra tutti i complessi Singer-invarianti.

## 3. Clique complex

Sia (K=\mathrm{Cl}(H(2,8))). Per ogni (y), la riga (R_y=\{(x,y):x\in\mathbb F_2^3\}) è un 7-simplesso; per ogni (x), la colonna (C_x=\{(x,y):y\in\mathbb F_2^3\}\) è un 7-simplesso.

**Lemma.** Ogni clique è contenuta in una riga oppure in una colonna.

**Dimostrazione.** Se una clique contiene due vertici distinti con la stessa prima coordinata, ((x,y_1)) e ((x,y_2)), allora ogni vertice adiacente a entrambi deve avere prima coordinata (x): con prima coordinata diversa dovrebbe avere seconda coordinata simultaneamente (y_1) e (y_2), impossibile. Quindi tutta la clique è nella colonna (C_x). Il caso duale vale per due vertici distinti con la stessa seconda coordinata. Ogni clique con almeno due vertici contiene una di queste coppie, e le clique singole sono contenute nelle righe e colonne incidenti. (square)

Le 16 righe e colonne sono i simplessi massimali. Righe distinte sono disgiunte, colonne distinte sono disgiunte, e ogni riga incontra ogni colonna in un solo vertice. Non esistono intersezioni triple.

## 4. Omologia

La copertura di (K) con i 16 simplessi massimali ha intersezioni finite contrattibili o vuote. Il suo nervo è il grafo bipartito completo (K_{8,8}): i due insiemi di vertici del nervo sono le otto righe e le otto colonne, e ciascuna riga incontra ciascuna colonna in un punto. Per il lemma del nervo,
[
|K|\simeq K_{8,8}.
]
Il grafo (K_{8,8}) è connesso, con 16 vertici e 64 archi. Pertanto
[
H_0(K;\mathbb Z)\cong\mathbb Z,\qquad
H_1(K;\mathbb Z)\cong\mathbb Z^{49},\qquad
H_i(K;\mathbb Z)=0\quad(i\ge2).
]
Quindi (eta(K)=(1,49,0,0,\ldots)), senza torsione, e (chi(K)=-48).

## 5. Conteggi e confronto

Il grafo ha 64 vertici e valenza 14, dunque 448 spigoli. Per (2\le k\le7), ogni (k)-simplesso appartiene a una e una sola riga o colonna, quindi
[
f_k=16\binom{8}{k+1}.
]
In particolare (f_2=896) e (f_7=16). I vertici sono deduplicati nelle 64 intersezioni riga-colonna.

| Invariante | Clique complex Singer-invariante | 2-scheletro cubico standard di Q6 |
|---|---:|---:|
| Vertici | 64 | 64 |
| Spigoli | 448 | 192 |
| Triangoli | 896 | 240 |
| Dimensione | 7 | 2 |
| \(\beta_1\) | 49 | 0 |
| \(\beta_2\) | 0 | 111 |

Il nuovo complesso conserva l'azione Singer sui 64 stati, ma non riproduce le incidenze né la topologia del 2-scheletro cubico Q6. Non va presentato come una realizzazione equivalente di Q6: è un distinto complesso simpliciale, utile come modello di confronto equivarante.

## 6. Stato epistemico e problemi aperti

- **PROVED:** invarianza sotto (L,R,S_P) e traslazioni.
- **PROVED:** classificazione delle clique e struttura come unione di 16 simplessi 7-dimensionali.
- **PROVED:** omotopia a (K_{8,8}) e gruppi di omologia indicati.
- **OPEN:** trovare un diverso complesso Singer-invariante sui 64 stati con (H_2\cong\mathbb Z^{111}), oppure una mappa cellulare/simpliciale significativa verso il 2-scheletro cubico standard.
- **OPEN:** individuare un'incidenza aggiuntiva canonica, senza scegliere arbitrariamente simplessi seed.

Non si usa l'uguaglianza numerica fra orbite, facce della bipiramide e rette dei piani di Fano come argomento d'incidenza. La mappa insiemistica 63→9 degli audit precedenti non viene dichiarata simpliciale.
