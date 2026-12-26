# Dossier 23 — Deformazione di Kaniadakis dell'operatore rettangolare: nucleo, immagine e indice

Dipendenze: Dossier 19 (audit di rango e valori singolari) e Dossier 22 (funzione spettrale di Kaniadakis).
Script: scripts/audits/b7_kaniadakis_rectangular_operator.py
Output: audits/B7_KANIADAKIS_RECTANGULAR_OPERATOR.json

## 1. Costruzione

Sia A:R^42→R^46 una matrice reale di rango pieno per colonne. Poniamo B=A^T A, dunque B è definita positiva e invertibile. La decomposizione polare è
A=U B^(1/2),
dove U:R^42→R^46 è un'isometria sullo spazio immagine di A, cioè U^T U=I_42.

Per κ_K≥0, t>0, definiamo
g_(κ_K,t)(λ)=1-exp_(κ_K)(-tλ),
A_(κ_K,t)=U g_(κ_K,t)(B)^(1/2).
Il calcolo funzionale è applicato alla matrice simmetrica positiva B. Per ogni λ>0, 0<g_(κ_K,t)(λ)<1.

## 2. Teorema di preservazione di nucleo, immagine e indice (PROVED)

Per ogni κ_K≥0 e t>0:
ker A_(κ_K,t)=ker A={0},
im A_(κ_K,t)=im A,
e quindi
rank A_(κ_K,t)=42, dim ker A_(κ_K,t)^T=4, ind(A_(κ_K,t)^T)=4.

Dimostrazione. Sia v_j una base ortonormale di autovettori di B, con autovalori λ_j>0. Allora
A_(κ_K,t)v_j=sqrt(g_(κ_K,t)(λ_j)) Uv_j.
Poiché U è isometria e g_(κ_K,t)(λ_j)>0, questi 42 vettori sono non nulli e ortogonali. Ne segue che A_(κ_K,t) è iniettiva e ha rango 42. Inoltre i vettori Uv_j generano esattamente im U=im A, per cui l'immagine è invariata. Il nucleo del trasposto è l'ortogonale dell'immagine, dunque è invariato e ha dimensione 46-42=4. La formula dell'indice segue. QED.

La costruzione è una deformazione spettrale dell'operatore rettangolare, non un'affermazione che la famiglia originaria A_(α,κ_BBGN) sia di rango pieno per ogni valore continuo del parametro. Essa parte da una matrice A già verificata di rango 42.

## 3. Spettro e gap (PROVED)

Poiché
A_(κ_K,t)^T A_(κ_K,t)=g_(κ_K,t)(A^T A),
le singolarità della matrice deformata sono
sigma_tilde_j=sqrt(1-exp_(κ_K)(-t sigma_j(A)^2)).
In particolare, il gap singolare è
sigma_tilde_min=sqrt(1-exp_(κ_K)(-t sigma_min(A)^2))>0.
Per κ_K=0 si ottiene il limite esponenziale ordinario. La trasformazione comprime le singolarità positive in (0,1), ma non ne annulla nessuna e non altera i sottospazi immagine e nucleo.

## 4. Audit riproducibile (NUMERIC)

Lo script legge le dieci coppie (κ_BBGN, lambda_min(A^T A)) per ciascuna delle due scansioni del Dossier 19. Per ogni campione calcola la nuova singolarità minima per κ_K∈{0,0.2,0.5,0.8}, con t=1. I parametri κ_BBGN e κ_K restano indipendenti.

L'audit controlla positività e intervallo (0,1) dei gap trasformati. Questi sono controlli numerici sui campioni, mentre la preservazione di rango, immagine e indice è il teorema generale precedente.

## 5. Relazione con Dossier 20 (OPEN)

La costruzione trasforma A tramite la sua decomposizione polare. Non trasforma automaticamente separatamente D_0 e D_1, né implica che il difetto D_1D_0 sia preservato o annullato. Non identifica inoltre il difetto con la torsione di Cartan. Un'estensione coerente alla coppia (D_0,D_1), con controllo della composizione, resta un problema distinto.

## 6. Stato epistemico

| Affermazione | Stato |
|---|---|
| Preservazione di nucleo, immagine e rango per la deformazione polare | PROVED |
| Preservazione di dim ker A^T=4 e dell'indice +4 di A^T | PROVED |
| Formula esatta del gap singolare deformato | PROVED |
| Valori sui campioni Dossier 19 | NUMERIC |
| Rango continuo della famiglia originaria A_(α,κ_BBGN) | OPEN |
| Compatibilità con la composizione D_1D_0 e con la torsione | OPEN |

Conclusione. Il Dossier 22 forniva una trasformazione del Laplaciano. Il Dossier 23 rafforza il risultato: mediante la decomposizione polare, la deformazione Kaniadakis agisce direttamente sull'operatore rettangolare e conserva esattamente nucleo, immagine, rango e indice. La garanzia è matematica per ogni matrice di partenza a rango pieno; non sostituisce la certificazione del rango continuo della famiglia BBGN originaria.
