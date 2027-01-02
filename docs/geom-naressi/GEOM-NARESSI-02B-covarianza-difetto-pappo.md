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


## 8. GEOM-NARESSI-02B.3 — Simmetrie algebriche del residuo

Poniamo
\[
\Delta(a,b)=ab-ba.
\]
In questa sezione si classificano tre operazioni algebriche sui parametri. È essenziale distinguere tali operazioni da una permutazione geometrica dei sei punti: l'identificazione fra le due richiede una verifica della costruzione d'incidenza e della rinormalizzazione.

### 8.1 Scambio dei parametri

Per l'involuzione algebrica \(\tau(a,b)=(b,a)\),
\[
\Delta(\tau(a,b))=ba-ab=-\Delta(a,b).
\]
Quindi lo scambio dei due parametri inverte il residuo. In caratteristica diversa da 2, se \(\Delta\ne0\), il residuo è distinto dal suo opposto. In caratteristica 2, invece, \(-\Delta=\Delta\), perciò il segno non distingue le due configurazioni.

**Stato:** PROVED come identità algebrica. OPEN quanto all'identificazione di \(\tau\) con una specifica permutazione dei punti della configurazione geometrica di Pappo.

### 8.2 Coniugazione interna simultanea

Sia \(u\in K^\times\) e si ponga
\[
a'=uau^{-1},\qquad b'=ubu^{-1}.
\]
Allora
\[
\begin{aligned}
\Delta(a',b')
&=(uau^{-1})(ubu^{-1})-(ubu^{-1})(uau^{-1})\\
&=u(ab-ba)u^{-1}\\
&=u\Delta(a,b)u^{-1}.
\end{aligned}
\]
La nullità è preservata e il residuo si trasforma per coniugazione interna. Non è in generale invariato come elemento di \(K\), salvo che \(u\) commuti con \(\Delta\).

**Stato:** PROVED come identità algebrica per ogni corpo con divisione.

### 8.3 Anti-automorfismi e inversione dell'ordine

Sia \(\varphi:K\to K\) un anti-automorfismo, cioè
\[
\varphi(xy)=\varphi(y)\varphi(x),\qquad
\varphi(x-y)=\varphi(x)-\varphi(y).
\]
Applicandolo al residuo:
\[
\begin{aligned}
\varphi(\Delta(a,b))
&=\varphi(ab)-\varphi(ba)\\
&=\varphi(b)\varphi(a)-\varphi(a)\varphi(b)\\
&=-\Delta(\varphi(a),\varphi(b)).
\end{aligned}
\]
L'anti-automorfismo inverte dunque l'ordine del commutatore. Anche qui la nullità è preservata.

Per i quaternioni di Hamilton, la coniugazione quaternionica \(q\mapsto\bar q\) è un anti-automorfismo. Con \(a=i\), \(b=j\):
\[
\Delta(i,j)=2k,\qquad
\Delta(\bar i,\bar j)=\Delta(-i,-j)=2k,
\]
mentre
\[
\overline{\Delta(i,j)}=-2k
=-\Delta(\bar i,\bar j).
\]
Questo esempio rende visibile la distinzione tra applicare l'anti-automorfismo al valore del residuo e ricalcolare il residuo sugli argomenti trasformati.

**Stato:** PROVED per ogni anti-automorfismo; EXACT_CERTIFICATE per il test quaternionico.

### 8.4 Tabella delle leggi

| Operazione sui parametri | Legge del residuo | Effetto sulla nullità |
|---|---|---|
| Scambio \(a\leftrightarrow b\) | \(\Delta'=-\Delta\) | preservata |
| Coniugazione simultanea per \(u\) | \(\Delta'=u\Delta u^{-1}\) | preservata |
| Anti-automorfismo \(\varphi\) | \(\varphi(\Delta)=-\Delta(\varphi(a),\varphi(b))\) | preservata |

### 8.5 Limite geometrico e compito successivo

Le identità sopra sono dimostrate nell'algebra dei parametri e non autorizzano ancora a dire che:
1. lo scambio \(a\leftrightarrow b\) sia indotto da uno specifico elemento del gruppo di permutazioni della configurazione di Pappo;
2. la coniugazione interna sia sempre una collineazione del piano coordinatizzato nella convenzione destra adottata;
3. un anti-automorfismo definisca automaticamente una collineazione anziché, eventualmente, una correlazione o una dualità.

Per chiudere questo punto occorre partire dai sei punti etichettati, applicare una permutazione concreta, ricostruire le intersezioni e normalizzare nuovamente la configurazione. Solo il confronto finale dei nuovi parametri con \((a,b)\) stabilirà quale delle leggi precedenti è geometricamente realizzata.

- **PROVED:** le tre identità algebriche e la preservazione della nullità.
- **EXACT_CERTIFICATE:** il test \(\mathbb H\), \(a=i,b=j\).
- **OPEN:** realizzazione delle operazioni mediante permutazioni/dualità geometriche e classificazione del sottogruppo che agisce sul residuo.


## 9. GEOM-NARESSI-02B.4 — Audit delle permutazioni geometriche

Questa sezione separa tre oggetti che non vanno identificati senza calcolo:

- una permutazione delle etichette dei sei punti iniziali;
- la configurazione di rette e intersezioni ricostruita dopo tale permutazione;
- la coppia di parametri ottenuta riportando la configurazione alla carta normalizzata di §1.

### 9.1 Dato coordinato effettivamente disponibile

La carta fissata fornisce i sei rappresentanti iniziali
\[
A_1=e_1,\quad A_2=e_2,\quad A_3=e_3,\quad
B_3=(1,1,1)^t,\quad
C_2=(a,1,1)^t,\quad C_1=(1,b,1)^t,
\]
e le tre intersezioni derivate
\[
B_1=(ab,b,1)^t,\quad B_2=(a,ba,1)^t,\quad
C_3=(ab,ba,1)^t.
\]
Questi dati bastano a verificare il residuo finale, ma non bastano da soli a identificare l'azione di tutto il gruppo simmetrico sui parametri: occorre anche sapere, per ogni permutazione ammessa, quali coppie di punti definiscono le due rette iniziali e quali intersezioni devono essere ricalcolate.

### 9.2 Test di normalizzazione obbligatorio

Per una permutazione concreta \(\pi\) dei sei punti, la procedura corretta è:

1. permutare i sei punti, senza permutare formalmente \(a,b\) a priori;
2. ricostruire le rette-generatrici secondo la definizione geometrica originaria;
3. ricalcolare, nell'ordine, le intersezioni che definiscono i tre punti derivati;
4. verificare che la configurazione risultante sia ancora nella stessa classe di configurazioni non degeneri;
5. trovare una collineazione di rinormalizzazione che riporti i punti di riferimento a \(A_1,A_2,A_3,B_3\);
6. leggere i parametri normalizzati \((a_\pi,b_\pi)\) e calcolare
\[
\Delta_\pi=a_\pi b_\pi-b_\pi a_\pi.
\]

Solo a questo punto è lecito assegnare alla permutazione la legge \(\Delta_\pi=\Delta\), \(-\Delta\), una coniugazione, o un'altra trasformazione.

### 9.3 Perché non si dichiara ancora un'azione di \(S_6\)

La sola lista dei sei rappresentanti e delle tre intersezioni non specifica in modo autosufficiente:
- l'incidenza originaria che determina le due rette portanti;
- la corrispondenza esatta fra le etichette \(A_i,B_i,C_i\) e i sei vertici del diagramma classico;
- la regola di normalizzazione dopo una permutazione, inclusi i lati delle moltiplicazioni nel caso non commutativo.

In particolare, lo scambio algebrico \((a,b)\mapsto(b,a)\) di §8.1 non viene promosso a permutazione geometrica. Farlo senza ricostruire le intersezioni sarebbe precisamente il salto logico che questo dossier intende evitare.

### 9.4 Risultato e blocco residuo

- **PROVED:** il protocollo di rinormalizzazione è necessario; una volta ottenuta una collineazione di rinormalizzazione, la nullità del residuo è preservata per §2 e §7.
- **EXACT_CERTIFICATE:** la carta iniziale ha residuo \(ab-ba\), con witness quaternionico \(2k\ne0\).
- **OPEN:** l'azione concreta delle permutazioni geometriche sui parametri; il sottogruppo che preserva o inverte il residuo; il gluing dei residui in un fibrato associato.

**Dato necessario per chiudere il calcolo:** la definizione completa del diagramma di Pappo adottata in 01G/01H, ossia le sei incidenze che identificano le due rette portanti e le coppie di punti usate per ciascuna intersezione. Non viene sostituita da una convenzione ricostruita per supposizione.

### 9.5 Conseguenza per il fibrato del difetto

Il risultato di §7 dà già una legge locale di rappresentante
\[
r' = \mu r\lambda,
\]
mentre il trasporto coerente di punto e retta dà \(l'x'=lx\). Questo è un dato sufficiente per formulare il problema di gluing, ma non per dichiarare costruito un fibrato canonico: occorre specificare il gruppo strutturale e le funzioni di transizione indotte dalle normalizzazioni geometriche effettivamente realizzate.

La prossima verifica non è quindi una classificazione astratta di \(S_6\), ma il calcolo esplicito dei generatori del gruppo di automorfismi del diagramma d'incidenza adottato in 01G/01H.


## 10. GEOM-NARESSI-02B.5 — Una permutazione geometrica esplicita: scambio dei due assi coordinati

Il dossier 01H fissa le due terne iniziali
\[
(A_1,B_3,C_2),\qquad (A_2,B_3,C_1),
\]
con
\[
C_2=(a,1,1)^t,\qquad C_1=(1,b,1)^t.
\]
Questo consente ora di realizzare geometricamente, e non solo formalmente, lo scambio dei parametri di §8.1.

### Teorema 02B.5 — Scambio coordinato e scambio delle due terne

Sia
\[
M=\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&1
\end{pmatrix}\in GL_3(K).
\]
La collineazione \(T_M:x\mapsto Mx\) induce
\[
A_1\leftrightarrow A_2,\qquad
A_3\mapsto A_3,\qquad B_3\mapsto B_3,
\]
e scambia i due punti parametrici secondo
\[
M C_2(a)=(1,a,1)^t=C_1(b'),\quad b'=a,
\]
\[
M C_1(b)=(b,1,1)^t=C_2(a'),\quad a'=b.
\]
Pertanto la configurazione trasformata è nuovamente nella carta normalizzata del §1 con
\[
(a',b')=(b,a).
\]

**Dimostrazione.** Le immagini dei quattro punti di riferimento sono quelle indicate per moltiplicazione matriciale. Le immagini dei punti parametrici sono
\[
M(a,1,1)^t=(1,a,1)^t,\qquad
M(1,b,1)^t=(b,1,1)^t.
\]
Sono precisamente i rappresentanti normalizzati di \(C_1(b')\) e \(C_2(a')\), con \(b'=a\) e \(a'=b\). La matrice è involutiva, dunque la rinormalizzazione è già esatta e non richiede ulteriori riscalamenti. \(\square\)

### Controllo delle intersezioni derivate

La verifica non si ferma ai sei punti iniziali. Applicando \(M\) ai punti derivati:
\[
M B_1(ab,b,1)^t=(b,ab,1)^t
=(a',b'a',1)^t=B'_2,
\\]
\\[
M B_2(a,ba,1)^t=(ba,a,1)^t
=(a'b',b',1)^t=B'_1,
\\]
\\[\nM C_3(ab,ba,1)^t=(ba,ab,1)^t
=(a'b',b'a',1)^t=C'_3.
\]
Qui \(a'=b\), \(b'=a\); l'ordine dei fattori è stato mantenuto in ogni uguaglianza. Le intersezioni della costruzione sono quindi equivarianti rispetto a questa permutazione.

### Legge sul residuo

Nella carta trasformata:
\[
\begin{aligned}
\Delta'_P
&=a'b'-b'a'\\
&=ba-ab\\
&=-\Delta_P(a,b).
\end{aligned}
\]
Quindi questa specifica collineazione realizza davvero lo scambio geometrico dei parametri e inverte il rappresentante del difetto. La sua nullità resta invariata. In caratteristica 2 il segno è indistinguibile, come già osservato in §8.1.

### Portata esatta del risultato

- **PROVED:** la matrice coordinata \(M\) induce lo scambio geometrico \(A_1\leftrightarrow A_2\), \(C_2\leftrightarrow C_1\), mantenendo \(A_3,B_3\).
- **PROVED:** la rinormalizzazione dà esattamente \((a',b')=(b,a)\).
- **PROVED:** anche \(B_1,B_2,C_3\) sono trasportati nei punti derivati della configurazione rinormalizzata.
- **EXACT_IDENTITY:** \(\Delta'_P=-\Delta_P\), senza ipotesi di commutatività.
- **OPEN:** classificazione dell'intero gruppo di automorfismi del diagramma d'incidenza e determinazione degli altri generatori; questa singola involuzione non autorizza a concludere che tutto \(S_6\) agisca sulla carta normalizzata.


## 10. Correzione critica — la carta di §1 è degenere come configurazione di Pappo

L'audit GEOM-NARESSI-02C ha rilevato che le due terne iniziali di §1 sono
\[
(A_1,B_3,C_2)\subset A_1B_3,\qquad
(A_2,B_3,C_1)\subset A_2B_3.
\]
Le rette portanti condividono \(B_3\), il loro punto d'intersezione. Le due terne non sono disgiunte: la configurazione contiene cinque punti distinti, non sei.

Di conseguenza, le sezioni 1–9 di questo dossier dimostrano proprietà del residuo di una costruzione d'incidenza **degenere**, non la covarianza del difetto di una configurazione classica di Pappo a sei punti. Il calcolo
\[
\Delta_{\mathrm{deg}}(a,b)=ab-ba
\]
e il witness quaternionico \(2k\ne0\) restano esatti come calcoli della costruzione scritta, ma non costituiscono da soli un certificato di non-pappianità.

La legge di rappresentante \(r'=\mu r\lambda\) e l'invarianza della valutazione quando punto e retta sono trasportati insieme restano fatti algebrici corretti per una valutazione lineare fissata; non riparano la degenerazione della configurazione di partenza e non trasformano \(\Delta_{\mathrm{deg}}\) in un invariante canonico del teorema di Pappo.

**Stato corretto:**
- **PROVED:** degenerazione a cinque punti della configurazione §1.
- **PROVED:** formula della valutazione finale \(ab-ba\) nella carta fissata.
- **EXACT_CERTIFICATE:** specializzazione quaternionica \(2k\ne0\) per la costruzione degenere.
- **OPEN:** una derivazione del residuo su una configurazione classica non degenere con sei punti distinti su due rette distinte.

Vedere GEOM-NARESSI-02C e lo script audit_naressi_02c_pappus_degeneracy.py.
