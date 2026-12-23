# Audit trasversale della roadmap — PR #1374–#1376

**Stato:** audit riproducibile; non modifica le PR originarie.  
**Classificazione:** risultati limitati al modello / correzioni necessarie / problemi aperti.

## Sintesi esecutiva

L'audit conferma alcuni risultati algebrici utili, ma restringe tre interpretazioni.

1. **Coordinate ciclopiche (#1374):** la corrispondenza delle etichette sinistra/destra è esattamente 1 perché lo script copia la stessa sequenza di etichette ciclopiche in entrambi i vettori. È una coerenza di coordinate *by construction*, non una verifica indipendente della fusione fisiologica nell'area di Panum.
2. **Sweep di lambda (#1374):** il codice moltiplica tutte le distanze dai centroidi di un campione per lo stesso scalare positivo (1+\lambda d_i). L'argmin non cambia. Quindi lo sweep non esplora un vero compromesso di Pareto.
3. **Zeckendorf (#1375):** il test riguarda soltanto 8 valori e parole di lunghezza massima 6. Un massimo di influenza di 6 posizioni è un limite finito del campione, non prova una propagazione illimitata. Inoltre, su un alfabeto finito di 8 zone, una tabella di 64 coppie definisce sempre un trasduttore finito; con etichette binarie di 3 bit, XOR è lettera-per-lettera.
4. **Metamerismo (#1376):** il risultato lineare è riproducibile: la matrice LMS modellata (3\times81) ha rango 3 e kernel di dimensione 78. La coppia costruita è nonnegativa e distinta, con risposte LMS uguali entro precisione numerica. Tuttavia, (3/81) è un rapporto di ranghi, non una frazione di informazione di Shannon. Lo script non dimostra che le immagini non conservino informazione cromatica LMS-derivata e non implementa un ideal observer calibrato.

## Esiti e classificazioni

| PR | Claim originario | Esito dell'audit | Stato corretto |
|---|---|---|---|
| #1374 | zone-match 1.000 | Identità di etichette per costruzione | **EXACT_IDENTITY**, non prova Panum |
| #1374 | Pareto in lambda | Fattore positivo comune alle distanze; argmin invariato | **BUG NELLO SWEEP** |
| #1374 | stabilità | Non testata nello script ciclopico | **OPEN** |
| #1374 | mappa zona→T | Non fornita | **OPEN** |
| #1375 | carry illimitato | Il test è su dominio finito 0–7 | **NO-GO NON DIMOSTRATO** |
| #1375 | automa finito per 8 zone | Lookup finito sempre possibile | **ESISTENZA TRIVIALE; canonicalità/settori OPEN** |
| #1376 | kernel LMS 78D | Rango 3 della matrice 3×81 | **EXACT_CERTIFICATE nel modello lineare** |
| #1376 | 3/81 informazione sopravvissuta | Rango/dimensione, non entropia | **INTERPRETAZIONE DA CORREGGERE** |
| #1376 | zero informazione cromatica nelle immagini | Non modellato; LMS può codificare cromaticità | **NON DIMOSTRATO** |
| #1376 | ideal observer | Manca modello di rumore e derivata parametrica calibrata | **OPEN** |

## La domanda corretta per l'automa

Per un insieme finito di 8 zone, l'esistenza di un trasduttore non è il problema: ogni operazione binaria su 8 simboli è una tabella finita. Per Q6, le etichette \(\mathbb F_2^3\times\mathbb F_2^3\) implementano XOR bit-per-bit.

Il problema non banale è uno dei seguenti, da scegliere esplicitamente:

- **Canonicalità:** la mappa geometrica zona→\(\mathbb F_2^3\) rispetta simmetrie e settori ANOVA?
- **Vincolo strutturale:** esiste un trasduttore con forma prescritta che preservi i 49 modi misti e gli altri settori?
- **Uniformità su dominio illimitato:** una relazione aritmetica Zeckendorf per interi arbitrari è riconoscibile da un unico trasduttore finito?

Il NO-GO di #1375 non risponde a queste domande nella loro forma generale.

## Correzione del budget spettrale

La frase difendibile è:

> Nel modello lineare adottato, 81 campioni spettrali vengono proiettati su tre risposte LMS. La mappa ha kernel di dimensione 78, quindi esistono spettri distinti (anche nonnegativi) con identiche risposte LMS. Il modello non consente di ricostruire univocamente lo spettro incidente; non implica però che l'immagine perda tutta l'informazione cromatica, perché le risposte LMS possono continuare a essere rappresentate nei canali dell'immagine.

Per chiamare la quantità un *information budget* occorre specificare distribuzione degli stimoli, rumore dei fotorecettori, rumore neurale, codifica dell'immagine e misura informativa (mutual information o Fisher information con covarianza del rumore). Per l'ideal observer serve inoltre una derivata rispetto a un parametro fisico esplicito, non una differenza finita non normalizzata.

## CI e riproducibilità

Al momento dell'audit, GitHub non restituiva workflow run pull_request per i tre head commit originari. Questo audit aggiunge uno script autonomo e un workflow CI dedicato; il suo esito va dichiarato soltanto dopo che GitHub avrà effettivamente eseguito il workflow.

## File generati

- scripts/audit_roadmap_crosscheck.py
- audits/ROADMAP_CROSS_AUDIT_1374_1376.json

La PR è un audit correttivo, non una modifica silenziosa alle PR #1374–#1376.
