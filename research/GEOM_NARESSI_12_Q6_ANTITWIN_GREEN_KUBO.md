# GEOM-NARESSI-12 — Green–Kubo delle coppie Anti-Twin \(g,Jg\)

**Scopo.** Calcolare esattamente la risposta Green delle coppie generate dall'involuzione sui vertici
\[
J(g)=g\oplus7=g\oplus(1,1,1,0,0,0)
\]
e separare le sorgenti pari e dispari sotto \(J\). Questo dossier lavora sul grafo Q6 e sul suo spazio delle funzioni sui vertici. Non afferma che \(J\) agisca liberamente sull'intero complesso cubicale: il dossier 10 ha già certificato otto 3-cubi setwise invarianti con centro fissato.

## 1. Geometria delle coppie

La distanza di Hamming tra \(g\) e \(Jg\) è sempre 3. L'involuzione è libera sui vertici e produce 32 coppie non ordinate. Essa è una traslazione del gruppo \((\mathbb Z_2)^6\), quindi commuta con il Laplaciano combinatorio
\[
L=6I-A(Q_6).
\]
Il Green \(G=L^\dagger\) commuta pertanto con la permutazione \(U_Jf=f\circ J\).

**Terminologia:** chiamiamo queste *coppie J-paired* o *coppie Anti-Twin nel senso del progetto*. Non sono anti-twins del grafo semplice nel senso standard: il test negativo del dossier 10 resta valido.

## 2. Sorgenti pari e dispari

Per una coppia \(\{g,Jg\}\), definiamo
\[
\rho_-(g)=\delta_g-\delta_{Jg},
\qquad
\rho_+(g)=\delta_g+\delta_{Jg}-\frac1{32}\mathbf1.
\]
Entrambe hanno media nulla e
\[
U_J\rho_-=-\rho_-,
\qquad U_J\rho_+=+\rho_+.
\]
Poiché \(GL=LG\) e \(UG=GU\), anche le risposte sono rispettivamente dispari e pari:
\[
U_JG\rho_\pm=\pm G\rho_\pm.
\]
Questo è un risultato esatto per il Green standard di Q6. Non implica un accoppiamento fra i due settori: al contrario, la simmetria li separa.

## 3. Energie Green esatte

Dal dossier 11:
\[
g(0)=\frac{1517}{7680},\qquad
g(3)=-\frac{11}{1536}=-\frac{55}{7680}.
\]
Quindi, indipendentemente dal vertice \(g\):
\[
\begin{aligned}
\langle\rho_-,G\rho_-\rangle
&=2(g(0)-g(3))\\
&=\boxed{\frac{131}{320}},
\\[4pt]
\langle\rho_+,G\rho_+\rangle
&=2(g(0)+g(3))\\
&=\boxed{\frac{731}{1920}}.
\end{aligned}
\]
La prima quantità è anche la resistenza effettiva tra due vertici di Q6 a distanza 3, con la convenzione del Laplaciano combinatorio unitario. La seconda è la risposta alla sorgente simmetrica centrata della coppia.

Le due energie sono positive e distinte. La loro differenza non va interpretata come una nuova costante universale: dipende dal grafo, dalla distanza 3 e dalla normalizzazione di \(L\).

## 4. Walsh: selezione esatta per parità

Per il carattere di Walsh
\[
\chi_S(x)=(-1)^{\sum_{i\in S}x_i},
\]
si ha
\[
\chi_S(Jx)=(-1)^{|S\cap\{1,2,3\}|}\chi_S(x).
\]
Il settore \(J\)-pari contiene i caratteri con \(|S\cap\{1,2,3\}|\) pari; quello \(J\)-dispari quelli con intersezione dispari. Il Laplaciano e il Green sono diagonali nella base di Walsh e quindi preservano entrambi i settori.

Per ogni coppia, \(\rho_+\) ha supporto spettrale solo nel settore pari e \(\rho_-\) solo nel settore dispari. Le energie precedenti sono pertanto due risposte spettrali disgiunte, non un termine misto.

## 5. Green–Kubo nel benchmark OU

Per lo stesso OU reversibile del dossier 11,
\[
dX_t=-\gamma LX_t\,dt+\sqrt{2\gamma\sigma^2L}\,dW_t,
\]
e per osservabile lineare \(J_b=b^\top X\):
\[
\int_0^\infty \mathbb E[J_b(t)J_b(0)]\,dt
=\frac{\sigma^2}{\gamma}\langle b,Gb\rangle.
\]
Perciò:
\[
\boxed{
\mathcal K_-=\frac{\sigma^2}{\gamma}\frac{131}{320},
\qquad
\mathcal K_+=\frac{\sigma^2}{\gamma}\frac{731}{1920}.
}
\]
Le due risposte sono separate dalla simmetria \(J\). Nel Green standard non c'è un blocco misto \(J\)-pari/\(J\)-dispari:
\[
\langle\rho_+,G\rho_-\rangle=0.
\]
La stessa ortogonalità vale per la correlazione OU a ogni tempo, perché il semigruppo \(e^{-\gamma Lt}\) commuta con \(U_J\).

## 6. Conseguenza per l'ipotesi Anti-Twin/PSU

Il risultato è in parte negativo ma utile: il Green ipercubico standard non genera da sé un accoppiamento fra i due settori definiti da \(J\). Esso li distingue e li propaga separatamente. Se l'ipotesi del progetto richiede un accoppiamento non nullo, occorre una struttura ulteriore: Laplaciano pesato/deformato, connessione sui fibre, generatore non invariante sotto \(J\), oppure un osservabile che non rispetti la separazione.

Questo non contraddice il peso delle basse frequenze: ciascun settore ha la propria distribuzione sulle frequenze Walsh e il Green pesa ogni componente con \(1/(2|S|)\). La separazione per simmetria e il filtro in frequenza sono proprietà simultanee.

## 7. Registro epistemico

- **EXACT_CERTIFICATE:** \(J\) è una traslazione libera sui vertici, commuta con \(L\) e con \(G\).
- **EXACT_CERTIFICATE:** \(\rho_-\) è \(J\)-dispari e \(\rho_+\) è \(J\)-pari; le risposte Green conservano la parità.
- **EXACT_RATIONAL:** energie \(131/320\) e \(731/1920\), verificate per tutte le 32 coppie.
- **EXACT_WITH_HYPOTHESES:** valori Green–Kubo nel benchmark OU del dossier 11.
- **OPEN:** accoppiamento Anti-Twin/PSU per un operatore deformato o un generatore dinamico fisico; occorre specificare l'operatore e verificare se rompe o conserva \(J\).
- **OPEN:** interpretazione coomologica o trasgressiva delle sorgenti e dei cappucci; non è dedotta dalle sole energie Green.

## 8. Audit

Eseguire:
\`\`\`bash
python scripts/audit_naressi_12_q6_antitwin_green_kubo.py
\`\`\`
Lo script usa soltanto la libreria standard Python e \`fractions.Fraction\`; verifica le 32 coppie, le parità \(J\), i valori energetici e l'ortogonalità incrociata.
