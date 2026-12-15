# Audit 28 — Zeckendorf, stereoscopia 3D e aggiornamento relazionale

**Stato:** audit sintetico riproducibile; risultati combinatori esatti e risultati geometrici numerici.  
**Script:** `scripts/audit_q6_zeckendorf_stereo_3d_temporal.py`  
**Output:** `audits/Q6_ZECKENDORF_STEREO_3D_TEMPORAL_AUDIT.json`

## 1. Codifica di Zeckendorf a sette posizioni

Si enumerano tutte le parole binarie di lunghezza 7 senza 1 consecutivi. Il conteggio è

\[
N_7=F_9=34.
\]

Con pesi crescenti ((1,2,3,5,8,13,21)), le 34 parole hanno 34 valori interi distinti. Le coppie ordinate dei due gruppi sono quindi (34^2=1156).

Per ogni coppia si costruisce il feature lift

\[
Q(a,b)=\bigl(1,a,b,\operatorname{vec}(ab^T)\bigr)\in\mathbb R^{64},
\]

con decomposizione delle posizioni (1+7+7+49=64).

**Precisazione di rango:** (ab^T) è una matrice esterna e ha rango al più uno. I 49 elementi sono 49 slot relazionali, non 49 gradi di libertà indipendenti. Anche i 64 slot non costituiscono, senza ulteriori vincoli e mappe, 64 coordinate indipendenti.

## 2. Esperimento stereoscopico

Si costruiscono sette landmark deterministici sulla superficie di una sfera di raggio 0,11 m e centro ((0,12,-0,04,2,4)) m. Due camere pinhole parallele hanno baseline 0,064 m, focale 800 pixel e punto principale ((640,360)).

Le coordinate immagine sinistra/destra vengono proiettate e poi triangolate come punto medio dei punti più vicini sulle due semirette calibrate.

Risultati numerici:

- errore massimo di ricostruzione: (1,175\times10^{-12}) m;
- distanza massima fra i punti più vicini sulle due rette: (3,169\times10^{-14}) m;
- tutti i parametri delle semirette sono positivi.

Si applica poi la stessa rotazione rigida e traslazione a camere e landmark. Dopo la trasformazione inversa, la differenza massima rispetto alla ricostruzione originale è (8,612\times10^{-13}) m.

Questi sono test numerici su dati sintetici ideali, senza rumore né distorsione ottica: non sono una misura sperimentale né una validazione fisiologica.

## 3. Aggiornamento temporale della matrice relazionale

Per (M_t=a_tb_t^T), ponendo (Delta a=a_{t+1}-a_t) e (Delta b=b_{t+1}-b_t), vale l'identità algebrica

\[
\Delta M=\Delta a\,b_t^T+a_t\,\Delta b^T+\Delta a\,\Delta b^T.
\]

Tre transizioni fra parole ammissibili sono state controllate; il residuo massimo numerico è zero.

Questa identità formalizza l'aggiornamento discreto della matrice relazionale. È compatibile con la distinzione di lavoro fra:
- **tempo orizzontale:** successione (Q_t\to Q_{t+1});
- **struttura verticale:** relazioni simultanee (M_t=a_tb_t^T).

Non dimostra che il “tempo verticale” sia una dimensione fisica, né che la sincronicità abbia una spiegazione causale o fisica.

## 4. Confini interpretativi e prossime condizioni

| Affermazione | Stato |
|---|---|
| 34 parole ammissibili | **EXACT** |
| 1156 coppie ordinate | **EXACT** |
| feature lift di 64 slot | **EXACT** |
| rango di (ab^T\leq1) | **EXACT** |
| triangolazione dei sette landmark ideali | **NUMERIC** |
| invarianza rispetto al cambio rigido comune di frame | **NUMERIC** |
| identità di aggiornamento di (M_t) | **EXACT_IDENTITY** |
| decoder Zeckendorf → coordinate retiniche | **OPEN** |
| interpretazione fisiologica rispetto all'area di Panum | **OPEN** |
| interpretazione fisica del tempo orizzontale/verticale | **OPEN** |

Il risultato non identifica i coefficienti Zeckendorf con le coordinate retiniche: manca ancora una funzione di codifica/decodifica esplicita, calibrata e verificata per rango e iniettività. La stereoscopia è qui un modulo geometrico indipendente, accostato alla codifica combinatoria senza confondere i due livelli.
