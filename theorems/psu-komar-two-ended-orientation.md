# PSU–Anti-Twin: cariche di Komar ai due infiniti e orientazione assiale

**Stato epistemico:** DERIVAZIONE ASINTOTICA + IDENTITÀ DI KOMAR NELLA CLASSE DI SORGENTI ZAMO-DIAGONALI DEL MODELLO KERR-LIKE. L'IDENTIFICAZIONE FISICA DEI FOGLI CON PSU E ANTI-TWIN RESTA UN'INTERPRETAZIONE DA VALIDARE.

## 1. Convenzioni

Si considera la soluzione Kerr-like oblate di Sukaiti, Batic e Dutykh (2026), con coordinata radiale firmata \(\ell\), parametro di oblateness \(a\), momento angolare \(J_{\rm ADM}\), e
\[
\Omega(\ell)=6J_{\rm ADM}\int_\ell^\infty
\frac{d\lambda}{(\lambda^2+r_0^2)^{3/2}
\sqrt{\lambda^2+r_0^2-a^2}}.
\]
La coordinata angolare globale è \(\varphi\), con Killing assiale
\[
\eta=\partial_\varphi.
\]
La convenzione Komar è quella dell'Appendice A del lavoro citato:
\[
J_K[S]=-\frac{1}{16\pi}\int_S
\nabla^\mu\eta^\nu\,dS_{\mu\nu},
\qquad
dS_{\mu\nu}=2n_{[\mu}\sigma_{\nu]}\,dA,
\]
dove \(n\) è futuro-diretto e \(\sigma\) punta verso l'infinito considerato. Si usano \(G=c=1\).

## 2. Infinito destro \(\ell\to+\infty\)

La normalizzazione è
\[
\Omega(\ell)=\frac{2J_{\rm ADM}}{\ell^3}
+O(\ell^{-5}).
\]
Poiché \(g_{t\varphi}=-\mathcal K\sin^2\theta\,\Omega\) e \(\mathcal K\sim\ell^2\),
\[
g_{t\varphi}^{(+)}
=-\frac{2J_{\rm ADM}}{R_+}\sin^2\theta+O(R_+^{-3}),
\qquad R_+=\ell.
\]
L'Appendice A del lavoro di riferimento valuta esplicitamente l'integrale di Komar con questa espansione e trova
\[
\boxed{J_K^{(+)}=+J_{\rm ADM}.}
\]

## 3. Infinito sinistro \(\ell\to-\infty\)

Poniamo \(R_-=-\ell\to+\infty\) e definiamo il tempo angolare inerziale locale
\[
\varphi_-=\varphi-\Omega_-t,\qquad
\Omega_-=\lim_{\ell\to-\infty}\Omega(\ell).
\]
Quindi \(d\varphi=d\varphi_-+\Omega_-dt\), e il termine rotazionale diventa
\[
d\varphi-\Omega(\ell)dt
=d\varphi_--[\Omega(\ell)-\Omega_-]dt.
\]
L'espansione all'infinito sinistro è
\[
\Omega(\ell)=\Omega_--\frac{2J_{\rm ADM}}{R_-^3}
+O(R_-^{-5}).
\]
Ne segue
\[
g_{t\varphi_-}^{(-)}
=+\frac{2J_{\rm ADM}}{R_-}\sin^2\theta
+O(R_-^{-3}).
\]
Il coefficiente del termine \(1/R\) ha dunque segno opposto a quello dell'infinito destro. Ripetendo il calcolo dell'Appendice A con la normale \(\sigma\) diretta verso l'infinito sinistro (equivalentemente, usando \(R_-=-\ell\) crescente verso quell'infinito), il risultato è
\[
\boxed{J_K^{(-)}=-J_{\rm ADM}.}
\]

La coppia di cariche, con la stessa orientazione globale di \(\eta=\partial_\varphi\), è pertanto
\[
\boxed{(J_K^{(+)},J_K^{(-)})=(+J_{\rm ADM},-J_{\rm ADM}).}
\]
Non è lecito cambiare il segno della normale una seconda volta dopo aver introdotto \(R_-=-\ell\): \(R_-\) è già la coordinata radiale che cresce verso l'infinito sinistro.

## 4. Controllo con l'identità di Komar e la sorgente ZAMO

Nel modello di riferimento la sorgente efficace è diagonale in un tetrade ortonormale comovente con gli osservatori ZAMO. Il loro quadrivelocità coincide con il normale unitario \(n^\mu\) alle sezioni \(t=\mathrm{costante}\) (lapse \(N=1\)):
\[
U^\mu=n^\mu=(1,0,0,\Omega).
\]
Il Killing assiale \(\eta^\mu\) è tangente alla sezione spaziale ed è diretto lungo la direzione azimutale del tetrade. Poiché il tensore è diagonale nel tetrade ZAMO,
\[
T_{\mu\nu}n^\mu\eta^\nu=0,
\qquad n_\mu\eta^\mu=0.
\]
Pertanto anche la contrazione della sorgente di Komar,
\[
\left(T_{\mu\nu}-\frac12Tg_{\mu\nu}\right)n^\mu\eta^\nu,
\]
è nulla punto per punto. L'identità di Komar integrata su una sezione spaziale tra i due infiniti implica quindi
\[
\boxed{J_K^{(+)}+J_K^{(-)}=0,}
\]
in accordo con il calcolo asintotico.

Questo controllo non dice che il tensore coordinato \(T_{t\varphi}\) sia nullo: in una base coordinata esso può essere nonzero a causa dello shift/frame dragging. La quantità rilevante nell'identità è la densità di momento angolare proiettata \(T(n,\eta)\), nulla per una sorgente comovente ZAMO e diagonalizzata nel suo tetrade.

## 5. Che cosa cambia se si inverte l'orientazione angolare locale

Se sul secondo foglio si introduce anche una coordinata azimutale localmente destrorsa
\[
\widetilde\varphi_-=-\varphi_-,
\qquad
\widetilde\eta_-=\partial_{\widetilde\varphi_-}=-\eta,
\]
allora la carica associata a quel Killing locale cambia segno:
\[
J_K[\widetilde\eta_-]=-J_K[\eta]=+J_{\rm ADM}.
\]
Quindi si possono ottenere due descrizioni locali con lo stesso segno numerico del momento angolare soltanto invertendo anche il generatore assiale sul secondo foglio. Questa è una scelta di orientazione della coordinata, non una nuova soluzione né un'inversione dinamica dello spin.

Per PSU–Anti-Twin occorre dichiarare quale convenzione viene adottata:
- **orientazione globale comune:** cariche Komar \(+J\) e \(-J\);
- **orientazioni locali entrambe destrorse:** i generatori assiali locali sono opposti e le cariche locali possono entrambe essere \(+J\).

Non si deve confondere questa scelta con la parità fisica del campo rotazionale o con una carica conservata aggiuntiva del settore Q6.

## 6. Conseguenza per il matching PSU–Anti-Twin

Il risultato fornisce una regola geometrica precisa per la costruzione a due fogli:
1. fissare una sola volta il Killing assiale globale \(\eta\);
2. usare normali uscenti indipendenti ai due infiniti;
3. calcolare i due Komar con le stesse convenzioni;
4. registrare l'opposizione dei segni come conseguenza dell'orientazione dei due end e del twist asintotico;
5. soltanto dopo scegliere se la descrizione locale Anti-Twin usa \(\eta\) oppure \(-\eta\).

Il risultato non dimostra da solo che PSU e Anti-Twin abbiano spin microscopici opposti: dimostra che, in questa geometria wormhole e con il generatore assiale globale comune, le cariche Komar dei due end sono opposte. L'interpretazione in termini di due settori fisici richiede ancora il matching della materia PSU e delle convenzioni di orientazione.

## 7. Limiti epistemici

**DERIVATO**
- espansione asintotica del termine \(g_{t\varphi}\) a entrambi gli infiniti;
- segno delle cariche Komar con normali uscenti e Killing globale comune;
- annullamento della sorgente di Komar per il tensore diagonale ZAMO;
- trasformazione del segno sotto inversione del Killing assiale locale.

**NON DIMOSTRATO**
- identificazione della sorgente fenomenologica con materia PSU;
- interpretazione fisica dei due segni come spin intrinseci opposti di due universi;
- una carica Q6 o un accoppiamento dei 49 modi misti derivato da questa carica.

**Verifica riproducibile:** l'audit automatizzato controlla i coefficienti asintotici del termine (g_{t\varphi}), l'integrale angolare di Komar e il cambio di segno sotto (eta\mapsto-\eta); non sostituisce il calcolo del tensore di Einstein nell'interno.

## Riferimento

M. E. Sukaiti, D. Batic, D. Dutykh, “An exact Kerr-like rotating Morris–Thorne wormhole: throat, ergoregion and equatorial shadow slice”, arXiv:2609.22823 (2026), in particolare Sec. II per la sorgente ZAMO e Appendix A per la normalizzazione Komar all'infinito destro. L'Appendice A del paper esplicita il calcolo del lato destro; l'estensione al lato sinistro qui sopra è ricavata dalla loro espansione asintotica a due end e dalla normale uscente locale.
