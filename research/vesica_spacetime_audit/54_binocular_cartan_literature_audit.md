# 54 — Letteratura e audit concettuale: cinematica binoculare, disparità e geometria di Cartan

**Data:** 2026-12-16  
**Stato complessivo:** letteratura verificata; ponte fisiologia–Cartan `OPEN`.  
**Scopo:** stabilire che cosa è già noto, che cosa è già implementato in D6/Q6 e quali misure mancano prima di attribuire torsione/curvatura ai due canali oculari.

## 1. Risultato bibliografico decisivo: lo spazio binoculare è 6D

Hess, *On the role of ocular torsion in binocular visual matching*, Scientific Reports 8, 10666 (2018), DOI [10.1038/s41598-018-28513-8](https://doi.org/10.1038/s41598-018-28513-8), §Introduction, afferma esplicitamente:

> “the configuration space of ocular rotations is in general three-dimensional (six-dimensional considering binocular eye movements)”

Quindi il conteggio 3+3 non è una nostra analogia: è esplicito nella letteratura. La configurazione generale può essere scritta come
\[
\mathcal C_{\rm bin}=SO(3)_L\times SO(3)_R,\qquad
\dim\mathcal C_{\rm bin}=6.
\]
Ogni fattore descrive l'orientamento 3D di un occhio. Questa è la configurazione cinematica generale, non la prova che tutte le sei direzioni siano liberamente accessibili durante la fissazione: leggi oculomotorie e fusione impongono vincoli e selezionano sottoinsiemi di configurazioni.

Hess mostra inoltre che la fusione fuori dal piano orizzontale richiede aggiustamenti torsionali relativi dei due occhi; ricava formule trigonometriche e curve iso-torsione e confronta le predizioni con saccadi di rifissazione da lontano a vicino. La torsione oculare è quindi un grado cinematico reale, funzionalmente rilevante per la corrispondenza retinica, non una metafora.

**Conseguenza:** la base matematica corretta per la cinematica è una coppia di rotazioni 3D, non sei coordinate cartesiane retiniche e non la quadrupla D6 già usata negli audit precedenti.

### Aggiornamento 2026: formulazione binocular Listing

Turski (2026), *Ab Initio Binocular Formulation of Listing's Law*, Journal of Eye Movement Research 19(3):56, DOI [10.3390/jemr19030056](https://doi.org/10.3390/jemr19030056), formula una cinematica binoculare che tiene conto delle asimmetrie degli assi ottici e scompone il cambiamento di postura in parte senza torsione e parte torsionale. Usa vettori di Rodrigues e discute vincoli binoculari, regola del mezzo angolo e non-commutatività delle sequenze di rotazioni. È un riferimento recente utile per la parametrizzazione e per il problema dei vincoli; non è una dimostrazione di una connessione di Cartan nella retina o nella scena.

## 2. Due modi torsionali binoculari: cycloversion e cyclovergence

Van Rijn, Van der Steen & Collewijn (1992), *Visually induced cycloversion and cyclovergence*, Vision Research 32, 1875–1883, DOI [10.1016/0042-6989(92)90048-N](https://doi.org/10.1016/0042-6989(92)90048-N), confrontano movimenti torsionali con stimoli in fase e in opposizione di fase. Gli autori distinguono:
- **cycloversion:** componente torsionale coniugata, stesso verso nei due occhi;
- **cyclovergence:** componente torsionale disconiugata, versi opposti.

Van Rijn, Van der Steen & Collewijn (1994), *Instability of ocular torsion during fixation: cyclovergence is more stable than cycloversion*, Vision Research 34, 1077–1087, DOI [10.1016/0042-6989(94)90011-6](https://doi.org/10.1016/0042-6989(94)90011-6), misurano le variazioni spontanee con bobine di induzione sclerale. Riferiscono che la cyclovergence è più stabile della cycloversion e discutono l'importanza della corrispondenza torsionale retinica.

Per le torsioni misurate \(\tau_L,\tau_R\), si possono definire le coordinate modali:
\[
\tau_{+}=\frac{\tau_L+\tau_R}{2},\qquad
\tau_{-}=\frac{\tau_L-\tau_R}{2}.
\]
Questa trasformazione separa modo coniugato e modo differenziale (a convenzioni di segno fissate). Non identifica \(\tau_+\) con torsione di Cartan né \(\tau_-\) con curvatura: sono variabili oculomotorie.

## 3. La forma della superficie è codificata nella struttura della disparità

Lappin (2014), *What is binocular disparity?*, Frontiers in Psychology 5:870, DOI [10.3389/fpsyg.2014.00870](https://doi.org/10.3389/fpsyg.2014.00870), sostiene che la stereopsi dipende dalla struttura spaziale delle disparità fra immagini, non soltanto dalla differenza fra posizioni puntuali. La struttura della disparità è correlata alla forma locale delle superfici.

Howard & Rogers (2012), *Perceiving in Depth, Vol. 2: Stereoscopic Vision*, cap. 19, DOI [10.1093/acprof:oso/9780199764150.003.0322](https://doi.org/10.1093/acprof:oso/9780199764150.003.0322), distinguono disparità puntuali, relative, gradienti e derivate spaziali superiori; i gradienti lineari possono specificare superfici inclinate e le derivate di ordine superiore la curvatura in profondità.

Lunn & Morgan (1997), *Discrimination of the spatial derivatives of horizontal binocular disparity*, JOSA A 14, 360–371, DOI [10.1364/JOSAA.14.000360](https://doi.org/10.1364/JOSAA.14.000360), misurano soglie per disparità relativa, gradiente e curvatura. Nelle condizioni studiate, la disparità relativa è discriminata più finemente della curvatura della disparità. Quindi la curvatura è informazione disponibile in certi stimoli, ma non va presentata come un canale percettivo universalmente dominante.

**Distinzione obbligatoria:** curvatura della superficie ricostruita e curvatura delle derivate della disparità non sono il tensore di curvatura di Cartan. Sono oggetti diversi, collegabili solo tramite un modello ottico-geometrico esplicito.

## 4. Cartan e difetti: corrispondenza consolidata, ma in un altro dominio

De Wit (1981), *A view of the relation between the continuum theory of lattice defects and non-euclidean geometry in the linear approximation*, International Journal of Engineering Science 19, 1475–1506, DOI [10.1016/0020-7225(81)90073-2](https://doi.org/10.1016/0020-7225(81)90073-2), associa:
- dislocazioni al tensore di torsione di Cartan;
- disclinazioni al tensore di curvatura di Riemann–Cartan;
- difetti di materia aggiuntiva al tensore di non-metricità.

Katanaev & Volovich (1992), *Theory of defects in solids and three-dimensional gravity*, Annals of Physics 216, 1–28, DOI [10.1016/0003-4916(92)90040-7](https://doi.org/10.1016/0003-4916(92)90040-7), formulano distribuzioni continue di dislocazioni e disclinazioni in geometria di Riemann–Cartan.

Per un circuito piccolo, la lettura geometrica è:
- parte traslazionale della chiusura (Burgers) ↔ torsione;
- parte rotazionale della chiusura (Frank) ↔ curvatura.

Questa corrispondenza riguarda difetti in mezzi continui/cristalli. Non esiste, nei lavori sopra verificati, una dimostrazione che i due occhi biologici siano portatori separati di torsione e curvatura di Cartan.

## 5. Formalizzazione corretta del ponte — ipotesi, non risultato acquisito

La variabile cinematica per ciascun occhio va rappresentata da una rotazione 3D:
\[
R_L,R_R\in SO(3),\qquad (R_L,R_R)\in SO(3)\times SO(3).
\]
In un intorno locale si possono usare vettori di rotazione (tre parametri per occhio) o quaternioni unitari con un vincolo di norma; non si devono contare quattro componenti quaternioniche come quattro gradi indipendenti.

La decomposizione coniugata/differenziale delle velocità angolari è:
\[
\boldsymbol\omega_+=\frac{\boldsymbol\omega_L+\boldsymbol\omega_R}{2},\qquad
\boldsymbol\omega_-=\frac{\boldsymbol\omega_L-\boldsymbol\omega_R}{2}.
\]
Questa è una decomposizione modale cinematica. Non è ancora una decomposizione in torsione e curvatura di Cartan.

Per introdurre Cartan occorre definire su uno spazio base della scena (o su un bundle di frame chiaramente specificato) un coframe \(e^a\) e una connessione \(\omega^a{}_b\), poi calcolare
\[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
Solo dopo aver specificato il trasporto lungo circuiti e la relazione fra osservazioni e frame si può chiedere se i residui traslazionali/rotazionali siano stimabili dai dati binoculari.

Non assegnare \(T\) all'occhio sinistro e \(R\) al destro: la letteratura sostiene una configurazione binoculare accoppiata e modi coniugati/differenziali, non una divisione anatomica sinistra/destra fra torsione e curvatura.

## 6. Stato dell'implementazione nel repository

Le implementazioni già presenti in `main` coprono un livello diverso:
- `src/q6_d6_binocular.py`: osservazione per occhio con angoli \((h_L,v_L,h_R,v_R)\), mappa a 8 zone per occhio, stato \(q=8z_L+z_R\) e settore \(1+7_L+7_R+49_{LR}\); triangolazione pinhole e disparità.
- `docs/Q6_D6_BINOCULAR_SHEAF_INTEGRATION.md`: stalk tangenti \(\mathbb R^2\), trasporto di Levi-Civita su \(S^2\), sheaf di disparità.
- Audit GazeBaseVR #1432 e #1436: codifica Q6 da deviazioni orizzontali/verticali e benchmark predittivi. Il modello osservativo usato in questi audit non contiene una variabile esplicita di torsione oculare \(\tau_L,\tau_R\), né orientamenti 3D completi \(R_L,R_R\).

Perciò gli audit esistenti non testano ancora la cinematica \(SO(3)_L\times SO(3)_R\), cycloversion/cyclovergence o un ponte con torsione di Cartan. Non reinterpretare retroattivamente i risultati GazeBaseVR come prova di questi fenomeni.

## 7. Protocollo minimo per il prossimo audit

1. **Dati:** identificare un dataset binocularmente sincronizzato che misuri orientamento 3D o torsione di ciascun occhio (non soltanto gaze azimuth/elevation). Documentare calibrazione, frame di riferimento, convenzione di segno e sincronizzazione.
2. **Cinematica:** ricostruire \(R_L(t),R_R(t)\in SO(3)\), verificare norme/ortogonalità e calcolare \(\omega_+,\omega_-\), convergenza e torsione relativa.
3. **Vincoli:** confrontare orientamenti osservati con Donders/Listing e con la fusione di Hess; distinguere spazio generale 6D dal sottoinsieme fisiologicamente visitato.
4. **Superficie:** usare il pallone come target calibrato; confrontare disparità e sue derivate con la superficie nota, separando curvatura della disparità da curvatura intrinseca della sfera.
5. **Cartan:** solo in una seconda fase, definire frame/coframe e connessione; stimare trasporto su circuiti e residui rotazionali/traslazionali. Confrontare con geometria euclidea e Levi-Civita come controlli.
6. **Q6:** confrontare (a) D6 attuale a quattro angoli e (b) una nuova codifica della cinematica rotazionale binoculare. Preservare la partizione combinatoria \(64=1+7_L+7_R+49_{LR}\), ma non attribuire in anticipo i 49 stati a difetti misti. Valutare copertura, sensibilità alle soglie, informazione persa e generalizzazione per soggetto.

## 8. Verdetto epistemico

| Affermazione | Stato |
|---|---|
| Un orientamento oculare generale ha 3 DOF; configurazione binoculare generale 6D | `SUPPORTED_BY_LITERATURE` (Hess 2018) |
| Esistono cycloversion e cyclovergence misurabili | `SUPPORTED_BY_LITERATURE` (Van Rijn et al. 1992, 1994) |
| La torsione oculare contribuisce alla fusione fuori dal piano orizzontale | `SUPPORTED_BY_LITERATURE` (Hess 2018) |
| La struttura spaziale della disparità informa sulla forma di superficie | `SUPPORTED_BY_LITERATURE` (Lappin 2014; Howard & Rogers 2012) |
| Le derivate di ordine superiore della disparità sono un indice percettivo sempre dominante | `NOT_SUPPORTED`; Lunn & Morgan mostrano soglie meno favorevoli per curvatura |
| Dislocazione ↔ torsione di Cartan; disclinazione ↔ curvatura | `SUPPORTED_BY_LITERATURE` nel contesto della teoria dei difetti |
| Un occhio biologico codifica torsione di Cartan e l'altro curvatura di Cartan | `OPEN`; nessuna evidenza trovata |
| Le misure binoculari consentono di stimare olonomia di Cartan della scena | `OPEN`; richiede connessione, frame e protocollo di trasporto espliciti |
| Q6 è una codifica utile della configurazione rotazionale 6D | `OPEN`; da testare contro codifiche continue e baseline |

**Conclusione:** la letteratura giustifica il passaggio a una cinematica binoculare 6D e fornisce modi torsionali comuni/differenziali. Fornisce inoltre informazione stereoscopica sulla forma delle superfici e una teoria separata che associa torsione/curvatura ai difetti traslazionali/rotazionali. Il ponte fra questi tre domini è una nuova ipotesi matematica e sperimentale, non un risultato già pubblicato.
