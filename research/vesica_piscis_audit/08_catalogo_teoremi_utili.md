# Catalogo dei teoremi e degli strumenti matematici utili
## Audit integrato: Dalla Vesica Piscis alla sfera, visione binoculare, Q6 e trasporto FEEC

**Scopo.** Questo catalogo raccoglie i risultati matematici che servono davvero alla catena argomentativa della presentazione. Non è un elenco enciclopedico: ogni teorema è collegato a un passaggio preciso, con ipotesi, conclusione, uso consentito e stato epistemico.

**Legenda degli stati**
- **PROVED**: risultato matematico standard o dimostrato nel quadro e con le ipotesi dichiarate.
- **EXACT**: identità algebrica/geometrica esatta.
- **CONDITIONAL**: vero soltanto sotto le ipotesi esplicitate.
- **NUMERIC**: evidenza computazionale finita, non dimostrazione generale.
- **OPEN**: manca una costruzione, una verifica o un'identificazione.
- **HYPOTHESIS**: proposta di modello fisico o interpretazione non dimostrata.

---

## I. Fondamenti: dal punto allo spazio

### T1. Assiomi di metrica — PROVED
Uno spazio metrico è una coppia (X,d), con d:X×X→[0,∞), tale che per ogni x,y,z:
1. d(x,y)=0 se e solo se x=y;
2. d(x,y)=d(y,x);
3. d(x,z)≤d(x,y)+d(y,z).

**Uso:** chiarire che due punti non producono da soli una distanza numerica: occorre una metrica. La metrica euclidea è una scelta strutturale, non una proprietà automaticamente contenuta nel punto.

### T2. Struttura affine e spazio vettoriale associato — PROVED
In uno spazio affine non esiste un'origine privilegiata; la differenza tra due punti è un vettore. Per punti A,B, il vettore AB è indipendente dalla scelta di coordinate. Scelta un'origine O e una base, i punti ricevono coordinate e i vettori componenti.

**Uso:** distinguere punto, vettore, coordinate e origine. Le coordinate cambiano al cambiare del riferimento, l'oggetto geometrico no.

### T3. Norma euclidea e distanza — EXACT
In R^n, con prodotto scalare standard:
d(x,y)=||y−x||₂=√(Σ_i(y_i−x_i)²).
Il modulo di un vettore è la distanza tra i suoi estremi.

**Uso:** passaggio dalla coppia di punti alla misura e alla formula cartesiana.

### T4. Teorema di Pitagora e identità del parallelogramma — PROVED
Per vettori ortogonali u,v, ||u+v||²=||u||²+||v||². In uno spazio con norma indotta da prodotto scalare vale l'identità del parallelogramma:
||u+v||²+||u−v||²=2||u||²+2||v||².

**Uso:** giustificare la metrica euclidea e la composizione di componenti ortogonali; non confondere con una legge universale valida per ogni metrica.

---

## II. Circonferenze, Vesica e sfere

### T5. Asse radicale di due circonferenze — PROVED
Per due circonferenze di centri C₁,C₂ e raggi R₁,R₂, i punti con uguale potenza rispetto alle due circonferenze appartengono a una retta perpendicolare a C₁C₂: l'asse radicale. Se le circonferenze si intersecano in due punti, la corda comune giace sull'asse radicale.

**Uso:** fondare la costruzione della Vesica e distinguere asse radicale da corda comune.

### T6. Corda comune della Vesica — EXACT
Per due circonferenze congruenti di raggio R e distanza tra i centri d≤2R:
L=2√(R²−d²/4).
Per d=R: L=√3R. L è la corda comune, non l'altezza della lente. L'altezza complessiva lungo l'asse dei centri è h=2R−d; per d=R, h=R.

**Dimostrazione:** il triangolo rettangolo formato da un centro, il punto medio della corda e un estremo della corda ha cateti d/2 e L/2 e ipotenusa R.

### T7. Intersezione di due sfere congruenti — EXACT
Per sfere di raggio R con centri C₁,C₂ distanti d≤2R, l'intersezione è un cerchio nel piano perpendicolare a C₁C₂ passante per il punto medio M. Il raggio è r=√(R²−d²/4). Pertanto L=2r: la corda comune della costruzione piana e il diametro del cerchio di intersezione hanno la stessa misura quando i parametri R,d coincidono.

**Condizione:** sfere congruenti. Per raggi diversi il piano radicale resta, ma la formula simmetrica non vale.

### T8. Sezione piana di una sfera — PROVED
Un piano a distanza a dal centro di una sfera di raggio R la interseca in un cerchio di raggio √(R²−a²) per |a|<R; è tangente per |a|=R e non interseca la sfera per |a|>R.

**Correzione essenziale:** ogni sezione piana non degenere di una sfera è un cerchio, anche se il piano è obliquo rispetto a un asse scelto. Le ellissi possono comparire come proiezioni di cerchi o di altre figure, non come sezioni piane euclidee della sfera.

### T9. Teorema di Eulero per poliedri convessi — PROVED
Per un poliedro convesso, V−E+F=2. Per l'icosaedro troncato: V=60, E=90, F=32, quindi 60−90+32=2.

**Uso:** controllo topologico dei conteggi del pallone; non dimostra da solo la metrica o la geometria delle facce.

### T10. Teorema del difetto angolare / Gauss–Bonnet discreto — PROVED
Per una triangolazione di una superficie chiusa, la somma dei difetti angolari ai vertici è 2πχ. Per una superficie topologicamente sferica χ=2, la somma è 4π radianti =720°. Nell'icosaedro troncato, a ogni vertice: 360°−(108°+120°+120°)=12°; 60·12°=720°.

**Uso:** collegare il conteggio locale del pallone alla curvatura totale. Precisare che si tratta di curvatura discreta intrinseca, non di angoli diedri.

---

## III. Simmetrie, gruppi e spinori

### T11. Teorema orbita-stabilizzatore — PROVED
Per un'azione di un gruppo finito G su un insieme X e x∈X:
|Orb(x)|=|G|/|Stab(x)|.
Se |G|=60, l'azione è transitiva su 60 vertici e lo stabilizzatore è banale, l'orbita identifica X con un torsore regolare per G. La biiezione dipende dalla scelta del vertice base e non è canonica.

**Uso:** precisare il rapporto tra i 60 vertici del pallone e gli elementi di A₅; evitare di presentare la coincidenza numerica come identificazione canonica.

### T12. Classi di coniugio di A₅ — PROVED
Le classi hanno cardinalità 1, 15, 20, 12, 12; dunque |A₅|=60. Le due classi di ordine 5 sono distinte in A₅.

**Uso:** verificare il conteggio delle rotazioni icosaedriche e spiegare perché 1+15+20+24=60 è il conteggio aggregato per ordine, mentre la decomposizione in classi di coniugio separa 24 in due classi da 12.

### T13. Doppio ricoprimento SU(2)→SO(3) — PROVED
Esiste un omomorfismo suriettivo SU(2)→SO(3) con nucleo {±I}; ogni rotazione di SO(3) ha due sollevamenti. Una rotazione di 2π solleva al segno −1, una di 4π torna a +1.

### T14. Gruppo binario icosaedrico — PROVED
La controimmagine in SU(2) del gruppo icosaedrico I≅A₅ è il gruppo binario icosaedrico 2I, di ordine 120, con successione esatta:
1→{±1}→2I→A₅→1.

**Cautela:** è una proprietà del gruppo di simmetria e della sua rappresentazione spinoriale; non implica che il pallone fisico sia uno spinore.

---

## IV. Visione binoculare e geometria proiettiva

### T15. Proiezione centrale e geometria dei raggi — PROVED
Una camera ideale con centro O associa a un punto P una direzione OP e quindi un punto immagine sul piano retinico/sensore, salvo punti sulla direzione ottica degeneri o fuori campo. La proiezione centrale perde la scala lungo il raggio: tutti i punti della stessa semiretta hanno la stessa immagine ideale.

**Uso:** una singola immagine 2D non determina da sola la profondità assoluta.

### T16. Triangolazione binoculare — CONDITIONAL
Con due centri di proiezione calibrati O_L,O_R e corrispondenze immagine corrette, i raggi visuali associati a una coppia di punti immagine determinano idealmente il punto 3D come loro intersezione. In presenza di rumore, si stima il punto che minimizza la distanza tra i raggi o l'errore di riproiezione.

**Uso:** la profondità emerge dalla geometria congiunta delle due osservazioni, dalla baseline e dalla calibrazione; non dalla sola area di sovrapposizione delle immagini.

### T17. Vincolo epipolare — PROVED (modello pinhole calibrato)
Per due camere pinhole, le corrispondenze tra immagini soddisfano x_Rᵀ F x_L=0, dove F è la matrice fondamentale. Nel caso calibrato, la matrice essenziale E=[t]×R descrive il vincolo tra i raggi normalizzati.

**Uso:** formalizzare il fatto che un punto immagine sinistro restringe la corrispondenza destra a una linea epipolare. Richiede modello di camera e calibrazione appropriati.

### T18. Disparità e profondità in stereo rettificato — CONDITIONAL
Per camere pinhole rettificate, baseline b, focale f e disparità d_px espressa in unità immagine coerenti:
Z=fb/d_px.
La formula deriva dalla triangolazione e vale nel modello ideale; distorsione, errori di corrispondenza, convergenza e parametri non calibrati richiedono correzioni.

**Uso:** non usare formule abbreviate come δx≈bX/Z senza dichiarare coordinate, unità e ipotesi.

### T19. Cerchio di Vieth–Müller e horopter — CONDITIONAL
Nel modello geometrico ideale di occhi simmetrici e punti retinici corrispondenti, il luogo dei punti a disparità nulla nel piano orizzontale è il cerchio di Vieth–Müller, passante per i centri di rotazione oculari e il punto di fissazione (nella costruzione ideale). L'horopter empirico può discostarsi dal cerchio teorico.

**Uso:** il luogo di disparità nulla è una curva nel piano orizzontale, non un piano fronto-parallelo universale. Non confondere l'horopter con le superfici di profondità costante.

### T20. Limite della metafora della Vesica — HYPOTHESIS/analogia
La sovrapposizione di due regioni di visibilità può avere forma lenticolare; ciò non equivale alla disparità retinica e non ricostruisce da sola la profondità. La Vesica è un'immagine geometrica della doppia prospettiva, non un modello anatomico o una dimostrazione della stereopsi.

---

## V. Zernike e rappresentazioni ottiche

### T21. Ortogonalità dei polinomi di Zernike — PROVED
I polinomi di Zernike formano una famiglia ortogonale sul disco unitario con il prodotto interno L² del disco, con convenzioni di normalizzazione specificate. Gli indici soddisfano n≥0, |m|≤n e n−|m| pari.

### T22. Espansione in base e troncamento — CONDITIONAL
Un fronte d'onda sufficientemente regolare sul disco può essere rappresentato/approssimato mediante espansione in Zernike; un numero finito di coefficienti è un troncamento del modello. Il numero sette non è imposto dal teorema: occorre dichiarare ordinamento (per esempio Noll), modi selezionati, normalizzazione e criterio di troncamento.

**Uso:** non identificare automaticamente sette modi Zernike con i sette stati di un settore Q6.

---

## VI. Fibonacci, Zeckendorf e Q6

### T23. Teorema di Zeckendorf — PROVED
Ogni intero positivo ammette un'unica rappresentazione come somma di numeri di Fibonacci non consecutivi, con convenzione F₁=1,F₂=2.

**Uso:** giustificare le decomposizioni 4=3+1, 6=5+1, 7=5+2, 9=8+1, 10=8+2, 11=8+3, 12=8+3+1.

### T24. Decomposizione tensoriale 1+7+7+49 — CONDITIONAL
Se ciascun fattore di otto dimensioni è dotato di una decomposizione scelta T_L=1⊕V_L e T_R=1⊕V_R, con dim V_L=dim V_R=7, allora:
T_L⊗T_R=(1⊗1)⊕(V_L⊗1)⊕(1⊗V_R)⊕(V_L⊗V_R),
con dimensioni 1+7+7+49=64.

**Punto aperto:** specificare l'azione e la rappresentazione che producono 1⊕7. La rappresentazione regolare di Z₂³ non si decompone in 1+7 irriducibile: essendo il gruppo abeliano, si decompone in otto caratteri unidimensionali. La partizione 6+7 tra numeri Fibonacci e non-Fibonacci in {1,…,13} non prova una decomposizione 7+7 né una mappa canonica verso Q6.

---

## VII. FEEC: complessi, trasporto e struttura anisotropa

### T25. Complesso di de Rham e proprietà cochain — PROVED
Il complesso continuo soddisfa d_{k+1}d_k=0. Una discretizzazione FEEC produce spazi V_h^k e operatori d_h^k con d_h^{k+1}d_h^k=0. Le inclusioni/trasferimenti I_k sono cochain map se:
d_f^k I_k = I_{k+1} d_c^k.
La commutatività preserva la struttura di complesso, ma da sola non garantisce isometria delle masse, compatibilità del codifferenziale o convergenza spettrale.

### T26. Isometria di massa sotto trasporto — CONDITIONAL/EXACT
Per matrici di trasferimento I_k e matrici di massa M_k^{(n)}, l'identità
I_kᵀ M_k^{(n)} I_k = M_k^{(1)}
esprime un'isometria sul sottospazio trasferito. È una proprietà verificabile algebricamente per i livelli e le matrici fissati; non implica che I_k sia suriettivo né che l'intero spettro sia preservato.

### T27. Trasporto FEEC della struttura anisotropa — THEOREM 7: Persistence of anisotropy under prefix restriction — CONDITIONAL
Sia Y_{s,r} una matrice a colonne indipendenti che rappresenta il sottospazio trasportato/restritto al prefisso r per il settore s. Siano M_{1,r} simmetrica definita positiva e A_{1,r} simmetrica sullo spazio ambiente. Definire:
G_{s,r}=Y_{s,r}ᵀ M_{1,r}Y_{s,r},
K_{s,r}=Y_{s,r}ᵀ A_{1,r}Y_{s,r},
T_{s,r}=G_{s,r}^{−1}K_{s,r}.
Assumere G_{s,r} invertibile (automatico se M_{1,r} è SPD e Y_{s,r} ha rango pieno). Per il caso tridimensionale, definire la parte deviatorica:
dev(T)=T−(tr(T)/3)I₃.
Fissato un livello di riferimento *, la disuguaglianza triangolare inversa dà:
||dev(T_{s,r})||_F ≥ ||dev(T_{s,*})||_F − ||dev(T_{s,r}−T_{s,*})||_F.
Quindi, se
||dev(T_{s,r}−T_{s,*})||_F < ||dev(T_{s,*})||_F,
allora ||dev(T_{s,r})||_F>0: l'anisotropia deviatorica non può annullarsi al livello r.

**Dimostrazione:** dev è lineare; applicare ||X||_F=||(X−Y)+Y||_F≤||X−Y||_F+||Y||_F a X=dev(T_{s,*}), Y=dev(T_{s,r}), e usare dev(T_{s,r})−dev(T_{s,*})=dev(T_{s,r}−T_{s,*}). La stima enunciata usa la norma del differenziale deviatorico; più precisamente:
||dev(T_{s,r})||_F ≥ ||dev(T_{s,*})||_F − ||dev(T_{s,r}−T_{s,*})||_F.
La condizione sufficiente va quindi formulata con quest'ultimo termine.

**Condizione di confronto tra basi:** le matrici T_{s,r} e T_{s,*} devono essere espresse nella stessa identificazione tridimensionale e in una base coerente. La norma di Frobenius della parte deviatorica non è invariante sotto un cambio di base arbitrario non ortogonale. Se le basi ridotte variano, occorre specificare una mappa di identificazione ortogonale comune oppure confrontare le forme simmetrizzate G^{-1/2}KG^{-1/2} dopo averle riportate a un frame ortonormale coerente.

**Interpretazione:** il risultato è una persistenza quantitativa della parte anisotropa sotto una variazione controllata dell'operatore compresso. Non afferma che l'anisotropia sia automaticamente preservata da ogni raffinamento o da ogni mappa FEEC. La stima richiede un controllo del difetto tra i due operatori compressi.

**Avvertenza di nomenclatura:** chiamarlo “Theorem 7 — Persistence of anisotropy under prefix restriction” è corretto come nome interno del risultato. La dimostrazione sopra è una conseguenza della disuguaglianza triangolare inversa una volta verificate le ipotesi di rango e positività; non va presentata come teorema generale della letteratura FEEC senza una fonte pubblicata.

### T28. Codifferenziale e aggiunto — PROVED
Il codifferenziale discreto dipende dai prodotti interni/matrici di massa. Anche se d_f I = I d_c, in generale non segue δ_f I_k = I_{k−1}δ_c. Il difetto
D_δ=δ_f I_k−I_{k−1}δ_c
deve essere misurato o dimostrato nullo separatamente.

### T29. Decomposizione di Hodge — CONDITIONAL
In un complesso finito-dimensionale con prodotti interni, lo spazio delle k-forme si decompone ortogonalmente in componenti esatte, coesatte e armoniche:
V^k=im d_{k−1} ⊕ im δ_{k+1} ⊕ (ker d_k∩ker δ_k).
Le dimensioni e le componenti dipendono dal complesso e dai prodotti interni. Il trasporto di una componente non implica automaticamente il trasporto isometrico delle altre.

### T30. Teorema min-max e perturbazione degli autovalori — PROVED (ipotesi standard)
Per operatori autoaggiunti in dimensione finita, il principio min-max caratterizza gli autovalori. Per matrici simmetriche, Weyl fornisce |λ_i(A)−λ_i(B)|≤||A−B||₂. Per problemi generalizzati A x=λ M x occorre ridurre a un problema simmetrico usando M SPD o lavorare con il pencil simmetrico.

**Uso:** controllare variazioni degli autovalori, non inferire automaticamente la convergenza spettrale dal solo commuting diagram.

### T31. Teorema di Davis–Kahan — CONDITIONAL
Per matrici autoaggiunte, la variazione di un sottospazio spettrale è controllata dalla norma della perturbazione divisa per il gap spettrale appropriato. In un audit FEEC, gli angoli principali tra sottospazi trasportati e sottospazi spettrali sono diagnostiche finite; gap, residui e norme devono essere riportati. Angoli grandi non provano persistenza del modo.

### T32. Stabilità e convergenza FEEC — CONDITIONAL
I risultati di stabilità/convergenza FEEC richiedono famiglie di spazi discrete compatibili, proiezioni/cochain projections uniformemente limitate e ipotesi di regolarità/approssimabilità pertinenti. Commutatività e isometria su un sottospazio non sono sufficienti da sole a dimostrare convergenza spettrale continua.

---

## VIII. Modelli dinamici e ipotesi fisiche

### T33. Equazione di continuità e conservazione — CONDITIONAL
Da una corrente J^μ, la legge ∇_μJ^μ=0 esprime una conservazione locale. La sua validità richiede un'equazione del moto o una simmetria/identità di campo che la imponga; non si può dedurre un trasferimento PSU–Anti-Twin dalla sola notazione tensoriale.

### T34. Teorema di Noether — PROVED (sotto ipotesi lagrangiane)
A ogni simmetria continua dell'azione corrisponde una corrente conservata, sotto le ipotesi regolari standard. Per applicarlo al modello PSU–Anti-Twin occorre specificare azione, campi, simmetria e condizioni al bordo/gola.

### T35. Momenti cinetici relativistici — CONDITIONAL
Per una funzione di distribuzione f(x,p), i momenti integrati definiscono correnti e tensori (ad esempio N^μ e T^{μν}) con convenzioni di misura e normalizzazione esplicite. Queste definizioni sono standard nella teoria cinetica; l'applicazione al pallone o a PSU–Anti-Twin è una scelta di modello, non una conseguenza automatica.

---

## IX. Mappa rapida: quale teorema serve in quale slide

| Passaggio della presentazione | Risultati da richiamare |
|---|---|
| Punto → coppia → distanza → vettore → coordinate | T1–T4 |
| Circonferenze → Vesica | T5–T6 |
| Vesica → intersezione di sfere | T7–T8 |
| Pallone e curvatura | T9–T10 |
| A₅ e 60 vertici | T11–T12 |
| Spinori | T13–T14 |
| Due occhi e profondità | T15–T20 |
| Zernike | T21–T22 |
| Zeckendorf e Q6 | T23–T24 |
| Trasporto anisotropo Q6/FEEC | T25–T32 |
| Dinamica e PSU–Anti-Twin | T33–T35 |

## X. Fonti di riferimento da associare alle dimostrazioni

1. Arnold, Falk, Winther, “Finite element exterior calculus: from Hodge theory to numerical stability”, *Acta Numerica* 19 (2010), 1–155 — complessi di de Rham discreti, stabilità e convergenza FEEC.
2. Christiansen & Winther, “Smoothed projections in finite element exterior calculus”, *Mathematics of Computation* 77 (2008), 813–829 — proiezioni commutanti.
3. Boffi, “Finite element approximation of eigenvalue problems”, *Acta Numerica* 19 (2010), 1–120 — problemi agli autovalori FEM e convergenza.
4. Davis & Kahan, “The rotation of eigenvectors by a perturbation”, *SIAM Journal on Numerical Analysis* 7 (1970), 1–46 — perturbazione dei sottospazi spettrali.
5. Weyl, risultati classici sulla perturbazione degli autovalori di matrici autoaggiunte — usare la formulazione matriciale standard.
6. Hartley & Zisserman, *Multiple View Geometry in Computer Vision*, 2nd ed. (2004) — proiezione centrale, geometria epipolare e triangolazione.
7. Howard & Rogers, *Binocular Vision and Stereopsis* (1995) — disparità, horopter e stereopsi.
8. Noll, “Zernike polynomials and atmospheric turbulence”, *JOSA* 66 (1976), 207–211 — ordinamento e uso dei modi Zernike.
9. Conway, *A Course in Functional Analysis* / testi standard di geometria differenziale e topologia — spazi metrici, operatori e strutture; scegliere la fonte specifica per ciascun enunciato.
10. Do Carmo, *Differential Geometry of Curves and Surfaces* — curvatura e Gauss–Bonnet.
11. Fulton & Harris, *Representation Theory: A First Course* — rappresentazioni di A₅ e gruppi binari; integrare con una fonte specifica sui gruppi finiti di rotazione.
12. Zeckendorf, “ représentation des nombres naturels par une somme de nombres de Fibonacci ou de nombres de Lucas”, *Bulletin de la Société Royale des Sciences de Liège* (1972) — teorema di Zeckendorf.

**Regola editoriale finale:** ogni slide deve citare solo i teoremi che usa davvero. I risultati FEEC e la persistenza dell'anisotropia vanno nell'appendice tecnica e nella sezione Q6, non presentati come se fossero una conseguenza della geometria della Vesica. Il collegamento tra ottica binoculare, decomposizione Q6 e trasporto anisotropo resta un programma di ricerca da formalizzare.
