# Q6–D6: decomposizione Bochner–Weitzenböck per la visione binoculare

**Stato:** implementazione matematica e audit numerico in tolleranza floating-point. Nessuna validazione fisiologica.

## Scopo

Applichiamo al Laplaciano sheaf di rango due usato nel modello binoculare la decomposizione a blocchi di Guadagnuolo, Borgi, Thanou e Liò, *A Bochner Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*, arXiv:2610.28455.

Per un operatore simmetrico a blocchi (A=(A_{ij})), con blocchi (d\times d), la costruzione è

\[
B_{ij}=A_{ij}\quad(i\ne j),\qquad
B_{ii}=\sum_{j\ne i}\sqrt{A_{ij}A_{ij}^{\mathsf T}},\qquad
F=A-B.
\]

(B) è il termine di Bochner, positivo semidefinito; (F) è block-diagonal e costituisce il termine di Forman. L'identità (A=B+F) è verificata direttamente.

## Risultato strutturale per il nostro modello oculare attuale

Il Laplaciano Q6 esistente è un **connection Laplacian** costruito con trasporti ortogonali 2×2 di Levi-Civita. I suoi blocchi fuori diagonale sono, a segno vicino, matrici ortogonali. Per ogni tale blocco (A_{ij}),

\[
\sqrt{A_{ij}A_{ij}^{\mathsf T}}=I_2.
\]

Ogni vertice Q6 ha sei vicini, quindi (B_{ii}=6I_2=A_{ii}). Ne segue esattamente

\[
\boxed{F=0,\qquad B=A.}
\]

Non è una scoperta di curvatura binoculare nulla: è una conseguenza algebrica della scelta di una connessione ortogonale nel Laplaciano di grado zero. La curvatura di olonomia sulle facce può essere non nulla, ma non coincide con il termine di Forman (F) di questa decomposizione.

## Conseguenza per D6

Con la connessione sferica attuale, la decomposizione non aggiunge un profilo locale di Forman al benchmark: il termine è identicamente nullo. Per ottenere un (F) non banale occorre considerare un operatore sheaf più generale, per esempio mappe di restrizione apprese e non necessariamente ortogonali, oppure un Laplaciano cellulare di grado superiore. Queste estensioni devono essere stimate dai dati e confrontate con il connection baseline; non vanno introdotte artificialmente.

Il test sperimentale corretto sarà verificare se un Forman profile appreso predice o localizza errori di fusione/disparità su stimoli tenuti fuori, a parità di informazione, split e readout.

## Partizione Q6 e limiti

La partizione (64=1+7+7+49) resta intatta. L'audit presente verifica il Laplaciano sui 64 stalk vertex, non assegna ruoli fisiologici ai settori. Nessuna conclusione sui meccanismi retinici, corticali o sul modello di Panum è autorizzata da questo esperimento sintetico.

## Stato epistemico

| Affermazione | Stato |
|---|---|
| Formula a blocchi (A=B+F) implementata | EXACT_CERTIFICATE per la definizione implementata |
| (B\succeq0) | PROVED dalla costruzione; verificato numericamente |
| (F=0) per i connection Laplacian ortogonali Q6 attuali | PROVED dalla struttura; verificato numericamente |
| Curvatura di Forman non nulla nel modello oculare attuale | FALSO per questo operatore di grado zero |
| Vantaggio predittivo di una sheaf appresa non ortogonale | OPEN |
| Interpretazione fisiologica | OPEN; non testata |
