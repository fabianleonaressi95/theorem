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


## 10. Quantum Dot: stessa triade RGB, migliore selettività spettrale

I Quantum Dot non aggiungono un quarto primario. Nei display QD-LCD/QLED, una sorgente blu eccita nanocristalli che convertono parte della luce in emissioni rosse e verdi relativamente strette; la componente blu residua completa RGB. Nei QD-OLED, una sorgente OLED blu è convertita in rosso e verde da strati/regioni a Quantum Dot. I dettagli architetturali variano tra prodotti e generazioni.

In una famiglia di materiali data, la dimensione dei nanocristalli contribuisce a determinare la lunghezza d'onda: dots più grandi tendono a emissioni più rosse, più piccoli a emissioni più verdi. La composizione chimica e la struttura del nanocristallo contano anch'esse. La conseguenza ottica è una maggiore selettività spettrale (picchi di emissione più stretti), che può aumentare purezza dei primari e gamut riproducibile. Non garantisce da sola copertura completa Rec.2020 né volume colore elevato in ogni TV: servono misure del dispositivo completo.

Fonti tecniche:
- Samsung, “What is Quantum Dot display technology?” https://insights.samsung.com/2021/12/29/what-is-quantum-dot-display-technology/
- Bae, “The Virtues of Quantum Dots”, *MRS Bulletin* (2013): https://sid.onlinelibrary.wiley.com/doi/10.1002/j.2637-496X.2014.tb00715.x
- Samsung Display, QD-OLED e conversione della luce blu: https://global.samsungdisplay.com/31506
- U.S. Department of Energy, “Cd-Free Quantum Dots for Lighting and Displays”: https://www.energy.gov/sites/prod/files/2021/02/f82/ssl-rd21-ma-qd.pdf

Formalmente, descrivere le emissioni con tre spettri normalizzati:
[
S_R(\lambda),\quad S_G(\lambda),\quad S_B(\lambda).
]
La luce emessa idealizzata da un pixel è:
[
L(\lambda)=rS_R(\lambda)+gS_G(\lambda)+bS_B(\lambda),
]
dove (r,g,b\) sono intensità lineari non negative. I Quantum Dot modificano soprattutto forma e larghezza di (S_R,S_G), non il numero dei canali logici. La risposta colorimetrica si ottiene integrando (L(\lambda)) con le funzioni di sensibilità CIE; quindi i codici RGB non sono direttamente lunghezze d'onda.

## 11. Sei colori cromatici e tre coppie complementari

Nel cubo RGB lineare normalizzato, oltre ai tre primari:
[
R=(1,0,0),\quad G=(0,1,0),\quad B=(0,0,1),
]
compaiono i tre secondari:
[
Y=(1,1,0),\quad C=(0,1,1),\quad M=(1,0,1).
]
Il nero (K=(0,0,0)) e il bianco (W=(1,1,1)) sono i due vertici acromatici.

Rispetto al grigio neutro (g_0=(1/2,1/2,1/2)), i sei vertici cromatici formano tre coppie opposte:
[
R-g_0=-(C-g_0),\quad
G-g_0=-(M-g_0),\quad
B-g_0=-(Y-g_0).
]
Quindi i sei colori (R,G,B,C,M,Y) sono sei vertici di un ottaedro affine centrato sul grigio (in generale deformato dalla metrica RGB scelta), organizzati in tre coppie complementari. Questo fornisce una struttura combinatoria a **sei direzioni cromatiche**, ma non sei canali indipendenti: la dimensione lineare resta tre.

Questa è una possibile interfaccia concettuale con Q6: confrontare le sei direzioni cromatiche (tre primarie e le rispettive complementari) con i sei assi discreti di Q6. Il confronto deve preservare il fatto che le sei direzioni cromatiche vivono in uno spazio di rango tre e non sono una base ortogonale di (\mathbb R^6). Qualunque mappa verso i sei assi Q6 dovrà dichiarare metrica, rango e simmetrie; non basta contare sei etichette.

La struttura a coppie è particolarmente pertinente alla geometria trifase: tre canali generatori, tre combinazioni complementari, più l'asse acromatico nero-bianco. Va verificato se questa decomposizione possa essere ricavata dalla costruzione Vesica e non semplicemente sovrapposta ad essa.

## 12. Nota storica: Sharp Quattron

Sharp commercializzò pannelli Quattron con un quarto subpixel giallo, aggiunto ai tre subpixel RGB. È quindi un controesempio all'affermazione assoluta che nessun display abbia mai usato un subpixel giallo. La documentazione Sharp del 2010 descrive esplicitamente la tecnologia a quattro primari. Non assumiamo qui una singola causa tecnica per la sua successiva uscita dal mercato: la spiegazione “abbandonata perché i contenuti sono RGB e la calibrazione era problematica” richiede fonti indipendenti e non viene trattata come fatto accertato.

Fonte primaria:
- Sharp, annuncio AQUOS Quattron, 31 maggio 2010: https://global.sharp/corporate/news/100531_1.html

**Conseguenza:** Quattron mostra che un quarto subpixel può essere progettato; non dimostra che il giallo sia un primario necessario né che il quarto canale migliori sempre la riproduzione. Il modello RGB standard rimane una codifica a tre primari, mentre la fisica del display può usare architetture di emissione/filtraggio più articolate.


## 13. Sei Majorana, tre modi fermionici e rappresentazione esplicita di SU(3)

Questa è ora la costruzione algebrica centrale del dossier. Si assumono sei generatori Majorana hermitiani con algebra CAR:
[
\{\gamma_i,\gamma_j\}=2\delta_{ij}I,\qquad \gamma_i^\dagger=\gamma_i.
]
Definiamo tre modi fermionici:
[
c_a=\frac{\gamma_{2a-1}+i\gamma_{2a}}2,\qquad
c_a^\dagger=\frac{\gamma_{2a-1}-i\gamma_{2a}}2,
\quad a=1,2,3.
]
Ne seguono esattamente:
[
\{c_a,c_b^\dagger\}=\delta_{ab}I,\qquad
\{c_a,c_b\}=0.
]
Gli operatori di numero sono:
[
n_a=c_a^\dagger c_a
=\frac{1+i\gamma_{2a-1}\gamma_{2a}}2.
]
Pertanto le tre coppie Majorana determinano tre occupazioni fermioniche indipendenti. Il segno degli operatori bilineari alternativi (J_a=\pm i\gamma_{2a-1}\gamma_{2a}) dipende dalla convenzione adottata.

Siano \(\lambda_A\), (A=1,\ldots,8), le matrici di Gell-Mann, normalizzate da
\(\operatorname{tr}(\lambda_A\lambda_B)=2\delta_{AB}\), e
\([\lambda_A,\lambda_B]=2i f_{ABC}\lambda_C\).
Poniamo:
[
T_A=\frac12\sum_{a,b=1}^3 c_a^\dagger(\lambda_A)_{ab}c_b.
]
Usando le CAR e l'identità
[
[c_a^\dagger c_b,c_c^\dagger c_d]
=\delta_{bc}c_a^\dagger c_d-\delta_{da}c_c^\dagger c_b,
]
si ottiene:
[
[T_A,T_B]=i f_{ABC}T_C.
]
Questa è una rappresentazione unitaria esatta di (su(3)) sullo spazio di Fock di dimensione (2^3=8). Equivalentemente, i sei Majorana generano (\mathrm{Cl}_6), e l'azione è la seconda quantizzazione fermionica della rappresentazione fondamentale tridimensionale.

### Decomposizione per numero e per parità

La decomposizione sotto (SU(3)) è:
[
\mathcal F=\Lambda^0\mathbb C^3\oplus
\Lambda^1\mathbb C^3\oplus
\Lambda^2\mathbb C^3\oplus
\Lambda^3\mathbb C^3
=\mathbf1\oplus\mathbf3\oplus\overline{\mathbf3}\oplus\mathbf1.
]
I settori a numero fermionico (N=0,1,2,3) hanno dimensioni (1,3,3,1). Il settore (N=2) è \(\Lambda^2\mathbf3\simeq\overline{\mathbf3}\), mentre (N=1) è \(\mathbf3\).

**Correzione importante sulla parità:** la parità fermionica (P=(-1)^N) commuta con tutti gli (T_A), ma non separa da sola il tripletto dall'antitripletto:
[
\mathcal F_{\rm pari}=\mathbf1\oplus\overline{\mathbf3},\qquad
\mathcal F_{\rm dispari}=\mathbf3\oplus\mathbf1.
]
È il numero (N), non la sola parità, a distinguere i settori (\mathbf3) e \(\overline{\mathbf3}\). La parità distingue invece il settore pari (N=0,2) da quello dispari (N=1,3).

La stessa decomposizione si legge dalla restrizione dei due spinori semisimmetrici di \(\mathrm{Spin}(6)\simeq SU(4)\) al sottogruppo (SU(3)): (\mathbf4\downarrow SU(3)=\mathbf1\oplus\mathbf3) e (\overline{\mathbf4}\downarrow SU(3)=\mathbf1\oplus\overline{\mathbf3}), a convenzioni di chirality/coniugazione vicino. La somma dei due spazi spinoriali è il Fock completo a otto dimensioni.

**Portata del risultato:** è una rappresentazione matematica esatta di (SU(3)) su tre modi fermionici costruiti da sei Majorana. Non identifica ancora questi gradi di libertà con i quark fisici e non costruisce da sola la dinamica di gauge QCD, i gluoni o le interazioni forti.

## 14. Möbius: gruppo fondamentale e non orientabilità sono dati distinti

Per il nastro di Möbius (M), che si ritrae su un cerchio:
[
\pi_1(M)\simeq\mathbb Z.
]
La non orientabilità non è espressa dal gruppo fondamentale in quanto tale. È rilevata dalla prima classe di Stiefel–Whitney del fibrato tangente:
[
w_1(TM)\in H^1(M;\mathbb Z_2),
]
che è non nulla. Il carattere di orientazione è un omomorfismo:
[
\pi_1(M)\longrightarrow\{\pm1\}\simeq\mathbb Z_2,
]
che manda il generatore del ciclo centrale nella riflessione dell'orientamento. Poiché (H^1(M;\mathbb Z_2)\simeq\mathbb Z_2), la classe (w_1) registra questa ostruzione.

Questo è distinto dal fatto che per lo spazio dei direttori nematici:
[
\mathbb{RP}^2,\qquad \pi_1(\mathbb{RP}^2)\simeq\mathbb Z_2.
]
I due \(\mathbb Z_2\) possono comparire in descrizioni correlate, ma hanno origini topologiche differenti: uno è il carattere di orientazione del nastro, l'altro è il gruppo fondamentale dello spazio dei direttori nematici.

Per un trasporto discreto su Q6, la variabile \(\mathbb Z_2\) deve quindi essere definita come rappresentazione/olonomia del carattere di orientazione o come classe sul complemento del difetto; non va chiamata genericamente “il gruppo fondamentale del Möbius”.

## 15. Test prioritari M9–M12

| Test | Costruzione | Certificato richiesto |
|---|---|---|
| M9 | Realizzare (c_a,c_a^\dagger) come matrici (8\times8) via Jordan–Wigner | CAR esatte su matrici intere/Gaussiane |
| M10 | Costruire gli otto (T_A=\frac12c^\dagger\lambda_Ac) | Tutti i 28 commutatori e residuo esatto nullo |
| M11 | Diagonalizzare (N) e (P=(-1)^N) | Blocchi (1,3,3,1), con parità pari (1+3\!bar{}) e dispari (3+1) |
| M12 | Implementare il carattere di orientazione (\pi_1(M)\to\mathbb Z_2) sul ciclo discreto | Olonomia (-1) sul generatore e invarianza di gauge |

### Etichette epistemiche aggiornate

- CAR dei tre modi da sei Majorana: **EXACT** (conseguenza algebrica).
- Rappresentazione (su(3)) mediante gli otto bilineari (T_A): **EXACT** (identità CAR).
- Decomposizione (8=1+3+\bar3+1): **EXACT** (decomposizione per numero fermionico).
- Separazione (3/\bar3) mediante sola parità: **FALSA**; la parità raggruppa (1+\bar3) e (3+1).
- (\pi_1(M)=\mathbb Z) e (w_1(TM)\ne0): **EXACT**.
- Compatibilità dell'azione (SU(3)) con il trasporto Möbius e con le simmetrie/il qubit logico di Q6: **OPEN**.
- Identificazione con il colore fisico QCD: **OPEN**, non implicata dalla rappresentazione.
