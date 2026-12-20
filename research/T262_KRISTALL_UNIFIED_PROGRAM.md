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
