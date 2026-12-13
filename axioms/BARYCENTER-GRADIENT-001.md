# BARYCENTER-GRADIENT-001 — Legge dei landmark: gradiente e baricentro

- **ID**: \`BARYCENTER-GRADIENT-001\`
- **Tipo**: identità esatta per una famiglia esponenziale discreta; estensione continua sotto ipotesi d'integrabilità.
- **Stato**: SPECIFIED; identità analitica esatta, non ancora kernel-checked.
- **Prerequisiti**: landmark \(v_i\in\mathbb R^n\), pesi iniziali \(a_i>0\), gradiente \(g\in\mathbb R^n\).
- **Collegamento fondazionale**: AX-POINT-001 non implica coordinate, pesi, gradiente o baricentro; questi sono strutture aggiunte.

## 1. Legge originale gradiente–baricentro

Per landmark \(v_1,\ldots,v_N\) e pesi iniziali \(a_i>0\), definiamo
\[
p_i(\tau)=\frac{a_i e^{\tau\,g\cdot v_i}}
{\sum_j a_j e^{\tau\,g\cdot v_j}},
\qquad
c(\tau)=\sum_i p_i(\tau)v_i.
\]
La matrice di covarianza pesata è
\[
\Sigma(\tau)=\sum_i p_i(\tau)
(v_i-c(\tau))(v_i-c(\tau))^T.
\]
Allora vale l'identità esatta
\[
\boxed{\frac{dc}{d\tau}=\Sigma(\tau)g.}
\]
Questa è la legge da preservare: il gradiente modifica i pesi dei landmark e la covarianza geometrica determina direzione e ampiezza della risposta del baricentro.

### Dimostrazione

Ponendo \(Z(\tau)=\sum_j a_j e^{\tau g\cdot v_j}\), si ha
\[
\frac{dp_i}{d\tau}=p_i\,g\cdot(v_i-c).
\]
Pertanto
\[
\frac{dc}{d\tau}
=\sum_i v_i\frac{dp_i}{d\tau}
=\sum_i p_i v_i\big(g\cdot(v_i-c)\big)
=\left[\sum_i p_i(v_i-c)(v_i-c)^T\right]g
=\Sigma g.
\]
La dimostrazione è algebrica e vale per ogni insieme finito di landmark e ogni \(\tau\in\mathbb R\).

## 2. Struttura generatrice: funzione di partizione

Con parametro vettoriale \(\theta\), definiamo
\[
Z(\theta)=\sum_i a_i e^{\theta\cdot v_i},
\qquad
p_i(\theta)=\frac{a_i e^{\theta\cdot v_i}}{Z(\theta)}.
\]
Allora
\[
\boxed{\nabla_\theta\log Z(\theta)=c(\theta)},
\qquad
\boxed{\nabla_\theta^2\log Z(\theta)=\Sigma(\theta)}.
\]
In particolare
\[
g^T\Sigma g=\operatorname{Var}_{p}(g\cdot v)\geq0.
\]
La matrice \(\Sigma\) definisce l'ellissoide di dispersione dei landmark e governa la suscettibilità del baricentro al gradiente.

## 3. Caso continuo

Per una misura di riferimento positiva \(d\mu(v)\), con funzione di partizione finita e momenti sufficienti,
\[
Z(\theta)=\int e^{\theta\cdot v}\,d\mu(v),\quad
c(\theta)=\nabla_\theta\log Z(\theta),\quad
\Sigma(\theta)=\nabla_\theta^2\log Z(\theta).
\]
Dove le derivate sotto il segno d'integrale sono giustificate,
\[
\frac{d}{d\tau}c(\tau g)=\Sigma(\tau g)g.
\]
Questa è l'estensione continua della stessa legge, non una legge diversa.

## 4. Applicazione fisica di riferimento: il Sole

Adottiamo il **Sole** come sistema fisico di riferimento per la distribuzione di massa e per il campo gravitazionale.

- I landmark \(v_i\) rappresentano punti/campioni della struttura solare (per esempio celle di un modello radiale o punti di una discretizzazione), espressi rispetto a un'origine dichiarata.
- I pesi \(a_i\) rappresentano pesi di riferimento: masse delle celle oppure pesi osservativi, a seconda del modello.
- Il vettore \(g\) rappresenta il gradiente efficace del potenziale/campo scelto nel modello. La convenzione di segno va dichiarata: se si usa il gradiente del potenziale gravitazionale \(\nabla\Phi_\odot\), l'accelerazione gravitazionale è \(-\nabla\Phi_\odot\).
- Il baricentro pesato \(c(\tau)\) descrive la risposta della distribuzione di landmark alla riponderazione esponenziale; la legge \(\dot c=\Sigma g\) ne dà la variazione esatta.

**Distinzione fisica essenziale**: il baricentro di massa reale del Sole è \(b_\odot=M_\odot^{-1}\int x\,dm\). La legge \(\dot c=\Sigma g\) descrive invece il baricentro della distribuzione riponderata. Non afferma che la massa solare si ridistribuisca automaticamente secondo \(e^{\tau g\cdot v}\), né che il centro di massa del Sole si sposti per il solo fatto di calcolare il gradiente. Per modellare una risposta materiale reale servono equazioni costitutive/dinamiche e condizioni al contorno.

Per una distribuzione solare idealmente sferica e isolata, il gradiente del suo potenziale è radiale e si annulla al centro per simmetria; non va confuso il gradiente locale con un gradiente uniforme applicato a tutti i landmark. Un gradiente esterno o una perturbazione di marea costituisce un'applicazione distinta, da modellare esplicitamente.

## 5. Collegamento geometrico e Jitterbug

La catena operativa è:
\[
\text{landmark}\longrightarrow\Sigma
\longrightarrow\text{ellissoide di dispersione}
\longrightarrow\Sigma g
\longrightarrow\text{spostamento del baricentro}.
\]
Il confronto con la geometria Jitterbug/Vesica/Q6 può essere condotto confrontando covarianze e mappe tra configurazioni. In particolare, la relazione proposta
\[
D\psi\,\Sigma_0 g\stackrel{?}{=}\Sigma_7D\psi g
\]
resta una condizione da verificare per la mappa \(\psi\), non un'identità assunta.

## 6. Stato epistemico e test

- **PROVED (esatto)**: \(\dot c=\Sigma g\) per un numero finito di landmark e pesi esponenziali normalizzati.
- **PROVED (esatto)**: \(\nabla\log Z=c\), \(\nabla^2\log Z=\Sigma\).
- **PROVED (esatto)**: \(g^T\Sigma g\geq0\).
- **CONDITIONAL**: versione continua, sotto ipotesi di finitezza e derivabilità della funzione di partizione.
- **MODEL-DEPENDENT**: interpretazione dei landmark e dei pesi come campioni della struttura solare.
- **OPEN**: identificare la risposta dei landmark riponderati con una redistribuzione fisica della massa solare; richiede un modello dinamico aggiuntivo.

Test minimi:
1. derivata analitica \(\dot c\) contro \(\Sigma g\) su landmark razionali;
2. identità gradiente/Hessiana di \(\log Z\);
3. positività semidefinita di \(\Sigma\);
4. covarianza della legge sotto traslazioni dell'origine;
5. caso solare sfericamente simmetrico e caso perturbato da gradiente esterno, mantenuti separati;
6. confronto geometrico tra landmark Jitterbug/Vesica/Q6, senza assumere la dualità come già dimostrata.

## Collegamenti

- Fondazione: \`axioms/AX-POINT-001.md\`
- Roadmap: \`axioms/EXTENSIONS.md\`
- L'assioma del punto resta invariato; la legge usa strutture geometriche e analitiche esplicite.
