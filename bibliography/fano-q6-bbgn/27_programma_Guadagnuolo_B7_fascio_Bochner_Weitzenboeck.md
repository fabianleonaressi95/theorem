# Dossier 27 — Programma di lavoro per Francesco Maria Guadagnuolo
## B7, fascio, Example 5.3, Bochner–Weitzenböck e Cartan discreto

**Scopo.** Fascicolo autonomo per ricostruire il materiale B7 già elaborato, separare fedelmente l'Example 5.3 dalle estensioni successive e indicare con precisione dove il repository documenta teoremi, audit e risultati ancora aperti.

Repository: [fabianleonaressi95/theorem](https://github.com/fabianleonaressi95/theorem)  
PR di lavoro: [#1983 — aperta, non mergiata](https://github.com/fabianleonaressi95/theorem/pull/1983)  
Dossier B7/Q6: [cartella fano-q6-bbgn](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn)  
Teoremi del repository: [theorems/](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/theorems)

---

## A. Oggetto di partenza: bipiramide eptagonale B7

B7 è la bipiramide eptagonale con 9 vertici, 21 spigoli e 14 facce triangolari. La ricostruzione affine del carrier e i dati combinatori devono restare distinti dalla scelta di pesi, dalla connessione e dal coframe. Il punto di partenza documentale è l'Example 5.3 attribuito a Guadagnuolo nel contesto Bochner–Weitzenböck: il compito prioritario è riprodurne le definizioni e le convenzioni originali senza sostituirle con quelle introdotte successivamente nel programma BBGN.

## B. Ricostruzione dei dossier precedenti B7

### B1. Fascio intrinseco e pesi — dossier 7–9

Il fascio scalare su B7 è stato descritto con fibre reali e pesi positivi sui vertici/spigoli secondo la convenzione specifica dell'audit. La scelta campione
\[
q^*=(1,6,11,8,11,6,1;3,3)
\]
è simmetrica rispetto alla riflessione equatoriale e allo scambio degli apici, ma non è imposta univocamente dalla sola geometria. La selezione numerica dei pesi è stata testata su griglie finite e normalizzazioni dichiarate; non dimostra un principio universale di unicità sul cono positivo.

Per il modello scalare auditato:
\[
D_1D_0=0,\qquad (\operatorname{rank}D_0,\operatorname{rank}D_1)=(8,13),
\qquad (b_0,b_1,b_2)=(1,0,1).
\]
Queste identità dipendono dal complesso e dalle convenzioni di peso fissate. I pesi modificano spettri, tracce e curvature anche quando la coomologia resta invariata.

### B2. Bochner–Forman e positività — dossier 8–10

L'audit usa il Laplaciano di grado 1
\[
L_1=D_0D_0^T+D_1^TD_1
\]
e il residuo diagonale di dominanza
\[
F_1(e)=(L_1)_{e,e}-\sum_{e'\ne e}|(L_1)_{e,e'}|.
\]
Il segno positivo del residuo è un criterio sufficiente di dominanza diagonale nella matrice considerata; non va presentato come sinonimo automatico di ogni forma di curvatura geometrica. La ricostruzione deve riportare esattamente ipotesi, normalizzazioni e inner products dell'Example 5.3 prima di discutere il significato geometrico.

La scansione su 48.000 configurazioni e la selezione del campione q* sono evidenza numerica/finita su una griglia specifica, non una dimostrazione di unicità globale.

### B3. Simmetrie, orbite e gauge — dossier 9–12

Il gruppo combinatorio di automorfismi di B7 è stato identificato con \(D_7\times C_2\), ordine 28. Per il vettore q* lo stabilizzatore riportato ha ordine 4 e l'orbita cardinalità 7. Le identità di equivarianza delle matrici di cobordo sotto le permutazioni orientate sono certificate esattamente nel modello discreto considerato. Questo risultato certifica la covarianza combinatoria, non una simmetria continua aggiuntiva.

### B4. Estensione BGTD: fascio vettoriale e connessione SO(2) — dossier 10–14

Dopo il modello scalare è stata introdotta una fibra associata \(\mathbb R^2\), con gruppi di gauge SO(2) e connessioni discrete. Le dimensioni dei cochain groups sono
\[
\dim C^0=18,\quad \dim C^1=42,\quad \dim C^2=28.
\]
Sono stati confrontati il trasporto piatto e una connessione Levi-Civita discreta \(\alpha^{LC}\), oltre a deformazioni di gauge equatoriali e anti-apicali. Nel regime curvo il prodotto covariante \(D_1^\alpha D_0^\alpha\) è in generale non nullo: è il difetto di curvatura del differenziale covariante, non una violazione dell'identità di incidenza del complesso cellulare ordinario.

La trasformazione equatoriale con
\[
t=1/5,\qquad \cos\delta=12/13,\qquad \sin\delta=5/13
\]
è stata formulata come gauge razionale esatta nel modello dichiarato. Le quantità spettrali e di curvatura associate alla connessione LC sono state in parte valutate numericamente; non confondere questi numeri con identità simboliche.

### B5. Coframe e torsione di Cartan — dossier 13, 14 e 18

Con un coframe discreto \(\theta\), la torsione Cartan è definita da
\[
T^\alpha=d^\alpha\theta.
\]
Il modello distingue:
- connessione pura di hinge \(\eta\), per la quale l'audit riporta \(T^\eta=0\);
- connessione LC, per la quale la norma di torsione riportata è circa 0.670591;
- deformazione anti-apicale, per la quale la norma riportata è circa 1.475336.

**Punto concettuale decisivo:** \(T^\eta=0\) non implica \(D_1^\eta D_0^\eta=0\). Nel modello auditato la torsione Cartan può annullarsi mentre resta un difetto covariante non nullo. Torsione e curvatura sono invarianti distinti.

### B6. Indice, rango e gap — dossier 19 e 21

L'operatore di tipo Dirac costruito da blocchi di dimensione totale 88 è stato analizzato tramite una matrice rettangolare \(A_{\alpha,\kappa}\) di dimensione 46×42. L'indice dimensionale è
\[
\dim C^0+\dim C^2-\dim C^1=46-42=4.
\]
La conclusione \(\dim\ker A-\dim\ker A^T=4\) è l'identità di indice per ogni matrice rettangolare; l'affermazione più forte che il kernel abbia esattamente dimensione 4 richiede rango 42. Il rango esatto è stato certificato nel regime piatto razionale; negli altri regimi i risultati riportati sono audit numerici con valori singolari minimi campionati. La positività uniforme del gap su un intervallo continuo di parametri rimane **OPEN** finché non è fornita una certificazione continua.

### B7. Nilpotenza e deformazione torsionale — dossier 20

Con
\[
D_1^{\alpha,\kappa}=M_{\alpha,\kappa}D_1^\alpha,
\qquad
R^\alpha=D_1^\alpha D_0^\alpha,
\]
si ha l'identità algebrica
\[
D_1^{\alpha,\kappa}D_0^\alpha=M_{\alpha,\kappa}R^\alpha.
\]
Se \(M_{\alpha,\kappa}\) è invertibile, il difetto non può essere annullato da questa sola moltiplicazione a sinistra. La matrice blocco locale ha determinante
\[
\det M_t=(1+\kappa T_x)^2+\kappa^2T_y^2.
\]
Una deformazione invertibile dell'operatore non trasforma una connessione curva in un complesso. Per il caso piatto il cobordo ordinario resta nilpotente.

### B8. Stabilità e confronto con Q6 — dossier 21 e 25

Il dossier di stabilità distingue indice, rango e gap; la compattezza del parametro e la continuità danno un gap uniforme solo dopo aver dimostrato il rango pieno su tutto l'insieme compatto. Il dossier comparativo 25 mette a confronto i difetti B7 e Q6, ma non autorizza a identificarli: B7 usa un fascio SO(2) su 14 facce, Q6 un carrier cubico con coframe a valori in \(\mathbb R^6\) e strutture di scambio differenti.

---

## C. Orientamento nei teoremi del repository

I teoremi attualmente individuati in `theorems/` sono prevalentemente riferiti al carrier Q6 e forniscono il quadro comparativo, non sostituiscono la ricostruzione dell'Example 5.3.

| Riferimento | Ruolo nel confronto B7 |
|---|---|
| [T114 — cobordo cubico covariante](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md) | Esempio rigoroso di covarianza di gauge e di ostruzione di curvatura per un differenziale cubico; non è il fascio SO(2) B7. |
| [T190 — Cartan (R,T) su Q6](../../theorems/T190-q6-discrete-cartan-rt.md) | Confronto discreto tra curvatura e torsione su Q6; costruzione SO(3), numericamente verificata. |
| [T197 — Hodge cubico](../../theorems/T197-q6-cubical-complex-hodge.md) | Fissa la distinzione tra cubo completo e 2-scheletro. |
| [T198 — Hodge bulk-boundary](../../theorems/T198-q6-bulk-boundary-hodge.md) | Riferimento per confrontare coomologia assoluta e relativa. |
| [T199 — simmetrie Q6](../../theorems/T199-q6-symmetry-representation.md) | Controllo delle simmetrie effettive del carrier Q6. |
| [T200 — positività spettrale](../../theorems/T200-q6-positivity-spectral.md) | Modello di audit di positività e gap con distinzione esatto/numerico. |
| [T201 — kernel e settore misto](../../theorems/T201-q6-kernel-mixed-identification.md) | Esempio di correzione di una falsa identificazione basata sulla sola dimensione. |
| [T202 — cup product](../../theorems/T202-q6-cup-product.md) | Limiti dell'algebra coomologica sul 2-scheletro. |

**Attenzione:** non risulta qui un teorema Q6 che provi l'Example 5.3 di B7. I dossier B7 sono audit specifici del modello. Il lavoro richiesto è precisamente trasformare le parti corrette e verificabili dell'Example 5.3 in enunciati con ipotesi e prove esplicite.

## D. Richieste scientifiche a Guadagnuolo

1. **Audit fonte per fonte di Example 5.3.** Elencare definizioni originali, orientazioni, pesi, mappe di restrizione/cobordo, prodotti scalari, Laplaciani e ipotesi di positività. Segnalare ogni differenza tra la fonte e la ricostruzione computazionale.
2. **Teorema Bochner–Weitzenböck esatto.** Scrivere l'identità nella convenzione originale, dimostrare i termini di curvatura e precisare quale ipotesi produce positività o positività stretta.
3. **Separare tre livelli:** (i) fascio scalare dell'esempio originale; (ii) estensione vettoriale SO(2)/BGTD; (iii) coframe e torsione Cartan. Nessun risultato del livello (ii) o (iii) va attribuito retroattivamente all'Example 5.3.
4. **Rango e gap.** Stabilire quali ranghi si dimostrano esattamente e quali sono solo campionati. Per il gap, fornire una stima analitica o una certificazione intervallare su tutto il dominio dei parametri.
5. **Confronto B7–Q6.** Proporre una mappa di complessi/fasci che preservi le strutture dichiarate, oppure dimostrare un'ostruzione. Non basta un confronto tra matrici con dimensioni simili.

## E. Status epistemico

- **PROVED / EXACT_CERTIFICATE:** identità combinatorie e gauge esatte quando derivano direttamente dalle matrici e dalle convenzioni dichiarate.
- **NUMERIC:** spettri, gap e norme calcolati in floating point, salvo certificazione razionale o intervallare.
- **CONDITIONAL:** conseguenze che richiedono positività, invertibilità o rango pieno.
- **OPEN:** unicità intrinseca dei pesi; gap uniforme continuo non certificato; equivalenza geometrica B7–Q6; limite continuo.

## F. Materiale precedente incluso

Le sezioni B1–B8 ricostruiscono il contenuto sostanziale dei dossier B7 precedenti 7–14 e 18–21, più il confronto 25, con le formule e le cautele necessarie a renderlo leggibile senza accesso alla cronologia della chat. Per la riproduzione integrale dei dati, usare gli script `scripts/audits/b7_*.py`, i JSON corrispondenti in `audits/` e i dossier storici nella [cartella del progetto](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn). Il presente testo è una sintesi tecnica autonoma, non una trascrizione letterale dei file storici.



## Appendici documentali integrali e riferimenti di verifica

Le fonti precedenti non sono sostituite da riassunti: le trascrizioni integrali sono raccolte nei tre archivi seguenti, con percorso originale, URL GitHub e SHA del blob per ogni singolo file.

- [Dossier numerati 01–25, copia integrale](29_materiali_integrali_dossier_01_25.md). Per il filone B7: dossier 01, 05, 07–14, 18–21 e 25; consultare anche 14 per il ponte B7→BGTD→Cartan→Q6.
- [Script pertinenti di scripts/audits, copia integrale](30_materiali_integrali_scripts_audits.md): 91 sorgenti tra Python, GAP e shell. Partire da b7_intrinsic_sheaf_exact_verify.py, b7_orbits_and_selection_principle.py, b7_uniqueness_isometry_gauge_audit.py, b7_cartan_coframe_and_exact_gauge.py, b7_covariant_cartan_sheaf_connection.py, b7_dirac_index_*, b7_nilpotency_defect_theorem_audit.py, b7_to_q6_cartan_torsion_bridge.py, q6_b7_* e heptagonal_bipyramid_hodge_audit.py.
- [Certificati JSON di audits, copia integrale](31_materiali_integrali_audits_json.md): 46 file JSON, ciascuno con link e SHA alla sorgente.

### Orientamento nel repository dei teoremi
- [T114 — Q6 gauge-covariant cubical Dirac–Kähler](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md)
- [T190 — Q6 discrete Cartan](../../theorems/T190-q6-discrete-cartan-rt.md)
- [T197 — Q6 cubical complex and Hodge](../../theorems/T197-q6-cubical-complex-hodge.md)
- [T198 — bulk–boundary Hodge](../../theorems/T198-q6-bulk-boundary-hodge.md)
- [T199 — symmetry representation](../../theorems/T199-q6-symmetry-representation.md)
- [T200 — positivity and spectral gap](../../theorems/T200-q6-positivity-spectral.md)
- [T201 — kernel/mixed-sector identification](../../theorems/T201-q6-kernel-mixed-identification.md)
- [T202 — cup product](../../theorems/T202-q6-cup-product.md)

Distinguere sempre il complesso cellulare piatto dal complesso covariante curvo: un difetto di nilpotenza covariante è un difetto di curvatura/trasporto, non un errore nella relazione d²=0 dell'incidenza ordinaria.
