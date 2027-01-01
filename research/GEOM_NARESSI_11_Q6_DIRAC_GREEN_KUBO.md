# GEOM-NARESSI-11 — Delta di Dirac, Green discreto e legge Green–Kubo su Q6

**Stato:** identità finite-graph esatte; specializzazione OU esatta sotto ipotesi; collegamento al Green–Kubo fisico generale e ai settori GEOM-NARESSI ancora condizionale/aperto.  
**Dipendenze concettuali:** PR #419 (Green/Jitterbug e gradienti di Dirichlet), PR #1941 (legge Green–Kubo incrociata), PR #1981 (ponte Poincaré–Dirichlet–Green–Kubo, ora integrato in \`main\`).

## 1. Oggetto e convenzioni

Sia
\[
Q_6=(\mathbb Z_2)^6,\qquad |V|=64,\qquad |E|=192,
\]
con Laplaciano combinatorio positivo
\[
L=6I-A(Q_6).
\]
Il nucleo di \(L\) è generato dalla funzione costante \(\mathbf1\). La delta discreta nel vertice \(p\) è la funzione
\[
\delta_p(x)=\begin{cases}1&x=p,\\0&x\ne p.\end{cases}
\]
Poiché una sorgente deve essere ortogonale al nucleo per l'equazione di Poisson, la sorgente centrata è
\[
\rho_p=\delta_p-\frac1{64}\mathbf1,\qquad \sum_x\rho_p(x)=0.
\]

Il Green canonico sul sottospazio a media nulla è il Moore–Penrose inverse
\[
G=L^\dagger,\qquad LG=GL=I-\frac1{64}\mathbf1\mathbf1^\top.
\]
La colonna \(G(\cdot,p)\) è l'unica soluzione a media nulla di
\[
\boxed{L\,G(\cdot,p)=\delta_p-\frac1{64}\mathbf1.}
\]

## 2. Spettro di Walsh e selezione delle basse frequenze

Per \(S\subseteq\{1,\ldots,6\}\), siano
\[
\chi_S(x)=(-1)^{\sum_{i\in S}x_i}.
\]
Allora
\[
L\chi_S=2|S|\chi_S,\qquad
\operatorname{mult}(2k)=\binom6k.
\]
Con coefficienti Walsh ortonormali, per ogni \(f\perp\mathbf1\):
\[
\mathcal E(f)=\langle f,Lf\rangle
=\sum_{S\ne\varnothing}2|S|\,|\widehat f(S)|^2,
\]
mentre
\[
\boxed{\langle f,Gf\rangle
=\sum_{S\ne\varnothing}\frac{|\widehat f(S)|^2}{2|S|}.}
\]
Il Green pesa quindi più fortemente le componenti a bassa frequenza; l'energia di Dirichlet pesa più fortemente quelle ad alta frequenza. È un confronto esatto per il Laplaciano combinatorio standard di Q6, non una legge universale per operatori deformati o generatori dinamici arbitrari.

## 3. Nucleo di Green esatto e dipendenza dalla distanza

Per \(d=d_H(x,p)\), l'invarianza per traslazioni e permutazioni delle coordinate implica
\[
G(x,p)=g(d).
\]
La formula spettrale è
\[
g(d)=\frac1{128}\sum_{k=1}^{6}\frac{K_k(d)}{k},
\]
dove \(K_k(d)\) sono i polinomi di Krawtchouk di ordine 6:
\[
K_k(d)=\sum_{j=0}^{k}(-1)^j
\binom dj\binom{6-d}{k-j}.
\]
La valutazione esatta dà:

| \(d\) | \(g(d)\) |
|---:|---:|
| 0 | \(1517/7680\) |
| 1 | \(257/7680\) |
| 2 | \(29/7680\) |
| 3 | \(-11/1536\) |
| 4 | \(-33/2560\) |
| 5 | \(-127/7680\) |
| 6 | \(-49/2560\) |

Lo script \`scripts/audit_naressi_11_q6_dirac_green_kubo.py\` ricostruisce questi sette valori con aritmetica razionale e verifica per tutti i 64 poli \(p\):
- simmetria e dipendenza dalla distanza di Hamming;
- media nulla di ogni colonna di \(G\);
- identità esatta \(LG(\cdot,p)=\delta_p-64^{-1}\mathbf1\);
- identità matriciale \(LG=I-64^{-1}\mathbf1\mathbf1^\top\).

In particolare,
\[
G(p,p)=\frac{1517}{7680}.
\]
Questo numero è la risposta Green statica alla sorgente puntuale centrata, con la normalizzazione indicata.

## 4. Specializzazione Green–Kubo: benchmark OU

Sul sottospazio a media nulla consideriamo il processo OU reversibile
\[
dX_t=-\gamma LX_t\,dt+\sqrt{2\gamma\sigma^2L}\,dW_t,
\qquad \gamma>0,
\]
con covarianza stazionaria \(\Sigma=\sigma^2I\) su tale sottospazio. Per un osservabile lineare \(J_b=b^\top X\), con \(b\perp\mathbf1\),
\[
C_b(t)=\mathbb E[J_b(t)J_b(0)]
=\sigma^2\langle b,e^{-\gamma Lt}b\rangle.
\]
Integrando il semigruppo sul sottospazio centrato:
\[
\boxed{\int_0^\infty C_b(t)\,dt
=\frac{\sigma^2}{\gamma}\langle b,L^\dagger b\rangle.}
\]
In coordinate Walsh:
\[
\int_0^\infty C_b(t)\,dt
=\frac{\sigma^2}{2\gamma}
\sum_{k=1}^{6}\frac{\|P_kb\|^2}{k}.
\]
Per la sorgente puntuale \(b=\rho_p\), la sua proiezione su ogni carattere non costante ha modulo Walsh fissato e si ottiene:
\[
\boxed{\int_0^\infty C_{\rho_p}(t)\,dt
=\frac{1517}{7680}\frac{\sigma^2}{\gamma}.}
\]
Questo è un certificato esatto del benchmark OU finito. Dipende dalla scelta del generatore \(-\gamma L\), dal rumore che rende \(\Sigma=\sigma^2I\) sullo spazio centrato e dalla corrente lineare scelta.

## 5. Non confondere il benchmark OU con la legge Green–Kubo generale

La legge incrociata già registrata in \`research/q6_green_kubo_triphase_h3/README.md\` (PR #1941) è
\[
C_{QJ}(t;a)=
\langle\delta I_Q(t)\,\delta I_J(0)\rangle_a,
\qquad
L_{QJ}(a)=\frac1{Vk_BT}\int_0^\infty C_{QJ}(t;a)\,dt.
\]
Per una dinamica stazionaria con generatore completo \(\mathscr L_a\), quando la rappresentazione semigruppo è valida:
\[
\widehat C_{QJ}(s;a)=
\left\langle\delta I_Q,
(s-\mathscr L_a)^{-1}\delta I_J
\right\rangle_{\mathrm{eq},a},
\]
e, se il limite/integrale a frequenza zero esiste,
\[
L_{QJ}(a)=\frac1{Vk_BT}
\lim_{s\downarrow0}
\left\langle\delta I_Q,
(s-\mathscr L_a)^{-1}\delta I_J
\right\rangle_{\mathrm{eq},a}.
\]
Qui il resolvente è quello del **generatore dinamico completo**. Non si può sostituire automaticamente con \(L_{Q_6}^\dagger\). La riduzione al Green di grafo è lecita solo dopo aver dimostrato che il generatore, sullo spazio osservabile pertinente, coincide con \(-\gamma L\) o è collegato ad esso da un intertwiner che preserva prodotto scalare, correnti e limite a frequenza zero.

## 6. Delta, Green e trasgressione: livelli distinti

La catena rigorosamente giustificata in questo dossier è
\[
\boxed{
\rho_p=\delta_p-64^{-1}\mathbf1
\ \xrightarrow{\ L^\dagger\ }\ 
G(\cdot,p)
\ \xrightarrow{\ \text{semigruppo OU}\ }\ 
\int_0^\infty C_{\rho_p}(t)\,dt.
}
\]
Sono tre oggetti distinti:
1. \(\rho_p\): sorgente locale (0-cochain centrato);
2. \(G\rho_p\): risposta statica globale;
3. l'integrale di correlazione: risposta dinamica Green–Kubo nel benchmark OU.

Nessuno di questi passaggi, da solo, è una trasgressione coomologica. Per parlare di trasgressione occorre costruire una fibratura o una successione spettrale e calcolare il differenziale che trasferisce una classe dalla fibra alla base. La delta può fornire un dato locale da cui partire, non sostituisce tale costruzione.

## 7. Collegamento con i dossier GEOM-NARESSI-09/10

Il dossier 09 individua un difetto numerico di aggregazione \(1.8237421308\) nella gauge e nell'azione sulle facce testate; sulle 42 incidenze l'equivarianza del differenziale è invece esatta. Il dossier 10 stabilisce che \(J(g)=g\oplus7\) è libero sui vertici ma ha otto 3-cubi setwise invarianti con centro fissato.

Questi dati suggeriscono test futuri, ma non autorizzano ancora a identificare:
- il difetto di aggregazione con una sorgente di Dirac;
- gli otto centri fissi con poli di una funzione di Green;
- il Green scalare standard con un Green deformato che accoppi i settori Anti-Twin/PSU.

Per fare tale identificazione occorre definire l'operatore (e il suo spazio: vertici, incidenze, facce o celle), la sorgente, le condizioni di bordo e l'azione di simmetria. Solo allora si può calcolare il Green relativo e verificare se i blocchi fra settori siano nulli o non nulli.

## 8. Registro epistemico

- **PROVED / EXACT_FINITE_GRAPH:** spettro di Walsh, molteplicità, pseudoinversa, formula di Krawtchouk e sette valori razionali del kernel.
- **EXACT_CERTIFICATE:** \(LG=I-64^{-1}\mathbf1\mathbf1^\top\), media nulla e equazione di Poisson per ogni delta centrata.
- **EXACT_WITH_HYPOTHESES:** identità Green–Kubo nel benchmark OU specificato.
- **EXISTING_MODEL LAW / CONDITIONAL:** legge Green–Kubo incrociata con resolvente del generatore completo, secondo PR #1941 e #1981.
- **OPEN:** identificazione del generatore fisico con il Laplaciano Q6 o riduzione mediante intertwiner.
- **OPEN:** Green deformato che accoppi Anti-Twin e PSU; identificazione del difetto polare con sorgente locale.
- **OPEN:** costruzione di una vera trasgressione coomologica a partire da classi locali e dai cappucci.

## 9. Riproducibilità e provenienza

Eseguire:
\`\`\`bash
python scripts/audit_naressi_11_q6_dirac_green_kubo.py
\`\`\`
Lo script usa soltanto la libreria standard Python e aritmetica \`fractions.Fraction\`.

Riferimenti interni:
- PR #419 — Q6 Green/Jitterbug, gradienti di Dirichlet e distinzione fra Green di grafo, risposta Neumann e Stokes.
- PR #1941 — legge Green–Kubo incrociata, resolvente causale e settori triphase.
- PR #1981 — ponte Poincaré–Dirichlet–Green–Kubo su Q6; integrato in \`main\`.
- GEOM-NARESSI-09 — risoluzione per incidenze e difetto di aggregazione.
- GEOM-NARESSI-10 — involuzione Anti-Twin e cappucci equivarianti.

Questo dossier non dichiara dimostrata l'uguaglianza Green–Kubo/Stokes, né una legge fisica universale, né la trasgressione coomologica.
