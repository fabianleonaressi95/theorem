# Audit — Registro delle correzioni

## C1 — Slide Vesica (Sez. 3): terminologia

**Attuale**: "L è l'altezza della vesica: L = 2·√(R² − (R/2)²) = √3·R".
**Corretto**: L è la **corda comune** (larghezza della vesica / diametro del cerchio di sezione). L'altezza della vesica è h=2(R−d/2); per d=R, h=R.
**Testo proposto**: «La corda comune L = 2√(R²−d²/4). Per d=R: L=√3R≈1,732R (EXACT). L'altezza della vesica è h=2(R−d/2)=R per d=R.»

## C2 — Slide sfere (Sez. 4)

**Attuale**: "r = √(R² − d²/4)" senza ipotesi.
**Corretto**: aggiungere «per due sfere **congruenti** di raggio R; il cerchio di intersezione giace nel **piano radicale** (piano dei punti equidistanti dai centri); r=L/2».
**Testo proposto**: «Due sfere congruenti R, centri a distanza d: l'intersezione è un cerchio nel piano radicale, r=√(R²−d²/4). Per d=R: r=(√3/2)R e L=2r=√3R.»

## C3 — Slide pallone (Sez. 5)

**Attuale**: "60 × 12° = 720°. Difetto angolare totale, come nel teorema di Cartesio."
**Corretto**: «Ogni vertice: difetto δ=360°−(108°+2·120°)=12°. Per Gauss–Bonnet, la somma dei difetti su una sfera topologica è 720°=4π sr (∫K dA con K=1/R²).»

## C4 — Slide A₅ (Sez. 6)

**Attuale**: conteggi corretti; coincidenza 60↔60 dichiarata non dimostrata — **già onesto**.
**Da aggiungere**: «La biiezione V↔A₅ esiste (azione transitiva, stabilizzatore banale) ma non è canonica: dipende dalla scelta del vertice base. Per canonizzarla serve una struttura aggiuntiva.»

## C5 — Slide Q6 (Sez. 8)

**Attuale**: "64 configurazioni, 1+7+7+49" senza specificare T.
**Corretto**: «Q6=T_L⊗T_R con T=1⊕V (dim 7) — specificare quale azione a 8 elementi produce questa decomposizione. Se T è la regolare di Z₂³ la decomposizione è diversa (otto 1-dim).» Vedi V6 in `02_verifiche_matematiche.md`.

## C6 — Slide spinori (Sez. 7)

**Attuale**: tavola mancante + affermazioni corrette (360°→−1, 720°→+1).
**Corretto**: inserire la tavola T1 (`04_tavole_mancanti.md`) e aggiungere la cautela: «Il ricoprimento doppio è proprietà del gruppo 2I, non del pallone: nessun collegamento spinoriale del poliedro è dimostrato.»

## C7 — Slide PSU–Anti-Twin (Sez. 9)

**Attuale**: g±=g_c±g_r, g_c e g_r "da definire" — onesto ma incompleto.
**Corretto**: presentare l'ansatz come HYPOTHESIS con il modello minimo dell'appendice: g_c = metrica di fondo conforme (es. Minkowski o una g di Schwarzschild), g_r = perturbazione traceless-distribuita con parità opposta nei due settori; la gola l=0 come ipersuperficie di simmetria. Etichettare esplicitamente cosa è GR standard vs ipotesi nuova.

## C8 — Slide "Tre livelli" (Sez. 12)

**Attuale**: tre colonne (Dimostrato / Da verificare / Ipotesi) — struttura corretta.
**Corretto**: allineare le etichette alle sei canoniche e marcare la voce "Discretizzazione dei 720°" come OPEN (nessuna discretizzazione esplicita esiste nel testo).

## C9 — Fibonacci/Zeckendorf (da aggiungere)

Sezione assente nel layer testuale. Contenuto corretto da inserire (V7): G_F ha **6** elementi, G_Z **7** — non "due gruppi da 7". Verificare che nessuna slide implichi il contrario (controllare immagini).

## C10 — Visione binoculare e Zernike (da aggiungere o verificare)

Sezioni richieste dalla narrazione assenti dal testo. Contenuto corretto in `05_presentazione_rivista.md` §2–3 e tavole in `04_tavole_mancanti.md` T2–T3.
