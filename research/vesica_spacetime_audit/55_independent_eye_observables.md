# 55 — Osservabili oculari indipendenti dalla codifica Q6

**Stato:** FORMAL_DEFINITION; verifica sui dati reali ancora OPEN.  
**Scopo:** costruire un contrasto sinistra/destra da misure geometriche continue, calcolato prima della quantizzazione Q6 e senza usare l'etichetta di settore.

## Definizione

Siano \(r_L,r_R\in S^2\) le direzioni unitarie di sguardo dei due occhi e \(r_L^0,r_R^0\in S^2\) i rispettivi raggi di calibrazione (fissazione individuale). Definiamo le escursioni geodetiche quadratiche:

\[
g_L=d_{S^2}(r_L,r_L^0)^2,\qquad
g_R=d_{S^2}(r_R,r_R^0)^2,
\]

dove

\[
d_{S^2}(a,b)=\operatorname{atan2}(\|a\times b\|,a\cdot b).
\]

Il contrasto d'interfaccia è

\[
\Delta_{\rm eye}=g_L-g_R.
\]

È un osservabile scalare per occhio, espresso in rad², calcolato sulle direzioni continue e sui riferimenti di calibrazione, non sui codici di zona o sullo stato Q6. La definizione usa soltanto geometria sferica e resta invariata sotto una rotazione comune del sistema di coordinate.

## Regola candidata di selezione

\[
\Delta_{\rm eye}>\varepsilon\Rightarrow Q_L,\qquad
\Delta_{\rm eye}<-\varepsilon\Rightarrow Q_R,\qquad
|\Delta_{\rm eye}|\leq\varepsilon\Rightarrow\text{nessuna selezione}.
\]

La soglia \(\varepsilon\geq0\) è una tolleranza numerica/di misura da pre-registrare, non una costante universale. La regola è antisimmetrica rispetto allo scambio degli occhi: \(\Delta_{\rm eye}(R,L)=-\Delta_{\rm eye}(L,R)\). Non introduce quindi un bias sinistra/destra arbitrario.

## Perché questa è una scelta minima e non una conclusione fisiologica

- \(g_L,g_R\) sono calcolati prima della mappa zone→T→Q6.
- Il modulo geodetico è indipendente dalla scelta di coordinate locali.
- Il contrasto confronta escursioni oculari rispetto a riferimenti individuali, non attribuisce a un occhio una proprietà intrinseca.
- La quantità non misura torsione oculare: le direzioni di sguardo su \(S^2\) non contengono il rollio attorno al raggio visivo.
- Non è curvatura di Cartan, olonomia, né un osservabile neurale.
- La selezione di un canale logico è un'ipotesi da testare, non una conseguenza matematica della definizione.

## Collegamento con i dati già presenti

Il pipeline D6 conserva le quattro coordinate continue \((h_L,v_L,h_R,v_R)\) prima della codifica \(z_L,z_R\) e \(q=8z_L+z_R\). Per applicare questa definizione servono i raggi di riferimento individuali e le direzioni ricostruite dalle coordinate continue. Se i dati contengono soltanto deviazioni angolari senza una calibrazione assoluta affidabile, il riferimento va stimato esclusivamente sul training/calibration split e poi congelato per validation/test.

## Test obbligatori sul corpus

1. Calcolare \(g_L,g_R,\Delta_{\rm eye}\) senza leggere q6_index o sector.
2. Verificare antisimmetria sotto eye-swap e invarianza sotto rotazioni comuni.
3. Misurare, su split per partecipante, se il segno di \(\Delta_{\rm eye}\) predice \(7_L\) contro \(7_R\); i casi 1 e 49 vanno riportati separatamente.
4. Confrontare con baseline che usano soltanto \(|h|,|v|\), disparità e ampiezza cyclopean; calibrare \(\varepsilon\) sul validation set soltanto.
5. Permutare lo scambio degli occhi e le etichette per controllare che il risultato non derivi dalla convenzione di codifica.
6. Riportare copertura (frazione di campioni con selezione non nulla), accuracy, balanced accuracy, AUROC ove definibile e intervalli appaiati per partecipante.

## Epistemic status

- EXACT_GEOMETRIC_DEFINITION: distanza geodetica e proprietà di simmetria.
- NUMERIC_UNIT_TESTS: test sintetici di correttezza, non dati fisiologici.
- OPEN: capacità predittiva e validità della regola di selezione su GazeBaseVR.
- OPEN: qualsiasi interpretazione in termini di torsione, Cartan o meccanismo fisiologico.

Il risultato non modifica la partizione \(64=1+7_L+7_R+49\) e non assume che l'osservabile riempia o generi Q6.
