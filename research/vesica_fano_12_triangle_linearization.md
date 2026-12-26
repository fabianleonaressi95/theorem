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
