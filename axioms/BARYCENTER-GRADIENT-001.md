# BARYCENTER-GRADIENT-001 — Legge di risposta del baricentro al gradiente

- **ID**: `BARYCENTER-GRADIENT-001`
- **Tipo**: teorema di analisi/probabilità sotto ipotesi esplicite
- **Stato**: SPECIFIED — identità variazionale esatta; espansione locale condizionata
- **Prerequisiti**: spazio affine euclideo finito-dimensionale, misura di massa/probabilità, momento secondo finito; per la versione potenziale, integrabilità e derivabilità sotto il segno d'integrale.
- **Collegamento fondazionale**: `AX-POINT-001` fornisce solo esistenza di un punto; non implica spazio affine, misura, gradiente o baricentro.

## 1. Baricentro e annullamento del primo momento

Sia \(\mu\) una misura positiva finita su \(\mathbb R^n\), con massa totale
\[
M=\int d\mu>0
\]
e primo momento finito. Il baricentro è
\[
b=\frac1M\int x\,d\mu(x).
\]
Per definizione,
\[
\boxed{\int (x-b)\,d\mu(x)=0.}
\]
Se \(\mu\) è una distribuzione di massa, questa è la condizione di annullamento del momento primo rispetto a \(b\). Il baricentro è un punto geometrico dello spazio affine, non necessariamente una particella materiale.

## 2. Legge esatta gradiente–baricentro: risposta a un potenziale

Normalizziamo \(\mu\) a probabilità e indichiamo con \(X\) la variabile posizione. Sia \(\Phi\) un potenziale scalare e introduciamo la famiglia di misure inclinate
\[
d\mu_\varepsilon(x)=
\frac{e^{-\varepsilon\Phi(x)}}{Z(\varepsilon)}d\mu(x),
\qquad
Z(\varepsilon)=\int e^{-\varepsilon\Phi}\,d\mu.
\]
Sia \(b_\varepsilon=\mathbb E_\varepsilon[X]\) il baricentro della distribuzione inclinata e \(b=b_0\). Se la derivazione sotto l'integrale è lecita e le covarianze sono finite, allora
\[
\boxed{
\left.\frac{d b_\varepsilon}{d\varepsilon}\right|_{\varepsilon=0}
=-\operatorname{Cov}(X,\Phi(X)).
}
\]
Questa identità è esatta al primo ordine nella variazione del parametro \(\varepsilon\). La covarianza è vettoriale:
\[
\operatorname{Cov}(X,\Phi)
=\mathbb E[(X-b)(\Phi(X)-\mathbb E\Phi)].
\]

## 3. Forma locale in termini del gradiente

Sia \(\Sigma=\mathbb E[(X-b)(X-b)^T]\) la matrice di covarianza. Se il potenziale è affine,
\[
\Phi(x)=\Phi(b)+g\cdot(x-b),
\qquad g=\nabla\Phi,
\]
allora
\[
\operatorname{Cov}(X,\Phi(X))=\Sigma g
\]
e quindi
\[
\boxed{
\left.\frac{d b_\varepsilon}{d\varepsilon}\right|_0
=-\Sigma\nabla\Phi.
}
\]
Per un potenziale regolare non affine, la stessa espressione è il termine lineare locale; i termini successivi dipendono da Hessiana, momenti centrali di ordine superiore e regolarità/integrabilità. Non si dichiara un'identità esatta globale senza tali ipotesi.

**Interpretazione**: la risposta del baricentro non dipende soltanto dal gradiente, ma anche dalla geometria della distribuzione tramite \(\Sigma\). Nelle direzioni con maggiore dispersione, la risposta lineare può essere maggiore. Se \(\Sigma\) è singolare, alcune direzioni non producono spostamento al primo ordine.

## 4. Legge del centro di massa in un campo di accelerazione

Per una distribuzione di massa totale \(M\), con accelerazione locale \(a(x,t)\), la legge di Newton integrata dà
\[
\boxed{
M\ddot b(t)=\int a(x,t)\,d\mu(x)
}
\]
quando \(\mu\) è la distribuzione di massa e le forze considerate sono rappresentate dall'accelerazione locale; eventuali forze interne si cancellano nella risultante totale sotto le usuali ipotesi di azione-reazione. Se \(a(x,t)\) è uniforme, \(\ddot b=a\). Se \(a=-\nabla\Phi\), allora
\[
\ddot b=-\frac1M\int\nabla\Phi(x)\,d\mu(x).
\]
Per un gradiente affine, la media coincide con il gradiente valutato in \(b\). In campi non uniformi compaiono correzioni dipendenti dall'estensione e dai momenti della distribuzione.

## 5. Gradiente medio: espansione attorno al baricentro

Per \(\Phi\in C^3\), con integrabilità sufficiente del resto di Taylor,
\[
\mathbb E[\nabla\Phi(X)]
=\nabla\Phi(b)
+\frac12\,\mathbb E\!\left[D^3\Phi(b)[X-b,X-b,\cdot]\right]
+\text{resto}.
\]
In particolare, se \(\nabla\Phi\) è affine, il termine correttivo è nullo e
\[
\boxed{\mathbb E[\nabla\Phi(X)]=\nabla\Phi(b).}
\]
Per potenziali non quadratici non si deve confondere il gradiente medio con il gradiente al baricentro.

## 6. Stato epistemico e limiti

- **PROVED (identità analitica)**: annullamento del primo momento al baricentro.
- **PROVED (sotto ipotesi di derivabilità/integrabilità)**: derivata del baricentro inclinato uguale a \(-\operatorname{Cov}(X,\Phi(X))\).
- **PROVED (potenziale affine)**: risposta lineare \(-\Sigma\nabla\Phi\).
- **CONDITIONAL**: approssimazione locale per potenziali non affini; richiede controllo del resto e dei momenti.
- **NON CONSEGUENZA di AX-POINT-001**: la legge richiede una struttura affine, una misura, un campo scalare e un'operazione di gradiente.
- **Cautela fisica**: l'inclinazione esponenziale è una famiglia matematica di misure (ad esempio un modello di pesatura); non significa che ogni distribuzione materiale si ridistribuisca automaticamente secondo \(e^{-\varepsilon\Phi}\). La legge del centro di massa è invece una conseguenza della dinamica di Newton sotto le ipotesi indicate.

## 7. Test minimi per il motore

1. Verificare numericamente/razionalmente \(\int(x-b)d\mu=0\) su distribuzioni finite.
2. Per una distribuzione finita, confrontare la derivata numerica di \(b_\varepsilon\) con \(-\operatorname{Cov}(X,\Phi(X))\).
3. Per \(\Phi(x)=g\cdot x+c\), verificare \(b'_0=-\Sigma g\).
4. Per gradiente affine, verificare \(\mathbb E[\nabla\Phi(X)]=\nabla\Phi(b)\).
5. Separare i test **EXACT** (aritmetica razionale) dai test **NUMERIC** (differenze finite e campi non lineari).

## Collegamenti

- Fondazione: `axioms/AX-POINT-001.md`
- Roadmap delle estensioni: `axioms/EXTENSIONS.md`
- La legge non modifica AX-POINT-001 e non retrodata metrica o gradiente al livello fondazionale.
