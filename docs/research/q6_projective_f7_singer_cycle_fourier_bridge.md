# Q6 come prodotto proiettivo su F_7: mappa esplicita e limiti operatoriali

Data: 2026-12-07  
Stato: identificazione combinatoria esplicita; compatibilità con gli operatori cubicali non dimostrata e, per l'adiacenza naturale, non vale.

## 1. Obiettivo

Costruire una mappa concreta fra gli otto trigrammi e la retta proiettiva
[
mathbf P^1(mathbf F_7)=mathbf F_7cup{infty},
]
così che la partizione Q6 (1+7+7+49) diventi la decomposizione affine standard di
[
mathbf P^1(mathbf F_7)	imesmathbf P^1(mathbf F_7).
]

Questo realizza un ponte combinatorio preciso con il campo modulo 7 e con i caratteri di Dirichlet. Non afferma che il grafo cubico Q6 sia isomorfo a un grafo di Cayley su (mathbf F_7^2), né che i suoi Laplaciani siano diagonalizzati dalla trasformata di Fourier di (mathbf F_7^2).

## 2. Il ciclo di Singer sui sette trigrammi non di riferimento

Identifichiamo i trigrammi con (mathbf F_2^3), e il trigramma di riferimento con (000). Sui sette vettori non nulli consideriamo la matrice su (mathbf F_2)
[
A=egin{pmatrix}
0&0&1\
1&0&1\
0&1&0
end{pmatrix}.
]
Essa rappresenta la moltiplicazione per (X) nell'algebra
[
mathbf F_2[X]/(X^3+X+1).
]
Il polinomio (X^3+X+1) è irriducibile su (mathbf F_2); il suo elemento (X) ha ordine (7) nel gruppo moltiplicativo di (mathbf F_8). Quindi (A^7=I) e (A^k v_0), (k=0,ldots,6), enumera una volta ciascuno dei sette vettori non nulli.

Con (v_0=(1,0,0)^T), l'orbita è:
[
egin{aligned}
v_0&=(1,0,0),&v_1&=(0,1,0),&v_2&=(0,0,1),\
v_3&=(1,1,0),&v_4&=(0,1,1),&v_5&=(1,1,1),\
v_6&=(1,0,1).
end{aligned}
]
Definiamo la coordinata (lambda(v_k)=kinmathbf F_7). Allora
[
lambda(Av)=lambda(v)+1pmod7.
]
È una coordinatizzazione esplicita, dipendente dalla scelta di (v_0) e del generatore (A).

## 3. Mappa dei trigrammi e degli esagrammi

Aggiungiamo il trigramma di riferimento (000) come punto (infty). La mappa
[
Phi:Tlongrightarrowmathbf P^1(mathbf F_7),qquad
Phi(000)=infty,quad Phi(v_k)=k
]
è una biiezione fra otto elementi.

Applicandola ai due fattori:
[
Phi_6:T	imes Tlongrightarrow
mathbf P^1(mathbf F_7)^2,qquad
(u,v)mapsto(Phi(u),Phi(v)),
]
otteniamo esattamente:
[
egin{array}{c|c|c}
	ext{blocco Q6}&	ext{carta proiettiva}&	ext{cardinalità}\
hline
(000,000)&(infty,infty)&1\
(S,000)&mathbf F_7	imes{infty}&7\
(000,S)&{infty}	imesmathbf F_7&7\
(S,S)&mathbf F_7^2&49.
end{array}
]
Dunque il settore misto (M_{49}=S	imes S) diventa la carta affine (mathbf F_7^2). Questa è una biiezione esatta che spiega strutturalmente la partizione (64=1+7+7+49), una volta scelta la coordinata di Singer.

## 4. Fourier additiva e caratteri moltiplicativi

Sulla carta affine (mathbf F_7^2) esiste la base di caratteri additivi
[
psi_{a,b}(x,y)=
exp!left(rac{2pi i}{7}(ax+by)ight),
qquad (a,b)inmathbf F_7^2.
]
La trasformata discreta di Fourier bidimensionale è unitaria dopo il fattore (1/7):
[
widehat u(a,b)=rac1{7}
sum_{x,yinmathbf F_7}
u(x,y)e^{-2pi i(ax+by)/7}.
]
I 49 indici di frequenza si ripartiscono in
[
49=1+6+6+36,
]
secondo ((a,b)=(0,0)), (a
e0,b=0), (a=0,b
e0), (a,b
e0).

Sui sei elementi non nulli agisce il gruppo
[
mathbf F_7^	imessimeq C_6.
]
Il carattere (chi) scelto nella nota Davenport–Heilbronn è un carattere moltiplicativo di questo gruppo; la somma di Gauss è la correlazione fra il carattere moltiplicativo e il carattere additivo:
[
	au(chi)=sum_{xinmathbf F_7^	imes}
chi(x)e^{2pi ix/7}.
]
Questa formula ora ha una collocazione naturale nella coordinata affine dei 49 stati. In particolare, (sqrt7) è la norma della trasformata di Fourier di un carattere moltiplicativo primitivo.

## 5. Limite fondamentale: la mappa non conserva l'adiacenza cubica

La biiezione (Phi) non è un isomorfismo fra il grafo (Q_3) indotto sui sette vertici non nulli e il ciclo di Cayley di (mathbf F_7). Il sottografo indotto da (Q_3) su (S=mathbf F_2^3setminus{0}) ha 9 spigoli e gradi non costanti; il ciclo (C_7) ha 7 spigoli ed è 2-regolare.

Con la numerazione precedente, gli spigoli del sottografo cubico hanno differenze di etichetta modulo 7 non costanti. Perciò:
- la trasformata di Fourier su (mathbf F_7^2) non diagonalizza automaticamente il Laplaciano cubicale Q6;
- il ciclo di Singer coordina i sette stati ma non è un'automorfismo del grafo cubico con la sua adiacenza standard;
- ogni confronto fra operatori deve usare la matrice di trasporto della biiezione e misurare esplicitamente il commutatore.

Questo limite è importante: impedisce di trasformare una corrispondenza di insiemi in una falsa equivalenza spettrale.

## 6. Test operatoriale da eseguire

Sia (P) la matrice di permutazione indotta da (Phi_6), che trasporta le coordinate esagrammatiche nelle coordinate (mathbf P^1(mathbf F_7)^2). Per il Laplaciano di grafo (L_{Q_6}), si confronti
[
L_{mathrm{aff}}=P L_{Q_6}P^{-1}
]
con gli operatori di traslazione su (mathbf F_7^2). Il commutatore con le traslazioni
[
[L_{mathrm{aff}},T_{(1,0)}],qquad
[L_{mathrm{aff}},T_{(0,1)}]
]
misura esattamente il difetto di invarianza affine. Se fosse nullo, la Fourier additiva diagonalizzerebbe il Laplaciano; non lo si assume.

Per le 1-forme e 2-forme cubicali, il test corretto non è soltanto sui vertici: occorre trasportare (D_0,D_1) e verificare la compatibilità dei complessi, preservando (D_1D_0=0). La biiezione sui vertici non induce automaticamente una mappa di celle.

## 7. Stato epistemico

**Dimostrato per costruzione:** (A) è un ciclo di ordine 7 sui sette vettori non nulli; (Phi) è una biiezione trigrammi (leftrightarrowmathbf P^1(mathbf F_7)); (T	imes T) corrisponde alla decomposizione proiettiva (1+7+7+49); il blocco misto corrisponde a (mathbf F_7^2).

**Classico:** Fourier additiva su (mathbf F_7^2), caratteri moltiplicativi di (mathbf F_7^	imes), somma di Gauss di modulo (sqrt7), serie (f_3) di Balanzario–Sánchez-Ortiz.

**Non dimostrato e non presunto:** equivalenza dei grafi, equivalenza dei complessi cellulari, diagonalizzazione dei Laplaciani Q6 tramite Fourier su (mathbf F_7^2), identificazione degli autovettori Hodge–Whitney con caratteri di Dirichlet.

## 8. Riferimenti

- E. P. Balanzario, J. Sánchez-Ortiz, “Zeros of the Davenport–Heilbronn counterexample”, *Mathematics of Computation* 76 (2007), 2045–2049, §4, in particolare la serie (9): https://doi.org/10.1090/S0025-5718-07-01999-0
- H. Davenport, H. Heilbronn, “On the zeros of certain Dirichlet series”, *J. London Math. Soc.* 11 (1936), 181–185, 307–312.
- Per la teoria delle somme di Gauss e delle funzioni L di caratteri primitivi, si veda la trattazione standard delle equazioni funzionali dei caratteri di Dirichlet: https://www.homepages.ucl.ac.uk/~ucahpet/IANTnotes2018.pdf

## 9. Prossimo lemma computazionale

Costruire la matrice (P), calcolare (P L_{Q_6}P^{-1}), le due traslazioni affini e i commutatori. Poi ripetere il confronto per i blocchi di (D_0,D_1), nonché per le proiezioni esatte/co-esatte del risultato Hodge–Whitney #846. Solo se un sottospazio è invariante si potrà attribuirgli un'etichetta di carattere o un'interpretazione aritmetica.
