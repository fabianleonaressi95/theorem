# La narrazione unificante: dal discreto alla percezione all'informazione — e il problema del pallone

Documento di sintesi per la presentazione. Non una collezione
di risultati: una dimostrazione progressiva.

## Il principio

> **Principio di continuità strutturale e perdita informativa.**
> Una struttura discreta può rappresentare una struttura
> continua soltanto attraverso operatori espliciti di
> codifica, proiezione e ricostruzione. La validità del
> passaggio non dipende dalla coincidenza delle cardinalità,
> ma dalla conservazione delle relazioni rilevanti, dalla
> compatibilità delle simmetrie e dalla controllabilità dei
> nuclei degli operatori. Ogni trasformazione dichiara quali
> invarianti conserva, quali informazioni perde, quali
> proprietà restano non dimostrate.

## I cinque livelli

### I · Fondamenti — la simmetria organizza

`Aut(+) = GL(3,2)` [168], `Aut(d_H) = B₃` [48], intersezione
`S₃` [6]. La decomposizione `64 = 1+7_L+7_R+49` non è una
scelta: è l'unica partizione compatibile con entrambe le
simmetrie, e coincide con le orbite di `GL(3,2)×GL(3,2)`.

**Domanda posta**: quali stati sono possibili?
**Risposta certificata**: esattamente 64, in quattro settori.

### II · Geometria dell'osservazione — la proiezione produce

Due occhi, due proiezioni, triangolazione. L'orottero di
Vieth–Müller è il luogo a disparità nulla (|δ| < 2e-16);
Panum è la banda di tolleranza (|δ| ≤ 0.02), non il luogo.
Il modello `R_LH_L + R_RH_R = I` è l'ideal observer —
validato contro la letteratura (Georgeson–Wallis,
Marr–Poggio, JOV 2020).

**Domanda posta**: come due immagini parziali ricostruiscono
lo spazio?
**Risposta certificata**: per triangolazione esatta dentro
la zona di fusione; per modello operatore del primo ordine.

### III · Codifica e selezione — il campionamento sceglie

La luce arriva come campo continuo `L(λ,x,θ,t)`. I coni la
proiettano in 3 dimensioni: **78 dimensioni spettrali sono
metameriche** — due spettri diversi producono le stesse
risposte LMS (dimostrato esattamente). La fusione binoculare
e le zone ciclopiche campionano: 8 zone per occhio,
definite su coordinate ciclopiche — `zone_L == zone_R`
per costruzione, con costo di quantizzazione +7.7%.

**Domanda posta**: quali configurazioni sopravvivono alla
selezione?
**Risposta certificata**: quelle compatibili con la
geometria di fusione, non quelle statisticamente ottimali.

### IV · Struttura fisica — l'informazione ha un bilancio

Ogni operatore ha un nucleo. `dim ker A + rank A = dim V`.
La traccia completa:

| Stadio | Conservato | Perso | Tipo |
|--------|-----------|-------|------|
| Spettro→LMS | 3 dim coniche | metamerismo (78-dim) | informazione |
| LMS→immagini | cromatica+spaziale | spettro non ricostruibile | informazione |
| Immagini→disparità | geometria binoculare | dettagli | risoluzione |
| Disparità→zone | coerenza coordinate | quantizzazione | risoluzione |
| Zone→Q6 | struttura combinatoria | mappa zona→T | rappresentazione |
| Q6→Zeckendorf | codifica discreta | automa canonico | non-automaticità |

Tre fenomeni distinti: **perdita di informazione**,
**perdita di risoluzione**, **mancata rappresentabilità
automatica**. Non sono lo stesso fallimento.

### V · Sintesi — la traccia governa

La matrice di tracciabilità (#1377) dimostra che tutte le
conclusioni locali sono mutuamente coerenti.

**Proposizione centrale**:
> Q6 è un modello di trasporto dell'informazione geometrica
> e combinatoria della visione, **non** una codifica
> integrale dello spettro luminoso.

## La domanda che il pallone pone

Fino a qui la catena è **statica**: configurazioni,
proiezioni, campionamenti, stati. La visione descrive un
mondo che *cambia* — e la struttura Q6 deve poter descrivere
il cambiamento, non solo la configurazione.

Il problema del pallone è il primo problema **dinamico**
della teoria:

```
m·r̈ = mg + F_D + F_M          (gravitazione + drag + Magnus)
```

- `F_D`: resistenza aerodinamica, dipendente dalla velocità
- `F_M`: effetto Magnus, dipendente dal moto rotazionale
- `Δp`: impulso istantaneo delle interazioni

Le domande che la struttura deve rispondere:

1. **Evoluzione**: come passa il sistema da configurazione
   a configurazione? (tempo orizzontale: `Q_0→Q_1→…→Q_t`)
2. **Relazione simultanea**: quali componenti di una
   configurazione sono accoppiate? (tempo verticale:
   `M_t = a(t)b(t)^T` — la struttura ANOVA)
3. **Conservazione**: momento angolare, quadrimomenti,
   energia — quali invarianti il trasporto discreto
   preserva?
4. **Osservabilità dinamica**: il pallone che descrive una
   traiettoria curva per Magnus è la stessa struttura che
   codifica la visione binoculare?

Il pallone non è un esempio a sé: è il **primo test di
pertinenza dinamica** della struttura. Se Q6 può descrivere
la traiettoria di un pallone — un problema fisico reale,
misurabile, con note analitiche — allora la struttura non è
soltanto un linguaggio per la percezione: è un candidato
linguaggio per la dinamica.

## La tesi per Baldi, in una frase

> La realtà osservabile viene ricostruita attraverso
> trasformazioni successive fra strutture discrete e
> continue. La simmetria organizza gli stati possibili;
> l'accoppiamento definisce le relazioni; la proiezione
> produce osservazioni; la triangolazione ricostruisce la
> geometria; il campionamento seleziona le configurazioni;
> l'analisi spettrale ne studia l'informazione conservata.
> **E la domanda finale è se la stessa struttura può
> descrivere come quelle configurazioni evolvono — il
> problema del pallone.**

## Stato epistemologico onesto

- **Certificato**: simmetrie, ANOVA, accoppiamento,
  trasporto Hodge, geometria VM, catena fisica, metamerismo,
  zone-rule ciclopiche, traccia di coerenza.
- **Aperto con precisione**: codifica canonica zone→T,
  automa finito alternativo, Hodge k≥1, convergenza
  continuo, e ora **dinamica**: il problema del pallone.
- **Non dimostrato**: che Q6 sia un modello biologico
  della visione; che sia un linguaggio della dinamica
  fisica. Sono le due ipotesi che il lavoro propone di
  verificare, non risultati già ottenuti.
