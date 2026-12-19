# Registro delle etichette — "Dalla Vesica Piscis alla percezione dello spazio-tempo"

Sorgente: `Dalla Vesica Piscis alla percezione dello spazio-tempo.pdf` (Canva, 57 slide,
14/12/2026). Testo estratto in `testo_estratto.txt`.

Legenda stati: PROVED / EXACT / NUMERIC / CONDITIONAL / OPEN / OPEN-ESPERIMENTO / HYPOTHESIS.

Questo registro è il contratto del programma di verifica: ogni etichetta
MODELLO DA VERIFICARE deve uscire con un esito registrato in un PR dedicato.
Le IPOTESI FISICA non sono verificabili per via computazionale e restano
tracciate, non promosse.

## Etichette MODELLO DA VERIFICARE (22)

| # | Slide | Contenuto | Stato attuale | Via di verifica |
|---|-------|-----------|---------------|-----------------|
| M1 | Un pallone, due occhi | Setup stereoscopico: due prospettive, disparità, convergenza | CORRETTO in audit precedente (v. `research/vesica_piscis_audit/07_sfera_visione_binoculare.md`) | Resta come cornice; nessuna formula da provare |
| M2 | Disparità e convergenza | δ = x_L − x_R; θ = 2·arctan(b/2D) | FORMULAE DA VERIFICARE | Verifica analitica + numerica delle due formule (geometria oculare) |
| M3 | Dominanza oculare | w_L(c) + w_R(c) = 1, pesi dipendenti dal compito | OPEN-ESPERIMENTO | Misura su dati percettivi; qui si formalizza il modello, non i valori |
| M4 | Integrazione binoculare | P(c,t) = w_L·P_L + w_R·P_R | MODELLO SEMPLIFICATO | Verifica di coerenza (convessità, casi limite) + limite vs fusione reale |
| M5 | Zernike: base sul disco | I_L/R = Σ a^L/R_nm Z^m_n | STANDARD | Certificare ortonormalità/completezza su disco; dichiarare che non è base 4D |
| M6 | Coefficienti e confronto | Confronto modo-per-modo a^L vs a^R | OPEN-ESPERIMENTO | Richiede immagini reali; formalizzare la metrica di confronto |
| M7 | Sette modi per canale | Troncamento a 7 modi per occhio | NON GIUSTIFICATO | Verificare se 7 emerge da una struttura (es. Q6=T×T, 1+7+7+49) o è arbitrario |
| M8 | Conteggio → settori Q6 | G_F={1,2,3,5,8,13} (6), G_Z={4,6,7,9,10,11,12} (7) ↔ Q6 | CONDITIONAL | Formalizzare o confutare il collegamento G_F/G_Z ↔ 1+7+7+49 |
| M9 | Due canali, una struttura | 64=1+7+7+49 come canali di osservazione | EXACT come partizione (PR #1342); CONDITIONAL come canali | Verifica numerica già in `audits/q6_deviation_partition.json`; resta da legare ai canali |
| M10 | Campionare la traiettoria | Fotogrammi = campioni di linea di universo | DESCRITTIVO | Verifica di coerenza (campionamento non cambia la traiettoria) |
| M11 | Modello dinamico | m·r̈ = mg + F_D + F_M; F_D=−½C_DρA|v|v; F_M=k(ω×v) | STANDARD + PARAMETRO LIBERO | Verifica dimensionale + simulazione numerica; k da misurare |
| M12 | Effetto Magnus | F_M = k(ω×v), k dipendente da ρ, raggio, spin | STANDARD | Stessa verifica di M11; letteratura per k |
| M13 | Impulso avvia il moto | Δp = ∫F dt = m·v₀ | PROVED (meccanica) | Certificazione formale rapida |
| M14 | Conteggio e corrispondenza | 60 vertici ↔ |A₅|=60; azione da verificare | OPEN | Tentativo di costruzione o no-go (vedi T199/`08_catalogo`) |
| M15 | Metafora calcistica | Lettura PSU–Anti-Twin via calcio | NON ARGOMENTO | Nessuna verifica; resta metafora dichiarata |
| M16 | Leggi di conservazione | Energia-impulso e numero di particelle applicate al modello | STANDARD FISICA / IPOTESI APPLICAZIONE | Separare ciò che è teorema da ciò che è applicazione |
| M17 | Momento angolare | Momento orbitale cresce con la distanza (limite matematico); S=Iω conservato | DA VERIFICARE COME FORMULATO | Verificare l'affermazione "limite matematico" e la conservazione di S |
| M18 | Distribuzione quadrimomenti | Corrente N^μ e tensore T^μν come momenti di f | MODELLARE | Formalizzare f e i momenti; verificare la definizione |
| M19 | Dinamica collettiva | Coordinate giocatori, traiettorie, baricentro squadra | DESCRITTIVO | Verifica di coerenza; nessuna pretesa teorica |
| M20 | Sintesi del percorso | Fluidi relativistici: modelli da verificare | APERTO | Ricondotto a M16–M18 |
| M21 | Tre centri direzionali (appendice) | δ = d/R₀ | OPEN-ESPERIMENTO | Richiede misura |
| M22 | (ex M20) Sintesi | — | — | — |

Nota: la slide "Programma di verifica" (conclusioni) elenca già correzioni
in sospeso: raggi r_p, r_h dell'immagine del pallone; 24 rotazioni di
ordine 5 (la slide dice "24" — verificare il conteggio: A₅ ha 24
rotazioni di ordine 5, 20 di ordine 3, 15 di ordine 2, più l'identità);
q = ψ−1 ≈ 0.465571 e NON 0.682328 come stampato in appendice.

## Etichette IPOTESI FISICA (7)

| # | Slide | Contenuto | Stato |
|---|-------|-----------|-------|
| F1 | Quattro piani / olografia | AdS/CFT, integrazione distribuita, Orch OR | HYPOTHESIS — non verificabile in questo programma |
| F2 | Parallelismo concettuale | Analogia due prospettive ↔ percezione unitaria | Analogia dichiarata, non dimostrazione |
| F3 | Due settori e gola | f_PSU, f_AT, gola di raccordo | HYPOTHESIS |
| F4 | Coordinata radiale l | l<0 / l=0 / l>0; g_± = g_c ± g_r | HYPOTHESIS — da formalizzare |
| F5 | Anti-Twin come riflesso | f_AT = duale di f_PSU | HYPOTHESIS — forma del duale indefinita |
| F6 | Scambio attraverso la gola | Trasferimento di quadrimomento | HYPOTHESIS di lavoro |
| F7 | Tre centri direzionali | δ = d/R₀ | OPEN-ESPERIMENTO |

## Correzioni interne già segnalate nel deck

- Super-aurea: q = ψ − 1 ≈ 0.465571; la tavola riporta 0.682328 (errato).
- ψ³ − ψ² − 1 = 0 → ψ ≈ 1.4655712319, non costruibile (grado 3 su Q). CORRETTO nel testo.
- Pallone: 12 pentagoni, 20 esagoni, 60 vertici, 90 spigoli; difetto 12°/vertice. Verificare r_p, r_h in figura.
