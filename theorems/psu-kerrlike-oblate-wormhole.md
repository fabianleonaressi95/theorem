# PSU–Anti-Twin: estensione rotante Kerr-like oblate della gola Morris–Thorne

**Stato epistemico:** GEOMETRIA ESATTA NELLA CLASSE DI ANSATZ KERR-LIKE/TEO SPECIFICATA; PROIEZIONE SUI DUE FOGLI E IDENTIFICAZIONE CON IL PSU ANCORA DA VERIFICARE. NON È LA METRICA DI KERR NEL VUOTO.

## 1. Correzione del modello rotazionale

Il modello rotazionale di riferimento viene ora fissato alla famiglia Kerr-like di Sukaiti, Batic e Dutykh (2026), costruita risolvendo le equazioni di Einstein per un ansatz stazionario assialsimmetrico di tipo Teo con sorgente anisotropa effettiva.

Il seed statico è il Morris–Thorne ultrastatico
\[
\Phi(r)=0,\qquad b(r)=\frac{r_0^2}{r}.
\]
La coordinata propria statica soddisfa
\[
r^2(l)=l^2+r_0^2.
\]
Questo è il medesimo profilo radiale usato come geometria di riferimento della gola PSU. La corrispondenza del seed geometrico è esatta; non implica che la sorgente materiale sia già quella del PSU.

La famiglia rotante Kerr-like introduce due parametri indipendenti:
- \(a\): lunghezza di oblateness, che deforma la geometria angolare;
- \(J_{\rm ADM}\): momento angolare fisico, fissato dal decadimento asintotico del termine \(g_{t\varphi}\).

Poiché in questa famiglia \(M_{\rm ADM}=0\), non si può usare \(a=J_{\rm ADM}/M_{\rm ADM}\). In particolare, \(J_{\rm ADM}=ar_0\) è una scelta opzionale di una curva parametrica, non un'equazione di campo.

Riferimento: M. E. Sukaiti, D. Batic, D. Dutykh, *An exact Kerr-like rotating Morris–Thorne wormhole: Throat, ergoregion and equatorial shadow slice*, arXiv:2609.22823 (2026), DOI 10.1016/j.aop.2026.170718.

## 2. Metrica rotante e convenzioni

Il lavoro citato usa firma \((-+++)\), \(G=c=1\), \(\chi=\cos\theta\), e l'ansatz
\[
\begin{aligned}
ds^2={}&-\left[1-(1-\chi^2)\mathcal K\omega^2\right]dt^2
+\frac{\Sigma}{\Delta}dr^2
-2(1-\chi^2)\mathcal K\omega\,dt\,d\varphi\\
&+\frac{\Sigma}{1-\chi^2}d\chi^2
+(1-\chi^2)\mathcal K\,d\varphi^2,
\end{aligned}
\]
con
\[
\Sigma=r^2+a^2\chi^2,\qquad
\Delta=r^2+a^2-rb(r).
\]

Nel sottospazio di ansatz
\[
N=1,\qquad \mathcal K=\mathcal K(r),\qquad \omega=\omega(r),
\]
le condizioni di consistenza delle equazioni di Einstein danno
\[
(r^2+a^2)\mathcal K'-2r\mathcal K=0,
\qquad
\omega''+\frac12\left(3\frac{\mathcal K'}{\mathcal K}
+\frac{\Delta'}{\Delta}\right)\omega'=0.
\]
Con normalizzazione asintoticamente piatta:
\[
\boxed{\mathcal K(r)=r^2+a^2.}
\]

Per \(b(r)=r_0^2/r\), quindi \(rb(r)=r_0^2\), si ha
\[
\Delta=r^2+a^2-r_0^2.
\]
L'equazione del trascinamento diventa
\[
\boxed{\omega'(r)=-\frac{6J_{\rm ADM}}
{(r^2+a^2)^{3/2}\sqrt{r^2+a^2-r_0^2}}}
\]
quando il frame non rotante è normalizzato all'infinito del lato \(r\to+\infty\). Equivalentemente,
\[
\omega(r)=6J_{\rm ADM}\int_r^\infty
\frac{d\rho}{(\rho^2+a^2)^{3/2}
\sqrt{\rho^2+a^2-r_0^2}}.
\]
Per \(a\ne0\) l'integrale è esprimibile con integrali ellittici incompleti. Il limite \(a\to0\) è regolare e va preso dalla rappresentazione integrale, non dalla formula ellittica divisa per \(a^2\).

## 3. Estensione regolare attraverso la gola

La coordinata \(r\) copre un solo esterno e diventa singolare alla gola \(\Delta=0\). Introduciamo la coordinata radiale firmata
\[
\ell=\pm\sqrt{r^2+a^2-r_0^2},\qquad
r(\ell)=\sqrt{\ell^2+r_0^2-a^2}.
\]
Allora
\[
\Delta=\ell^2,\qquad
\mathcal K=\ell^2+r_0^2,\qquad
\Sigma_\ell=\ell^2+r_0^2-a^2(1-\chi^2).
\]
La gola è \(\ell=0\), mentre il raggio coordinato è
\[
r_{\rm th}=\sqrt{r_0^2-a^2}.
\]
La famiglia regolare richiede
\[
\boxed{|a|<r_0.}
\]

La metrica a due lati è
\[
\boxed{
\begin{aligned}
ds^2={}&-dt^2+\frac{\Sigma_\ell}{r^2(\ell)}d\ell^2
+\frac{\Sigma_\ell}{1-\chi^2}d\chi^2\\
&+(1-\chi^2)(\ell^2+r_0^2)
[d\varphi-\Omega(\ell)dt]^2.
\end{aligned}}
\]

Punto tecnico essenziale: non si deve estendere la funzione unilaterale \(\omega(r)\) sostituendo semplicemente \(r=r(\ell)\). Questa composizione è continua ma non differenziabile in \(\ell=0\), poiché \(d\omega/dr\sim\Delta^{-1/2}\). La continuazione liscia usa invece l'integrale orientato sulla coordinata firmata:
\[
\boxed{
\Omega(\ell)=6J_{\rm ADM}\int_\ell^{+\infty}
\frac{d\lambda}
{(\lambda^2+r_0^2)^{3/2}
\sqrt{\lambda^2+r_0^2-a^2}}.}
\]
Di conseguenza
\[
\boxed{
\Omega'(\ell)=
-\frac{6J_{\rm ADM}}
{(\ell^2+r_0^2)^{3/2}
\sqrt{\ell^2+r_0^2-a^2}}.}
\]
Questa derivata è finita anche alla gola:
\[
\Omega'(0)=-\frac{6J_{\rm ADM}}
{r_0^3\sqrt{r_0^2-a^2}}.
\]

La funzione \(\Omega\) è monotona (per \(J_{\rm ADM}>0\)), non dispari. Il suo valore alla gola è finito:
\[
\Omega(0)=6J_{\rm ADM}\int_0^\infty
\frac{d\lambda}
{(\lambda^2+r_0^2)^{3/2}
\sqrt{\lambda^2+r_0^2-a^2}}.
\]

## 4. I due frame asintotici e il twist relativo

Sul lato \(+\), per \(\ell\to+\infty\),
\[
\Omega(\ell)=\frac{2J_{\rm ADM}}{\ell^3}
+O(\ell^{-5})\longrightarrow0.
\]
Il frame \(\varphi_+=\varphi\) è quindi non rotante a quell'infinito.

Sul lato \(-\), ponendo \(R=-\ell\to+\infty\),
\[
\Omega(\ell)=\Omega_- -\frac{2J_{\rm ADM}}{R^3}
+O(R^{-5}),
\]
dove
\[
\boxed{
\Omega_-=6J_{\rm ADM}\int_{-\infty}^{+\infty}
\frac{d\lambda}
{(\lambda^2+r_0^2)^{3/2}
\sqrt{\lambda^2+r_0^2-a^2}}
=2\Omega(0).}
\]
Il frame non rotante del secondo infinito è
\[
\varphi_-=\varphi-\Omega_-t.
\]
Per \(0<|a|<r_0\), indicando con \(\mathbf K(k)\) ed \(\mathbf E(k)\) gli integrali ellittici completi e \(k=a/r_0\), la quadratura si scrive anche
\[
\boxed{\Omega_-=
\frac{12J_{\rm ADM}}{r_0a^2}
\left[\mathbf K(k)-\mathbf E(k)\right].}
\]
Il limite sferico è finito:
\[
\lim_{a\to0}\Omega_-=\frac{3\pi J_{\rm ADM}}{r_0^3}.
\]
Pertanto i due frame asintotici non sono simultaneamente non rotanti nella stessa coordinata angolare globale quando \(J_{\rm ADM}\ne0\). La velocità angolare relativa è \(\Omega_-\).

Questo è il risultato geometrico più utile per il settore PSU–Anti-Twin: la rotazione relativa è codificata dal twist tra i frame asintotici, non da una funzione imposta a mano come dispari rispetto alla gola.

## 5. Relazione esatta con il precedente limite Ellis

Per \(a=0\), l'equazione della funzione firmata si riduce a
\[
\Omega'(\ell)=-\frac{6J_{\rm ADM}}{(\ell^2+r_0^2)^2}.
\]
Questa è la stessa equazione differenziale del profilo Ellis lineare già studiato, a meno della convenzione sul segno della costante d'integrazione. La differenza fra le due formulazioni era la scelta della costante additiva:
- il profilo Ellis era normalizzato con \(\omega(0)=0\), risultando dispari e con due valori asintotici opposti;
- il profilo Kerr-like è normalizzato con \(\Omega(+\infty)=0\), risultando con un offset \(\Omega_-\) all'altro infinito.

Quindi il calcolo Ellis non va cancellato: è il limite sferico \(a=0\) dell'equazione rotazionale firmata, ma non contiene l'oblateness né la nuova geometria angolare. Va corretta l'interpretazione della normalizzazione e del matching dei frame.

## 6. Gola, regolarità e sorgente

Nel range \(|a|<r_0\),
\[
r^2(0)=r_0^2-a^2>0,\qquad
\Sigma_\ell(0,\chi)=r_0^2-a^2(1-\chi^2)>0.
\]
La metrica spaziale è regolare alla gola. Il raggio equatoriale proprio è
\[
\rho_{\rm eq}(\ell)=\sqrt{\ell^2+r_0^2},
\]
con minimo \(r_0\) a \(\ell=0\), indipendentemente da \(a\). La gola obliqua ha area
\[
A_{\rm th}=2\pi r_0\int_{-1}^{1}
\sqrt{r_0^2-a^2(1-\chi^2)}\,d\chi.
\]
La sorgente che sostiene questa geometria è ricostruita dal tensore di Einstein come fluido anisotropo effettivo. Il lavoro di riferimento non fornisce una lagrangiana microscopica della materia. Non è quindi corretto identificarla né con il campo fantasma Ellis né con la materia fisica PSU senza una derivazione ulteriore.

## 7. Implicazioni per PSU–Anti-Twin e Q6

Si può ora formulare il confronto a due fogli senza fissare arbitrariamente la parità:
1. usare \(\ell\) come coordinata propria firmata comune;
2. fissare una sola volta l'orientamento globale di \(\varphi\);
3. definire i frame inerziali locali \(\varphi_+\) e \(\varphi_-\) ai due infiniti;
4. misurare il twist \(\Omega_-\) fra questi frame;
5. confrontare il segno del momento angolare Komar misurato con le normali uscenti dei due end, distinguendo la convenzione di orientazione dalla rotazione fisica.

Non si deve porre automaticamente \(\omega_+=-\omega_-\) in una coordinata globale: la soluzione Kerr-like liscia ha \(\Omega'(\ell)\) di segno costante e una funzione \(\Omega(\ell)\) monotona. La rappresentazione come due profili locali può avere segni differenti solo dopo aver dichiarato l'eventuale inversione dell'orientamento angolare sul secondo foglio.

La proiezione Q6 resta successiva. La geometria continua fornisce ora superfici oblate e il campo \(\Omega(\ell)\), ma manca ancora la mappa verificata
\[
\mathcal I:T\times T\longrightarrow
\{\text{campi continui o loro coefficienti armonici}\}.
\]
Solo dopo averla costruita si calcolano separatamente i settori \(1+7+7+49\), mantenendo espliciti i 49 modi misti. Nessun valore di \(\kappa_{49}\) è dedotto in questa nota.

## 8. Cosa è stabilito e cosa resta aperto

**DERIVATO NEL MODELLO KERR-LIKE CITATO**
- \(\mathcal K=r^2+a^2\) e quadratura esatta di \(\omega(r)\) nel sottospazio di ansatz specificato.
- Estensione liscia con coordinata firmata \(\ell\) e profilo \(\Omega(\ell)\).
- Regolarità della gola per \(|a|<r_0\), e twist asintotico \(\Omega_-\).
- Indipendenza dei parametri \(a\) e \(J_{\rm ADM}\).

**DA VERIFICARE PER IL PSU**
- Identificazione della sorgente anisotropa effettiva con un modello microscopico PSU.
- Matching dinamico dei due fogli e orientamento delle cariche Komar ai due infiniti.
- Stabilità e perturbazioni non stazionarie.
- Mappa continua→Q6 e risposta nei 49 modi misti.
- Settore di backreaction ulteriore se si cambia l'ansatz o si accoppia una materia PSU diversa.

**Non chiamare questa famiglia “Kerr nel vuoto”: è una soluzione wormhole Kerr-like/Teo con sorgente anisotropa ricostruita.**
