# Q6 — √2, Krystal Spiral, Kathara e autosimilarità

**Status:** identità euclidee e tensoriali: EXACT_CERTIFICATE; identificazione interpretativa Kathara/Krystal–Q6: CONDITIONAL; ponti fisici: OPEN.

## Diagonale e fattore √2

Per un quadrato di lato a, Pitagora dà d=√(a²+a²)=a√2. Se una trasformazione ruota di 45° e moltiplica il raggio per √2, due passaggi danno (√2)²=2. Una spirale logaritmica che realizza questa regola è r(θ)=r₀ exp(bθ), con b=2 ln(2)/π: rapporto √2 dopo 45°, 2 dopo 90° e 16 dopo 360°.

| Passaggio | Angolo | Scala |
|---:|---:|---:|
| 0 | 0° | 1 |
| 1 | 45° | √2 |
| 2 | 90° | 2 |
| 3 | 135° | 2√2 |
| 4 | 180° | 4 |
| 5 | 225° | 4√2 |
| 6 | 270° | 8 |
| 7 | 315° | 8√2 |
| 8 | 360° | 16 |

## Prodotto Q6

Q6=T×T, |T|=8. Due indici possono etichettare due canali angolari, ma l'indice ciclico modulo 8 codifica l'orientamento e non la scala: dopo un giro l'orientamento ritorna mentre la scala è moltiplicata per 16. Per conservare la scala occorre un indice di livello separato.

## Decomposizione ortogonale

Su R⁸⊗R⁸, ponendo J=(1/8)11ᵀ e Q=I₈−J, definiamo P₀=J⊗J, P_L=Q⊗J, P_R=J⊗Q, P_M=Q⊗Q. Sono mutuamente ortogonali, sommano a I₆₄ e hanno ranghi 1,7,7,49. Il settore 49 contiene le combinazioni tensoriali tra i due sottospazi a media nulla; non è automaticamente un settore Moiré o una modalità fisica.

## Moiré e frattali

Per due onde, le differenze Δk e Δω governano l'inviluppo e la velocità di fase relativa Δω/Δk (se Δk≠0). Il settore misto può organizzare correlazioni tra canali, ma l'identificazione con Moiré richiede un test.

Per un sistema autosimilare con N copie di rapporto lineare s, sotto le ipotesi appropriate, D=ln(N)/ln(1/s). Fattore lineare 2 e numero di copie N=2 sono concetti diversi. La successione 1,√2,2,2√2,… da sola non dimostra che l'oggetto sia frattale: occorrono una regola iterativa/IFS e un'analisi dimensionale.

## Stato delle affermazioni

| Affermazione | Stato |
|---|---|
| Diagonale/lato = √2 | EXACT_CERTIFICATE |
| Due incrementi √2 danno 2 | EXACT_CERTIFICATE |
| Spirale: √2 ogni 45°, 2 ogni 90° | EXACT_CERTIFICATE |
| Proiettori Q6 con ranghi 1,7,7,49 | EXACT_CERTIFICATE |
| Otto etichette angolari = otto ottanti spaziali | OPEN |
| I 49 modi sono modi Moiré | OPEN |
| Kathara/Krystal identifica una legge fisica universale | OPEN |
| La successione di scala è un frattale | CONDITIONAL |

La letteratura interna alla tradizione Kathara/Krystal descrive ciò che quella tradizione afferma, ma non convalida da sola le interpretazioni fisiche. Riferimenti matematici: Euclide, Elementi I.47; Kenneth Falconer, Fractal Geometry: Mathematical Foundations and Applications.

**Conclusione:** il ponte esatto è quadrato → √2 → (√2)²=2. Q6 offre una struttura discreta a due indici e la decomposizione 1+7+7+49. La loro identificazione resta CONDITIONAL/OPEN finché non viene definita e testata una mappa geometrica o osservativa.