# Trasporto binoculare delle orientazioni: Jacobiani retinici e confronto proiettivo

## 1. Scopo e separazione dal modello Citti–Sarti

Questo dossier completa il passaggio geometrico lasciato aperto nel dossier sul gate di Panum. Non modifica le equazioni monoculari di Citti–Sarti (2022): costruisce una mappa differenziale dalla geometria della scena alle due carte angolari retiniche. Il risultato è geometrico e locale; non è una legge fisiologica né una dinamica corticale binoculare già validata.

## 2. Due sfere di direzioni

Per ciascun occhio (e\in\{L,R\}), con centro (C_e\in\mathbb R^3), un punto di scena (X\ne C_e) determina
\[
r_e=\|X-C_e\|,\qquad d_e(X)=\frac{X-C_e}{r_e}\in S^2.
\]
Le due sfere (S^2_L,S^2_R) sono spazi di direzioni con centri differenti. Non sono da identificare tra loro: la stessa tangente della scena produce in generale due direzioni tangenti differenti.

La derivata della normalizzazione è
\[
D d_e(X)[v]=\frac1{r_e}(I-d_ed_e^T)v.
\]
Il fattore (I-d_ed_e^T) elimina la componente radiale e proietta sul piano tangente (T_{d_e}S^2).

## 3. Carte angolari e Jacobiano

Usiamo localmente la carta azimut-elevazione
\[
\chi(d)=(\alpha,\beta)=
\left(\operatorname{atan2}(d_y,d_x),\arcsin(d_z)\right).
\]
Posto (h=\sqrt{d_x^2+d_y^2}\), il differenziale è
\[
D\chi(d)=
\begin{pmatrix}
-d_y/h^2 & d_x/h^2 & 0\\
-d_xd_z/h & -d_yd_z/h & h
\end{pmatrix}.
\]
La carta è singolare ai poli verticali (h=0); occorre allora cambiare carta, non regolarizzare artificialmente la singolarità.

Sia (B_X\in\mathbb R^{3\times2}) una base del piano tangente scelto nella scena. Il Jacobiano oculare è
\[
J_e(X)=D\chi(d_e(X))\,\frac{I-d_ed_e^T}{r_e}\,B_X
\in\mathbb R^{2\times2}.
\]
Per una coordinata tangente \(\eta\in\mathbb R^2\), la sua immagine retinica differenziale è
\[
\eta_e=J_e(X)\eta.
\]
L'angolo retinico è \(\theta_e=\operatorname{atan2}((\eta_e)_2,(\eta_e)_1)\). Per un bordo non orientato si considera modulo \(\pi\), cioè una retta in \(\mathbb{RP}^1\); per un vettore orientato si considera modulo \(2\pi\), cioè un elemento di \(S^1\).

## 4. Perché non sottrarre direttamente gli angoli retinici

\(\theta_L\) e \(\theta_R\) sono espressi in due carte locali diverse. Il loro scarto numerico può essere utile come descrittore dopo aver fissato le carte e la metrica angolare, ma non è di per sé un'invariante geometrica.

Per confrontare orientazioni osservate indipendentemente, si riportano entrambe al riferimento comune della scena:
\[
\eta^{\mathrm{scene}}_e=J_e(X)^{-1}\eta_e,
\]
quando (J_e) è invertibile e ben condizionato. Si confrontano poi le rette ottenute in \(\mathbb{RP}^1\), oppure i vettori in \(S^1\). Se \(\det J_e=0\), o è numericamente prossimo a zero, il trasporto locale non è invertibile e l'orientazione non può essere ricostruita in modo stabile con questa carta e questo piano tangente.

Per il medesimo contorno geometrico, \(J_e^{-1}(J_e\eta)=\eta\): i due pullback coincidono per costruzione. Per contorni misurati separatamente, invece, la differenza dopo pullback è un autentico disaccordo nel riferimento scelto della scena.

## 5. Gate binoculare con orientazione: proposta successiva, non ancora calibrata

Il gate posizionale già introdotto può essere esteso formalmente:
\[
W(P)=\exp\left[
-\frac12\delta(P)^T\Sigma_\delta^{-1}\delta(P)
-\frac12\frac{\Delta\theta_{\mathrm{scene}}(P)^2}{\sigma_\theta^2}
\right].
\]
Qui \(\Delta\theta_{\mathrm{scene}}\) deve essere calcolato dopo il pullback nei riferimenti comuni; per bordi non orientati è una distanza angolare modulo \(\pi\). \(\Sigma_\delta\) e \(\sigma_\theta\) richiedono calibrazione sperimentale. Questa formula è una proposta di gate, non un risultato di Citti–Sarti e non una misura fisiologica già determinata.

## 6. Gate congiunto posizionale e orientazionale

Una volta riportate le due orientazioni nel piano tangente comune, definiamo
\\[
\\Delta\\theta_{\\mathrm{scene}}=
d_{\\mathbb{RP}^1}([\\eta_L^{\\mathrm{scene}}],[\\eta_R^{\\mathrm{scene}}])
\\]
per contorni non orientati, dove la distanza è la minima differenza angolare modulo \\(\\pi\\). Per vettori orientati si usa invece la distanza su \\(S^1\\), modulo \\(2\\pi\\).

Una proposta di gate congiunto è
\\[
W=\\exp\\left[-\\frac12\\delta^T\\Sigma_\\delta^{-1}\\delta
-\\frac12\\left(\\frac{\\Delta\\theta_{\\mathrm{scene}}}{\\sigma_\\theta}\\right)^2\\right].
\\]
Lo script implementa questo calcolo in \`binocular_compatibility_gate\`: prima esegue il pullback con i due Jacobiani, poi valuta la disparità Mahalanobis e la discrepanza angolare comune. \\(\\Sigma_\\delta\\) deve essere simmetrica definita positiva e \\(\\sigma_\\theta>0\\). I parametri non sono calibrati; il gate è una proposta computazionale, non un dato sperimentale né una formula degli autori Citti–Sarti.

## 7. Relazione con epipolarità, Vieth–Müller, Panum e Pascal

- **Epipolarità:** il punto corrispondente deve rispettare la geometria delle due proiezioni; il Jacobiano qui calcolato trasporta tangenti locali, ma non sostituisce la stima della corrispondenza epipolare.
- **Vieth–Müller:** il luogo geometrico ideale di disparità nulla nel modello simmetrico fornisce un riferimento per la disparità posizionale, non impone uguaglianza degli angoli retinici.
- **Panum:** una tolleranza di fusione può motivare un gate sulla disparità, ma la larghezza e l'anisotropia del gate vanno misurate.
- **Pascal:** la collinearità delle tre intersezioni dei lati opposti di un esagono inscritto è un vincolo d'incidenza proiettivo sui punti. Il trasporto differenziale locale non sostituisce né dimostra il teorema di Pascal. Distorsioni ottiche e PSF vanno trattate separatamente.

## 8. Audit numerico e limiti

Lo script `scripts/audits/binocular_orientation_transport.py`:
1. costruisce i Jacobiani analitici per i due centri oculari;
2. li confronta con differenze finite centrate;
3. verifica il pullback nel piano comune;
4. distingue linee non orientate (modulo \(\pi\)) da vettori orientati (modulo \(2\pi\));
5. mostra un caso sintetico in cui gli angoli nelle carte retiniche differiscono.

I test verificano il differenziale, l'invarianza di scala/sign per le rette, il comportamento del lift orientato e il rifiuto della carta ai poli. Sono test geometrici sintetici, non dati umani.

## 9. Stato epistemico

- **PROVED (calcolo differenziale):** formula di (Dd_e), differenziale della carta azimut-elevazione e composizione per (J_e).
- **PROVED (locale, condizionale):** il pullback ricostruisce la coordinata tangente comune quando (J_e) è invertibile.
- **NUMERIC:** audit sintetico con confronto a differenze finite e test automatici; i valori dipendono dalla configurazione scelta.
- **PROPOSAL:** gate congiunto di disparità e orientazione.
- **OPEN:** scelta/calibrazione della carta retinica fisiologica, corrispondenza epipolare robusta, trattamento delle singolarità con atlas di carte, stima dei parametri di Panum, integrazione con i kernel corticali originali e validazione psicofisica.

## 10. Riproducibilità

Eseguire:
```bash
python scripts/audits/binocular_orientation_transport.py
python -m unittest tests.test_binocular_orientation_transport -v
```
