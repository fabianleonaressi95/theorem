# 40 — Q6 A/B: endpoint assembly PASS e continuazione numerica

**Stato: PASS per l'assemblaggio razionale esatto; NUMERIC per la continuazione degli autospazi; crossing esatto ancora OPEN.**

## Run GitHub Actions

Commit verificato: `c0e4c2d5997f3537d58e43afd8bcbd32a7c4d28d`.

- Exact rational endpoint assembly, PR run `52539785053`: **PASS**.
- Exact rational endpoint assembly, push run `52539773427`: **PASS**.
- Eigenvector continuation, run `52539785156`: **PASS**.
- Ambient metric perturbation, run `52539785153`: **PASS**.

Artifact endpoint: `q6-ab-exact-crossing-endpoints`, artifact ID `18153692091`.
Artifact continuation: `q6-ab-eigenvector-continuation`, artifact ID `18153494017`.

## Certificato esatto di assemblaggio

Gli estremi razionali sono
\[
\varepsilon_L=\frac{27579}{40000}=0.689475,\qquad
\varepsilon_R=\frac{13791}{20000}=0.68955,
\]
con metrica ambientale
\[
H(\varepsilon)=\operatorname{diag}(1+\varepsilon,1-\varepsilon,1,1).
\]

Per ciascuna configurazione A/B e ciascun estremo sono state costruite matrici razionali esatte (G_1,K_1), con
\[
K_1=G_1D_0G_0^{-1}D_0^TG_1+D_1^TG_2D_1.
\]

| Configurazione | dimensione (C^1) | (G_1) nonzeri | (K_1) nonzeri | blocchi Gram locali SPD |
|---|---:|---:|---:|---:|
| A | 1720 | 2584 | 35800 | 3056 |
| B | 1712 | 2544 | 35472 | 3056 |

I conteggi sono uguali ai due estremi. Il workflow certifica:
- tutte le entrate razionali;
- simmetria esatta di (K_1);
- positività definita esatta dei 3056 blocchi Gram locali per configurazione/estremo;
- fingerprint SHA-256 distinti e riproducibili per (G_1,K_1).

## Continuazione degli autospazi: risultato numerico

Su 41 campioni equispaziati in ([0.6885,0.6915]), sono stati continuati i primi sei modi positivi per ciascuna configurazione e grado, mediante matching Hungarian a massimo overlap nella metrica (G_{mid}).

Minimo overlap abbinato osservato:
- grado 1, A: 0.9999997870600565;
- grado 1, B: 0.9999999425863592;
- grado 2, A: 0.9999999981969241;
- grado 2, B: 0.9999999964451173.

Questi valori documentano una continuazione numericamente molto stabile sulla griglia campionata. Non certificano la semplicità degli autovalori né escludono scambi o degenerazioni tra campioni.

## Limiti espliciti

Questo PASS riguarda l'assemblaggio delle matrici e il completamento dei workflow. **Non** certifica:
1. l'inerzia esatta di (K_1-\mu G_1) agli estremi;
2. il segno esatto della differenza fra i primi autovalori generalizzati;
3. l'esistenza esatta di una radice di crossing;
4. la semplicità/isolamento delle branche in tutto l'intervallo;
5. l'unicità del crossing.

La conclusione sul crossing resta **OPEN**. Il prossimo passaggio è costruire una certificazione d'inerzia razionale (o un enclosure intervallare rigoroso) agli estremi, quindi isolare e certificare le branche pertinenti. Non si promuove il risultato numerico a prova esatta.

## Riferimenti

- PR #1998: https://github.com/fabianleonaressi95/theorem/pull/1998
- Dossier 39: `39_Q6_AB_exact_rational_endpoint_pencils.md`
