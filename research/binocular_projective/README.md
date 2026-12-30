# Audit binoculare: Zernike, Pascal e Vieth–Müller

**Stato: audit sintetico riproducibile; non è una validazione fisiologica.**

Il modulo separa: (1) geometria centrale ideale dei due punti di vista; (2) ottica di pupilla con fronte d'onda in polinomi di Zernike; (3) geometria proiettiva delle coniche e collinearità di Pascal; (4) cerchio ideale di Vieth–Müller. L'area di fusione di Panum non è simulata con una soglia universale: richiede dati psicofisici e resta OPEN.

## Geometria

I centri oculari sono C_L=(-a,0,0), C_R=(a,0,0), con fissazione F=(0,0,f). Per ciascun punto X:

u_i=(X-C_i)/||X-C_i||.

L'incidenza epipolare è verificata con

(C_R-C_L) · (u_L × u_R) = 0.

Sei punti ordinati di una conica sono proiettati centralmente sulle due immagini. Per ogni immagine si calcolano il residuo del fit conico e la collinearità dei tre punti di Pascal (intersezioni delle coppie di lati opposti dell'esagono).

Pascal è un certificato della proiezione centrale ideale. Non si presume che un'immagine deformata da aberrazioni sia ancora una conica.

## Zernike e PSF

Sul disco unitario della pupilla:

W_i(r,theta)=sum a_i,nm Z_n^m(r,theta).

I coefficienti dell'esempio sono sintetici, in onde. Il campo pupillare è P_i=1_(r<=1) exp(2 pi i W_i); la PSF è il modulo quadro della trasformata discreta di Fourier. Si registrano Strehl ratio e baricentro della PSF.

È un modello scalare, monocromatico e paraxiale: non include accomodazione, dispersione, cornea/lente complete, retina, scattering o coefficienti aberrometrici misurati.

## Vieth–Müller

Nel piano orizzontale, per fissazione a distanza f, il cerchio per i due centri oculari e F ha centro sull'asse mediano a quota

c=(f^2-a^2)/(2f)

e raggio R=sqrt(a^2+c^2). Il codice verifica l'appartenenza dei tre punti.

## Esecuzione

Comandi:
- python scripts/audits/binocular_zernike_pascal_audit.py
- python -m unittest tests.test_binocular_zernike_pascal_audit -v

Dipendenza esterna: NumPy soltanto.

## Risultati del run registrato

- Residuo epipolare massimo: circa 8.9e-19.
- Residui del fit conico: 1.2e-17 e 2.1e-17.
- Residui di Pascal: 2.2e-15 e 2.3e-16.
- Errori del cerchio di Vieth–Müller: circa 1e-16.
- Strehl sintetico: circa 0.728 (sinistro) e 0.853 (destro).

Sono numeri di coerenza interna dell'esempio, non misure di occhi umani.

## Stato epistemico

| Affermazione | Stato |
|---|---|
| Incidenza epipolare del punto 3D corrispondente | PROVED, identità geometrica |
| Proiezione centrale non degenere di una conica | PROVED |
| Collinearità di Pascal per sei punti su conica non degenere | PROVED |
| Cerchio ideale di Vieth–Müller nella sezione orizzontale | PROVED nel modello simmetrico |
| PSF per i coefficienti Zernike sintetici | NUMERIC |
| Coefficienti rappresentativi di occhi reali | OPEN |
| Effetto delle aberrazioni sul matching e sulla disparità | OPEN |
| Panum quantitativo | OPEN |
| Pascal come vincolo neurale o percettivo | OPEN |

## Passo successivo

Sostituire i coefficienti illustrativi con misure aberrometriche; propagare immagini di scena attraverso le due PSF; introdurre campionamento retinico; stimare disparità; calibrare Panum su dati psicofisici; confrontare gli invarianti proiettivi prima e dopo la degradazione ottica. Il modello non sostiene che il cervello calcoli la retta di Pascal.
