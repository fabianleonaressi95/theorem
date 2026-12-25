# Q6 — audit di compatibilità tra modello cubico, Singer e ponte Fano–Heawood

**Data:** 2026-12-25  
**Classificazione:** EXACT_STRUCTURAL_AUDIT  
**Scopo:** ricomporre risultati già presenti nelle PR #1296, #1740, #1915–#1923 e #1942–#1948, senza identificare oggetti che hanno insiemi di celle o operatori differenti.

## 1. Tre oggetti distinti

### A. Il candidato cubico condizionale di #1296

La PR #1296 considera 64 stati e sei involuzioni indipendenti, commutanti e con azione libera e transitiva. Queste ipotesi identificano il grafo di Cayley con il grafo del 6-cubo:
- 64 vertici;
- 192 spigoli;
- 240 quadrati, se si aggiunge separatamente l'assioma di riempimento delle orbite di coppie di generatori;
- con la costruzione Gray-pair e la dimostrazione relativa riportata nel documento, omologia candidata (H_1=0), (H_2\cong\mathbb Z^{111}).

Il risultato è **PROVED sotto le ipotesi esplicite**. La stessa PR dichiara **OPEN** l'identificazione della sorgente fisica con le sei involuzioni e con la regola di riempimento. Non è lecito trasformare il teorema condizionale in un'affermazione sulla sorgente fisica senza quei dati.

### B. L'azione Singer sulle coordinate cubiche

Le matrici Singer (A,B\in GL(3,2)) usate nella linea bipiramide agiscono su (X=\mathbb F_2^3\oplus\mathbb F_2^3). La PR #1945 mostra un testimone esplicito: una direzione di peso di Hamming 1 è mandata in una direzione di peso 2. Quindi l'azione di ordine 7 non preserva gli spigoli del cubo standard.

L'ostruzione è anche coerente con il conteggio dei gruppi: il gruppo degli automorfismi del grafo del 6-cubo ha ordine
\[
|\operatorname{Aut}(Q_6)|=2^6\,6!=46080,
\]
che non è divisibile per 7. Dunque non può contenere un sottogruppo di ordine 7, né un sottogruppo isomorfo a (GL(3,2)) di ordine 168.

La PR #1948 aggiunge un'ostruzione diversa e più forte per l'azione affine completa (\mathbb F_2^6\rtimes((GL(3,2)\times GL(3,2))\rtimes C_2)): le orbite di spigoli non vuote hanno cardinalità 448 e 1568, perciò nessun grafo semplice invariante sotto tutto quel gruppo può avere 192 spigoli. Questa conclusione riguarda il gruppo affine completo specificato, non ogni sottogruppo Singer possibile.

### C. L'espansione d'incidenza Q6–Fano–Heawood di T369–T377

T369 non è il 2-scheletro cubico. Costruisce un grafo bipartito diverso:
- 56 stati non diagonali ((x,y)) con (x+y\ne0);
- 7 vertici corrispondenti alle rette del piano di Fano;
- 168 archi d'incidenza;
- 63 vertici complessivi.

La diagonale (x=y), composta da 8 stati, è esclusa. La mappa (delta(x,y)=x+y) manda ciascuna fibra non nulla di 8 stati su un punto Fano. Il grafo ha rango di cicli 106 e ammette una proiezione split-surjective sul grafo di Heawood, il cui rango di cicli è 8. Il nucleo su (H_1) è libero di rango 98 (T370).

T373 dimostra un intertwining esatto per i Laplaciani **di grafo normalizzati** tra questo grafo a 63 vertici e Heawood. T374 lo rende equivarante per tutto (GL(3,2)). T375–T377 forniscono decomposizioni isotypiche e proiettori spettrali esatti.

Questi risultati sono compatibili tra loro perché riguardano il medesimo grafo d'incidenza a 63 vertici e i suoi operatori normalizzati. Non sono un intertwining per il differenziale cubico né per l'ordinario Laplaciano di Hodge cubico.

## 2. L'ostruzione omologica che impedisce di identificare i 98 cicli con (H_2(Q_6))

T371 certifica
\[
H_1(Q_6^{(2)};\mathbb Z)=0,
\qquad
H_1(X_{Q6,F};\mathbb Z)\cong\mathbb Z^{106},
\]
con proiezione split-surjective verso (H_1(\mathrm{Heawood};\mathbb Z)\cong\mathbb Z^8). Il nucleo ha rango 98.

Ogni mappa di catene dal 2-scheletro cubico al grafo di Heawood induce necessariamente la mappa nulla su (H_1), perché il gruppo sorgente è zero. Quindi la suriezione T369 su (H_1) non può essere il pushforward omologico del complesso cubico. I 98 generatori sono cicli del grafo d'incidenza espanso, non classi di omologia cubica e non classi di (H_2(Q_6^{(2)})).

## 3. Che cosa significa davvero #1740

La PR #1740 estende il carattere della rappresentazione (S_4) su (H_2(Q_6)) a un carattere razionale di (GL(3,2)) di dimensione 111. È un certificato di estensione **astratta** del modulo: non costruisce operatori (GL(3,2)) sui gruppi di catene cubiche e non fornisce un'azione geometrica sul cubo.

Non contraddice #1945: una rappresentazione astratta sul gruppo (H_2) non implica che (GL(3,2)), o il suo sottogruppo Singer, agisca per automorfismi sullo 1-scheletro cubico.

Analogamente, T375 decompone il modulo dei vertici del grafo d'incidenza a 63 vertici; non è una decomposizione del modulo (H_2(Q_6)).

## 4. Matrice di compatibilità

| Risultati | Compatibilità | Motivo |
|---|---|---|
| #1296 e #1945 | Compatibili solo come teorema condizionale + ostruzione | Le sei involuzioni danno il cubo; le matrici Singer specifiche non sono automorfismi del cubo |
| #1740 e #1945 | Compatibili | Estensione astratta su (H_2) non significa azione cubica sulle catene |
| T369–T370 | Compatibili | Stesso grafo d'incidenza a 63 vertici; mappa split e nucleo (H_1) di rango 98 |
| T373–T377 | Compatibili | Intertwining normalizzato, equivarianza (GL(3,2)), decomposizioni e proiettori sul grafo d'incidenza |
| T369–T370 e (H_1(Q_6^{(2)})) | **Non identificabili** | Il primo ha (H_1) di rango 106; il secondo ha (H_1=0) |
| T373–T377 e Hodge cubico | **Non identificabili** | Spazi di catene, metriche e operatori sono diversi |
| #1740 e T375 | **Non identificabili direttamente** | Uno riguarda (H_2) cubico astratto; l'altro il modulo dei vertici del grafo espanso |

## 5. Programma di ricerca corretto

Per avanzare verso una costruzione unificata senza duplicare i risultati, restano tre obiettivi distinti:

1. **Realizzazione geometrica di #1740:** costruire, oppure dimostrare impossibile, un'azione compatibile con il complesso cubico sui gruppi di catene che induca l'estensione astratta su (H_2). Per il Singer specifico, #1945 già esclude l'azione cubica diretta.
2. **Ponte tra i due complessi:** definire un terzo oggetto (ad esempio una corrispondenza o un complesso di trasferimento) con mappe di catene e metriche esplicite, senza chiamarlo mappa cubica se non preserva le celle.
3. **Sorgente fisica:** verificare indipendentemente le sei involuzioni, la libertà/transitività e la regola di riempimento richieste da #1296. I dati del grafo d'incidenza T369 non sostituiscono questo controllo.

## 6. Conclusione

La linea Singer–Fano–Heawood è già molto sviluppata: T369–T377 danno grafo, suriezione, nucleo integrale, intertwining normalizzato (GL(3,2))-equivariante e proiettori esatti. La linea cubica ha il candidato condizionale (H_2=\mathbb Z^{111}) di #1296 e l'estensione astratta di carattere #1740. Le ostruzioni #1945, #1948 e T371 impediscono di identificare direttamente le due linee.

**Risultato dell'audit:** nessuna contraddizione interna tra i teoremi dichiarati, ma non esiste ancora un ponte cellulare/Hodge che li unifichi. Il prossimo contributo deve costruire esplicitamente quel ponte o documentarne un'ulteriore ostruzione; non deve ripetere il conteggio di orbite, il calcolo del nucleo 98 o i proiettori T377.
