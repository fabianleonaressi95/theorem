# GEOM-NARESSI-06AH — lift Spin(3) della connessione di cerniera B7

## Obiettivo

Proseguire il ponte 06AG senza imporre trasporti quaternionici arbitrari. Il candidato geometrico canonico è la rotazione tridimensionale minima che porta la normale della faccia destra nella normale della faccia sinistra attraverso una cerniera primale condivisa.

## 1. Dati geometrici e connessione

Per ogni faccia orientata (F) della bipiramide eptagonale, si calcola la normale unitaria esterna (n_F). Per ogni lato primale condiviso da facce (R,L), si definisce la rotazione (G_{R\to L}\in SO(3)) che porta (n_R) in (n_L) con angolo minimo e asse parallelo alla cerniera. In forma di Rodrigues:
[
v=n_R\times n_L,\quad
\theta=\operatorname{atan2}(\|v\|,n_R\cdot n_L),\quad
u=v/\|v\|.
]
[
G_{R\to L}=I+\sin\theta [u]_\times+
(1-\cos\theta)[u]_\times^2.
]
L'orientazione opposta usa (G_{L\to R}=G_{R\to L}^{-1}).

Questa è una connessione discreta (SO(3)) costruita dall'embedding e dalle facce, non una scelta libera di matrici. È distinta dalla connessione scalare BGTD (alpha^{LC}) del 06AE: il suo uso come candidato Spin richiede un confronto successivo con la correzione BGTD (lambda).

## 2. Lift quaternionico

La doppia copertura (Spin(3)\simeq SU(2)\simeq Sp(1)\to SO(3)) permette di sollevare ogni rotazione (G_e) a un quaternione unitario (q_e), con
[
q_e=\cos(\theta/2)+u\sin(\theta/2).
]
Il lift locale ha due scelte (q_e,-q_e). Per una connessione globale occorre fissare coerentemente le scelte sui lati, modulo trasformazioni di gauge Spin; non si deve scegliere il segno separatamente per adattare i risultati dei cicli.

Per un ciclo orientato (gamma), il prodotto ordinato dei lift dà
[
\operatorname{Hol}_{Spin(3)}(\gamma)=q_{e_m}^{\epsilon_m}\cdots q_{e_1}^{\epsilon_1}.
]
Il prodotto può essere non centrale e non commutativo. I periodi scalari del 06AE non determinano da soli questi prodotti.

## 3. Limite geometrico da rispettare

La rotazione minima tra normali è canonica per ciascuna cerniera e fornisce un candidato (SO(3)). Non è ancora dimostrato che coincida con il trasporto BGTD dell'algoritmo supplementare o con la connessione di Levi-Civita discreta corretta per il complesso sheaf. In particolare:
- la connessione (alpha^{LC}) del 06AE include il termine BGTD (lambda);
- la rotazione di cerniera qui definita usa soltanto l'orientazione delle facce nell'embedding;
- la compatibilità con i coefficienti (q_v), con (D_0,D_1) e con (D_1D_0) resta da dimostrare.

Quindi questo dossier costruisce un candidato geometrico verificabile, non proclama ancora una nuova connessione BGTD definitiva.

## 4. Certificati richiesti dal workflow

L'audit numerico controlla:
1. ogni (G_e) è ortogonale e ha determinante (+1);
2. (G_e n_R=n_L);
3. ogni lift (q_e) è unitario e la sua immagine in (SO(3)) ricostruisce (G_e);
4. l'inversione dell'orientazione produce (q_e^{-1});
5. i prodotti Spin sui cicli fondamentali sono calcolati nell'ordine di percorrenza, senza commutativizzare i fattori.

La verifica usa aritmetica floating point con soglie dichiarate: **NUMERIC**, non EXACT_CERTIFICATE. Il risultato serve a decidere se il candidato è adatto a un confronto ulteriore con BGTD.

## 5. Relazione con Pappo

Il certificato 06AG resta esatto:
[
K(a,b)-1=(ab-ba)a^{-1}b^{-1}.
]
La costruzione 06AH fornisce ora un possibile contenitore geometrico non abeliano per prodotti di trasporto, ma non identifica automaticamente il commutatore Pappo con l'olonomia di un particolare ciclo B7. Per tale identificazione occorre trovare due cammini canonici (a,b) e dimostrare che il bordo del quadrilatero corrispondente ha trasporto (aba^{-1}b^{-1}).

## 6. Registro epistemico

- **PROVED:** esistenza e formula del lift (Spin(3)\to SO(3)) per ciascuna rotazione (SO(3)).
- **EXACT_CERTIFICATE (06AG):** identità fra difetto additivo e commutatore moltiplicativo nel caso invertibile; witness quaternionico (i,j).
- **NUMERIC (06AH):** rotazioni di cerniera, lift quaternionici, ricostruzione e prodotti ordinati sui cicli.
- **OPEN:** coerenza globale dei segni Spin, identificazione con il trasporto BGTD comprensivo di (lambda), compatibilità sheaf, e relazione effettiva con l'anisotropia spettrale.
