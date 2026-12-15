# Audit — Registro dei problemi aperti
## "Dalla Vesica Piscis alla sfera" (45 pp.)

Legenda: PROVED / EXACT / NUMERIC / CONDITIONAL / OPEN / HYPOTHESIS.
Nota metodologica: l'audit si basa sul layer testuale del PDF (estratto con `pdftotext -layout`, 455 righe). Le diapositive sono prevalentemente grafiche: il contenuto delle immagini non è verificabile da questo strato. Dove la slide contiene affermazioni in sola immagine, il problema è marcato OPEN con richiesta della pagina.

| # | Pag. | Problema | Gravità | Stato | Soluzione proposta |
|---|------|----------|---------|-------|--------------------|
| P1 | ~p.12 (Sez.3) | Slide chiama **L "l'altezza della vesica"**, ma L=√3·R è la **corda comune** (larghezza massima), non l'altezza. Per d=R l'altezza totale della vesica è R (2×sagitta, sagitta=R−d/2=R/2). | ALTA — errore terminologico in formula corretta | PROVED (correzione) | Rinominare: L = corda comune = 2r; h_vesica = 2(R−d/2). Scheda in `04_tavole_mancanti.md`. |
| P2 | ~p.14 (Sez.4) | Formula r=√(R²−d²/4) corretta per sfere di raggio uguale R, ma la slide non specifica **sfere congruenti** né il **piano radicale** come sede del cerchio. | MEDIA | PROVED (integrazione) | Aggiungere: intersezione = cerchio nel piano radicale; r formula vale per R₁=R₂=R. |
| P3 | ~p.17 (Sez.5) | "60 × 12° = 720°, come nel teorema di Cartesio": difetto angolare per vertice = 360°−(2·120°+108°)=12° ✓, totale 720°=4π sr ✓. Ma va precisato: è il **difetto metrico intrinseco** della sfera (Gauss–Bonnet), non solo "Cartesio". | BASSA | PROVED | Citare Gauss–Bonnet: ∫K dA = 4π. |
| P4 | ~p.19 (Sez.6) | A₅: "60 vertici e 60 elementi" dichiarato onestamente come coincidenza numerica. Conteggi per ordine 1+15+20+24=60; la classe di ordine 5 si divide in due classi coniugate da 12. | — | PROVED (testo) | Mantenere la cautela; orbit-stabilizer dà una biiezione non canonica se l'azione sui 60 vertici è regolare. |
| P5 | ~p.21 (Sez.7) | Tavola doppio ricoprimento **mancante**. | ALTA | OPEN→PROVED | Tavola completa in `04_tavole_mancanti.md` §T1. |
| P6 | ~p.23–24 (Sez.8) | Q6: 64=1+7+7+49 affermato senza derivazione. | ALTA | CONDITIONAL / OPEN | Specificare l'azione che produce T=1⊕V, dim V=7. La rappresentazione regolare di Z₂³ si scompone in otto caratteri 1-dimensionali, non in 1+7. |
| P7 | ~p.25–31 (Sez.9) | PSU–Anti-Twin: g±=g_c±g_r con g_c, g_r **non definiti**; trasferimento di quadrimomento = ipotesi dichiarata. | ALTA | HYPOTHESIS | Mantenere il modello minimo e richiedere equazioni di campo, condizioni di giunzione e bilancio alla gola. |
| P8 | ~p.33–39 (Sez.10) | Momenti N^μ e T^μν: definizioni standard, ma il pallone come distribuzione è una scelta di modello. | MEDIA | CONDITIONAL | Specificare misura, normalizzazione e regime; separare dalla dinamica del corpo rigido/fluido. |
| P9 | Assente | Visione binoculare, Zernike e Fibonacci/Zeckendorf non compaiono nel layer testuale. | ALTA | OPEN | Verificare le immagini o aggiungere le tavole e le ipotesi mancanti. |
| P10 | ~p.41–43 (Sez.12) | Tabella "Tre livelli" da allineare alle sei etichette canoniche. | — | PROVED | Usare PROVED/EXACT/NUMERIC/CONDITIONAL/OPEN/HYPOTHESIS. |
| P11 | ~p.13 (Sez.2) | ψ≈1,4655712 radice di x³−x²−1=0; ψ−1=ψ⁻²≈0,465571. La tavola ha riportato ψ⁻¹≈0,682328. | BASSA | EXACT | Mantenere la correzione in appendice. |
| P12 | Nuova sezione FEEC | La presentazione non esplicita quali proprietà del complesso FEEC siano preservate dal trasporto, né la persistenza quantitativa della parte anisotropa sotto prefix restriction. | ALTA | CONDITIONAL / OPEN | Inserire T25–T32 in `08_catalogo_teoremi_utili.md`; verificare separatamente cochain commuting, isometria di massa, difetto del codifferenziale, stabilità spettrale e stima di persistenza anisotropa. |

## Problemi non risolvibili con le informazioni disponibili

- **Contenuto delle immagini**: le figure e le tavole non sono tutte verificabili dal solo layer testuale. Occorre il rendering PNG delle pagine.
- **Fonti delle tavole**: indicare la provenienza delle tavole numerate.
- **Mappa ottica–Q6**: non è ancora definita una mappa canonica tra i due canali oculari e i due fattori 7-dimensionali.
- **Trasporto FEEC anisotropo**: il risultato Theorem 7 è una stima condizionale; per applicarlo ai dati Q6 occorrono le matrici effettive, rango di Y, positività di M e un bound del difetto deviatorico.
