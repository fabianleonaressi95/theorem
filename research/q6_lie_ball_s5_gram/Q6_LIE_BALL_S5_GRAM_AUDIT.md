# Q6, sfera antipodale S^5, matrice di Gram e confronto con Wyler–Lie ball

**Autore:** Fabian Leo Naressi  
**Stato:** audit matematico e numerico; nessuna derivazione fisica di \(\alpha\) o \(G\) rivendicata.  
**Classificazione:** `PROVED` per le identità finite-dimensionali dimostrate qui; `NUMERIC` per i confronti numerici; `OPEN` per il ponte fisico con Wyler.

## 1. Scopo e disciplina epistemica

Questo documento raccoglie il percorso geometrico che collega:

1. i due tetraedri inscritti nel cubo e la loro intersezione ottaedrica;
2. il confronto euristico attribuito a David Wilcock tra la frazione \(2/3\) e la mantissa di \(h\);
3. la costante elettrostatica \(\varepsilon_0\) e la costante di struttura fine \(\alpha\);
4. la formula di Wyler e il dominio di Lie (Lie ball);
5. la rappresentazione delle 64 configurazioni binarie Q6 su una sfera \(S^5\);
6. la matrice di Gram, la sua distribuzione angolare e il suo spettro esatto.

Le identità combinatorie e lineari non devono essere confuse con una derivazione delle costanti fondamentali. In particolare, la vicinanza numerica di due mantisse dipende dalle unità e non costituisce da sola un invariante fisico.

## 2. Geometria dei tetraedri inscritti nel cubo

Sia il cubo di lato \(a\), con vertici in \([0,a]^3\). I vertici si dividono in due classi secondo la parità della somma delle coordinate binarie. Ciascuna classe di quattro vertici è un tetraedro regolare.

Le lunghezze caratteristiche sono:

- spigolo del cubo: \(a\);
- diagonale di faccia: \(a\sqrt2\);
- diagonale dello spazio: \(a\sqrt3\).

I due tetraedri regolari hanno ciascuno volume

\[
V_T=\frac{a^3}{3}.
\]

La loro intersezione è l'ottaedro regolare centrale di volume

\[
V_O=\frac{a^3}{6}.
\]

Quindi il volume dell'unione è

\[
V(T_1\cup T_2)=2V_T-V_O=\frac{a^3}{2},
\]

mentre la somma additiva dei due volumi, che conta due volte l'intersezione, è

\[
V_T+V_T=\frac{2a^3}{3}.
\]

**Precisazione:** \(2a^3/3\) è la somma dei volumi dei tetraedri, non il volume della loro unione.

## 3. Il confronto euristico con la mantissa di Planck

La costante di Planck è

\[
h=6.62607015\times10^{-34}\;\mathrm{J\,s}
\]

ed è esatta nel SI moderno. La sua mantissa numerica è però legata alla scelta delle unità.

Nel confronto attribuito a Wilcock, il fattore geometrico \(2/3\) viene moltiplicato per 10:

\[
10\cdot\frac23=\frac{20}{3}=6.666666\ldots
\]

Confrontandolo con la mantissa di \(h\):

\[
\Delta=\frac{20}{3}-6.62607015
=0.040596516666\ldots
\]

e lo scarto relativo rispetto a \(20/3\) è

\[
\delta=\frac{\Delta}{20/3}
\simeq0.0060894775.
\]

Questo numero è adimensionale. Non è la permittività del vuoto: \(\varepsilon_0\) ha unità \(\mathrm{F/m}\). Inoltre la mantissa di \(h\) non è un numero adimensionale invariante.

**Stato: NUMERIC / interpretazione fisica OPEN.** La somiglianza numerica è uno spunto da sottoporre a test invarianti, non una derivazione di \(h\) o di \(G\).

## 4. Permittività del vuoto e costante di struttura fine

La legge di Coulomb è

\[
F=\frac{|q_1q_2|}{4\pi\varepsilon_0r^2},
\qquad
\varepsilon_0=\frac{|q_1q_2|}{4\pi Fr^2}.
\]

La relazione con la costante di struttura fine è

\[
\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}
=\frac{e^2}{2\varepsilon_0hc},
\]

da cui

\[
\boxed{\varepsilon_0=\frac{e^2}{2\alpha hc}.}
\]

Nel SI attuale \(e,h,c\) sono esatti, mentre \(\alpha\) è determinata sperimentalmente; quindi \(\varepsilon_0\) è derivata da questa relazione. Un confronto tra \(\varepsilon_0\) ricostruita da una formula teorica per \(\alpha\) e il valore CODATA non è un test indipendente da \(\alpha\).

Valori di riferimento usati nell'audit (CODATA 2022, arrotondati):

\[
\alpha\simeq0.0072973525643,
\qquad
\varepsilon_0\simeq8.8541878188\times10^{-12}\;\mathrm{F/m}.
\]

La permittività non va interpretata come perdita di energia del fotone o come attenuazione: è il parametro che compare nella relazione elettrostatica nel SI.

## 5. Energie elettrostatiche e gravitazionali sulle configurazioni del cubo

Per due cariche puntiformi \(+e\) a distanza \(r\),

\[
U(r)=\frac{e^2}{4\pi\varepsilon_0r}
=\frac{\alpha\hbar c}{r}.
\]

Per distanze cubiche \(a,a\sqrt2,a\sqrt3\), i contributi sono rispettivamente

\[
\frac{\alpha\hbar c}{a},\quad
\frac{\alpha\hbar c}{a\sqrt2},\quad
\frac{\alpha\hbar c}{a\sqrt3}.
\]

### Tetraedro

Sei coppie a distanza \(a\sqrt2\):

\[
W_T=6\frac{\alpha\hbar c}{a\sqrt2}
=\frac{3\sqrt2\,\alpha\hbar c}{a}.
\]

### Ottaedro

Dodici coppie sui lati a distanza \(a/\sqrt2\) e tre coppie opposte a distanza \(a\):

\[
W_O=\frac{(12\sqrt2+3)\alpha\hbar c}{a}.
\]

### Cubo

Dodici coppie a distanza \(a\), dodici a distanza \(a\sqrt2\), quattro a distanza \(a\sqrt3\):

\[
W_C=\frac{\left(12+6\sqrt2+\frac4{\sqrt3}\right)\alpha\hbar c}{a}.
\]

Sono somme esatte per cariche puntiformi nelle posizioni indicate; non sono modelli completi di particelle reali.

Per masse uguali \(m\), la somma gravitazionale ha la stessa struttura geometrica con \(\alpha\hbar c\) sostituito da \(Gm^2\). Il rapporto tra i contributi elettrico e gravitazionale è quindi

\[
\frac{\alpha}{\alpha_G(m)},\qquad
\alpha_G(m)=\frac{Gm^2}{\hbar c}.
\]

La geometria comune si cancella nel rapporto. La sola configurazione tetraedrica non spiega il rapporto tra interazione elettromagnetica e gravitazionale.

## 6. Formula di Wyler e Lie ball

La formula di Wyler per la costante di struttura fine è

\[
\alpha_W=
\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\cdot5!}\right)^{1/4}
=
\frac{9}{16\pi^3}\left(\frac{\pi}{120}\right)^{1/4}.
\]

Numericamente,

\[
\alpha_W\simeq0.007297348130031834,
\qquad
\alpha_W^{-1}\simeq137.0360824481643.
\]

Il dominio simmetrico associato al Lie ball in cinque dimensioni reali è

\[
D^5=SO(5,2)/(SO(5)\times SO(2)),
\]

di dimensione complessa 5 (dimensione reale 10). Nella normalizzazione comunemente usata nella formula:

\[
V(D^5)=\frac{\pi^5}{2^4\,5!}
=\frac{\pi^5}{1920},
\]

\[
V(Q^5)=\frac{8\pi^3}{3},
\qquad
V(S^4)=\frac{8\pi^2}{3},
\]

e la formula può essere scritta

\[
\alpha_W=
\frac{8\pi\,V(D^5)^{1/4}}{V(Q^5)V(S^4)}.
\]

Le normalizzazioni e il significato preciso del fattore di bordo \(Q^5\) vanno mantenuti secondo la convenzione della derivazione: non identificare senza dimostrazione \(Q^5\) con l'intero bordo topologico del dominio.

Con il valore CODATA 2022 sopra riportato:

\[
\frac{\alpha-\alpha_W}{\alpha_W}
\simeq6.07655\times10^{-7}
\simeq0.607655\;\mathrm{ppm}.
\]

La permittività ricavata sostituendo \(\alpha_W\) nella relazione SI è circa

\[
\varepsilon_{0,W}\simeq8.8541931991\times10^{-12}\;\mathrm{F/m}.
\]

La differenza rispetto al valore CODATA è circa \(5.38\times10^{-18}\;\mathrm{F/m}\), coerente con lo scarto relativo in \(\alpha\). Non costituisce una verifica indipendente.

**Stato: NUMERIC.** La concordanza è notevole ma non dimostra che la formula di Wyler sia una derivazione fisica accettata della costante di struttura fine.

## 7. Le 64 configurazioni Q6 come punti di una sfera \(S^5\)

Sia

\[
b=(b_1,\ldots,b_6)\in\{0,1\}^6,
\qquad
k=\sum_{i=1}^6b_i.
\]

Definiamo il vettore centrato

\[
y_b=b-\frac{k}{6}\mathbf1
\]

e la coordinata scalare lungo la direzione uniforme

\[
t_b=\frac{k-3}{\sqrt6}.
\]

Allora \(y_b\in H\), dove

\[
H=\{x\in\mathbb R^6:\sum_i x_i=0\}
\]

è uno spazio euclideo di dimensione 5. Si ha

\[
\|y_b\|^2
=k-\frac{k^2}{6}
=\frac{k(6-k)}6,
\]

\[
t_b^2=\frac{(k-3)^2}{6}.
\]

Sommando:

\[
\|y_b\|^2+t_b^2
=\frac{k(6-k)+(k-3)^2}{6}
=\frac32.
\]

Poniamo

\[
X_b=\sqrt{\frac23}\,(t_b,y_b)
\in\mathbb R\oplus H\cong\mathbb R^6.
\]

Segue l'identità esatta

\[
\boxed{\|X_b\|^2=1.}
\]

Dunque le 64 configurazioni binarie sono 64 punti distinti della sfera unitaria \(S^5\subset\mathbb R^6\). Equivalentemente, dopo l'identificazione ortogonale \(\mathbb R\oplus H\cong\mathbb R^6\),

\[
\boxed{X_b=\sqrt{\frac23}\left(b-\frac12\mathbf1\right).}
\]

Questa è una versione centrata e normalizzata dei vertici del 6-cubo.

### Classi per peso

\[
\begin{array}{c|rrrrrrr}
k&0&1&2&3&4&5&6\\
\hline
\#&1&6&15&20&15&6&1\\
\|z_b\|^2&0&5/9&8/9&1&8/9&5/9&0\\
X_b^{(0)}&-1&-2/3&-1/3&0&1/3&2/3&1
\end{array}
\]

dove \(z_b=\sqrt{2/3}\,y_b\) e \(X_b^{(0)}=\sqrt{2/3}\,t_b\). La relazione è

\[
(X_b^{(0)})^2+\|z_b\|^2=1.
\]

La proiezione su \(H\) da sola identifica le configurazioni di peso 0 e 6 nell'origine; conservando la coordinata scalare si recuperano tutte le 64 configurazioni.

### Complementazione antipodale

Per

\[
J(b)=\mathbf1-b
\]

si ha

\[
k(J(b))=6-k(b),\quad
y_{J(b)}=-y_b,\quad
t_{J(b)}=-t_b,
\]

e pertanto

\[
\boxed{X_{J(b)}=-X_b.}
\]

Le 64 configurazioni formano 32 coppie antipodali. La complementazione Q6 coincide esattamente con l'antipodalità della sfera.

## 8. Metrica canonica: nessun parametro di correzione libero

Consideriamo la famiglia

\[
Q_{a,c}(b)=a\|y_b\|^2+c\,t_b^2.
\]

Per \(k=0\), \(Q_{a,c}=3c/2\); per \(k=3\), \(Q_{a,c}=3a/2\). Se si richiede che tutti i 64 punti abbiano la stessa norma, necessariamente

\[
a=c.
\]

La metrica euclidea originale assegna quindi lo stesso peso alle componenti scalare e a somma nulla. Non è lecito scegliere un coefficiente libero per adattare la differenza di circa 0.607655 ppm.

## 9. Matrice di Gram: formula esatta

Per \(b,c\in\{0,1\}^6\), sia \(d_H(b,c)\) la distanza di Hamming. Poiché

\[
\|X_b-X_c\|^2=\frac23d_H(b,c)
\]

e \(\|X_b\|=\|X_c\|=1\), si ottiene

\[
2-2\langle X_b,X_c\rangle
=\frac23d_H(b,c).
\]

Quindi la matrice di Gram \(G\in\mathbb R^{64\times64}\) è

\[
\boxed{G_{bc}=\langle X_b,X_c\rangle
=1-\frac{d_H(b,c)}3.}
\]

La matrice dipende solo dalla distanza di Hamming. I sette valori possibili sono:

\[
\begin{array}{c|rrrrrrr}
d_H&0&1&2&3&4&5&6\\
\hline
G_{bc}&1&2/3&1/3&0&-1/3&-2/3&-1
\end{array}
\]

Per ogni riga, le molteplicità sono

\[
\boxed{1,6,15,20,15,6,1.}
\]

Quindi:
- distanza 3 equivale a ortogonalità;
- distanza 6 equivale ad antipodalità;
- la distribuzione angolare è la riga binomiale di ordine 6.

## 10. Spettro esatto della matrice di Gram

Sia \(J_{64}\) la matrice di tutti 1 e sia \(D\) la matrice delle distanze di Hamming. Allora

\[
G=J_{64}-\frac13D.
\]

Per ogni sottoinsieme \(S\subseteq\{1,\ldots,6\}\), definiamo il carattere di Walsh

\[
\chi_S(b)=(-1)^{\sum_{i\in S}b_i}.
\]

I 64 caratteri di Walsh formano una base ortogonale di autovettori.

Per la matrice \(D\):
- sul carattere costante \(S=\varnothing\), l'autovalore è \(192\);
- sui sei caratteri con \(|S|=1\), l'autovalore è \(-32\);
- sui 57 caratteri con \(|S|\ge2\), l'autovalore è \(0\).

La matrice \(J_{64}\) ha autovalore 64 sul carattere costante e zero sugli altri caratteri. Ne segue:

\[
\boxed{
\operatorname{Spec}(G)=
\left\{\frac{32}{3}\text{ con molteplicità }6,
\quad
0\text{ con molteplicità }58
\right\}.
}
\]

Quindi

\[
\boxed{\operatorname{rank}(G)=6,\qquad
\operatorname{tr}(G)=64.}
\]

La molteplicità zero 58 è coerente con il fatto che 64 punti sono rappresentati in uno spazio di dimensione 6. I sei autovalori positivi certificano che i punti generano tutto \(\mathbb R^6\).

## 11. Schema di associazione binario e algebra di Bose–Mesner

Definiamo le sette matrici di distanza \(A_d\) con

\[
(A_d)_{bc}=1\iff d_H(b,c)=d.
\]

Allora

\[
G=\sum_{d=0}^{6}\left(1-\frac d3\right)A_d.
\]

Le matrici \(A_0,\ldots,A_6\) generano l'algebra di Bose–Mesner dello schema di associazione binario \(H(6,2)\). La base di Walsh diagonalizza simultaneamente queste matrici; gli autovalori sono espressi tramite i polinomi di Krawtchouk.

Questa struttura separa:
- combinatoria: le matrici \(A_d\);
- geometria: i coefficienti \(1-d/3\);
- spettro: i caratteri di Walsh / polinomi di Krawtchouk.

Il calcolo esplicito delle relazioni di prodotto \(A_iA_j\) e della tabella completa dei polinomi di Krawtchouk è un'estensione naturale dell'audit, non è necessario per la formula di Gram già dimostrata.


### 11.1 Tabella completa degli autovalori di Krawtchouk

Fissiamo la convenzione: la riga \(j\) indica il peso del carattere di Walsh \(\chi_S\), con \(|S|=j\); la colonna \(i\) indica la matrice di distanza \(A_i\). L'autovalore di \(A_i\) su tale carattere è

\[
K_i(j)=\sum_{\ell=0}^{i}(-1)^\ell
\binom{j}{\ell}\binom{6-j}{i-\ell},
\]

dove i coefficienti binomiali fuori intervallo sono zero. La tabella completa è

\[
\begin{array}{c|rrrrrrr}
j\backslash i&0&1&2&3&4&5&6\\
\hline
0&1&6&15&20&15&6&1\\
1&1&4&5&0&-5&-4&-1\\
2&1&2&-1&-4&-1&2&1\\
3&1&0&-3&0&3&0&-1\\
4&1&-2&-1&4&-1&-2&1\\
5&1&-4&5&0&-5&4&-1\\
6&1&-6&15&-20&15&-6&1
\end{array}
\]

La molteplicità della riga \(j\) è \(\binom6j\), cioè

\[
1,6,15,20,15,6,1.
\]

Questa tabella diagonalizza simultaneamente tutte le sette matrici \(A_i\), perché ogni carattere di Walsh è autovettore comune.

Come controllo, per la matrice delle distanze \(D=\sum_{i=0}^6 iA_i\), la somma pesata delle colonne fornisce gli autovalori

\[
192,-32,0,0,0,0,0
\]

sui livelli \(j=0,1,2,3,4,5,6\), rispettivamente. Questo recupera lo spettro usato nella sezione 10.

### 11.2 Numeri di intersezione e relazioni di prodotto

Le matrici di distanza soddisfano

\[
A_iA_j=\sum_{k=0}^6p_{ij}^{\,k}A_k.
\]

Per calcolare \(p_{ij}^{\,k}\), scegliamo due vertici \(x,y\) a distanza di Hamming \(k\). Un vertice \(z\) che soddisfa \(d_H(x,z)=i\) e \(d_H(z,y)=j\) deve differire da \(x\) in un certo numero \(a\) delle \(k\) coordinate in cui \(x,y\) differiscono, e in un numero \(r\) delle restanti \(6-k\) coordinate, dove \(x,y\) coincidono.

Le equazioni sono

\[
i=a+r,\qquad j=k-a+r.
\]

Quindi

\[
a=\frac{i-j+k}{2},\qquad
r=\frac{i+j-k}{2}.
\]

Ne segue la formula esatta

\[
\boxed{
p_{ij}^{\,k}=
\binom{k}{(i-j+k)/2}
\binom{6-k}{(i+j-k)/2}
}
\]

quando entrambi gli indici inferiori sono interi compresi nei rispettivi intervalli; in tutti gli altri casi \(p_{ij}^{\,k}=0\).

Questa formula fornisce tutte le relazioni di prodotto dell'algebra di Bose–Mesner senza dover enumerare separatamente le 64 configurazioni. In particolare, i coefficienti sono interi non negativi e dipendono solo da \(i,j,k\), non dalla scelta dei vertici \(x,y\).


## 12. Che cosa il ponte Q6–Lie ball dimostra e che cosa non dimostra

La decomposizione ortogonale

\[
\mathbb R^6=\mathbb R\mathbf1\oplus H^5
\]

mostra che \(S_6\) agisce banalmente sulla coordinata scalare e con la rappresentazione standard su \(H^5\). La rappresentazione standard è irriducibile e non banale; quindi non esiste un mescolamento lineare non nullo tra il fattore scalare e \(H^5\) che sia \(S_6\)-equivariante.

La parte standard fornisce un'azione ortogonale in \(O(5)\); il sottogruppo alternante \(A_6\) agisce in \(SO(5)\). Questo è un possibile collegamento con il fattore compatto \(SO(5)\) del quoziente

\[
SO(5,2)/(SO(5)\times SO(2)).
\]

Ma la coordinata scalare recuperata non genera da sola il fattore \(SO(2)\). Per identificare tale fattore occorre una seconda coordinata/fase indipendente e giustificata da una costruzione geometrica o rappresentativa.

**Conclusione rigorosa:** Q6 fornisce 64 punti antipodali su \(S^5\), con schema di Hamming e spettro di Gram esatti. Questo non costituisce ancora un'immersione del Q6 nel Lie ball né una derivazione della misura di \(D^5\) o della formula di Wyler.

## 13. Registro dei risultati

| Affermazione | Stato |
|---|---|
| Volumi dei tetraedri, ottaedro e unione nel cubo | `PROVED` |
| Somme di energia per cariche puntiformi nelle configurazioni indicate | `PROVED` |
| Ricostruzione delle 64 configurazioni su \(S^5\) | `PROVED` |
| Complementazione Q6 come antipodalità | `PROVED` |
| Formula della matrice di Gram | `PROVED` |
| Spettro \((32/3)^{[6]},0^{[58]}\) | `PROVED` |
| Formula numerica di Wyler e scarto CODATA | `NUMERIC` |
| Interpretazione fisica della coincidenza cubo–mantissa di \(h\) | `OPEN` |
| Derivazione di \(\alpha\) dalla geometria Q6 | `OPEN` |
| Identificazione geometrica del fattore \(SO(2)\) | `OPEN` |
| Spiegazione dello scarto Wyler–CODATA con la coordinata scalare | `OPEN` |

## 14. Prossimi controlli raccomandati

1. Costruire le sette matrici \(A_0,\ldots,A_6\) e verificare esattamente le relazioni di prodotto.
2. Scrivere la tabella completa dei polinomi di Krawtchouk per \(H(6,2)\).
3. Confrontare invarianti spettrali e normalizzazioni geometriche con la struttura del dominio di Lie, senza introdurre coefficienti calibrati sul valore di \(\alpha\).
4. Cercare una costruzione indipendente del fattore \(SO(2)\), oppure concludere che il ponte non è ancora stabilito.

**Nota di verifica:** questo è un documento matematico di ricerca. Non dichiara test Lean, GAP o CI eseguiti; le identità algebriche sono presentate con le rispettive derivazioni nel testo.