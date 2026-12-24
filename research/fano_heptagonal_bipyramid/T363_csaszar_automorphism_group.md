# T363 — Gruppo completo delle simmetrie della coppia Fano–Császár

**Stato:** certificato combinatorio finito esatto, ottenuto enumerando tutte le (7!=5040) permutazioni dei vertici. Si tratta di automorfismi del complesso simpliciale astratto, non necessariamente di isometrie della sua specifica realizzazione geometrica.

## 1. Oggetto

Con indici in (mathbb Z/7mathbb Z), consideriamo i due sistemi già definiti in T360:
[
A_i={i,i+1,i+3},qquad B_i={i,i+2,i+3}.
]
Ciascuno è uno Steiner triple system (S(2,3,7)), cioè una copia del piano di Fano. Le due famiglie sono disgiunte e
[
C=Acup B
]
è l'insieme delle 14 facce triangolari della triangolazione toroidale di Császár.

Definiamo:
[
egin{aligned}
operatorname{Aut}(A)&={sigmain S_7:sigma(A)=A},\
operatorname{Aut}(B)&={sigmain S_7:sigma(B)=B},\
operatorname{Aut}(C)&={sigmain S_7:sigma(C)=C}.
end{aligned}
]
Per la coppia ordinata distinguiamo il sottogruppo che conserva entrambi i sistemi e il coset di trasformazioni che li scambia.

## 2. Certificato esaustivo

L'enumerazione di tutte le 5040 permutazioni dà:
[
|operatorname{Aut}(A)|=|operatorname{Aut}(B)|=168,
]
[
|{sigma:sigma(A)=A, sigma(B)=B}|=21,
]
[
|{sigma:sigma(A)=B, sigma(B)=A}|=21,
]
e
[
oxed{|operatorname{Aut}(C)|=42.}
]
Ogni automorfismo di (C) preserva la coppia ({A,B}) come insieme: o conserva separatamente A e B, oppure li scambia. Il test confronta anche l'intero gruppo enumerato con la famiglia affine descritta qui sotto.

## 3. Identificazione come gruppo affine

Identificando i sette vertici con (mathbb F_7), il gruppo completo è
[
oxed{operatorname{Aut}(C)congoperatorname{AGL}(1,7)
      ={xmapsto ax+b: ainmathbb F_7^	imes, binmathbb F_7}.}
]
Ha ordine (7cdot6=42). Sia
[
r(x)=x+1,qquad h(x)=3x.
]
Allora (r) ha ordine 7, (h) ha ordine 6, h scambia A e B, e
[
hrh^{-1}=r^3.
]
Ne segue la presentazione semidiretta
[
oxed{operatorname{Aut}(C)cong C_7times C_6.}
]

Il sottogruppo che preserva separatamente A e B è
[
{xmapsto ax+b: ain{1,2,4}, binmathbb F_7}
cong C_7times C_3,
]
di ordine 21. I moltiplicatori (3,5,6), che sono i non-quadrati di (mathbb F_7^	imes), forniscono il coset di 21 trasformazioni che scambiano A e B.

La distribuzione degli ordini degli elementi è:
| Ordine | Numero |
|---:|---:|
| 1 | 1 |
| 2 | 7 |
| 3 | 14 |
| 6 | 14 |
| 7 | 6 |
| **Totale** | **42** |

## 4. Confronto con il piano di Fano

Il gruppo di automorfismi di ciascun sistema di Steiner è (GL(3,2)), di ordine 168. La triangolazione completa di Császár impone però la conservazione simultanea dell'unione delle due famiglie: il gruppo scende a un sottogruppo affine di ordine 42.

Quindi non si deve identificare (GL(3,2)) con (operatorname{Aut}(C)). Il rapporto degli ordini è (168/42=4), ma il contenuto strutturale è l'intersezione dei vincoli d'incidenza dei due sistemi, non una semplice riduzione geometrica per fattore quattro.



## 5. Il ciclo di Singer: il ponte fra Fano e Császár

Il ciclo di Singer non è una semplice rotazione disegnata sul poligono: è un elemento lineare di ordine 7 di \(GL(3,2)\), che agisce regolarmente sui sette vettori non nulli di \(\mathbb F_2^3\). «Regolarmente» significa che, fissato un punto non nullo, i suoi sette iterati sono tutti e soli i sette punti; nessun punto è fissato da una potenza non identica.

### 5.1 Costruzione con il campo a otto elementi

Si può costruire \(\mathbb F_8\) come estensione di \(\mathbb F_2\). Se \(\alpha\) è radice del polinomio primitivo
\[
p_A(t)=t^3+t+1,
\qquad \alpha^3=\alpha+1,
\]
allora \(\alpha\) ha ordine moltiplicativo 7. I sette punti del piano di Fano sono
\[
1,\alpha,\alpha^2,\ldots,\alpha^6.
\]
La moltiplicazione \(x\mapsto\alpha x\) li percorre in un unico ciclo. Una retta è un insieme \(\{x,y,x+y\}\); poiché
\[
1+\alpha=\alpha^3,
\]
una retta rappresentativa è \(\{1,\alpha,\alpha^3\}\). Moltiplicandola successivamente per \(\alpha^i\) si ottiene il sistema ciclico
\[
A_i=\{i,i+1,i+3\}\quad (i\bmod 7).
\]

Per il secondo sistema si usa un'altra identificazione del campo con le potenze del ciclo:
\[
p_B(t)=t^3+t^2+1,
\qquad \beta^3=\beta^2+1.
\]
Anche \(\beta\) è primitivo di ordine 7 e
\[
1+\beta^2=\beta^3.
\]
La retta rappresentativa \(\{1,\beta^2,\beta^3\}\), moltiplicata per tutte le potenze di \(\beta\), dà
\[
B_i=\{i,i+2,i+3\}\quad (i\bmod 7).
\]

Quindi A e B sono due sistemi di Fano distinti, entrambi percorsi da un ciclo di Singer. I due polinomi primitivi descrivono due codifiche di campo coerenti con le due differenza-set cicliche; non si deve confondere l'etichetta esponente \(i\in\mathbb Z/7\mathbb Z\) con il vettore coordinato in \(\mathbb F_2^3\).

### 5.2 Matrici esplicite su \(\mathbb F_2^3\)

Nella base \((1,\alpha,\alpha^2)\), la moltiplicazione per \(\alpha\) è
\[
M_A=
\begin{pmatrix}
0&0&1\\
1&0&1\\
0&1&0
\end{pmatrix}.
\]
Nella base \((1,\beta,\beta^2)\), la moltiplicazione per \(\beta\) è
\[
M_B=
\begin{pmatrix}
0&0&1\\
1&0&0\\
0&1&1
\end{pmatrix}.
\]
Entrambe soddisfano \(M^7=I\), non hanno orbite non nulle più corte e percorrono tutti i sette vettori non nulli. Sono dunque elementi di ordine 7 di \(GL(3,2)\), cioè cicli di Singer.

Sulle etichette cicliche, entrambe sono rappresentate dalla stessa permutazione
\[
r:i\longmapsto i+1,
\qquad r=(0\ 1\ 2\ 3\ 4\ 5\ 6).
\]
Questo spiega perché il sottogruppo \(C_7=\langle r\rangle\) è comune ai due sistemi e compare come sottogruppo normale del gruppo completo di Császár.

### 5.3 Normalizzatore e gruppo di ordine 42

Il normalizzatore di un sottogruppo di Singer in \(GL(3,2)\) ha ordine 21 ed è isomorfo a
\[
C_7\rtimes C_3.
\]
Nel gruppo della coppia di sistemi, le trasformazioni affini \(i\mapsto ai+b\) con \(a\in\{1,2,4\}\) preservano A e B separatamente. I moltiplicatori \(a\in\{3,5,6\}\) scambiano A e B. In particolare \(h(i)=3i\) ha ordine 6 e
\[
hrh^{-1}=r^3.
\]
Perciò
\[
\operatorname{Aut}(A\cup B)
\cong C_7\rtimes C_6
\cong\operatorname{AGL}(1,7),
\]
di ordine 42. Il ciclo di Singer è il fattore ciclico normale \(C_7\); il gruppo di ordine 42 aggiunge le trasformazioni che lo normalizzano, comprese quelle che scambiano i due piani di Fano.

### 5.4 Cosa è e cosa non è stato identificato

- **Identificazione esatta:** la permutazione ciclica comune sui sette vertici è un ciclo di Singer per ciascuna delle due strutture di Fano, con le rispettive codifiche \(\mathbb F_8\).
- **Non è una rotazione euclidea automatica:** l'ordine 7 è un fatto di azione lineare/combinatoria; non afferma che la realizzazione toroidale di Császár abbia una simmetria rigida euclidea di ordine 7.
- **Non è ancora un sollevamento Q6:** le matrici \(M_A,M_B\) agiscono sul quoziente \(\mathbb F_2^3\). La loro compatibilità con un'azione specifica sui 64 stati va dimostrata separatamente.

## 6. Ambito e limiti

- **EXACT_CERTIFICATE:** conteggi dei gruppi ottenuti per enumerazione completa di (S_7); identificazione con le 42 mappe affini; sottogruppo di ordine 21 e coset di scambio; relazioni dei generatori; distribuzione degli ordini.
- Il risultato riguarda l'automorfismo del complesso simpliciale astratto (C). Non prova che tutte le 42 permutazioni siano realizzate da isometrie euclidee della particolare immersione del toro.
- Non è una deformazione continua del toro in una bipiramide eptagonale: le caratteristiche di Eulero restano rispettivamente 0 e 2.
- La compatibilità di questo gruppo con l'azione completa su Q6 è una domanda successiva. T363 non afferma che tutti i 42 automorfismi si sollevino attraverso il quoziente (Q_6\to\mathbb F_2^3).

## Riproduzione

Dalla root del repository:
```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -p 'test_csaszar_automorphism_group.py' -v
python research/fano_heptagonal_bipyramid/csaszar_automorphism_group.py
```
