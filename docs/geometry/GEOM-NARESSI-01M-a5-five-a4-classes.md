# GEOM-NARESSI-01M — Le cinque classi (A_4) e l’azione di (A_5) sollevata a (2I)

## Obiettivo

Costruire, a partire dal modello quaternionico esatto T035 del gruppo binario icosaedrico (2I), l’azione di grado cinque del quoziente (A_5=2I/\{\pm1\}).

La costruzione non identifica i cinque oggetti con cinque vertici del 600-celle: sono cinque sottogruppi distinti.

## Costruzione

Sia (2I\subset\mathbb H^\times) il gruppo dei 120 quaternioni unitari del 600-celle, definiti su (\mathbb Q(\sqrt5)).

Consideriamo il sottogruppo (2T) dei 24 quaternioni di Hurwitz:
- gli otto elementi (\pm1,\pm i,\pm j,\pm k);
- i sedici elementi ( (\pm1\pm i\pm j\pm k)/2).

Nel modello T035 questi 24 elementi appartengono a (2I). La chiusura è verificata con prodotti quaternionici esatti.

Coniugando (2T) mediante tutti gli elementi di (2I), l’audit trova esattamente cinque sottogruppi distinti:
\[
\mathcal T=\{g(2T)g^{-1}:g\in2I\},\qquad |\mathcal T|=5.
\]

La coniugazione induce un omomorfismo
\[
\rho:2I\longrightarrow S(\mathcal T)\cong S_5.
\]
Il nucleo calcolato esattamente è (\{+1,-1\}), mentre l’immagine ha ordine 60 ed è contenuta in (A_5). Pertanto
\[
\operatorname{im}\rho\cong 2I/\{\pm1\}\cong A_5.
\]

Questa è l’azione fedele di (A_5) sui cinque sottogruppi (A_4=2T/\{\pm1\}), ossia sui cinque stabilizzatori dei punti nella rappresentazione naturale di grado cinque.

## Certificato computazionale

`audits/t037_a5_five_a4_classes.py` riutilizza il modello esatto T035 e verifica:
1. appartenenza dei 24 elementi di Hurwitz a (2I);
2. chiusura del sottogruppo (2T) sui (24^2) prodotti;
3. enumerazione dei cinque coniugati distinti;
4. azione per coniugio su tutti e cinque;
5. ordine 60 dell’immagine e ordine 2 del nucleo;
6. parità pari di tutte le permutazioni indotte.

Tutta l’aritmetica di gruppo avviene in (\mathbb Q(\sqrt5)), senza approssimazioni floating-point.

## Distinzioni geometriche

- **600-celle:** 120 vertici, rappresentati dagli elementi di (2I).
- **(2I):** gruppo binario di ordine 120 che agisce per moltiplicazione quaternionica.
- **(A_5):** quoziente centrale di ordine 60, gruppo delle rotazioni icosaedriche.
- **Cinque classi:** cinque sottogruppi coniugati (2T\leq2I), o i loro quozienti (A_4\leq A_5). Non sono cinque vertici né cinque classi di coniugio di elementi.

## Stato epistemico

**EXACT_CERTIFICATE** per la costruzione del sottogruppo di Hurwitz, i cinque coniugati e l’azione (A_5\curvearrowright\{1,2,3,4,5\}), subordinatamente al superamento del workflow CI.

**OPEN** per eventuali identificazioni ulteriori con strutture combinatorie specifiche del 600-celle (celle, assi o simplici) non dimostrate da questo audit.

## Riproducibilità

Eseguire:
```bash
python audits/t037_a5_five_a4_classes.py
```

Il workflow dedicato esegue il test in CI. Questa PR resta separata dalla PR #2038 e non viene merged.
