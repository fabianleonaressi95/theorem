# D0–D6 — Rassegna bibliografica e mappa della letteratura

**Stato:** bibliografia di lavoro, non revisione sistematica esaustiva  
**Data:** 2026-12-15  
**Scopo:** collegare ciascun dominio D0–D6 alla letteratura matematica, fisica, ottica, neuroscientifica e informatica pertinente; distinguere risultati consolidati, strumenti trasferibili e ipotesi specifiche del progetto Q6.

## 1. Regola di lettura

La letteratura citata stabilisce risultati nei rispettivi domini. Non dimostra automaticamente:
- che la partizione Q6 sia un modello fisiologico della visione;
- che un codice Q6 sia una rappresentazione ottimale o universale;
- che una matrice di transizione descrittiva sia una legge dinamica predittiva;
- che rapporti aurei o superaurei governino soglie percettive;
- che analogie tra geometria, musica, arte e logica siano equivalenze matematiche.

Per ogni riferimento annotare: domanda a cui risponde, teorema/dato utilizzabile, ipotesi, scala, dominio di validità e differenza rispetto alla domanda Q6.

## 2. Mappa rapida per dominio

| Dominio | Letteratura di riferimento | Uso legittimo nel progetto | Non autorizza a concludere |
|---|---|---|---|
| D0 | Hilbert; Euclide; Tarski | assiomi, incidenza, ruolo di punto e struttura aggiunta | che un punto isolato abbia già metrica |
| D1 | Euclide; Coxeter; Stillwell | rette, distanza, cerchio, poligoni, limiti geometrici | che una successione scelta sia legge fisica |
| D2 | Coxeter; do Carmo; geometria delle intersezioni | Vesica, curve, superfici, sezioni e costruzioni | che una costruzione 2D implichi una dinamica 3D |
| D3 | do Carmo; O'Neill; Coxeter | sfera, curvatura, immersioni, sezioni, poliedri | che la geometria ideale equivalga all'anatomia |
| D4 | MacWilliams–Sloane; Serre; Hatcher; Eckmann; Dodziuk; Whitney | codici, gruppi, complessi, coomologia e Hodge discreto | che i 64 stati abbiano già una legge di gruppo naturale o una dinamica |
| D5 | Maxwell; Jackson; Born–Wolf; Hecht; Berns | campi EM, propagazione, ottica, radiometria e colorimetria | che lo spettro ottico coincida con uno spettro operatoriale Q6 |
| D6 | Howard–Rogers; Ogle; Atchison–Smith; Hubel; Marr | ottica oculare, stereopsi, disparità, fusione, visione | che un modello sintetico validi Panum o la fisiologia umana |
| Trasversale | Shannon; Cover–Thomas; Takens; Kantz–Schreiber | informazione, ricostruzione, embedding e previsione | che più stati o più variabili migliorino sempre la previsione |
| Multiscala | Mandelbrot; Falconer; Barnsley | iterazione, autosimilarità, dimensione frattale | che Q6 finito sia un frattale senza un limite/iterazione definita |
| Codifica numerica | Zeckendorf; Lekkerkerker; Graham–Knuth–Patashnik | rappresentazioni Fibonacci e proprietà combinatorie | che la codifica Zeckendorf sia automaticamente adatta alle traiettorie |
| Interpretazione | Hofstadter; letteratura storico-artistica e musicologica | analogie su ricorsione, prospettiva e contrappunto | che Bach–Escher–Gödel costituisca una prova unificante |

## 3. Bibliografia per dominio

### D0 — Punto, incidenza, assiomi e riferimento

1. Euclid, *Elements*, trad. e commento T. L. Heath, 2nd ed., Dover, 1956. Fonte classica per definizioni e costruzioni euclidee; leggere criticamente la distinzione storica fra definizioni, postulati e nozioni comuni.
2. D. Hilbert, *The Foundations of Geometry*, trad. L. Unger, Open Court, 1950/edizioni successive. Riferimento assiomatico per punti, rette, piani, incidenza e struttura geometrica.
3. A. Tarski, *A Decision Method for Elementary Algebra and Geometry*, 2nd ed., University of California Press, 1951. Geometria elementare assiomatizzata e decidibilità.

**Domanda per le note:** quali strutture sono primitive e quali vengono aggiunte? Un punto è un elemento; distanza, orientamento, continuità e metrica richiedono assiomi o dati ulteriori.

### D1 — Retta, cerchio, poligoni e rapporti

1. H. S. M. Coxeter, *Introduction to Geometry*, 2nd ed., Wiley, 1969. Geometria euclidea, proiettiva, poliedri e simmetrie.
2. H. S. M. Coxeter e S. L. Greitzer, *Geometry Revisited*, Random House, 1967; ristampe MAA. Costruzioni e teoremi classici.
3. J. Stillwell, *The Four Pillars of Geometry*, Springer, 2005. Prospettiva storica e strutturale della geometria.
4. T. Heath (ed./trad.), Euclid, *Elements*, Dover, 1956. Costruzioni e proporzioni classiche.

**Uso:** formalizzare il limite poligonale
\[
P_n=2nR\sin(\pi/n)\longrightarrow 2\pi R
\]
e separare identità geometriche da ipotesi su successioni auree/superauree.

### D2 — Piano, Vesica, curve e superfici

1. H. S. M. Coxeter, *Introduction to Geometry*, 2nd ed., Wiley, 1969.
2. M. P. do Carmo, *Differential Geometry of Curves and Surfaces*, 2nd ed., Dover, 2016 (orig. 1976). Curve, superfici, curvatura e geometria intrinseca.
3. J. O'Rourke, *Computational Geometry in C*, 2nd ed., Cambridge University Press, 1998. Intersezioni, algoritmi geometrici e robustezza computazionale.

**Uso:** la Vesica va definita come intersezione di due dischi/cerchi con centri e raggi dichiarati. Per due cerchi congruenti di raggio R e distanza fra i centri d=R, la corda comune è \(\sqrt3R\). In 3D la lente è l'intersezione di due sfere: non confondere la corda della sezione con l'area o il volume della lente.

### D3 — Spazio, sfera, curvatura e poliedri

1. M. P. do Carmo, *Differential Geometry of Curves and Surfaces*, 2nd ed., Dover, 2016.
2. B. O'Neill, *Elementary Differential Geometry*, 2nd ed., Academic Press, 2006.
3. H. S. M. Coxeter, *Regular Polytopes*, 3rd ed., Dover, 1973.
4. P. R. Cromwell, *Polyhedra*, Cambridge University Press, 1997.

**Uso:** sezioni sferiche, coordinate, curvatura, triangolazione, poliedri e simmetrie. La relazione \(r(z)=\sqrt{R^2-z^2}\) è geometria esatta della sfera euclidea. La sua applicazione al globo oculare è una modellizzazione anatomica che richiede parametri e validazione.

### D4 — Q6, algebra finita, codici, topologia e Hodge discreto

1. F. J. MacWilliams e N. J. A. Sloane, *The Theory of Error-Correcting Codes*, North-Holland, 1977. Codici lineari, spazi vettoriali finiti e dualità.
2. J.-P. Serre, *Linear Representations of Finite Groups*, Springer, 1977. Rappresentazioni e irriducibilità; utile per distinguere una partizione combinatoria da una decomposizione di moduli.
3. A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002. Complessi, omologia, coomologia e strumenti topologici.
4. B. Eckmann, “Harmonische Funktionen und Randwertaufgaben in einem Komplex,” *Commentarii Mathematici Helvetici* 17 (1944–45), 240–255. DOI: https://doi.org/10.5169/seals-16340.
5. H. Whitney, *Geometric Integration Theory*, Princeton University Press, 1957. Forme di Whitney e collegamento fra co-catene simpliciali e forme differenziali.
6. J. Dodziuk, “Finite-Difference Approach to the Hodge Theory of Harmonic Forms,” *American Journal of Mathematics* 98(1) (1976), 79–104. DOI: https://doi.org/10.2307/2373615.
7. F. R. K. Chung, *Spectral Graph Theory*, CBMS Regional Conference Series in Mathematics 92, AMS, 1997.

**Uso:** applicare teoria dei gruppi solo dopo aver dichiarato l'azione; applicare Hodge discreto solo dopo aver specificato complesso, orientazioni, prodotto interno, cobordo e aggiunto. I risultati di Dodziuk riguardano approssimazioni con ipotesi geometriche specifiche: non autorizzano da soli una convergenza continua del complesso Q6.

**Vincolo Q6:** conservare \(64=1+7+7+49\) e i 49 stati misti. La partizione rispetto a \((0,0)\) è una classificazione esatta; la decomposizione irriducibile dipende dal gruppo/azione scelti. Tenere distinta la decomposizione Walsh.

### D5 — Luce, elettromagnetismo, ottica e colore

1. J. C. Maxwell, *A Treatise on Electricity and Magnetism*, 3rd ed., Clarendon Press, 1891. Fonte storica primaria per la formulazione classica dell'elettromagnetismo.
2. J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley, 1998 (ristampe/adattamenti successivi). Equazioni di Maxwell, onde, radiazione, condizioni al contorno e scattering.
3. M. Born e E. Wolf, *Principles of Optics*, 7th expanded ed., Cambridge University Press, 1999/ristampa 2020. Ottica elettromagnetica, interferenza, diffrazione, coerenza e formazione delle immagini. DOI edizione digitale: https://doi.org/10.1017/9781108769914.
4. E. Hecht, *Optics*, 5th ed., Pearson, 2017. Testo di riferimento per ottica geometrica e fisica.
5. R. S. Berns, *Billmeyer and Saltzman's Principles of Color Technology*, 3rd ed., Wiley, 2000. Colorimetria, distribuzioni spettrali, osservatore standard e trasformazioni colore.
6. CIE, *Colorimetry*, CIE 15:2018, 4th ed. Standard per definizioni e procedure colorimetriche.

**Uso:** distinguere campo elettromagnetico, radiazione, radiance spettrale, distribuzione di potenza spettrale, risposta dei fotorecettori e segnale neurale. Il colore percepito non è una lettura uno-a-uno della lunghezza d'onda; metamerismo e adattamento vanno trattati esplicitamente.

**Interfaccia D5→D6:** definire sorgente, riflettanza/trasmittanza, geometria, mezzo, spettro incidente e risposta del sensore. Senza questi elementi la mappa luce→immagine resta incompleta.

### D6 — Ottica dell'occhio, retina, binocularità e percezione

1. I. P. Howard e B. J. Rogers, *Binocular Vision and Stereopsis*, Oxford University Press, 1995/1996. Riferimento ampio per geometria binoculare e stereopsi. DOI: https://doi.org/10.1093/acprof:oso/9780195084764.001.0001.
2. I. P. Howard e B. J. Rogers, *Seeing in Depth*, 3 vols., Oxford University Press, 2002–2012. Visione stereoscopica e percezione della profondità.
3. D. A. Atchison e G. Smith, *Optics of the Human Eye*, Butterworth-Heinemann, 2000. Ottica oculare e modelli anatomici.
4. D. H. Hubel, *Eye, Brain, and Vision*, Scientific American Library, 1988. Organizzazione neurofisiologica della visione.
5. D. Marr, *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*, W. H. Freeman, 1982. Livelli computazionali e rappresentazioni visive.
6. A. A. Blank, “Axiomatics of Binocular Vision: The Foundations of Metric Geometry in Relation to Space Perception,” *Journal of the Optical Society of America* 48(5) (1958), 328–334. DOI: https://doi.org/10.1364/JOSA.48.000328.
7. A. L. Ogle, *Researches in Binocular Vision*, W. B. Saunders, 1950. Horopter, disparità e fusione.

**Uso:** separare almeno cinque livelli: geometria del globo, ottica del sistema oculare, formazione dell'immagine retinica, elaborazione neurale e giudizio percettivo. Vieth–Müller e Panum non sono sinonimi: il primo riguarda un luogo geometrico di corrispondenza teorica; la seconda un'area/volume di fusione empiricamente definita e dipendente dalle condizioni sperimentali.

**Vincolo sperimentale:** un audit pinhole-vs-globo sferico non è una simulazione completa di cornea, cristallino, pupilla, retina, aberrazioni e neurofisiologia. Le soglie Q6 vanno confrontate con dati psicofisici solo dopo aver reso omogenee le grandezze angolari, il compito e le condizioni sperimentali.

### Trasversale — Informazione, codifica e canali

1. C. E. Shannon, “A Mathematical Theory of Communication,” *Bell System Technical Journal* 27 (1948), 379–423 e 623–656. DOI: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x.
2. T. M. Cover e J. A. Thomas, *Elements of Information Theory*, 2nd ed., Wiley, 2006. Entropia, informazione mutua, regole della catena, disuguaglianza di elaborazione dei dati e canali.
3. D. J. C. MacKay, *Information Theory, Inference, and Learning Algorithms*, Cambridge University Press, 2003.
4. A. Rényi, “On Measures of Entropy and Information,” *Proceedings of the Fourth Berkeley Symposium* 1 (1961), 547–561.

**Uso:** riportare sempre variabili casuali, distribuzione/ensemble, rumore, stima, intervalli di confidenza e compito. Informazione mutua misurata su un canale non coincide con accuratezza di classificazione, prestazione umana o capacità predittiva temporale.

### Trasversale — Dinamica, ricostruzione e predizione

1. F. Takens, “Detecting Strange Attractors in Turbulence,” in *Dynamical Systems and Turbulence, Warwick 1980*, Lecture Notes in Mathematics 898, Springer, 1981, 366–381. DOI: https://doi.org/10.1007/BFb0091924.
2. H. Kantz e T. Schreiber, *Nonlinear Time Series Analysis*, 2nd ed., Cambridge University Press, 2004.
3. E. Ott, *Chaos in Dynamical Systems*, 2nd ed., Cambridge University Press, 2002.
4. J. P. Crutchfield e K. Young, “Inferring Statistical Complexity,” *Physical Review Letters* 63 (1989), 105–108. DOI: https://doi.org/10.1103/PhysRevLett.63.105.
5. C. W. J. Granger, “Investigating Causal Relations by Econometric Models and Cross-spectral Methods,” *Econometrica* 37(3) (1969), 424–438. DOI: https://doi.org/10.2307/1912791.

**Uso:** distinguere ricostruzione dello stato, osservabilità, identificazione del modello, predizione e causalità. Il teorema di embedding di Takens richiede ipotesi precise su dinamica, varietà, osservabile e campionamento; non giustifica automaticamente una codifica Q6.

**Conseguenza per #1392–#1393:** i test negativi riportati sono risultati circoscritti al protocollo e alle traiettorie esaminate. Suggeriscono di studiare variazioni \(\Delta q\), eventi, regimi e osservabili con ricorrenza, ma non dimostrano che ogni codifica aumentata o ogni raffinamento sia impossibile. Ogni nuova proposta deve battere baseline di persistenza e modelli continui su hold-out indipendente, con controlli contro sparsità e leakage.

### Fibonacci, rapporti aurei e Zeckendorf

1. C. G. Lekkerkerker, “Voorstelling van natuurlijke getallen door een som van Fibonacci-getallen,” *Simon Stevin* 29 (1952), 190–195.
2. E. Zeckendorf, “Représentation des nombres naturels par une somme de nombres de Fibonacci ou de nombres de Lucas,” *Bulletin de la Société Royale des Sciences de Liège* 41 (1972), 179–182.
3. J. L. Brown Jr., “Zeckendorf's Theorem and Some Applications,” *The Fibonacci Quarterly* 2 (1964), 163–168.
4. R. L. Graham, D. E. Knuth e O. Patashnik, *Concrete Mathematics*, 2nd ed., Addison-Wesley, 1994.
5. T. Koshy, *Fibonacci and Lucas Numbers with Applications*, Wiley, 2001.

**Uso:** dimostrare e implementare proprietà della rappresentazione Fibonacci canonica. Per il collegamento a Q6 occorrono una funzione di codifica, un criterio di costo, una nozione di adiacenza e test di stabilità. Il fallimento di una particolare codifica value-based non prova l'impossibilità di tutte le codifiche.

### Frattali, iterazione e multiscala

1. B. B. Mandelbrot, *The Fractal Geometry of Nature*, W. H. Freeman, 1982.
2. K. Falconer, *Fractal Geometry: Mathematical Foundations and Applications*, 3rd ed., Wiley, 2014.
3. M. F. Barnsley, *Fractals Everywhere*, 2nd ed., Academic Press, 1993.
4. A. Douady e J. H. Hubbard, “Étude dynamique des polynômes complexes,” Publications Mathématiques d'Orsay, 1984–1985.

**Uso:** definire iterazione, spazio metrico, attrattore, autosimilarità e dimensione. Una struttura finita a 64 stati non è frattale per analogia: occorre specificare una famiglia di raffinamenti o un limite e dimostrare proprietà di scala.

### Bach, Escher e Gödel — contesto interpretativo

1. D. R. Hofstadter, *Gödel, Escher, Bach: An Eternal Golden Braid*, Basic Books, 1979. Riflessione interdisciplinare su ricorsione, autoriferimento, simmetria, musica e sistemi formali.
2. M. C. Escher, *The Graphic Work of M. C. Escher*, Taschen, varie edizioni; per la lettura matematica affiancare studi storico-artistici e testi di geometria delle tassellazioni.
3. J. S. Bach: studi musicologici specifici per canone, fuga, contrappunto e trasformazioni tematiche; non assumere che una struttura musicale sia isomorfa a una dinamica Q6 senza definire le strutture preservate.

**Regola:** questa sezione offre contesto e analogie. Teoremi di incompletezza, proprietà delle opere di Escher e analisi musicale devono essere citati dalle rispettive fonti disciplinari, non dedotti da Hofstadter come se fosse una fonte primaria per ogni campo.

## 4. Crosswalk: riferimenti → archi della matrice

| Arco / problema | Letteratura da usare | Verifica richiesta nel progetto |
|---|---|---|
| D0→D1: riferimento e metrica | Hilbert; Tarski; Euclide | elencare assiomi e dati aggiunti |
| D1→D2: cerchio e poligoni | Euclide; Coxeter | prova del limite poligonale e delle costruzioni |
| D2↔D3: Vesica e lente sferica | Coxeter; do Carmo | derivazione distinta 2D/3D |
| D3→D5: oggetto illuminato | Maxwell; Jackson; Born–Wolf | modello di illuminazione e interazione materia-luce |
| D5→D6: segnale ottico | Born–Wolf; Hecht; CIE/Berns | radiometria, formazione immagine e risposta sensoriale |
| D3→D6: geometria dell'occhio | Atchison–Smith; Howard–Rogers | modello anatomico/ottico e confronto con dati |
| D6→D4: codifica binocularità→Q6 | Shannon; Cover–Thomas; Howard–Rogers | definire \(\Phi\), rumore, loss, copertura e generalizzazione |
| D4→D4: operatori e Hodge | Hatcher; Eckmann; Whitney; Dodziuk | complesso, orientazioni, inner product, cobordo/aggiunto |
| D4→dinamica: predizione | Takens; Kantz–Schreiber; Crutchfield–Young | baseline, ricorrenza, stato osservabile, hold-out |
| D1/D4: Fibonacci e codifica | Lekkerkerker; Zeckendorf; Graham–Knuth–Patashnik | costo e proprietà della codifica, senza presupporre compatibilità |
| D2/D4: multiscala | Mandelbrot; Falconer; Barnsley | definire limite, operatore iterativo e dimensione |
| D4–D6: analogie culturali | Hofstadter + fonti primarie disciplinari | mantenere il livello interpretativo separato |

## 5. Protocollo per ampliare la bibliografia

Ogni nuovo riferimento entra nel registro solo se accompagnato da:
1. citazione bibliografica completa e DOI/URL stabile quando disponibile;
2. tipologia: fonte primaria, testo specialistico, review, standard o fonte storica;
3. dominio D0–D6 e arco della matrice a cui si applica;
4. claim preciso che supporta;
5. ipotesi e limiti del risultato;
6. stato: letto integralmente, consultato in abstract/indice, oppure da verificare.

Non citare un lavoro soltanto perché contiene parole simili (ad esempio “spectrum”, “projection”, “dimension”, “Hodge”): il significato matematico/fisico deve coincidere.

## 6. Priorità bibliografiche immediate

1. **D5–D6:** completare lettura mirata di Born–Wolf, Atchison–Smith e Howard–Rogers; estrarre definizioni e convenzioni per radianza, nodal points, retina, disparità e Panum.
2. **D4:** confrontare il complesso cubicale Q6 con Hatcher/Whitney/Dodziuk, esplicitando dove i risultati simpliciali si trasferiscono e dove serve una prova cubicale separata.
3. **D6→D4:** usare Shannon e Cover–Thomas per separare informazione mutua, perdita per quantizzazione e prestazione decisionale.
4. **Dinamica:** usare Takens e Kantz–Schreiber come riferimenti metodologici, non come garanzia che la codifica Q6 sia predittiva; includere i risultati negativi #1392 e #1393.
5. **Fibonacci e multiscala:** confrontare la codifica testata con la letteratura di rappresentazione numerica; non trasformare la presenza di \(\varphi\) in prova di una legge dinamica.

## 7. Stato della rassegna

La presente bibliografia è una base disciplinare ragionata e verificabile, non una systematic review né una prova dell'architettura unificata. Prima della pubblicazione delle note, ogni fonte dovrà essere controllata nella specifica edizione e ogni claim dovrà avere un riferimento puntuale a capitolo, teorema, pagina o protocollo sperimentale.
