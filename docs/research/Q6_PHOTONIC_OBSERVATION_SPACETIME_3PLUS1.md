# Osservazione fotonica del pallone in spaziotempo 3+1

**Stato:** OPEN — formalizzazione cinematica e schema sperimentale; nessuna identificazione fisica fra Q6 e fotoni è assunta.

## 1. Quattro coordinate, non quattro momenti statistici

Il termine 3+1 indica le coordinate di un evento nello spaziotempo:
\[
X^\mu=(ct,x,y,z),\qquad \mu=0,1,2,3.
\]
Con convenzione metrica \((-+++ )\):
\[
ds^2=-c^2dt^2+dx^2+dy^2+dz^2.
\]
I tre termini spaziali e quello temporale sono coordinate di un unico evento. Non sono il primo, secondo, terzo e quarto momento statistico.

La linea d'universo del centro del pallone è \(X_b^\mu(\tau)\); quella del giocatore \(i\) è \(X_i^\mu(\tau_i)\). La luce che porta l'informazione visiva viaggia lungo traiettorie nulle, idealmente \(ds^2=0\). L'evento del pallone che raggiunge l'occhio appartiene al cono di luce passato dell'evento di ricezione.

## 2. Dal pallone alla risposta retinica

La superficie del pallone riflette e diffonde la luce incidente. L'osservabile ottico appropriato è una distribuzione spettrale e direzionale, ad esempio la radiance
\[
L_\lambda(\mathbf x,\mathbf n,t),
\]
dove \(\lambda\) è la lunghezza d'onda, \(\mathbf x\) la posizione dell'immagine retinica e \(\mathbf n\) la direzione di propagazione.

Per una classe di coni \(k\), una risposta media idealizzata è
\[
C_k(\mathbf x,t)=\int L_\lambda(\mathbf x,\mathbf n,t)
S_k(\lambda)\,d\lambda\,d\mathbf n,
\]
a fattori geometrici e di efficienza del sistema ottico da specificare. Le classi L, M e S hanno sensibilità spettrali sovrapposte; non sono tre canali RGB perfetti. I bastoncelli contribuiscono soprattutto in condizioni di bassa illuminazione.

La quantizzazione riguarda gli scambi di energia e le statistiche di rivelazione dei fotoni, con
\[
E_\gamma=h\nu=\frac{hc}{\lambda}.
\]
Il colore bianco è una risposta percettiva che può essere prodotta da spettri diversi; il nero corrisponde a luminanza molto bassa rispetto all'adattamento e allo sfondo, non necessariamente a zero fotoni.

## 3. Osservatori e frequenza misurata

In relatività, la frequenza misurata dipende dal quadr impulso del fotone \(k^\mu\) e dalla quadrivelocità dell'osservatore \(u^\mu\). Con convenzioni coerenti e \(c=1\), essa è proporzionale a
\[
\omega_{\rm obs}=-k_\mu u^\mu.
\]
Quindi due giocatori in moto relativo possono misurare frequenze differenti per lo stesso fascio (effetto Doppler). Nel caso calcistico ordinario la correzione è piccola, ma il formalismo rende esplicito che l'osservazione dipende dalla linea d'universo dell'osservatore.

## 4. Tre livelli del modello

1. **Geometrico-relativistico:** \(X_b^\mu\), \(X_i^\mu\), coni di luce e relazioni causali.
2. **Ottico-fotonico:** radiance spettrale, riflettanza della superficie, conteggi e statistiche di rivelazione.
3. **Neuropercettivo:** risposte dei fotorecettori e trasformazione neurale in posizione, contrasto, colore e movimento percepiti.

Schema:
\[
X_b^\mu\longrightarrow L_\lambda
\longrightarrow \text{rivelazione fotonica}
\longrightarrow (C_L,C_M,C_S,\text{bastoncelli})
\longrightarrow O_i.
\]
È uno schema causale da rendere quantitativo; non significa che il pallone emetta fotoni propri né che ogni fotone contenga un'etichetta semantica.

## 5. Collegamento con Q6: conservare la distinzione

La decomposizione
\[
64=1+7+7+49
\]
resta la partizione combinatoria Q6: riferimento, due settori da sette e 49 stati misti. Non è la decomposizione dello spaziotempo in 3+1 e non rappresenta automaticamente 64 stati fotonici.

Una possibile ricerca consiste nel definire una codifica
\[
\Phi:(X_b^\mu,X_i^\mu,L_\lambda,\text{stato retinico})
\longrightarrow \Psi\in\mathbb R^{64},
\]
specificando:
- dominio e unità delle variabili;
- regola di codifica e invarianze richieste;
- come i 49 modi misti rappresentano interazioni fra famiglie di variabili;
- criterio di ricostruzione e perdita d'informazione;
- confronto predittivo con una baseline ottica e cinematica senza Q6.

Finché questa mappa non è costruita e validata, il collegamento è **OPEN**.

## 6. Osservabili e test

Per ciascun osservatore si possono stimare:
- posizione retinica del pallone nel tempo;
- flusso fotonico atteso per intervalli spettrali e regioni retiniche;
- contrasto rispetto allo sfondo;
- risposte dei canali L/M/S e dei bastoncelli;
- errore di discriminazione di posizione, direzione e rotazione.

Il semplice \(\Delta N_i(t)\) è un primo indicatore ma non basta: i conteggi vanno indicizzati almeno per regione retinica e banda spettrale, con rumore fotonico, efficienza di rivelazione e soglia percettiva esplicitati.

La legge gradiente–baricentro
\[
\frac{d\mathbf c}{d\tau}=\Sigma\mathbf g
\]
può essere testata sul baricentro di una distribuzione percettiva definita operativamente. La covarianza \(\Sigma\) e il gradiente \(\mathbf g\) devono appartenere allo stesso spazio di variabili e avere definizioni e unità compatibili. Non si assume che la legge descriva già la fisiologia visiva.

## 7. Stato epistemico

- **PROVED:** definizione cinematica 3+1 e condizione nulla per la propagazione ideale della luce in Minkowski.
- **ESTABLISHED PHYSICS:** quantizzazione dell'energia elettromagnetica e risposte spettrali dei fotorecettori.
- **OPEN:** codifica ottica Q6, interpretazione fisica dei 49 modi, legame quantitativo con il baricentro percettivo e validazione sui dati.

La tesi di lavoro è che la traiettoria relativistica del pallone determina, insieme a illuminazione e riflettanza, il segnale ottico ricevuto da ciascun osservatore; il sistema visivo ne ricostruisce una traiettoria percettiva. Q6 può essere proposto come codifica discreta solo dopo averne definito e verificato la mappa.
