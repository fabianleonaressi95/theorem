# Audit 25 — Modi Fibonacci/non-Fibonacci a raggio controllato

## Obiettivo

Verificare se l'eventuale differenza spettrale F/N sopravvive quando i due insiemi di ordini angolari vengono misurati sugli stessi gusci, invece di associare gli indici F e N a raggi differenti.

Questo è un test sintetico di una possibile codifica, non un modello fisiologico né una prova che la visione umana utilizzi Zeckendorf.

## Protocollo

- Fissazione \(F=(0,0,4)\).
- Gusci comuni: \(\rho=0.1,\ldots,1.3\), per entrambi i gruppi.
- Modi Fibonacci: \(m\in\{1,2,3,5,8,13\}\).
- Modi non-Fibonacci: \(m\in\{4,6,7,9,10,11,12\}\).
- Sei semi, tre aperture (15°, 25°, 35°), tre baseline binoculari (0.25, 0.50, 0.75).
- 512 direzioni per guscio; lo stesso campione direzionale è usato per entrambi gli occhi e per tutti i gusci, a parità di seme e apertura.
- Proiezione pinhole individuale; inversione retinica ideale di 180° applicata a entrambi i piani immagine.
- Coefficienti Fourier-Bessel per \(m=1,\ldots,13\) e frequenze radiali \(k=0,3,\ldots,30\).
- Disparità geometrica RMS calcolata separatamente e stratificata per baseline.

Il protocollo produce 702 configurazioni seed × apertura × baseline × guscio.

## Risultati

### Controlli algebrici e numerici

- Errore massimo della parità retinica a singolo occhio: \(5.59\times10^{-17}\).
- Errore massimo dell'invarianza dello spettro incrociato sotto inversione comune dei due occhi: \(1.40\times10^{-17}\).
- Disparità geometrica RMS media: 0.00865, 0.01727 e 0.02580 rispettivamente per baseline 0.25, 0.50 e 0.75.

Le identità verificate sono:
\[
b_m(-x,-y)=(-1)^m b_m(x,y),
\]
\[
[(-1)^m b_{L,m}]\overline{[(-1)^m b_{R,m}]}
=b_{L,m}\overline{b_{R,m}}.
\]

### Il risultato grezzo è confuso dall'ordine angolare

Energia media per modo, aggregata sulle configurazioni:

| \(m\) | Energia media |
|---:|---:|
| 1 | \(5.1171\times10^{-4}\) |
| 2 | \(1.4325\times10^{-7}\) |
| 3 | \(9.0712\times10^{-9}\) |
| 4 | \(5.6617\times10^{-10}\) |
| 5 | \(3.3485\times10^{-11}\) |
| 6 | \(2.6159\times10^{-13}\) |
| 7 | \(3.5754\times10^{-15}\) |
| 8 | \(2.3282\times10^{-17}\) |
| 9 | \(7.4279\times10^{-20}\) |
| 10 | \(1.1373\times10^{-22}\) |
| 11 | \(9.6722\times10^{-25}\) |
| 12 | \(3.6070\times10^{-27}\) |
| 13 | \(4.4808\times10^{-30}\) |

La media grezza F/N risulta rispettivamente \(8.5310\times10^{-5}\) e \(8.0919\times10^{-11}\). Il rapporto, molto grande, **non è una prova Fibonacci**: l'energia decade drasticamente con l'ordine \(m\), e il gruppo F contiene più ordini bassi. Il confronto non aggiustato è quindi dominato dalla risposta in funzione di \(m\).

Anche la permutazione grezza delle etichette (coda bilaterale 0.0325) riflette questa confusione e non va interpretata come evidenza di una preferenza.

### Controllo esplorativo della tendenza in \(m\)

È stata adattata una retta a \(\log_{10} E(m)\) in funzione di \(m\), e confrontata la media dei residui F con quella dei residui non-F. La differenza F−N dei residui è \(-0.6040\); la permutazione delle etichette sui residui dà frazione di coda bilaterale 0.2418 (20.000 permutazioni).

Quindi, **dopo questo controllo esplorativo, non emerge una deviazione F/N statisticamente distinguibile**. La correzione lineare è solo diagnostica: 13 ordini sono pochi per modellare con affidabilità la forma della legge spettrale e non autorizzano una conclusione universale.

Il bootstrap sui sei semi restituisce un intervallo positivo per la differenza grezza, ma eredita la stessa dipendenza dall'ordine \(m\); non corregge il confondimento e non deve essere usato come evidenza di preferenza Fibonacci.

## Conseguenza per Q6

La pipeline corretta resta:
\[
\text{guscio comune}
\rightarrow \text{proiezione binoculare}
\rightarrow \text{inversione retinica}
\rightarrow \text{Fourier--Bessel}
\rightarrow \text{controllo della dipendenza da }m
\rightarrow \text{eventuale codifica Q6}.
\]

La codifica Q6 non viene anticipata rispetto allo spettro. Questo audit non definisce ancora una mappa canonica \(m\mapsto Q6\).

## Stato epistemico

| Affermazione | Stato |
|---|---|
| Parità retinica ideale | **EXACT** identità; **NUMERIC** controllo |
| Invarianza dello spettro incrociato sotto inversione comune | **EXACT** identità; **NUMERIC** controllo |
| Proiezione e confronto a gusci appaiati | **NUMERIC** sintetico |
| Disparità geometrica per baseline | **NUMERIC** sintetico |
| Preferenza Fibonacci dopo controllo dell'ordine | **NON RILEVATA** in questo test esplorativo |
| Codifica visiva fisiologica Zeckendorf | **OPEN** |
| Quantizzatore spettrale canonico verso Q6 | **OPEN** |

## Riproduzione

Richiede Python, NumPy e SciPy:

\`python3 scripts/audit_q6_matched_radius_fibonacci_modes.py\`

Il comando genera \`audits/Q6_MATCHED_RADIUS_FIBONACCI_MODES.json\`.
