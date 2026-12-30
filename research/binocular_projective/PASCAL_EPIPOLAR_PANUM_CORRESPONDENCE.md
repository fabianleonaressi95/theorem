# Pascal, epipolarità e Panum: audit delle corrispondenze binoculari

## 1. Domanda e distinzione logica

Il teorema di Pascal è un teorema d'incidenza: per sei punti su una conica non degenere, le tre intersezioni delle coppie di lati opposti dell'esagono sono allineate. Non è, da solo, un algoritmo di matching tra i due occhi e non determina una tolleranza di fusione.

Questo dossier costruisce una verifica a tre livelli:
1. **Pascal:** incidenza dei sei punti in ciascuna immagine;
2. **epipolarità:** vincolo sulle coppie di punti omologhi;
3. **Panum:** gate di compatibilità da applicare dopo aver proposto/validato una corrispondenza.

## 2. Scena e proiezioni

La scena sintetica è una conica piana:
\[
X(t)=(a\cos t,b\sin t,z_0)\in\mathbb R^3.
\]
I centri oculari sono
\[
C_L=(-c,0,0),\qquad C_R=(c,0,0),
\]
con camere pinhole parallele e coordinate immagine normalizzate
\[
x_e=\left(\frac{X_1-C_{e,1}}{X_3-C_{e,3}},
\frac{X_2-C_{e,2}}{X_3-C_{e,3}},1\right)^T.
\]
La proiezione centrale manda una conica non passante per il centro di proiezione in una conica immagine. Pertanto i sei punti proiettati sono ancora su una conica in ciascun occhio.

Per la carta angolare coerente con l'asse ottico +z usiamo
\\[
\\chi(d)=(\\alpha,\\beta)=
(\\operatorname{atan2}(d_x,d_z),\\arcsin(d_y)),
\\quad h=\\sqrt{d_x^2+d_z^2}.
\\]
Il differenziale sulla sfera è rappresentato da
\\[
D\\chi(d)=
\\begin{pmatrix}
d_z/h^2 & 0 & -d_x/h^2\\\\
-d_y d_x/h & h & -d_y d_z/h
\\end{pmatrix}.
\\]
Per una base tangente comune \(B_X\), il Jacobiano di trasporto è
\\[
J_e(X)=D\\chi(d_e)\\frac{I-d_ed_e^T}{r_e}B_X.
\\]
La carta è singolare quando \(h=0\), cioè ai poli laterali rispetto all'asse ottico scelto; in quel caso occorre un'altra carta.

## 3. Pascal in ciascuna immagine

Indichiamo i sei vertici ciclici con \(p_0,\ldots,p_5\). In coordinate omogenee, la retta per \(p_i,p_j\) è \(p_i\times p_j\), e l'intersezione di due rette è il loro prodotto vettoriale.

Le tre intersezioni di Pascal sono
\[
q_1=(p_0p_1)\cap(p_3p_4),\quad
q_2=(p_1p_2)\cap(p_4p_5),\quad
q_3=(p_2p_3)\cap(p_5p_0).
\]
La condizione d'incidenza è
\[
\det(q_1,q_2,q_3)=0.
\]
L'audit usa un residuo normalizzato del determinante. Verifica la condizione separatamente per l'immagine sinistra e quella destra.

La proprietà è proiettivamente invariante: per ogni trasformazione immagine invertibile \(H\), i punti \(p_i\mapsto Hp_i\), le rette e le intersezioni sono trasformate in modo compatibile, e la collinearità permane. Le due immagini possono subire projectività indipendenti.

## 4. Epipolarità: il vincolo sulle coppie

Per le due camere parallele normalizzate, con baseline \(t=C_R-C_L\), la matrice fondamentale è
\[
F=[t]_\times,
\qquad x_R^T F x_L=0.
\]
Questa equazione dice che, dato un punto nell'immagine sinistra, il suo omologo nell'immagine destra deve giacere sulla retta epipolare. Non seleziona in generale un unico punto su quella retta.

Sotto trasformazioni proiettive indipendenti delle immagini \(H_L,H_R\), la matrice fondamentale si trasforma come
\[
F'=H_R^{-T}FH_L^{-1}.
\]
L'audit verifica anche questa covarianza.

**Limite:** il vincolo epipolare non basta da solo a identificare la corrispondenza. Servono ulteriori dati: texture/feature, calibrazione, geometria del piano della scena, conica riconosciuta e/o vincoli temporali.

Nel caso sintetico presente conosciamo già il piano \(z=z_0\) e la posa delle due camere parallele. Quindi la corrispondenza è determinata dall'omografia indotta dal piano:
\\[
H_{R\\leftarrow L}=
\\begin{pmatrix}
1&0&-b/z_0\\\\
0&1&0\\\\
0&0&1
\\end{pmatrix},
\\qquad b=C_{R,x}-C_{L,x}.
\\]
Questa omografia porta ogni punto immagine sinistro nel suo omologo destro. Nel caso numerico l'errore massimo assoluto sulle sei coppie è circa \\(2.8\\times10^{-17}\\). Questa identificazione è possibile grazie all'ipotesi aggiuntiva di piano noto e camere calibrate; non è una conseguenza del solo teorema di Pascal. L'epipolarità resta un controllo indipendente di consistenza.

## 5. Panum solo dopo la corrispondenza

Dopo aver selezionato una coppia candidata, si calcola la disparità angolare tra le due direzioni visive. Un gate gaussiano illustrativo è
\[
W_\Sigma(\delta)=\exp\left(-\frac12\delta^T\Sigma^{-1}\delta\right).
\]
La matrice \(\Sigma\) deve essere stimata sperimentalmente e può essere anisotropa. Il valore usato nello script è soltanto un parametro sintetico per rendere riproducibile il calcolo: non è una stima della Panum's fusional area umana.

Il gate orientazionale del dossier precedente va applicato solo dopo aver trasportato le due tangenti retiniche nel riferimento comune della scena. Pascal non sostituisce né il trasporto né la misura psicofisica.

## 6. Relazione con geometria proiettiva orientata

Il Pascal classico vive nel piano proiettivo reale \(\mathbb{RP}^2\) e riguarda incidenza e collinearità. Una struttura orientata richiede dati aggiuntivi (sollevamenti, orientazioni locali o scelta di componenti); il teorema d'incidenza non determina tali scelte. Perciò in questo audit usiamo coordinate omogenee classiche per Pascal e teniamo separato il lift orientazionale già costruito tramite Jacobiani.

## 7. Riproducibilità e risultati attesi

Eseguire:
\`\`\`bash
python scripts/audits/binocular_pascal_epipolar_panum_audit.py
python -m unittest tests.test_binocular_pascal_epipolar_panum_audit -v
\`\`\`

Per la configurazione fissata nello script (baseline 12 cm, piano conico a z=4, sei parametri angolari non equispaziati) il calcolo di riferimento dà:
- residuo Pascal sinistro circa \\(1.54\\times10^{-16}\\), destro circa \\(5.43\\times10^{-16}\\);
- residui Pascal dopo projectività indipendenti circa \\(1.12\\times10^{-16}\\) e \\(1.90\\times10^{-16}\\);
- residuo epipolare di Sampson massimo zero in aritmetica floating point per le coppie costruite dalla stessa scena, circa \\(1.25\\times10^{-34}\\) dopo le projectività;
- omografia indotta dal piano: errore massimo circa \\(2.8\\times10^{-17}\\) sulle sei coppie;
- Jacobiano della carta angolare +z confrontato con differenze finite: errore massimo circa \\(3.7\\times10^{-11}\\) nel punto campione;
- per la coppia esemplificativa, disparità angolare circa \\( (0.02995,0.000129)\\) radianti e gate gaussiano illustrativo circa \\(0.0113\\) con deviazioni standard di 0.01 rad. Questo valore basso riflette solo la covarianza scelta, non una conclusione percettiva.

L'audit sintetico riporta inoltre:
- residuo Pascal nei due occhi;
- residuo epipolare di Sampson per le sei coppie note;
- residui Pascal dopo due projectività immagine indipendenti;
- residui epipolari dopo la trasformazione covariante di \(F\);
- disparità angolare e gate di Panum illustrativo;
- scarto orientazionale dopo pullback nel piano tangente comune.

## 8. Stato epistemico

- **PROVED:** invarianza proiettiva dell'incidenza di Pascal; covarianza della relazione epipolare sotto projectività immagine; formula differenziale del trasporto orientazionale già derivata nel dossier precedente.
- **NUMERIC:** audit sintetico con sei punti etichettati su una conica e due camere pinhole; verifica anche l'omografia indotta dal piano noto.
- **CONDITIONAL:** la matrice fondamentale qui usata presuppone il modello di camere parallele calibrate adottato nello script.
- **PROPOSAL:** applicare il gate di Panum e il gate orientazionale dopo la corrispondenza geometrica.
- **OPEN:** matching robusto in immagini reali, ottica/Zernike e distorsione, calibrazione retinica, stima psicofisica di \(\Sigma\), validazione con dati binoculari e integrazione nei kernel Citti–Sarti.

