# Vesica–Fano: dodici triangoli, quoziente antipodale e certificato binario

**Stato: EXACT_CERTIFICATE per l'algebra finita; OPEN per la derivazione geometrica.**

## Scopo

Formalizzare il bersaglio algebrico della costruzione proposta:

\[
W=\mathbb F_2^{12},\qquad
R=\langle t_1^++t_1^-,\ldots,t_6^++t_6^-\rangle.
\]

Le sei relazioni antipodali sono indipendenti, perciò

\[
\dim(W/R)=12-6=6.
\]

Si scelgono sei immagini in \(\mathbb F_2^3\):

\[
\begin{aligned}
p_1&=(1,0,0),&p_2&=(0,1,0),&p_3&=(1,1,0),\\
p_4&=(0,0,1),&p_5&=(1,0,1),&p_6&=(0,1,1).
\end{aligned}
\]

La loro somma in caratteristica due è

\[
p_1+\cdots+p_6=(1,1,1)=p_7.
\]

Le sette rette sono le terne con somma nulla:

\[
123,\;145,\;246,\;347,\;167,\;257,\;356.
\]

Il file Lean associato formalizza i sette vettori, le sette terne e le identità di somma nulla, senza usare `sorry`.

## Limite logico essenziale

Il codice certifica il piano di Fano **dopo aver scelto** la codifica dei sei generatori. Non dimostra che la codifica sia imposta dalle coordinate sferiche, dai lati o dalle incidenze dei dodici triangoli. Tale derivazione resta **OPEN**.

In particolare, non si afferma che il piano di Fano sia immerso nel piano proiettivo reale. La costruzione proposta è una codifica binaria/combinatoria associata a una geometria reale.

## Collegamento a Q6

Per \(Q_6=\mathbb F_2^3\oplus\mathbb F_2^3\), la partizione per coordinate nulle dà

\[
64=1+7+7+49.
\]

I due blocchi \(\{(u,0):u\ne0\}\) e \(\{(0,v):v\ne0\}\) sono le due copie di punti di \(PG(2,\mathbb F_2)\). Lo scambio dei fattori \((u,v)\mapsto(v,u)\) è un'involuzione.

## Verifiche richieste prima di promuovere il risultato

1. Compilare il file Lean con la toolchain del repository.
2. Ricavare i dodici triangoli dalle coordinate effettive dei sei quadrati.
3. Costruire la matrice di incidenza geometrica triangolo–vertice/lato.
4. Dimostrare che il quoziente e la mappa indotti da tale matrice coincidono, a meno di permutazione delle basi, con la codifica binaria formalizzata qui.
5. Solo allora classificare il ponte Vesica–Fano come PROVED.


## Correzione geometrica: audit dell'antipodalità

L'audit `antipodal_chart_audit.md` mostra che la griglia originaria di tre quadrati per fascia non è preservata dall'antipodalità: nella coordinata riscalata \(s=3\alpha\theta/(2\pi)\), la mappa induce \(s\mapsto s+3\alpha/2\), cioè uno spostamento di una volta e mezza la larghezza di un quadrato. Un quadrato viene quindi spezzato fra due quadrati, e non è lecito identificare automaticamente i sei triangoli a coppie antipodali.

La conseguenza è che il quoziente astratto \(W/R\) resta un modello algebrico, ma non è ancora il quoziente geometrico della partizione proposta. Prima di derivare Fano occorre scegliere una cellulation antipodalmente invariante (per esempio con un numero pari di settori longitudinali per fascia) e una regola delle diagonali equivarante.

Questo audit corregge esplicitamente la precedente identificazione geometrica; non modifica il certificato algebrico Fano.


## Nuova cellulation antipodalmente invariante: cubo inscritto

La soluzione che conserva esattamente **sei quadrilateri e dodici triangoli** è la proiezione radiale della superficie di un cubo centrato nell'origine sulla sfera. Le sei facce del cubo diventano sei celle sferiche; ogni faccia viene divisa in due triangoli con diagonali scelte equivariantemente sulle facce opposte. L'antipodalità accoppia esattamente i dodici triangoli in sei orbite.

Riferimenti interni:
- `research/vesica_fano_12_triangle_linearization/cube_sphere_antipodal_cellulation.md`: definizione della cellulation.
- `research/vesica_fano_12_triangle_linearization/quotient_chain_complex.md`: complesso cellulare del quoziente antipodale.

Il quoziente è una cellulation di \(\mathbb{RP}^2\) con 4 vertici, 9 spigoli e 6 facce triangolari. Le matrici di bordo soddisfano \(D_1D_2=0\), con ranghi 3 e 5; la omologia su \(\mathbb F_2\) ha dimensioni \((1,1,1)\). Questo è un risultato combinatorio esatto, ma **non** è ancora il piano di Fano: il quoziente reale \(\mathbb{RP}^2\) e il piano finito \(PG(2,\mathbb F_2)\) sono oggetti distinti.

La precedente proposta di suddividere le fasce in sei settori longitudinali è superata come soluzione preferita: il cubo inscritto conserva direttamente il numero desiderato di sei celle e dodici triangoli.


## Derivazione canonica del piano di Fano dal grafo quoziente

Il nuovo risultato è nel file research/vesica_fano_12_triangle_linearization/fano_from_k4_cycle_space.md.

Le quattro orbite di vertici antipodali sono \(A,B,C,D\). Le sei orbite degli spigoli del cubo collegano tutte le coppie distinte fra queste quattro classi: il grafo quoziente è quindi \(K_4\).

Il suo spazio dei cicli binari ha dimensione
\[
\dim Z_1(K_4;\mathbb F_2)=6-(4-1)=3.
\]
I sette elementi non nulli di questo spazio sono i sette punti di \(PG(2,\mathbb F_2)\). Le rette sono forzate dalla somma simmetrica:
\[
\{x,y,x+y\},\qquad x\ne y,\quad x,y\ne0.
\]
Con la base di cicli triangolari \(b_1=AB+AC+BC\), \(b_2=AB+AD+BD\), \(b_3=AC+AD+CD\), le sette terne risultano esattamente
\[
123,\ 145,\ 246,\ 347,\ 167,\ 257,\ 356.
\]

Quindi il ponte combinatorio è ora **EXACT_COMBINATORIAL**:
\[
S^2\text{ (cubo inscritto)}
\to K_4\text{ (quoziente antipodale degli spigoli)}
\to Z_1(K_4;\mathbb F_2)\cong\mathbb F_2^3
\to PG(2,\mathbb F_2).
\]
La costruzione produce il piano di Fano come geometria del ciclo-spazio del grafo quoziente. Non afferma un'immersione di Fano in \(\mathbb{RP}^2\). Le dodici facce triangolari forniscono la cellulation antipodale; i sette punti di Fano sono invece i sette cicli binari non nulli del suo grafo quoziente \(K_4\), non i sei triangoli-orbita.


## Raffinamento geometrico: i sette punti Fano come quattro esagoni e tre coppie di quadrati

Nuovo file: research/vesica_fano_12_triangle_linearization/fano_hexagons_square_pairs.md.

La copertura a due fogli \(Q_3\to K_4\) permette di sollevare:
- i quattro triangoli di \(K_4\) in quattro cicli esagonali antipodalmente invarianti sul cubo sferico;
- i tre cicli Hamiltoniani di \(K_4\) in tre coppie di facce quadrate opposte.

Quindi i sette elementi non nulli dello spazio dei cicli hanno una realizzazione geometrica concreta:
\[
7=4\text{ esagoni sferici}+3\text{ coppie antipodali di quadrati}.
\]
La costruzione contiene in particolare i sei quadrati e due esagoni distinti richiesti nel programma iniziale; la simmetria completa del cubo ne forza altri due.

Con la numerazione Fano già fissata, le sette rette diventano:
\[
\begin{array}{lll}
(H_{ABC},H_{ABD},S_{ACBD}),&
(H_{ABC},H_{ACD},S_{ABCD}),\\
(H_{ABD},H_{ACD},S_{ABDC}),&
(S_{ACBD},H_{ACD},H_{BCD}),\\
(H_{ABC},S_{ABDC},H_{BCD}),&
(H_{ABD},S_{ABCD},H_{BCD}),\\
(S_{ACBD},S_{ABCD},S_{ABDC}).
\end{array}
\]
Qui \(H\) indica il sollevamento esagonale di un triangolo del quoziente; \(S\) indica la coppia antipodale di facce che solleva un ciclo Hamiltoniano. Le rette sono relazioni di somma simmetrica fra cicli, non ancora configurazioni classiche di Pascal/Pappo/Desargues.

Il confronto con Pascal, Pappo e Desargues resta il passo successivo: richiede una proiezione e una mappa d'incidenza esplicite, non una semplice analogia visiva.


## Audit di compatibilità Pascal–antipodalità

Nuovo file: research/vesica_fano_12_triangle_linearization/pascal_antipodal_compatibility_audit.md.

Il controllo stabilisce una separazione necessaria:
- prima del quoziente, ogni esagono sollevato ha sei vertici sferici distinti;
- dopo il quoziente antipodale, quei sei vertici diventano soltanto tre punti distinti;
- pertanto non si può applicare Pascal ai sei vertici **dopo** il quoziente.

È stato inoltre eseguito un test esatto in coordinate per \(H_{ABC}\): nella proiezione stereografica dal vertice escluso \(P=(-1,1,1)\), i sei punti diventano \((-3,3),(-6,-6),(0,-6),(6,-6),(3,3),(0,12)\). La matrice dei coefficienti dell'equazione conica generale ha determinante \(-34012224\ne0\), quindi questi sei punti non appartengono a una conica in questa proiezione. È un'ostruzione per questa scelta naturale, non per ogni possibile proiezione o scelta di sei punti.

Conclusione: il ponte Fano via \(K_4\) resta esatto; il ponte Pascal/Pappo/Desargues richiede una configurazione distinta di sei punti su conica, costruita prima del quoziente antipodale. Non identifichiamo il piano reale con quello di Fano.


## Configurazione esatta di Pascal dalle due circonferenze della Vesica

Nuovo file: research/vesica_fano_12_triangle_linearization/vesica_pascal_exact_configuration.md.

Sono state scelte due circonferenze unitarie con centri \((-1/2,0)\) e \((1/2,0)\), e sei punti razionali, tre su ciascuna. I sei punti appartengono alla conica non singolare
\(4x^2+24y^2+24y-1=0\), il cui determinante omogeneo è \(672\).

Per l'ordine \(P_1,\ldots,P_6\), le tre intersezioni dei lati opposti sono
\([13:44:-30]\), \([3:-1:0]\), \([11:6:-6]\). Sono allineate sulla retta esatta
\(6X+18Y+29Z=0\); il determinante dei tre vettori omogenei è zero.

**EXACT_CERTIFICATE:** configurazione razionale di Pascal verificata.
**OPEN:** derivare questa scelta dalla suddivisione sferica precedente e costruire la compatibilità con l'antipodalità e con il modello Fano via \(K_4\). Non si afferma alcuna immersione di Fano in \(\mathbb{RP}^2\).


## Certificati razionali di Pappo e Desargues

Nuovo file: research/vesica_fano_12_triangle_linearization/pappus_desargues_exact_certificates.md.

**Pappo:** due rette \(y=0\), \(y=1\), con triple \(A=(0,0),B=(1,0),C=(2,0)\) e \(a=(0,1),b=(1,1),c=(3,1)\). I tre punti \(Ab\cap aB\), \(Ac\cap aC\), \(Bc\cap bC\) sono \([1:1:2]\), \([6:2:5]\), \([5:1:3]\), sulla retta \(x+7y-4z=0\). È la configurazione di Pappo come caso degenere di Pascal.

**Desargues:** centro \(O=[0:0:1]\), triangoli \(ABC\) e \(A'B'C'\) con \(A=[1:0:1]\), \(B=[0:1:1]\), \(C=[1:1:1]\), \(A'=[2:0:1]\), \(B'=[0:3:1]\), \(C'=[4:4:1]\). Le intersezioni dei lati corrispondenti sono \([4:-3:1]\), \([1:-2:1]\), \([-8:1:1]\), sulla retta \(x+3y+5z=0\).

**EXACT_CERTIFICATE:** entrambi i calcoli sono razionali e verificabili per sostituzione/determinante.
**OPEN:** una codifica canonica dei dati completi Pappo/Desargues nello spazio dei cicli di \(K_4\); non si postula un'immersione in Fano, impossibile per cardinalità e struttura d'incidenza.
