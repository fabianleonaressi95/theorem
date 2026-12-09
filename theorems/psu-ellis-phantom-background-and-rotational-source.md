# PSU–Anti-Twin: modello sorgente di fondo Ellis–phantom e primo ordine rotazionale

**Stato epistemico:** SOLUZIONE ESATTA DEL SETTORE STATICO PER UN MODELLO DI MATERIA ESOTICA; IDENTITÀ DEL PRIMO ORDINE PER LA SORGENTE; EQUAZIONE ROTAZIONALE ANCORA DA RISOLVERE.

Questo documento introduce un modello sorgente di prova per la gola PSU. Non identifica il campo fantasma con la materia fisica del PSU e non dimostra ancora una soluzione rotante completa.

## 1. Fondo geometrico

Si fissa la metrica ultrastatica

\[
ds_0^2=dt^2-dl^2-R(l)^2d\Omega_2^2,
\qquad R(l)^2=l^2+r_0^2,
\quad r_0>0.
\]

La gola è a \(l=0\), con \(R(0)=r_0\), \(R'(0)=0\), \(R''(0)=1/r_0>0\). Il lapse è fissato a \(N=1\) in questo primo modello. Una generalizzazione con \(N(l)\ne1\) richiederà una nuova soluzione di fondo.

## 2. Campo scalare fantasma

Con firma \((+---)\), si considera l'azione

\[
S=\int d^4x\sqrt{-g}\left[
\frac{\mathcal R}{16\pi G}
-\frac12 g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi
\right].
\]

Il segno meno davanti al termine cinetico definisce il campo fantasma. Le equazioni sono

\[
G_{\mu\nu}=8\pi G T_{\mu\nu},\qquad
\Box\phi=0,
\]

\[
T_{\mu\nu}=-\partial_\mu\phi\partial_\nu\phi
+\frac12g_{\mu\nu}(\nabla\phi)^2.
\]

Una soluzione statica radiale è

\[
\boxed{\phi_0(l)=\frac{1}{2\sqrt{\pi G}}
\arctan\left(\frac l{r_0}\right)}
\]

e

\[
\phi_0'(l)=\frac{r_0}{2\sqrt{\pi G}(l^2+r_0^2)},
\qquad
R^2\phi_0'=\frac{r_0}{2\sqrt{\pi G}}=\text{costante}.
\]

L'ultima identità verifica direttamente l'equazione scalare \(\Box\phi_0=0\) sul fondo ultrastatico.

## 3. Tensore energia-impulso del fondo

Nella tetrade ortonormale statica, con componenti \((\rho,p_l,p_\theta,p_\varphi)\),

\[
\boxed{
\rho_0=p_{l,0}=-\frac{r_0^2}{8\pi G R^4},
\qquad
p_{\theta,0}=p_{\varphi,0}=+\frac{r_0^2}{8\pi G R^4}.
}
\]

Quindi la densità di energia è negativa: il modello viola le condizioni energetiche classiche necessarie per un wormhole traversabile. Questo è il costo fisico del modello di prova, non una proprietà già dimostrata del PSU.

La conservazione radiale nel fondo ultrastatico è

\[
p_l'+2\frac{R'}R(p_l-p_\theta)=0.
\]

Sostituendo le componenti sopra, i due termini si cancellano identicamente. La conservazione non va imposta a mano come ulteriore equazione indipendente: discende dalle equazioni di campo e dall'equazione scalare quando il sistema è coerente.

## 4. Primo ordine: termine misto \(T_{t\varphi}\)

Si introduce lo shift assialsimmetrico

\[
ds^2=dt^2-dl^2-R^2d\theta^2
-R^2\sin^2\theta(d\varphi-\varepsilon\omega(l,\theta)dt)^2
+O(\varepsilon^2\text{ nelle componenti pari}).
\]

Con questa convenzione

\[
g_{t\varphi}=\varepsilon R^2\sin^2\theta\,\omega+O(\varepsilon^3).
\]

Mantenendo \(\phi=\phi_0(l)\) al primo ordine, il tensore del campo fantasma dà

\[
T_{t\varphi}
=\frac12g_{t\varphi}(\nabla\phi_0)^2
=-\frac12g_{t\varphi}(\phi_0')^2.
\]

Pertanto il coefficiente di primo ordine è

\[
\boxed{
T_{t\varphi}^{(1)}
=-\frac{r_0^2}{8\pi G R^2}
\sin^2\theta\,\omega(l,\theta).
}
\]

Questo è un punto importante: anche se il campo scalare di fondo non dipende da \(t\) o \(\varphi\), la componente covariante mista del suo tensore energia-impulso non è zero quando la metrica ha uno shift \(g_{t\varphi}\).

La funzione \(\omega\) non è libera. Deve soddisfare

\[
\delta G_{t\varphi}[h^{(1)}]
=8\pi G T_{t\varphi}^{(1)},
\]

con regolarità alla gola e condizioni asintotiche sui due fogli. La forma esplicita dell'operatore differenziale e la sua soluzione sono il successivo calcolo rotazionale.

## 5. Secondo ordine e risposta della materia

Si espandono

\[
g=g_0+\varepsilon h^{(1)}+\varepsilon^2h^{(2)}+\cdots,
\qquad
\phi=\phi_0+\varepsilon^2\phi_2+O(\varepsilon^4).
\]

L'assenza di un termine scalare lineare è coerente con la simmetria assiale e con la parità della perturbazione di rotazione; va verificata per la classe di gauge e per le condizioni al contorno adottate.

Al secondo ordine:

\[
\delta G[h^{(2)}]+G^{(2)}[h^{(1)},h^{(1)}]
=8\pi G T^{(2)}[h^{(1)},h^{(2)},\phi_2].
\]

La funzione \(\phi_2\) deve essere ottenuta espandendo \(\Box_g\phi=0\) allo stesso ordine. Non è corretto porre \(T^{(2)}=0\) o scegliere un quadrupolo indipendente: la risposta scalare e la risposta metrica sono accoppiate.

## 6. Due fogli PSU–Anti-Twin

Si introducono profili \(\omega_\pm=\omega_c\pm\omega_r\), con un orientamento globale comune di \(\varphi\). Per il modello scalare identico sui due fogli, il termine di sorgente misto del primo ordine è proporzionale a \(\omega_\pm\). Il settore puramente relativo ha quindi sorgenti di primo ordine opposte.

Al secondo ordine, i contributi quadratici pari in \(\omega\) possono invece essere comuni. La decomposizione bilineare già verificata nella nota precedente resta valida, ma ora \(B\) deve essere sostituita dal termine effettivo ottenuto espandendo insieme Einstein e campo scalare. Non si presume che tale operatore abbia segno definito o proiezione Q6 non nulla.

## 7. Condizioni alla gola

Per la classe liscia e riflessa, si richiedono regolarità dei campi e delle loro derivate nella coordinata propria comune. Per una soluzione pari, \(\omega_c\) e le componenti pari della metrica hanno derivata radiale nulla in \(l=0\), mentre la parità di \(\omega_r\) dipende dalla legge di scambio dei fogli e dall'orientamento angolare scelto.

Se la gola è una thin shell, non si usano queste condizioni di derivata nulla al posto delle condizioni di Israel: il salto della curvatura estrinseca deve essere uguagliato al tensore superficiale.

## 8. Stato e prossime verifiche

- **DERIVATO/ESATTO nel modello scelto:** profilo \(\phi_0\), tensore \(T^{(0)}\), equazione scalare e conservazione radiale del fondo Ellis–phantom.
- **DERIVATO algebricamente:** contributo \(T_{t\varphi}^{(1)}\) per lo shift scritto sopra.
- **DA CALCOLARE:** operatore esplicito \(\delta G_{t\varphi}\), soluzione \(\omega_\pm\), perturbazione scalare \(\phi_2\), quadrupolo metrico.
- **NON DIMOSTRATO:** che il PSU fisico sia sostenuto da un campo fantasma; che esista una soluzione rotante regolare; che il termine quadratico ecciti il settore Q6 dei 49 modi; un valore fisico di \(\kappa_{49}\).

Il test Q6 va eseguito solo dopo aver ottenuto i campi continui e dichiarato una mappa di campionamento \(\mathcal I:T\times T\to\) dati geometrici. La decomposizione \(64=1+7+7+49\) va mantenuta senza sostituire arbitrariamente i 64 stati con un reticolo angolare non giustificato.
