# T385 — Q6, teleparallelismo discreto e confronto con Cartan \(D_{\mathrm{IV}}^{(4)}\)

**Stato:** documento di costruzione e specifica di verifica.  
**Classificazione:** identità cochain `EXACT`; realizzazione geometrica su \(D_{\mathrm{IV}}\) `OPEN`; identificazione fisica Jessen–Jitterbug `OPEN`.  
**Non dichiarato:** test Lean, CI, convergenza al continuo o risultato fisico verificato.

## 1. Scopo e correzione concettuale

Il modello deve distinguere tre oggetti che non vanno chiamati tutti «curvatura»:

1. la curvatura della connessione teleparallela di Weitzenböck;
2. la torsione della stessa connessione;
3. la curvatura della connessione di Levi-Civita o della connessione canonica sullo spazio simmetrico.

Per la connessione di Weitzenböck la condizione definitoria è

\[
R^W=0,
\]

mentre la torsione può essere non nulla:

\[
T^W\ne0.
\]

Una metrica costruita da un coframe può avere curvatura di Levi-Civita non nulla anche se \(R^W=0\). Non si deve quindi trasferire il termine di curvatura di una connessione all'altra.

La precedente tavola Q6 che scriveva un termine «curvatura = olonomia sulle facce» dentro la decomposizione di Weitzenböck va corretta: se i trasporti sono quelli di \(W\), l'olonomia facciale deve essere identità. Un termine geometrico in una formula di Bochner–Weitzenböck richiede una derivazione specifica e non è, per definizione, \(R^W\).

## 2. Complesso cellulare e convenzioni

Sia \(K\) un complesso cellulare orientato. Indichiamo con \(C^k(K;V)\) le cochain a valori in uno spazio vettoriale \(V\), e con

\[
d_k:C^k(K;V)\longrightarrow C^{k+1}(K;V)
\]

i differenziali cellulari. Le orientazioni sono fissate una volta per tutte e le matrici di incidenza hanno coefficienti interi.

Per un sistema locale piatto si usa il differenziale covariante \(D^W\). La piattezza assicura

\[
(D^W)^2=0.
\]

Nel caso banale, con tutti i trasporti identità, \(D^W=d\).

**Convenzione discreta adottata in questo audit:** il coframe è una 1-cochain \(e\in C^1(K;V)\); la torsione discreta è la sua derivata covariante:

\[
\boxed{T^W:=D^W e\in C^2(K;V).}
\]

Questa è una definizione cochain precisa. La sua interpretazione come discretizzazione della torsione di Cartan richiede inoltre una scelta di coframe, rappresentazioni e leggi di gauge; non viene assunta automaticamente.

## 3. Trasporti, olonomia e torsione

Su ogni arco orientato \(u\to v\) si assegna un isomorfismo

\[
U_{uv}:V_u\to V_v,\qquad U_{vu}=U_{uv}^{-1}.
\]

Per una faccia triangolare orientata \(f=(u,v,w)\), l'olonomia è

\[
H_f=U_{wu}U_{vw}U_{uv}.
\]

La condizione locale di piattezza è

\[
\boxed{H_f=I\quad\text{per ogni faccia }f.}
\]

Con \(U=I\), il differenziale covariante coincide con quello cellulare e, per \(f=(u,v,w)\),

\[
T_f=e_{uv}+e_{vw}+e_{wu}.
\]

In un sistema locale non banale la stessa somma va eseguita dopo il trasporto di ciascun contributo in una fibra comune; la formula astratta \(T^W=D^W e\) evita ambiguità di convenzione.

## 4. Certificato esatto: torsione non nulla e curvatura nulla

Sia \(a\) un singolo arco orientato e sia \(b\in V\), \(b\ne0\). Poniamo

\[
e_a=b,\qquad e_c=0\quad(c\ne a),\qquad U_{uv}=I.
\]

Allora, per ogni faccia,

\[
H_f=I.
\]

La torsione vale

\[
T_f=(d e)(f)=
\begin{cases}
+b & \text{se }a\text{ compare nel bordo di }f
       \text{ con orientazione concorde},\\
-b & \text{se compare con orientazione opposta},\\
0 & \text{se }a\text{ non appartiene al bordo di }f.
\end{cases}
\]

Quindi

\[
\boxed{R^W=0,\qquad T^W\ne0.}
\]

È un certificato algebrico esatto di una 2-cochain di torsione non nulla prodotta da un coframe globale. Non è ancora una derivazione da cerniere fisiche Jessen–Jitterbug.

### 4.1 Bipiramide eptagonale

Per la bipiramide eptagonale \(B_7\):

\[
|V|=9,\quad |E|=21,\quad |F|=14,\quad
\chi=9-21+14=2.
\]

Ogni spigolo di una superficie chiusa è incidente a due facce con orientazioni indotte opposte. Il coframe concentrato su un singolo spigolo produce pertanto due contributi \(+b\) e \(-b\), e

\[
\sum_{f\in F(B_7)}T_f=0.
\]

Questa somma globale è una conseguenza dell'orientazione coerente e della chiusura della superficie. La bipiramide è bidimensionale: non possiede 3-celle interne sulle quali testare una legge di Bianchi volumetrica.

### 4.2 Q6

Per il 2-scheletro del 6-cubo:

\[
|V|=64,\quad |E|=192,\quad |F|=240.
\]

Il cubo completo contiene inoltre 160 celle tridimensionali. Esse possono essere usate come celle di controllo per verificare l'identità di Bianchi discreta, pur non essendo 3-celle del solo 2-scheletro considerato isolatamente.

Con \(D^W=d\) e \(T^W=de\),

\[
D^W T^W=d^2e=0.
\]

Per ogni 3-cella cubica \(c\), la verifica esplicita è

\[
\boxed{\sum_{f\subset\partial c}
[\partial c:f]\,T_f=0,}
\]

dove \([\partial c:f]\in\{+1,-1\}\) è il coefficiente di incidenza orientato. Per trasporti non banali si usa la versione covariante con i trasporti verso una fibra comune.

## 5. Torsione esatta e coomologia di Q6

Poiché \(T^W=D^W e\), la torsione costruita in questo modo è una cochain esatta:

\[
[T^W]=0\in H^2(K;\mathcal V).
\]

Nel caso di coefficienti reali banali, per Q6:

\[
H^2(Q_6;\mathbb R)\cong\mathbb R^{111}.
\]

La costruzione elementare non genera una classe non nulla in questi 111 modi. Per ottenere una classe coomologica non banale occorre cambiare il problema, ad esempio usando coframe locali con dati di transizione, un difetto/rimozione di celle, o un sistema locale con olonomia non banale. In quest'ultimo caso non si può continuare a imporre contemporaneamente la piattezza globale banale senza specificare con precisione il sistema locale.

Questa distinzione separa:
- torsione locale non nulla;
- torsione esatta globale;
- classe coomologica di torsione non nulla.

Non sono affermazioni equivalenti.

## 6. Realizzazione continua teleparallela su \(D_{\mathrm{IV}}^{(4)}\)

Consideriamo il dominio simmetrico non compatto

\[
D_{\mathrm{IV}}^{(4)}
=\frac{SO_0(4,2)}{SO(4)\times SO(2)}.
\]

Ha dimensione complessa 4 e dimensione reale 8. È contrattile; il suo fibrato tangente è dunque banalizzabile. Scelto un coframe globale ortonormale \(e^a\), si può definire una connessione di Weitzenböck dichiarando quel frame globalmente parallelo:

\[
\nabla^W e_a=0.
\]

In tale frame:

\[
\boxed{R^W=0,\qquad T^a=de^a.}
\]

La torsione è in generale non nulla. La scelta del frame non è canonica: è un dato aggiuntivo del modello e deve essere dichiarato.

La metrica indotta dal coframe può avere curvatura di Levi-Civita non nulla:

\[
R^{LC}\ne0.
\]

Le due connessioni metriche sono legate dalla contorsione \(K\), con convenzione

\[
\omega^{LC}=\omega^W+K.
\]

Il segno della formula per \(K\) in termini di \(T\) dipende dalle convenzioni sugli indici; non si fissa qui una formula componente senza aver prima fissato tali convenzioni.

### 6.1 Connessione canonica dello spazio simmetrico

La connessione canonica della geometria simmetrica è un oggetto distinto. Nella decomposizione riduttiva

\[
\mathfrak{so}(4,2)=\mathfrak h\oplus\mathfrak m,\qquad
\mathfrak h=\mathfrak{so}(4)\oplus\mathfrak{so}(2),
\]

la struttura simmetrica implica \([\mathfrak m,\mathfrak m]\subseteq\mathfrak h\). La connessione canonica associata è torsion-free nel modello simmetrico e ha in generale curvatura non nulla.

Non si deve identificarla con la connessione teleparallela scelta mediante un frame globale. Il confronto passa attraverso la differenza tra connessioni e la contorsione, dopo aver specificato le identificazioni dei fibrati.

### 6.2 Attenzione alla dimensione del pullback

Una mappa \(F:|B_7|\to D_{\mathrm{IV}}^{(4)}\) ha dominio bidimensionale. Il pullback \(F^*e\) fornisce soltanto dati tangenziali di rango al più 2; non è un coframe completo di rango 8 su \(B_7\). Per conservare le otto direzioni occorre specificare un fibrato normale o una scelta di frame ambientale. Non si può chiamare il pullback una realizzazione 8-dimensionale senza questi dati.

Inoltre il gruppo affine euclideo \(SE(8)\) usato come modello di trasporto discreto non è il gruppo \(SO_0(4,2)\). Un collegamento richiede una costruzione esplicita tramite coframe, struttura di frame e rappresentazione; non è un'identificazione di gruppi.

## 7. Laplaciano sheaf e identità di Bochner–Weitzenböck

Per un complesso di cochain con differenziali \(D_k\), il Laplaciano di grado \(k\) è

\[
\Delta_k=D_{k-1}D_{k-1}^{*}+D_k^{*}D_k.
\]

In particolare, per il Laplaciano sheaf sui 0-cochain nel modello standard:

\[
L_{\mathcal F}=D_0^{*}D_0.
\]

Un'identità di tipo Bochner–Weitzenböck può riscrivere un operatore come somma di un termine di connessione e di termini geometrici. Non è un'identità universale ottenuta semplicemente rinominando i blocchi della matrice. Occorre dichiarare:
- l'operatore e il grado;
- i prodotti scalari;
- la connessione e il suo adjoint;
- il termine geometrico;
- l'eventuale residuo e la sua norma.

La formula precedentemente proposta

\[
L_{\mathcal F}=\nabla_{\mathcal F}^{*}\nabla_{\mathcal F}
+\mathcal R_{\mathcal F}+E_{\mathcal F}
\]

rimane una decomposizione candidata finché non è derivata e verificata. Se \(\nabla_{\mathcal F}\) è la connessione teleparallela, non si può interpretare \(\mathcal R_{\mathcal F}\) come curvatura \(R^W\), che è nulla. Un termine di curvatura può riferirsi a un'altra connessione o a un diverso operatore.

La positività della curvatura di uno sheaf, come riferita dall'autore per l'esempio 5.3 sulla bipiramide, non implica da sola coomologia non banale né contraddice la piattezza di una connessione teleparallela distinta. Occorre recuperare e confrontare il testo integrale dell'esempio e le sue definizioni.

## 8. Specifica dei test esatti

I test seguenti sono da implementare sulle matrici orientate; non sono dichiarati eseguiti da questo documento.

### Test A — complesso cellulare

Verificare con aritmetica intera:

\[
d_1d_0=0,\qquad d_2d_1=0
\]

dove \(d_2\) è il bordo delle 3-celle cubiche verso le facce, secondo la convenzione di grado adottata. Per \(B_7\), il secondo test volumetrico non si applica.

### Test B — piattezza

Per ogni faccia e per ogni tripla di trasporti:

\[
H_f=I.
\]

Con matrici razionali, il confronto deve essere esatto.

### Test C — torsione non nulla

Costruire il coframe concentrato su un arco e calcolare:

\[
T=D^W e.
\]

Verificare \(T\ne0\) e il supporto sulle facce incidenti.

### Test D — Bianchi discreta

Per ogni cubo \(c\), verificare:

\[
(D^W T)(c)=0.
\]

Nel caso banale è il prodotto intero \(d_2d_1e=0\).

### Test E — esattezza e coomologia

Verificare che il vettore torsione appartenga all'immagine di \(d_1\). Non dichiarare una classe non nulla se \(T=d_1e\) con \(e\) globale.

### Test F — sheaf/Bochner

Costruire indipendentemente \(L_{\mathcal F}\), il candidato \(\nabla^*\nabla\) e il termine geometrico. Misurare il residuo

\[
E=L_{\mathcal F}-\nabla^*\nabla-\mathcal R_{\mathcal F}
\]

solo dopo aver fissato le definizioni; non definire \(\mathcal R_{\mathcal F}\) come residuo e poi presentarlo come curvatura derivata.

## 9. Stato delle affermazioni

| Affermazione | Stato |
|---|---|
| \(R^W=0\) per trasporti identità | EXACT |
| \(T=de\ne0\) per il coframe concentrato su un arco | EXACT |
| Opposizione dei due contributi sulla superficie chiusa \(B_7\) | EXACT |
| \(D^WT^W=0\) per complesso e connessione piatti | EXACT |
| Torsione costruita globalmente esatta | EXACT |
| Realizzazione teleparallela su \(D_{\mathrm{IV}}^{(4)}\), dopo scelta di frame globale | COSTRUZIONE CONTINUA CONDIZIONALE |
| Identificazione canonica con la connessione simmetrica di Cartan | OPEN |
| Pullback 8-dimensionale da \(B_7\) senza fibrato normale | NON VALIDO |
| Identità Bochner/sheaf con termine geometrico esplicitato | OPEN |
| Confronto con l'esempio 5.3 originale | OPEN |
| Derivazione dalle cerniere Jessen–Jitterbug | OPEN |
| Test Lean/CI e PR verificati | NON ESEGUITI IN QUESTO PASSAGGIO |

## 10. Sequenza di lavoro

1. Generare le matrici di incidenza orientate di \(B_7\) e del cubo completo di dimensione 6.
2. Inserire il coframe razionale concentrato su un arco e produrre certificati esatti per piattezza, torsione e Bianchi.
3. Ripetere il test sulle 240 facce e 160 cubi di Q6.
4. Definire le leggi di gauge discrete e la trasformazione di \(e\), \(U\) e \(T\).
5. Costruire separatamente la connessione teleparallela e la connessione canonica di \(D_{\mathrm{IV}}\), specificando frame e contorsione.
6. Recuperare l'esempio 5.3 integrale e confrontare il suo operatore sheaf con il modello teleparallelo.
7. Solo dopo questi passaggi, formalizzare in Lean e aprire una PR con i certificati e i limiti espliciti.

## Riferimenti di progetto

- Q6: 2-scheletro del 6-cubo, con 64 vertici, 192 spigoli, 240 quadrati; il cubo completo ha 160 celle tridimensionali.
- Nota tecnica Pellis, sezione “Cartan geometry and the missing bridge”: richiede incidenza orientata, coframe, trasporto, olonomia, torsione, leggi di gauge e azione indipendente.
- Esempio 5.3 Bochner–Weitzenböck sulla bipiramide eptagonale: contenuto e formule da verificare sul testo originale prima di citarlo come risultato riprodotto.

