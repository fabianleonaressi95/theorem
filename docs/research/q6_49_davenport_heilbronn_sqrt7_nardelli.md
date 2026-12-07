# Q6: settore misto 49, parametro trigonometrico sqrt(7) e funzione Davenport–Heilbronn

Data: 2026-12-07  
Stato: nota di ricerca; identità combinatorie esatte, parametro q=7 numericamente verificato, interpretazione analitica e fisica ancora aperta.

## 1. Scopo e cautela epistemica

Questa nota mette in relazione tre filoni che non devono essere confusi:

1. la decomposizione esagrammatica Q6 = T_sup × T_inf e il settore misto di 49 configurazioni;
2. il parametro trigonometrico costruito con le quantità associate alle sette divisioni angolari, contenente sqrt(7);
3. la funzione Davenport–Heilbronn classica modulo 5 e le interpretazioni/estensioni discusse nei lavori di Michele e Antonio Nardelli.

Il collegamento fra questi filoni è un programma di ricerca. Non si afferma che la funzione Davenport–Heilbronn classica abbia conduttore 7, né che il parametro q=7 sia già un parametro di una funzione L di Davenport–Heilbronn modulo 7. Tale identificazione richiede la costruzione esplicita di caratteri, somme di Gauss e fattore funzionale per il caso q=7.

## 2. Partizione esagrammatica 1 + 7 + 7 + 49

Sia T l'insieme degli otto trigrammi e sia 0 il trigramma di riferimento. Poniamo S = T \ {0}, |S| = 7. Allora:

    T × T = {(0,0)}
            ⊔ (S × {0})
            ⊔ ({0} × S)
            ⊔ (S × S).

Le cardinalità sono:

    64 = 1 + 7 + 7 + 49.

Il settore misto è:

    M_49 = S × S.

I suoi 49 elementi sono esagrammi nei quali entrambi i trigrammi sono diversi dal riferimento. Questa partizione dipende dalla scelta del trigramma base; una scelta diversa permuta i blocchi ma non le cardinalità.

Non identificare M_49 con le 144 facce miste del complesso cubicale Q6: 49 conta vertici; 144 conta 2-celle.

## 3. Conteggi del grafo prodotto

Q6 = Q3 □ Q3. Ogni Q3 ha 8 vertici, 12 spigoli e 6 quadrati. I 192 spigoli si dividono in 96 variazioni del fattore superiore e 96 del fattore inferiore.

Rispetto alla partizione 1+7+7+49, i conteggi degli spigoli sono:

| Blocco | Spigoli |
|---|---:|
| base–superiore | 3 |
| base–inferiore | 3 |
| interni al settore superiore | 9 |
| interni al settore inferiore | 9 |
| superiore–misto | 21 |
| inferiore–misto | 21 |
| interni al settore misto | 126 |
| Totale | 192 |

Il settore M_49 ha dunque 126 spigoli interni e 42 spigoli verso i due settori puri. Non è un sottografo chiuso.

Le 240 facce si dividono in 48 superiori, 48 inferiori e 144 miste.

## 4. Il fattore sqrt(7)

Il vettore uniforme sui sette elementi di S è:

    1_7 = (1,1,1,1,1,1,1),
    ||1_7||_2 = sqrt(7).

Il vettore normalizzato q_7 = 1_7/sqrt(7) ha norma unitaria. Sul prodotto dei due fattori, q_7 ⊗ q_7 è un vettore unitario nel settore di dimensione 49.

Questa è una sorgente geometrico-lineare esatta di sqrt(7), ma non esaurisce il collegamento più specifico emerso nel filone q=7: occorre distinguere la normalizzazione del settore di sette stati dal parametro trigonometrico definito sotto.

## 5. Parametro trigonometrico q=7 registrato nel filone di ricerca

Si definiscano:

    s_1 = 2 sin(pi/7),
    d_2 = 2 sin(2 pi/7),
    d_3 = 2 sin(3 pi/7),

e

    kappa_7 = sqrt(3) (d_3 + s_1)
              / (2 sqrt(7) + 2 d_2 - d_3 + s_1).

Valore numerico:

    kappa_7 = 0.6651818900149435...

Le quantità s_1, d_2, d_3 sono elementi del campo reale ciclotomico associato alle settima radici dell'unità; sqrt(7) compare esplicitamente nella normalizzazione del denominatore.

Stato: formula e valore numerico registrati come risultato del filone di ricerca; non è qui fornita una dimostrazione che kappa_7 sia un parametro di un completamento funzionale Davenport–Heilbronn a modulo 7. Questa è una verifica analitica separata da realizzare.

## 6. Davenport–Heilbronn classica: modulo 5

La funzione Davenport–Heilbronn classica è costruita usando un carattere quartico primitivo modulo 5. Con la convenzione del carattere chi(2)=i, si considera una combinazione reale dei due L-serie coniugati:

    f(s) = (1 - i kappa_5)/2 L(s,chi)
         + (1 + i kappa_5)/2 L(s,bar(chi)),

dove

    kappa_5 = (sqrt(10 - 2 sqrt(5)) - 2)/(sqrt(5) - 1)
            = 0.2840790438404123...

La funzione soddisfa un'equazione funzionale di tipo Riemann ma non possiede un prodotto di Eulero; è il noto esempio di Davenport–Heilbronn con zeri fuori dalla retta critica.

La catena aritmetica da tenere esplicita è:

    modulo 5
      -> gruppo delle unità (Z/5Z)^× ≅ C4
      -> carattere quartico chi e coniugato
      -> somme di Gauss / fase
      -> parametro kappa_5
      -> combinazione Davenport–Heilbronn.

Il parametro kappa_5 contiene sqrt(5), non sqrt(7). Non sostituire kappa_5 con kappa_7 senza costruire e verificare un nuovo oggetto analitico.

## 7. Nardelli: stato bibliografico e limite interpretativo

Michele Nardelli e Antonio Nardelli hanno diffuso lavori intitolati, fra gli altri:

- *On a formula concerning the Zeros of the Davenport Heilbronn Function. New possible mathematical connections with the Einstein’s gravitational field equation, some sectors of String Theory and Supersymmetry Breaking*;
- *Analyzing a formula concerning the Zeros of the Davenport Heilbronn Function. Further new possible mathematical connections with some equations concerning some sectors of String Theory and Supersymmetry Breaking* (parti successive).

Questi lavori discutono il parametro kappa della funzione classica e propongono interpretazioni/connessioni ulteriori. Le connessioni fisiche proposte dagli autori vanno attribuite agli autori e non trattate come teoremi standard della teoria analitica dei numeri.

Riferimenti web consultati:
- Nardelli, pagina del lavoro e abstract: https://www.academia.edu/45750004/On_a_formula_concerning_the_Zeros_of_the_Davenport_Heilbronn_Function_New_possible_mathematical_connections_with_the_Einstein_s_gravitational_field_equation_some_sectors_of_String_Theory_and_Supersymmetry_Breaking
- Nardelli, parte III (ResearchGate): https://www.researchgate.net/publication/362509379_Analyzing_a_formula_concerning_the_Zeros_of_the_Davenport_Heilbronn_Function_Further_new_possible_mathematical_connections_with_some_equations_concerning_some_sectors_of_String_Theory_and_Supersymmetr
- Balanzario–Sánchez-Ortiz, *Zeros of the Davenport–Heilbronn counterexample*, Mathematics of Computation 76 (2007), 2045–2049: https://citeseerx.ist.psu.edu/document?doi=dccc1914d446d2c22ce2d2b3fd9a04619f4e68fe&repid=rep1&type=pdf
- Tim Browning, *The Davenport–Heilbronn method: 80 years on*, Journal of the London Mathematical Society (2026), DOI: https://doi.org/10.1112/jlms.70371. Attenzione: questo articolo tratta il metodo di Davenport–Heilbronn per problemi diofantei, non è la fonte della funzione L non-Euleriana classica.

## 8. Ponte proposto con Q6–Kirchhoff–PSU

La struttura da testare è:

    T_sup × T_inf
       -> 1 ⊕ 7_sup ⊕ 7_inf ⊕ 49_misto
       -> operatori Kirchhoff per i due fattori
       -> blocchi di accoppiamento sul settore 49
       -> polarizzazione PSU centrale/relativa.

I due operatori di cobordo dei fattori devono essere mantenuti distinti. Sul prodotto cellulare vale la regola dei segni del prodotto tensoriale e la differenziale totale soddisfa d²=0. I 49 vertici misti interagiscono con i settori puri attraverso 42 spigoli; le 144 facce miste costituiscono un livello cellulare diverso.

La proposta fisica da sottoporre a test è:
- trigramma superiore: settore gauge/connessione;
- trigramma inferiore: settore fluido/trasporto;
- blocchi misti: accoppiamento gauge–fluido;
- curvatura: olonomie rotazionali e disclinazioni;
- torsione: difetti di chiusura traslazionale e dislocazioni.

Questa assegnazione superiore/inferiore è una scelta di modello da verificare. Non va confusa con la convenzione distinta già usata nel progetto, sinistra = fluido e destra = gauge.

Per Cartan:

    R = d omega + omega ∧ omega,
    T = d e + omega ∧ e,
    D_omega R = 0,
    D_omega T = R ∧ e.

La decomposizione PSU resta:

    g^± = g^c ± g^r.

Va verificato se le proiezioni superiore/inferiore commutano con la polarizzazione PSU e con gli operatori dinamici; non assumere tale commutazione.

## 9. Programma di verifica

1. Ricostruire il calcolo originario del parametro q=7 e la fonte esatta del suo legame con sqrt(7).
2. Costruire il candidato carattere modulo 7 e calcolare le somme di Gauss pertinenti.
3. Derivare, non postulare, un eventuale fattore gamma e un'equazione funzionale.
4. Verificare se una combinazione di L-serie modulo 7 possa avere un parametro analogo a kappa_7.
5. Confrontare lo spettro/normalizzazione dei modi sul settore M_49 con le quantità ciclotomiche q=7.
6. Costruire gli operatori di Kirchhoff per i due fattori e misurare il blocco misto.
7. Definire connessione, co-base, olonomie e Burgers sulle celle Q6 e controllare le identità di Bianchi discrete.
8. Testare la compatibilità con la decomposizione PSU e con i due triplette Hodge–Whitney del PR #846 senza imporre un'identificazione a posteriori.

## 10. Stato epistemico

**Esatto:** partizione 1+7+7+49; conteggi Q6; norma sqrt(7) del vettore uniforme su sette stati; formula trigonometrica registrata per kappa_7 e sua valutazione numerica.

**Classico/bibliografico:** costruzione Davenport–Heilbronn modulo 5 e parametro kappa_5; lavori di Michele e Antonio Nardelli sul parametro e sulle interpretazioni proposte.

**Congettura/programma:** relazione strutturale fra kappa_7, settore misto M_49 e un eventuale analogo Davenport–Heilbronn modulo 7.

**Aperto:** derivazione da caratteri e somme di Gauss del caso 7; prova di un'equazione funzionale; interpretazione geometrica/fisica dei 49 modi; corrispondenza con curvature, torsioni e polarizzazione PSU.

La priorità è recuperare il calcolo originario di q=7 prima di promuovere il ponte a teorema.


## Addendum 2026-12-07 — risultato modulo 7 e caratteri di Dirichlet

La formulazione iniziale della sezione 1 era prudenziale: non era ancora stata ricostruita una funzione di tipo Davenport–Heilbronn modulo 7. La ricerca bibliografica successiva ha individuato la serie (f_3) di periodo 7 in Balanzario–Sánchez-Ortiz (2007), §4, formula (9). La serie è esplicitamente descritta nella nota complementare:

- `docs/research/davenport_heilbronn_mod7_dirichlet_characters.md`
- audit numerico: `scripts/audit_davenport_heilbronn_mod7_characters.py`

La serie q=7 si espande nella coppia di caratteri primitivi coniugati di ordine 6 modulo 7; la somma di Gauss ha modulo \\(\\sqrt7\\). Questo risolve la domanda sull'esistenza del ponte Dirichlet nel caso q=7, ma non identifica il parametro geometrico \\(\\kappa_7=0.66518\\ldots\\) della sezione 5 con il parametro della serie di Balanzario–Sánchez-Ortiz:
[
t_7=\\frac{\\sqrt3(2\\alpha+1)}3,\\qquad
\\alpha=\\frac1{2\\cos(2\\pi/7)}.
]
Sono parametri distinti. La relazione della fase fra i coefficienti e il numero di radice è stata verificata numericamente nello script; la dimostrazione simbolica completa resta lavoro futuro.

Di conseguenza, leggere la sezione 9 e lo stato epistemico della sezione 10 insieme a questo addendum e alla nota complementare: il ponte modulo 7–caratteri di Dirichlet è documentato; resta aperta la mappa esplicita da tale struttura aritmetica al settore misto Q6 di 49 stati e agli operatori Hodge/Kirchhoff.


## Addendum II — coordinata proiettiva esplicita su F_7

La mappa combinatoria promessa nel precedente addendum è ora costruita in
`docs/research/q6_projective_f7_singer_cycle_fourier_bridge.md`.
I sette trigrammi non di riferimento sono coordinatizzati mediante il ciclo di Singer di ordine 7 su F_2^3; aggiungendo il trigramma base come punto all'infinito si ottiene una biiezione
[
T\simeq \mathbf P^1(\mathbf F_7),\qquad
T\times T\simeq \mathbf P^1(\mathbf F_7)^2.
]
Il blocco misto M_49 diventa la carta affine F_7^2. Questa è una corrispondenza di insiemi esplicita, non un isomorfismo di grafi o complessi cellulari.

L'audit `scripts/audit_q6_projective_f7_singer_cycle.py` verifica il ciclo di Singer, i 9 spigoli del sottografo Q3 indotto sui sette vertici non nulli, i 126 spigoli interni a M_49 e il difetto di commutazione dell'adiacenza cubicale con le traslazioni affini. Il difetto non nullo impedisce di assumere che la Fourier su F_7^2 diagonalizzi il Laplaciano Q6.

La somma di Gauss modulo 7 è stata inoltre riscritta in forma trigonometrica esatta nella nota `docs/research/davenport_heilbronn_mod7_dirichlet_characters.md`; resta da completare la riduzione simbolica in campo di numeri e la formalizzazione Lean.
