# GEOM-NARESSI-13 — Deformazione anisotropa J-odd e accoppiamento Green–Kubo

**Obiettivo.** Il dossier 12 ha mostrato che il Green standard \(G=L^\dagger\) commuta con \(J\), perciò non accoppia sorgenti J-pari e J-dispari. Qui costruiamo una deformazione pesata esplicita, positiva per \(|\varepsilon|<1\), che rompe \(J\) e genera un accoppiamento Green incrociato non nullo al primo ordine. Il coefficiente è certificato esattamente.

## 1. Convenzione prodotto \(Q_6=Q_3^{(A)}\square Q_3^{(B)}\)

Scriviamo i vertici come \(x=(a,b)\), con \(a=(x_0,x_1,x_2)\in\mathbb F_2^3\) e \(b=(x_3,x_4,x_5)\in\mathbb F_2^3\). L'involuzione è
\[
J(a,b)=(a+(1,1,1),b).
\]
Il Laplaciano standard è
\[
L=L_A\otimes I+I\otimes L_B.
\]
Le coppie \((x,Jx)\) sono a distanza 3.

## 2. Deformazione di conduttanza

Sia \(D_0\) la matrice diagonale su \(Q_3^{(A)}\):
\[
(D_0)_{a,a}=(-1)^{x_0}.
\]
Definiamo
\[
\boxed{L_\varepsilon=L+\varepsilon V,\qquad
V=D_0\otimes L_B.}
\]
Equivalentemente, i pesi degli archi lungo le tre direzioni del secondo blocco sono
\[
c_{(a,b)\leftrightarrow(a,b+e_j)}
=1+\varepsilon(-1)^{x_0},\quad j=0,1,2,
\]
mentre i pesi degli archi nel primo blocco restano 1. Per \(|\varepsilon|<1\) tutti i pesi sono strettamente positivi: \(L_\varepsilon\) è un Laplaciano pesato con nucleo esattamente le costanti.

La traslazione \(J\) inverte \(x_0\), quindi
\[
U_JVU_J=-V,\qquad U_JL_\varepsilon U_J=L_{-\varepsilon}.
\]
Per \(\varepsilon\ne0\), la simmetria J è rotta; la famiglia conserva però la positività delle conduttanze e la costante nel nucleo.

## 3. Risposta Green incrociata

Sul sottospazio a media nulla poniamo \(G_\varepsilon=L_\varepsilon^\dagger\). Per \(\varepsilon=0\), \(G_0=G\). La derivata della pseudoinversa sul sottospazio centrato è
\[
\left.\frac{dG_\varepsilon}{d\varepsilon}\right|_{\varepsilon=0}
=-GVG.
\]
Per una coppia \(p,Jp\), con rappresentante \(p\) scelto lessicograficamente in modo che \(p_0=0\), definiamo
\[
\rho_-=\delta_p-\delta_{Jp},\qquad
\rho_+=\delta_p+\delta_{Jp}-\frac1{32}\mathbf1.
\]
Il calcolo razionale esatto dà, per tutte le 32 coppie:
\[
\boxed{
\left.\frac{d}{d\varepsilon}
\langle\rho_+,G_\varepsilon\rho_-\rangle
\right|_{\varepsilon=0}
=-\frac{57}{320}.}
\]
Quindi
\[
\langle\rho_+,G_\varepsilon\rho_-\rangle
=-\frac{57}{320}\varepsilon+O(\varepsilon^2).
\]
La relazione \(U_JL_\varepsilon U_J=L_{-\varepsilon}\) implica inoltre che questo termine incrociato è una funzione dispari di \(\varepsilon\): i termini di ordine pari si annullano e il resto può essere scritto \(O(\varepsilon^3)\).

Il coefficiente è indipendente dalla coppia. La scelta dell'asse \(x_0\) rende il test anisotropo: non è una deformazione canonica sotto tutte le permutazioni del primo blocco. È una costruzione geometrica esplicita rispetto alla decomposizione ordinata \(Q_3^{(A)}\times Q_3^{(B)}\), da confrontare in seguito con il coframe e le direzioni privilegiate del modello.

## 4. Conseguenza Green–Kubo nel benchmark OU

Consideriamo per ogni \(|\varepsilon|<1\):
\[
dX_t=-\gamma L_\varepsilon X_t\,dt
+\sqrt{2\gamma\sigma^2L_\varepsilon}\,dW_t
\]
sul sottospazio centrato. La covarianza stazionaria è \(\sigma^2I\). Per le due correnti lineari associate a \(\rho_+\) e \(\rho_-\), l'integrale incrociato è
\[
\int_0^\infty
\mathbb E[(\rho_+^\top X_t)(\rho_-^\top X_0)]\,dt
=\frac{\sigma^2}{\gamma}
\langle\rho_+,G_\varepsilon\rho_-\rangle.
\]
Pertanto:
\[
\boxed{
\mathcal K_{+,-}(\varepsilon)
=-\frac{\sigma^2}{\gamma}\frac{57}{320}\varepsilon
+O(\varepsilon^3).}
\]
Questo è un risultato esatto sul coefficiente lineare di risposta nel benchmark OU, non una legge Green–Kubo universale per una dinamica fisica non ancora identificata con \(L_\varepsilon\).

## 5. Interpretazione e limiti

Il confronto fra i dossier 12 e 13 è netto:

- Green standard: \(J\)-pari e \(J\)-dispari sono disaccoppiati;
- Green pesato \(J\)-rotto: il blocco incrociato si attiva linearmente, con coefficiente razionale non nullo;
- la positività non è sacrificata, perché i conduttori sono \(1\pm\varepsilon\);
- l'effetto è verificato su tutte le 32 coppie.

Questo fornisce un meccanismo esplicito per l'accoppiamento Anti-Twin/PSU nel senso dei settori J-pari/dispari. Non identifica ancora la deformazione con la connessione Cartan/BGTD, con il torsore BBGN o con i cappucci del dossier 10. Per quella identificazione occorre derivare \(V\) da trasporti o incidenze geometriche già presenti nel modello, invece di sceglierlo soltanto per la sua proprietà di rottura J.

## 6. Registro epistemico

- **EXACT_CERTIFICATE:** \(L_\varepsilon\) è un Laplaciano pesato positivo per \(|\varepsilon|<1\), con nucleo costante.
- **EXACT_CERTIFICATE:** \(U_JVU_J=-V\) e \(U_JL_\varepsilon U_J=L_{-\varepsilon}\).
- **EXACT_RATIONAL_FIRST_VARIATION:** per tutte le 32 coppie, la derivata del Green incrociato è \(-57/320\).
- **EXACT_WITH_HYPOTHESES:** la stessa derivata moltiplicata per \(\sigma^2/\gamma\) dà la risposta Green–Kubo incrociata nel benchmark OU.
- **OPEN:** identificazione di \(V\) con una deformazione canonica del coframe/Cartan/BGTD/BBGN; risposta non perturbativa e spettro completo di \(L_\varepsilon\); collegamento con trasgressione coomologica.

## 7. Audit riproducibile

\`\`\`bash
python scripts/audit_naressi_13_q6_j_odd_green_coupling.py
\`\`\`
Lo script usa aritmetica razionale standard e verifica il coefficiente per tutte le 32 coppie.
