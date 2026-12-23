# Audit del testo unificato per la conferenza — claim-per-claim

Verifica del testo "Vedere il mondo, ricostruirlo,
raccontarne il cambiamento" contro lo stato reale delle PR
e degli audit su main.

## 1. Tabella di verifica claim → stato → prova

| Claim nel testo | Stato reale | Prova |
|-----------------|-------------|-------|
| T = F₂³, 8=1+7, piano di Fano | **DIMOSTRATO** | #1351, #1356 |
| 64 = 1+7+7+49 partizione esatta | **DIMOSTRATO** | #1356 teorema stratificato |
| Settore misto = 7×7 | **DIMOSTRATO** | #1355, #1357 |
| Settore 7 non irriducibile (u fisso) | **DIMOSTRATO** | #1356, #1355 |
| Aut(+) = GL(3,2) [168], Aut(d_H) = B₃ [48], ∩ = S₃ [6] | **DIMOSTRATO** | #1356 (esaustivo su 40320 perm.) |
| Raffinamento 49 = 1+6+6+36, 64 = 4+12+12+36 | **DIMOSTRATO** | #1355, #1356 (orbite GL×GL) |
| Leibniz attorto Δ(fg)=…+(Δf)(Δg) esatto | **DIMOSTRATO** | #1355 — MA è **identità esatta**, non "modello da verificare" |
| Orbirte GL×GL = {49,7,7,1} | **DIMOSTRATO** | #1356 — partizione = partizione orbitale |
| Regole di selezione accoppiamento (7_L×7_R→{49}) | **DIMOSTRATO** | #1357, rango pieno |
| d₀ graduatoria esatta per fattore | **DIMOSTRATO** | #1358 |
| Trasporto Hodge: pesi fattorizzati preservano settori | **DIMOSTRATO** | #1368 (leak ~1e-16 vs 0.03) |
| Teorema anisotropo (pesi fattorizzati OK, generici leak) | **DIMOSTRATO** | #1363 |
| Convergenza θ=2atan(b/2D) esatta | **DIMOSTRATO** | #1359 (errore 4e-16) |
| Orottero VM = luogo a disparità nulla | **DIMOSTRATO** | #1359 (|δ|<2.2e-16) |
| Panum = banda, non il luogo | **DIMOSTRATO** | #1359 |
| Triangolazione esatta | **DIMOSTRATO** | #1359 (2.9e-14) |
| Zernike 3,6,10,15,21 — nessun 7 naturale | **DIMOSTRATO** | #1359 — selezione di 7 NON canonica |
| Modello R_LH_L+R_RH_R=I | **VALIDATO** (ideal observer) | #1366 letteratura |
| Metamerismo 81→3, kernel 78 | **DIMOSTRATO** | #1376 (esatto) |
| Q6 trasporta info geometrica, non spettrale | **DIMOSTRATO** | #1376, #1377 |
| Ostruzione cristallografica C₆ vs C₅ | **DIMOSTRATO** | #1361 |
| Q(ζ₁₅) = Q(ζ₃,ζ₅), grado 8, Minkowski C⁴ | **DIMOSTRATO** | #1362 |
| Zone ciclopiche: zone_L=zone_R per costruzione | **DIMOSTRATO** | #1374 |
| Mappa zona→T canonica biiettiva | **DIMOSTRATO** | #1382 + #1384 (correttiva) |
| I(S;Z₆₄) = 3.02 bit; II occhio +1.01; settore 49 = 2.83 bit | **NUMERIC** | #1385 v2 |
| Hodge k=0..6, Betti esatti | **DIMOSTRATO** | #1383 |
| Zeckendorf value-based non automatico | **DIMOSTRATO** (NO-GO circoscritto) | #1375 |
| Codifica Zeckendorf non tautologica esiste | **DIMOSTRATO** | #1365 |
| Codifica che rispetti legge di gruppo | **APERTO** | #1365, #1375 |
| Trasduttore finito su etichette F₂³ | **DIMOSTRATO** | #1383 — MA i settori NON sono invarianti di gruppo |
| Convergenza Hodge al continuo | **CONDIZIONALE** | #1383 |
| Panum fisiologico quantitatativo | **APERTO** | #1383 — modello non monotono |
| Stabilità zone sotto perturbazione | **NUMERIC** | #1382 (7.25% flip) |
| Dinamica del pallone (Q6) | **APERTO** | non ancora auditato su Q6 |

## 2. Errori nel testo da correggere

1. **"Prossimi passi prioritari #1354–#1357"** — sono
   TUTTE mergiate. I prossimi passi reali sono i sei
   problemi aperti + il pallone.

2. **Leibniz "MODELLO DA VERIFICARE"** → è **DIMOSTRATO**:
   identità esatta, non approssimazione.

3. **Raffinamento 49=1+6+6+36 "MODELLO"** → **DIMOSTRATO**
   come decomposizione orbitale.

4. **Manca tutto il livello III–V**: Q(ζ₁₅), zone→T,
   MI binoculare (settore 49 = 2.83 bit!), Hodge,
   informazione spettrale, matrice di traccia.

5. **"La quota informativa del settore 49"** (nodo
   esplicito dell'issue #764) — ora MISURATA: 2.83 bit,
   ~94% del canale.

6. **"Ponte FEEC" in APERTO** → parzialmente chiuso:
   #1358 + #1368 + #1363.

## 3. Versione corretta dei livelli di certezza

### DIMOSTRATO (aggiornato)
- T=F₂³, Fano, 64=1+7+7+49,Settore 7 non irriducibile
- GL(3,2), B₃, S₃; orbite = partizione
- Leibniz attorto esatto; regole di accoppiamento
- d₀ graduatoria; trasporto Hodge anisotropo
- Geometria VM completa (convergenza, orottero, Panum,
  triangolazione)
- Metamerismo 81→3 esatto
- Ostruzione C₆/C₅; Q(ζ₁₅) Minkowski C⁴
- Mappa zona→T biiettiva; Hodge k≤6 Betti esatti
- Zeckendorf NO-GO (codifica testata); codifica
  non tautologica esiste

### MODELLO DA VERIFICARE (ridotto)
- Q6 come modello biologico della visione (non dimostrato)
- Zone-rule con validazione fisiologica Panum reale
- Convergenza Hodge al continuo

### APERTO
- Codifica che rispetti legge di gruppo E settori
- Trasduttore fisico (non solo tabella)
- Ideal observer con compito decisionale+perdita
- Dinamica del pallone su Q6
- Codifica 6+7 non banale

## 4. Prossimi passi reali (sostituiscono #1354–#1357)

1. Dinamica del pallone: Q6 come linguaggio evolutivo
2. Codifica canonica con legge di gruppo
3. Validazione Panum su dati reali
4. Ideal observer completo (decisione+perdita)
5. Convergenza Hodge
