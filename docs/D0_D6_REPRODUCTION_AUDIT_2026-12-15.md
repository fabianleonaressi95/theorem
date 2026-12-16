# D0–D6 — Audit di riproducibilità degli artefatti recenti

**Data:** 2026-12-15  
**Branch di documentazione:** `docs/d0-d6-multidimensional-architecture-2026-12-15`  
**Perimetro:** verifica statica diretta di note, JSON e script delle PR #1384–#1393.  
**Limite:** gli artefatti sono stati letti dai rispettivi branch; in questa passata non sono stati rieseguiti gli script né ricostruiti gli ambienti. Le conclusioni qui sotto sono quindi audit documentali/statici, non una certificazione di riproducibilità runtime.

## 1. Esito sintetico

La mappa D0–D6 regge come architettura di lavoro, ma la lettura diretta degli artefatti ha trovato discrepanze che impediscono di promuovere alcuni numeri a risultati consolidati.

| PR | Dominio | Esito dell'audit statico | Conseguenza |
|---|---|---|---|
| #1384 | D6→D4 | Mappa biiettiva e 32/64 stati sono riportati coerentemente nel JSON; Panum sintetico non monotono | NUMERIC / MODELLO DA VERIFICARE |
| #1385 | D6↔D4 | Il calcolo della MI condizionata al settore usa una marginale non coerente con i pesi condizionali; il controllo della chain rule tollera 0.05 bit | BLOCCATO per la decomposizione per settore; non citare 2.825 bit come misura certificata |
| #1387 | D3 | ODE B0–B4 verificata nel modello numerico dichiarato; manca validazione su traiettorie sperimentali reali | NUMERIC / CONDITIONAL |
| #1388 | D4 | Argomento del punto fisso dimostra il NO-GO sotto le ipotesi dichiarate | PROVED, circoscritto |
| #1389 | D6↔D4 | Observer sintetico: curva quasi piatta e MI di disparità ~0.248 bit; non è un modello umano | NUMERIC, non fisiologico |
| #1390 | D3→D6→D4 | Mappa Φ definita; copertura bassa e transizioni quasi tutte self-loop; nota omette una piccola occupazione 7_R | EXACT_DEFINITION + NUMERIC |
| #1391 | D3→D6 | JSON mostra accordo pinhole/sfera 100% su A e 99.943% su B | NUMERIC, confronto geometrico semplificato |
| #1392 | D1→D4 | Baseline persistenza non battuta; script usa denominatore di copertura fisso 64 anche a L1/L2; test eye-swap non discriminante | predizione negativa qualitativa da conservare; statistiche di copertura e H2 da rifare |
| #1393 | D3→D4 | Le dimensioni dichiarate per S2 non coincidono con la codifica nel codice (1024, non 2048); l'affermazione «ogni stato una sola volta» non è dimostrata dai soli riepiloghi JSON | esperimento da correggere prima di generalizzare |

## 2. Findings bloccanti e riparazioni richieste

### A. PR #1385 — MI condizionata al settore e chain rule

File letti:
- `scripts/audit_binocular_mi_v2.py` — SHA `8379d414052513a447df6e5166aaaaeb16702797`
- `audits/BINOCULAR_MI_V2.json` — SHA `a5c625952a71fe864e128b6bdc478e9154362107`
- `research/vesica_spacetime_audit/31_mi_binoculare.md` — SHA `03a2d82fa8313ed6b5bdc27073eb055782293819`

Nel metodo `sector_conditional_mi`, dopo aver costruito (Q(z\mid s,c)), il codice calcola `pzc = Q.mean(0)`. Ma il prior degli stimoli condizionato all'evento (C=c) non è uniforme: deve essere proporzionale a (p(c\mid s)), cioè ai pesi `wk`. La marginale corretta è quindi
[
p(z\mid c)=\sum_s p(s\mid c)\,p(z\mid s,c),
\qquad p(s\mid c)\propto p(c\mid s),
]
non la media non pesata delle righe di (Q). Il codice usa invece `ps = wk / wk.sum()` per il termine congiunto della MI, ma una marginale `pzc` costruita con prior diverso. Le due distribuzioni non sono coerenti.

Inoltre il test di chain rule imposta `consistent = abs(decomp-I64) < 0.05`. Una tolleranza di 0.05 bit non è un certificato della regola esatta; il JSON riporta `decomp=3.068445` e `I(S;Z64)=3.019611`, differenza circa **0.048834 bit**, e la marca comunque coerente. La chain rule richiede uguaglianza, a parte l'errore numerico esplicitamente misurato; qui il controllo è costruito per accettare quasi tutto lo scarto osservato.

**Decisione:** la MI complessiva (I(S;Z_{64})\approx3.020) e il guadagno del secondo occhio sono stime distinte dal problema della MI condizionata. Non cancellare i dati grezzi, ma declassare la decomposizione per settore e l'affermazione «il settore 49 trasporta 2.83 bit / 94%» a **BLOCKED** finché non si corregge la marginalizzazione, si ricalcola il bootstrap e si verifica la chain rule con una tolleranza motivata dal solo errore numerico.

### B. PR #1392 — copertura multiscala e test eye-swap

File letti:
- `scripts/audit_q6_multiscale_dynamics.py` — SHA `9219333ddc9a16f6dccebda75cc742a3f334a112`
- `audits/Q6_MULTISCALE.json` — SHA `bd561ca3439dcea102c6f5039031a7b3ddb9fcdf`
- `research/vesica_spacetime_audit/37_multiscala_e_predizione.md` — SHA `ae1d7879d14a3d05ad04bc803d9c6e996cd416ab`

**Errore nella frazione di copertura.** La funzione `stats` divide sempre il numero di stati visitati per (8^2=64), anche a L1 e L2. I valori 7/64 e 8/64 non sono frazioni dello spazio a 256 e 784 stati. Con i conteggi dichiarati, le coperture corrette sono:
- L0: (5/64=7.8125\%);
- L1: (7/256\approx2.7344\%), non 10.9375%;
- L2: (8/784\approx1.0204\%), non 12.5%.

Questo errore non cambia il numero assoluto di stati visitati, il self-loop o l'accuratezza riportati, ma invalida la colonna `frac_of_space` e le interpretazioni quantitative che ne dipendono.

**Test eye-swap non discriminante.** Il codice definisce un `phi_swap` che inverte effettivamente l'ordine degli occhi, ma la traiettoria A è simmetrica rispetto al piano mediano (y=0): lo scambio restituisce quindi la stessa occupazione aggregata. Inoltre la funzione `sectors` collassa 7_L e 7_R in un'unica etichetta 7, per cui l'output non può documentare uno spostamento tra i due settori. La nota afferma che l'eye-swap sposta massa tra 7_L e 7_R, ma il JSON non lo mostra. H2 è quindi **non verificata** dal risultato pubblicato; serve una traiettoria asimmetrica e statistiche separate 7_L/7_R.

**Geometria dei livelli:** L1 costruisce 8 bande/16 zone per occhio (256 coppie) e L2 14 bande/28 zone (784 coppie), come dichiarato. Tuttavia la seconda chiamata `refine(E1, PSI)` tratta gli estremi di `E1` come estremi del dominio e non reinserisce esplicitamente i limiti fisici (0) e (\pi/2): la partizione L2 va controllata rispetto al dominio completo prima di chiamarla raffinamento annidato.

**Decisione:** conservare il risultato qualitativo «il predittore Markov non batte la persistenza nel protocollo testato», ma correggere copertura, H2 e costruzione L2 prima di usare il report come certificato multiscala.

### C. PR #1393 — cardinalità S2 e ricorrenza

File letti:
- `scripts/audit_q6_augmented_state.py` — SHA `fc6c474af20b918bc74ad8e8bc1b77d9d56d54cc`
- `audits/Q6_AUGMENTED_STATE.json` — SHA `afcb46c8265ee64addcb93ee3e3a5719d23263b8`
- `research/vesica_spacetime_audit/38_stato_aumentato.md` — SHA `9360c66662ae8a34a7facfc66de9565d177d7200`

La definizione implementata per S2 è `(q*4+vb)*4+sb`: con 64 valori di (q), 4 bande di velocità e 4 di spin, il numero massimo è (64\cdot4\cdot4=1024), non 2048. La tabella della nota va corretta o la codifica va modificata, dichiarando quale delle due dimensioni è voluta.

La diagnosi «ogni stato aumentato è visitato una sola volta» non è contenuta nei campi riepilogativi del JSON: questi riportano soltanto il numero di stati distinti A/B. Il codice costruisce conteggi di transizione, ma non esporta istogrammi delle visite o un controllo esplicito `max(count(state)) == 1`. Il fenomeno di scarsità/assenza di ricorrenza è plausibile e coerente con gli esiti, ma la formulazione assoluta richiede un certificato esplicito.

**Decisione:** mantenere l'esito negativo della previsione rispetto alla persistenza, ma distinguere «stati osservati pochi e transizioni non generalizzanti» da «ogni stato visitato una sola volta», che resta da certificare.

## 3. Correzioni secondarie di tracciabilità

### PR #1390 — descrizione e partizione

Il file `36_ponte_dinamica_q6.md` identifica nell'intestazione la PR #1391, benché l'artefatto sia incluso in #1390. Inoltre descrive la traiettoria come se visitasse soltanto i settori 1 e 49 e non 7_L; il JSON mostra anche una piccola occupazione 7_R per B (circa 1.31%). Correggere intestazione e formulazione: la copertura è parziale, 7_L è assente, ma 7_R non è identicamente assente.

### PR #1384 — Panum

La correzione della mappa e la misura su ensemble sintetico sono documentate. I tassi di fusione non monotoni sono un risultato negativo del modello sintetico, non una stima della curva fisiologica di Panum. Non trasferire quei tassi alla fisiologia umana.

### PR #1387 — dinamica continua

Il JSON conferma il confronto balistico e i controlli numerici dichiarati. Nel controllo Magnus il campo `sign_check` contiene ancora «verify sign»: il segno fisico del termine deve essere verificato analiticamente prima di promuovere B2 da controllo numerico a verifica fisica. Il documento stesso mantiene correttamente aperta la validazione su dati reali e la codifica Q6.

### PR #1388 — NO-GO

L'argomento è un teorema breve e valido sotto le ipotesi espresse: una partizione-preservante deve fissare il blocco singleton, quindi l'azione non può essere regolare/transitiva. Non estendere il risultato a leggi non regolari, azioni su spazi di funzioni o codifiche con etichette ausiliarie.

## 4. Impatto sulla matrice D0–D6

1. **D3→D5:** il modello B0–B4 resta un modello meccanico continuo, non un modello elettromagnetico; D5 non va inserito artificialmente nel caso del pallone se non interviene un modello di illuminazione/osservazione.
2. **D5→D6:** gli artefatti #1384–#1391 coprono una geometria osservativa semplificata, non la catena completa radiometria→ottica oculare→retina→fototrasduzione→circuiti neurali.
3. **D6→D4:** la funzione Φ è definita nel setup pinhole; la mappa è una quantizzazione osservativa, non un'identificazione fra stati retinici/neuronali e Q6.
4. **D4 dinamico:** #1392–#1393 non forniscono una legge predittiva Q6. Il risultato negativo contro la persistenza va conservato, mentre le metriche multiscala e alcune diagnosi di ricorrenza richiedono correzioni.
5. **49 stati:** la partizione 1+7+7+49 resta intatta. La correzione della MI condizionata non autorizza a rimuovere o reinterpretare i 49 stati; sospende soltanto un'affermazione quantitativa specifica sulla loro informazione.

## 5. Ordine di riparazione

1. Correggere `sector_conditional_mi`: marginale condizionale pesata coerentemente e chain rule con controllo numerico non permissivo.
2. Rigenerare `BINOCULAR_MI_V2.json`, bootstrap e nota #1385; registrare i valori precedenti come versione superata, non cancellarli.
3. Correggere #1392: copertura con cardinalità del livello, eye-swap effettivo con etichette 7_L/7_R distinte, raffinamento L2 su tutto ([0,\pi/2]).
4. Correggere #1393: cardinalità S2 e istogrammi di visita/ricorrenza esportati.
5. Correggere #1390: intestazione PR e occupazione 7_R.
6. Rerun degli script, confronto deterministico dei JSON e CI prima di aggiornare gli status del registro.

## 6. Stato epistemico dopo questo audit

- **PROVED:** NO-GO di #1388, entro le ipotesi dichiarate; definizioni combinatorie della partizione Q6.
- **EXACT_DEFINITION:** funzione Φ nel modello di osservazione dichiarato, non la sua validità fisiologica.
- **NUMERIC:** risultati di simulazione che restano accompagnati da parametri, ensemble e protocollo.
- **CONDITIONAL:** dinamica B0–B4 nel modello e nei parametri implementati.
- **BLOCKED:** decomposizione MI per settore di #1385; metriche di copertura e test H2 di #1392; cardinalità e diagnosi assoluta di ricorrenza di #1393.
- **OPEN:** previsione Q6 superiore a persistenza e confronto con dati sperimentali/psicofisici umani.



## 7. Addendum — riparazioni e ricalcolo indipendente (2026-12-15)

Questa sezione **supersede** le diagnosi quantitative delle sezioni 1–3 per #1385, #1392 e #1393. I branch delle tre PR sono stati aggiornati con correzioni a script, JSON e note. I risultati numerici qui sotto sono stati ricalcolati indipendentemente in Python riproducendo le formule e i parametri del codice aggiornato; non sono stati ottenuti eseguendo direttamente i file dal repository. GitHub non ha restituito check-run o workflow per i nuovi commit, quindi resta da fare un rerun nel runtime/CI del progetto.

### #1385 — MI condizionale corretta

La marginale è ora costruita usando il medesimo prior condizionale del termine congiunto:
`p(s|c) ∝ p(c|s)` e `p(z|c)=Σ_s p(s|c)p(z|s,c)`.

Ricalcolo sullo stesso ensemble (2025 stimoli, 250 osservazioni per stimolo):
- `I(S;Z64)=3.0196109995 bit`;
- `I(S;Z8)=2.0097422902 bit`;
- `I(S;C)=0.7395906185 bit`;
- `I(S;Z|C=49)=2.7675685939 bit`;
- frequenza di `C=49`: 0.7835120988;
- contributo pesato del settore 49: 2.1684234775 bit, circa 71.81% della MI totale;
- residuo della chain rule: circa `1.33e-15 bit`, soglia numerica `1e-10 bit`;
- bootstrap stimolo-level B=200 per la MI condizionata del 49: media 2.7649596 bit, CI percentile 95% [2.7443962, 2.7871968].

La vecchia interpretazione «2.825 bit = 94% della MI totale» era doppiamente scorretta: il valore condizionale era calcolato con marginale incoerente e una MI condizionata non è il contributo incondizionato. Il nuovo report separa le due quantità. La stima resta NUMERIC, riferita al canale sintetico.

### #1392 — cardinalità, copertura e scambio degli occhi

L2 ora raffina tutte le bande L1 reinserendo i limiti fisici `0` e `pi/2`. Le cardinalità effettive sono L0=64, L1=256, L2=1024. Le coperture ricalcolate sono:
- L0: 5/64 = 7.8125%;
- L1: 7/256 = 2.734375%;
- L2: 10/1024 = 0.9765625%.

La diagnostica distingue 7_L da 7_R. La traiettoria A è simmetrica e non discrimina lo scambio; sulla traiettoria B, 7_R=1.313535% diventa 7_L=1.313535% dopo eye-swap, con residuo massimo 0. È un controllo esatto di permutazione delle etichette, non una prova fisiologica.

Il predittore Markov continua a non superare la persistenza: sulle transizioni non-self-loop l'accuratezza è 14.29%, 9.09% e 7.14% ai livelli L0–L2, con soli 7, 11 e 14 cambi. Il risultato è NUMERIC e circoscritto.

### #1393 — spazio aumentato e ricorrenza

La codifica S2 ora corrisponde alla definizione dichiarata e include tutti i fattori: `q × v_dir × speed_band × spin_band = 64×8×4×4 = 8192`. S3 è stato definito senza ambiguità come `q_t × (vdir_t,vdir_{t-1})`, con cardinalità 4096; non è il prodotto completo `S1_t × S1_{t-1}`.

Gli istogrammi di visita smentiscono la vecchia frase «ogni stato è visitato una sola volta»: esistono ripetizioni sostanziali in tutti i livelli. Esempi: massimo conteggio per stato in A/B = 843/1081 per S0, 626/1053 per S1, 439/541 per S2, 626/1053 per S3. La copertura però crolla a 0.134% in S2 e 0.220–0.244% in S3. Il finding corretto è quindi **bassa copertura dello spazio aumentato con stati ripetuti**, non assenza di ricorrenza.

La persistenza resta superiore al Markov su tutti i livelli e l'accuratezza sui cambi resta 0% in questo hold-out sintetico. La diagnosi è NUMERIC, non un NO-GO universale per Q6.

### Stato dopo le riparazioni

- **Corretto nei branch delle PR:** script, JSON e note di #1385, #1392, #1393.
- **Ricalcolo indipendente:** eseguito con Python sulle stesse formule, griglie, traiettorie e parametri riportati.
- **Non ancora certificato:** esecuzione dei file aggiornati nel runtime del repository, test di regressione e CI; i nuovi commit non hanno check-run associati.
- **Status epistemico:** risultati NUMERIC aggiornati; previsione Q6 superiore alla persistenza resta OPEN.
