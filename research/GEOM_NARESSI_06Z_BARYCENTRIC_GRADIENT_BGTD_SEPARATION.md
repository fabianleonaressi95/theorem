# GEOM-NARESSI-06Z — Baricentro, gradiente e connessione BGTD: separazione dei dati

## Scopo

Questo dossier verifica il ponte proposto fra BARYCENTER-GRADIENT-001, T378 e la connessione BGTD di T386.5. La conclusione è una distinzione matematica: la legge di suscettibilità baricentrica non determina, da sola, una connessione sui frame delle facce.

## 1. I tre oggetti non sono lo stesso dato

Siano (x_F\in\mathbb R^3) i 14 baricentri delle facce di B7, fissati dall'embedding. La legge BARYCENTER-GRADIENT-001 assegna probabilità
\[
p_F(\tau)=\frac{a_F e^{\tau g\cdot x_F}}{\sum_G a_G e^{\tau g\cdot x_G}},
\qquad
c(\tau)=\sum_F p_F(\tau)x_F,
\]
e dimostra
\[
c'(\tau)=\Sigma(\tau)g.
\]
Questa è una variazione della media statistica della distribuzione dei landmark. Non è una variazione delle posizioni (x_F).

In T386.5, invece, il frame (E_F=(e_F^1,e_F^2)) è costruito dalla geometria orientata del triangolo (F=(p_0,p_1,p_2)):
\[
e_F^1=\frac{p_1-p_0}{\|p_1-p_0\|},\qquad
n_F=\frac{(p_1-p_0)\times(p_2-p_0)}
{\|(p_1-p_0)\times(p_2-p_0)\|},\qquad
e_F^2=n_F\times e_F^1.
\]
Per embedding fisso, questi frame sono costanti rispetto a \(\tau\). Pertanto
\[
\frac{dE_F}{d\tau}=0.
\]
La connessione BGTD \(\alpha^{LC}_{FG}\) è calcolata da hinge unfolding, aree duali, angoli, difetti di curvatura e frame orientati. Non è la derivata di (c(\tau)).

## 2. Conseguenza: il ponte automatico è falso senza dati aggiuntivi

Non esiste una mappa canonica già specificata
\[
c(\tau)\longmapsto E_F(\tau)
\]
nel contenuto di BARYCENTER-GRADIENT-001 o T378. Quindi non è lecito dedurre una velocità angolare dei frame, né identificare tale velocità con \(\alpha^{LC}_{FG}\).

La distinzione non nega una possibile costruzione accoppiata. Dice che essa richiede una nuova definizione, e non segue dalla sola identità \(c'=\Sigma g\).

## 3. Controllo esatto sui dati di T378

Per la bipiramide regolare con apici \((0,0,\pm h)\), raggio equatoriale \(R\), e
\[
\rho=\frac{2R\cos(\pi/7)}3,
\]
i 14 centroidi facciali sono
\[
x_i^\pm=(\rho\cos\phi_i,\rho\sin\phi_i,\pm h/3).
\]
A tilt nullo, la covarianza globale è
\[
\Sigma_{14}(0)=\operatorname{diag}\left(
\frac{2R^2\cos^2(\pi/7)}9,
\frac{2R^2\cos^2(\pi/7)}9,
\frac{h^2}9
\right).
\]
Questa matrice determina la risposta del baricentro globale, non una connessione fra facce.

Per la stella di un vertice equatoriale, nel frame radiale-tangenziale-verticale, T378 dà
\[
\Sigma_{v_i}(0)=\operatorname{diag}\left(
0,\frac{R^2\sin^2(2\pi/7)}9,\frac{h^2}9
\right).
\]
Anche questa è una suscettibilità di landmark locali; non coincide con la matrice di trasporto BGTD.

## 4. Controprova concettuale: stesso gradiente, connessione invariata

Fissati embedding, orientazioni e triangolazione, si può variare \(g\) arbitrariamente nella famiglia esponenziale. I pesi \(p_F(\tau)\), il baricentro \(c(\tau)\) e la covarianza \(\Sigma(\tau)\) cambiano; i triangoli, i frame \(E_F\), gli angoli hinge e i dati BGTD di T386.5 restano identici, perché il loro algoritmo non usa \(g\) né i pesi esponenziali.

Dunque la mappa dai dati di suscettibilità alla connessione non è determinata: lo stesso dato BGTD è compatibile con molte traiettorie baricentriche, e la stessa traiettoria baricentrica non seleziona univocamente una connessione.

## 5. Estensione corretta da studiare

Per costruire un accoppiamento non arbitrario occorre specificare almeno:

1. **Landmark e misura:** globale 14-facce o stelle locali, con pesi iniziali dichiarati.
2. **Campo:** \(g\) come vettore in \(\mathbb R^3\), oppure campo variabile sui vertici/facce; le due scelte non sono equivalenti.
3. **Mappa di frame:** una regola geometrica esplicita \(\mathcal F\) che trasformi i dati perturbati in frame ortonormali, con equivarianza euclidea e comportamento sotto cambio di gauge.
4. **Trasporto:** una regola per confrontare i frame di facce adiacenti, da cui estrarre una 1-forma angolare \(\alpha^{bar}\).
5. **Legge di confronto:** una proposizione verificabile, ad esempio \(\alpha^{bar}-\alpha^{LC}=\delta\chi\) (equivalenza di gauge) oppure una formula di difetto esplicita.

Una scelta possibile, ma da dichiarare come nuova struttura, è deformare le coordinate dei landmark con un campo vettoriale \(X_F(\tau)\), ricalcolare i frame dai triangoli deformati e poi applicare BGTD all'embedding deformato. In quel caso si studia la derivata della connessione rispetto alla deformazione geometrica, non la sola derivata del baricentro statistico.

## 6. Stato epistemico

- **PROVED:** \(c'=\Sigma g\) per la famiglia esponenziale finita.
- **PROVED:** per l'embedding fisso, i frame geometrici T386.5 sono indipendenti da \(\tau\), quindi \(E'_F=0\).
- **PROVED:** la sola legge di suscettibilità non determina una connessione BGTD dipendente dal gradiente.
- **EXACT_CONSTRUCTION:** le covarianze globali e locali di T378.
- **OPEN:** definire un accoppiamento naturale mediante una deformazione geometrica dei landmark e dimostrare equivarianza, gauge-covarianza e relazione con BGTD.
- **OPEN:** ogni conseguenza su olonomie, \(C_3\), \(S_3\), Fano–Cartan.

## Riferimenti interni

- `axioms/BARYCENTER-GRADIENT-001.md`
- `research/fano_heptagonal_bipyramid/T378_barycentric_gradient_susceptibility.md`
- `research/q6_cartan_teleparallelism/T386_1_heptagonal_bipyramid_BGTD_calibration.md`
- `research/q6_cartan_teleparallelism/T386_5_bgtd_connection_spectrum.md`

Questo dossier corregge l'interpretazione del ponte: non afferma che la geometria baricentrica sia irrilevante, ma impedisce di confondere la media dei landmark con i frame e il trasporto della connessione discreta.
