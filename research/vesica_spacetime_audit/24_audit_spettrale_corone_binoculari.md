# Audit spettrale su corone concentriche e proiezione binoculare

## Obiettivo

Separare la distanza radiale dalla direzione e verificare come una famiglia controllata di gusci sferici centrati sulla fissazione venga proiettata sui due occhi. L'audit estende il test di inversione retinica: usa proiezione pinhole calibrata, armoniche angolari e coefficienti di Fourier-Bessel.

## Geometria

- Occhio sinistro \(E_L=(-0.5,0,0)\), destro \(E_R=(0.5,0,0)\).
- Fissazione \(F=(0,0,4)\), asse ottico individuale diretto da ciascun occhio a \(F\).
- Gusci \(P=F+\rho_k u_j\), con \(\rho_k=0.1k\), \(k=1,\ldots,13\).
- Per ogni guscio si riutilizza lo stesso insieme di 2.048 direzioni, uniforme in angolo solido su un cappuccio sferico di 25 gradi attorno all'asse di fissazione. Il campionamento è quindi appaiato fra raggi.
- Proiezione pinhole sui piani immagine locali e inversione retinica ideale \((x,y)\mapsto(-x,-y)\).

La restrizione al cappuccio frontale evita punti dietro i centri di proiezione. Non rappresenta l'intera sfera visibile né la fisiologia dell'occhio.

## Analisi spettrale

Per ogni occhio si calcolano:
1. coefficienti angolari \(c_m\) in quattro fasce radiali retiniche;
2. spettro incrociato \(S_{LR}=c_L\overline{c_R}\);
3. coefficienti Fourier-Bessel
   \[
   b_m(k)=\frac1N\sum_j J_m(k r_j)e^{-im\theta_j},
   \]
   su \(k=0,\ldots,60\), con passo unitario;
4. energia incrociata non-DC \(\sum_{k,m=1}^{8}|b_{L,m}(k)\overline{b_{R,m}(k)}|^2\).

Il controllo di inversione verifica \(c_m\mapsto(-1)^m c_m\).

## Risultati numerici

- 13 gusci, 2.048 direzioni per guscio, 8 ordini angolari non-DC e 61 frequenze radiali.
- Errore massimo nel controllo di parità retinica: \(1.14\times10^{-16}\).
- Energia spettrale media del gruppo Fibonacci: \(0.00956935\).
- Energia media del gruppo non-Fibonacci: \(0.01212952\).
- Rapporto delle medie F/N: \(0.78893\).

Queste medie **non dimostrano una preferenza spettrale Fibonacci**. I gruppi hanno distribuzioni radiali diverse: il raggio medio F è 0,5333, quello non-F è 0,8429. Il confronto grezzo è confuso dalla posizione radiale; non va interpretato come effetto Zeckendorf. Il JSON conserva le misure guscio per guscio e le fasi.

## Interpretazione

Il test stabilisce numericamente che la pipeline geometrica produce coefficienti spettrali e rispetta la parità dell'inversione ideale. La decomposizione Fourier-Bessel mantiene distinta la coordinata radiale dall'ordine angolare. Non stabilisce che i numeri Fibonacci siano selezionati dalla visione.

Un risultato importante del protocollo è metodologico: classificare i gusci in F/N prima di controllare la distribuzione dei raggi può creare un falso effetto di gruppo. Il successivo confronto dovrà usare raggi appaiati o una regressione preregistrata con controllo esplicito della dipendenza radiale, più semi e intervalli d'incertezza.

## Stato epistemico

| Affermazione | Stato |
|---|---|
| Proiezione pinhole della scena sintetica | **NUMERIC** |
| Parità \((-1)^m\) sotto inversione di 180 gradi | **EXACT** identità; **NUMERIC** controllo |
| Coefficienti Fourier-Bessel dei gusci | **NUMERIC** |
| Differenza grezza delle medie F/N | **NUMERIC**, confusa dal raggio |
| Preferenza Fibonacci intrinseca | **OPEN** |
| Modello fisiologico e dati binoculari reali | **OPEN** |
| Mappa canonica spettrale verso Q6 | **OPEN** |

## Riproduzione

Richiede Python, NumPy e SciPy:

\`python3 scripts/audit_q6_radial_shell_spectrum.py\`

Genera \`audits/Q6_RADIAL_SHELL_SPECTRAL_AUDIT.json\`.
