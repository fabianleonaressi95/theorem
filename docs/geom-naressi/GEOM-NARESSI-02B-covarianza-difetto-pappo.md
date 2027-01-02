# GEOM-NARESSI-02B — Covarianza del difetto di Pappo

## Stato epistemico

- **EXACT_CERTIFICATE (riferimento fissato):** nella configurazione coordinata di GEOM-NARESSI-01G/01H, il residuo dell'ultima incidenza è (\Delta_P(a,b)=ab-ba).
- **PROVED (invarianza geometrica):** la verità/falsità dell'incidenza è indipendente dal riferimento proiettivo, perché una collineazione manda punti, rette e incidenze in punti, rette e incidenze.
- **CONDITIONAL:** la legge esplicita di trasformazione del rappresentante algebrico (\Delta_P) richiede di fissare con precisione convenzioni di modulo, ordine dei coefficienti e classe di cambiamenti di coordinate. Non si dichiara che (\Delta_P) sia già uno scalare o un tensore canonico.
- **OPEN:** costruzione di un oggetto tensoriale/diagonale canonico che rappresenti il difetto e sua eventuale interpretazione orientata.

## 1. Configurazione di riferimento

Si adotta esattamente la convenzione coordinata e l'ordine dei prodotti già fissati in GEOM-NARESSI-01G/01H. Nel riferimento

\[
A_1=(1,0,0),\quad A_2=(0,1,0),\quad A_3=(0,0,1),\quad B_3=(1,1,1),
\]
\[
C_2=(a,1,1),\qquad C_1=(1,b,1),
\]

la costruzione incrociata produce
\[
B_1=(ab,b,1),\qquad B_2=(a,ba,1),\qquad C_3=(ab,ba,1).
\]

La retta (A_3B_3) ha equazione (x-y=0). Il residuo di incidenza, valutato nel rappresentante scelto per (C_3), è pertanto
\[
\boxed{\Delta_P(a,b)=ab-ba.}
\]
Quindi, per questa configurazione non degenere,
\[
C_3\in A_3B_3\quad\Longleftrightarrow\quad \Delta_P(a,b)=0.
\]

Questa equivalenza è la certificazione coordinata di base; non identifica ancora il residuo con una quantità geometrica assoluta.

## 2. Invarianza della nullità

**Teorema 02B.1 — Invarianza proiettiva dell'ostruzione d'incidenza.**

Sia (K) un corpo con divisione e sia fissata una convenzione coerente di coordinate omogenee per il piano proiettivo desarguesiano su (K). Consideriamo la configurazione di Pappo non degenere sopra descritta e il suo residuo (r=ab-ba).

Per ogni collineazione ammissibile (T), siano (T(C_3)) e (T(A_3B_3)) il punto e la retta immagine. Allora
\[
C_3\in A_3B_3
\quad\Longleftrightarrow\quad
T(C_3)\in T(A_3B_3).
\]
Di conseguenza, se (r_T) è il residuo ricalcolato nella carta e nella convenzione coordinate adottate dopo la trasformazione, allora
\[
\boxed{r=0\quad\Longleftrightarrow\quad r_T=0.}
\]

**Dimostrazione.** Una collineazione è, per definizione, una biiezione che preserva l'incidenza. Applicando (T) all'incidenza (o alla non-incidenza) della configurazione iniziale si ottiene esattamente l'incidenza (o la non-incidenza) della configurazione immagine. Nella carta iniziale l'incidenza equivale a (r=0); nella carta trasformata equivale a (r_T=0). Le due condizioni sono dunque equivalenti. \(\square\)

La dimostrazione certifica l'invarianza geometrica della **nullità**, non una formula universale del tipo (r_T=u r v) per unità (u,v\in K^\times). Una formula di questo genere non va usata senza derivare la legge d'azione per la specifica convenzione di coordinate non commutative.

## 3. Rappresentanti omogenei e residui

Un punto omogeneo è una classe di rappresentanti secondo la relazione di equivalenza prevista dalla convenzione adottata; analogamente una retta è una classe di equazioni. Moltiplicare un'equazione di retta per un'unità non nulla non cambia il suo luogo di zeri. Cambiare il rappresentante del punto non cambia l'appartenenza alla retta, purché la moltiplicazione sia effettuata dal lato consentito dalla convenzione di modulo.

Pertanto il valore numerico/algebrico di una valutazione può dipendere dai rappresentanti, mentre il suo annullarsi — e dunque l'incidenza — non dipende da essi. Nel caso non commutativo è essenziale non scambiare l'ordine dei fattori né trasferire uno scalare da sinistra a destra senza giustificazione.

## 4. Witness quaternionico

In (\mathbb H), scegliendo (a=i), (b=j):
\[
ij=k,\qquad ji=-k,\qquad r=ij-ji=2k\ne0.
\]
Poiché (\mathbb H) ha caratteristica zero, (2k\ne0). La configurazione è quindi un witness esatto di mancata chiusura nella convenzione fissata. Una collineazione ammissibile non può trasformare questa non-incidenza in un'incidenza.

## 5. Cosa non è ancora dimostrato

1. Che (r=ab-ba), preso come elemento di (K), sia un invariante canonico indipendente dalla carta.
2. Che esista un tensore canonico di difetto con una legge di trasformazione esplicita.
3. Che il difetto abbia già una direzione, un segno o una misura angolare intrinseci.
4. Che il difetto generi da solo gradienti, baricentri o dimensioni superiori.

Questi sono obiettivi successivi, non conseguenze del teorema 02B.1.

## 6. Programma di verifica successivo

- **02B.2:** fissare formalmente il modello di coordinate come spazio vettoriale destro o sinistro e derivare le regole di cambio di rappresentante.
- **02B.3:** calcolare la trasformazione del residuo per generatori espliciti del gruppo proiettivo ammesso (cambi di carta, permutazioni della configurazione, trasformazioni diagonali e collineazioni elementari).
- **02B.4:** verificare se i residui locali si incollano in una sezione di un fibrato associato; in caso negativo, registrare l'ostruzione al gluing.
- **02C:** solo dopo, studiare se una struttura orientata aggiuntiva consente un'interpretazione geometrica del residuo.

## Riferimenti interni

- GEOM-NARESSI-01G/01H, PR #2037: configurazione armonica e residuo di Pappo.
- GEOM-NARESSI-01L, PR #2038: witness quaternionico e collegamento con il quoziente centrale (2I/\{\pm1\}\cong A_5).

Nessun risultato qui autorizza il merge automatico dei dossier precedenti.


## 7. GEOM-NARESSI-02B.2 — Convenzione destra e legge di rappresentante

Da questa sezione in poi si fissa il seguente modello, che rende espliciti i lati delle moltiplicazioni.

Sia (K) un corpo con divisione. I vettori di (K^3) sono colonne e formano uno spazio vettoriale **destro**: la moltiplicazione per uno scalare è (x\mapsto x\lambda). Le matrici agiscono a sinistra. Un punto è una retta vettoriale destra, dunque (x\sim x\lambda) per (\lambda\in K^\times). Una retta è rappresentata da una riga (l\in M_{1,3}(K)) e ha equazione (lx=0). Questa equazione è compatibile con la relazione di equivalenza perché (l(x\lambda)=(lx)\lambda).

### Lemma 02B.2a — Dipendenza dai rappresentanti

Se si sostituiscono i rappresentanti con
\[
x'=x\lambda,\qquad l'=\mu l,
\qquad \lambda,\mu\in K^\times,
\]
allora il residuo di valutazione diventa
\[
r'=l'x'=\mu(lx)\lambda=\mu r\lambda.
\]
In particolare (r'=0\iff r=0). Il valore (r\in K) non è quindi uno scalare proiettivo assoluto; la sua classe di nullità è ben definita. La formula non richiede commutatività.

### Lemma 02B.2b — Covarianza sotto cambiamento lineare di coordinate

Sia (M\in GL_3(K)) e si effettui il cambiamento di coordinate
\[
x'=Mx.
\]
La riga che rappresenta la stessa retta nelle nuove coordinate è
\[
l'=lM^{-1}.
\]
Di conseguenza
\[
l'x'=(lM^{-1})(Mx)=lx.
\]
Quindi, se si trasportano insieme punto e retta e si usano i rappresentanti indotti da (M), il residuo di valutazione è esattamente invariato. Se poi si scelgono nuovi rappresentanti omogenei, si ricade nella legge (r'=\mu r\lambda) del Lemma 02B.2a.

### Verifica esplicita: trasformazioni diagonali

Per (D=\operatorname{diag}(d_1,d_2,d_3)\), con (d_i\in K^\times), la configurazione iniziale contiene
\[
A_3=e_3,\quad B_3=(1,1,1)^t,\quad C_3=(ab,ba,1)^t,
\]
e la retta (A_3B_3) è rappresentata da (l=(1,-1,0)). Nelle coordinate trasformate:
\[
A'_3=DA_3,\quad B'_3=DB_3,\quad C'_3=DC_3,
\]
\[
l'=lD^{-1}=(d_1^{-1},-d_2^{-1},0).
\]
La valutazione è
\[
l'C'_3
=(d_1^{-1},-d_2^{-1},0)
(d_1ab,d_2ba,d_3)^t
=ab-ba.
\]
L'ordine dei fattori è mantenuto: (d_1^{-1}d_1ab=ab) e (d_2^{-1}d_2ba=ba). Non si è usata la commutatività di (K).

**Conclusione certificata per questa classe:** il residuo (ab-ba), con i rappresentanti trasportati canonicamente, è invariato sotto ogni cambiamento diagonale invertibile di coordinate. Con riscalamenti indipendenti dei rappresentanti di punto e retta, la legge generale è (r\mapsto\mu r\lambda), dunque è preservata esattamente la sua nullità.

### Portata e limiti

- **PROVED:** legge (r' = \mu r\lambda) per il cambio dei rappresentanti, nel modello destro qui fissato.
- **PROVED:** invarianza esatta (l'x'=lx) sotto ogni (M\in GL_3(K)), quando punto e retta sono trasportati insieme con i rappresentanti indotti.
- **EXACT_CERTIFICATE:** calcolo diagonale esplicito per il residuo di Pappo della configurazione fissata.
- **OPEN:** la legge d'azione sui parametri (a,b) quando si riporta una configurazione trasformata alla forma normalizzata iniziale; le permutazioni dei sei punti e i generatori proiettivi che cambiano la normalizzazione richiedono calcoli separati. Non si conclude ancora che esista un tensore canonico del difetto o un fibrato associato già identificato.

La convenzione destra adottata deve essere confrontata riga per riga con le convenzioni dei dossier 01G/01H prima di estendere automaticamente i risultati a tutte le loro formule di costruzione. Le identità qui dimostrate sono autonome una volta assunti i rappresentanti e la formula (C_3=(ab,ba,1)^t).
