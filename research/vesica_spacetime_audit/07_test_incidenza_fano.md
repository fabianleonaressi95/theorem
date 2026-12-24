# Test decisivo: la geometria binoculare genera il piano di Fano?

Script: `scripts/audit_binocular_incidence.py` →
`audits/BINOCOULAR_FANO.json`.

La review propone: se la doppia osservazione produce una geometria
relazionale, la struttura discreta naturale sui 7 stati devianti
potrebbe essere il piano di Fano (PG(2,2) = F₂³\{0}), selezionando
GL(3,2) invece di B3. Questo audit esegue il test a tre parti.

## A — geometria binoculare canonica

Setup pinhole: E_L, E_R (b = 0.065 m), fissazione F a D = 2 m,
cerchio di Vieth–Müller per i tre punti.

**Punti canonici sulla circonferenza: esattamente 4** —

- E_L, E_R (sulla baseline);
- F (fissazione);
- F′ = seconda intersezione della bisetrice dei centri oculari
  con l’orottero: z ≈ −0.0005, cioè **sostanzialmente il punto
  medio del segmento oculare** (∞-vicino, non esattamente: la
  circonferenza non passa per l’origine esatta).

Le tangenti in questi 4 punti danno 4 linee ulteriori, ma **non
esiste alcun insieme canonico di 7 punti**: la geometria ottica da
sola produce 4 punti distinti. Qualsiasi configurazione da 7
(elementi Fano compresi) deve essere **importata** tramite una
etichettatura esterna F₂³ — non è generata dalle proiezioni.

## B — piano di Fano vs metrica di Hamming (il vero bivio)

Sui 7 vertici non di riferimento del cubo F₂³:

- **Rette di Fano**: 7 triple `{a,b,a+b}` (somme nulle in F₂³).
  Le loro firme di distanza di Hamming sono miste: tre linee
  `{1,2,3}`, una `{2,2,2}`, tre `{1,1,2}` — non sono determinabili
  dalla sola metrica.
- **Partizione di Hamming**: pesi 1,2,3 → orbite 3+3+1 (la
  struttura metrica di B3).

**Simmetrie che preservano cosa** (verificato enumerando):

| Gruppo | Elementi | Preserva Fano | Preserva Hamming |
|--------|----------|---------------|------------------|
| GL(3,2) | 168 | **168/168** | solo 6 (il sottogruppo S₃) |
| B3 (isometrie cubo) | 48 | solo 6 (gli S₃ che fissano il rif.) | 48/48 |

Le traslazioni di B3 (flip di bit) mandano `{a,b,a+b}` in triple
con somma ≠ 0 → **rompono il piano di Fano**. E GL(3,2) rompe i
pesi di Hamming. Le due geometrie sono strutture invariante
**genuinamente diverse sugli stessi 7 punti**: la dicotomia
GL(3,2)/B3 della PR #1351 è reale e non un artefatto di notazione.

## C — A₆ × B₇ = 42

Nessun A₆ o B₇ canonico emerge dalla geometria. Candidati
registrati: 6 = dim V₆ (irriducibile GL(3,2)) o spigoli del
tetraedro; 7 = punti Fano o gradi di libertà del gruppo delle
similitudini in 3D (3 rot + 3 trasl + scala). Il 42 resta
**numerologia** finché non viene data una costruzione generatrice.

## Esito

| Proposta | Esito |
|----------|-------|
| La vesica/binoculare genera il piano di Fano | **ESCLUSA** — solo 4 punti canonici; il 7 va importato |
| GL(3,2) vs B3 = due geometrie diverse | **VERIFICATA** — insiemi di simmetrie preservanti disgiunti salvo S₃ (ordine 6) |
| Fano come candidato per i 7 devianti | Sopravvive come **scelta discreta**, non come conseguenza ottica |
| A₆×B₇ = 42 | OPEN — nessuna generazione canonica |

La conclusione onesta: il ponte vesica→Fano non esiste
geometricamente. Quello che esiste è la corrispondenza tra la
scelta del gruppo (GL(3,2) per incidenza, B3 per metrica) e la
struttura che si vuole preservare — ed è una decisione da
dichiarare, non un teorema da dimostrare.
