# Dossier 22 — Deformazione spettrale di Kaniadakis sul Laplaciano Dirac–Hodge–Cartan

Dipendenze: Dossier 19 (audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json) e Dossier 21 (bibliography/fano-q6-bbgn/21_stabilita_indice_gap_dirac_B7.md).
Script: scripts/audits/b7_kaniadakis_spectral_deformation.py
Output: audits/B7_KANIADAKIS_SPECTRAL_DEFORMATION.json

## 1. Separazione dei parametri

Si distinguono rigorosamente:
- κ_BBGN: parametro della famiglia concreta A_(α,κ) già studiata nei Dossier 19–21;
- κ_K: parametro della funzione esponenziale di Kaniadakis introdotta qui.

Non si assume alcuna identificazione fra i due parametri. L'audit numerico prende i valori singolari del Dossier 19 come input e applica a ciascuno una griglia indipendente di valori κ_K.

## 2. Definizione e teorema di preservazione del nucleo (PROVED)

Sia A:R^42→R^46 una mappa lineare di rango pieno e sia
H=AA^T ∈ Sym_46(R).
Allora H≥0, rank(H)=42 e dim ker(H)=4.

Per κ_K>0, si definisce
exp_(κ_K)(x)=exp(arsinh(κ_K x)/κ_K),
e per κ_K=0 si pone exp_0(x)=e^x. Per t>0, definiamo mediante calcolo funzionale spettrale
G_(κ_K,t)(H)=I_46-exp_(κ_K)(-tH).

**Teorema.** Per ogni κ_K≥0 e t>0,
ker G_(κ_K,t)(H)=ker H, rank G_(κ_K,t)(H)=rank H=42.

**Dimostrazione.** Poiché H è reale simmetrica e semidefinita positiva, esiste una base ortonormale di autovettori con autovalori λ≥0. Sul relativo autovettore,
G_(κ_K,t)(H)v=[1-exp_(κ_K)(-tλ)]v.
Si ha exp_(κ_K)(0)=1. Inoltre, per x>0, 0<exp_(κ_K)(-x)<1 (incluso il limite ordinario κ_K=0). Il moltiplicatore spettrale è dunque zero esattamente quando λ=0, ed è strettamente positivo quando λ>0. Ne seguono le due identità. QED.

In particolare, se il Dossier 19 certifica rank(A)=42, i quattro modi zero del cokernel di A, rappresentati da ker(AA^T), sono preservati esattamente da questa trasformazione. La conclusione per una famiglia concreta è condizionale al rango pieno della matrice in ciascun punto; il solo campionamento non prova il rango continuo.

## 3. Gap trasformato (PROVED)

Sia λ_1(H)>0 il minimo autovalore positivo di H. La monotonia stretta dell'esponenziale Kaniadakis implica
Δ_(κ_K,t)=1-exp_(κ_K)(-t λ_1(H))>0.
Per κ_K=0 si recupera Δ_(0,t)=1-e^(-t λ_1(H)).
Il gap trasformato è quindi positivo per ogni κ_K≥0, t>0, purché il rango di A sia 42. Non si afferma qui alcuna monotonia del gap rispetto a κ_K: essa non è necessaria per la preservazione del nucleo e non viene dedotta dal teorema.

## 4. Audit numerico indipendente (NUMERIC)

Lo script applica la funzione scalare
g_(κ_K,t)(λ)=1-exp_(κ_K)(-tλ)
ai minimi autovalori positivi λ_1=λ_min(A^T A) registrati nel Dossier 19. Gli autovalori positivi non nulli di A^T A e AA^T coincidono.

La griglia di κ_BBGN resta quella originaria del Dossier 19; la griglia κ_K∈{0,0.2,0.5,0.8} è indipendente. Si fissa t=1 per l'audit riproducibile. I risultati numerici non sono certificati di rango continuo né prove di monotonia rispetto a uno dei due parametri.

## 5. Limite strutturale: non è un semigruppo (PROVED)

Per κ_K≠0, in generale
exp_(κ_K)(x+y) ≠ exp_(κ_K)(x) exp_(κ_K)(y).
Di conseguenza t↦exp_(κ_K)(-tH) non è, in generale, un semigruppo rispetto alla somma ordinaria dei tempi. Il presente Dossier costruisce una trasformazione spettrale positiva che preserva il nucleo; non la identifica con il semigruppo del calore, né deduce proprietà di evoluzione temporale che richiederebbero un'analisi separata.

## 6. Relazione con torsione e difetto (OPEN)

La trasformazione G_(κ_K,t)(AA^T) agisce sullo spettro del Laplaciano rettangolare e preserva il suo nucleo sotto l'ipotesi di rango. Non modifica per definizione la composizione
R^(α,κ_BBGN)=D_1^(α,κ_BBGN)D_0^α
né identifica il difetto con la torsione di Cartan. Un eventuale legame quantitativo fra il gap trasformato e il difetto del Dossier 20 resta da studiare.

## 7. Stato epistemico

| Affermazione | Stato |
|---|---|
| ker G_(κ_K,t)(H)=ker H per H≥0 simmetrica | PROVED |
| Rango 42 e quattro modi zero per H=AA^T, se rank(A)=42 | PROVED |
| Positività della formula del gap trasformato | PROVED |
| Valori trasformati sui campioni del Dossier 19 | NUMERIC |
| Rango 42 continuo sull'intero intervallo di κ_BBGN | OPEN (Dossier 19–21) |
| Monotonia rispetto a κ_K o κ_BBGN | OPEN |
| Identità fra gap trasformato, torsione e difetto | OPEN |
| Proprietà di semigruppo per κ_K≠0 | In generale falsa |

**Conclusione.** Il ponte Kaniadakis–BBGN è rigoroso come trasformazione spettrale condizionata al rango: conserva esattamente i quattro modi zero e manda il primo autovalore positivo in un gap positivo esplicito. Non fornisce, da solo, una certificazione continua del rango della famiglia BBGN, una legge di monotonia o una nuova identità per la torsione.


## 8. Riferimenti

- Kaniadakis, G. and Scarfone, A. M. (2002), “A new one-parameter deformation of the exponential function”, *Physica A* 305, 69–75, DOI: 10.1016/S0378-4371(01)00642-2.
- Kaniadakis, G. (2013), “Theoretical Foundations and Mathematical Formalism of the Power-Law Tailed Statistical Distributions”, *Entropy* 15, 3983–4010, DOI: 10.3390/e15103983.
- Kaniadakis, G., Baldi, M. M. et al. (2020), “The κ-statistics approach to epidemiology”, *Scientific Reports* 10, 19949, DOI: 10.1038/s41598-020-76673-3. Applicazione statistica, non fonte della dimostrazione spettrale qui proposta.
- Baldi, M. M., Galuzzi, B. G., Messina, E. and Kaniadakis, G. (2026), “Classification methods based on κ-logistic models”, *Mathematics and Computers in Simulation* 240, 347–366, DOI: 10.1016/j.matcom.2025.07.001. Motivazione applicativa per la famiglia κ, non prova del teorema di preservazione del nucleo.
