# Q6 — ricostruzione continua XYZ contro quantizzazione a zone

## Domanda

La coppia binoculare Q6 \((z_L,z_R)\in T\times T\) conserva abbastanza informazione per ricostruire univocamente la posizione tridimensionale? Il test separa la geometria stereoscopica continua dalla successiva quantizzazione in otto zone per occhio.

## 1. Geometria e inversione continua

Si usano due camere pinhole ideali, assi paralleli e focale normalizzata \(f=1\), con centri
\[
E_L=(-B/2,H,0),\qquad E_R=(B/2,H,0),
\]
dove \(B=0.065\,\mathrm m\), \(H=1.6\,\mathrm m\). Per un target \(P=(X,Y,Z)\), \(Z>0\):
\[
u_L=\tan\alpha_L=\frac{X+B/2}{Z},\qquad
u_R=\tan\alpha_R=\frac{X-B/2}{Z}.
\]
Quindi
\[
d=u_L-u_R=\frac BZ,\quad
Z=\frac Bd,\quad
X=\frac Z2(u_L+u_R).
\]
Le elevazioni forniscono due stime indipendenti dell'altezza:
\[
Y_L=H+\tan\beta_L\sqrt{(X+B/2)^2+Z^2},
\]
\[
Y_R=H+\tan\beta_R\sqrt{(X-B/2)^2+Z^2},\qquad
Y=(Y_L+Y_R)/2.
\]
Con calibrazione esatta e senza rumore, questa inversione ricostruisce \(XYZ\).

## 2. Quantizzatore mantenuto

Si riutilizzano senza modifica le tre soglie della mappa corretta nella PR #1384:
\[
E=(0.1683587180,\ 0.3273259596,\ 0.5339159713)\ \mathrm{rad}.
\]
Per ciascun occhio:
\[
b_e=\operatorname{searchsorted}(E,|\alpha_e|),\qquad
z_e=2b_e+\mathbf1_{\beta_e\geq0}.
\]
Le otto etichette sono in corrispondenza biunivoca con otto vertici \(T\simeq\mathbb F_2^3\). Ma la funzione dalle coordinate angolari continue alle etichette è necessariamente molti-a-uno: ogni zona copre un intervallo angolare, non un singolo raggio.

## 3. Sweep tridimensionale

Griglia deterministica:
- \(X\): 17 valori fra −0,4 e +0,4 m;
- \(Y\): 11 valori fra 1,1 e 2,1 m;
- \(Z\): 15 valori fra 0,5 e 4 m;
- totale: 2.805 target.

Risultato numerico:
- 20 coppie di zone distinte raggiunte su 64;
- tutte le 20 coppie raggiunte hanno collisioni fra più target;
- la coppia più popolata contiene 1.086 target della griglia.

Testimone esplicito: i due punti
\[
P_A=(-0.05,2.1,0.5)\ \mathrm m,\qquad
P_B=(0.4,1.6,4.0)\ \mathrm m
\]
producono entrambi la coppia di zone \((1,1)\), pur essendo separati da circa \(3.564\) m. Quindi la mappa quantizzata non è iniettiva rispetto a \(XYZ\).

L'inversione delle angolazioni continue ha errore assoluto massimo inferiore a \(10^{-14}\) m nel test numerico; la discrepanza fra le due stime verticali è dell'ordine della precisione floating-point.

## 4. Conseguenza per Q6

Il risultato non smentisce la decomposizione \(64=1+7+7+49\). Stabilisce un confine più preciso:
- la triangolazione continua calibrata ricostruisce \(XYZ\);
- la codifica \(T\times T\) classifica coppie di zone;
- la quantizzazione elimina informazione metrica e non consente da sola l'inversione univoca di \(XYZ\).

Il settore 49 può contenere correlazioni binoculari fini, ma non va identificato automaticamente con la profondità tridimensionale. Per misurare quanta informazione sopravvive occorre definire un prior sugli stimoli 3D e un modello di rumore, quindi confrontare \(I(P;(\alpha_L,\beta_L,\alpha_R,\beta_R))\) con \(I(P;(z_L,z_R))\).

## 5. Status

- **EXACT_CERTIFICATE:** formule di triangolazione pinhole e biiezione astratta delle otto etichette con \(\mathbb F_2^3\).
- **NUMERIC:** sweep dei 2.805 target e test delle collisioni.
- **FALSE_NONINJECTIVE:** ricostruzione XYZ univoca dalla sola coppia di zone.
- **OPEN:** modello fisiologico, prior realistico, rumore, MI 3D e ruolo fisico dei 49 modi misti.

Riproduzione: \`python scripts/audit_q6_continuous_xyz_vs_zones.py\`.
