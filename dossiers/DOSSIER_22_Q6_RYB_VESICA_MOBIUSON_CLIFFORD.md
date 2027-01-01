# Dossier 22 — Q6, RGB additivo, giallo composto, Vesica Piscis, Möbiusons e Clifford

**Repository:** `fabianleonaressi95/theorem`  
**Branch:** `dossier-22-q6-ryb-mobiuson`  
**Stato:** programma di ricerca; i ponti fisici proposti restano da dimostrare.

## 0. Correzione fondamentale: RGB, non RYB

Per schermi e televisori la codifica usuale è **RGB: rosso, verde, blu**, cioè sintesi additiva della luce. Il giallo non è un primario RGB: si ottiene combinando luce rossa e verde. In RGB lineare normalizzato:
[
Y=(1,1,0)=R+G.
]
Il bianco ideale del modello è:
[
W=(1,1,1)=R+G+B.
]

Questa distinzione è centrale per il progetto: la triade fondamentale dei tre canali del display è RGB; il giallo è un colore composto e, geometricamente, occupa il settore generato dai canali rosso e verde. RYB appartiene invece alla tradizione dei primari pittorici/sottrattivi e non va usato come modello dello schermo.

Riferimenti tecnici indicati:
- sRGB: https://it.wikipedia.org/wiki/Spazio_colore_sRGB
- Image Engineering, Color Spaces: https://www.image-engineering.de/en/resources/tech-notes/color-spaces

## 1. Il modello matematico dei tre canali

Nel modello additivo lineare, un pixel è descritto da:
[
c=(r,g,b)^T,qquad r,g,b\geq0.
]
I tre primari sono i vettori della base canonica:
[
e_R=(1,0,0),\quad e_G=(0,1,0),\quad e_B=(0,0,1).
]
Il giallo additivo è:
[
e_Y=e_R+e_G=(1,1,0).
]
Ciano e magenta sono analogamente:
[
e_C=e_G+e_B,qquad e_M=e_R+e_B.
]

Per livelli massimi normalizzati, i vertici principali del cubo RGB sono:
[
(0,0,0), (1,0,0), (0,1,0), (0,0,1),(1,1,0), (1,0,1), (0,1,1), (1,1,1).
]
Dunque il giallo è una faccia/vertice composto nel cubo dei canali, non un quarto asse indipendente.

**Nota di precisione:** le formule valgono per intensità lineari. I valori RGB codificati in sRGB sono sottoposti a una funzione di trasferimento non lineare; non si devono sommare direttamente i codici sRGB come se fossero potenze luminose. Le coordinate cromatiche effettive dipendono inoltre dalle primarie e dal bianco dello spazio (sRGB, Rec.709, Display-P3, Rec.2020).

## 2. La struttura trifase: tre generatori e colori composti

Il punto geometrico da sviluppare è:
[
\mathcal B=\{e_R,e_G,e_B\},
]
con il giallo come combinazione positiva di due generatori:
[
e_Y=e_R+e_G.
]

La geometria non deve quindi partire da tre settori RYB. Deve partire dai tre canali RGB e studiare le combinazioni a coppie:
[
(R,G)\mapsto Y,\quad(G,B)\mapsto C,\quad(B,R)\mapsto M.
]
Queste tre coppie costituiscono il ciclo delle sovrapposizioni additive. La Vesica può essere il modello geometrico di una regione d'interazione tra due domini/canali; l'identificazione va però dimostrata con una costruzione di domini e mappe, non dedotta dal solo nome del colore.

La permutazione ciclica astratta (R\to G\to B\to R) può essere rappresentata da una matrice (P) con (P^3=I). Questa simmetria è una proprietà della rappresentazione dei canali quando la si impone matematicamente; non è una simmetria fisica esatta di ogni spazio colore standard, perché le primarie RGB hanno cromaticità diverse e non sono intercambiabili nel gamut reale.

## 3. Perché i cristalli liquidi sono un ponte sperimentale

Nei display LCD, la luce retroilluminata attraversa polarizzatori e uno strato di cristallo liquido che controlla la trasmissione; i subpixel con filtri rosso, verde e blu producono il colore del pixel. Il cristallo liquido è quindi parte del meccanismo che modula la luce, mentre i filtri RGB selezionano i canali cromatici.

Nei cristalli liquidi usati per studiare difetti e Möbiusons, la microscopia polarizzata può invece mostrare colori d'interferenza dipendenti da birifrangenza, spessore, orientazione, lunghezza d'onda e polarizzatori. Questi colori osservati non sono automaticamente i tre canali fisici del direttore: sono misure ottiche che possono essere registrate da una camera RGB.

Perciò distinguiamo:
1. **RGB del sensore/display:** tre canali di acquisizione o riproduzione.
2. **Campo nematico:** direttore non orientato ([n]\in\mathbb{RP}^2).
3. **Colore d'interferenza:** risposta spettrale/polarimetrica del campione e dell'apparato.

L'ipotesi sperimentale è usare i tre canali RGB calibrati per ricostruire o classificare la texture del cristallo liquido, confrontando la classificazione con una ricostruzione indipendente del campo direttore. Non si assegna a priori rosso, verde e blu a tre fasi del materiale.

## 4. Möbiusons e topologia nematica

Nei nematici:
[
n\sim-n,qquad[n]\in\mathbb{RP}^2,qquad
\pi_1(\mathbb{RP}^2)=\mathbb Z_2.
]
Zhao et al., “Liquid crystal defect structures with Möbius strip topology”, *Nature Physics* 19 (2023), DOI 10.1038/s41567-022-01851-1, documentano strutture di difetto con topologia Möbius in cristalli liquidi. Il loro lavoro motiva il confronto tra twist, linee vorticali e orientabilità; non dimostra il modello RGB/Q6/Clifford proposto qui.

## 5. Modello discreto su Q6

Q6 è il complesso cubico con 64 vertici, 192 archi, 240 quadrati e 160 cubi. Si propone di assegnare ai vertici/celle un campo RGB:
[
c(v)=(r_v,g_v,b_v),
]
e, dove il campo nematico è definito, un direttore:
[
[n_v]\in\mathbb{RP}^2.
]

Una possibile variabile discreta di orientabilità è una 1-cochain:
[
a\in C^1(K';\mathbb Z_2),
]
sul complemento (K') di un nucleo singolare esplicitamente definito. Per ogni circuito chiuso:
[
W(C)=(-1)^{\langle a,C\rangle}.
]
Sotto una scelta locale di rappresentanti:
[
a\mapsto a+\delta\lambda,
]
e (W(C)) è gauge-invariante. Fuori dal nucleo si richiede (delta a=0) sulle facce del complemento.

**Vincolo topologico:** il cubo completo Q6 è contrattile e non possiede (H^1) non banale. Un'eventuale olonomia (mathbb Z_2) non banale deve derivare dal complemento del difetto o dalle condizioni al contorno. Non basta colorare i vertici.

Il test RGB deve stabilire se la colorazione sia compatibile con le simmetrie di Q6 e se le regioni d'interazione a coppie (in particolare il settore giallo R+G) definiscano un complesso d'incidenza non arbitrario.

## 6. Majorana e bivettori

Sei generatori Majorana soddisfano:
[
\{\gamma_i,\gamma_j\}=2\delta_{ij}.
]
I 15 bivettori indipendenti:
[
B_{ij}=\gamma_i\gamma_j,quad i<j,
qquad \binom62=15,
]
generano (mathfrak{so}(6)), con (operatorname{Spin}(6)\simeq SU(4)).

La domanda è se la geometria dei tre canali RGB e delle loro tre sovrapposizioni a coppie possa selezionare in modo canonico sottospazi o bivettori nel settore Clifford a sei generatori. Non si assume che i tre colori siano tre Majorana né che il giallo sia un generatore indipendente.

## 7. Collegamenti con B7 e BBGN

- **B7:** confrontare le olonomie geometriche già certificate con la classe nematica (mathbb Z_2); il nuovo ponte resta OPEN.
- **BBGN:** cercare un'intertwining relation esplicita tra torsione sull'algebra esterna e trasporto/settore bivettoriale; non identificare automaticamente torsione e connessione.
- **Q6:** derivare la colorazione RGB e i nuclei da una regola geometrica canonica, compatibile con le simmetrie richieste.

## 8. Programma di test

| Test | Obiettivo | Criterio |
|---|---|---|
| M1 | Definire RGB lineare su Q6 | Mappa esplicita e simmetrie |
| M2 | Identificare giallo R+G e le altre coppie | Algebra dei canali verificata |
| M3 | Definire le Vesicae come interazioni tra domini | Coordinate e incidenze esatte |
| M4 | Definire il nucleo e il complemento | Omologia calcolata esattamente |
| M5 | Costruire la cochain Z2 | Gauge invariance e olonomie |
| M6 | Collegare RGB misurato e direttore nematico | Calibrazione e confronto indipendente |
| M7 | Inserire i 15 bivettori Majorana | Rappresentazione Clifford esplicita |
| M8 | Confrontare con B7/BBGN | Mappa d'intertwining o controesempio |

## 9. Etichette epistemiche

- Sintesi additiva RGB e composizione giallo = rosso + verde: **EXACT** nel modello lineare RGB.
- Distinzione tra primari display e colori d'interferenza nei cristalli liquidi: **EXACT** come distinzione fisica.
- Topologia nematica (mathbb{RP}^2) e (pi_1=\mathbb Z_2): **EXACT**.
- Mappa RGB/Vesica/Q6: **OPEN**.
- Ponte Q6/Majorana/Möbiuson/B7/BBGN: **OPEN**.

**Conclusione di lavoro:** la triade fondamentale da studiare è RGB. Il giallo è particolarmente interessante proprio perché è la sovrapposizione additiva R+G: può diventare il primo caso di studio per una regione d'interazione/Vesica, senza elevarlo artificiosamente a quarto canale fondamentale.
