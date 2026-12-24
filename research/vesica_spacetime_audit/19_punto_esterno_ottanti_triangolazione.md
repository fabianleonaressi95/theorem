# Punto esterno, ottanti e triangolazione binocular — audit D1–D6

## Obiettivo

Rendere esplicito ciò che la costruzione degli ottanti presuppone: un riferimento
esterno osservato. Il punto di fissazione (F) non è un'etichetta accessoria.
Fissa l'origine del sistema comune rispetto al quale si classificano le
posizioni nello spazio.

## Sistema di riferimento comune

Siano (O_L,O_R) i centri oculari e
[
C=\frac{O_L+O_R}{2},\qquad
\mathbf e_x=\frac{O_R-O_L}{\|O_R-O_L\|}.
]
La direzione radiale di fissazione è
[
\mathbf e_r=
\frac{(F-C)-((F-C)\cdot\mathbf e_x)\mathbf e_x}
{\|(F-C)-((F-C)\cdot\mathbf e_x)\mathbf e_x\|},
\qquad
\mathbf e_y=\mathbf e_r\times\mathbf e_x.
]
Il frame ((\mathbf e_x,\mathbf e_y,\mathbf e_r)) è ortonormale. L'origine
per la classificazione degli ottanti è (F), non l'occhio. Per ogni punto
(P\ne F):
[
x=(P-F)\cdot\mathbf e_x,\quad
y=(P-F)\cdot\mathbf e_y,\quad
z=(P-F)\cdot\mathbf e_r.
]
L'ottante è la terna dei segni ((\operatorname{sgn}x,
\operatorname{sgn}y,\operatorname{sgn}z)). La convenzione sui piani
coordinati assegna lo zero al semispazio positivo; i piani stessi sono
frontiere, non ottanti aperti.

**Punto concettuale:** la coordinata radiale rispetto alla direzione di
fissazione è (z), con segno perché l'origine è (F). Non va confusa con
la distanza euclidea dall'occhio, che è sempre non negativa. Questa scelta
consente di distinguere i due lati del piano trasversale passante per (F).

## Triangolazione

Per ciascun occhio si forma il raggio calibrato
[
\ell_L(s)=O_L+s\,\mathbf u_L(P),\qquad
\ell_R(t)=O_R+t\,\mathbf u_R(P),\quad s,t>0.
]
La ricostruzione è il punto medio del segmento di minima distanza fra i due
raggi. Con dati ideali generati da un medesimo (P), i raggi si intersecano
e la ricostruzione recupera (P) a precisione numerica. Con dati reali,
rumore, calibrazione e corrispondenza rendono la ricostruzione condizionata.

## Separazione necessaria: ottanti e Q6

Gli otto ottanti sono otto regioni spaziali definite da tre piani coordinati
nel frame comune. La vecchia quantizzazione di Jason assegna invece a
ciascun occhio un'etichetta angolare in \(\{0,\ldots,7\}\), usando soglie
orizzontali e il segno verticale ripiegato modulo 8. Le due costruzioni hanno
entrambe cardinalità otto, ma **non sono per questo la stessa partizione**.

Q6 resta la coppia delle etichette oculari:
[
(a_L,a_R)\in T_L\times T_R,\qquad |T_L\times T_R|=64.
]
L'audit non identifica arbitrariamente i sette stati non-riferimento con
sette ottanti: stabilisce il riferimento geometrico e prepara il test di
compatibilità fra partizione spaziale e codifica per occhio.

## Riproduzione del 63/64

Lo script riproduce il campionamento originale con seed 31 e riporta
esattamente le coppie Q6 mancanti. Il valore 63 è quindi un risultato di
quel campione finito, non una proprietà dedotta dalla triangolazione.
L'audit verifica inoltre otto punti testimone, uno in ciascun ottante, e
ricostruisce i punti sintetici dalle due rette di vista.

## Stato epistemico

- **EXACT_CERTIFICATE (geometria algebrica del frame):** dato un baseline non
  nullo e una direzione di fissazione non parallela al baseline, la procedura
  Gram–Schmidt definisce un frame ortonormale; gli otto segni definiscono
  otto regioni.
- **NUMERIC (audit sintetico):** verifica computazionale degli otto testimoni,
  della triangolazione e della riproduzione del campione.
- **OPEN:** equivalenza fra ottanti e otto classi per occhio; scelta canonica
  della quantizzazione; validazione fisiologica e calibrazione Panum.
- **NON CONCLUSO:** che la triangolazione spieghi il deficit 63/64.

## Riproducibilità

```bash
python3 scripts/audit_q6_external_reference_octants.py
```

Output: `audits/Q6_EXTERNAL_REFERENCE_OCTANTS.json`.
