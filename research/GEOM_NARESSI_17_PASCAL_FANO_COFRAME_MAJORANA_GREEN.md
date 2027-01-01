# GEOM-NARESSI-17 — Raccordo Pascal–Fano–coframe–Majorana–Green

## Scopo

Questo dossier rilegge GEOM-NARESSI-16 alla luce delle costruzioni indipendenti già certificate in PR #2018 (GEOM-BB-22–33). Il risultato corretto non è l'identificazione ingenua di tutto il tripletto coframe con un singolo tripletto Majorana: è una corrispondenza dei settori standard, con una linea di orientazione esplicita, e una compatibilità distinta con lo scambio Majorana e con la connessione Q6.

## 1. Il tripletto coframe e la restrizione a S3

Per le tre coordinate del primo blocco:
\[
\chi(x)=(2x_0-1,2x_1-1,2x_2-1)^T.
\]
Le permutazioni delle tre coordinate agiscono con la rappresentazione naturale P di S3:
\[
\mathbb R^3_{\rm cof}=\mathbf1\oplus\mathbf2,
\quad
W=\mathbf1^\perp.
\]
L'involuzione Q6 J che complementa tutti e tre i bit manda \(\chi\mapsto-\chi\). La norma è costante, \(\|\chi\|^2=3\).

La rappresentazione propria usata per i canali Majorana è invece
\[
R(\sigma)=\operatorname{sgn}(\sigma)P_\sigma\in SO(3).
\]
Essa si decompone come \(\mathbf{sgn}\oplus\mathbf2\). I caratteri sulle classi identità, trasposizione e 3-ciclo sono rispettivamente (3,1,0) per P e (3,-1,0) per R. Pertanto i triplette completi non sono isomorfi; i loro piani standard sì.

## 2. Ponte esplicito con T306

GEOM-BB-24 fornisce l'intertwiner ortogonale razionale
\[
O=\frac16\begin{pmatrix}
5&-1&-1\\-1&5&-1\\-1&-1&5\\-3&-3&-3
\end{pmatrix},
\qquad O^TO=I_3,
\]
tra R e la restrizione del modulo standard orientato T306 di S4 al sottogruppo S3 che fissa il quarto indice:
\[
\rho_{T306}(\sigma)O=OR(\sigma).
\]
Quindi il canale proprio Majorana ha un'intertwininge concreto, non soltanto un'equivalenza astratta.

Per confrontarlo direttamente con il tripletto coframe naturale P, sul piano W si può usare
\[
J_W(v)=(1,1,1)\times v.
\]
Per ogni \(\sigma\in S_3\):
\[
J_WP_\sigma=R(\sigma)J_W.
\]
Il ponte del settore standard è dunque
\[
W_{\rm coframe}\xrightarrow{J_W}W_{\rm Majorana}
\xrightarrow{O}\,W_{T306}.
\]
La linea scalare naturale \(\mathbf1\) del tripletto coframe non coincide con la linea di segno \(\mathbf{sgn}\) del tripletto proprio. Questa è l'ostruzione esatta residua, non un difetto numerico.

## 3. Controllo con il modulo di incidenza Fano

GEOM-BB-33 costruisce l'unico canale non nullo
\[
\Phi:W_{Fano}=V_6\oplus V_8\longrightarrow\Lambda^2V_6,
\qquad \Phi=N/168,
\]
con \(\operatorname{rank}\Phi=8\), \(\Phi|_{V_6}=0\), e identità esatta di equivarianza per tutti i 168 elementi di GL(3,2).

Sul sottogruppo stabilizzatore S4 di un punto Fano:
\[
V_8|_{S_4}=\mathbf2\oplus\mathbf3\oplus\mathbf3'.
\]
Restringendo ulteriormente al sottogruppo S3 che fissa il quarto indice:
\[
V_8|_{S_3}
=(\mathbf1\oplus\mathbf2)
\oplus(\mathbf{sgn}\oplus\mathbf2)
\oplus\mathbf2.
\]
Quindi il modulo Fano contiene precisamente:
- un tripletto naturale compatibile con \(P=\mathbf1\oplus\mathbf2\);
- un tripletto orientato compatibile con \(R=\mathbf{sgn}\oplus\mathbf2\);
- un ulteriore piano standard.

Questo rende compatibile la presenza simultanea del tripletto coframe e del canale Majorana proprio, ma non sceglie da solo le identificazioni geometriche né il piano compensatore.

**Ostruzione importante:** il piano \(\mathbf2\) proveniente da \(\mathbf2\) di S4 è banale sul sottogruppo di doppie trasposizioni. Non può essere identificato automaticamente con il piano compensatore di GEOM-BB-31, sul quale lo scambio ha quadrato \(-I\).

## 4. Scambio Majorana e compensatore binocular

GEOM-BB-29 fissa
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},
\quad E^2=-I_6,
\quad M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix},
\quad M^T=M,\ M^2=I.
\]
Sul piano torsionale
\[
H_-=e_{012}-e_{345},\qquad H_+=e_{012}+e_{345},
\]
l'azione è
\[
\Lambda^3(E)H_-=-H_+,\qquad
\Lambda^3(E)H_+=H_-.
\]
La retta \(\mathbb RH_-\) non è quindi stabile. GEOM-BB-30 dimostra che un doppietto ordinario non nullo non discende sulla base involutiva senza compensatore.

GEOM-BB-31 costruisce il piano compensatore dalla baseline binocular \(c_1=(e_1,0)\), \(c_2=Ec_1\). Nel frame ordinato, la sua azione è \(B=-A\), con \(A^2=B^2=-I_2\). Il tensore
\[
v_{bino}=H_-\otimes c_2+H_+\otimes c_1
\]
è fisso. La discesa mediante wedge dà la 4-forma non nulla
\[
\Xi_{bino}=\frac19e_{0123}+\frac49e_{0124}
-\frac89e_{0125}-e_{0345},
\qquad \Lambda^4(E)\Xi_{bino}=\Xi_{bino}.
\]
Il suo operatore Fock \(K(\Xi)=\varepsilon(\Xi)+\varepsilon(\Xi)^*\) è autoaggiunto, pari e scambio-invariante. Non va confuso con una 1-forma di connessione.

## 5. Azione S3 compatibile con E e connessione Q6

La compatibilità corretta non è in generale l'azione diagonale \(R\oplus R\). Per \(M^T=M=M^{-1}\), poniamo
\[
D(\sigma)=\operatorname{diag}
\big(R(\sigma),MR(\sigma)M\big).
\]
Allora
\[
D(\sigma)E=ED(\sigma).
\]
Inoltre ciascun blocco ha determinante +1, perciò l'azione preserva separatamente i volumi orientati dei due canali e il piano delle forme \(H_\pm\). L'azione è un omomorfismo S3 e fornisce la compatibilità richiesta fra rotazioni locali e scambio Majorana.

Questa formula coincide con la legge di trasporto a due canali di GEOM-BB-32:
\[
U_e=\operatorname{diag}(R_e,MR_eM).
\]
Per il campione Q6 documentato: 192 link commutano con E; 224/240 quadrati hanno olonomia identità, 16 hanno curvatura non nulla; tutti i 160 prodotti di bordo cubico sono identità. La 4-forma \(\Xi_{bino}\) si trasporta covariantemente ma non è globalmente parallela: l'olonomia attiva ruota la baseline.

Quindi:
- **scambio-equivarianza:** esatta;
- **covarianza della 4-forma:** esatta;
- **parallelismo globale della baseline:** escluso dal campione con curvatura non nulla;
- **connessione GL(3,2)-Fano globale:** ancora OPEN.

## 6. Relazione con Green–Kubo e GEOM-NARESSI-15

La terna Green–Kubo di GEOM-NARESSI-15 trasforma come \(\mathbf1\oplus\mathbf2\) sotto permutazione S3 e ha norma della risposta costante. La corrispondenza col canale Majorana orientato passa sul piano standard via \(J_W\) e \(O\); il canale scalare richiede la linea di orientazione.

Non è ancora dimostrato che la perturbazione anisotropa \(V_i\) sia l'operatore indotto dalla connessione \(U_e\), dal bivettore Fano \(\Phi\), o da \(K(\Xi_{bino})\). La derivata Green–Kubo \(57/320\) resta un certificato esatto per la famiglia di Laplaciani pesati già definita, non una conseguenza automatica del trasporto Majorana.


## 7. Controllo incrociato: Möbius, qubit e topologia delle coppie

Le altre chat impediscono tre identificazioni troppo rapide:

1. **Möbius / doppio infinito.** L'identificazione antipodale \(n\sim -n\) sulla sfera dà \(\mathbb{RP}^2\), con \(\pi_1=\mathbb Z_2\). Il complesso cubicale completo di Q6 è invece contrattile; la traslazione J è libera sui vertici ma non come azione cubicale geometrica: 8 cubi tridimensionali sono fissati setwise e i loro centri sono punti fissi. Quindi la monodromia di Möbius non si trasferisce automaticamente al quoziente Q6.
2. **Cociclo scalare e perforazioni.** Nei dossier GEOM-NARESSI-27 i complessi \(K_+\) e \(K_{log}\) hanno rispettivamente (24,36,18) e (16,24,12) celle di dimensione 0,1,2 e \(H^1(\mathbb F_2)=0\). Non esiste dunque olonomia scalare piatta non banale \(\mathbb Z_2\) senza introdurre perforazioni/ostruzioni. Il lift Majorana d'ordine quattro di BB-29 non è la stessa cosa di un cociclo scalare \(\mathbb Z_2\).
3. **Qubit / bivettori.** Il candidato \(U_Z=i\gamma_3\gamma_4\) agisce come \(Z_M\) sul settore \(P_4=+1\) e manda \(X_M\mapsto-X_M\), ma l'intertwiner completo Möbius→Spin→qubit→CSS resta OPEN. I 15 bivettori \(\gamma_i\gamma_j\) generano \(\mathfrak{so}(6)\); non sono automaticamente la connessione indotta dal bivettore Fano \(\Phi\) né dall'operatore Fock \(K(\Xi_{bino})\).

Questi controlli sostengono una gerarchia di strutture: monodromia topologica \(\mathbb Z_2\), lift di scambio Majorana \(\mathbb Z_4\), e trasporto di connessione su Q6 sono livelli distinti finché non viene costruito un unico cociclo/intertwiner che li colleghi.

## 8. Stato epistemico

- **PROVED / EXACT_CERTIFICATE:** \(P=1\oplus2\), \(R=\mathrm{sgn}\oplus2\), intertwiner standard \(J_W\), intertwiner ortogonale T306 \(O\), decomposizione Fano \(V_8|_{S_4}=2+3+3'\), restrizione a S3, scambio BBGN \(E\), compensatore binocular e 4-forma \(\Xi_{bino}\).
- **EXACT_CERTIFICATE:** legge \(D(\sigma)=\operatorname{diag}(R,MRM)\) commuta con E; connessione Q6 campionata exchange-compatible.
- **OPEN:** scelta canonica della linea di orientazione e della riduzione S4/S3 dal dato geometrico Pascal–Vesica; identificazione del bivettore Fano con i due canali fisici; derivazione di \(V_i\) e del coefficiente Green–Kubo dal trasporto Majorana; dinamica Dirac/Bochner e continuum limit.
- **CORREZIONE A GEOM-NARESSI-16:** la formula \(A(P)\oplus A(P)\) preserva il volume torsionale come rappresentazione astratta, ma non codifica da sola lo scambio fisico E e la sua connessione. Per la compatibilità binocular/Q6 usare la coppia coniugata \(R\oplus MRM\).

## Riferimenti interni

GEOM-BB-22–24, GEOM-BB-29–33 (PR #2018); GEOM-NARESSI-13–16 (PR #2023).
