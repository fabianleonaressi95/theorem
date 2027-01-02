# GEOM-NARESSI-01N — Modulo di permutazione di grado cinque e componente di augmentazione

## 1. Punto di partenza

Il dossier 01M costruisce esattamente l'azione fedele di
\[
A_5 \cong 2I/\{\pm1\}
\]
sui cinque sottogruppi coniugati \(2T\leq 2I\), equivalenti ai cinque stabilizzatori
\(A_4\leq A_5\). Il dossier 01N studia la rappresentazione lineare associata,
senza attribuire arbitrariamente i cinque oggetti a cinque vertici del 600-celle.

## 2. Modulo di permutazione

Sia \(\mathcal T=\{T_1,\ldots,T_5\}\) l'insieme dei cinque sottogruppi.
L'azione induce
\[
\rho:A_5\longrightarrow S_5.
\]
Sul modulo razionale con base \(e_1,\ldots,e_5\), si ottiene \(V=\mathbb Q^5\).
La retta costante \(L=\mathbb Q(e_1+\cdots+e_5)\) è invariante. Anche
\[
W=\{(x_1,\ldots,x_5)\in\mathbb Q^5:\sum_i x_i=0\}
\]
è invariante, e in caratteristica zero
\[
\boxed{V=L\oplus W,\qquad \dim W=4.}
\]

## 3. Carattere e irriducibilità

Le 60 permutazioni esatte hanno distribuzione degli ordini:
\(1,15,20,24\) elementi rispettivamente di ordine \(1,2,3,5\).
I numeri di punti fissi nell'azione su cinque oggetti sono rispettivamente
\(5,1,2,0\). Separando le due classi di ordine cinque (12 elementi ciascuna),
il carattere di permutazione è
\[
\chi_V=(5,1,2,0,0).
\]
Sottraendo il carattere banale:
\[
\chi_W=(4,0,1,-1,-1).
\]
Il prodotto scalare dei caratteri è
\[
\langle\chi_W,\chi_W\rangle
=\frac{1}{60}(16+0+20+12+12)=1.
\]
Pertanto \(W_\mathbb C\) è irriducibile; ne segue che \(W\) è irriducibile
anche su \(\mathbb Q\).

## 4. Certificato computazionale

Il file \`audits/t038_a5_augmentation_module.py\` importa il modello T037, che
riutilizza il modello quaternionico T035. L'audit riceve le 60 permutazioni
esatte, ricostruisce ordini e numeri di punti fissi, verifica le molteplicità
\(1,15,20,12,12\) e calcola il prodotto scalare con aritmetica razionale esatta.
Il file T037 è aggiornato solo per esporre la lista delle permutazioni già
verificate: la costruzione dei cinque sottogruppi non viene cambiata.

## 5. Portata e limiti

**EXACT_CERTIFICATE**: decomposizione \(\mathbb Q^5=\mathbf1\oplus W_4\) e
irriducibilità assoluta della componente di augmentazione, subordinatamente al
superamento CI.

**OPEN**: identificare \(W_4\) con una struttura geometrica canonica specifica
del 600-celle (sottospazio di coordinate, sistema di celle, assi o simplici).
La sola dimensione quattro e l'azione di \(A_5\) non bastano a stabilire tale
identificazione.

## 6. Riproducibilità

Eseguire: \`python audits/t038_a5_augmentation_module.py\`.

Questa PR è draft e non viene merged.
