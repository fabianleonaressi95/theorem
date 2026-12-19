# Audit — Addendum: la sfera, i suoi infiniti cerchi, e la visione binoculare

## A12 — Sezioni di una sfera: la struttura che genera la visione

Una sfera S² ⊂ ℝ³ intersecata con **un piano qualunque** produce:
- un **cerchio** se la distanza del piano dal centro è < R (raggio √(R²−a²));
- un punto se a=R; vuoto se a>R.

**Correzione dalla review**: le sezioni piane sono SEMPRE cerchi — mai ellissi. Le **ellissi** compaiono in operazioni diverse: proiezione obliqua della sfera su un piano (proiezione parallela/centrale non frontale) oppure sezioni coniche di coni, non sezioni di sfere. La sfera contiene quindi:
- **infiniti cerchi** come sezioni piane (un per ogni piano a distanza <R);
- **infiniti dischi/ellissi** come proiezioni;
- la sfera stessa come inviluppo.

Questo è il "ponte" geometrico per la visione: **ciascun occhio vede una famiglia di sezioni della stessa sfera**, e la coppia di famiglie ricostruisce la profondità.

## A13 — Due osservatori come due matite di raggi

Occhi O_L, O_R (distanza interoculare b≈6,5 cm). Ogni punto P dello spazio è individuato dall'intersezione di:
- una retta del fascio sinistro: {O_L + t·d_L}, d_L direzione verso P;
- una retta del fascio destro: {O_R + s·d_R}.

La coppia (d_L, d_R) è il dato completo **a parità di calibrazione**: da essa si ricava Z≈b/(angolo di convergenza). La retina di ogni occhio riceve una **proiezione centrale della scena** (un disco di direzioni) — non una sezione della sfera: la sfera non viene "tagliata" dall'occhio, viene proiettata. **Correzione dalla review**: la triangolazione binoculare richiede (a) la corrispondenza tra punti omologhi delle due immagini (problema del matching, non banale) e (b) la calibrazione geometrica (posizioni O_L, O_R, assi ottici noti). La sola coppia di raggi non basta senza riferimento.

**Immagine↔sfera**: la proiezione della sfera su ogni retina è un disco; la sfera "vista" è la varietà che genera entrambi i dischi. La terza dimensione (profondità) non è in nessuno dei due dischi: emerge dalla *corrispondenza* raggio_L↔raggio_R (geometria epipolare).

## A14 — Dove la vesica ricompare (e dove NON è il modello)

- Le due proiezioni di una sfera da due centri O_L, O_R generano due dischi di "visibilità"; la loro sovrapposizione nel piano di Corret è una **vesica** (lente) — area di doppia copertura.
- **MA**: la disparità binoculare non è l'area di sovrapposizione. È la differenza δx≈b·X/Z di posizione retinica. La vesica misura "quanto si vede da entrambi i lati"; la profondità misura "quanto le due immagini sono disallineate". Correlate, non coincidenti.
- Uso corretto: la vesica come **metafora della doppia prospettiva** (HYPOTHESIS/analogico); uso scorretto: come modello anatomico della retina (da evitare).

## A15 — Il cerchio di Vieth–Müller: horopter ideale

Punti a disparità orizzontale nulla formano, nel piano orizzontale, una curva — il **circolo di Vieth–Müller**: per piccoli angoli è un cerchio passante per i due nodi oculari e per il punto di fissazione. **Correzione dalla review**: è un **horopter geometrico ideale** (modello ottico semplificato, corrispondenze esatte), non una famiglia generale di superfici a profondità costante — la superficie stereoscopica reale (horopter empirico) si discosta dal modello per fattori fisiologici (asimmetrie oculari, fusione, Panum).

## A16 — Formalizzazione minima per la slide

```
S² (sfera-obiettivo)
  ├── fascio di piani → infiniti cerchi (sezioni)
  ├── proiezioni oblique → infiniti ellissi
  └── due occhiate O_L, O_R
        ├── due dischi retinici (proiezioni centrali)
        ├── coppia di raggi per punto → profondità Z
        └── horopter: curva a disparità nulla (Vieth–Müller)
```

**Etichette**: la geometria delle sezioni è PROVED; la corrispondenza con la fisiologia della visione è EXACT come modello ottico semplificato; l'identificazione con Q6/settori resta OPEN.
