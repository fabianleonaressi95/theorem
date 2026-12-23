# T262 — Kristall: programma aritmetico-geometrico-spettrale unificato

**Stato:** SPECIFICATION / OPEN. Questo documento organizza il programma; non certifica nuovi teoremi.  
**Branch:** `research/t262-kristall-unified-program`  
**Base:** commit #1598 `90e12d371f660202166fe82c8e2ec090166fe82c`.  
**Regola Git:** PR draft separata, nessun merge. Non modificare #1591/#1593/#1594/#1596/#1597/#1598.

## 1. Obiettivo

Integrare in un unico programma verificabile:
- Vesica e modello Minkowski (2+1), con distinzione fra metrica \\(\\eta=\\operatorname{diag}(-1,1,1)\\) e parità dei canali \\(D=\\operatorname{diag}(1,1,-1)\\) (#1598);
- quadrato/triangolo e \\(\\sqrt2\\), Vesica/triangolo equilatero e \\(\\sqrt3\\), pentagono/rapporto aureo e \\(\\sqrt5\\), reticolo triangolare-esagonale ed elementi di norma \\(\\sqrt7\\);
- reticoli gaussiani \\(\\mathbb Z[i]\\), eisensteiniani \\(\\mathbb Z[\\omega]\\) e campo ciclotomico pentagonale \\(\\mathbb Q(\\zeta_5)\\);
- caratteri di Dirichlet/Hecke, Davenport–Heilbronn, zeta di Dedekind ed Epstein;
- Fibonacci, sezione aurea e codifica Zeckendorf dei 64 stati Q6;
- successione positiva di tipo Leibniz e scale geometriche;
- Gamma/Beta, zeta di Hurwitz/Riemann, eta di Dirichlet, eta di Dedekind, theta e determinanti zeta-regolarizzati (recuperare T077/T078);
- gradienti, baricentri, Laplaciani, Kirchhoff/Hodge, Kristall, Jitterbug, 600-cell e Q6;
- quaternioni, SU(2), A5/2I, coframe, tetradi e olonomia.

La tesi da testare è che questi settori possano essere coordinati da mappe e operatori espliciti. Non si presume già dimostrata un'unificazione.

## 2. Fondazione geometrica e radicali

### 2.1 Quadrato: \\(\\sqrt2\\)

Per un quadrato di lato (a), (d^2=2a^2), quindi (d=a\\sqrt2). La diagonale lo divide in due triangoli rettangoli isosceli (1:1:\\sqrt2).

### 2.2 Vesica: \\(\\sqrt3\\)

Per due circonferenze congruenti di raggio (r), con distanza fra i centri (r), la corda comune misura (\\sqrt3r). La stessa misura è l'altezza del triangolo equilatero di lato (2r). Collegare questa costruzione al modello Minkowski (2+1) di #1598, senza identificare (D) con (\\eta).

### 2.3 Eisenstein: \\(\\sqrt3\\) e \\(\\sqrt7\\)

Sia \\(\\omega=e^{2\\pi i/3}\\), \\(\\omega^2+\\omega+1=0\\). Per (a,b\\in\\mathbb Z):
[
N(a+b\\omega)=a^2-ab+b^2.
]
Ne segue:
[
N(1-\\omega)=3,\qquad |1-\\omega|=\\sqrt3,
]
[
N(2-\\omega)=7,\qquad |2-\\omega|=\\sqrt7.
]
Inoltre (7=(2-\\omega)(2-\\bar\\omega)) in \\(\\mathbb Z[\\omega]\\). Questo certifica norme del reticolo eisensteiniano; non dimostra da solo che \\(\\sqrt7\\) sia una diagonale dell'esagramma regolare. Il programma deve specificare il vettore/segmento e la configurazione reticolare che lo contiene. Vesica, esagono ed esagramma vanno collegati mediante mappe esplicite, non identificati.

### 2.4 Pentagono: \\(\\sqrt5\\), \\(\\varphi\\) e Davenport–Heilbronn

Per \\(\\zeta_5=e^{2\\pi i/5}\\), il campo reale ciclotomico contiene \\(\\sqrt5\\), e
[
\\varphi=\\frac{1+\\sqrt5}{2},\qquad \\varphi^2=\\varphi+1.
]
Nel pentagono regolare, diagonale/lato (=\\varphi). La funzione di Davenport–Heilbronn è una combinazione di funzioni (L) associate a un carattere non reale modulo 5 e al suo coniugato: recuperarne definizione normalizzata ed equazione funzionale da fonti primarie e dai file storici.

**Correzione:** Davenport–Heilbronn mostra che una equazione funzionale di tipo Riemann, da sola, non implica la Riemann Hypothesis. Gli zeri fuori dalla retta critica sono nel critical strip; non affermare zeri con (\\Re(s)>1). Non trasferire alla combinazione le proprietà di prodotto di Eulero delle singole funzioni (L).

## 3. Settori aritmetici

- **Gauss:** \\(\\mathbb Z[i]\\), (N(a+bi)=a^2+b^2); quadrato e simmetrie di quarto di giro.
- **Eisenstein:** \\(\\mathbb Z[\\omega]\\), (N(a+b\\omega)=a^2-ab+b^2); reticolo triangolare, esagono, norme 3 e 7, campo \\(\\mathbb Q(\\sqrt{-3})\\). Verificare
  [
  \\zeta_{\\mathbb Q(\\sqrt{-3})}(s)=\\zeta(s)L(s,\\chi_{-3}).
  ]
  Studiare i caratteri di Hecke.
- **Pentagonale:** \\(\\mathbb Q(\\zeta_5)\\), sottocampo reale \\(\\mathbb Q(\\sqrt5)\\), \\(\\varphi\\), caratteri modulo 5.
- **Modulo 7:** \\(\\mathbb F_7^\\times\\cong C_6\\) ha sei caratteri moltiplicativi. Distinguere il campo reale ciclotomico \\(\\mathbb Q(\\zeta_7)^+\\), di grado 3, dal compositum \\(\\mathbb Q(\\sqrt3,2\\cos(2\\pi/7))\\), di grado da verificare esattamente (atteso 6). Le norme eisensteiniane di 7 e i caratteri modulo 7 sono correlati ma non identici: costruire le mappe.

## 4. Zeckendorf, Fibonacci e Leibniz

Recuperare i sorgenti/certificati originali prima di riprodurre:
[
\\nu(h)=13b_1+8b_2+5b_3+3b_4+2b_5+b_6,
\quad h=(b_1,\\ldots,b_6)\\in(\\mathbb Z_2)^6.
]
Il riepilogo storico riporta 64 configurazioni, 33 valori distinti da 0 a 32, 21 parole canoniche, normalizzazione (11\\to100), e:
[
G_F=(1,2,3,5,8,13),\qquad G_Z=(4,6,7,9,10,11,12).
]
Verificare definizione della parola, ordine dei pesi, convenzione Zeckendorf e collisioni; questi dati non sono certificati finché non vengono riprodotti. Studiare equivarianza rispetto alle azioni di Q6 e alla partizione (1+7+7+49).

Il riepilogo Leibniz registra:
[
c_k=\\frac{2}{(4k+1)(4k+3)},\qquad
r_N=\\sum_{k=N}^{\\infty}c_k,
]
con (r_N>0), (r_N\\to0), (r_N\\sim1/(8N)), e scale:
[
\\rho_N=L\\sqrt{r_N},\qquad d_N=2\\sqrt{R^2-L^2r_N}.
]
Riprodurre la dimostrazione, fissare l'indice iniziale, verificare dominio di positività e unità di misura. Non chiamarla automaticamente la serie alternata classica di Leibniz: documentare la relazione esatta. Il collegamento (N=\\nu(h)) e ogni interpretazione PSU/Anti-Twin restano da verificare.

## 5. Zeta, eta e spettro: recupero T077/T078 obbligatorio

Prima di implementare, localizzare documenti, script, JSON, test, branch e commit originali T077/T078. Non sostituire i risultati storici con formule ricostruite dalla memoria.

Distinguere:
- Gamma e Beta di Euler;
- zeta di Riemann e zeta di Hurwitz;
- eta di Dirichlet \\(\\eta_D(s)=(1-2^{1-s})\\zeta(s)\\);
- eta di Dedekind \\(\\eta(\\tau)\\), funzione modulare;
- funzioni theta;
- zeta di Epstein delle forme quadratiche;
- zeta spettrale e determinante \\(\\det_\\zeta' L=\\exp(-\\zeta_L'(0))\\), dichiarando ipotesi su spettro e kernel.

Il riepilogo T077 riporta:
[
B(x,y)=\\frac{\\Gamma(x)\\Gamma(y)}{\\Gamma(x+y)},\quad
\\psi^{(m)}(z)=(-1)^{m+1}m!\\zeta(m+1,z),
]
[
Z_F(a)=2A_F\\frac{\\prod_i\\Gamma(a_i)}{\\Gamma(S)},\quad
\\partial_{a_i}\\log Z_F=\\psi(a_i)-\\psi(S).
]
Verificare definizioni, normalizzazione, numero di coordinate e (S) sui sorgenti T077.

T078 riporta un percorso reticolo quadratico \\(\\to\\) theta \\(\\to\\) eta di Dedekind \\(\\to\\) determinante zeta-regolarizzato e una funzione caratteristica di Dirichlet con fase gauge. Recuperare esattamente modello e convenzioni.

## 6. Dirichlet, Davenport–Heilbronn, Epstein e Hecke

Confrontare separatamente: (L(s,\\chi)) di Dirichlet; combinazione Davenport–Heilbronn modulo 5; zeta di Dedekind; zeta di Epstein; (L)-funzioni di Hecke. Per ciascuna documentare serie, convergenza, prodotto di Eulero (se esiste), completamento, equazione funzionale, carattere, campo dei coefficienti, zeri e fonte primaria. Nessuna proprietà va trasferita senza teorema.

## 7. Kristall, gradienti, baricentri e poliedri

Recuperare T098, T097, T162, T070, T144–T146 e la collisione di identificatori T146 segnalata nel registry T257. Separare:
- dualità T098 fra triangolo del gradiente positivo e triangolo dei baricentri negativo;
- identità del primo momento per campi affini;
- proiezione P1 e gradiente a sei vicini;
- commutatore energia di Dirichlet/Laplaciano Vesica–Q6;
- baricentri delle facce duali dodecaedriche.

Studiare quadrato/triangolo, cubottaedro/dodecaedro rombico, Kristall14, snub cube, rhombicuboctahedron, Jitterbug classico ed Extended Jitterbug come oggetti distinti. Ogni trasformazione deve specificare coordinate, incidenza, metrica, scala, chiralità e invarianti conservati. Non confondere il Jitterbug classico di Fuller con la sequenza Extended (O\\to I\\to C\\to S\\to RC) di #1597. Moto continuo, assi e pannelli restano OPEN/CONDITIONAL finché non esiste una parametrizzazione verificata.

## 8. Quaternioni, A5/2I, Minkowski e Q6

Recuperare T034–T036, T026, T121, T123, T164–T165, T114–T115 e #1591/#1593. Distinguere:
- (SU(2)\\to SO(3)), kernel \\(\\{\\pm1\\}\\);
- (2I\\to A_5);
- spin lift Lorentziano (SL(2,\\mathbb C)\\cong Spin^+(1,3)), non (SU(2));
- cociclo \\(\\mathbb Z_2\\) #1591 e confronto SU(2) numerico/gauge-dependent #1593;
- Minkowski (2+1) #1598 e un eventuale lift tetradico (3+1).

Richiedere mappe esplicite, gauge e frame dichiarati, matrici di trasporto e diagrammi commutativi. Nessuna identificazione fra olonomia SU(2) e cociclo \\(\\mathbb Z_2\\) senza dimostrazione.

## 9. Fasi operative

- **P0 Inventario:** recuperare file, hash, commit, branch, issue, PR, audit JSON, test e bibliografia; rilevare collisioni. Nessuna duplicazione.
- **P1 Radicali:** certificati esatti per coordinate, norme gaussiane/eisensteiniane, pentagono/esagono/esagramma, campi e polinomi minimi.
- **P2 Codifica:** riprodurre Zeckendorf e Leibniz; testare (Q_6\\to\\{0,\\ldots,32\\}) e scale.
- **P3 Analisi:** riprodurre T077/T078; confrontare Dirichlet, Davenport–Heilbronn, Dedekind, Epstein e Hecke.
- **P4 Geometria discreta:** mappe verso gradienti/baricentri, Kristall, poliedri, Jitterbug e Q6.
- **P5 Trasporto/spettro:** operatori, decomposizioni, Laplaciani, olonomie e confronti spettrali; cercare compatibilità e ostruzioni.
- **P6 Sintesi:** monografia, diagrammi commutativi, atlante geometrico, bibliografia e registro epistemico.

## 10. Criteri di accettazione

Ogni claim deve avere enunciato, definizioni, sorgente, prova/certificato riproducibile, test, dipendenze e limiti. Etichette obbligatorie: **PROVED**, **EXACT_CERTIFICATE**, **NUMERIC**, **CONDITIONAL**, **OPEN**.

- Identità in campi algebrici con aritmetica esatta: candidata a EXACT_CERTIFICATE.
- Floating point: NUMERIC, mai promosso da solo.
- Compatibilità senza mappa dimostrata: CONDITIONAL.
- Congetture, immersioni e interpretazioni fisiche non provate: OPEN.
- Non dichiarare PASS se mancano input storici.
- Nessun `sorry`; compilare/testare prima di dichiarare verificato.
- PR draft; nessun merge senza autorizzazione esplicita.

## 11. Deliverable

1. Questo programma in Markdown e un registro JSON.
2. Inventario T077/T078/Zeckendorf/Leibniz con percorsi e SHA.
3. Audit riproducibili per identità aritmetiche.
4. Test per ogni mappa/operatore implementato.
5. Atlante e diagrammi commutativi.
6. Bibliografia primaria per Davenport–Heilbronn, Dirichlet, Hecke, Epstein, Eisenstein e teoria spettrale.

**Primo traguardo:** mappa certificata di ciò che è già dimostrato, riproducibile e ancora da dimostrare; non una grande unificazione dichiarata in anticipo.


## 12. Bibliografia annotata: fonti primarie e limiti d'uso

**Criterio editoriale.** Questa sezione separa fonti primarie, ricostruzioni storiche e collegamenti ancora da dimostrare. Un riferimento documenta soltanto ciò che effettivamente tratta. La presenza di un articolo in bibliografia non certifica un'identità Q6, una corrispondenza fisica o una derivazione che l'articolo non contiene. Per ogni risultato interno, associare inoltre il percorso del file, il commit/hash, il comando di riproduzione e il test.

### 12.1 Wormhole, non-orientabilità e Möbius nello spazio-tempo

1. **A. Einstein e N. Rosen**, “The Particle Problem in the General Theory of Relativity”, *Physical Review* 48 (1935), 73–77. DOI: https://doi.org/10.1103/PhysRev.48.73.  
   **Uso:** fonte primaria del ponte Einstein–Rosen. **Limite:** non è una costruzione di wormhole attraversabile; non attribuirle proprietà di traversabilità.

2. **H. G. Ellis**, “Ether Flow Through a Drainhole: A Particle Model in General Relativity”, *Journal of Mathematical Physics* 14 (1973), 104–118. DOI: https://doi.org/10.1063/1.1666161.  
   **Uso:** soluzione regolare di tipo drainhole in relatività generale. **Limite:** la geometria e le condizioni del modello vanno mantenute esplicite; non è una prova osservativa di wormhole.

3. **K. A. Bronnikov**, “Scalar-Tensor Theory and Scalar Charge”, *Acta Physica Polonica B* 4 (1973), 251–266.  
   **Uso:** soluzione wormhole in una teoria scalare-tensoriale. **Limite:** non confondere la soluzione di Bronnikov con quella di Ellis, pur essendo risultati indipendenti e correlati.

4. **M. S. Morris e K. S. Thorne**, “Wormholes in Spacetime and Their Use for Interstellar Travel”, *American Journal of Physics* 56 (1988), 395–412. DOI: https://doi.org/10.1119/1.15620.  
   **Uso:** formulazione standard dei wormhole attraversabili e delle condizioni geometriche/energetiche. **Limite:** analisi teorica, non evidenza di wormhole reali.

5. **T. Diemer e M. J. Hadley**, “Charge and the Topology of Spacetime”, arXiv:gr-qc/9905069 (versione 2, 1999). https://arxiv.org/abs/gr-qc/9905069.  
   **Uso:** costruzioni di wormhole con differenti proprietà di orientabilità spaziale e temporale; collega ostruzioni di co-orientabilità, teoremi integrali e cariche apparenti nelle equazioni di Maxwell senza sorgenti. Il testo tratta esplicitamente il nastro di Möbius come esempio di sottovarietà orientabile ma non co-orientabile. **Pertinenza alta** per il confronto con trasporto firmato e ostruzioni di orientazione. **Limite:** il risultato riguarda la topologia differenziale e le ipotesi sulle forme/densità; non identifica automaticamente il cociclo discreto di #1591 con una connessione fisica.

6. **M. J. Hadley**, “Electrodynamics and Time Orientability”, *International Journal of Theoretical Physics* 56 (2017), 2007–2018. DOI: https://doi.org/10.1007/s10773-017-3344-4.  
   **Uso:** costruisce un fibrato U(1) associato alla non-orientabilità temporale e deriva equazioni di Maxwell, forza di Lorentz ed equazioni di Einstein–Maxwell nel quadro proposto. Discute un wormhole attraverso il quale il verso temporale si inverte. **Limite:** il lavoro è dichiaratamente classico e teorico; non dimostra l'esistenza fisica di wormhole né una derivazione dal modello Q6.

7. **N. A. Lemos, D. Müller e M. J. Rebouças**, “Probing Time Orientability of Spacetime”, *European Physical Journal C* 83 (2023), article 461. DOI: https://doi.org/10.1140/epjc/s10052-023-11642-4.  
   **Uso:** analizza un indicatore statistico di orientabilità temporale in uno specifico modello di Minkowski con topologia non temporalmente orientabile. **Limite:** è una proposta teorica di discriminante, non una misura sperimentale già osservata.

**Nota sull'attribuzione Julius Giesler.** La ricerca bibliografica svolta per questa revisione non ha permesso di identificare una pubblicazione primaria di un autore con questo nome che corrisponda al riferimento sui wormhole ricordato nella conversazione. Non assegnare a Julius Giesler i risultati di Hadley o Diemer–Hadley e non inventare titolo, DOI o anno. La voce resta **UNRESOLVED / NEEDS IDENTIFIER** fino a quando non si recuperano titolo, DOI, preprint o pagina dell'autore. Questa nota non afferma che la pubblicazione non esista: registra soltanto che non è stata identificata con sufficiente certezza.

### 12.2 Möbius, orbifold e difetti: riferimenti da non sovrapporre

8. **G. Pradisi e A. Sagnotti**, “Open String Orbifolds”, *Physics Letters B* 216 (1989), 59–67. DOI: https://doi.org/10.1016/0370-2693(89)91369-5.  
   **Uso:** twist delle stringhe aperte e soluzioni orbifold con gruppo Z2 nello spazio bersaglio. **Limite:** è una fonte di teoria delle stringhe/orbifold; non è la fonte primaria della costruzione di wormhole non temporalmente orientabili. Per quest'ultima usare Diemer–Hadley e Hadley.

9. **T. Machon, G. P. Alexander, R. D. Goldstein e A. I. Pesci**, “Instabilities and Solitons in Minimal Strips”, *Physical Review Letters* 117 (2016), 017801. DOI: https://doi.org/10.1103/PhysRevLett.117.017801.  
   **Uso:** difetti e solitoni in strisce minimali, utile come confronto per difetti geometrici e topologici. **Limite:** non è un modello relativistico di wormhole.

### 12.3 Jitterbug e trasformazioni poliedrali

10. **H. F. Verheyen**, “The Complete Set of Jitterbug Transformers and the Analysis of Their Motion”, *Computers & Mathematics with Applications* 17 (1989), 203–250. DOI: https://doi.org/10.1016/0898-1221(89)90160-0.  
    **Uso:** riferimento matematico centrale per classificare trasformatori Jitterbug e analizzarne il moto. **Limite:** confrontare le definizioni e le convenzioni geometriche prima di identificare la sequenza Extended O→I→C→S→RC di #1597 con una famiglia specifica dell'articolo. Registrare separatamente il Jitterbug classico e l'estensione interna.

### 12.4 Lefschetz, complessi e coomologia combinatoria

11. **K. Adiprasito**, “Combinatorial Lefschetz Theorems Beyond Positivity”, arXiv:1812.10454 (2018; versione dell'autore datata 2020). https://arxiv.org/abs/1812.10454 e https://webusers.imj-prg.fr/~karim.adiprasito/bpa.pdf.  
    **Uso:** teoria di Lefschetz combinatoria, face rings e strutture coomologiche di complessi simpliciali/varietà triangolate. **Uso del Teorema 9.2:** prima di citare una conseguenza, riportare l'enunciato esatto dalla versione fissata del PDF, incluse ipotesi, oggetto graduato e nozione di classe generica. **Limite:** non affermare che il teorema dimostri direttamente la legge gradiente–baricentro, la costruzione Q6 o un'immersione della Vesica.

### 12.5 Teoria dei numeri: Dirichlet e Davenport–Heilbronn

12. **P. G. L. Dirichlet**, “Beweis des Satzes, dass jede unbegrenzte arithmetische Progression, deren erstes Glied und Differenz ganze Zahlen ohne gemeinschaftlichen Factor sind, unendlich viele Primzahlen enthält”, *Abhandlungen der Königlichen Preußischen Akademie der Wissenschaften zu Berlin* (1837).  
    **Uso:** fonte primaria del teorema sui primi nelle progressioni aritmetiche. **Limite:** non attribuire a questo articolo risultati successivi sulle funzioni L di Hecke o sulle funzioni zeta spettrali.

13. **H. Davenport e H. Heilbronn**, “On the Zeros of Certain Dirichlet Series”, *Journal of the London Mathematical Society*, serie 1, 11 (1936), 181–185. DOI: https://doi.org/10.1112/jlms/s1-11.3.181.

14. **H. Davenport e H. Heilbronn**, “On the Zeros of Certain Dirichlet Series”, *Journal of the London Mathematical Society*, serie 1, 11 (1936), 307–312. DOI: https://doi.org/10.1112/jlms/s1-11.4.307.  
    **Uso congiunto delle voci 13–14:** fonti originali per il problema degli zeri delle serie di Dirichlet considerate dagli autori. **Limite:** la funzione Davenport–Heilbronn va definita con la normalizzazione esatta e non va confusa con una singola funzione L di Dirichlet; non trasferire automaticamente prodotto di Eulero o proprietà degli zeri da una funzione all'altra. Ogni affermazione sull'equazione funzionale e sugli zeri deve citare l'enunciato pertinente.

### 12.6 Fibonacci, Zeckendorf, Zernike e Leibniz

15. **C. G. Lekkerkerker**, “Voorstelling van natuurlijke getallen door een som van getallen van Fibonacci”, *Simon Stevin* 29 (1952), 190–195.  
    **Uso:** fonte storica per la rappresentazione dei numeri naturali tramite numeri di Fibonacci e per il risultato di unicità. 

16. **E. Zeckendorf**, “Représentation des nombres naturels par une somme de nombres de Fibonacci ou de nombres de Lucas”, *Bulletin de la Société Royale des Sciences de Liège* 41 (1972), 179–182.  
    **Uso:** riferimento originale associato alla rappresentazione di Zeckendorf. **Nota storica:** non cancellare la precedenza del lavoro di Lekkerkerker del 1952; specificare quale formulazione e quale dimostrazione vengono effettivamente usate nell'audit Q6.

17. **F. Zernike**, “Diffraction Theory of the Knife-Edge Test and its Improved Form, the Phase-Contrast Method”, *Monthly Notices of the Royal Astronomical Society* 94 (1934), 377–384. DOI: https://doi.org/10.1093/mnras/94.5.377.  
    **Uso:** fonte primaria per il metodo del contrasto di fase. **Limite:** non è, da sola, la fonte primaria della successiva famiglia dei polinomi/momenti di Zernike sul disco unitario; per questi recuperare e citare il lavoro specifico di Zernike sui polinomi radiali e la relativa convenzione di normalizzazione.

18. **G. W. Leibniz**, “De vera proportione circuli ad quadratum circumscriptum in numeris rationalibus expressa” (1682), *Acta Eruditorum*.  
    **Uso:** fonte storica della formula di Leibniz per π. **Limite:** la successione positiva c_k e le scale r_N, ρ_N, d_N riportate nel programma devono essere derivate e confrontate esplicitamente con la serie classica; non chiamarle “serie di Leibniz” senza fornire la trasformazione o l'identità che le collega.

### 12.7 Registro claim → fonte → evidenza interna → stato

| Claim del programma | Fonte primaria pertinente | Evidenza interna richiesta | Stato da usare |
|---|---|---|---|
| Non-orientabilità temporale e wormhole con inversione di orientazione | Diemer–Hadley; Hadley | Modello di varietà, identificazione, orientabilità e trasporto verificati separatamente | SOURCE-SUPPORTED; applicazione Q6 OPEN |
| Effetti della non-orientabilità su elettrodinamica | Hadley (2017) | Ricostruzione delle ipotesi del fibrato U(1) e delle equazioni derivate | SOURCE-SUPPORTED; interpretazione fisica ulteriore CONDITIONAL |
| Indicatore di orientabilità temporale | Lemos–Müller–Rebouças (2023) | Riproduzione delle formule e dei parametri del modello | SOURCE-SUPPORTED; nessuna osservazione sperimentale implicata |
| Teoria combinatoria di Lefschetz | Adiprasito | Enunciato/versione fissata, ipotesi e mappa verso il complesso considerato | SOURCE-SUPPORTED; applicazione Q6 OPEN |
| Trasformatori Jitterbug | Verheyen | Corrispondenza di vertici, facce, assi, parametri e chiralità con #1597 | SOURCE-SUPPORTED; identificazione Extended Jitterbug OPEN |
| Zeri Davenport–Heilbronn | Davenport–Heilbronn (entrambi i contributi 1936) | Definizione esatta della serie, equazione funzionale e localizzazione degli zeri | SOURCE-SUPPORTED; collegamento a κ7 OPEN |
| Rappresentazione di Zeckendorf | Lekkerkerker; Zeckendorf | Riproduzione della normalizzazione e dei 64 input Q6 | CLASSICAL RESULT; codifica Q6 da verificare |
| Zernike | Zernike 1934 e fonte specifica sui polinomi radiali | Convenzioni, base, ortogonalità e trasformazione verso i dati Q6 | CLASSICAL BASIS; mappa Q6 OPEN |
| Successione Leibniz e scale interne | Leibniz 1682 più derivazione interna | Prova di positività, convergenza, asintotica, dominio e unità | CLASSICAL SOURCE + INTERNAL PROOF REQUIRED |
| Julius Giesler / wormhole | Nessuna fonte primaria identificata con certezza | Titolo, DOI, preprint o pagina autore da recuperare | UNRESOLVED; non citare come verificato |

### 12.8 Regole di citazione e riproducibilità per T261/T262

- I 55 audit T261 e il campo all_exit_zero attestano l'esito del processo software secondo i controlli implementati; non sostituiscono le fonti primarie e non dimostrano automaticamente ogni proposizione matematica.
- Per ciascuno dei 55 audit, mantenere una riga separata con: claim preciso; riferimento primario; versione/DOI/arXiv; percorso sorgente; SHA del file e del commit; comando completo; codice di uscita; test; output JSON; etichetta epistemica.
- I sette blocker noti restano BLOCKED/OPEN e non devono essere trasformati in PASS per il solo fatto che il runner complessivo termina con exit code zero.
- Dove il riferimento primario non è stato recuperato, usare SOURCE-MISSING; dove il teorema è citato ma l'applicazione al modello non è dimostrata, usare APPLICATION-OPEN.
- Correggere ogni occorrenza di “Dennis Brolinov”: nome ritirato, nessuna fonte primaria identificata. Non creare una voce bibliografica per esso.
- Non attribuire a Julius Giesler i risultati di Mark J. Hadley o di Tammo Diemer–Mark J. Hadley. La ricerca di Giesler resta aperta e richiede un identificatore bibliografico verificabile.
- Questa bibliografia è una base annotata verificabile, non una bibliografia esaustiva: le fonti specifiche su Hecke, zeta di Epstein, teoria spettrale, reticoli di Eisenstein e polinomi radiali di Zernike devono essere aggiunte solo dopo il controllo della pubblicazione primaria e della formula effettivamente usata.
