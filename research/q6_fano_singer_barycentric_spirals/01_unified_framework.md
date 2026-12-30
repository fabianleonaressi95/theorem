# Q6–Fano–Singer–baricentri: Tree Grid, Kristall e famiglie di spirali

**Data:** 25 dicembre 2026  
**Repository:** `fabianleonaressi95/theorem`  
**Stato epistemico:** nota di ricerca; identità combinatorie e formule dichiarate esatte sotto le ipotesi indicate; identificazione Tree Grid–Kristall OPEN.  
**Nessuna nuova verifica Lean o CI è dichiarata in questa nota.**

## 1. Obiettivo e principio metodologico

La proposta è organizzare una famiglia di costruzioni geometriche (triangoli isosceli, baricentri, vettori, spirali) mediante una struttura combinatoria comune. Il piano di Fano fornisce il livello proiettivo locale; Q6 fornisce uno spazio combinatorio più ampio di 64 stati. Le realizzazioni geometriche sono dati ulteriori e non conseguono automaticamente dalla sola incidenza.

La distinzione fondamentale è:

1. **livello combinatorio:** punti, rette, incidenze, quozienti, azioni di gruppi;
2. **livello geometrico:** coordinate, lunghezze, angoli, baricentri e deformazioni;
3. **livello dinamico/spettrale:** successioni vettoriali, operatori, invarianti e spirali.

Il piano di Fano è definito su \(\mathbb F_2\). Non ammette una rappresentazione nel piano proiettivo reale che preservi tutte le sue incidenze. Perciò si parla di realizzazioni geometriche associate, diagrammi, proiezioni o strutture derivate, non di deformazioni euclidee che conservino integralmente il piano di Fano.

## 2. Il piano di Fano in coordinate

I sette punti sono i vettori non nulli di \(\mathbb F_2^3\), ordinati come
\[
p_0=(1,0,0),\ p_1=(0,1,0),\ p_2=(0,0,1),\
p_3=(1,1,0),\ p_4=(0,1,1),\ p_5=(1,1,1),\ p_6=(1,0,1).
\]
Le sette rette sono i nuclei delle forme lineari non nulle \(q_j\cdot p=0\), con \(q_j\) nello stesso ordinamento.

La matrice d'incidenza è
\[
M_{ij}=1 \iff p_i\cdot q_j=0\pmod 2,
\]
e, con l'ordinamento sopra, vale
\[
M=\begin{pmatrix}
0&1&1&0&1&0&0\\
1&0&1&0&0&0&1\\
1&1&0&1&0&0&0\\
0&0&1&1&0&1&0\\
1&0&0&0&1&1&0\\
0&0&0&1&1&0&1\\
0&1&0&0&0&1&1
\end{pmatrix}.
\]
Ogni riga e colonna contiene tre 1. Le colonne corrispondono alle rette
\[
\begin{aligned}
L_0&=\{1,2,4\},&L_1&=\{0,2,6\},&L_2&=\{0,1,3\},\\
L_3&=\{2,3,5\},&L_4&=\{0,4,5\},&L_5&=\{3,4,6\},\
L_6&=\{1,5,6\}.
\end{aligned}
\]
Gli indici sono 0-based. Per due punti distinti \(u,v\), il terzo punto della loro retta è \(u+v\) in \(\mathbb F_2^3\).

Come controllo aggiuntivo, per la matrice d'incidenza punto-retta \(M\), vale l'identità intera
\[
MM^T=2I_7+J_7,
\]
con autovalori 9 (molteplicità 1) e 2 (molteplicità 6). È un operatore Gram d'incidenza, non il Laplaciano del cubo Q3.

## 3. Ciclo di Singer

Una trasformazione lineare di ordine 7 è
\[
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
\qquad A^7=I,\quad A^k\ne I\ (1\le k<7).
\]
Essa agisce transitivamente sui sette vettori non nulli. Fissato un punto iniziale \(q_0\), l'ordine ciclico è \(q_j=A^j q_0\).

Questa è un'azione combinatoria lineare. Non è automaticamente una rotazione euclidea di angolo \(2\pi/7\). Una rotazione geometrica può essere scelta come parte di una realizzazione, ma deve essere dichiarata come dato aggiuntivo.

## 4. Il quoziente canonico Q6 → Q3 → Fano

Si identifica
\[
Q6=\mathbb F_2^3\times\mathbb F_2^3
\]
e si definisce
\[
\Delta(x,y)=x+y.
\]
La mappa è lineare e suriettiva, con
\[
\ker\Delta=\{(x,x):x\in\mathbb F_2^3\},\qquad
|\ker\Delta|=8.
\]
Pertanto
\[
Q6/\ker\Delta\cong\mathbb F_2^3,
\]
con otto fibre di cardinalità 8: la fibra nulla e le sette fibre associate ai punti non nulli di Fano.

La partizione dei 64 stati si raffina come
\[
64=1+7+7+49=(1+7)+(7+7+42).
\]
Nella decomposizione a destra:
- 1 è lo stato diagonale nullo;
- 7 sono gli altri stati diagonali, tutti nella fibra zero;
- i due assi non nulli contribuiscono 7+7 stati, ciascuno in una fibra non nulla distinta;
- i 42 stati misti non diagonali completano le sette fibre non nulle.

Per una retta di Fano \(L=\{u,v,u+v\}\), il suo sollevamento è
\[
\widetilde L=\Delta^{-1}(u)\cup\Delta^{-1}(v)\cup\Delta^{-1}(u+v).
\]
È un insieme di 24 stati. I sette sollevamenti non sono disgiunti: si intersecano nelle fibre condivise.

### Equivarianza di Singer

La trasformazione si solleva a
\[
\widetilde A(x,y)=(Ax,Ay).
\]
Allora
\[
\Delta(\widetilde A(x,y))=A\Delta(x,y).
\]
Il diagramma Q6→F2^3 è quindi equivarante. Anche lo scambio dei fattori
\[
\tau(x,y)=(y,x)
\]
preserva la proiezione: \(\Delta\circ\tau=\Delta\).

Queste sono identità esatte, non analogie geometriche.

## 5. Realizzazione baricentrica parametrica

Sia \(O=0\). Per ogni indice \(j\), scegliamo parametri
\[
r_j(\lambda)>0,\quad 0<\theta_j(\lambda)<\pi,\quad
\phi_j(\lambda)\in\mathbb R.
\]
Definiamo due vertici di un triangolo isoscele:
\[
a_j=r_j
\begin{pmatrix}\cos(\phi_j-\theta_j/2)\\\sin(\phi_j-\theta_j/2)\end{pmatrix},
\quad
b_j=r_j
\begin{pmatrix}\cos(\phi_j+\theta_j/2)\\\sin(\phi_j+\theta_j/2)\end{pmatrix}.
\]
Il terzo vertice è O e \(|a_j|=|b_j|=r_j\). Il baricentro è
\[
g_j(\lambda)=\frac{a_j+b_j}{3}
=\frac{2r_j(\lambda)}3\cos\frac{\theta_j(\lambda)}2
\begin{pmatrix}\cos\phi_j(\lambda)\\\sin\phi_j(\lambda)\end{pmatrix}.
\]
La matrice geometrica \(G(\lambda)\in\mathbb R^{2\times7}\) ha come colonne i sette vettori \(g_j(\lambda)\). La matrice d'incidenza M resta invariata mentre G varia.

Per un triangolo arbitrario \((O,A,B)\), la formula vettoriale generale è
\[
\overrightarrow{OG}=\frac{\overrightarrow{OA}+\overrightarrow{OB}}3.
\]
Per il triangolo standard di Teodoro indicizzato in modo che \(|OP_n|^2=n\), \(|P_nP_{n+1}|=1\) e \(OP_n\perp P_nP_{n+1}\), si ha
\[
G_n=(P_n+P_{n+1})/3,\qquad |OG_n|=\sqrt{4n+1}/3.
\]
Questa formula vale sotto le ipotesi e la convenzione di indicizzazione indicate; non è una formula universale per qualunque spirale.

## 6. Dal ciclo a famiglie infinite di spirali

Scrivendo \(n=7k+j\), con \(0\le j<7\), si può definire una famiglia a blocchi:
\[
g_{7k+j}=\rho^k R(k\omega)g_j(\lambda),\qquad \rho>1,
\]
dove
\[
R(\alpha)=\begin{pmatrix}\cos\alpha&-\sin\alpha\\
\sin\alpha&\cos\alpha\end{pmatrix}.
\]
Questa è una definizione di famiglia di spirali a sette semi; non dimostra che la spirale così definita coincida con la spirale di Kristall o con Tree Grid.

Per confrontare realizzazioni sono utili:
\[
D_{ij}(\lambda)=\|g_i(\lambda)-g_j(\lambda)\|^2,
\qquad
t_j=g_{j+1}-g_j.
\]
Il ciclo chiuso sui sette semi soddisfa \(\sum_{j=0}^6(g_{j+1}-g_j)=0\), con \(g_7=g_0\). Per la spirale infinita a blocchi non si deve confondere questa chiusura del ciclo interno con la chiusura della traiettoria complessiva.

La mappa baricentrica sui 64 stati
\[
\widetilde\beta_\lambda(x,y)=\beta_\lambda(x+y)
\]
è costante sulle fibre di \(\Delta\) ed è compatibile con lo scambio dei fattori. L'equivarianza rispetto a Singer non è automatica: richiede che la realizzazione \(\beta_\lambda\) sia a sua volta equivarante. Qui \(\beta_\lambda\) è una scelta geometrica non canonica.

## 7. Collegamento con bipiramide eptagonale

Un risultato già formalizzato nel filone T378 riguarda la bipiramide eptagonale regolare:
- sette vertici equatoriali di raggio R;
- apici a quota \(\pm h\);
- 14 facce triangolari congruenti;
- 14 baricentri facciali.

La covarianza globale a inclinazione zero è
\[
\operatorname{diag}\left(
\frac{2R^2\cos^2(\pi/7)}9,
\frac{2R^2\cos^2(\pi/7)}9,
\frac{h^2}9
\right).
\]
Le sette covarianze degli star equatoriali, in frame radiale/tangenziale/verticale, sono
\[
\operatorname{diag}\left(0,\frac{R^2\sin^2(2\pi/7)}9,\frac{h^2}9\right),
\]
e quelle dei due star apicali sono
\[
\operatorname{diag}\left(
\frac{2R^2\cos^2(\pi/7)}9,
\frac{2R^2\cos^2(\pi/7)}9,0
\right).
\]
Il ripiegamento nord-sud porta i 14 baricentri a sette punti equatoriali e rimuove esattamente la varianza verticale \(h^2/9\); il ripiegamento è equivarante rispetto al ciclo di Singer.

Limiti espliciti: il ciclo a 7 non viene identificato con l'incidenza di Fano; il prisma bipiramidale non viene identificato con il grafo di Heawood; non si afferma una torsione non nulla né un teorema Hodge Q6.

## 8. Ponte cellulare Q6 → Q3 e cautela Hodge

La mappa \(\Delta\) induce un trasferimento sui 2-scheletri cubici:
- Q6: 64 vertici, 192 spigoli, 240 quadrati;
- Q3: 8 vertici, 12 spigoli, 6 quadrati;
- 48 quadrati Q6 collassano;
- 192 quadrati si trasferiscono alle sei facce Q3, con 32 sollevamenti per faccia;
- ogni spigolo Q3 ha 16 sollevamenti e ogni vertice Q3 ne ha 8.

Il pushforward cellulare commuta con il bordo cella per cella. L'inclusione coordinata \((x,0)\) è una sezione a livello di catene e induce suriettività in omologia, in particolare su H2.

Con i prodotti scalari cubici standard il trasferimento non intreccia i Laplaciani Hodge: i commutatori sono non nulli. È stata invece costruita una metrica adattata alla decomposizione sezione/quoziente, per la quale si ottiene un intertwining Hodge esatto. La metrica adattata è non diagonale nella base standard. Non inferire da una chain map un intertwining Hodge senza verificare l'aggiunto e il prodotto scalare.

## 9. Risultati negativi e positivi da non confondere

Il lavoro Fano–Singer/bipiramide ha stabilito:
- il grafo di adiacenza dei flag Fano e il grafo naturale delle adiacenze degli spigoli della bipiramide non sono isomorfi (momenti spettrali del quarto ordine 588 e 644);
- il grafo di Heawood e il duale di adiacenza delle facce della bipiramide (prisma 7) non sono isomorfi (girth 6 contro 4; tracce del quarto ordine 210 contro 266);
- per la specifica corrispondenza \(\Phi\) considerata non esiste un'estensione equivarante che preservi incidenza;
- le mappe di incidenza lineari hanno ranghi 13 e 14, quindi non esiste un'equivalenza lineare bilatera invertibile per quel confronto;
- esiste però una fattorizzazione intera non invertibile ed equivarante \(BV=R_F\);
- lo spazio affine razionale delle fattorizzazioni equivarianti ha dimensione 21;
- il minimo supporto intero globale dimostrato è 13 coefficienti ciclici, cioè 91 entrate non nulle della matrice 21×21.

Questi risultati sono compatibili: escludono identificazioni invertibili specifiche ma consentono fattorizzazioni e trasferimenti non invertibili. Non provano ancora un'identificazione geometrica Tree Grid–Kristall.

## 10. Teorema candidato e programma

**Teorema (sollevamento Fano–Singer delle realizzazioni baricentriche di Q6).**  
Data una mappa \(\beta_\lambda:\mathbb F_2^3\to\mathbb R^2\), la composizione
\[
\widetilde\beta_\lambda=\beta_\lambda\circ\Delta
\]
è costante sulle fibre di Q6 e compatibile con lo scambio dei due fattori. Inoltre, se \(\beta_\lambda(Au)=S\beta_\lambda(u)\) per ogni \(u\), allora \(\widetilde\beta_\lambda\) è equivarante rispetto a \(\widetilde A\) e \(S\).

**Dimostrazione.** Se \(\Delta(z)=\Delta(z')\), allora le immagini mediante \(\beta_\lambda\) coincidono. Inoltre \(\Delta\circ\tau=\Delta\), quindi \(\widetilde\beta_\lambda\circ\tau=\widetilde\beta_\lambda\). Infine \(\Delta\circ\widetilde A=A\circ\Delta\); componendo a sinistra con \(\beta_\lambda\) e usando l'ipotesi \(\beta_\lambda\circ A=S\circ\beta_\lambda\), si ottiene \(\widetilde\beta_\lambda\circ\widetilde A=S\circ\widetilde\beta_\lambda\). QED.

**Criterio esplicito per la realizzazione isoscele.** Sia \(q_j=A^jq_0\), \(j=0,\ldots,6\), il ciclo di Singer e sia
\[
g_j=s_j(\cos\phi_j,\sin\phi_j),\qquad
s_j=\frac{2r_j}{3}\cos\frac{\theta_j}{2}.
\]
Per \(S=R(2\pi m/7)\), con \(m\in\{1,2,3\}\), la condizione \(g_{j+1}=Sg_j\) (indici modulo 7) equivale a
\[
s_j=s_0\quad\text{e}\quad
\phi_j=\phi_0+\frac{2\pi m j}{7}\pmod{2\pi}.
\]
Quindi la famiglia di triangoli isosceli può variare nei parametri \(r_j,\theta_j\) purché il prodotto \(r_j\cos(\theta_j/2)\) resti costante; la sola mappa baricentrica non distingue tali deformazioni con lo stesso baricentro. La condizione al punto zero è \(\beta_\lambda(0)=S\beta_\lambda(0)\); scegliendo \(\beta_\lambda(0)=0\) essa è soddisfatta.

La classificazione delle realizzazioni che producono Tree Grid o Kristall è OPEN.

### Programma di lavoro
1. Definire in modo indipendente e preciso gli oggetti Tree Grid e Kristall (vertici, archi, regole generative, coordinate e parametri).
2. Costruire le rispettive mappe \(\beta_{TG}\) e \(\beta_K\) e confrontare le matrici delle distanze, le simmetrie e gli operatori.
3. Stabilire se esiste un'equivalenza euclidea, affine, proiettiva, combinatoria o solo un'intertwining non invertibile; specificare sempre la categoria.
4. Studiare il sollevamento delle mappe alle fibre di Q6 e la compatibilità con bordi, Laplaciani e decomposizioni Hodge.
5. Formalizzare in Lean soltanto le identità finite e le formule esatte, senza `sorry`; eseguire test/CI prima di etichettare il risultato VERIFIED.

## 11. Riferimenti interni al repository

- PR #1907 — Fano, bipiramide, quoziente Q6 e audit Hodge: https://github.com/fabianleonaressi95/theorem/pull/1907
- PR #1925 — Fano–Singer, incidenza orientata, fattorizzazione equivarante e classificazione: https://github.com/fabianleonaressi95/theorem/pull/1925
- PR #1931 — T378, baricentri e covarianze della bipiramide eptagonale: https://github.com/fabianleonaressi95/theorem/pull/1931
- PR #1968 — nota sui vettori baricentrici radiali nella spirale di Teodoro: https://github.com/fabianleonaressi95/theorem/pull/1968


## 13. Classificazione esatta delle deformazioni a baricentri fissati

Per un triangolo isoscele con vertice comune O=0, vertici laterali
\[
a=r(\cos(\phi-\theta/2),\sin(\phi-\theta/2)),\quad
b=r(\cos(\phi+\theta/2),\sin(\phi+\theta/2)),
\]
il baricentro è
\[
g=s(\cos\phi,\sin\phi),\qquad
s=\frac{2r}{3}\cos(\theta/2).
\]
Assumiamo r>0 e 0<theta<pi, così s>0.

**Proposizione (fibra baricentrica isoscele).** Fissato un vettore non nullo g, tutti e soli i triangoli isosceli della forma precedente che hanno baricentro g sono parametrizzati da un unico parametro theta in (0,pi), mediante
\[
\phi=\arg(g),\qquad
r(\theta)=\frac{3|g|}{2\cos(\theta/2)}.
\]

**Dimostrazione.** L'espressione di g impone s=|g| e la direzione phi=arg(g). Risolvendo s=(2r/3)cos(theta/2) rispetto a r si ottiene la formula. Viceversa, sostituendo tale r nella formula del baricentro si recupera esattamente g. QED.

Per sette baricentri non nulli fissati, se non si impongono vincoli fra i triangoli, il prodotto delle sette fibre è parametrizzato da (0,pi)^7: vi sono sette gradi di libertà reali. Il limite theta→pi non è incluso e corrisponde a r→infinito a baricentro fissato.

### Caso Singer regolare

Se i baricentri soddisfano
\[
g_j=s(\cos(\phi_0+2\pi mj/7),\sin(\phi_0+2\pi mj/7)),
\quad j\in\mathbb Z/7,
\]
con s>0 e m in {1,2,3}, la matrice delle distanze è
\[
D_{ij}=|g_i-g_j|^2
=2s^2\left(1-\cos\frac{2\pi m(i-j)}7\right).
\]
Poiché m è coprimo con 7, i sette baricentri sono i vertici di un eptagono regolare, con l'ordine ciclico eventualmente permutato.

Ogni triangolo può tuttavia essere deformato indipendentemente:
\[
\theta_j\in(0,\pi),\qquad
r_j=\frac{3s}{2\cos(\theta_j/2)}.
\]
I baricentri e la matrice D restano invariati. Se invece si richiede che la rotazione S=R(2pi m/7) porti l'intero triangolo j nel triangolo j+1, allora la congruenza impone theta_j=theta_0 e r_j=r_0 per tutti j. Dunque:
- **simmetria dei soli baricentri:** sette parametri indipendenti;
- **simmetria rotazionale dell'intera famiglia di triangoli:** un solo profilo triangolare ripetuto, nessuna deformazione indipendente per indice.

La matrice D descrive la geometria metrica dei sette baricentri, ma non ricostruisce da sola l'incidenza di Fano. L'etichettatura Singer e la struttura delle rette Fano restano dati combinatori separati.

**Stato:** la classificazione della fibra baricentrica isoscele è PROVED sotto le ipotesi dichiarate. L'identificazione di una particolare famiglia Tree Grid o Kristall con questa famiglia resta OPEN.

## 12. Etichette epistemiche

- **PROVED / EXACT:** definizione e proprietà del quoziente \(\Delta\), fibre di cardinalità 8, equivarianza diagonale di Singer, compatibilità con lo scambio, identità baricentrica sotto le ipotesi date, formule e audit già citati nei PR precedenti.
- **NUMERIC / CERTIFICATE:** solo i risultati che i rispettivi audit documentano come calcoli esatti o regressioni numeriche; non generalizzare oltre il loro ambito.
- **CONDITIONAL:** costruzione della famiglia a blocchi \(g_{7k+j}\), subordinata alla scelta dei parametri geometrici.
- **OPEN:** equivalenza Tree Grid–Kristall, identificazione di tali oggetti con una particolare famiglia della classificazione isoscele, interpretazione geometrica canonica della mappa Q6→Fano e nuovi intertwining Hodge/teleparalleli.

**Nota di integrità:** questo documento consolida risultati e ipotesi di ricerca già discussi; non dichiara che i risultati preesistenti siano stati rieseguiti in questa sessione e non dichiara una nuova verifica Lean o GitHub Actions.
