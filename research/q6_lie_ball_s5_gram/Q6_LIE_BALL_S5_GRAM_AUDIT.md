# Q6, sfera antipodale S^5, matrice di Gram e confronto con Wyler–Lie ball

**Autore:** Fabian Leo Naressi  
**Stato:** audit matematico e numerico; nessuna derivazione fisica di `\\alpha` o `G` rivendicata.  
**Classificazione:** `PROVED` per le identità finite-dimensionali dimostrate qui; `NUMERIC` per i confronti numerici; `OPEN` per il ponte fisico con Wyler.

## 1. Scopo e disciplina epistemica

Questo documento raccoglie il percorso geometrico che collega:

1. i due tetraedri inscritti nel cubo e la loro intersezione ottaedrica;
2. il confronto euristico attribuito a David Wilcock tra la frazione `2/3` e la mantissa di `h`;
3. la costante elettrostatica `\\varepsilon_0` e la costante di struttura fine `\\alpha`;
4. la formula di Wyler e il dominio di Lie (Lie ball);
5. la rappresentazione delle 64 configurazioni binarie Q6 su una sfera `S^5`;
6. la matrice di Gram, la sua distribuzione angolare e il suo spettro esatto.

Le identità combinatorie e lineari non devono essere confuse con una derivazione delle costanti fondamentali. In particolare, la vicinanza numerica di due mantisse dipende dalle unità e non costituisce da sola un invariante fisico.

## 2. Geometria dei tetraedri inscritti nel cubo

Sia il cubo di lato `a`, con vertici in `[0,a]^3`. I vertici si dividono in due classi secondo la parità della somma delle coordinate binarie. Ciascuna classe di quattro vertici è un tetraedro regolare.

Le lunghezze caratteristiche sono:

- spigolo del cubo: `a`;
- diagonale di faccia: `a\\sqrt2`;
- diagonale dello spazio: `a\\sqrt3`.

I due tetraedri regolari hanno ciascuno volume

\\[
V_T=\\frac{a^3}{3}.
\\]

La loro intersezione è l'ottaedro regolare centrale di volume

\\[
V_O=\\frac{a^3}{6}.
\\]

Quindi il volume dell'unione è

\\[
V(T_1\\cup T_2)=2V_T-V_O=\\frac{a^3}{2},
\\]

mentre la somma additiva dei due volumi, che conta due volte l'intersezione, è

\\[
V_T+V_T=\\frac{2a^3}{3}.
\\]

**Precisazione:** `2a^3/3` è la somma dei volumi dei tetraedri, non il volume della loro unione.

## 3. Il confronto euristico con la mantissa di Planck

La costante di Planck è

\\[
h=6.62607015\\times10^{-34}\\;\\mathrm{J\\,s}
\\]

ed è esatta nel SI moderno. La sua mantissa numerica è però legata alla scelta delle unità.

Nel confronto attribuito a Wilcock, il fattore geometrico `2/3` viene moltiplicato per 10:

\\[
10\\cdot\\frac23=\\frac{20}{3}=6.666666\\ldots
\\]

Confrontandolo con la mantissa di `h`:

\\[
\\Delta=\\frac{20}{3}-6.62607015
=0.040596516666\\ldots
\\]

e lo scarto relativo rispetto a `20/3` è

\\[
\\delta=\\frac{\\Delta}{20/3}
\\simeq0.0060894775.
\\]

Questo numero è adimensionale. Non è la permittività del vuoto: `\\varepsilon_0` ha unità `\\mathrm{F/m}`. Inoltre la mantissa di `h` non è un numero adimensionale invariante.

**Stato: NUMERIC / interpretazione fisica OPEN.** La somiglianza numerica è uno spunto da sottoporre a test invarianti, non una derivazione di `h` o di `G`.

## 4. Permittività del vuoto e costante di struttura fine

La legge di Coulomb è

\\[
F=\\frac{|q_1q_2|}{4\\pi\\varepsilon_0r^2},
\\qquad
\\varepsilon_0=\\frac{|q_1q_2|}{4\\pi Fr^2}.
\\]

La relazione con la costante di struttura fine è

\\[
\\alpha=\\frac{e^2}{4\\pi\\varepsilon_0\\hbar c}
=\\frac{e^2}{2\\varepsilon_0hc},
\\]

da cui

\\[
\\boxed{\\varepsilon_0=\\frac{e^2}{2\\alpha hc}.}
\\]

Nel SI attuale `e,h,c` sono esatti, mentre `\\alpha` è determinata sperimentalmente; quindi `\\varepsilon_0` è derivata da questa relazione. Un confronto tra `\\varepsilon_0` ricostruita da una formula teorica per `\\alpha` e il valore CODATA non è un test indipendente da `\\alpha`.

Valori di riferimento usati nell'audit (CODATA 2022, arrotondati):

\\[
\\alpha\\simeq0.0072973525643,
\\qquad
\\varepsilon_0\\simeq8.8541878188\\times10^{-12}\\;\\mathrm{F/m}.
\\]

La permittività non va interpretata come perdita di energia del fotone o come attenuazione: è il parametro che compare nella relazione elettrostatica nel SI.

## 5. Energie elettrostatiche e gravitazionali sulle configurazioni del cubo

Per due cariche puntiformi `+e` a distanza `r`,

\\[
U(r)=\\frac{e^2}{4\\pi\\varepsilon_0r}
=\\frac{\\alpha\\hbar c}{r}.
\\]

Per distanze cubiche `a,a\\sqrt2,a\\sqrt3`, i contributi sono rispettivamente

\\[
\\frac{\\alpha\\hbar c}{a},\\quad
\\frac{\\alpha\\hbar c}{a\\sqrt2},\\quad
\\frac{\\alpha\\hbar c}{a\\sqrt3}.
\\]

### Tetraedro

Sei coppie a distanza `a\\sqrt2`:

\\[
W_T=6\\frac{\\alpha\\hbar c}{a\\sqrt2}
=\\frac{3\\sqrt2\\,\\alpha\\hbar c}{a}.
\\]

### Ottaedro

Dodici coppie sui lati a distanza `a/\\sqrt2` e tre coppie opposte a distanza `a`:

\\[
W_O=\\frac{(12\\sqrt2+3)\\alpha\\hbar c}{a}.
\\]

### Cubo

Dodici coppie a distanza `a`, dodici a distanza `a\\sqrt2`, quattro a distanza `a\\sqrt3`:

\\[
W_C=\\frac{\\left(12+6\\sqrt2+\\frac4{\\sqrt3}\\right)\\alpha\\hbar c}{a}.
\\]

Sono somme esatte per cariche puntiformi nelle posizioni indicate; non sono modelli completi di particelle reali.

Per masse uguali `m`, la somma gravitazionale ha la stessa struttura geometrica con `\\alpha\\hbar c` sostituito da `Gm^2`. Il rapporto tra i contributi elettrico e gravitazionale è quindi

\\[
\\frac{\\alpha}{\\alpha_G(m)},\\qquad
\\alpha_G(m)=\\frac{Gm^2}{\\hbar c}.
\\]

La geometria comune si cancella nel rapporto. La sola configurazione tetraedrica non spiega il rapporto tra interazione elettromagnetica e gravitazionale.

## 6. Formula di Wyler e Lie ball

La formula di Wyler per la costante di struttura fine è

\\[
\\alpha_W=
\\frac{9}{8\\pi^4}
\\left(\\frac{\\pi^5}{2^4\\cdot5!}\\right)^{1/4}
=
\\frac{9}{16\\pi^3}\\left(\\frac{\\pi}{120}\\right)^{1/4}.
\\]

Numericamente,

\\[
\\alpha_W\\simeq0.007297348130031834,
\\qquad
\\alpha_W^{-1}\\simeq137.0360824481643.
\\]

Il dominio simmetrico associato al Lie ball in cinque dimensioni reali è

\\[
D^5=SO(5,2)/(SO(5)\\times SO(2)),
\\]

di dimensione complessa 5 (dimensione reale 10). Nella normalizzazione comunemente usata nella formula:

\\[
V(D^5)=\\frac{\\pi^5}{2^4\\,5!}
=\\frac{\\pi^5}{1920},
\\]

\\[
V(Q^5)=\\frac{8\\pi^3}{3},
\\qquad
V(S^4)=\\frac{8\\pi^2}{3},
\\]

e la formula può essere scritta

\\[
\\alpha_W=
\\frac{8\\pi\\,V(D^5)^{1/4}}{V(Q^5)V(S^4)}.
\\]

Le normalizzazioni e il significato preciso del fattore di bordo `Q^5` vanno mantenuti secondo la convenzione della derivazione: non identificare senza dimostrazione `Q^5` con l'intero bordo topologico del dominio.

Con il valore CODATA 2022 sopra riportato:

\\[
\\frac{\\alpha-\\alpha_W}{\\alpha_W}
\\simeq6.07655\\times10^{-7}
\\simeq0.607655\\;\\mathrm{ppm}.
\\]

La permittività ricavata sostituendo `\\alpha_W` nella relazione SI è circa

\\[
\\varepsilon_{0,W}\\simeq8.8541931991\\times10^{-12}\\;\\mathrm{F/m}.
\\]

La differenza rispetto al valore CODATA è circa `5.38\\times10^{-18}\\;\\mathrm{F/m}`, coerente con lo scarto relativo in `\\alpha`. Non costituisce una verifica indipendente.

**Stato: NUMERIC.** La concordanza è notevole ma non dimostra che la formula di Wyler sia una derivazione fisica accettata della costante di struttura fine.

## 7. Le 64 configurazioni Q6 come punti di una sfera `S^5`

Sia

\\[
b=(b_1,\\ldots,b_6)\\in\\{0,1\\}^6,
\\qquad
k=\\sum_{i=1}^6b_i.
\\]

Definiamo il vettore centrato

\\[
y_b=b-\\frac{k}{6}\\mathbf1
\\]

e la coordinata scalare lungo la direzione uniforme

\\[
t_b=\\frac{k-3}{\\sqrt6}.
\\]

Allora `y_b` appartiene allo spazio `H`, dove

\\[
H=\\{x\\in\\mathbb R^6:\\sum_i x_i=0\\}
\\]

è uno spazio euclideo di dimensione 5. Si ha

\\[
\\|y_b\\|^2
=k-\\frac{k^2}{6}
=\\frac{k(6-k)}6,
\\]

\\[
t_b^2=\\frac{(k-3)^2}{6}.
\\]

Sommando:

\\[
\\|y_b\\|^2+t_b^2
=\\frac{k(6-k)+(k-3)^2}{6}
=\\frac32.
\\]

Poniamo

\\[
X_b=\\sqrt{\\frac23}\\,(t_b,y_b)
\\in\\mathbb R\\oplus H\\cong\\mathbb R^6.
\\]

Segue l'identità esatta

\\[
\\boxed{\\|X_b\\|^2=1.}
\\]

Dunque le 64 configurazioni binarie sono 64 punti distinti della sfera unitaria `S^5` in `R^6`. Equivalentemente, dopo l'identificazione ortogonale `R\\oplus H\\cong R^6`,

\\[
\\boxed{X_b=\\sqrt{\\frac23}\\left(b-\\frac12\\mathbf1\\right).}
\\]

Questa è una versione centrata e normalizzata dei vertici del 6-cubo.

### Classi per peso

\\[
\\begin{array}{c|rrrrrrr}
k&0&1&2&3&4&5&6\\\\
\\hline
\\#&1&6&15&20&15&6&1\\\\
\\|z_b\\|^2&0&5/9&8/9&1&8/9&5/9&0\\\\
X_b^{(0)}&-1&-2/3&-1/3&0&1/3&2/3&1
\\end{array}
\\]

dove `z_b=\\sqrt{2/3}\\,y_b` e `X_b^{(0)}=\\sqrt{2/3}\\,t_b`. La relazione è

\\[
(X_b^{(0)})^2+\\|z_b\\|^2=1.
\\]

La proiezione su `H` da sola identifica le configurazioni di peso 0 e 6 nell'origine; conservando la coordinata scalare si recuperano tutte le 64 configurazioni.

### Complementazione antipodale

Per

\\[
J(b)=\\mathbf1-b
\\]

si ha

\\[
k(J(b))=6-k(b),\\quad
y_{J(b)}=-y_b,\\quad
t_{J(b)}=-t_b,
\\]

e pertanto

\\[
\\boxed{X_{J(b)}=-X_b.}
\\]

Le 64 configurazioni formano 32 coppie antipodali. La complementazione Q6 coincide esattamente con l'antipodalità della sfera.

## 8. Metrica canonica: nessun parametro di correzione libero

Consideriamo la famiglia

\\[
Q_{a,c}(b)=a\\|y_b\\|^2+c\\,t_b^2.
\\]

Per `k=0`, `Q_{a,c}=3c/2`; per `k=3`, `Q_{a,c}=3a/2`. Se si richiede che tutti i 64 punti abbiano la stessa norma, necessariamente

\\[
a=c.
\\]

La metrica euclidea originale assegna quindi lo stesso peso alle componenti scalare e a somma nulla. Non è lecito scegliere un coefficiente libero per adattare la differenza di circa 0.607655 ppm.

## 9. Matrice di Gram: formula esatta

Per `b,c\\in\\{0,1\\}^6`, sia `d_H(b,c)` la distanza di Hamming. Poiché

\\[
\\|X_b-X_c\\|^2=\\frac23d_H(b,c)
\\]

e `||X_b||=||X_c||=1`, si ottiene

\\[
2-2\\langle X_b,X_c\\rangle
=\\frac23d_H(b,c).
\\]

Quindi la matrice di Gram `G\\in\\mathbb R^{64\\times64}` è

\\[
\\boxed{G_{bc}=\\langle X_b,X_c\\rangle
=1-\\frac{d_H(b,c)}3.}
\\]

La matrice dipende solo dalla distanza di Hamming. I sette valori possibili sono:

\\[
\\begin{array}{c|rrrrrrr}
d_H&0&1&2&3&4&5&6\\\\
\\hline
G_{bc}&1&2/3&1/3&0&-1/3&-2/3&-1
\\end{array}
\\]

Per ogni riga, le molteplicità sono

\\[
\\boxed{1,6,15,20,15,6,1.}
\\]

Quindi distanza 3 equivale a ortogonalità e distanza 6 equivale ad antipodalità.

## 10. Spettro esatto della matrice di Gram

Sia `J_{64}` la matrice di tutti 1 e sia `D` la matrice delle distanze di Hamming. Allora

\\[
G=J_{64}-\\frac13D.
\\]

Per ogni sottoinsieme `S\\subseteq\\{1,\\ldots,6\\}`, definiamo il carattere di Walsh

\\[
\\chi_S(b)=(-1)^{\\sum_{i\\in S}b_i}.
\\]

I 64 caratteri di Walsh formano una base ortogonale di autovettori.

Per la matrice `D`:
- sul carattere costante `S=\\varnothing`, l'autovalore è `192`;
- sui sei caratteri con `|S|=1`, l'autovalore è `-32`;
- sui 57 caratteri con `|S|\\ge2`, l'autovalore è `0`.

La matrice `J_{64}` ha autovalore 64 sul carattere costante e zero sugli altri caratteri. Ne segue:

\\[
\\boxed{
\\operatorname{Spec}(G)=
\\left\\{\\frac{32}{3}\\text{ con molteplicità }6,
\\quad
0\\text{ con molteplicità }58
\\right\\}.
}
\\]

Quindi `rank(G)=6` e `tr(G)=64`.

## 11. Schema di associazione binario e algebra di Bose–Mesner

Definiamo le sette matrici di distanza `A_d` con

\\[
(A_d)_{bc}=1\\iff d_H(b,c)=d.
\\]

Allora

\\[
G=\\sum_{d=0}^{6}\\left(1-\\frac d3\\right)A_d.
\\]

Le matrici `A_0,\\ldots,A_6` generano l'algebra di Bose–Mesner dello schema di associazione binario `H(6,2)`. La base di Walsh diagonalizza simultaneamente queste matrici; gli autovalori sono espressi tramite i polinomi di Krawtchouk.

### 11.1 Tabella completa degli autovalori di Krawtchouk

Fissiamo la convenzione: la riga `j` indica il peso del carattere di Walsh `chi_S`, con `|S|=j`; la colonna `i` indica la matrice di distanza `A_i`. L'autovalore è

\\[
K_i(j)=\\sum_{\\ell=0}^{i}(-1)^\\ell
\\binom{j}{\\ell}\\binom{6-j}{i-\\ell}.
\\]

\\[
\\begin{array}{c|rrrrrrr}
j\\backslash i&0&1&2&3&4&5&6\\\\
\\hline
0&1&6&15&20&15&6&1\\\\
1&1&4&5&0&-5&-4&-1\\\\
2&1&2&-1&-4&-1&2&1\\\\
3&1&0&-3&0&3&0&-1\\\\
4&1&-2&-1&4&-1&-2&1\\\\
5&1&-4&5&0&-5&4&-1\\\\
6&1&-6&15&-20&15&-6&1
\\end{array}
\\]

La molteplicità della riga `j` è `binom(6,j)`, ossia `1,6,15,20,15,6,1`. Per `D=\\sum_i iA_i`, la somma pesata delle colonne fornisce `192,-32,0,0,0,0,0`.

### 11.2 Numeri di intersezione

Le matrici soddisfano

\\[
A_iA_j=\\sum_{k=0}^6p_{ij}^{\\,k}A_k,
\\]

con

\\[
\\boxed{
p_{ij}^{\\,k}=
\\binom{k}{(i-j+k)/2}
\\binom{6-k}{(i+j-k)/2}
}
\\]

se entrambi gli indici inferiori sono interi nei rispettivi intervalli; altrimenti il coefficiente è zero. La formula segue contando le coordinate in cui un terzo vertice differisce dai due vertici fissati.

## 12. Il ponte Q6–Lie ball: stato e limiti

La decomposizione ortogonale

\\[
\\mathbb R^6=\\mathbb R\\mathbf1\\oplus H^5
\\]

mostra che `S_6` agisce banalmente sulla coordinata scalare e con la rappresentazione standard su `H^5`. Il sottogruppo alternante `A_6` agisce in `SO(5)`. Questo fornisce un collegamento finito con il fattore compatto di

\\[
SO(5,2)/(SO(5)\\times SO(2)).
\\]

Non dimostra però che `S_6` generi `SO(5)`, né identifica il fattore `SO(2)`. Serve una seconda coordinata/fase indipendente e giustificata.

## 13. Registro dei risultati precedenti

| Affermazione | Stato |
|---|---|
| Volumi dei tetraedri, ottaedro e unione nel cubo | `PROVED` |
| Somme di energia per cariche puntiformi nelle configurazioni indicate | `PROVED` |
| Ricostruzione delle 64 configurazioni su `S^5` | `PROVED` |
| Complementazione Q6 come antipodalità | `PROVED` |
| Formula e spettro della matrice di Gram | `PROVED` |
| Formula numerica di Wyler e scarto CODATA | `NUMERIC` |
| Derivazione di `\\alpha` dalla geometria Q6 | `OPEN` |
| Identificazione geometrica del fattore `SO(2)` | `OPEN` |

## 14. Tensore quartico Q6 e decomposizione armonica

Usiamo la rappresentazione cartesiana equivalente dei punti:

\\[
X_b=\\frac1{\\sqrt6}
\\big((-1)^{b_1},\\ldots,(-1)^{b_6}\\big).
\\]

Per ogni `u\\in\\mathbb R^6`, la media del quarto momento sui 64 punti è

\\[
M_4^{Q6}(u)=\\frac1{64}\\sum_b\\langle u,X_b\\rangle^4.
\\]

Nello sviluppo della quarta potenza, la media dei prodotti di segni si annulla quando almeno un indice compare un numero dispari di volte. Restano i termini con quattro indici uguali e quelli con due coppie di indici uguali. Ne segue

\\[
\\boxed{
M_4^{Q6}(u)=
\\frac1{36}\\left(
3\\|u\\|^4-2\\sum_{i=1}^6u_i^4
\\right).
}
\\]

Poniamo

\\[
r^2=\\sum_{i=1}^6u_i^2,
\\qquad
P_4(u)=\\sum_{i=1}^6u_i^4.
\\]

Poiché in sei dimensioni

\\[
\\Delta P_4=12r^2,
\\qquad
\\Delta r^4=32r^2,
\\]

il polinomio

\\[
\\boxed{
\\mathcal H_4(u)=P_4(u)-\\frac38r^4
}
\\]

è armonico omogeneo di grado 4 in `R^6`. La decomposizione del momento diventa

\\[
\\boxed{
M_4^{Q6}(u)=\\frac1{16}r^4-\\frac1{18}\\mathcal H_4(u).
}
\\]

Il termine `r^4/16` coincide con il quarto momento della misura uniforme sulla sfera unitaria `S^5`. Il secondo termine è l'anisotropia quartica della configurazione ipercubica.

Per confronto, sulla sfera uniforme `S^5`:

\\[
\\mathbb E[x_i^4]=\\frac1{16},
\\qquad
\\mathbb E[x_i^2x_j^2]=\\frac1{48}
\\quad(i\\ne j),
\\]

mentre per Q6 entrambi i momenti coordinati corrispondenti valgono `1/36`. Quindi la configurazione non è un 4-design sferico.

È invece un 3-design sferico: la media è zero per antipodalità, il secondo momento è `(1/6)I_6` per punto (equivalentemente la somma non normalizzata è `(32/3)I_6`), e tutti i momenti omogenei dispari di grado 1 e 3 si annullano per antipodalità.

**Stato: PROVED.**

## 15. Restrizione armonica al sottospazio standard H5

Sia

\\[
H_5=\\{u\\in\\mathbb R^6:\\sum_i u_i=0\\}.
\\]

Il Laplaciano intrinseco su questo sottospazio dà

\\[
\\Delta_{H_5}P_4=10r^2,
\\qquad
\\Delta_{H_5}r^4=28r^2.
\\]

Pertanto la proiezione armonica di grado 4 nella metrica indotta su `H_5` è

\\[
\\boxed{
\\mathcal K_4(u)=
\\sum_{i=1}^6u_i^4-\\frac5{14}r^4,
\\qquad u\\in H_5.
}
\\]

Quindi `mathcal H_4` e `mathcal K_4` sono oggetti distinti: il primo è armonico nell'ambiente `R^6`, il secondo è armonico nel sottospazio di dimensione 5.

## 16. Simmetrie e decomposizione del quadrato simmetrico

Le funzioni `P_4`, `r^4`, `mathcal H_4` sono invarianti sotto il gruppo iperottagonale `B_6=(C_2)^6\\rtimes S_6`; in particolare sono invarianti sotto le permutazioni coordinate `S_6`.

La rappresentazione standard di `S_6` su `H_5` ha dimensione 5 e

\\[
\\dim\\operatorname{Sym}^2(H_5)=\\frac{5\\cdot6}{2}=15.
\\]

La decomposizione irriducibile è

\\[
\\boxed{
\\operatorname{Sym}^2(H_5)
\\cong V_{(6)}\\oplus V_{(5,1)}\\oplus V_{(4,2)}
}
\\]

con dimensioni

\\[
15=1+5+9.
\\]

La componente scalare è la traccia; la parte senza traccia ha dimensione 14 e si separa, sotto `S_6`, in componenti di dimensione 5 e 9. Questa è una decomposizione rispetto al gruppo finito, non una decomposizione in irriducibili di `SO(5)`: sotto `SO(5)`, `Sym^2_0(H_5)` è irriducibile di dimensione 14.

## 17. Prossimo problema rappresentazionale: quarto grado su H5

Lo spazio dei polinomi omogenei di grado 4 su `H_5` si decompone in somma di armonici di gradi 4, 2 e 0 moltiplicati per potenze della forma quadratica:

\\[
\\operatorname{Sym}^4(H_5^*)
=
\\mathcal Y_4(H_5)
\\oplus r^2\\mathcal Y_2(H_5)
\\oplus r^4\\mathcal Y_0(H_5).
\\]

La dimensione complessiva è

\\[
\\dim\\operatorname{Sym}^4(\\mathbb R^5)=\\binom84=70.
\\]

Per la formula delle dimensioni degli armonici in cinque dimensioni:

\\[
\\dim\\mathcal Y_4(\\mathbb R^5)=\\binom84-\\binom62=70-15=55,
\\]
\\[
\\dim\\mathcal Y_2(\\mathbb R^5)=\\binom62-\\binom40=15-1=14,
\\qquad
\\dim\\mathcal Y_0=1.
\\]

Quindi la decomposizione ha dimensioni `55+14+1=70`.

Il compito successivo è decomporre `Y_4(H_5)` come rappresentazione di `S_6`, identificare il sottospazio fisso e verificare esattamente in quale componente cade `mathcal K_4`. Il ponte con `SO(5,2)` resta `OPEN`.

## 18. Stato dei test

Questo aggiornamento aggiunge derivazioni simboliche e rappresentazionali al documento di ricerca. Non dichiara test Lean, GAP o CI eseguiti. Nessuna derivazione fisica di `alpha` o identificazione del Lie ball è rivendicata.


## 19. Audit della componente invariante quartica e della decomposizione di S6

Questa sezione formalizza il risultato invariante e distingue ciò che segue da un argomento diretto da ciò che richiede ancora un controllo caratteriale completo.

### 19.1 Unicità dell'invariante quartico: dimostrazione diretta

Gli invarianti polinomiali di grado 4 per la permutazione delle sei coordinate sono combinazioni lineari di
\[
p_4(u)=\sum_i u_i^4,\qquad
p_2(u)^2=\left(\sum_i u_i^2\right)^2,
\]
oltre a termini esprimibili tramite le funzioni simmetriche elementari. Sul sottospazio \(p_1=\sum_i u_i=0\), ogni polinomio simmetrico omogeneo di grado 4 è combinazione di \(p_4\) e \(p_2^2\). Il Laplaciano intrinseco soddisfa
\[
\Delta_{H_5}p_4=10p_2,\qquad
\Delta_{H_5}p_2^2=28p_2.
\]
La condizione armonica impone quindi il rapporto dei coefficienti \(10/28=5/14\). Ne segue
\[
\mathcal K_4=p_4-\frac5{14}p_2^2,
\qquad
\dim\bigl(\mathcal Y_4(H_5)^{S_6}\bigr)=1.
\]
Questo risultato è **PROVED** senza dover assumere una decomposizione completa in irriducibili.

### 19.2 Decomposizione irriducibile: controllo richiesto

La decomposizione proposta nel testo di lavoro è
\[
\mathcal Y_4(H_5)\stackrel{?}{\cong}
[6]\oplus2[5,1]\oplus2[4,2]\oplus[4,1,1]\oplus[3,2,1].
\]
Le dimensioni sommano a 55, ma la sola verifica dimensionale non dimostra l'identità di rappresentazioni. Prima di etichettarla **PROVED** occorre calcolare il carattere di \(\operatorname{Sym}^4(H_5)-\operatorname{Sym}^2(H_5)\) su tutte le classi di coniugio di \(S_6\) e fare i prodotti scalari con i caratteri irriducibili. Pertanto la decomposizione completa è qui classificata **OPEN — exact character audit pending**. Non viene usata come premessa per l'unicità dell'invariante, già dimostrata direttamente sopra.

### 19.3 Correzione del linguaggio sul confronto con SO(5)

La notazione corretta è che l'immagine di \(S_6\) nella rappresentazione standard ortogonale è un sottogruppo finito di \(O(H_5)\), e l'immagine di \(A_6\) è contenuta in \(SO(H_5)\). Non si intende che \(SO(5)\) sia contenuto in \(S_6\), né che i due gruppi siano uguali. La rappresentazione armonica di grado 4 è irriducibile sotto \(SO(5)\); la sua restrizione al sottogruppo finito \(S_6\) può invece decomporsi.

### 19.4 Stato epistemico

- Formula di \(\mathcal K_4\) e armonicità intrinseca: **PROVED**.
- Dimensione 55 di \(\mathcal Y_4(H_5)\): **PROVED**.
- Dimensione uno dello spazio fisso sotto \(S_6\): **PROVED** per l'argomento degli invarianti simmetrici.
- Elenco completo delle irriducibili e delle molteplicità: **OPEN**, in attesa del calcolo caratteriale esatto.
- Estensione geometrica al Lie ball e identificazione del fattore \(SO(2)\): **OPEN**.


## 20. Verifica caratteriale esatta di Y4(H5) come S6-modulo

Completiamo l'audit lasciato aperto nella §19. Sia \(V=H_5\) la rappresentazione standard di \(S_6\). Per la decomposizione di Fischer, come rappresentazioni di \(S_6\),
\[
\operatorname{Sym}^4(V)=\mathcal Y_4(V)\oplus \operatorname{Sym}^2(V),
\]
dove il secondo addendo è moltiplicato per la forma quadratica invariante. Pertanto
\[
\chi_{\mathcal Y_4}(g)=\chi_{\operatorname{Sym}^4(V)}(g)
-\chi_{\operatorname{Sym}^2(V)}(g).
\]

Per un elemento con tipo ciclico \(\mu=(1^{m_1}2^{m_2}\cdots)\), il carattere delle potenze simmetriche è ricavato dalla funzione generatrice
\[
\sum_{n\ge0}\chi_{\operatorname{Sym}^n(V)}(g)t^n
=\frac{1-t}{\prod_{r\ge1}(1-t^r)^{m_r}}.
\]
Il fattore \((1-t)\) rimuove la rappresentazione banale dalla rappresentazione di permutazione su sei coordinate.

La tabella seguente riporta il carattere di \(\mathcal Y_4(V)\) su tutte le undici classi di coniugio di \(S_6\). La colonna \(|C_\mu|\) è la cardinalità della classe.

| Tipo ciclico \(\mu\) | \(|C_\mu|\) | \(\chi_{\mathcal Y_4}(\mu)\) |
|---|---:|---:|
| \(1^6\) | 1 | 55 |
| \(2\,1^4\) | 15 | 15 |
| \(2^2\,1^2\) | 45 | 3 |
| \(2^3\) | 15 | 3 |
| \(3\,1^3\) | 40 | 4 |
| \(3\,2\,1\) | 120 | 0 |
| \(3^2\) | 40 | -2 |
| \(4\,1^2\) | 90 | 1 |
| \(4\,2\) | 90 | 1 |
| \(5\,1\) | 144 | 0 |
| \(6\) | 120 | 0 |

Il prodotto scalare dei caratteri è
\[
\langle\chi,\psi\rangle_{S_6}
=\frac1{720}\sum_{\mu\vdash6}|C_\mu|\,
\chi(\mu)\overline{\psi(\mu)}.
\]
Applicandolo ai caratteri irriducibili indicizzati dalle partizioni di 6, le sole molteplicità non nulle sono:

| Partizione \(\lambda\) | Dimensione \(\dim[\lambda]\) | Molteplicità in \(\mathcal Y_4(H_5)\) |
|---|---:|---:|
| \([6]\) | 1 | 1 |
| \([5,1]\) | 5 | 2 |
| \([4,2]\) | 9 | 2 |
| \([4,1,1]\) | 10 | 1 |
| \([3,2,1]\) | 16 | 1 |

Tutte le altre partizioni di 6 hanno molteplicità zero. Quindi la decomposizione completa è
\[
\boxed{
\mathcal Y_4(H_5)\cong
[6]\oplus2[5,1]\oplus2[4,2]
\oplus[4,1,1]\oplus[3,2,1].
}
\]
La verifica dimensionale è
\[
1+2\cdot5+2\cdot9+10+16=55.
\]

**Stato: PROVED — carattere calcolato su tutte le classi e prodotti scalari con i caratteri irriducibili.** La formula generatrice determina il carattere; la decomposizione segue dall'ortogonalità dei caratteri irriducibili di \(S_6\).

In particolare, la molteplicità di \([6]\) è uno: lo spazio fisso \(\mathcal Y_4(H_5)^{S_6}\) è unidimensionale ed è generato da
\[
\mathcal K_4(u)=\sum_i u_i^4-\frac5{14}\left(\sum_i u_i^2\right)^2,
\qquad u\in H_5.
\]
Questo conferma indipendentemente, tramite caratteri, l'argomento diretto sugli invarianti simmetrici della §19.1.


## 21. Punti critici del potenziale quartico su S4

Consideriamo la sfera unitaria dello spazio standard
\[
S(H_5)=\{u\in\mathbb R^6:\ \sum_i u_i=0,\ \sum_i u_i^2=1\}
\cong S^4
\]
e il potenziale
\[
V_4(u)=\mathcal K_4(u)=\sum_{i=1}^6u_i^4-\frac5{14}.
\]
Sulla sfera il termine costante non influenza i punti critici. Poniamo quindi
\(P_4(u)=\sum_i u_i^4\).

### 21.1 Equazioni di Lagrange e numero di valori coordinati

Le condizioni di stazionarietà sono
\[
4u_i^3=2\lambda u_i+\mu,\qquad
\sum_i u_i=0,\qquad \sum_i u_i^2=1.
\]
Ogni coordinata è radice del medesimo polinomio cubico
\[
4x^3-2\lambda x-\mu=0.
\]
Il coefficiente di \(x^2\) è nullo; se il cubico ha tre radici distinte \(a,b,c\), esse soddisfano
\[
a+b+c=0.
\]
Pertanto un punto critico ha al massimo tre valori coordinati distinti. La classificazione si riduce alle molteplicità dei valori e ai vincoli lineari e quadratici.

### 21.2 Configurazioni con due valori

Se un valore \(a\) compare \(m\) volte e un valore \(b\) compare \(6-m\) volte, i vincoli danno
\[
ma+(6-m)b=0,\qquad ma^2+(6-m)b^2=1.
\]
Ne segue
\[
P_4=\frac{6}{m(6-m)}-\frac12.
\]
A meno dello scambio dei due valori, i casi sono:

| Molteplicità | \(P_4\) | \(V_4=P_4-5/14\) |
|---|---:|---:|
| 1+5 | \(7/10\) | \(12/35\) |
| 2+4 | \(1/4\) | \(-3/28\) |
| 3+3 | \(1/6\) | \(-4/21\) |

Per 1+5 i valori sono \(a=\pm\sqrt{5/6}\) e \(b=\mp1/\sqrt{30}\), con 12 punti in totale. Per 3+3 sono tre coordinate \(+1/\sqrt6\) e tre \(-1/\sqrt6\), con 20 punti.

### 21.3 Tre valori distinti

Siano \(a,b,c\) distinti, con molteplicità positive \(m,n,p\), \(m+n+p=6\). Le condizioni sono
\[
a+b+c=0,\qquad ma+nb+pc=0,
\]
oltre alla normalizzazione quadratica.

Le partizioni di 6 in tre molteplicità positive sono 1+1+4, 1+2+3 e 2+2+2.

- **1+1+4:** le due equazioni lineari impongono che i valori delle due coordinate singole siano opposti e che il valore ripetuto quattro volte sia zero. Si ottengono le permutazioni di
  \[
  (1/\sqrt2,-1/\sqrt2,0,0,0,0),
  \]
  con 30 punti. Qui \(P_4=1/2\) e \(V_4=1/7\).

- **1+2+3:** le equazioni lineari forzano due dei tre valori a coincidere; non dà quindi un caso genuinamente a tre valori distinti ed è già incluso nella classificazione a due valori.

- **2+2+2:** le condizioni si riducono a
  \[
  u=(x,x,y,y,z,z),\qquad x+y+z=0,\qquad
  2(x^2+y^2+z^2)=1.
  \]
  Per ogni partizione delle sei coordinate in tre coppie si ottiene una circonferenza di punti critici. Le partizioni sono
  \[
  \frac{6!}{(2!)^3 3!}=15.
  \]
  Su tali circonferenze
  \[
  P_4=\frac14,\qquad V_4=-\frac3{28}.
  \]
  I punti in cui due tra \(x,y,z\) coincidono sono configurazioni a due valori 2+4: le circonferenze non sono disgiunte.

### 21.4 Valori critici e classificazione globale degli estremi

I valori critici distinti sono quindi
\[
\boxed{P_4\in\left\{\frac16,\frac14,\frac12,\frac7{10}\right\}.}
\]
I corrispondenti valori di \(V_4\) sono
\[
\boxed{V_4\in\left\{-\frac4{21},-\frac3{28},\frac17,\frac{12}{35}\right\}.}
\]

La sfera \(S(H_5)\) è compatta, quindi gli estremi globali sono punti critici. Il confronto dei valori classificati dimostra
\[
\boxed{\min_{S(H_5)}V_4=-\frac4{21}}
\]
raggiunto esattamente dalle configurazioni 3+3, e
\[
\boxed{\max_{S(H_5)}V_4=\frac{12}{35}}
\]
raggiunto esattamente dalle configurazioni 1+5.

Il minimo è anche coerente con Cauchy–Schwarz:
\[
\sum_i u_i^4\geq\frac{(\sum_i u_i^2)^2}{6}=\frac16,
\]
con uguaglianza quando tutti i \(|u_i|\) sono uguali; il vincolo di somma zero impone tre segni positivi e tre negativi.

**Stato: PROVED**, per la classificazione dei tipi critici, i valori critici e gli estremi globali, mediante le equazioni di Lagrange e la classificazione delle molteplicità. Non è ancora classificato qui l'indice dell'Hessiano vincolato per ogni orbita né la struttura locale delle intersezioni fra le 15 circonferenze critiche.

### 21.5 Conseguenza per il programma Q6–Lie ball

Il potenziale quartico canonico \(\mathcal K_4\) seleziona sullo spazio standard cinque-dimensionale una geometria critica con:
- orbita massimizzante 1+5;
- orbita minimizzante 3+3;
- orbita intermedia 1+1+4;
- famiglie critiche degeneri associate alle partizioni in tre coppie.

Questo risultato è un'informazione esatta sulla restrizione di un armonico quartico a \(S^4\). Il confronto con gli invarianti del dominio di Lie \(SO(5,2)/(SO(5)\times SO(2))\), e in particolare con il fattore compatto \(SO(2)\), rimane **OPEN**: la classificazione critica non costituisce da sola una derivazione della formula di Wyler.


## 22. Audit corretto dell'Hessiano vincolato

Si considera
\[
L(u)=P_4(u)-\lambda\left(\sum_i u_i^2-1\right)-\mu\sum_i u_i,
\qquad P_4(u)=\sum_i u_i^4.
\]
Le equazioni stazionarie sono \(4u_i^3=2\lambda u_i+\mu\). La forma quadratica dell'Hessiano ristretto alla tangente è
\[
Q_u(v)=\sum_i(12u_i^2-2\lambda)v_i^2,
\quad \sum_i v_i=0,\quad \sum_i u_iv_i=0.
\]
La tangente a \(S(H_5)\) ha dimensione quattro.

### 22.1 Spettri e classificazione locale

| Tipo critico | Spettro dell'Hessiano ristretto | Natura locale |
|---|---|---|
| 1+5 | \(-12/5\), molteplicità 4 | massimo stretto non degenere |
| 2+4 | \(3\), molteplicità 1; \(0\), molteplicità 3 | sella degenere, risolta al terzo ordine |
| 3+3 | \(4/3\), molteplicità 4 | minimo stretto non degenere |
| 1+1+4 | \(2\), molteplicità 1; \(-2\), molteplicità 3 | sella non degenere |
| 2+2+2 | \(0\) lungo la circonferenza; \(12x^2-1,12y^2-1,12z^2-1\) trasversalmente | sella trasversa per \(x,y,z\) distinti |

**Correzione della versione precedente.** Nel caso 1+5, siano \(a\) la coordinata singola e \(b\) le cinque coordinate uguali. I vincoli danno \(a=-5b\), \(30b^2=1\). Sottraendo le equazioni di Lagrange:
\[
2\lambda=4(a^2+ab+b^2)=\frac{14}{5}.
\]
Il coefficiente dell'Hessiano sulle quattro direzioni interne al blocco di cinque coordinate è
\[
12b^2-2\lambda=\frac25-\frac{14}{5}=-\frac{12}{5}.
\]
Non vi sono altre direzioni tangenti: l'Hessiano è negativo definito e il punto è un massimo locale stretto non degenere.

Per 2+4, i valori sono \(a=-2b\), \(12b^2=1\), e \(2\lambda=1\). La direzione che differenzia le due coordinate \(a\) ha autovalore \(3\); le tre direzioni interne al blocco di quattro coordinate hanno autovalore zero.

Per 3+3, i valori sono \(\pm1/\sqrt6\), e \(2\lambda=2/3\); tutte le quattro direzioni tangenti hanno autovalore \(4/3\).

Per 1+1+4, i valori sono \((a,-a,0,0,0,0)\), \(a^2=1/2\), e \(2\lambda=2\); lo spettro tangente è \(2,-2,-2,-2\).

Nel caso 2+2+2, i valori \(x,y,z\) soddisfano
\[
x+y+z=0,\qquad 2(x^2+y^2+z^2)=1,\qquad 2\lambda=1.
\]
La direzione tangente alla circonferenza critica è nulla. Le tre direzioni che rompono separatamente le coppie hanno coefficienti \(12x^2-1\), \(12y^2-1\), \(12z^2-1\). Per valori distinti questi coefficienti hanno segni misti, quindi la famiglia è di sella trasversalmente.

### 22.2 Risoluzione esatta della degenerazione 2+4

Scegliamo il punto base con due coordinate \(a_0=-2b_0\), quattro coordinate \(b_0\), dove \(b_0=\pm1/\sqrt{12}\). Siano \(w_1,\ldots,w_4\) tali che \(\sum_iw_i=0\), e poniamo
\[
b_i(\varepsilon)=y(\varepsilon)+\varepsilon w_i,\qquad
a_1(\varepsilon)=a_2(\varepsilon)=-2y(\varepsilon),
\]
\[
y(\varepsilon)^2=\frac{1-\varepsilon^2s_2}{12},
\qquad s_j=\sum_{i=1}^4w_i^j.
\]
Questa curva soddisfa esattamente sia la condizione \(\sum u_i=0\) sia la norma unitaria. Per il ramo con \(y(0)=b_0\), lo sviluppo è
\[
P_4(\varepsilon)=\frac14+4b_0s_3\varepsilon^3+
\left(s_4-\frac{s_2^2}{4}\right)\varepsilon^4+O(\varepsilon^5).
\]
Prendendo \(w=(3,-1,-1,-1)\), si ha \(s_3=24\ne0\). Il termine cubico cambia segno quando \(\varepsilon\) cambia segno. Ogni intorno del punto contiene quindi valori di \(P_4\) sia maggiori sia minori di \(1/4\): il punto 2+4 è una sella degenere. La conclusione è **PROVED**.

### 22.3 Stato epistemico

- 1+5: **PROVED**, massimo stretto non degenere.
- 3+3: **PROVED**, minimo stretto non degenere.
- 1+1+4: **PROVED**, sella non degenere.
- 2+4: **PROVED**, sella degenere con termine cubico non nullo.
- 2+2+2 con tre valori distinti: **PROVED**, sella trasversa lungo la famiglia critica.

Il massimo globale resta \(12/35\) sulle configurazioni 1+5; il minimo globale resta \(-4/21\) sulle configurazioni 3+3. Il ponte con il Lie ball rimane **OPEN**.

## 23. Combinatoria delle 15 circonferenze critiche 2+2+2

Una circonferenza è indicizzata da una partizione perfetta dei sei indici in tre coppie:
\[
\pi=\{\{i_1,i_2\},\{i_3,i_4\},\{i_5,i_6\}\}.
\]
Per ciascuna partizione si impongono coordinate uguali all'interno di ogni coppia:
\[
u_{i_1}=u_{i_2}=x,\quad
u_{i_3}=u_{i_4}=y,\quad
u_{i_5}=u_{i_6}=z,
\]
con \(x+y+z=0\) e \(2(x^2+y^2+z^2)=1\). Lo spazio dei parametri è una circonferenza in un piano bidimensionale.

Il numero delle partizioni perfette di sei elementi è
\[
\frac{6!}{2^3\,3!}=15.
\]
Quindi la famiglia critica contiene 15 circonferenze etichettate.

### 23.1 Quando due circonferenze si intersecano

Siano \(\pi,\rho\) due partizioni perfette distinte. Consideriamo il grafo sull'insieme dei sei indici che unisce gli archi delle due partizioni. Ogni vertice ha grado due, contando un arco comune due volte: le componenti sono cicli alternati. Se le partizioni non hanno coppie in comune, l'unione è un unico ciclo di lunghezza sei; l'uguaglianza delle coordinate lungo il ciclo costringerebbe tutte le coordinate a essere uguali, incompatibilmente con \(\sum_i u_i=0\) e \(\|u\|=1\). Se invece condividono una coppia, gli altri quattro indici formano un ciclo alternato di lunghezza quattro. Le coordinate sono allora costanti sulla coppia comune e sul blocco dei quattro rimanenti: si ottiene precisamente una configurazione 2+4.

Dunque due circonferenze distinte si intersecano se e solo se le rispettive partizioni condividono una coppia. In tal caso si incontrano nei due punti antipodali 2+4 associati a quella coppia:
\[
(a,a,b,b,b,b),\qquad (a,b)\text{ tali che }a=-2b,\quad 2a^2+4b^2=1,
\]
con le posizioni coordinate permutate.

### 23.2 Numeri di incidenza

Fissata una partizione \(\pi\), si può scegliere una delle sue tre coppie da mantenere comune; sulle quattro posizioni restanti esistono due altre partizioni diverse da quella originaria. Pertanto ogni circonferenza interseca esattamente sei altre circonferenze, in due punti per ciascuna.

Il grafo d'intersezione delle 15 circonferenze è quindi 6-regolare e ha
\[
\frac{15\cdot6}{2}=45
\]
archi. Ogni punto 2+4 è determinato dalla scelta della coppia di coordinate distinte (15 possibilità) e dal segno (2 possibilità): ci sono 30 punti. In ciascun punto, le quattro coordinate uguali possono essere partizionate in coppie in tre modi; quindi passano esattamente tre circonferenze per ogni punto. Il conteggio delle incidenze è coerente:
\[
15\cdot6=30\cdot3=90.
\]
Inoltre, ogni punto triplo determina le tre intersezioni a coppie fra le tre circonferenze incidenti; complessivamente \(30\cdot3=90=45\cdot2\), cioè ogni coppia di circonferenze adiacenti si incontra nei due punti antipodali.

Questa struttura d'incidenza è **PROVED** combinatoriamente. Non implica che le circonferenze siano disgiunte: al contrario, si intersecano esattamente nei punti 2+4 descritti sopra.
