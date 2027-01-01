# Dossier 22 — Q6, triade rosso–giallo–blu, Vesica Piscis, Möbiusons e Clifford

**Repository:** `fabianleonaressi95/theorem`  
**Branch:** `dossier-22-q6-ryb-mobiuson`  
**Stato:** proposta matematica da formalizzare; nessuna equivalenza fisica è assunta senza prova.

## 0. Correzione cromatica essenziale

La triade indicata è **rosso–giallo–blu (RYB)**, non RGB nel significato standard della sintesi additiva (rosso–verde–blu). RYB è la triade tradizionale dei pigmenti e della mescolanza sottrattiva; non è un sistema universale di coordinate fisiche. Nel dossier si userà quindi **RYB** per la triade geometrico-concettuale dell'utente.

I colori non sono, da soli, tre fasi fisiche di un cristallo liquido. Per renderli matematici occorre assegnare loro tre etichette di settore, tre campi d'ordine o tre stati di una variabile discreta, e poi verificare quale assegnazione sia compatibile con le equazioni del materiale.

## 1. Ipotesi unificante

Studiare se una geometria trifase organizzata da tre settori RYB e dalle loro regioni di sovrapposizione (Vesicae) possa fornire una discretizzazione utile per descrivere:
- il direttore nematico non orientato, \\(\\mathbf n\\sim-\\mathbf n\\);
- pareti di twist e linee vorticali dei Möbiusons;
- trasporto \\(\\mathbb Z_2\\) e olonomie rotazionali;
- rappresentazioni Clifford/Majorana e settore bivettoriale;
- le strutture geometriche già studiate in Q6, B7 e BBGN.

Questa è una **congettura di collegamento**, non un risultato già dimostrato.

## 2. Tre livelli da non confondere

### 2.1 Codifica cromatica RYB
Sia \\(c(v)\\in\\{R,Y,B\\}\\) un'etichetta discreta assegnata a un vertice o a una regione. La codifica può essere rappresentata da tre funzioni indicatrici:
\\[
\\chi_R,\\chi_Y,\\chi_B:V\\to\\{0,1\\},
\\qquad
\\chi_R+\\chi_Y+\\chi_B=1.
\\]
Le sovrapposizioni geometriche non sono automaticamente miscele di pigmenti: vanno definite separatamente come regioni d'intersezione di tre domini.

### 2.2 Geometria della Vesica
Per due domini piani (D_i,D_j), la regione lente è:
\\[
V_{ij}=D_i\\cap D_j.
\\]
Per tre domini si studiano le tre intersezioni a coppie e l'intersezione tripla. La disposizione dei tre domini deve essere specificata (centri, raggi, angoli, orientazioni); non si presume che tutte le Vesicae abbiano la stessa forma o area.

La domanda geometrica è se le tre regioni a coppie e la regione tripla definiscano una struttura ciclica/orientata capace di codificare una fase o un trasporto.

### 2.3 Fisica del cristallo liquido
Nei nematici il direttore è una retta non orientata:
\\[
[\\mathbf n]\\in\\mathbb{RP}^2,\\qquad
\\mathbf n\\sim-\\mathbf n,
\\qquad
\\pi_1(\\mathbb{RP}^2)=\\mathbb Z_2.
\\]
I colori osservati in microscopia polarizzante dipendono da birifrangenza, spessore, orientazione, lunghezza d'onda e polarizzatori. Non vanno identificati direttamente con tre fasi RYB né con tre specie di difetto.

## 3. Modello discreto su Q6

Si parte dal complesso cubico (Q_6), con 64 vertici, 192 archi, 240 facce quadrate e 160 cubi.

Assegnare:
1. un'etichetta RYB (c(v)) ai vertici o alle celle, secondo una regola dichiarata;
2. un direttore nematico ([n_v]in RP^2) dove il campo è definito;
3. una variabile di trasporto \\(a_{uv}\\in\\mathbb Z_2\\) su ogni arco orientato, con (a_{uv}=a_{vu}) per il trasporto non orientato.

La trasformazione di gauge locale è:
\\[
a_{uv}\\mapsto a_{uv}+\\lambda_u+\\lambda_v
\\pmod 2.
\\]
Per un circuito chiuso (C):
\\[
W(C)=(-1)^{\\sum_{e\\in C}a_e}.
\\]
Un valore (W(C)=-1) segnala il sollevamento non chiuso del direttore da (RP^2) a (S^2), se la connessione è effettivamente costruita dal campo nematico.

La curvatura discreta su una faccia quadrata (f) è:
\\[
(\\delta a)(f)=\\sum_{e\\subset\\partial f}a_e\\pmod 2.
\\]
Fuori dai nuclei singolari si richiede \\(\\delta a=0\\). Le facce che intersecano il nucleo vanno rimosse o trattate con una condizione di difetto esplicita. Poiché il cubo completo è contrattile, la topologia non banale deve provenire dal complemento del nucleo o da condizioni al contorno, non dal Q6 integro.

## 4. Majorana e bivettori

Sei generatori Majorana \\(\\gamma_i\\) soddisfano:
\\[
\\{\\gamma_i,\\gamma_j\\}=2\\delta_{ij}.
\\]
I 15 prodotti indipendenti \\(B_{ij}=\\gamma_i\\gamma_j\\), (i<j), costituiscono la base bivettoriale:
\\[
\\dim\\Lambda^2(\\mathbb R^6)=\\binom 62=15,
\\qquad
\\mathfrak{so}(6)\\simeq\\Lambda^2(\\mathbb R^6).
\\]
Essi generano le rotazioni; non rappresentano da soli la riflessione \\(n\\mapsto-n\\) del rappresentante del direttore. Per trattare trasformazioni ortogonali che invertono l'orientazione occorre distinguere Spin da Pin.

La relazione da testare non è “RYB = Majorana”, ma se una regola geometrica RYB/Vesica selezioni in modo canonico sottospazi o bivettori nella rappresentazione Clifford.

## 5. Connessione rotazionale e confronto con la classe Z2

Oltre alla connessione discreta (a), si può introdurre un trasporto rotazionale (R_{uv}in SO(3)) tra direttori vicini, quando il campo e la regola di trasporto lo consentono. La sua olonomia è:
\\[
H(C)=\\prod_{(u,v)\\in C}R_{uv}.
\\]
I due dati sono distinti:
- (W(C)\\in\\{+1,-1\\}): classe topologica del sollevamento nematico;
- (H(C)\\in SO(3)): olonomia della connessione rotazionale.

Non si assume che (W(C)) sia uguale a (H(C)), né che un braiding di Majorana sia automaticamente il moto di un Möbiuson. Si cerca una relazione compatibile e dimostrabile tra i due trasporti.

## 6. Collegamenti con B7 e BBGN

### B7
Verificare se il trasporto geometrico e le olonomie già costruite su B7 ammettano una riduzione o un confronto con la connessione nematica \\(\\mathbb Z_2\\). Conservare la distinzione tra risultati B7 già certificati e nuovo ponte ancora aperto.

### BBGN
Studiare se l'operatore di torsione sull'algebra esterna possa essere messo in relazione con la connessione discreta o con il settore bivettoriale. La relazione deve essere espressa da un'intertwining relation esplicita; non identificare a priori l'operatore di torsione con la connessione del Möbiuson.

### Q6
Usare Q6 come supporto discreto, ma dimostrare che la scelta dei settori RYB, dei nuclei e dei sottospazi Clifford è canonica rispetto alle simmetrie richieste. Evitare scelte arbitrarie non giustificate dalla geometria.

## 7. Programma di test

| Test | Obiettivo | Criterio di accettazione |
|---|---|---|
| M1 | Definire la regola RYB su Q6 | Regola esplicita, riproducibile e simmetrie dichiarate |
| M2 | Definire Vesicae e intersezioni | Coordinate, domini e invarianti calcolabili |
| M3 | Costruire il complemento del nucleo | Complesso e omologia calcolati esattamente |
| M4 | Costruire la cochain Z2 | Gauge invariance e olonomie verificate |
| M5 | Collegare il direttore in RP2 | (W(C)) coincide con il sollevamento del campo |
| M6 | Inserire i 15 bivettori Majorana | Rappresentazione Clifford esplicita |
| M7 | Confrontare (W(C)) e (H(C)) | Teorema o controesempio, non analogia |
| M8 | Collegare B7/BBGN | Mappa d'intertwining verificata esattamente |

## 8. Ipotesi falsificabili

- **H1:** esiste una colorazione RYB di Q6 compatibile con una simmetria geometrica specificata.
- **H2:** le intersezioni Vesica definiscono un complesso d'incidenza che induce una connessione discreta non banale.
- **H3:** il complemento di un nucleo scelto possiede circuiti con olonomia \\(\\mathbb Z_2\\) non banale.
- **H4:** la connessione può essere rappresentata in modo canonico nel settore Clifford a sei generatori.
- **H5:** la torsione BBGN e/o il trasporto B7 realizzano una struttura compatibile con tale rappresentazione.

Ogni ipotesi può fallire separatamente. In particolare, H1 non implica H2, e H3 non implica H4.

## 9. Esito atteso del primo audit

Il primo traguardo non è una simulazione fisica completa. È un certificato esatto che riporti:
- definizione della colorazione RYB;
- geometria delle tre Vesicae;
- scelta del nucleo e del complesso complementare;
- gruppi di omologia e cicli generatori;
- cochain (a), curvatura \\(\\delta a\\) e olonomie;
- invarianti sotto trasformazioni di gauge e simmetrie di Q6.

Solo dopo questo audit si passa alla rappresentazione Majorana e al confronto con B7/BBGN.

## 10. Riferimento fisico iniziale

Zhao et al., “Liquid crystal defect structures with Möbius strip topology”, *Nature Physics* (2023). Il lavoro documenta strutture di difetto nei cristalli liquidi con topologia Möbius. Il presente dossier propone un programma matematico di confronto e non attribuisce agli autori la costruzione Q6/RYB/Clifford qui delineata.

---

**Etichetta epistemica complessiva:** OPEN.  
**Risultati algebrici di base:** EXACT (relazioni Clifford e conteggio dei 15 bivettori).  
**Topologia nematica:** EXACT (identificazione dello spazio degli orientamenti con (RP^2) e gruppo fondamentale (mathbb Z_2)).  
**Ponte RYB–Vesica–Q6–Majorana–Möbiuson–B7–BBGN:** CONJECTURAL / OPEN.
