# Q6 — proiettori spettrali adattati per l'algebra multiquadratica

**Risultato:** dopo estensione scalare reale, l'algebra tensoriale
\(K\otimes_{\mathbb Q}K\), con
\(K=\mathbb Q(\sqrt2,\sqrt3,\sqrt5)\), ammette una decomposizione
\(1+7+7+49\) invariante per tutta l'algebra di moltiplicazione.
La costruzione è esatta, ma dipende dalla scelta di un embedding reale di
riferimento in ciascun fattore. Non è la decomposizione uniforme basata su
\(J=\frac18\mathbf1\mathbf1^T\), e non è ancora una decomposizione
\(\mathbb Q\)-razionale del reticolo originario Q6.

## 1. Diagonalizzazione tramite gli otto embedding reali

\(K/\mathbb Q\) è totalmente reale e Galois, con gruppo
\((\mathbb Z/2)^3\). Indichiamo con
\(b_S=\sqrt{d_S}\) la base indicizzata dai sottoinsiemi
\(S\subseteq\{2,3,5\}\), dove \(d_S\) è il prodotto dei primi in \(S\).
L'ordine a maschere usato dallo script è
\[
1,\sqrt2,\sqrt3,\sqrt6,\sqrt5,\sqrt{10},\sqrt{15},\sqrt{30}.
\]

Gli embedding sono indicizzati da \(g\in(\mathbb Z/2)^3\). La matrice
esatta degli embedding è
\[
E_{g,S}=(-1)^{|g\cap S|}\sqrt{d_S},\qquad
E^{-1}=\operatorname{diag}\!\left(\frac1{8d_S}\right)E^T.
\]
Per ogni \(a\in K\), la matrice di moltiplicazione \(L_a\) soddisfa
\[
E L_a E^{-1}
=\operatorname{diag}(g(a))_{g\in(\mathbb Z/2)^3}.
\]
Lo script verifica questa identità esattamente per \(\sqrt2,\sqrt3,\sqrt5\)
e \(\varphi=(1+\sqrt5)/2\). Poiché questi elementi generano l'algebra,
la diagonalizzazione vale per ogni \(a\in K\).

## 2. Proiettori adattati

Sia \(D_0=\operatorname{diag}(1,0,\ldots,0)\) il selettore di un embedding
reale fissato e \(D_1=I-D_0\). Definiamo
\[
A_0=E^{-1}D_0E,\qquad A_1=E^{-1}D_1E.
\]
Allora \(A_0,A_1\) sono idempotenti complementari di rango 1 e 7.
Sul prodotto tensoriale:
\[
\begin{aligned}
P_0&=A_0\otimes A_0, &\operatorname{rank}P_0&=1,\\
P_L&=A_1\otimes A_0, &\operatorname{rank}P_L&=7,\\
P_R&=A_0\otimes A_1, &\operatorname{rank}P_R&=7,\\
P_M&=A_1\otimes A_1, &\operatorname{rank}P_M&=49.
\end{aligned}
\]
La somma è l'identità e i quattro proiettori sono a due a due ortogonali
nella metrica ottenuta tirando indietro la metrica euclidea sulle coordinate
dei 64 embedding reali.

In coordinate di embedding, \(E\otimes E\) diagonalizza simultaneamente
\(L_a\otimes I\) e \(I\otimes L_b\) per ogni \(a,b\in K\).
I proiettori sono selettori diagonali in quelle coordinate; quindi
\[
[P_i,L_a\otimes I]=[P_i,I\otimes L_b]=0
\]
per ogni settore \(i\in\{0,L,R,M\}\). Questo include l'intero settore
misto di dimensione 49: non viene eliminato né ridotto.

## 3. Che cosa abbiamo risolto — e che cosa no

- **Risolto esattamente:** esiste una decomposizione reale spettrale
  \(1+7+7+49\) invariante sotto tutta l'algebra di moltiplicazione
  \(K\otimes K\).
- **Non canonico:** la scelta dell'embedding privilegiato in ciascun fattore
  è una scelta di riferimento; cambiarla permuta i blocchi.
- **Non equivalente ai proiettori uniformi precedenti:** i nuovi \(A_0,A_1\)
  non sono \(J,Q\). Il precedente test negativo per \(J,Q\) resta valido.
- **Ancora aperto:** stabilire se questi proiettori discendano a proiettori
  \(\mathbb Q\)-razionali sul reticolo dei 64 coefficienti e se esista un
  intertwiner naturale con la specifica azione combinatoria Q6.
- **Ancora aperto:** interpretazione ottica, fisiologica o fisica dei 49 modi.
  L'invarianza algebrica non dimostra che siano disparità binoculari o Moiré.

La distinzione tra decomposizione spettrale reale e struttura razionale è
essenziale: il certificato riguarda \(K\otimes_{\mathbb Q}\mathbb R\) e
il suo prodotto tensoriale reale, non afferma una nuova identità canonica
tra il campo e il grafo Q6.

## 4. Stato

| Affermazione | Stato |
|---|---|
| Diagonalizzazione reale simultanea dell'algebra di moltiplicazione | EXACT_CERTIFICATE |
| Proiettori spettrali di rango 1, 7, 7, 49 | EXACT_CERTIFICATE |
| Commutazione con ogni moltiplicazione nei due fattori, dopo estensione reale | EXACT_CERTIFICATE |
| Proiettori razionali sul reticolo Q6 originale | OPEN |
| Identificazione canonica con i proiettori uniformi \(J,Q\) | FALSE |
| Significato ottico/fisico dei 49 modi | OPEN |

## 5. Riferimento metodologico

La diagonalizzazione usa gli embedding reali del campo multiquadratico; la
costruzione è distinta dalla media di Reynolds, che proietta invece operatori
nel commutante di un'azione di gruppo finito. Per il quadro generale del
commutante e della media di Reynolds, vedere
[Reynolds Operator — Wolfram MathWorld](https://mathworld.wolfram.com/ReynoldsOperator.html)
e *Exploiting group symmetry in semidefinite programming*
(la definizione del commutante e l'operatore medio sono esposti nella fonte
[qui](https://pure.uvt.nl/ws/files/1026710/Exploiting1.pdf#page=7)).
