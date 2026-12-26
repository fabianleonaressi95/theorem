# Archivio matematico del 25 dicembre 2026
## Spirali, radici, potenze, vettori, Tree Grid–Kristall e geometria di Q6

**Repository:** \`fabianleonaressi95/theorem\`  
**Branch:** \`research/krystal-spiral-12-tree-grid-axiomatization\`  
**PR:** [#1967](https://github.com/fabianleonaressi95/theorem/pull/1967)  
**Stato:** dossier di ricerca e formalizzazione matematica. Questo documento raccoglie i filoni discussi il 25 dicembre 2026 e distingue identità dimostrate, modelli definiti, congetture e dati ancora da ricostruire. Non dichiara verifiche Lean/CI non eseguite.

---

## 0. Scopo e disciplina epistemica

L'idea generativa discussa oggi è partire da un'origine e studiare famiglie di costruzioni radiali, angolari, vettoriali e combinatorie. Da un'origine si possono costruire infinite famiglie di spirali; ogni famiglia dipende però da una legge di crescita, da una legge angolare e dal tipo di oggetto (reale, vettoriale o complesso). La condivisione dell'origine non implica da sola equivalenza geometrica o un teorema universale.

Il programma viene organizzato in cinque livelli:

1. **Origine e generazione:** punto iniziale e regole ricorsive.
2. **Radici e potenze:** struttura algebrica degli esponenti.
3. **Vettori e operatori:** lunghezza, direzione, rotazione e scala.
4. **Tree Grid–Kristall:** organizzazione combinatoria e geometrica delle famiglie.
5. **Q6:** confronto con il cubo binario a sei coordinate e con le sue celle.

Etichette usate:
- **PROVED / EXACT:** conseguenza dimostrata dalle definizioni e dalle ipotesi dichiarate.
- **MODEL:** costruzione matematica coerente, senza pretesa di unicità.
- **SOURCE_REPORTED:** informazione attribuita a diagrammi o testi esterni, da trascrivere e verificare.
- **CONJECTURE / PROGRAM:** collegamento da dimostrare.
- **OPEN:** dato o prova mancante.

## 1. Origine e famiglia delle spirali

Una successione di punti nel piano può essere rappresentata in coordinate polari:
\[
z_n=r_n e^{i\theta_n},\qquad r_n>0.
\]
La costruzione è determinata da due leggi distinte:
\[
r_{n+1}=F_n(r_n),\qquad \theta_{n+1}=\theta_n+\delta_n.
\]
La stessa origine può quindi generare infinite famiglie cambiando \(F_n\), \(\delta_n\), i parametri e le condizioni iniziali.

Una famiglia continua è:
\[
\gamma(t)=r(t)e^{i\theta(t)}.
\]
È una spirale logaritmica quando, in particolare,
\[
r(t)=r_0e^{ct},\qquad \theta(t)=\theta_0+\omega t
\]
con \(\omega\ne0\). Se \(\omega=0\), la curva è un raggio e non una spirale.

**Precisazione:** non esiste una sola spirale privilegiata. La spirale aurea è una scelta particolare di rapporto e di parametrizzazione; non esaurisce le famiglie possibili.

## 2. Spirale di Teodoro: costruzione vettoriale esatta

Sia \(V=\mathbb R^2\), con prodotto scalare euclideo, norma \(\|\cdot\|\) e operatore
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Allora:
\[
\langle v,Jv\rangle=0,\qquad \|Jv\|=\|v\|.
\]

Siano \(v_1\ne0\) e \(a_n>0\). Definiamo:
\[
\boxed{v_{n+1}=v_n+\frac{a_n}{\|v_n\|}Jv_n.}
\]
Il secondo addendo è ortogonale a \(v_n\) e ha norma \(a_n\). Per Pitagora:
\[
\boxed{\|v_{n+1}\|^2=\|v_n\|^2+a_n^2.}
\]
Iterando:
\[
\boxed{\|v_n\|^2=\|v_1\|^2+\sum_{k=1}^{n-1}a_k^2.}
\]

Nel caso classico \(v_1=(1,0)\), \(a_k=1\):
\[
\|v_n\|^2=n,\qquad \boxed{\|v_n\|=\sqrt n.}
\]
Si ottiene la successione \(1,\sqrt2,\sqrt3,\sqrt4,\ldots\).

L'incremento angolare è:
\[
\boxed{\theta_{n+1}-\theta_n=\arctan\left(\frac{a_n}{\|v_n\|}\right)}
\]
per l'orientazione positiva scelta da \(J\). Nel caso classico:
\[
\Delta\theta_n=\arctan(1/\sqrt n).
\]
Poiché \(\arctan(1/\sqrt n)\sim1/\sqrt n\), la somma degli incrementi angolari diverge: la costruzione continua ad avvolgersi mentre il raggio cresce.

**PROVED:** ricorrenza pitagorica, formula generale della norma e caso \(r_n=\sqrt n\).  
**MODEL:** la rappresentazione vettoriale ricorsiva sopra.  
**Nota:** la spirale di Teodoro non è una spirale logaritmica a rapporto radiale costante; la sua crescita radiale e i suoi incrementi angolari seguono leggi differenti.

## 3. Generalizzazione ortogonale e famiglie radicali

Per cateti positivi arbitrari \(a_n\):
\[
r_{n+1}^2=r_n^2+a_n^2,\qquad
r_n^2=r_1^2+\sum_{k=1}^{n-1}a_k^2.
\]
Esempi:
- \(a_k=1\): \(r_n=\sqrt n\), con \(r_1=1\).
- \(a_k=k\): \(r_n^2=r_1^2+\sum_{k=1}^{n-1}k^2\).
- \(a_k=q\): \(r_n=q\sqrt n\), se \(r_1=q\).

La costruzione ortogonale genera direttamente somme di quadrati. Per radici cubiche o di ordine superiore occorrono ulteriori costruzioni (similitudini, proporzioni, medie geometriche o altre operazioni): non si ottengono automaticamente dalla sola ricorrenza pitagorica.

## 4. Reticolo algebrico di potenze e radici

Fissato \(a>0\), \(a\ne1\), definiamo:
\[
\Phi_a:\mathbb Q\to\mathbb R_{>0},\qquad \Phi_a(q)=a^q.
\]
La funzione è iniettiva e:
\[
\Phi_a(p+q)=\Phi_a(p)\Phi_a(q),
\]
\[
\Phi_a(pq)=\Phi_a(p)^q.
\]
In particolare:
\[
a^{m/n}=\sqrt[n]{a^m}\quad(n>0).
\]
Potenze intere, potenze negative e radici di ordine arbitrario appartengono dunque alla stessa struttura indicizzata dagli esponenti razionali. Frazioni equivalenti rappresentano lo stesso elemento, ad esempio \(a^{2/4}=a^{1/2}\).

Esempio per \(a=2\):
\[
2^2=4,\quad 2^1=2,\quad 2^{1/2}=\sqrt2,\quad
2^{1/3}=\sqrt[3]2,\quad 2^{-1}=1/2.
\]

**PROVED:** le identità esponenziali e l'iniettività per \(a>0,\ a\ne1\).  
**Precisazione:** per \(a=1\) la mappa non è iniettiva.

## 5. Spirali delle potenze e trasformazioni di similitudine

Per \(a>0\) e angolo \(\alpha\), poniamo:
\[
z_n=a^n e^{in\alpha}.
\]
La versione continua:
\[
\gamma(t)=a^t e^{it\alpha}
\]
è una spirale logaritmica se \(\alpha\ne0\). Il rapporto radiale fra due campioni successivi è \(a\), mentre l'incremento angolare è \(\alpha\).

La matrice di rotazione è:
\[
R(\alpha)=\begin{pmatrix}\cos\alpha&-\sin\alpha\\
\sin\alpha&\cos\alpha\end{pmatrix}.
\]
Definiamo:
\[
T(a,\alpha)=aR(\alpha).
\]
Allora:
\[
T(a,\alpha)^n=a^nR(n\alpha).
\]
Una radice \(n\)-esima esplicita è:
\[
S_n=a^{1/n}R(\alpha/n),\qquad S_n^n=T(a,\alpha).
\]
Più in generale, le \(n\)-esime radici appartenenti a questa famiglia sono:
\[
\boxed{S_{n,k}=a^{1/n}R\left(\frac{\alpha+2\pi k}{n}\right),\quad
k=0,\ldots,n-1.}
\]
La scelta del ramo angolare è parte dei dati. Non tutte le matrici reali ammettono una radice reale e le radici matriciali possono non essere uniche: il risultato precedente riguarda specificamente gli operatori positivi di similitudine nel piano.

## 6. Radici complesse e ramificazione angolare

Per \(z=\rho e^{i\theta}\ne0\), le radici \(n\)-esime sono:
\[
w_k=\rho^{1/n}e^{i(\theta+2\pi k)/n},\qquad k=0,\ldots,n-1.
\]
Hanno uguale modulo e argomenti equispaziati. Le radici dell'unità forniscono quindi simmetrie cicliche e vertici di poligoni regolari.

Questo è il ponte rigoroso fra:
- radice come cambiamento di scala;
- ramo complesso come scelta di direzione;
- radici dell'unità come simmetria ciclica.

## 7. Tree Grid e Kristall: divisione dei ruoli

La proposta teorica distingue:
- **Tree Grid:** struttura combinatoria di ramificazioni, livelli, relazioni e incidenze.
- **Kristall:** struttura geometrica di raggi, rotazioni, dilatazioni, orientazioni e simmetrie.
- **Origine:** punto comune di riferimento e dato iniziale delle costruzioni.

Il collegamento deve essere espresso da mappe e operatori, non da una semplice somiglianza visiva. Una possibile struttura di studio è una mappa dai nodi del grafo Tree Grid a vettori, insieme a un'azione di operatori geometrici che preservi le relazioni di incidenza.

### 7.1 Dossier già presente sulla Krystal Spiral e 12 Tree Grid

Il PR #1967 contiene già un primo modello con:
- dodici centri e un punto centrale distinto;
- involuzione di coppie opposte \(\sigma(i)=13-i\);
- similitudini \(K_\pm=\sqrt2R_{\pm\pi/4}\);
- \(K_\pm^2=2R_{\pm\pi/2}\) e \(K_\pm^8=16I\);
- spirale logaritmica continua corrispondente;
- sequenza \(0,1,1,2,4,8,16,\ldots\);
- separazione esplicita dalla legge di Fibonacci;
- Lotus Breathing trattato come dato di fase ancora da specificare.

Restano aperti la lista canonica degli archi del Tree Grid, le coordinate esatte dei dodici centri e le funzioni di fase dettagliate del Lotus Breathing. Non si assume una mappa canonica verso Q6.

### 7.2 Lotus of Life / Lotus Breathing

Il tema del Lotus of Life è stato indicato come materiale da ricercare e confrontare con Tree Grid e Kristall. Nel modello matematico si può introdurre una famiglia periodica di configurazioni \(x_i(s)=A(s)x_i\), con centro fisso e vincoli di simmetria. Le curve dei petali, le fasi e le ampiezze devono però essere trascritte da una fonte/figura determinata prima di dichiarare un modello canonico.

**OPEN:** identificazione completa delle varianti iconografiche, scelta della figura primaria, coordinate, archi e legge di fase. Non dedurre una struttura combinatoria da una sola immagine non specificata.

## 8. Vettori: algebra generativa e operatori

In \(\mathbb R^2\), con \(J\) rotazione di 90 gradi:
\[
\langle v,Jv\rangle=0,\qquad \|Jv\|=\|v\|.
\]
La ricorrenza di Teodoro è:
\[
v_{n+1}=v_n+\frac{a_n}{\|v_n\|}Jv_n.
\]
Le potenze e le rotazioni sono invece descritte da:
\[
T(a,\alpha)=aR(\alpha).
\]
Sono operazioni differenti:
- somma vettoriale: costruisce un nuovo vettore;
- moltiplicazione scalare: cambia la scala;
- rotazione: cambia la direzione;
- composizione di operatori: applica trasformazioni successive;
- radice di operatore: cerca una trasformazione la cui potenza restituisca l'operatore iniziale.

Una futura teoria unificata deve mantenere distinti questi livelli e specificare le condizioni di compatibilità.

## 9. Q6 come modello combinatorio vettoriale

Sia:
\[
Q_6^{(0)}=\{0,1\}^6.
\]
A ogni vertice binario \(x=(x_1,\ldots,x_6)\) associamo:
\[
F(x)=\sum_{i=1}^{6}x_ie_i\in\mathbb R^6,
\]
dove \(e_1,\ldots,e_6\) è la base ortonormale standard.

Allora:
\[
\boxed{\|F(x)-F(y)\|^2=d_H(x,y)}
\]
e in particolare:
\[
\|F(x)\|^2=\sum_{i=1}^6x_i.
\]
Le 64 configurazioni si distribuiscono per peso di Hamming secondo:
\[
1,6,15,20,15,6,1.
\]
La diagonale principale del cubo unitario a sei dimensioni ha lunghezza:
\[
\sqrt{1+\cdots+1}=\sqrt6.
\]
Per confronto, la diagonale del cubo tridimensionale unitario è \(\sqrt3\).

**PROVED:** embedding dei 64 vertici in \(\mathbb R^6\), identità con la distanza di Hamming e lunghezza delle diagonali.  
**Precisazione:** la partizione per peso \(1+6+15+20+15+6+1\) è diversa dalla partizione orbitale \(1+7+7+49\) usata in altri modelli Q6. Non vanno identificate.

Il ponte Tree Grid/Kristall \(\to Q6\) richiede una mappa esplicita su vertici, archi e celle e verifiche di compatibilità con i bordi. Non è dimostrato dal solo embedding dei vertici.

## 10. Sfera, cerchi, vesica, piani secanti e ottanti

Nel confronto geometrico odierno sono stati sollevati questi punti:
- una sfera contiene infiniti piani secanti e sezioni circolari;
- una sfera contiene infiniti cerchi massimi (grandi cerchi), ottenuti intersecandola con piani passanti per il centro;
- coppie di cerchi possono essere studiate per intersezione e per costruzione di regioni a lente (vesica), ma occorre specificare se si parla di cerchi sulla superficie sferica o di circonferenze in un piano;
- tre piani coordinati mutuamente ortogonali dividono lo spazio in otto ottanti.

Per una sfera di raggio \(R\), un piano a distanza \(d\) dal centro è secante quando:
\[
|d|<R,
\]
e la circonferenza di sezione ha raggio:
\[
r=\sqrt{R^2-d^2}.
\]
I piani secanti sono una famiglia continua, parametrizzata dalla normale e dalla distanza firmata, con identificazione \((n,d)\sim(-n,-d)\).

**OPEN:** una nozione di probabilità sulle rette o sui piani non è definita finché non si specificano spazio campionario, misura/invarianza e vincoli di selezione. Dire che esistono infiniti oggetti non determina una probabilità. Analogamente, "ogni cerchio contiene infiniti cerchi" richiede una precisa relazione di contenimento e non fornisce da sola una misura uniforme.

La vesica piscis è una lente piana determinata dall'intersezione di due dischi congruenti con centri distinti; la sua relazione con sezioni di una sfera va formulata mediante una costruzione specifica, non identificando automaticamente la superficie sferica con una regione piana.

## 11. Eptagono e costruzioni

È stato ricordato che l'eptagono regolare non è costruibile esattamente con sola riga non graduata e compasso. Può essere costruito mediante strumenti più potenti, ad esempio una riga con due tacche (neusis), sotto le condizioni della specifica costruzione.

La distinzione tra costruibilità euclidea e costruibilità per neusis va mantenuta. Un'approssimazione grafica non è una costruzione esatta.

## 12. Geometria proiettiva, combinatoria e metrica

È stata proposta una linea di ricerca in cui le strutture combinatorie/proiettive (Pappo, Desargues, Fano, Singer) vengono studiate prima di scegliere una metrica euclidea. È un programma sensato se formulato come separazione dei dati:
1. insieme di punti e relazioni di incidenza;
2. coordinate o rappresentazioni;
3. embedding in uno spazio vettoriale;
4. scelta di prodotto scalare e metrica;
5. invarianti metrici e spettrali.

Non è ancora dimostrato che tali strutture giustifichino costanti specifiche come \(\pi\), \(\varphi\) o \(\sqrt3\), né che la metrica euclidea sia derivabile univocamente da esse. Questa è una congettura/tesi fondazionale da precisare con teoremi e ipotesi.

## 13. Azione nord-sud sulle catene orientate: correzione di segno

Nel complesso della bipiramide eptagonale, è stata fissata la convenzione:
\[
D_k=[S,V_{k+1},V_k].
\]
Con tale orientazione il bordo corretto è:
\[
\boxed{\partial_2D_k=-e_k-s_k+s_{k+1}.}
\]
È l'opposto della formula precedentemente riportata. Con il segno corretto:
\[
\partial_1\partial_2D_k=0.
\]
I ranghi delle matrici di bordo e i numeri di Betti non cambiano per la correzione globale del segno delle facce, ma la matrice esplicita dell'azione nord-sud sulle catene orientate deve rispettare la convenzione fissata.

**PROVED nel modello combinatorio una volta fissate le basi e l'orientazione:** la verifica \(\partial_1\partial_2=0\) va eseguita sulle matrici esplicite.  
**OPEN:** derivare e verificare la matrice completa dello scambio nord-sud su vertici, spigoli e facce, distinguendo l'azione geometrica dalla trasformazione dei segni indotta dalle orientazioni.

## 14. Piano di formalizzazione e test

Ordine consigliato per la formalizzazione Lean, in file autonomi senza import locali e senza \`sorry\`:

1. **Teodoro:** definire \(J\), la ricorrenza vettoriale e dimostrare ortogonalità, norma dell'incremento e ricorrenza dei quadrati.
2. **Radici/potenze:** formalizzare le identità di \(a^q\) e le proprietà della mappa \(\Phi_a\), separando i casi \(a=1\) e \(a\ne1\).
3. **Operatori di similitudine:** definire rotazioni/dilatazioni e dimostrare le radici esplicite \(S_{n,k}\).
4. **Q6:** definire i 64 vettori, dimostrare iniettività e identità con la distanza di Hamming.
5. **Tree Grid/Kristall:** aggiungere soltanto dopo la trascrizione verificata delle coordinate e delle incidenze canoniche.
6. **Bipiramide:** costruire le matrici di bordo con la convenzione \(D_k=[S,V_{k+1},V_k]\), poi la matrice dello scambio nord-sud e le verifiche di catena.
7. **Sfera/vesica/probabilità:** definire lo spazio campionario e la misura prima di formulare risultati probabilistici.

Ogni file va compilato e testato prima di etichettare il risultato come verificato. Le etichette documentali restano: **PROVED**, **EXACT_MODEL**, **NUMERIC**, **CONDITIONAL**, **OPEN**.

## 15. Stato complessivo al 25 dicembre 2026

### Identità e risultati esatti ricavati dalle definizioni
- Ricorrenza pitagorica vettoriale della spirale di Teodoro.
- Raggi \(\sqrt n\) nel caso dei cateti unitari.
- Legge degli incrementi angolari di Teodoro.
- Struttura algebrica \(a^\mathbb Q\) di potenze e radici per \(a>0,\ a\ne1\).
- Radici esplicite degli operatori \(aR(\alpha)\).
- Identità vettoriale Q6: distanza euclidea al quadrato uguale alla distanza di Hamming.
- Diagonali unitarie \(\sqrt3\) in dimensione 3 e \(\sqrt6\) in dimensione 6.
- Formula del raggio della sezione circolare di una sfera.

### Modelli definiti, non teoremi universali
- Famiglie di spirali con origine comune.
- Spirali delle potenze \(a^t e^{it\alpha}\).
- Reticolo Tree Grid–Kristall delle radici, potenze e direzioni.
- Operatori vettoriali radicali e loro composizione.

### Questioni aperte
- Universalità del principio generativo spiraliforme.
- Modello canonico e coordinate complete del Lotus of Life / Lotus Breathing.
- Incidenza canonica del 12 Tree Grid.
- Intertwiner o azione canonica del sistema Tree Grid/Kristall su Q6.
- Compatibilità degli operatori con i bordi cellulari di Q6.
- Misura probabilistica naturale per rette/piani secanti.
- Costruzione rigorosa della vesica in relazione alla sfera.
- Matrice completa dello scambio nord-sud sulle catene orientate.
- Derivazione proiettiva/spettrale di costanti metriche specifiche.

---

## Appendice A. Formule centrali in una pagina

\[
\boxed{v_{n+1}=v_n+\frac{a_n}{\|v_n\|}Jv_n}
\qquad
\boxed{r_n^2=r_1^2+\sum_{k<n}a_k^2}
\]

\[
\boxed{r_n=\sqrt n\quad\text{(Teodoro, cateti unitari)}}
\qquad
\boxed{\Delta\theta_n=\arctan(a_n/r_n)}
\]

\[
\boxed{\Phi_a(q)=a^q,\quad
\Phi_a(p+q)=\Phi_a(p)\Phi_a(q)}
\]

\[
\boxed{T(a,\alpha)=aR(\alpha),\quad
S_{n,k}=a^{1/n}R((\alpha+2\pi k)/n)}
\]

\[
\boxed{F(x)=\sum_{i=1}^6x_ie_i,\quad
\|F(x)-F(y)\|^2=d_H(x,y)}
\]

\[
\boxed{\partial_2D_k=-e_k-s_k+s_{k+1}}
\]

Queste formule costituiscono l'indice matematico del lavoro raccolto in questo archivio.
