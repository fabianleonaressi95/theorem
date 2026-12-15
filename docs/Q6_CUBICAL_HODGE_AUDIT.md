# Q6 — Audit del complesso cubicale e della teoria di Hodge finita

**Ambito:** il 3-scheletro del cubo a sei dimensioni.  
**Relazione con D0–D6:** approfondimento di D4.  
**Stato:** specifica matematica e protocollo riproducibile; l'esecuzione dello script deve essere verificata nel CI prima di etichettare l'output come certificato eseguito.

## 1. Oggetto e convenzioni

Si fissa
\[
Q_6^{(1)}=Q_3\square Q_3,
\]
il grafo ipercubico sui vertici \(V=\mathbb F_2^6\). Il complesso cubicale \(K=\operatorname{Skel}_3([0,1]^6)\) contiene tutte le celle cubicali di dimensione 0, 1, 2 e 3, ma non le celle di dimensione superiore.

Una cella orientata è indicata da \([a;I]\), dove \(I=(i_1<\cdots<i_k)\) è l'insieme delle coordinate libere e \(a_i=0\) per \(i\in I\). Le altre coordinate di \(a\) sono fissate a 0 o 1. L'orientamento segue l'ordine crescente delle coordinate libere.

Il bordo è
\[
\partial_k[a;I]=
\sum_{j=1}^{k}(-1)^{j-1}
\bigl([a+e_{i_j};I\setminus i_j]-[a;I\setminus i_j]\bigr).
\]
Le matrici \(\partial_k\) hanno righe indicizzate dalle \((k-1)\)-celle e colonne dalle \(k\)-celle. Questa convenzione evita di confondere il bordo con la sua trasposta, usata come cobordo.

## 2. Conteggio delle celle

Per scegliere una \(k\)-cella si scelgono le \(k\) coordinate libere e si assegnano le restanti \(6-k\) coordinate:
\[
f_k=\binom 6k 2^{6-k}.
\]
Pertanto
\[
(f_0,f_1,f_2,f_3)=(64,192,240,160).
\]

La caratteristica di Eulero del complesso cubicale troncato è
\[
\chi(K)=64-192+240-160=-48.
\]

Questo è il 3-scheletro del cubo a sei dimensioni. Non va confuso con il complesso cubicale completo, né con il complesso simpliciale completo sui 64 vertici.

## 3. Complesso di catene e ranghi

La successione è
\[
0\longrightarrow C_3\xrightarrow{\partial_3}C_2
\xrightarrow{\partial_2}C_1\xrightarrow{\partial_1}C_0
\longrightarrow0.
\]

Le dimensioni delle matrici sono:
\[
\partial_1:64\times192,\quad
\partial_2:192\times240,\quad
\partial_3:240\times160.
\]

La definizione orientata del bordo implica \(\partial_{k-1}\partial_k=0\). Lo script verifica entrambe le identità non banali mediante aritmetica intera esatta.

I ranghi previsti sono:
\[
\operatorname{rank}\partial_1=63,\quad
\operatorname{rank}\partial_2=129,\quad
\operatorname{rank}\partial_3=111.
\]

Giustificazione topologica: il cubo completo è contrattile; il suo 3-scheletro è 2-connesso, quindi \(H_0\cong\mathbb Z\), \(H_1=H_2=0\). Dalla caratteristica di Eulero segue \(b_3=49\). Inoltre \(H_3\) è un sottogruppo di \(C_3\), quindi è libero. I ranghi si ricavano dalle dimensioni delle catene e dai numeri di Betti:
\[
r_1=64-1=63,\qquad
r_2=192-r_1=129,\qquad
r_3=160-49=111.
\]
La verifica matriciale indipendente controlla l'implementazione e le convenzioni di orientamento.

Ne risultano i numeri di Betti:
\[
\boxed{(b_0,b_1,b_2,b_3)=(1,0,0,49).}
\]

## 4. Co-catene, prodotto interno e Laplaciano

Siano \(C^k=\operatorname{Hom}(C_k,\mathbb R)\) e
\[
d_k=\partial_{k+1}^{T}:C^k\to C^{k+1}.
\]
Con il prodotto interno euclideo standard sulle basi cellulari, l'aggiunto è \(d_k^*=d_k^T\). Il Laplaciano è
\[
\Delta_k=d_{k-1}d_{k-1}^*+d_k^*d_k
=\partial_k^T\partial_k+
\partial_{k+1}\partial_{k+1}^T,
\]
omettendo i termini fuori dall'intervallo \(0\leq k\leq3\). Per matrici di massa simmetriche definite positive \(M_k\), l'aggiunto diventa
\[
d_k^*=M_k^{-1}d_k^TM_{k+1};
\]
la scelta euclidea è dunque una scelta dichiarata, non una metrica fisica dedotta dal modello.

Per ogni \(u\in C^k\),
\[
\langle u,\Delta_ku\rangle
=\|d_{k-1}^*u\|^2+\|d_ku\|^2\geq0.
\]
Quindi \(\Delta_k\) è autoaggiunto e semidefinito positivo, e
\[
\ker\Delta_k=\ker d_k\cap\ker d_{k-1}^*.
\]
Il teorema di Hodge finito-dimensionale dà
\[
C^k=\operatorname{im}d_{k-1}\oplus
\ker\Delta_k\oplus\operatorname{im}d_k^*,
\qquad
\dim\ker\Delta_k=b_k.
\]

Le nullità armoniche previste sono \(1,0,0,49\). I ranghi previsti dei Laplaciani sono \(63,192,240,111\). Lo script costruisce ciascun Laplaciano come somma di matrici di Gram intere, controlla la simmetria e calcola il rango su \(\mathbb Q\) con eliminazione esatta. La positività segue dalla costruzione come somma di Gram, non da una soglia numerica sugli autovalori.

## 5. Controllo spettrale indipendente sul grado zero

Il Laplaciano combinatorio del grafo \(Q_6\) è
\[
L=6I-A.
\]
Per ogni sottoinsieme \(S\subseteq\{1,\ldots,6\}\), la caratteristica di Walsh
\[
\chi_S(x)=(-1)^{\sum_{i\in S}x_i}
\]
è un autovettore con autovalore \(2|S|\). Le molteplicità sono \(\binom 6j\), quindi
\[
\operatorname{Spec}(L)=
0^{(1)},2^{(6)},4^{(15)},6^{(20)},
8^{(15)},10^{(6)},12^{(1)}.
\]
Lo script verifica direttamente tutte le 64 identità agli autovettori e il conteggio delle molteplicità. Questa decomposizione spettrale sui vertici è distinta dalla partizione ANOVA \(1+7_L+7_R+49\).

## 6. Il doppio 49: mappa lineare e simmetrie

La partizione degli stati Q6 rispetto a \((0,0)\) distingue:
- un riferimento;
- 7 stati con primo fattore non nullo e secondo nullo;
- 7 stati con primo fattore nullo e secondo non nullo;
- 49 stati con entrambi i fattori non nulli.

Il sottospazio coordinato delle funzioni sui vertici supportate sui 49 stati misti ha dimensione 49 ed è contenuto in \(C^0\). Lo spazio armonico \(\mathcal H^3=\ker\Delta_3\) ha anch'esso dimensione 49. Con il prodotto interno euclideo e l'identificazione delle basi cellulari, \(\mathcal H^3\) coincide con \(\ker\partial_3\) scritto nelle coordinate delle 3-celle.

### 6.1 Isomorfismo lineare esatto, ma non canonico

Si ordinano lessicograficamente i 49 stati misti \((l,r)\), con \(l,r\in\{1,\ldots,7\}\), e le 160 celle tridimensionali. Si riduce esattamente \(\partial_3\) su \(\mathbb Q\) in forma ridotta per righe. Per ciascuna delle 49 colonne libere si pone la variabile libera uguale a 1 e le altre variabili libere uguali a 0. I 49 vettori risultanti formano una base esatta di \(\ker\partial_3\).

La mappa \(\mathcal T:V_{\mathrm{mixed}}\to\mathcal H^3\) manda il j-esimo vettore della base canonica dei 49 stati misti nel j-esimo vettore della base RREF. È lineare, iniettiva e suriettiva per costruzione; il programma verifica esattamente \(\partial_3\mathcal T(e_{l,r})=0\).

**Stato: EXACT_CERTIFICATE per l'esistenza di questo isomorfismo lineare esplicito.** Non è però una corrispondenza geometrica intrinseca: dipende dall'ordinamento delle celle e dalla scelta della forma RREF. L'uguaglianza di dimensione è stata elevata a una mappa concreta, ma non a una legge naturale.

### 6.2 Ostruzione di equivarianza sotto \(S_3\times S_3\)

Si considera il sottogruppo \(S_3\times S_3\) che permuta separatamente le tre coordinate del primo e del secondo fattore. Sullo spazio dei 49 stati misti agisce per permutazione delle coppie di vettori non nulli. Sul complesso cubicale agisce per permutazione delle sei coordinate, con il segno indotto dall'orientamento delle celle.

Per l'elemento che è identità sul primo fattore e trasposizione di due coordinate sul secondo:
- la traccia sulla rappresentazione dei 49 stati misti è \(7\cdot3=21\), perché la trasposizione fissa 3 vettori non nulli di \(\mathbb F_2^3\);
- le tracce sulle catene cubicali \(C_0,C_1,C_2,C_3\) sono rispettivamente \(32,64,32,-16\);
- per l'identità di Eulero–Poincaré delle tracce, usando \(H_0\cong\mathbb Q\) banale e \(H_1=H_2=0\),
  \[
  \operatorname{tr}(g\mid H_3)=1-32+64-32-16=-15.
  \]

Le tracce \(21\) e \(-15\) sono diverse. **Non esiste quindi un isomorfismo \(S_3\times S_3\)-equivariante** fra la rappresentazione sui 49 stati misti e \(H_3\), per questa azione naturale di permutazione delle coordinate. Il controllo esamina tutti i 36 elementi del gruppo e rileva 15 caratteri discordanti. Il sottogruppo diagonale (C_3), invece, ammette l'intertwiner esatto descritto nella sezione 6.3.

Questo NO-GO è circoscritto: non esclude un isomorfismo lineare non equivarante, né decide equivarianza rispetto ad altri gruppi o azioni. In particolare non testa \(GL(3,2)\times GL(3,2)\), che non agisce automaticamente per automorfismi cubicali sul 6-cubo.

### 6.3 Struttura compatibile: rotazione ciclica diagonale \(C_3\)

La simmetria comune che sopravvive al NO-GO precedente è il sottogruppo ciclico diagonale \(C_3\): si applica la stessa rotazione \(0\mapsto1\mapsto2\mapsto0\) alle coordinate del primo fattore e alle coordinate del secondo fattore. Sul cubo a sei coordinate essa agisce come \((0\,1\,2)(3\,4\,5)\); sui 49 stati misti agisce simultaneamente sui due vettori binari non nulli.

Per l'identità e i due elementi non banali, i caratteri delle due rappresentazioni coincidono:
\[
\chi_{V_{\rm mixed}}=(49,1,1)=\chi_{\mathcal H^3}.
\]
Poiché \(C_3\) è finito e il campo è \(\mathbb Q\), la rappresentazione è semisemplice; l'uguaglianza dei caratteri implica l'isomorfismo delle rappresentazioni razionali.

Il programma costruisce anche un intertwiner esplicito. Siano \(P\) la matrice di permutazione sui 49 stati misti, \(M\) l'azione indotta sulla base RREF di \(\ker\partial_3\), e \(A_0=\operatorname{diag}(1,\ldots,49)\) nella base lessicografica dichiarata. La proiezione di Reynolds
\[
A=\frac13\sum_{g\in C_3}M(g)A_0P(g)^{-1}
\]
soddisfa \(MA=AP\). Il controllo esatto verifica inoltre \(\operatorname{rank}_{\mathbb Q}A=49\), quindi \(A\) è invertibile e definisce un isomorfismo \(C_3\)-equivariante \(V_{\rm mixed}\to\mathcal H^3\).

**Stato: EXACT_CERTIFICATE per l'intertwiner \(C_3\)-equivariante**, soggetto al run CI indicato sotto. La costruzione dipende dalle basi lessicografiche e dal seme \(A_0\): è canonica rispetto all'azione \(C_3\) una volta fissati questi dati, non è ancora una mappa intrinseca indipendente da ogni scelta.

Il risultato non contraddice il NO-GO \(S_3\times S_3\): la riflessione/trasposizione che completa \(C_3\) a \(S_3\) non è richiesta e il gruppo più grande non ammette l'intertwiner per l'azione cubicale già testata. Non si rivendica equivarianza sotto \(S_3\times S_3\), \(GL(3,2)\times GL(3,2)\) o tutto \(B_6\).

### 6.4 Mappa a livello di catene tramite orbite di 4-celle

Il test d'incidenza del piano di Fano chiarisce un limite metodologico. Con i sette vettori non nulli di \(\mathbb F_2^3\) come punti e le rette \(\{u,v,u+v\}\), la matrice d'incidenza \(B\) soddisfa
\[
BB^T=2I_7+J_7,\qquad \det B=-24.
\]
È quindi invertibile su \(\mathbb Q\). Tuttavia \(B\) manda naturalmente il modulo dei punti nel modulo delle rette. Identificare rette e punti richiede una polarità (o una scelta equivalente); non si deve nascondere questa scelta dentro un ordinamento delle colonne. Inoltre l'azione completa \(GL(3,2)\) sui piani di Fano non è un'azione per automorfismi del complesso cubicale del 6-cubo. L'incidenza di Fano, da sola, non fornisce dunque una mappa canonica verso \(H_3\).

È stata allora costruita una mappa più diretta, usando il fatto che nel cubo completo le frontiere delle 4-celle sono 3-cicli. Il 6-cubo ha 60 celle di dimensione 4; sotto la permutazione diagonale \(C_3:(0\,1\,2)(3\,4\,5)\), esse formano 20 orbite di cardinalità 3. I 49 stati misti formano invece 1 orbita fissa e 16 orbite di cardinalità 3.

La costruzione deterministica è:
1. si ordina lessicograficamente l'insieme delle 4-celle e si prendono le 20 orbite orientate di \(C_3\);
2. l'immagine dello stato misto fisso \((111,111)\) è la somma delle tre frontiere orientate nella prima orbita di 4-celle;
3. si percorrono le altre orbite di 4-celle in ordine lessicografico e si accetta un'orbita solo quando le sue tre frontiere aumentano di 3 il rango razionale della famiglia già scelta;
4. le 16 orbite accettate sono assegnate, in ordine lessicografico, alle 16 orbite libere degli stati misti; gli altri due elementi di ciascuna orbita sono mandati nelle immagini ottenute applicando l'azione orientata di \(C_3\).

Con l'ordinamento dichiarato, gli indici zero-based delle orbite accettate sono
\[
(1,2,3,4,5,6,7,8,9,10,11,12,14,16,17,19).
\]
Il certificato controlla su \(\mathbb Q\): rango 49 della matrice \(160\times49\) così costruita; \(\partial_3 T(x)=0\) per tutti i 49 stati; e l'identità di equivarianza \(T(gx)=gT(x)\) per ogni stato e per il generatore di \(C_3\). Poiché \(\dim H_3=49\), questi controlli danno un isomorfismo esplicito
\[
T:V_{\rm mixed}\longrightarrow H_3.
\]

**Stato: EXACT_CERTIFICATE quando il job CI dedicato termina con PASS.** La costruzione è a livello di catene e non usa una base RREF del kernel né un seme denso di Reynolds. È deterministica rispetto alle coordinate, all'orientamento e all'ordinamento lessicografico dichiarati; non si afferma che sia invariata sotto un gruppo più grande o indipendente da ogni scelta di etichettatura. Non si rivendica equivarianza sotto \(S_3\times S_3\) o \(GL(3,2)\times GL(3,2)\).

Script: [scripts/audit_q6_c3_orbit_chain_map.py](../scripts/audit_q6_c3_orbit_chain_map.py). Il workflow esegue questo audit insieme all'audit cubicale/Hodge preesistente.

## 7. Script riproducibile

File principali:
- [scripts/audit_q6_cubical_hodge.py](../scripts/audit_q6_cubical_hodge.py)
- [scripts/audit_q6_c3_orbit_chain_map.py](../scripts/audit_q6_c3_orbit_chain_map.py)

Esecuzione:
~~~bash
python scripts/audit_q6_cubical_hodge.py
python scripts/audit_q6_c3_orbit_chain_map.py
~~~

Dipendenze: solo libreria standard Python. I ranghi sono calcolati esattamente su \(\mathbb Q\) con fractions.Fraction; non sono usate tolleranze floating-point.

Lo script:
1. enumera le celle cubicali di dimensione 0–3;
2. costruisce le matrici di bordo orientate;
3. verifica \(\partial_1\partial_2=0\) e \(\partial_2\partial_3=0\);
4. calcola i ranghi esatti e i numeri di Betti;
5. costruisce i quattro Laplaciani e ne verifica simmetria e nullità;
6. verifica esattamente lo spettro Walsh del Laplaciano sui vertici;
7. costruisce una base RREF esatta di `ker(partial_3)` e la mappa lineare non canonica dai 49 stati misti;
8. confronta i caratteri di `S3 x S3` e verifica il NO-GO di equivarianza circoscritto.

**Esecuzione CI dell'estensione RREF + C3:** PASS. Il job `exact-cubical-hodge` ha eseguito la versione con intertwiner ciclico nel run [GitHub Actions #49606427079](https://github.com/fabianleonaressi95/theorem/actions/runs/49606427079) e si è concluso con `success`.

## 8. Registro epistemico

| Affermazione | Stato |
|---|---|
| Conteggio \(f=(64,192,240,160)\) | PROVED per costruzione |
| Identità bordo del bordo | PROVED dalla definizione; controllo esatto implementato |
| Ranghi \(63,129,111\) | PROVED per la topologia del 3-scheletro; verifica matriciale implementata |
| Betti \((1,0,0,49)\) | PROVED |
| Decomposizione di Hodge finita con prodotto interno euclideo | PROVED |
| Spettro Walsh del Laplaciano sui vertici | PROVED e controllo esatto implementato |
| Esecuzione del programma nel CI | EXACT_CERTIFICATE — GitHub Actions PASS |
| Isomorfismo lineare esplicito `V_mixed -> H^3` via base RREF | EXACT_CERTIFICATE — non canonico |
| Mappa `C3`-equivariante via Reynolds | EXACT_CERTIFICATE — CI PASS #49606427079 |
| Mappa `C3`-equivariante a livello di catene via orbite di 4-celle | EXACT_CERTIFICATE — controlli esatti locali PASS; CI dedicato non ancora rieseguito dopo la correzione |
| Isomorfismo `S3 x S3`-equivariante per l'azione di permutazione delle coordinate | NO-GO circoscritto |
| Convergenza a Laplace–de Rham di una varietà continua | OPEN |
| Interpretazione fisica o fisiologica dei 49 modi armonici | MODELLO DA VERIFICARE |

## 9. Limiti e sviluppi

Questo audit riguarda un complesso cubicale finito e un prodotto interno dichiarato. Non dimostra che Q6 sia una discretizzazione convergente di una varietà Riemanniana fisica. Per una convergenza occorrerebbero una geometria continua di riferimento, una famiglia di raffinamenti, mappe di confronto e prodotti interni discreti compatibili, oltre a un teorema di convergenza.

Riferimenti di base:
- B. Eckmann, “Harmonische Funktionen und Randwertaufgaben in einem Komplex”, *Commentarii Mathematici Helvetici* 17 (1944–45), 240–255.
- H. Whitney, *Geometric Integration Theory*, Princeton University Press, 1957.
- J. Dodziuk, “Finite-Difference Approach to the Hodge Theory of Harmonic Forms”, *American Journal of Mathematics* 98(1) (1976), 79–104, DOI: 10.2307/2373615.
- M. Desbrun, A. N. Hirani, M. Leok, J. E. Marsden, *Discrete Exterior Calculus*, 2005.
- T. Kaczynski, K. Mischaikow, M. Mrozek, *Computational Homology*, Springer, 2004.

La teoria di Hodge finita è applicabile al complesso una volta fissato il prodotto interno. I teoremi di convergenza della letteratura continua/discreta non si trasferiscono automaticamente a questo singolo complesso finito.
