# GEOM-ZULIANI-02 — Singer C7, conica di bordo e ostruzione PSL(3,2)

**Stato:** azione ciclica esatta sulla conica certificata simbolicamente; realizzazione completa del gruppo di Fano sulla stessa conica esclusa.  
**Etichette:** **PROVED** per i certificati algebrici/combinatori; **OPEN** per un eventuale modello equivarante più ricco (fibrato, rivestimento o spazio dei moduli) e per il trasporto BBGN.

## 1. Conica e parametrizzazione

Si riprende la conica fissa
\[
\mathcal C:\ X^2+YZ=0\subset\mathbb P^2_{\mathbb C},
\qquad P(t)=[t:-t^2:1].
\]
È una conica liscia, isomorfa a \(\mathbb P^1\). Una trasformazione proiettiva che preserva \(\mathcal C\) induce un elemento di \(PGL(2,\mathbb C)\) sul parametro \(t\).

## 2. Azione esatta del ciclo di Singer

Sia \(\zeta=\exp(2\pi i/7)\). Definiamo
\[
M_7=\operatorname{diag}(\zeta,\zeta^2,1).
\]
Allora
\[
M_7P(t)=[\zeta t:-\zeta^2t^2:1]=P(\zeta t),
\qquad M_7^7=I.
\]
Nessuna potenza \(M_7^k\), \(1\le k\le6\), è scalare; l'ordine proiettivo è quindi esattamente 7. La trasformazione preserva la conica e induce \(t\mapsto\zeta t\).

L'orbita di \(P(1)\) è costituita dai sette punti \(P_k=P(\zeta^k)\). Questo fornisce un'azione geometrica genuina di \(C_7\) sulla conica, non una semplice permutazione formale.

## 3. Incidenza Fano come disegno combinatorio ciclico

Nel piano di Fano si usa il difference set ciclico
\[
D=\{0,1,3\}\subset\mathbb Z/7\mathbb Z,
\qquad L_k=k+D.
\]
I sette insiemi \(L_k\) costituiscono le sette rette del piano di Fano: ogni coppia non ordinata di punti compare in esattamente una terna. La traslazione \(k\mapsto k+1\) preserva questo sistema di incidenza ed è il Singer cycle.

Identificando il punto Fano \(k\) con il punto conico \(P_k\), l'azione di Singer è compatibile con l'etichettatura ciclica e con il sistema combinatorio delle sette terne.

**Attenzione:** questa identificazione non trasforma le rette Fano in rette proiettive della conica. Ogni terna \(P_i,P_j,P_k\) di punti distinti su una conica liscia è non collineare: una retta incontra una conica non degenere in al più due punti. Le sette terne Fano sono quindi incidenze astratte/combinatorie, non triplette collineari nell'immersione conica.

## 4. Pascal e Brianchon sono C7-equivarianti

La trasformazione \(M_7\) è una proiettività che preserva \(\mathcal C\). Essa trasporta:
- ogni esagono inscritto in un altro esagono inscritto;
- i tre punti di Pascal nella terna di punti di Pascal dell'esagono trasformato;
- ogni esagono circoscritto nel corrispondente esagono circoscritto;
- il punto di concorrenza di Brianchon nel punto di concorrenza trasformato.

Questa è equivarianza geometrica genuina dei teoremi di incidenza, conseguenza della covarianza proiettiva. Non significa che ogni configurazione sia fissata punto per punto: è l'intera costruzione che viene trasportata.

## 5. Ostruzione all'azione dell'intero gruppo di Fano sulla conica

Il gruppo completo delle collineazioni del piano di Fano è
\[
G=\mathrm{GL}(3,\mathbb F_2)=\mathrm{PSL}(3,2),
\qquad |G|=168.
\]
Il suo stabilizzatore di un punto è isomorfo a \(S_4\), di ordine 24; un Singer \(C_7\) e tale stabilizzatore generano \(G\) (lo stabilizzatore è un sottogruppo massimale e il Singer non vi è contenuto).

Se l'azione di Fano potesse essere realizzata fedelmente mediante automorfismi proiettivi della conica, avremmo un sottogruppo finito di \(PGL(2,\mathbb C)\) di ordine 168. Ma i sottogruppi finiti di \(PGL(2,\mathbb C)\) sono, a meno di coniugio, ciclici, diedrali oppure i gruppi poliedrali \(A_4,S_4,A_5\). Nessuno ha ordine 168.

Inoltre \(PSL(3,2)\) è semplice: una rappresentazione non banale in \(PGL(2,\mathbb C)\) sarebbe fedele. Dunque non esiste un'azione proiettiva non banale dell'intero gruppo di Fano sulla sola \(\mathbb P^1_{\mathbb C}\), e quindi sulla conica liscia.

**Conclusione:** \(C_7\) si realizza sulla conica; \(S_4\) può realizzarsi separatamente come gruppo poliedrale; non possono essere combinati sulla stessa conica secondo le relazioni del gruppo completo \(PSL(3,2)\). Non va dichiarata una falsa equivarianza \(GL(3,2)\) della conica.

## 6. Conseguenza per il programma BBGN/Q6

Il risultato suggerisce una separazione strutturale:
1. **Bordo conico:** geometria proiettiva continua, con azione \(C_7\) esatta e Pascal–Brianchon equivarianti.
2. **Piano Fano:** geometria finita combinatoria con gruppo \(GL(3,2)\) di ordine 168.
3. **Ponte da costruire:** un oggetto sopra la conica (fibrato, spazio di configurazioni, rivestimento o gruppoide di trasporto) sul quale il gruppo Fano agisca sui dati discreti e \(C_7\) agisca sulla base conica, senza pretendere che tutto \(GL(3,2)\) sia un gruppo di Möbius.

Per BBGN occorrerà poi definire un intertwiner esplicito tra tale oggetto e le fibre Majorana/torsione, verificando la legge di cociclo e la compatibilità con i trasporti Cartan già certificati. **Questa compatibilità resta OPEN.**

## 7. Audit riproducibile

Eseguire:
- python -m pip install sympy
- python scripts/audit_zuliani_singer_conic.py

Lo script controlla esattamente:
- preservazione della conica e ordine proiettivo 7;
- sette terne del difference set {0,1,3};
- unicità della retta Fano per ogni coppia di punti;
- invarianza delle incidenze sotto il ciclo;
- non-collinearità di tre punti distinti sulla conica.

La classificazione dei sottogruppi finiti di PGL(2,C) è un argomento teorico riportato nel dossier, non una conclusione dedotta dal solo script.

## 8. Stato epistemico

- **PROVED:** azione C7 sulla conica; trasporto equivarante delle costruzioni Pascal/Brianchon; compatibilità ciclica con il difference-set Fano come disegno etichettato.
- **PROVED (ostruzione):** il gruppo completo PSL(3,2) non può agire fedelmente sulla conica mediante automorfismi proiettivi.
- **OPEN:** modello geometrico più ricco che realizzi simultaneamente la struttura Fano completa e la conica di bordo; intertwiner BBGN; compatibilità con la torsione K_T e con i trasporti Cartan.
