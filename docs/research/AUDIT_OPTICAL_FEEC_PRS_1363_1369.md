# Audit matematico-computazionale PR ottiche e FEEC #1363–#1369

**Data:** 15 dicembre 2026. **Esito:** materiale sperimentale utile, ma alcune conclusioni superano quanto dimostrato dai sorgenti e dagli output. Nessuna promozione a PROVED senza prova o certificato.

## 1. Distinzione fondamentale: partizione di stati vs decomposizione ANOVA

Sia \(T=\{0,\ldots,7\}\), \(Q=T_L\times T_R\). Scelto 0 in ciascun fattore, i 64 stati si partizionano come insiemi:
\[
Q=\{(0,0)\}\sqcup((T_L\setminus\{0\})\times\{0\})
\sqcup(\{0\}\times(T_R\setminus\{0\}))
\sqcup((T_L\setminus\{0\})\times(T_R\setminus\{0\})),
\]
con cardinalità \(1+7+7+49\).

La decomposizione ANOVA di \(\mathbb R^Q\), invece, è
\[
\mathbb R^Q=\langle1\rangle\oplus(U_L^0\otimes\langle1\rangle)
\oplus(\langle1\rangle\otimes U_R^0)\oplus(U_L^0\otimes U_R^0),
\]
dove \(U_L^0,U_R^0\) sono spazi di funzioni a media zero. Le dimensioni coincidono, ma i sottospazi ANOVA non sono spazi di funzioni supportate sui quattro blocchi di stati. Le PR #1363/#1368 costruiscono proiettori ANOVA su funzioni; #1364/#1367 classificano singoli stati tramite l'etichetta 0. Serve un ponte esplicito: la coincidenza delle dimensioni non basta.

## 2. PR #1363 — trasporto anisotropo

I test su U, D, F mostrano commutatori prossimi alla precisione macchina; O e R mostrano leakage. Questo sostiene esempi numerici nel modello implementato, non l'affermazione universale iff. Il codice testa cinque famiglie, e a livello k=1 usa soltanto
\[
L_1=M_1^{-1}(d_0M_0d_0^T+d_1^TM_2d_1),\quad M_0=M_2=I,\quad M_1\text{ diagonale}.
\]
Non tratta masse non diagonali né tutte le forme FEEC.

**Lemma candidato, livello vertice:** per il Laplaciano pesato del grafo prodotto X×Y, il criterio di preservazione ANOVA è che i pesi sugli archi X siano indipendenti dalle coordinate Y e viceversa. Sotto questa ipotesi il Laplaciano si separa in \(L_X\otimes I+I\otimes L_Y\), preservando costanti, componenti a media zero e il loro prodotto. La necessità va provata usando l'invarianza delle funzioni dipendenti da un solo fattore e gli elementi fuori diagonale del Laplaciano. La prova non è presente nello script né nella nota: stato NUMERIC/CANDIDATE. Il livello k=1 resta audit specifico, non teorema FEEC generale.

## 3. PR #1364 — mappa campionamento → Q6

Il JSON registra states_reached=63, max_possible=64 e surjective=false. La nota dichiara invece 64/64 e il verdetto dice “surjective on test scene”: contraddizione certa. Il campione non dimostra suriettività, ma neppure prova che il sessantaquattresimo stato sia irraggiungibile in assoluto; occorrono testimoni o una prova.

La zona 0 non è il punto neutro/fissazione: con la regola implementata, h=0 e v<0 produce 0, mentre h=0 e v≥0 produce 1. L'etichetta 0 è una cella della partizione, non “assenza di deviazione”. Perciò classificare a=0 o b=0 come canale di riferimento non ha giustificazione geometrica.

Il controllo monoculare non rimuove un canale in una simulazione: assegna per definizione le classi {1,7_L} e {1,7_R}. È tautologico rispetto alla classificazione. La soglia |hR-hL|≤0.02 è una soglia sintetica in radianti, non una calibrazione fisiologica di Panum; dipendenza da eccentricità, contrasto, blur e stimolo non è modellata.

**Correzioni:** allineare JSON e testo sul 63/64; indicare lo stato mancante; distinguere copertura empirica da suriettività; definire una zona neutra centrata e calibrata; simulare davvero la rimozione di un occhio; rinominare il controllo Panum come test sintetico.

## 4. PR #1366 — validazione del modello ottico

\(R_LH_L+R_RH_R=I\) è una condizione algebrica di ricostruzione/left-inverse in un modello lineare con spazi definiti. Non è da sola una legge fisiologica di fusione.

Il riferimento “JOV 2020 ideal observer per fusione” non è supportato dai metadati della nota. Il lavoro identificabile Cottaris, Wandell, Rieke & Brainard (2020), *A computational observer model of spatial contrast sensitivity*, Journal of Vision 20(7):17, DOI 10.1167/jov.20.7.17, tratta un osservatore computazionale per sensibilità al contrasto spaziale; non dimostra fusione binoculare lineare. Wallis & Georgeson (2012), “What is Binocular Fusion?”, DOI 10.1068/id220, discutono risultati non spiegati dalla semplice media aritmetica per bordi sfocati; Georgeson & Wallis (2014), DOI 10.1111/opo.12108, modellano fusione, soppressione e diplopia in funzione di disparità e blur.

**Correzioni:** completare Cottaris et al. (2020) ma non citarlo come prova di fusione; rimuovere o identificare “Georgeson & Wallis (1976)”; presentare l'identità come condizione matematica; distinguere sommazione, media, combinazione non lineare, matching, soppressione e diplopia; eliminare “VALIDATO” come verdetto fisiologico generale.

## 5. PR #1367 — spettro, luce e Q6

Il codice calcola sei risposte globali dei coni sommando tutte le sorgenti; calcola le coordinate retiniche indipendentemente da tali risposte; calcola fused=fusion(imgL,imgR), ma fused non viene usato per costruire Q6. Q6 è costruito dalle immagini separate. Quindi non è implementata la composizione luce→coni→immagini→fusione→Q6: sono sottoprocedure parallele. La media delle coordinate angolari dei due occhi richiede inoltre una calibrazione in un riferimento comune.

La matrice 6×40 ha colonne per 40 sorgenti con profili spettrali e posizioni già fissati. Il suo rango non è il rango dell'operatore dal campo radiativo continuo a sei numeri e non ha il dominio dei 40×7 gradi di libertà dichiarati. “8×8 → 64 stati” è cardinalità, non rango lineare: la quantizzazione è discreta/non lineare.

**Errore Zernike:** la funzione somma(2n+1) restituisce \((N+1)^2\), ma i modi Zernike standard ammessi hanno m=-n,-n+2,…,n: n+1 modi al grado radiale n. Il totale fino a N è \((N+1)(N+2)/2\), quindi per N=2,3,4,5 i totali sono 6,10,15,21, non 9,16,25,36. Il testo riporta già la sequenza triangolare, in contraddizione col codice.

Le curve dei coni sono funzioni schematiche dichiarate come tali; non sono fondamentali misurate. Non è modellata la PSF oculare, la trasmissione spettrale, la pupilla né il mosaico retinico. Stato: simulazione esplorativa, non pipeline fisiologica end-to-end.

**Correzioni:** costruire operatori davvero composabili; mantenere i due canali separati fino al matching; definire domini/codomini e rango solo per mappe lineari; correggere Zernike; qualificare il modello come sintetico.

## 6. PR #1368 — massa di Hodge anisotropa

È valido come audit numerico del Laplaciano pesato sulle 0-cochain del 6-cubo: conteggi cellulari \(3^6=729\), controllo di composizione delle mappe di bordo e proiettori ANOVA di dimensioni 1,7,7,49. Per \(\Delta_0=D_1M_1D_1^T\), i test mostrano leakage vicino a zero per una massa diagonale fattorizzata e leakage positivo per una massa diagonale generica.

Limiti: solo 0-forme, M1 diagonale, M0=I; non Laplaciano di Hodge completo, non masse non diagonali, non convergenza al continuo. Una prescrizione factor e una generic non provano un iff. Le masse cochain astratte non sono automaticamente masse FEEC geometriche: servono mappa di elemento, metrica e prodotto interno coerenti.

**Correzione:** chiamarlo audit numerico di \(\Delta_0\); rimuovere iff; lasciare k≥1, masse non diagonali e limite continuo come OPEN.

## 7. PR #1369 — quantizzazione Lloyd/k-means

Il JSON riporta 36 stati distinti su 64; matching delle etichette vicino alla soglia sintetica 0.264 contro 0.953 per la regola ad-hoc. È un confronto fra due specifiche regole, non prova che una quantizzazione ottima in generale distrugga la coerenza di Panum.

Il docstring parla di k-means pesato e gradiente spettrale, ma il codice usa distanza euclidea e medie aritmetiche non pesate. Lloyd trova un punto stazionario locale, non garantisce il minimo globale. Le tassonomie dei due occhi sono apprese separatamente; l'ordinamento dei centroidi per round(Cx/0.15) e segno di Cy non certifica corrispondenze omologhe. La label 0 è arbitraria, non un riferimento neutro. Il test di stabilità usa distanze minime non biunivoche, misura solo l'occhio L e non confronta le partizioni; sigma=0.05 non è definito come perturbazione del 10%.

**Correzioni:** chiamare il metodo Lloyd empirico; introdurre allineamento comune o matching biunivoco dei cluster; multi-start e dispersione; indice di stabilità delle partizioni; includere davvero i pesi spettrali se dichiarati; funzione di costo con geometria binoculare e tolleranza fusiva calibrata.

## 8. Matrice degli esiti

| PR | Parte sostenuta | Problema decisivo | Stato raccomandato |
|---|---|---|---|
| #1363 | esempi numerici preservazione/leakage; lemma vertex candidato | iff non dimostrato; k=1 limitato | NUMERIC / CANDIDATE |
| #1364 | mappa deterministica; 63 stati nel campione | testo contraddice JSON; zero non neutro; monocular test tautologico | NUMERIC / OPEN |
| #1366 | identità di ricostruzione lineare | JOV 2020 non pertinente alla fusione; generalizzazione eccessiva | CONDITIONAL |
| #1367 | simulazione spettrale/geometrica separata | pipeline non composabile; rango male interpretato; Zernike errato | NUMERIC / MODEL |
| #1368 | audit di \(\Delta_0\) con massa diagonale | solo 0-forme; iff non provato; masse FEEC non stabilite | NUMERIC |
| #1369 | confronto empirico fra due quantizzazioni | k-means non pesato; allineamento/stabilità non validati | NUMERIC / OPEN |

## 9. Ordine di correzione

1. Separare partizione dei 64 stati e decomposizione ANOVA.
2. Correggere #1364: 63/64, riferimento neutro, controllo monoculare.
3. Correggere #1367: composizione, rango, Zernike.
4. Correggere #1366: fonti e portata della ricostruzione lineare.
5. Dimostrare il lemma vertex di #1363 e delimitare #1363/#1368 al livello realmente testato.
6. Correggere #1369: allineamento, costo e stabilità.

## 10. Conclusione

Le PR hanno prodotto una base sperimentale promettente, ma la catena D5–D6 non è ancora dimostrata. Il risultato più solido è che alcuni operatori discreti testati preservano e altri rompono la decomposizione ANOVA. Prima occorre formalizzare il ponte fra decomposizione funzionale e partizione dei 64 stati; poi costruire una pipeline ottica che sia davvero composizione di operatori. Non assegnare PROVED sulla sola base di commutatori numericamente piccoli o della coincidenza delle dimensioni.
