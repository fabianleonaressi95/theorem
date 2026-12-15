# Ponte geometria stereo–Q6–Zeckendorf: classi Fibonacci e non-Fibonacci

## Scopo e distinzione dei livelli

Si parte dal modello continuo già fissato nella nota 19: due centri oculari
\(O_L,O_R\), punto esterno di fissazione \(F\), proiezioni calibrate
\(\pi_L,\pi_R\), triangolazione e frame comune. La quantizzazione per occhio
produce etichette \(a_L,a_R\in\mathbb Z/8\mathbb Z\); dopo la traslazione
ciclica rispetto alle etichette di fissazione, \(F\mapsto(0,0)\).

Il ponte da testare è

\[
P\longmapsto (\pi_L(P),\pi_R(P))
\longmapsto (\delta_L(P),\delta_R(P))
\longmapsto (a_L(P),a_R(P))
\longmapsto (n_L,n_R).
\]

La triangolazione usa le proiezioni continue calibrate; la classificazione
Fibonacci/non-Fibonacci agisce invece sugli indici discreti. La seconda non
deve essere confusa con la prima.

## Partizione di indici già adottata

La partizione finita 1–13 è

\[
G_F=\{1,2,3,5,8,13\},\qquad
G_N=\{4,6,7,9,10,11,12\}.
\]

Qui \(G_F\) contiene i numeri di Fibonacci nell'intervallo 1–13 secondo la
sequenza \(1,2,3,5,8,13\); \(G_N\) contiene gli altri sette interi.
Le cardinalità sono esattamente 6 e 7. La fissazione geometrica \(F\) è
un riferimento esterno, non un tredicesimo/decimoquarto elemento di questi
gruppi.

## Candidato esplicito per le otto zone oculari

Per rendere testabile il collegamento senza inventare una corrispondenza
nascosta, si dichiara la convenzione

\[
n(a)=a+1,\qquad a\in\{0,1,\ldots,7\}.
\]

La rietichettatura precedente garantisce che la fissazione abbia \(a=0\),
quindi \(n(F)=1\). Limitando la partizione 1–13 alle otto etichette
disponibili si ottiene:

- Fibonacci: \(n\in\{1,2,3,5,8\}\), cinque etichette;
- non-Fibonacci: \(n\in\{4,6,7\}\), tre etichette.

La partizione completa 1–13 non è però esaurita dal singolo canale oculare:
gli indici 9–13 non hanno un'etichetta fra le otto zone. Il passaggio
\(a\mapsto a+1\) è una convenzione di codifica candidata, non un teorema
della stereopsi né una calibrazione fisiologica.

## Conseguenza combinatoria sul prodotto Q6

Con la medesima convenzione per entrambi gli occhi, i 64 stati ordinati
\((a_L,a_R)\in T\times T\) si ripartiscono in:

| Classe | Cardinalità |
|---|---:|
| Fibonacci × Fibonacci | 25 |
| Fibonacci × non-Fibonacci | 15 |
| non-Fibonacci × Fibonacci | 15 |
| non-Fibonacci × non-Fibonacci | 9 |
| Totale | 64 |

È una conseguenza esatta della mappa d'indici dichiarata (5+3 per ciascun
occhio), non una statistica della scena e non una legge sulla distribuzione
dei punti nello spazio.

## Rapporto con 1+7+7+49 e con 6×7

Questa partizione 25+15+15+9 non coincide con la decomposizione ANOVA
\(1+7+7+49\). La prima classifica le etichette per appartenenza a una
sequenza numerica; la seconda separa riferimento, deviazione del canale
sinistro, deviazione del canale destro e interazione nel prodotto degli
spazi di funzioni. Sono due decomposizioni diverse dello stesso insieme
di 64 stati.

Analogamente, \(|G_F|\cdot|G_N|=6\cdot7=42\) è il numero di coppie
ordinate con un indice nel gruppo Fibonacci 1–13 e uno nel gruppo
non-Fibonacci 1–13. Non è automaticamente il numero di stati Q6 misti:
Q6 ha 64 coppie di etichette oculari, mentre 42 conta coppie fra due
famiglie di indici di cardinalità 6 e 7. Un'identificazione fra i due
insiemi richiede una mappa aggiuntiva esplicita.

## Test geometrico richiesto

Per ogni punto sintetico o misurato \(P\):

1. calcolare le due proiezioni calibrate e le deviazioni dalla fissazione;
2. applicare la quantizzazione oculare già dichiarata;
3. sottrarre le etichette di fissazione modulo 8;
4. porre \(n_L=a_L+1\), \(n_R=a_R+1\);
5. assegnare la classe di ciascun canale e la classe ordinata della coppia;
6. incrociare tali classi con l'ottante geometrico di \(P-F\).

L'incrocio deve essere una tabella di contingenza ottante × classe Q6.
Non si deve supporre una funzione ottante→classe: gli audit precedenti
mostrano che un singolo ottante contiene più coppie Q6.

## Stato epistemico

- **EXACT (combinatorio, condizionato alla convenzione \(n=a+1\)):**
  5+3 etichette per occhio e 25+15+15+9=64 stati Q6.
- **EXACT (partizione finita 1–13):** \(|G_F|=6\), \(|G_N|=7\),
  \(|G_F\times G_N|=42\).
- **NUMERIC (da eseguire sul campione geometrico):** frequenze osservate
  delle quattro classi, tabella ottante × classe e stabilità al variare
  delle soglie.
- **OPEN:** giustificazione geometrica/fisiologica della codifica
  \(n=a+1\), estensione delle otto zone agli indici 9–13, relazione
  canonica tra il prodotto 6×7 e Q6, e calibrazione sperimentale.

Non si conclude che la natura o la visione siano governate dalla sequenza
di Fibonacci. Si conclude soltanto che esiste una codifica candidata,
esplicita e falsificabile, il cui esito geometrico deve essere misurato.


## Replay numerico sul campione geometrico seed 31

È stato aggiunto lo script
`scripts/audit_q6_zeckendorf_partition.py`, che riusa la stessa scena
sintetica da 20.000 punti, la stessa quantizzazione angolare e la
rietichettatura rispetto alla fissazione. Con la convenzione \(n=a+1\)
si ottiene:

| Classe ordinata | Punti | Frequenza |
|---|---:|---:|
| FF | 7.215 | 36,075% |
| FN | 2.073 | 10,365% |
| NF | 1.791 | 8,955% |
| NN | 8.921 | 44,605% |
| Totale | 20.000 | 100% |

Il campione raggiunge 63/64 stati Q6; lo stato relativo mancante è
\((5,6)\), che appartiene alla classe NN con questa codifica.

La tabella ottante × classe mostra che nessuno degli otto ottanti è
identificato da una sola classe: in ciascun ottante compaiono almeno due
classi. La distribuzione osservata è quindi non uniforme rispetto alle
64 coppie teoriche e dipende dalla scena sintetica, dalle soglie della
quantizzazione e dalla convenzione d'indici.

Riproduzione:

```bash
python3 scripts/audit_q6_zeckendorf_partition.py
```

L'output previsto è `audits/Q6_ZECKENDORF_PARTITION.json`.
