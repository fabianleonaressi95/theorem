# Q6 — dossier matematico e certificati matriciali

**Scopo.** Nota tecnica riproducibile per la discussione sul complesso cubico Q6, sulla decomposizione di Hodge, sui problemi di Lefschetz e sui due punti T216–T217. Il documento separa i fatti topologici, le identità matriciali e i risultati che richiedono ancora un audit autonomo.

## 1. Modello combinatorio e convenzioni

Sia Q6 il complesso cubico completo del 6-cubo e sia Q6^(2) il suo 2-scheletro. Un vertice è codificato da un intero v in {0,...,63}, con coordinate binarie v_i definite da v = somma_i v_i 2^(i-1). I vertici sono ordinati per codice intero crescente. Un k-cubo è indicizzato da (v,I), dove I è un sottoinsieme crescente di {1,...,6}, |I|=k, e v_i=0 per ogni i in I. Nelle matrici, gli indici delle coordinate sono implementati da 0 a 5, corrispondenti a i=1,...,6 in questa descrizione.

Orientazioni:
- vertice: orientazione positiva;
- spigolo (v,i): da v a v+e_i;
- quadrato (v,i,j), i<j: orientazione e_i wedge e_j;
- 3-cubo (v,i,j,k), i<j<k: orientazione e_i wedge e_j wedge e_k.

Le matrici CSV usano queste basi ordinate. Ogni riga corrisponde a una cella di dimensione superiore e ogni colonna a una cella di dimensione inferiore. La codifica implementativa è nu(v)=somma_i v_i 2^(i-1), quindi i vertici sono ordinati per codice intero crescente; gli indici Python 0,...,5 corrispondono alle coordinate matematiche 1,...,6.

## 2. Matrici di cobordo cubiche

Le matrici incluse sono:
- D0: C^0 -> C^1, dimensione 192 x 64;
- D1: C^1 -> C^2, dimensione 240 x 192;
- D2: C^2 -> C^3, dimensione 160 x 240.

Le formule riga per riga sono:

D0 f(v,i) = f(v+e_i) - f(v).

D1 alpha(v,i,j) = alpha(v+e_i,j) - alpha(v,j) - alpha(v+e_j,i) + alpha(v,i).

D2 beta(v,i,j,k) = [beta(v+e_i,j,k)-beta(v,j,k)] - [beta(v+e_j,i,k)-beta(v,i,k)] + [beta(v+e_k,i,j)-beta(v,i,j)].

In particolare, D1 D0 = 0 e D2 D1 = 0. Le dimensioni delle matrici sono certificate dalla costruzione combinatoria: 64 vertici, 192 spigoli, 240 quadrati, 160 cubi tridimensionali.

## 3. Topologia del 2-scheletro

Il 2-scheletro del 6-cubo è semplicemente connesso. La matrice D1 ha rango 129; dunque

b2(Q6^(2)) = dim ker(d^2) - dim im(D1)
           = 240 - 129 = 111,

dove d^2 è nullo perché nel 2-scheletro non vi sono 3-celle. Più precisamente, H2(Q6^(2); Z) è libero di rango 111 e non vi è torsione. Per il teorema di Hurewicz e Whitehead, Q6^(2) è omotopicamente equivalente a un bouquet di 111 sfere bidimensionali.

Nel complesso cubico completo, D2 ha rango 111 e pertanto

b2(Q6) = 240 - rank(D1) - rank(D2) = 240 - 129 - 111 = 0.

Questo distingue nettamente il 2-scheletro dal cubo completo: le 3-celle uccidono le 111 classi di H2 del 2-scheletro.

## 4. Hodge: enunciato generale e Laplaciani

Per ogni complesso finito di co-catene con prodotti scalari definiti positivi, l'operatore aggiunto delta esiste e vale la decomposizione ortogonale

C^k = im(d^{k-1}) orthogonal_sum ker(Delta_k) orthogonal_sum im(delta^{k+1}),

con ker(Delta_k) isomorfo a H^k. Non occorrono ipotesi di simplicialità, regolarità o shellability.

Con i prodotti scalari euclidei standard e le matrici sopra:

Delta_0 = D0^T D0,

Delta_1 = D0 D0^T + D1^T D1,

Delta_2^(2-skeleton) = D1 D1^T.

Per il complesso cubico completo:

Delta_2^(full) = D1 D1^T + D2^T D2.

Il termine D2^T D2 è precisamente il contributo delle 3-celle che manca nel 2-scheletro. Con prodotti scalari prodotto, i Laplaciani nei gradi 0 e 1 coincidono con quelli del prodotto completo T x T e si separano tensorialmente; non si deve estendere questa identificazione al grado 2 del 2-scheletro troncato.

## 5. Lefschetz: separazione dei contesti

Il 2-scheletro ha numeri di Betti b0=1, b1=0, b2=111 e non soddisfa la dualità di Poincaré di una varietà chiusa orientata. Non si afferma quindi Hard Lefschetz ordinario sulla sua coomologia.

I contesti pertinenti sono distinti:
1. coomologia d'intersezione, dopo aver specificato una struttura stratificata e le ipotesi necessarie;
2. teoremi di Lefschetz sui link delle facce;
3. il toro T6, che è una varietà compatta Kähler e per il quale vale il teorema classico.

### 5.1 Link barycentrici: stato del calcolo

Il calcolo esistente per gli anelli di faccia Artiniani barycentrici dei link della doppia cella cubica ha prodotto i seguenti vettori di Hilbert e ranghi delle mappe Lefschetz, esatti su Q:

| d | Hilbert vector | ranghi delle mappe |
|---|---|---|
| 0 | (1,1) | (1) |
| 1 | (1,2,1) | (1,2) |
| 2 | (1,5,5,1) | (1,5) |
| 3 | (1,12,22,12,1) | (1,12,22) |

Questi risultati riguardano il modello barycentrico effettivamente calcolato. Le dimensioni d=4,5 e le firme HR per gli anelli barycentrici effettivi restano OPEN. Un certificato su un modello ausiliario di cross-polytopo non viene trasferito automaticamente al modello barycentrico.

Codice e test preesistenti:
- src/q6_barycentric_link_lefschetz.py
- tests/test_q6_barycentric_link_lefschetz.py
- src/q6_toric_link_lefschetz.py
- tests/test_q6_toric_link_lefschetz.py

## 6. Certificati Hard Lefschetz per T6

Sia H*(T6;Q)=Lambda*(a1,...,a6) e sia

omega = a1 wedge a2 + a3 wedge a4 + a5 wedge a6.

Per k=0,1,2,3 si considera L^(3-k): H^k(T6) -> H^(6-k)(T6). Le basi sono i sottoinsiemi crescenti, in ordine lessicografico. Le matrici sono salvate nei CSV torus_L*_H*_to_H*.csv. Il generatore esporta inoltre Delta_0, Delta_1, il Laplaciano del 2-scheletro in grado 2 e quello del 3-scheletro in grado 2.

I certificati attesi, da verificare con lo script, sono:

| k | mappa | dimensione | rango | determinante |
|---|---|---:|---:|---:|
| 0 | L^3: H0 -> H6 | 1 x 1 | 1 | 6 |
| 1 | L^2: H1 -> H5 | 6 x 6 | 6 | 64 |
| 2 | L: H2 -> H4 | 15 x 15 | 15 | -2 |
| 3 | id: H3 -> H3 | 20 x 20 | 20 | 1 |

Questo è un certificato per T6 e non per il 2-scheletro Q6^(2).

## 7. T216: ortogonalità equivarante

La riduzione indicata per T216 è

H*_{G0}(T6; V6) ~= Hom_{G0}(V6, H*(T6; C)),

usando la semisemplicità in caratteristica zero e la autodualità delle rappresentazioni coinvolte. Il risultato di annullamento riportato da T216 è il punto di partenza; la presente PR non sostituisce né altera il certificato caratteriale esistente. Riferimenti:
- theorems/T216-v6-torus-orthogonality.md
- scripts/audit_q6_t216_v6_torus.py
- audits/Q6_T216_V6_TORUS.json

## 8. T217: correzione del segno esterno

Per una permutazione segnata g(a_i)=epsilon_i a_{sigma(i)}, l'azione su un bivettore è

g(a_i wedge a_j) = epsilon_i epsilon_j a_{sigma(i)} wedge a_{sigma(j)}.

Quando si riordina la coppia degli indici, va incluso il segno di antisimmetria:
a_{sigma(i)} wedge a_{sigma(j)}
= sgn(sigma(i),sigma(j)) a_min(sigma(i),sigma(j)) wedge a_max(sigma(i),sigma(j)).

La correzione comunicata nella discussione con Adiprasito è:
- in B3 x B3, stabilizzatore di omega_all = {+I,-I}, ordine 2, orbita di cardinalità 1152;
- in B6, stabilizzatore ciclico di ordine 12, generato da a1 -> a2 -> ... -> a6 -> -a1;
- il precedente ordine 144 era prodotto dall'omissione del segno esterno; 144 x 32 = 4608.

Questi valori sono registrati qui come CORREZIONE DA VERIFICARE con l'azione segnata completa; non sono marcati come certificato indipendente finché non viene aggiunto il test esaustivo della rappresentazione esterna.

## 9. Generazione automatica degli artefatti

La workflow GitHub Actions .github/workflows/q6-adiprasito-artifacts.yml rigenera le matrici, esegue il controllo esatto, assembla un bundle portabile e pubblica l'artefatto Q6-ADIPRASITO-MATRIX-ARTIFACTS. Il bundle contiene i CSV di incidenza, i quattro Laplaciani, le quattro matrici Lefschetz, exact_certificate.json, il generatore Python e le due note matematiche. L'artefatto è disponibile nella sezione Actions della PR, nella run della workflow.

La traduzione matematica dettagliata di ogni algoritmo Python è in docs/Q6_MATRIX_GENERATION_MATHEMATICAL_SPEC.md. Il codice è accompagnato da definizioni di basi, orientazioni, formule di cobordo, prodotto esterno con segno di Koszul e formule dei Laplaciani.

## 10. Riproducibilità e stato

Eseguire:

python scripts/generate_q6_adiprasito_matrices.py
python scripts/generate_q6_adiprasito_matrices.py --check

Il controllo verifica le dimensioni, le identità di complesso, i ranghi razionali e i determinanti delle mappe Lefschetz. Le etichette sono:
- PROVED: enunciati topologici e algebrici con dimostrazione indicata;
- EXACT_CERTIFICATE: identità/ranghi/determinanti verificati con aritmetica esatta;
- CONDITIONAL: enunciati che dipendono da ipotesi geometriche ancora da fissare;
- OPEN: casi non calcolati o non dimostrati.

La presente PR aggiunge i dati e il generatore. I risultati T217 e i casi HR barycentrici d=4,5 non sono dichiarati risolti.
