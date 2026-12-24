# T360 — Coppia ciclica di Fano e toro di Császár a sette vertici

**Stato:** certificato combinatorio finito esatto. Il risultato è una triangolazione combinatoria del toro; non si afferma una realizzazione euclidea, una deformazione di Jessen o una trasformazione continua.

## 1. Tre domini distinti

Separiamo:
- le traslazioni affini dell'insieme degli otto stati \(V=\mathbb F_2^3\);
- l'azione lineare di \(GL(3,2)\) sui sette vettori non nulli (piano di Fano);
- l'incidenza delle facce e la topologia del complesso di Császár a 7 vertici e 14 facce.

Una traslazione non nulla non preserva i sette vettori non nulli: manda il vettore di traslazione in zero. È quindi un'azione sugli otto stati, non un automorfismo del piano di Fano.

## 2. Due sistemi ciclici di Fano

Gli indici sono in \(\mathbb Z/7\mathbb Z\). Poniamo
\[
A_i=\{i,i+1,i+3\},\qquad B_i=\{i,i+2,i+3\}.
\]
Ciascuna famiglia separatamente è uno Steiner triple system su sette punti: ogni coppia non ordinata compare in esattamente una terna. Le famiglie sono disgiunte e la loro unione contiene 14 terne distinte.

Per \(R(i)=i+1\) e \(S(i)=-i\):
\[
R^7=S^2=1,\qquad SRS=R^{-1},\qquad S(A_i)=B_{-i-3}.
\]
L'azione diedrale preserva l'unione delle due famiglie e la riflessione le scambia.

## 3. Realizzazione esatta su F_8

Usiamo
\[
\mathbb F_8=\mathbb F_2[\alpha]/(\alpha^3+\alpha+1),\quad \alpha^3=\alpha+1,
\]
nella base \((1,\alpha,\alpha^2)\). Codificando \((a,b,c)\) con \(a+2b+4c\), la moltiplicazione per \(\alpha\) è
\[
M=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}.
\]
Le potenze \(1,\alpha,\ldots,\alpha^6\) hanno codici
\[
1,2,4,3,6,7,5.
\]
Il test controlla che la moltiplicazione per \(\alpha\) cicli tutti i sette elementi non nulli e abbia ordine esattamente 7. L'inversione \(\alpha^i\mapsto\alpha^{-i}\) è una permutazione, non viene dichiarata \(\mathbb F_2\)-lineare.

## 4. Il complesso a 14 facce

Prendiamo i vertici \(0,\ldots,6\), tutti i 21 spigoli e le 14 facce
\[
K_2=\{A_0,\ldots,A_6,B_0,\ldots,B_6\}.
\]
L'audit esatto certifica:

1. ciascuno dei 21 spigoli appartiene a esattamente due triangoli;
2. il link di ciascun vertice è un unico ciclo di lunghezza 6;
3. le 14 facce ammettono orientazioni coerenti; la somma orientata dei bordi è zero;
4. lo scheletro di dimensione uno è connesso;
5. la caratteristica di Eulero è \(7-21+14=0\).

Ne segue una superficie triangolata connessa, chiusa e orientabile, di caratteristica zero. Per la classificazione delle superfici compatte connesse orientabili, il genere è uno: è un toro combinatorio. Questo è il complesso toroidale di Császár a sette vertici.

## 5. Ambito e non-asserzioni

- **PROVED / EXACT_CERTIFICATE:** famiglie cicliche, incidenza delle coppie, relazioni D7, scambio delle famiglie, ciclo moltiplicativo di F_8, link, orientazione coerente e caratteristica di Eulero.
- **OPEN:** una realizzazione geometrica specificata in \(\mathbb R^3\), con coordinate e verifica dell'immersione; un operatore geometrico Jessen/Jitterbug compatibile con questo complesso.
- La bipiramide eptagonale ha \((V,E,F)=(9,21,14)\) e \(\chi=2\); questo complesso ha \((7,21,14)\) e \(\chi=0\). Non sono superfici omeomorfe. La relazione cambia l'incollamento combinatorio, non è una deformazione continua che preserva la topologia.
- “Sistema Jessen–Fano–Császár” è un'etichetta di lavoro per i tre domini, non un teorema che afferma una trasformazione geometrica tra tutti e tre.

## Riproduzione

~~~bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -p 'test_jessen_fano_csaszar.py' -v
python research/fano_heptagonal_bipyramid/jessen_fano_csaszar.py
~~~
