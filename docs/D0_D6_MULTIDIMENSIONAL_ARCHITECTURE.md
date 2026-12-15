# D0–D6 — Architettura scientifica multidimensionale

**Stato:** ARCHITETTURA DI RICERCA · non è un teorema unitario  
**Data:** 2026-12-15  
**Scopo:** organizzare geometria, struttura discreta, luce e proiezione come domini distinti collegati da operatori espliciti.

## 1. Tesi organizzativa

D0–D6 non è una successione di sette dimensioni spaziali. È un'architettura a livelli eterogenei:

- **D0–D3:** dimensioni geometriche ordinarie, dal punto al volume;
- **D4:** struttura discreta e relazionale;
- **D5:** propagazione fisica dell'informazione luminosa;
- **D6:** osservazione, proiezione e ricostruzione.

La parola «dimensione» per D4–D6 indica un livello del modello, non una coordinata spaziale supplementare. Ogni collegamento fra livelli è un problema matematico distinto e deve avere dominio, codominio, ipotesi e perdita d'informazione dichiarati.

## 2. I sette domini

### D0 — Punto e riferimento

**Oggetti:** punti, insiemi di punti, riferimenti, relazioni d'incidenza.  
**Struttura minima:** un insieme non vuoto (X_0); il punto non porta da solo una distanza, un orientamento o una metrica.  
**Domande:** come si introduce un riferimento? Quali dati aggiuntivi rendono misurabile una relazione?  
**Risultati da formalizzare:** coordinate e metriche sono strutture aggiunte, non proprietà automatiche di un punto isolato.

### D1 — Linea e distanza

**Oggetti:** rette, segmenti, orientamento, parametro unidimensionale.  
**Struttura modello:** (mathbb R) con metrica euclidea, oppure una curva parametrizzata quando la linea non è rettilinea.  
**Operatori:** distanza, parametrizzazione, orientamento, proiezione su una retta.  
**Ponti:** triangolazione, angoli, poligoni e limite perimetrale.

### D2 — Piano e superficie

**Oggetti:** piano euclideo, curve piane, cerchi, regioni, intersezioni.  
**Struttura modello:** (mathbb R^2), con metrica euclidea; le superfici curve richiedono una metrica indotta o intrinseca.  
**Nuclei:** cerchio, π, poligoni, Vesica Piscis, area e coordinate angolari.  
**Vesica:** per due cerchi congruenti di raggio (R), con distanza fra i centri (d=R), la corda comune vale
[
L=2sqrt{R^2-(d/2)^2}=sqrt3R.
]
La formula è una conseguenza della geometria euclidea; eventuali interpretazioni fisiche sono ulteriori ipotesi.

### D3 — Spazio tridimensionale e volume

**Oggetti:** (mathbb R^3), solidi, superfici immerse, sfere, sezioni e curvatura.  
**Operatori:** sezione, proiezione, rotazione, immersione, calcolo di distanze e curvature.  
**Sfera:** per una sfera di raggio (R), la sezione piana a quota (z) dal centro ha raggio
[
r(z)=sqrt{R^2-z^2},qquad |z|le R.
]
**Ponti:** sezioni auree/superauree, geometria della visione, superfici illuminate e ricostruzione tridimensionale.

### D4 — Struttura discreta e relazionale (Q6)

**Definizione di riferimento:**
[
T=mathbb F_2^3,qquad Q6=T_L\times T_R,qquad |Q6|=8\cdot8=64.
]
La partizione rispetto allo stato di riferimento ((0,0)) è
[
64=1+7+7+49.
]
I settori sono: riferimento ((0,0)), deviazione del fattore destro, deviazione del fattore sinistro e deviazione simultanea. I 49 stati misti sono parte essenziale della struttura e non vanno eliminati.

Questa partizione è una classificazione esatta degli stati rispetto al riferimento; non implica da sola irriducibilità rappresentativa. La decomposizione Walsh
[
64=1+6+15+20+15+6+1
]
è distinta e non va confusa con la partizione ANOVA. Il gruppo naturale d'azione e la classificazione irriducibile restano questioni da specificare per ciascuna azione.

**Ruolo nel sistema:** D4 è un possibile alfabeto finito per codificare relazioni osservate. La mappa da geometria o immagini a Q6 deve essere definita e testata; non è automatica.

### D5 — Luce e trasporto fisico dell'informazione

**Oggetti:** campo elettromagnetico, spettro, radiazione, interazione luce-materia.  
**Descrizione:** la luce è modellata tramite i campi (mathbf E,mathbf B), le equazioni di Maxwell e, nei regimi appropriati, grandezze radiometriche e spettrali. Una rappresentazione come radiance spettrale (L_lambda(x,omega,t)) richiede convenzioni e unità dichiarate.

**Fenomeni:** propagazione, riflessione, rifrazione, dispersione, assorbimento, scattering, polarizzazione e coerenza.  
**Distinzioni obbligatorie:**
- spettro elettromagnetico e spettro visibile;
- distribuzione spettrale fisica e risposta dei recettori;
- campo elettromagnetico, radiazione misurata e segnale neurale;
- spettro ottico, spettro di un operatore e spettro modale: collegabili solo tramite mappe definite, non identificabili per somiglianza terminologica.

D5 non è una quinta dimensione spaziale. È il livello fisico che trasporta informazione dall'oggetto all'osservatore.

### D6 — Proiezione, osservazione e ricostruzione

**Oggetti:** modello di camera, occhio, retina, immagini monoculari/binoculari, coordinate retiniche e rappresentazioni percettive.  
**Operatori:** proiezione prospettica, mappatura retinica, fusione binoculare, stima della disparità, ricostruzione inversa.

Per un modello pinhole ideale, un punto della scena (X) è proiettato sul piano immagine da una mappa prospettica (Pi), definita solo dopo aver fissato centro ottico, piano, assi e convenzioni. Per due occhi:
[
I_L=Pi_L(mathcal L(O)),qquad I_R=Pi_R(mathcal L(O)).
]
L'immagine retinica non è la scena e la ricostruzione inversa non è in generale univoca.

**Visione binoculare:** convergenza, disparità, geometria di Vieth–Müller, area fusiva di Panum e proiezione ciclopica sono sottoproblemi distinti. Un modello geometrico sintetico non equivale a una validazione psicofisica.

**Mappa verso Q6:** una funzione (Phi:(I_L,I_R,	ext{contesto})\to Q6) è una codifica osservativa candidata. Occorre documentare soglie, convenzioni, copertura degli stati, sensibilità, perdita d'informazione e generalizzazione su dati indipendenti.

D6 non è una sesta dimensione spaziale: è il livello della rappresentazione osservativa.

## 3. La rete di trasformazioni

La struttura non va letta come una catena lineare obbligatoria. Si usa un grafo diretto tipizzato: i nodi sono i domini D0–D6; gli archi sono operatori o relazioni con ipotesi esplicite.

Esempio della catena di osservazione:
[
O_{D3}\xrightarrow{\mathcal L}\text{campo/segnale}_{D5}
\xrightarrow{(\Pi_L,\Pi_R)}(I_L,I_R)_{D6}
\xrightarrow{\Phi}q_{D4}.
]

Questa catena è un diagramma di lavoro, non un'identificazione ontologica. D4 compare come codifica dell'osservazione, non come sorgente causale della luce. La dinamica dell'oggetto può essere modellata separatamente e collegata al segnale attraverso la dipendenza temporale.

Sono ammesse anche relazioni trasversali: D2↔D3 per sezioni e superfici; D3↔D5 per interazione luce-materia; D3↔D6 per proiezione; D6↔D4 per codifica; D4↔D2/D3 per realizzazioni geometriche o complessi, quando la mappa è esplicita.

## 4. Architettura matematica degli operatori

Ogni arco deve essere registrato come
[
T_{ij}: (X_i,\mathcal A_i)\longrightarrow (X_j,\mathcal A_j),
]
dove (X_i,X_j) sono spazi dichiarati e (mathcal A_i,mathcal A_j) le strutture pertinenti (topologia, metrica, misura, algebra, probabilità o struttura discreta).

Per ogni operatore si devono indicare:
1. dominio e codominio;
2. definizione e convenzioni;
3. ipotesi e parametri;
4. proprietà (continuità, linearità, equivarianza, iniettività, suriettività, stabilità);
5. perdita d'informazione e condizioni di invertibilità;
6. certificato, dati o protocollo di verifica;
7. stato epistemico e limiti.

Non si presume che gli operatori siano invertibili o che i diagrammi commutino. La commutatività è una proprietà da dimostrare o misurare.

## 5. Matrice di lettura

| Livello | Costruisce | Riceve da | Produce verso | Limite da sorvegliare |
|---|---|---|---|---|
| D0 | riferimenti | — | D1–D3 | punto senza metrica |
| D1 | distanze/direzioni | D0 | D2–D3 | dipendenza dalla metrica |
| D2 | superfici piane/curve | D0–D1 | D3–D6 | piano vs superficie curva |
| D3 | geometria dei corpi | D0–D2 | D4–D6 | modello geometrico vs oggetto fisico |
| D4 | stati e relazioni finite | codifica da altri livelli | analisi discreta | copertura e perdita d'informazione |
| D5 | segnale luminoso fisico | sorgenti e materia | D6 | condizioni di propagazione e misura |
| D6 | immagini/rappresentazioni | D5 e geometria D3 | D4 e stime della scena | problema inverso e fisiologia |

La matrice è una mappa concettuale. Una cella diventa risultato solo quando è associata a un operatore o a un teorema.

## 6. Connessioni trasversali

- **π:** D1–D2, limite (2nR\sin(\pi/n)\to2\pi R); collega approssimazione poligonale e circonferenza.
- **Vesica Piscis:** D2–D3, intersezione di cerchi e di sfere; distinguere corda comune, lente piana e lente sferica.
- **Aurea/superaurea:** D1–D3, rapporti e sezioni; le successioni sono modelli geometrici finché non vengono confrontate con dati.
- **Fibonacci/Zeckendorf:** D1–D4, ricorrenza e rappresentazione; un legame con Q6 richiede una codifica esplicita e testata.
- **Q6 e informazione:** D4–D6, canale binocularmente osservato e codifica; distinguere informazione mutua, capacità del canale e prestazione di un osservatore.
- **Maxwell e geometria:** D3–D5, interazione fra campo, superficie, materiali e condizioni al contorno.
- **Occhio e Panum:** D3–D6, geometria oculare, ottica, fisiologia e dati psicofisici.
- **Mandelbrot:** D2–D4, iterazione e multiscala; Q6 finito non è per questo un frattale.
- **Bach–Escher–Gödel:** D4–D6 come analogie su ricorrenza, prospettiva e codifica; non costituiscono prove matematiche.

## 7. Protocollo scientifico comune

Ogni nota Dk e ogni arco trasversale deve contenere:
A. problema e motivazione;  
B. definizioni e notazione;  
C. enunciati e ipotesi;  
D. costruzione/derivazione;  
E. codice, dati e certificati;  
F. risultati;  
G. limiti e falsificazioni possibili;  
H. collegamenti ad altri D;  
I. problemi aperti;  
J. bibliografia primaria e secondaria.

### Etichette epistemiche

- **PROVED:** dimostrazione matematica completa.
- **EXACT_CERTIFICATE:** certificato esatto riproducibile.
- **NUMERIC:** risultato numerico, con protocollo e tolleranze.
- **CONDITIONAL:** valido sotto ipotesi dichiarate.
- **MODELLO DA VERIFICARE:** modello costruito ma non validato.
- **OPEN:** problema non risolto.
- **BLOCKED:** prerequisiti o dati mancanti.

Non promuovere un risultato numerico a teorema; non promuovere un modello geometrico a validazione fisiologica; non promuovere una codifica osservativa a legge dinamica predittiva.

## 8. Priorità di lavoro

1. Stabilizzare definizioni e convenzioni D0–D6.
2. Registrare gli operatori e le loro proprietà.
3. Collegare i documenti già esistenti senza duplicare risultati.
4. Separare codifica Q6 e previsione temporale.
5. Inserire D5 come fisica della luce e D6 come osservazione/proiezione, mantenendoli autonomi.
6. Solo dopo, redigere una sintesi narrativa complessiva.

## 9. Criterio di completamento

L'architettura è coerente quando ogni affermazione trasversale ha un arco tipizzato, ogni arco ha uno stato epistemico, ogni risultato rimanda a un certificato o a una fonte, e nessuna analogia è presentata come equivalenza. Questa documentazione definisce il programma; non dichiara dimostrato un teorema unificato D0–D6.


## 10. Letteratura disciplinare

La bibliografia ragionata e il crosswalk delle fonti per ciascun dominio e arco sono mantenuti in [`D0_D6_LITERATURE_REVIEW.md`](D0_D6_LITERATURE_REVIEW.md). La rassegna distingue fonti primarie, testi specialistici, standard, strumenti trasferibili e analogie interpretative; non usa la letteratura come validazione automatica delle ipotesi Q6. Ogni claim dovrà essere collegato a capitolo, teorema, pagina o protocollo specifico.


## 11. D4 — complesso cubicale e Hodge discreta

L'audit specifico del 3-scheletro cubicale del 6-cubo è documentato in [Q6_CUBICAL_HODGE_AUDIT.md](Q6_CUBICAL_HODGE_AUDIT.md). La nota fissa orientazioni, matrici di bordo, co-bordo, prodotti interni e Laplaciani; distingue il Betti superiore 49 del 3-scheletro dai 49 stati misti della partizione ANOVA. L'identificazione fra i due spazi resta OPEN. Lo script riproducibile è [audit_q6_cubical_hodge.py](../scripts/audit_q6_cubical_hodge.py), eseguito dal workflow [q6-cubical-hodge-audit.yml](../.github/workflows/q6-cubical-hodge-audit.yml).


### 11.1 Mappa fra i 49 stati misti e le armoniche cubicali

L'audit D4 costruisce ora un isomorfismo lineare esatto fra il sottospazio coordinato dei 49 stati misti e `H^3) del 3-scheletro cubicale. La costruzione usa la base RREF di `ker(partial_3)` su `Q` e un ordinamento lessicografico esplicito: è quindi un'identificazione **non canonica**, non una legge geometrica già derivata.

Il confronto dei caratteri mostra che non esiste un isomorfismo equivarante per l'azione naturale `S3 x S3` di permutazione separata delle coordinate dei due fattori. Il NO-GO è limitato a questa azione; le azioni di gruppi più ampi e la corrispondenza naturale restano aperte. Dettagli e certificato riproducibile: [Q6_CUBICAL_HODGE_AUDIT.md](Q6_CUBICAL_HODGE_AUDIT.md).


### 11.2 Simmetria comune dei 49: rotazione ciclica diagonale

Il NO-GO per l'equivarianza sotto S3 x S3 non elimina ogni simmetria condivisa. La costruzione D4 individua il sottogruppo diagonale C3, che ruota simultaneamente le coordinate dei due fattori. Le rappresentazioni sui 49 stati misti e sulle armoniche cubicali hanno carattere comune (49,1,1).

La proiezione di Reynolds fornisce un intertwiner razionale esplicito, verificato di rango 49 e con identità M A = A P. La mappa è dunque C3-equivarante, ma dipende dalle basi e dal seme scelti; non va confusa con una corrispondenza canonica universale. Il certificato riproducibile e lo stato del CI sono riportati in Q6_CUBICAL_HODGE_AUDIT.md.
