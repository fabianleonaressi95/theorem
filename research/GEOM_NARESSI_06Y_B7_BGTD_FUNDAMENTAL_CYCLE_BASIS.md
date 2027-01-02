# GEOM-NARESSI-06Y — B7: base deterministica dei cicli BGTD

## Scopo

Questo dossier completa il primo passo operativo richiesto da 06X: fissare una base riproducibile degli otto cicli fondamentali del grafo duale di B7 e valutare le corrispondenti somme angolari usando i dati pubblicati nel certificato T386.5. Non identifica un elemento esatto di ordine tre.

## 1. Grafo duale e orientazioni

Indichiamo le facce superiori con U_i=[A,v_i,v_{i+1}] e quelle inferiori con L_i=[B,v_{i+1},v_i], indici modulo 7. Le 21 adiacenze duali sono:

- e_i: L_i → U_i, attraverso il lato equatoriale [v_i,v_{i+1}];
- a_i: U_{i-1} → U_i, attraverso il raggio [A,v_i];
- b_i: L_i → L_{i-1}, attraverso il raggio [B,v_i].

Le frecce sono quelle indotte dalla convenzione del calcolo BGTD: l'angolo alpha su un lato orientato trasporta il frame della faccia destra in quello della faccia sinistra. L'inversione della freccia cambia il segno dell'angolo.

Il grafo è il prisma C_7 × K_2: 14 vertici, 21 archi, connesso. Pertanto il rango ciclico è 21−14+1=8.

## 2. Albero ricoprente deterministico

Scegliamo:

- tutti i sette raggi equatoriali duali e_0,...,e_6;
- i sei archi superiori a_1,...,a_6.

Sono 13 archi e connettono tutte le 14 facce: formano un albero ricoprente. Gli otto archi non appartenenti all'albero sono a_0,b_0,...,b_6.

## 3. Otto cicli fondamentali orientati

Con la convenzione di sommare alpha lungo il verso percorso, i cicli sono:

[
\gamma_A=a_0+a_1+\cdots+a_6,
]

e, per i=1,...,6,

[
\gamma_i=b_i+e_{i-1}+a_i-e_i,
]

mentre

[
\gamma_0=b_0+e_6-(a_1+\cdots+a_6)-e_0.
]

Queste sono le otto colonne fondamentali associate agli otto archi fuori dall'albero. Costituiscono una base integrale del gruppo dei cicli del grafo; non sono una base di omologia di una superficie riempita da 2-celle.

Le corrispondenti angolazioni sono:

[
\omega_A=\alpha_{a_0}+\cdots+\alpha_{a_6},
]
[
\omega_i=\alpha_{b_i}+\alpha_{e_{i-1}}+
\alpha_{a_i}-\alpha_{e_i}\quad (1\leq i\leq6),
]
[
\omega_0=\alpha_{b_0}+\alpha_{e_6}-
\sum_{i=1}^{6}\alpha_{a_i}-\alpha_{e_0}.
]

## 4. Valutazione sui dati BGTD già archiviati

Il certificato T386.5 usa l'ordine degli archi primali e_i (anello), a_i (raggi superiori), b_i (raggi inferiori). Riporta:

- alpha_ei = ±pi, con segni dipendenti dall'orientazione, ma tutti rappresentano la stessa rotazione in SO(2);
- alpha_ai e alpha_bi = circa −0.75047742948665 rad, con variazioni numeriche all'ultima cifra.

Quindi, modulo 2pi e usando i valori orbitari arrotondati:

- omega_A ≈ −5.2533420064 rad;
- omega_i ≈ −1.5009548590 rad per i=1,...,6;
- omega_0 ≈ +3.7523871474 rad.

Le piccole differenze tra gli angoli individuali riportati nel JSON possono produrre scarti numerici dell'ordine dell'ultima cifra. Il calcolo completo usa i 21 valori individuali, non l'approssimazione orbitale.

## 5. Cosa segue — e cosa no

**PROVED:** il grafo duale, l'albero ricoprente, i suoi otto archi di taglio e gli otto cicli fondamentali sopra elencati.

**NUMERIC:** le otto somme angolari valutate dai dati T386.5. I valori sono derivati da un embedding regolare specifico, duale baricentrico e calcolo floating-point.

**OPEN:** se il sottogruppo di olonomia contiene esattamente R(±2pi/3). Un angolo vicino a 2pi/3, o una combinazione intera con piccolo residuo numerico, non costituisce un certificato esatto.

**OPEN:** la coniugazione per inversione indotta dal sollevamento di mezzo giro, sul medesimo spazio-fibra e con frame sorgente/bersaglio identificati.

## 6. Riproducibilità

Lo script `scripts/audits/geom_naressi_06y_bgtd_cycle_basis.py` costruisce il grafo orientato, verifica l'albero, genera i cicli come vettori interi di lunghezza 21 e valuta le somme con i dati orbitari archiviati. Lo script controlla inoltre che i cicli siano indipendenti e che il numero di generatori sia otto.

Fonte numerica: `research/q6_cartan_teleparallelism/T386_5_bgtd_bipyramid_spectrum.json` sul ramo GEOM-NARESSI-38. La fonte documenta embedding, duale baricentrico, ordine degli archi, angoli e stato numerico del Laplaciano. Non è un certificato algebrico esatto degli angoli.

Questo dossier non dichiara un C3, non dichiara un S3 e non dichiara superato il test di intreccio Fano–Cartan.
