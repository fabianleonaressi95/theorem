# D0–D6 — Matrice delle relazioni

Questa matrice è un registro di collegamenti da formalizzare, non una lista di teoremi già dimostrati. «Diretto» indica che esiste una costruzione standard da specificare; «programma» indica che il ponte deve ancora essere definito o validato.

## Matrice principale

| Sorgente | Destinazione | Tipo di relazione | Operatore/oggetto | Stato iniziale | Criterio di audit |
|---|---|---|---|---|---|
| D0 | D1 | geometrica | scelta di coordinate e metrica su una retta | CONDITIONAL | verificare dipendenza da metrica e unità |
| D0–D1 | D2 | geometrica | triangolazione, coordinate piane | PROVED per costruzioni euclidee specifiche | derivazione e convenzioni |
| D2 | D3 | geometrica | estrusione, rotazione, immersione | CONDITIONAL | regolarità e metrica indotta |
| D3 | D2 | geometrica | sezione (z=\mathrm{costante}) | PROVED per la sfera euclidea | formula della sezione |
| D2 | D2 | limite | poligoni inscritti/circoscritti e cerchio | PROVED nella geometria euclidea standard | convergenza del perimetro |
| D2 | D3 | intersezione | cerchi/sfere e Vesica | PROVED per le formule euclidee dichiarate | verificare distanze e raggi |
| D3 | D5 | fisica | interazione luce-materia e condizioni al contorno | CONDITIONAL | materiale, sorgente, regime |
| D5 | D6 | ottica | propagazione e formazione dell'immagine | CONDITIONAL | modello ottico, calibrazione |
| D3 | D6 | proiettiva | camera/occhio e proiezione della scena | CONDITIONAL | geometria e modello ottico |
| D6 | D4 | codifica | (Phi:(I_L,I_R,\ldots)\to Q6) | NUMERIC/CONDITIONAL secondo audit | copertura, robustezza, hold-out |
| D4 | D6 | decodifica/inferenza | ricostruzione da stato finito | OPEN | identificabilità e perdita d'informazione |
| D4 | D4 | discreta | adiacenza, operatori cellulari, simmetrie | EXACT_CERTIFICATE per singoli risultati | replay del certificato pertinente |
| D1–D4 | D4 | codifica | Fibonacci/Zeckendorf → stati Q6 | OPEN per una legge generale | specificare mappa e test |
| D2–D4 | D4 | iterativa | dinamica multiscala/Mandelbrot | MODELLO DA VERIFICARE | definire operatore e limite |
| D4–D6 | D6 | informativa | canale binoculare e osservatore | NUMERIC/PARTIAL | separare MI, decisione e prestazione umana |

## Percorsi trasversali

### A. Oggetto geometrico → luce → immagine → codice

[
O_{D3}\xrightarrow{\mathcal L}S_{D5}
\xrightarrow{(\Pi_L,\Pi_R)}(I_L,I_R)_{D6}
\xrightarrow{\Phi}q_{D4}.
]

Audit necessari:
- fissare scena, sorgente, materiali e ambiente;
- distinguere radiance incidente, riflessa e segnale al recettore;
- fissare parametri ottici e coordinate dei due occhi;
- definire le soglie della codifica (Phi) senza adattarle al test set;
- misurare perdita d'informazione e copertura dei 64 stati;
- validare su osservazioni indipendenti.

### B. Geometria → Q6

Una realizzazione geometrica di Q6 non è implicata dal solo prodotto (T_L\times T_R). Occorre una mappa esplicita da vertici, facce o coordinate geometriche agli stati. Va inoltre distinta la struttura combinatoria del complesso dalla sua realizzazione metrica.

### C. Q6 → dinamica

Una sequenza di stati codificati e una matrice di transizione descrittiva non costituiscono automaticamente un modello predittivo. La predizione richiede un protocollo out-of-sample, un baseline, una metrica sugli eventi di cambiamento e una dimostrazione di vantaggio rispetto alla persistenza.

### D. Informazione → interpretazione

L'informazione mutua (I(X;Y)) quantifica dipendenza statistica rispetto a distribuzioni specificate. Non equivale da sola a prestazione percettiva, causalità, comprensione o ricostruzione univoca.

## Regole di compilazione

Ogni nuova riga deve includere:
1. identificativo stabile dell'arco;
2. dominio e codominio;
3. definizione dell'operatore;
4. ipotesi e convenzioni;
5. status epistemico;
6. fonte/certificato/test;
7. limite e test falsificante.

Non usare celle generiche come «collegamento naturale» senza una mappa matematica.
