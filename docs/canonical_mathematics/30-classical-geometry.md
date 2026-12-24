# Canone — geometria euclidea, analitica e proiettiva

### CANON-GEO-001 — Postulati di Euclide (schema)
- status: AX
- requires: euclidean-plane, ordered-field
- depends: CANON-LIN-001, CANON-ARI-001
- statement: Esistono oggetti "punto" e "retta" con: due punti determinano una retta; una retta contiene infiniti punti; si può stendere una retta da un punto; tutti gli angoli retti sono uguali; per un punto fuori da una retta esiste una sola parallela (cinquesimo postulato).
- source: Euclide, *Elementi*, Libro I.
- notes: Il quinto postulato è indipendente dalle prime quattro (vedi CANON-GEO-002).

### CANON-GEO-002 — Indipendenza del quinto postulato
- status: E
- requires: euclidean-plane, non-euclidean-geometry
- depends: CANON-GEO-001
- statement: Esistono modelli di geometria che soddisfano i primi quattro postulati ma non il quinto: geometrie iperbolica (Beltrami, Poincaré) ed ellittica.
- source: Lobachevskij, Bolyai 1820s; Beltrami 1868; Poincaré.
- notes: `non-euclidean-geometry` va aggiunto al vocabolario dei prerequisiti.

### CANON-GEO-003 — Somma degli angoli interni di un triangolo
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-001, CANON-GEO-010
- statement: In un triangolo piano euclideo la somma degli angoli interni è $\pi$.
- source: Euclide I.32.
- notes: Equivalente al quinto postulato; fallisce nelle geometrie non euclidee.

### CANON-GEO-004 — Teorema di Talete
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-001
- statement: Se una retta interseca due lati di un triangolo in punti distinti dagli estremi, è parallela al terzo lato sse divide i due lati nella stessa proporzione.
- source: Euclide VI.2; noto come teorema di Talete.
- notes: Versione generalizzata: fascio di rette parallele taglia segmenti proporzionali.

### CANON-GEO-005 — Teorema di Pitagora
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-001
- statement: In un triangolo rettangolo, il quadrato dell'ipotenusa è la somma dei quadrati dei cateti: $c^2=a^2+b^2$.
- source: Euclide I.47.
- notes: Oltre 370 dimostrazioni note; generalizza a spazi euclorei (CANON-GEO-021).

### CANON-GEO-006 — Teorema di Talete sulla circonferenza (angolo iscritto)
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-001
- statement: Un angolo iscritto in una circonferenza è la metà dell'angolo al centro che sottende lo stesso arco; in particolare l'angolo iscritto in una semicirconferenza è retto (Teorema di Talete).
- source: Euclide III.20–III.21.
- notes: Base della teoria delle coniche e della trigonometria.

### CANON-GEO-007 — Potenza di un punto rispetto a una circonferenza
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-006
- statement: Per un punto $P$ e una circonferenza di centro $O$ raggio $r$, la potenza $\mathrm{Pow}(P)=|PO|^2-r^2$ è costante lungo le rette per $P$; per una secante che interseca in $A,B$: $PA\cdot PB=|\mathrm{Pow}(P)|$; per una tangente: $PT^2=|\mathrm{Pow}(P)|$.
- source: Classico; Apollonio.
- notes: Unifica corde, secanti e tangenti; base dell'asse radicale.

### CANON-GEO-008 — Asse radicale e circonferenze ortogonali
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-007
- statement: Il luogo dei punti di uguale potenza rispetto a due circonferenze è una retta (l'asse radicale); due circonferenze sono ortogonali sse la distanza dei centri è $\sqrt{r_1^2+r_2^2}$, equivalente a $\mathrm{Pow}_{C_1}(O_2)=r_2^2$.
- source: Classico.
- notes: La potenza con segno gestisce i casi interni/esterni.

### CANON-GEO-009 — Similitudine, omotetia e inversione
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-001, CANON-GEO-004
- statement: Le similitudini del piano sono composizioni di omotetie, rotazioni, traslazioni e riflessioni; l'inversione $z\mapsto 1/z$ (in $\mathbb C$) scambia circonferenze e rette e preserva gli angoli.
- source: Classico; Eulero, geometria inversiva.
- notes: L'inversione è anti-conforme; estende la geometria euclidea a quella circolare.

### CANON-GEO-010 — Teoremi di Ceva e Menelao
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-005, CANON-GEO-006
- statement: Ceva: cevi concorrenti sse $\frac{BD}{DC}\frac{CE}{EA}\frac{AF}{FB}=1$ (con segmenti diretti). Menelao: trasversale che interseca i lati (estesi) sse $\frac{BD}{DC}\frac{CE}{EA}\frac{AF}{FB}=-1$.
- source: Menelao I secolo; Ceva 1678.
- notes: Versioni metriche e proiettive; base della trigonometria del triangolo.

### CANON-GEO-011 — Teoremi di Desargues e Pappo
- status: E
- requires: projective-plane
- depends: CANON-GEO-001
- statement: Desargues: due triangoli in prospettiva centrale (rette congiungenti vertici corrispondenti concorrenti) sono in prospettiva assiale. Pappo: su due rette, i tre punti di intersezione delle congiungenti incrociate sono allineati.
- source: Desargues 1639; Pappo.
- notes: Desargues vale in spazi proiettivi di dimensione $\geq3$ e, per il piano, è equivalente all'assioma di Desargues.

### CANON-GEO-012 — Teorema di Pascal e Brianchon
- status: E
- requires: projective-plane
- depends: CANON-GEO-011
- statement: Pascal: i tre punti di intersezione dei lati opposti di un esagono inscritto in una conica sono allineati. Brianchon (duale): le diagonali che congiungono vertici opposti di un esagono circoscritto a una conica sono concorrenti.
- source: Pascal 1640; Brianchon 1806.
- notes: Fondamento della geometria proiettiva delle coniche.

### CANON-GEO-013 — Sezione aurea
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-005
- statement: Il segmento è diviso in sezione aurea quando $\frac{AB}{AC}=\frac{AC}{CB}=\varphi=\frac{1+\sqrt5}{2}$; il pentagono regolare e il dodecaedro realizzano $\varphi$; $\varphi$ è l'unica radice positiva di $x^2=x+1$.
- source: Euclide II.11; definizione in *Elementi* VI.30.
- notes: Base della proporzione divina e di molte costruzioni classiche.

### CANON-GEO-014 — Circonferenza: area e circonferenza
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-001
- statement: L'area del cerchio è $\pi r^2$ e la circonferenza $2\pi r$; $\pi$ è trascendente (Lindemann 1882).
- source: Archimede, quadratura del cerchio; Lindemann.
- notes: La quadratura esatta con riga e compasso è impossibile.

### CANON-GEO-015 — Formula di Erone e formula dell'area
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-005
- statement: Per un triangolo di lati $a,b,c$ e semiperimetro $s$: area $=\sqrt{s(s-a)(s-b)(s-c)}$; vale anche l'area $=\frac12 ab\sin C$.
- source: Erone, *Metrica*.
- notes: Generalizza il teorema di Pitagora; legata alla formula di Tartaglia.

### CANON-GEO-016 — Teoremi della mediana e di Apollonio
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-005
- statement: La mediana divide il triangolo in due parti di uguale area; $b^2+c^2=2(m_a^2+(a/2)^2)$ dove $m_a$ è la mediana relativa ad $a$.
- source: Apollonio, *Coniche* I.4.
- notes: Generalizza Pitagora.

### CANON-GEO-017 — Retta di Eulero e cerchio dei nove punti
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-010, CANON-GEO-006
- statement: Ortocentro, baricentro e circumcentro di un triangolo sono allineati sulla retta di Eulero con $OG:GH=1:2$; il cerchio dei nove punti passa per i punti medi dei lati, i piedi delle altezze e i punti medi tra ortocentro e vertici.
- source: Eulero; Feuerbach 1822.
- notes: Il raggio del cerchio dei nove punti è metà di quello della circonferenza circoscritta.

### CANON-GEO-018 — Teoremi di Ceva metrico e trigonometrico
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-010
- statement: Versione trigonometrica di Ceva: $\frac{\sin\angle BAD}{\sin\angle DAC}\cdot\frac{\sin\angle ABE}{\sin\angle EBC}\cdot\frac{\sin\angle BCF}{\sin\angle FCA}=1$ per ceviane concorrenti.
- source: Classico.
- notes: Collega geometria sintetica e trigonometria.

### CANON-GEO-019 — Teorema di Carnot e di Fagnano
- status: E
- requires: euclidean-plane
- depends: CANON-GEO-006, CANON-GEO-015
- statement: Carnot: per un triangolo inscritto/circoscritto a una conica, somme di distanze da fuochi/directrix costanti. Fagnano: il perimetro del triangolo di pedal di un punto interno è minimo sse è il triangolo di pedal dell'ortocentro.
- source: Classico.
- notes: Riflessioni del perimetro; base dei problemi di Didone.

### CANON-GEO-020 — Coniche: classificazione e proprietà focali
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-001, CANON-GEO-013
- statement: Le coniche non degeneri sono ellissi ($\Sigma PF_i=2a$), iperboli ($|PF_1-PF_2|=2a$) e parabole (distanza dal fuoco = distanza dalla direttrice); la sezione aurea compare in pentagono e dodecaedro.
- source: Apollonio, *Coniche*.
- notes: Base della geometria analitica.

### CANON-GEO-021 — Teorema di Pitagora generalizzato (spazi euclorei)
- status: E
- requires: inner-product-space
- depends: CANON-GEO-005, CANON-LIN-009
- statement: In uno spazio euclideo di dimensione finita, $\|x+y\|^2=\|x\|^2+\|y\|^2+2\langle x,y\rangle$; per $x\perp y$, $\|x+y\|^2=\|x\|^2+\|y\|^2$.
- source: Algebra lineare classica.
- notes: Il teorema di Pitagora è il caso bidimensionale.

### CANON-GEO-022 — Formula di Eulero per i poliedri
- status: E
- requires: cell-complex, graph
- depends: CANON-GEO-001
- statement: Per un poliedro convesso: $V-E+F=2$.
- source: Eulero 1758.
- notes: Generalizza a $\chi=V-E+F$ per superfici; legato a omologia.

### CANON-GEO-023 — Classificazione dei solidi platonici
- status: E
- requires: euclidean-space, cell-complex
- depends: CANON-GEO-022, CANON-GEO-013
- statement: Esistono esattamente 5 poliedri regolari convessi: tetraedro, esaedro, ottaedro, dodecaedro, icosaedro.
- source: Teeteto, *Timeo* di Platone; classificazione classica.
- notes: Dimostrazione con la formula di Eulero e gli angoli diedri.

### CANON-GEO-024 — Teorema di Pick
- status: E
- requires: euclidean-plane, rat-field
- depends: CANON-GEO-022
- statement: Per un poligono con vertici in $\mathbb Z^2$: area $=I+\frac{B}{2}-1$ dove $I$ = punti interni, $B$ = punti sul bordo.
- source: Pick 1899.
- notes: Collega geometria e aritmetica.

### CANON-GEO-025 — Formula dello shoelace
- status: E
- requires: euclidean-plane, rat-field
- depends: CANON-GEO-024
- statement: L'area di un poligono con vertici $(x_i,y_i)$ è $A=\frac12\left|\sum_i (x_i y_{i+1}-x_{i+1}y_i)\right|$.
- source: Classico; algoritmo computazionale.
- notes: Generalizza Pick a coordinate reali.

### CANON-GEO-026 — Vesica piscis: definizione e costruzione
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-007, CANON-GEO-008
- statement: La vesica piscis è la regione comune a due circonferenze di raggio $r$ i cui centri distano $r$; i punti di intersezione formano due triangoli equilateri; l'altezza della vesica è $r\sqrt3$ e la larghezza $r$.
- source: Geometria sacra classica; equivalente alla costruzione di Euclide I.1.
- notes: La vesica è il caso limite in cui le due circonferenze si intersecano nei punti che determinano triangoli equilateri.

### CANON-GEO-027 — Vesica piscis: area esatta
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-026, CANON-GEO-014
- statement: L'area della vesica piscis con raggi $r$ e distanza dei centri $r$ è $A=\left(\frac{2\pi}{3}-\frac{\sqrt3}{2}\right)r^2$.
- source: Calcolo classico; formula dell'area di intersezione di due cerchi.
- notes: $A\approx1.228\,r^2$; la vesica ha area maggiore del triangolo equilatero inscritto ma minore del quadrato di lato $r$.

### CANON-GEO-028 — Vesica piscis: proprietà proiettive e invertive
- status: E
- requires: euclidean-plane, projective-geometry
- depends: CANON-GEO-026, CANON-GEO-009
- statement: La vesica piscis è inviata in se stessa (o in una configurazione simile) dall'inversione rispetto a una circonferenza concentrica; le due circonferenze sono ortogonali alla circonferenza di inversione passante per i punti di intersezione.
- source: Geometria inversiva; audit del repository `audits/VESICA_THREE_CIRCLE_GOLDEN_HOMOTHETY_2026-11-23.md`.
- notes: La struttura a tre cerchi mutuamente tangenti produce una gerarchia di omotetie in rapporto $\varphi$ (vedi CANON-GEO-029).

### CANON-GEO-029 — Vesica a tre cerchi: omotetia aurea
- status: N
- requires: euclidean-plane, real-field
- depends: CANON-GEO-026, CANON-GEO-013, CANON-GEO-028
- statement: Tre cerchi di raggio $R$ con centri ai vertici di un triangolo equilatero di lato $R$ determinano sei punti di intersezione le cui direzioni dal centroide sono sei raggi equispaziati di $60^\circ$; una scala $R_n=R_0\varphi^{-n}$ produce una gerarchia auto-simile.
- source: Audit esatto del repository: `audits/VESICA_THREE_CIRCLE_GOLDEN_HOMOTHETY_2026-11-23.md` (branch `sphere-streamlit-prototype`).
- notes: Il numero di raggi resta 6 a ogni scala; non produce 8 o 10 raggi (test negativo documentato).

### CANON-GEO-030 — Vesica piscis e sezione aurea
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-026, CANON-GEO-013
- statement: Il rettangolo che ha per lati l'altezza e la larghezza della vesica ha rapporto $\sqrt3:1$; la sezione aurea emerge nella configurazione a tre cerchi mutuamente tangenti e nella pentola di soddy (teorema di Descartes).
- source: Geometria sacra; teorema di Descartes sui cerchi mutuamente tangenti.
- notes: La vesica non contiene direttamente $\varphi$; il rapporto aureo appare nella gerarchia di scale e nella configurazione a tre cerchi.

### CANON-GEO-031 — Geometria proiettiva: dualità
- status: E
- requires: projective-geometry
- depends: CANON-GEO-011, CANON-GEO-012
- statement: Nello spazio proiettivo, punti e iperpiani sono duali; ogni teorema proiettivo ha un duale che si ottiene scambiando "punto"↔"iperpiano" e "sovrapposizione"↔"connessione".
- source: Poncelet; fondamento della geometria proiettiva.
- notes: Pascal↔Brianchon è l'esempio classico.

### CANON-GEO-032 — Invariante cross-ratio
- status: E
- requires: projective-geometry
- depends: CANON-GEO-031
- statement: Il cross-ratio di quattro punti su una retta proiettiva è invariante per proiettività; caratterizza le proiettività della retta.
- source: Classico; fondamento della geometria proiettiva.
- notes: Estensione a quattro rette concorrenti; base della teoria delle coniche.

### CANON-GEO-033 — Geometria analitica: coordinate e distance
- status: E
- requires: euclidean-plane, real-field
- depends: CANON-GEO-001, CANON-LIN-001
- statement: Ogni punto del piano euclideo è univocamente determinato da una coppia di coordinate reali; la distanza euclidea è $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$.
- source: Cartesio, *Geometria* 1637; Fermat.
- notes: Fondamento del passaggio dalla geometria sintetica a quella analitica.

### CANON-GEO-034 — Geometria affine: baricentro e convessità
- status: E
- requires: affine-space
- depends: CANON-GEO-001, CANON-LIN-001
- statement: Il baricentro di un insieme di punti è la media pesata; l'inviluppo convesso è l'insieme dei punti che sono combinazioni convesse.
- source: Classico.
- notes: Base della programmazione lineare e della teoria dei giochi.

### CANON-GEO-035 — Geometria euclidea tridimensionale: solidi platonici e tassellazioni
- status: E
- requires: euclidean-space
- depends: CANON-GEO-023, CANON-GEO-022
- statement: I cinque solidi platonici piastrellano lo spazio solo in combinazioni limitate; il cubo piastrella $\mathbb R^3$; il dodecaedro e l'icosaedro no.
- source: Classico.
- notes: Classificazione delle tassellazioni regolari dello spazio.

### CANON-GEO-036 — Teorema di Dehn: impossibilità della duplicazione del cubo
- status: E
- requires: euclidean-space, real-field
- depends: CANON-GEO-005
- statement: Non esiste una costruzione con riga e compasso che duplichi il volume di un cubo o che trisecchi un angolo generico.
- source: Dehn 1901; risolto negativamente.
- notes: Basato sull'invariante di Dehn; fondamento della teoria delle costruzioni.

### CANON-GEO-061 — Intersezione di sfere e circonferenze: condizione di non vuoto
- status: E
- requires: euclidean-space
- depends: CANON-GEO-026
- statement: Due sfere (o circonferenze) di raggi $R_i,R_{i+1}$ con centri a distanza $d$ si intersecano se e solo se $|R_i-R_{i+1}|\le d\le R_i+R_{i+1}$; l'intersezione è una sfera (o circonferenza) di dimensione minore.
- source: Geometria elementare.
- notes: Condizione esatta alla base delle "catene di sfere" SOLAR-CIRCLE-CHAIN-001; vale anche per le sezioni planari dei coni luminosi.
