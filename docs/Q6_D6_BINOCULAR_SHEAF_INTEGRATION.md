# D6 → Q6: integrazione binoculare e connessione sferica

**Stato:** MODELLO DA VERIFICARE. Questa estensione collega il canale osservativo sintetico D6 alla sheaf Q6; non è una validazione fisiologica.

## 1. Input osservativo e codifica

L'input D6 è la quadrupla continua
\[
o=(h_L,v_L,h_R,v_R),
\]
dove le coordinate sono deviazioni angolari dei due occhi rispetto alla fissazione. La codifica per occhio è quella corretta già usata negli audit binoculari:
\[
b(h,v)=2\,\#\{e\in E: |h|\ge e\}+\mathbf 1_{v\ge0},
\quad E=(0.17213258,0.3258972,0.5186336).
\]
Poi
\[
q=8z_L+z_R\in\{0,\ldots,63\}.
\]
Si conserva la partizione esatta:
\[
64=1+7_L+7_R+49_{LR}.
\]
I valori continui e la disparità 2D
\[
\delta=(h_R-h_L,\ v_R-v_L)
\]
restano disponibili come feature. Non si presume che q da solo contenga l'informazione retinica.

### Provenienza delle soglie

La PR #1385 v2 e la PR #1391 usano le soglie (0.17213258, 0.3258972, 0.5186336). La PR #1384 aveva soglie quantiliche leggermente diverse (0.1683587, 0.3273260, 0.5339160). Il modulo mantiene entrambe le terne per tracciabilità, ma usa come default la terna v2 per interoperabilità con #1385/#1391. L'effetto della scelta delle soglie va misurato in un audit di sensibilità; non si dichiara che siano universali.

## 2. Proiezione e triangolazione continua

È implementata una geometria pinhole con baseline e distanza di fissazione esplicite. La convenzione di asse x è specchiata rispetto alla convenzione illustrativa di alcuni audit: occhio L a +B/2 e occhio R a -B/2, così la disparità orizzontale positiva è coerente con la parametrizzazione h_L=h_c-d_h/2, h_R=h_c+d_h/2 della PR #1385.

La triangolazione restituisce il punto medio dei punti più vicini sulle due rette visive; restituisce None per raggi paralleli o rivolti all'indietro. Per raggi ideali generati dallo stesso punto, il recupero è esatto a precisione floating-point. Questo è un modello pinhole sintetico, non un modello anatomico completo.

## 3. Stalk e connessione

Il prototipo sheaf di rango due viene interpretato qui come un fascio di **vettori di disparità tangenti**:
\[
\mathcal F(q)=T_{c_q}S^2\simeq\mathbb R^2.
\]
Il riferimento locale c_q è la direzione ciclopica media associata allo stato q, stimata esclusivamente sui dati di training. Le due componenti dello stalk sono l'approssimazione al primo ordine delle componenti orizzontale/verticale della disparità nel frame tangente locale, ottenuta da (h_R-h_L, v_R-v_L) presso la direzione ciclopica. Non si usa qui il log-map sferico esatto fra i due raggi oculari.

Per un arco q→q', il trasporto U_{qq'} è la rappresentazione 2×2 del trasporto parallelo di Levi-Civita lungo il minore arco geodetico sulla sfera unitaria. Le mappe di restrizione sono (U_e,I), quindi
\[
(\delta_{\mathcal F}x)_e=U_ex_u-x_v,
\qquad L_{\mathcal F}=\delta_{\mathcal F}^*\delta_{\mathcal F}.
\]
Il Laplaciano ordinario è il controllo con U_e=I. Il confronto isola così l'effetto del trasporto geometrico, a parità di nodi, feature e readout.

Gli stati non osservati nel training ricevono il frame ciclopico medio globale. Questa convenzione è esplicita e il numero di stati osservati viene riportato; l'effetto della copertura incompleta è una limitazione del benchmark.

## 4. Benchmark

Il benchmark usa stimoli sintetici 2D (h_c,v_c,d_h,d_v), rumore gaussiano indipendente per occhio e la medesima codifica Q6. Le feature per nodo sono le medie della disparità tangente al primo ordine, trasportata nel frame dello stato e pesata per la frequenza dello stato. Il target è la profondità ottenuta dalla triangolazione pinhole dei raggi senza rumore.

Confronti:
1. triangolazione continua sui raggi rumorosi (baseline geometrica, nessuna rete);
2. diffusione su grafo ordinario (connessione piatta U=I) + readout ridge;
3. diffusione su fascio sferico (trasporto Levi-Civita) + identico readout ridge.

Il filtro usa τ=1/12, coerente con il limite superiore 12 per lo spettro del Laplaciano di un grafo 6-regolare con trasporti ortogonali. Il readout ridge seleziona la regolarizzazione solo sul validation set. Lo split è per stimolo, non per singola osservazione, per evitare leakage fra repliche dello stesso stimolo.

Il benchmark è sintetico e dipende da baseline, distanza di fissazione, griglia e rumore dichiarati nello script. Non misura acuità stereoscopica umana e non valida il modello di Panum.

## 5. Interpretazione

Il test discriminante non è che la sheaf produca un numero diverso: è che migliori l'errore di profondità su stimoli tenuti fuori rispetto al grafo ordinario, con copertura Q6 e rumore identici. La triangolazione continua è un riferimento geometrico che dispone delle misure angolari non quantizzate; non è un concorrente con lo stesso livello di informazione.

I 49 stati misti sono mantenuti come settore combinatorio. Un eventuale loro contributo alla prestazione deve essere dimostrato da ablazioni (tutti gli stati vs rimozione/mascheramento del settore 49), non assunto dalla dimensione 49 o dall'informazione mutua calcolata in un altro protocollo.

## 6. Stato epistemico

| Claim | Stato | Precisazione |
|---|---|---|
| Mappa 8 zone per occhio e codifica Q6 | EXACT_CERTIFICATE per enumerazione | soglie dipendenti dal protocollo |
| Partizione 1+7+7+49 | EXACT_CERTIFICATE | dimensioni dei settori |
| Proiezione pinhole e triangolazione | PROVED per formule dichiarate | geometria sintetica e convenzioni fissate |
| Trasporto sferico 2×2 ortogonale | PROVED per costruzione | sfera unitaria e minore arco geodetico |
| Laplaciano sheaf semidefinito positivo | PROVED per identità di energia | prodotto interno euclideo |
| Miglioramento SNN rispetto a GNN | OPEN fino all'audit hold-out | benchmark sintetico, split per stimolo |
| Interpretazione fisiologica dei 49 stati | OPEN | non identificata |


## 7. Primo audit CI e risultato negativo da conservare

Run GitHub Actions #49631391706: SUCCESS. I 12 test dei due moduli sheaf/D6 passano; compilazione e i due audit sono completati. Il JSON riproducibile è [Q6_D6_SHEAF_BENCHMARK.json](../audits/Q6_D6_SHEAF_BENCHMARK.json).

Protocollo: 2.025 stimoli, 100 repliche rumorose per stimolo, sigma=0,05 rad, baseline=0,065 m, fissazione=0,30 m; split per stimolo 70/15/15. Sono stati osservati 58 stati su 64 nel training; per i sei non osservati è stato usato il frame ciclopico medio globale, come dichiarato nel protocollo. La massa del settore 49 nel training è 78,42%.

| Modello | Errore relativo mediano test | Errore relativo medio test |
|---|---:|---:|
| Triangolazione pinhole continua su raggi rumorosi | 10,72% | 13,72% |
| GNN: diffusione ordinaria + ridge | 8,1905% | 12,1391% |
| Sheaf: trasporto sferico + ridge | 8,1900% | 12,1393% |
| Sheaf senza settore 49 | 14,6235% | 20,0351% |

**Risultato da non sovrainterpretare:** la differenza appaiata SNN−GNN nell'errore relativo medio è +1,74×10⁻⁶; bootstrap appaiato a 2.000 repliche, IC percentile 95% [−6,24×10⁻⁶, +8,98×10⁻⁶]. L'intervallo include zero. Verdetto: **NO_DEMONSTRATED_SHEAF_ADVANTAGE** in questo benchmark. La connessione ha curvatura discreta K=0,050889 e il Laplaciano ha autovalori estremi numerici 0,0000525 e 11,9999475, ma questo non si traduce in un guadagno predittivo misurabile rispetto alla GNN.

L'ablazione del settore 49 peggiora l'errore in questo ensemble sintetico; è un'indicazione di dipendenza dal settore nel protocollo, non una prova di un meccanismo fisiologico dei 49 stati. La triangolazione continua è un baseline geometrico non addestrato, mentre GNN/SNN usano un readout supervisionato; il confronto non è una gara a parità di ipotesi statistiche.

Status finale del benchmark: **NUMERIC**, sintetico e dipendente da griglia, soglie, rumore, baseline, fissazione e split dichiarati. Nessuna validazione umana, nessuna validazione fisiologica e nessun modello deep end-to-end sono stati eseguiti.
