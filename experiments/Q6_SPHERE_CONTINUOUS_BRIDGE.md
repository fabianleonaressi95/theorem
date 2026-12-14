# Q6: ponte discreto-continuo nella sfera

**Classificazione:** geometria elementare **EXACT**; controlli numerici **NUMERIC**; identificazione fisica con Q6/PSU–Anti-Twin **OPEN**.

## Principio geometrico

Il dominio continuo è la palla chiusa

\[
B_R=\{(x,y,z)\in\mathbb R^3:x^2+y^2+z^2\le R^2\}.
\]

Al suo interno esistono famiglie infinite di curve circolari ed ellittiche, parametrizzate continuamente.

Per un piano a distanza \(d\) dal centro, la sezione della **superficie** sferica è un cerchio di raggio

\[
r(d)=\sqrt{R^2-d^2},\qquad 0\le d\le R.
\]

Variando continuamente \(d\) si ottiene una famiglia continua di cerchi. La sezione piana della superficie sferica è sempre circolare; le ellissi entrano come curve ellittiche contenute nel volume oppure come proiezioni ortogonali di cerchi.

Un'ellisse interna può essere parametrizzata da

\[
e(t)=(a\cos t,b\sin t,z_0).
\]

È contenuta nella palla se e solo se

\[
\max(a,b)^2+z_0^2\le R^2.
\]

La proiezione ortogonale di un cerchio di raggio \(r\), su un piano inclinato di angolo \(\theta\), è un'ellisse con semiassi

\[
a=r,\qquad b=r\cos\theta.
\]

Queste famiglie hanno parametri reali continui: la loro infinità segue dalla parametrizzazione, non da una stima numerica.

## Rapporti di scala già adottati

Rapporto aureo:

\[
\phi=\frac{1+\sqrt5}{2},\qquad
\phi^2=\phi+1,\qquad
R_n=R_0\phi^{-n}.
\]

Superaurea (non confondere con la funzione digamma):

\[
s^3-s^2-1=0,\qquad
s=1.465571231876768\ldots
\]

e contrazione associata:

\[
q=s-1=s^{-2}.
\]

La seconda gerarchia di scala è quindi

\[
\widetilde R_n=R_0q^n.
\]

Le due successioni hanno estensioni continue canoniche (per parametro reale \(t\ge0\)):

\[
R_\phi(t)=R_0\phi^{-t},\qquad R_s(t)=R_0q^t.
\]

Per \(t=n\in\mathbb N\) si recuperano esattamente i livelli discreti. La continuità del parametro e la densità delle curve nella palla sono due aspetti complementari: la prima interpola le scale, la seconda fornisce la famiglia geometrica continua.

Le due gerarchie sono mantenute distinte: non si assume che \(q=1/\phi\), né che una sia derivata dall'altra.

## Vesica: formula esatta

Per due cerchi congruenti di raggio \(R\), con distanza fra i centri \(d\), la corda comune vale

\[
h(d)=2\sqrt{R^2-\frac{d^2}{4}}.
\]

Per \(d=R\):

\[
h(R)=\sqrt3R.
\]

L'area della lente comune è

\[
A(d)=2R^2\arccos\!\left(\frac{d}{2R}\right)
-\frac d2\sqrt{4R^2-d^2},
\]

e dunque

\[
A(R)=\left(\frac{2\pi}{3}-\frac{\sqrt3}{2}\right)R^2.
\]

La funzione normalizzata già usata per la corda è

\[
V(x)=\sqrt{1-\frac{x^2}{4}},
\qquad x=\frac dR.
\]

Con \(x_n=2\phi^{-n}\), segue

\[
V_n=\sqrt{1-\phi^{-2n}}.
\]

## Collegamento con Q6

Q6 mantiene il conteggio

\[
64=1+7+7+49.
\]

Il continuo non viene identificato con i 64 stati: la sfera fornisce il dominio geometrico, mentre Q6 fornisce una struttura discreta per organizzare configurazioni o campioni. Per affermare una corrispondenza canonica serve una mappa esplicita che preservi le strutture pertinenti (incidenza, simmetrie e, se richiesto, metrica).

Il blocco di coerenza \(7\times7=49\) del dimostratore a doppia fenditura resta un modulo distinto. Non è automaticamente la discretizzazione delle ellissi o delle intersezioni.

## Script riproducibile

~~~bash
python experiments/q6_sphere_continuous_bridge.py --check-only
python experiments/q6_sphere_continuous_bridge.py --output q6_sphere_continuous_bridge.png
~~~

I test verificano le identità di \(\phi\) e della superaurea, il raggio delle sezioni sferiche, la contenibilità delle ellissi, le formule della vesica e i rapporti delle due gerarchie. Il grafico mostra campioni finiti di famiglie continue.

## Registro delle affermazioni

- **EXACT:** formule delle sezioni circolari, ellissi interne, proiezioni ellittiche, gerarchia aurea, identità algebrica della superaurea, corda e area della vesica.
- **NUMERIC:** residui floating-point e grafici campionati.
- **OPEN:** mappa canonica fra i 64 stati Q6 e una famiglia scelta di curve; derivazione di dinamica quantistica, gravità o espansione cosmologica da queste geometrie.


## Vesica and spherical sections

For equal circles of radius \(R>0\), centre separation \(0<d\leq2R\), the common chord is \(L(d)=2\sqrt{R^2-d^2/4}\). A sphere of radius \(R\) cut at offset \(z=d/2\) has section radius \(r=\sqrt{R^2-d^2/4}\). Hence \(L(d)=2r\): the Vesica chord is exactly the diameter of that spherical section.

With \(x=d/R\), \(L/R=\sqrt{4-x^2}\). This is continuous and strictly decreasing for \(0<x\leq2\). Its image is \([0,2)\); the upper endpoint 2 is only the limit \(d\to0^+\), where the circles coincide and there is no distinguished common chord. At \(d=2R\) they are tangent and \(L=0\). The inverse is \(d=\sqrt{4R^2-L^2}\). Thus every normalized length below 2 is represented at fixed \(R\); varying \(R\) represents every nonnegative physical length. This is a continuous parametrization, not a finite straightedge-and-compass construction of every real.

The canonical Vesica is \(d=R\), giving \(L=\sqrt3R\). The golden sphere section has \(z=\pm R/\varphi\), \(r=R/\sqrt\varphi\), since \(1-\varphi^{-2}=\varphi^{-1}\). Its Vesica representative is \(d=2R/\varphi\), \(L=2R/\sqrt\varphi\). These are two parameter values in the same family, not the same configuration.

For the superaurea root \(\psi^3-\psi^2-1=0\), retain the repository convention \(q=\psi-1=\psi^{-2}\), not \(\psi^{-1}\). Set \(r(t)=R_0q^t=R_0\psi^{-2t}\) and \(z(t)=\pm\sqrt{R_0^2-r(t)^2}\). Then \(r(t)^2+z(t)^2=R_0^2\), and integer \(t=n\) gives the discrete scales \(R_0q^n\). The golden section occurs at \(t_*=\ln\varphi/(4\ln\psi)\), where \(r(t_*)=R_0/\sqrt\varphi\) and \(z(t_*)=\pm R_0/\varphi\). It is not an integer iterate.

The incidence matrix of \(A\mapsto AC,\ B\mapsto A,\ C\mapsto B\) is \(M=[[1,1,0],[0,0,1],[1,0,0]]\), with characteristic polynomial \(\lambda^3-\lambda^2-1\) and Perron root \(\psi\). The scalar interpolation uses \(q=\psi^{-2}\); no intertwiner from the full substitution matrix to circle configurations has yet been constructed.

For a spherical circle \(C(n,h)=\{x\in S^2:n\cdot x=h\}\), every rotation \(U\in SO(3)\) sends it to \(C(Un,h)\). Isotropic radial scaling changes \(h\) but not the normal direction, so it commutes with every rotation, in particular with \(I\subset SO(3)\) and \(P_5\in I\), where \(P_5^5=I\). This proves equivariance of the isotropic scale family, not an identification of \(M\) with \(P_5\).

**Status:** EXACT for the chord/section identity, continuous range, inverse, golden section and scale crossing, and rotational equivariance; NUMERIC for floating-point audits and plots; OPEN for a geometric representation of the full substitution matrix, a nontrivial coupling with icosahedral rotation, and any physical or fine-structure-constant derivation.


## Foundational programme

The Vesica/sphere identities in this file are now placed in the wider axiomatic narrative from the distinguished point and Euclidean construction rules through the continuous spherical family, icosahedral symmetry, Q6 and testable football hypotheses. See [POINT_TO_SPHERE_TO_FOOTBALL_PROGRAM](../foundations/POINT_TO_SPHERE_TO_FOOTBALL_PROGRAM.md). That document keeps the exact geometric results separate from the open discrete/continuous and football-dynamics hypotheses.
