# Dossier 22 — Programma di ricerca per Alessio Borgi: Q6, geometria proiettiva, Hodge e reti neurali geometriche

**Destinatario:** Alessio Borgi  
**Quadro:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN)  
**Stato:** programma di ricerca, non dichiarazione di risultati già risolti.

## 1. Obiettivo

Costruire una formulazione geometrica e verificabile di Q6 che colleghi struttura cubica e partizione Fano, settori sinistro/destro/misto, operatori discreti di Hodge e trasporto, torsione discreta e operatore sull'algebra esterna, fino a una rete neurale geometrica anisotropa confrontabile con baseline isotrope, GNN e Sheaf Neural Networks.

Gli operatori e i coefficienti del modello neurale devono essere determinati da dati geometrici espliciti, oppure ogni parametro libero deve essere dichiarato e sottoposto ad ablation. Non basta motivare geometricamente l'inizializzazione dei pesi.

## 2. Dati combinatori fissati

Si considera il 2-scheletro del cubo 6-dimensionale:
- 64 vertici, 192 spigoli, 240 quadrati;
- 160 cubi nel complesso cubico completo;
- bipartizione dei vertici 32+32;
- partizione dei vertici in settori di cardinalità 1+7+7+49.

La struttura Fano individua due copie di sette punti e una componente mista di 49 elementi. La convenzione concreta di etichettatura, l'identificazione dei due sottospazi e l'azione dei gruppi devono essere riportate in ogni costruzione. Non identificare automaticamente GL(3,2) con un sottogruppo di O(3).

Per il 2-scheletro, i dati topologici riportati sono H0=Z, H1=0 e H2=Z^111. Devono restare distinti dalle proprietà dell'operatore torsionale su Λ*(R6).

## 3. Risultati algebrici già disponibili nel programma BBGN

Per Hτ=e012−e345 e K_T=ε(Hτ)+ε(Hτ)* sono riportati:
- K_T autoaggiunto;
- rango 28 e nucleo di dimensione 36;
- spettro −√2, −1, 0, 1, √2 con molteplicità 2, 12, 36, 12, 2;
- anticommutazione con lo scambio dei due blocchi tridimensionali;
- identità K_T(K_T²−I)(K_T²−2I)=0.

Sono risultati algebrici riferiti a una forma e a una convenzione di base. Non dimostrano, da soli, un teorema di Hodge sul complesso cellulare Q6 né una validazione neuroscientifica.

## 4. Problemi matematici

### B22.1 — Definizione intrinseca dei settori

Fissare spazio dei vertici e coordinate binarie, le due copie Fano V_L e V_R, il settore misto, i gruppi che preservano ciascuna struttura e le mappe di inclusione, proiezione e scambio.

**Deliverable:** definizioni e proposizioni di equivarianza dimostrate.

### B22.2 — Hodge discreto e decomposizione

Costruire i cobordi cellulari d0,d1 e i Laplaciani con orientazioni e prodotti interni espliciti. Verificare d1d0=0 e Δk=d(k−1)d(k−1)*+dk*dk. Stabilire se la partizione Fano induce sottocomplessi invarianti oppure soltanto una decomposizione degli spazi di cochain. Non assumere che ker(K_T) coincida con coomologia cellulare.

**Deliverable:** teorema di decomposizione oppure controesempio che identifichi l'ostruzione.

### B22.3 — Trasporto e connessione discreta

Specificare fibre, gruppi strutturali, trasporti sugli archi e olonomie sui quadrati. Dimostrare la legge di trasformazione sotto gauge. Separare connessione piatta, curvatura discreta, torsione traslazionale della coframe e operatore indotto su Λ*(R6).

**Deliverable:** definizione intrinseca e audit esatto sui 240 quadrati.

### B22.4 — Identità di tipo Bochner–Weitzenböck

Cercare un'identità del tipo Δ_∇=∇*∇+R+T, senza imporre questa forma se la discretizzazione richiede altri termini. Specificare ipotesi, spazi e convenzioni. La formula deve essere dimostrata come identità di operatori, non inferita da correlazioni spettrali.

**Deliverable:** identità esatta oppure teorema di ostruzione.

## 5. Rete neurale geometrica anisotropa

Definire modelli confrontabili sul medesimo split:
1. baseline isotropa;
2. GNN standard;
3. Sheaf Neural Network;
4. modello Q6 anisotropo con trasporto e settori Fano;
5. ablation senza trasporto, senza torsione, senza separazione L/R e con parametri condivisi.

Ogni layer deve specificare spazi delle feature, rappresentazioni di gruppo, regola di messaggio, mappe di trasporto, non linearità compatibili, numero di parametri e costo computazionale.

I test devono includere equivarianza, generalizzazione a permutazioni ammissibili, robustezza a perturbazioni e confronto con baseline a pari budget di parametri. Servono seed, intervalli di confidenza e ablation.

**Deliverable:** definizione matematica, implementazione riproducibile e benchmark comparativo.

## 6. Domande da risolvere

1. La partizione 1+7+7+49 è preservata dall'intero gruppo considerato o soltanto da un sottogruppo?
2. I settori A/B sono sottocomplessi, sottospazi invarianti o blocchi di una decomposizione?
3. Quale oggetto geometrico determina i coefficienti anisotropi?
4. Il trasporto è piatto? Se no, quale curvatura discreta lo misura?
5. Qual è la relazione rigorosa tra K_T, Laplaciano cellulare e coomologia?
6. Il modello neurale migliora le baseline oltre la variabilità statistica e a pari complessità?

## 7. Riferimenti interni

Dossier 15: audit quadratico della torsione Q6 e K_T.  
Dossier 16: graduazione e algebra di K_T.  
Dossier 17: stabilità algebrica sotto perturbazioni.  
Dossier 21: stabilità dell'indice e distinzione tra risultati generali e verifiche numeriche.

I percorsi e i dati devono essere ricontrollati sul branch prima di ogni citazione scientifica esterna.

## 8. Criteri di accettazione e richiesta

Definizioni autosufficienti, convenzioni dichiarate, dimostrazioni riproducibili, audit esatti separati da quelli numerici, codice e benchmark versionati.

**Richiesta a Borgi:** indicare quali parti della costruzione Q6 ritiene corrette, quali necessitano di modifica e quale problema B22.1–B22.4 può essere affrontato per primo. Avviare il modello neurale dopo aver fissato le strutture geometriche e le mappe di trasporto.
