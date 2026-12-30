# Sollevamento binoculare dei campi associativi Citti–Sarti con gate di Panum

## 1. Conservare il modello monoculare del 2022

Lo stato corticale di Citti–Sarti è p=(x1,x2,theta) in SE(2), con
\[
X_1=\cos\theta\,\partial_{x_1}+\sin\theta\,\partial_{x_2},
\qquad X_2=\partial_\theta,\qquad FP=X_1+X_2^2.
\]
Il lavoro costruisce una soluzione fondamentale positiva e generalmente non simmetrica Gamma(p,q), poi usa
\[
K_{CS}(p,q)=\Gamma(p,q)+\Gamma(q,p).
\]
Conserviamo separatamente questo kernel monoculare per ciascun occhio: non lo sostituiamo con un kernel gaussiano generico.

## 2. Stato binoculare appaiato

Scriviamo
\[
p_L=(x_L,y_L,\theta_L)\in SE(2)_L,\quad
p_R=(x_R,y_R,\theta_R)\in SE(2)_R.
\]
Lo stato appaiato è P=(p_L,p_R) in SE(2)_L x SE(2)_R, corredato dalla disparità angolare
\[
\delta(P)=(\alpha_L-\alpha_R,\beta_L-\beta_R).
\]
Le coordinate e le orientazioni provengono dalle carte retiniche dei due occhi. Non imponiamo theta_L=theta_R: la corrispondenza dipende dal differenziale delle due proiezioni e dalla geometria epipolare.

## 3. Kernel binoculare proposto

Per una matrice di covarianza definita positiva Sigma, poniamo
\[
W_\Sigma(\delta)=\exp(-\tfrac12\delta^T\Sigma^{-1}\delta).
\]
Dato il kernel Citti–Sarti monoculare per ciascun occhio, definiamo la proposta
\[
K_{bin}(P,Q)=K^L_{CS}(p_L,q_L)K^R_{CS}(p_R,q_R)
\sqrt{W_\Sigma(\delta(P))W_\Sigma(\delta(Q))}.
\]
Il gate agisce su entrambi gli estremi dell'associazione. Se i kernel monoculari sono non negativi e simmetrici, il kernel appaiato è non negativo e simmetrico. Questa è una nuova proposta di accoppiamento, non un'equazione dell'articolo del 2022.

La forma simmetrica agli estremi preserva la simmetria sotto P<->Q. Lo scambio degli occhi manda delta in -delta e lascia invariato il gate gaussiano centrato. Sotto una rotazione delle coordinate angolari R, la covarianza deve trasformarsi come Sigma -> R Sigma R^T.

## 4. Il trasporto delle orientazioni resta da derivare

Il kernel proposto controlla la disparità posizionale, ma non risolve ancora la corrispondenza delle orientazioni. Serve il Jacobiano locale delle mappe che portano un piano tangente comune della scena nelle due carte angolari. Esso trasporta una retta tangente non orientata (o un vettore orientato) nelle due orientazioni retiniche. Solo dopo si può definire un disaccordo angolare. Uguagliare theta_L e theta_R senza questo trasporto sarebbe ingiustificato.

## 5. Relazione con Pascal, Vieth–Müller e Panum

- Vieth–Müller individua il luogo ideale di disparità nulla nella geometria simmetrica.
- Panum introduce una tolleranza finita attorno alla corrispondenza binoculare; Sigma va calibrata, non assunta universale.
- Pascal vincola sei punti esatti proiettati su una conica; non determina da solo fusione binoculare o associazione corticale.
- Citti–Sarti fornisce il meccanismo monoculare di associazione orientata. Il kernel appaiato è una possibile interfaccia con la disparità.

## 6. Stato epistemico

- PROVED (algebra condizionale): per kernel monoculari non negativi e simmetrici, il kernel appaiato è non negativo e simmetrico; il gate Mahalanobis è invariante allo scambio degli occhi e covariante al cambio simultaneo di coordinate e covarianza.
- NUMERIC: l'audit verifica limiti, simmetria, scambio oculare ed equivarianza della covarianza su casi di test.
- PROPOSAL: il prodotto con gate agli estremi è un accoppiamento binoculare candidato, non parte del modello Citti–Sarti 2022.
- OPEN: trasporto delle orientazioni da ottica calibrata, coordinate retiniche/corticali, stima di Sigma, ben-posta dinamica binoculare e validazione psicofisica.

File aggiunti: script di audit, test unitari e questo dossier.
