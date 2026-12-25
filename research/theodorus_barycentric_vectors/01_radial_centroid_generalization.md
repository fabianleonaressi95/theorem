# Vettori radiali verso i baricentri nella spirale di Teodoro

**Stato epistemico:**  
- **EXACT_CERTIFICATE** — identità del raggio baricentrico per i triangoli consecutivi standard della spirale di Teodoro, sotto le ipotesi esplicitate.  
- **OPEN** — estensione sistematica a famiglie arbitrarie di triangoli, Tree Grid, spirale di Kristall e celle del Q6.  
- **Non dichiarato Lean-verified:** questa nota registra una derivazione matematica; non contiene ancora una formalizzazione Lean né un'esecuzione di test.

## 1. Idea generale

Fissata un'origine comune (O), si può associare a ogni triangolo (T=(A,B,C)) il vettore dall'origine al suo baricentro:

\[
G(T)=\frac{A+B+C}{3},\qquad
\vec v_G(T)=G(T)-O.
\]

In coordinate vettoriali con (O=0):

\[
\boxed{\vec v_G(T)=\frac{\vec{OA}+\vec{OB}+\vec{OC}}{3}.}
\]

Questa costruzione non richiede che il punto terminale del vettore sia un vertice del triangolo: il vettore può terminare nel baricentro. La stessa idea si può applicare ad altri centri notevoli, purché siano definiti in modo non degenere per la configurazione considerata.

## 2. Caso dei triangoli consecutivi di Teodoro

Sia (T_n=(O,P_n,P_{n+1})) il triangolo rettangolo standard della spirale, con angolo retto in (P_n), e siano soddisfatte le condizioni

\[
|OP_n|^2=n,\qquad |P_nP_{n+1}|=1.
\]

La perpendicolarità in (P_n) dà

\[
(P_{n+1}-P_n)\cdot P_n=0
\]

e dunque

\[
P_n\cdot P_{n+1}=|P_n|^2=n.
\]

Inoltre, per Pitagora,

\[
|OP_{n+1}|^2=n+1.
\]

Il baricentro del triangolo è

\[
G_n=\frac{O+P_n+P_{n+1}}{3}
=\frac{P_n+P_{n+1}}{3}.
\]

Pertanto

\[
\begin{aligned}
9|OG_n|^2
&=|P_n+P_{n+1}|^2\\
&=|P_n|^2+|P_{n+1}|^2+2P_n\cdot P_{n+1}\\
&=n+(n+1)+2n\\
&=4n+1.
\end{aligned}
\]

Si ottiene l'identità esatta

\[
\boxed{|OG_n|=\frac{\sqrt{4n+1}}{3}.}
\]

La formula dipende dalle ipotesi geometriche sopra elencate; non va estesa automaticamente a triangoli qualsiasi o a una diversa convenzione d'indicizzazione.

## 3. Tre famiglie vettoriali

Per la successione dei vertici e dei baricentri si distinguono:

- vettori radiali ai vertici: \(\vec r_n=P_n-O\);
- vettori radiali baricentrici: \(\vec g_n=G_n-O\);
- vettori di trasporto fra baricentri consecutivi: \(\vec t_n=G_{n+1}-G_n\).

Nel caso standard:

\[
\boxed{\vec g_n=\frac{\vec r_n+\vec r_{n+1}}{3}.}
\]

Questa è una trasformazione lineare della successione dei vettori ai vertici in una successione di vettori baricentrici.

## 4. Generalizzazione a triangoli arbitrari

Per ogni triangolo euclideo con vertici (A,B,C), il baricentro è la media affine dei tre vertici. Scelta un'origine (O), il vettore radiale è

\[
\vec v_G=\frac{(A-O)+(B-O)+(C-O)}{3}.
\]

Questa formula è indipendente dalla scelta delle coordinate: cambiando origine, i punti e i vettori si trasformano coerentemente. La formula specifica \(\sqrt{4n+1}/3\), invece, è propria della geometria della spirale standard descritta nella sezione 2.

## 5. Estensioni da studiare

1. Sostituire il baricentro con ortocentro, incentro e circocentro, specificando condizioni di esistenza e degenerazione.
2. Studiare le successioni dei vettori radiali e di trasporto e i loro invarianti.
3. Applicare la costruzione a triangoli contenuti in celle o sottostrutture di Tree Grid e della spirale di Kristall.
4. Per il Q6, definire separatamente la geometria delle configurazioni e le mappe vettoriali; non identificare automaticamente una costruzione euclidea con una struttura combinatoria.

Questi punti sono un programma di ricerca, non risultati già dimostrati.

## 6. Formulazione sintetica

**Principio di generazione baricentrica radiale (definizione di lavoro).** Data una famiglia \(\mathcal T\) di triangoli nel piano e un'origine fissata (O), si considera la famiglia

\[
\mathcal G_O(\mathcal T)
=\{G(T)-O:T\in\mathcal T\}.
\]

Il principio è una definizione generale. Le proprietà spettrali, di densità, di simmetria o di compatibilità con Tree Grid/Kristall devono essere formulate e dimostrate separatamente.
