# VPF/H8: audit esatto degli indicatori di tripletti

**Stato:** calcolo razionale riprodotto indipendentemente; non si dichiara eseguito lo script omonimo nel repository né una CI end-to-end.  
**Classificazione:** EXACT_CERTIFICATE per il test lineare dei 35 indicatori uniformi, sotto le definizioni e la convenzione di base qui fissate; OPEN per autovettori generali a supporto tre e per la provenienza dei dati A/B storici.

## 1. Oggetto del test

Si considera la riduzione sulle funzioni costanti sulle otto fibre della mappa
\[
A(u,v)=u+v\in\mathbb F_2^3.
\]
Sia \(P_8\in\{0,1\}^{64\times8}\) la matrice delle fibre, inclusa la fibra nulla, con
\[
P_8^TP_8=8I_8.
\]
Per i tre canali dell'operatore VPF, la restrizione al sottospazio delle funzioni costanti sulle fibre è
\[
H_8=2\lambda L_{Q_3}+8\mu\widehat{MM^T}
       +8\nu\widehat{L_7}.
\]
Qui \(L_{Q_3}\) è il Laplaciano del cubo sulle otto etichette; \(M\) è la matrice d'incidenza Fano sui sette punti non nulli; il cappello estende la matrice 7x7 a 8x8 aggiungendo una riga e colonna nulle per l'etichetta zero; \(L_7\) è il Laplaciano del ciclo \(C_7\), esteso nello stesso modo.

Questa formula è una compressione esatta sul sottospazio delle funzioni costanti sulle fibre. Non è lo spettro completo dell'operatore 64x64: gli altri 56 modi non sono analizzati in questo documento.

## 2. I 35 indicatori

Per \(T\subset\mathbb Z/7\mathbb Z\), \(|T|=3\), sia \(x_T\in\mathbb R^7\) il suo indicatore e
\[
y_T=(0,x_T)\in\mathbb R^8.
\]
Il test chiede quando \(y_T\) è un autovettore di \(H_8\). È necessario e sufficiente che le quattro coordinate fuori da \(T\) di \(H_8y_T\) siano nulle.

Per ogni T si costruisce quindi la matrice 4x3
\[
K_T=\left[
2\lambda L_{Q_3}y_T\;\middle|\;
8\mu\widehat{MM^T}y_T\;\middle|\;
8\nu\widehat{L_7}y_T
\right]_{\mathbb Z_8\setminus T},
\]
dove le righe sono ristrette alle coordinate esterne a T e le tre colonne sono i contributi dei tre canali. Il test esatto è
\[
K_T\begin{pmatrix}1\\1\\1\end{pmatrix}=0
\]
per i pesi fissati; per classificare i pesi che rendono possibile la cancellazione si considera il nucleo della matrice dei tre contributi, cioè \(\ker K_T\).

La riproduzione qui registrata ha usato aritmetica razionale esatta e riduzione di Gauss su \(\mathbb Q\), non tolleranze floating-point.

## 3. Risultato dei ranghi

Sulle 35 triple si ottiene la distribuzione:
| Rango di \(K_T\) | Numero di triple |
|---:|---:|
| 2 | 7 |
| 3 | 28 |

I sette casi di rango 2 sono
\[
014,\;034,\;036,\;125,\;145,\;236,\;256.
\]
Sono esattamente l'orbita Singer del rappresentante 014. Per tutti questi casi, un generatore del nucleo è proporzionale a
\[
(0,1,3).
\]
I rimanenti 28 casi hanno rango 3 e quindi nucleo nullo.

Ne segue che, per i sette casi di rango 2, la cancellazione esterna può avvenire soltanto se il vettore dei pesi dei tre canali è proporzionale a \((0,1,3)\). In particolare richiede \(\lambda=0\). Per i 28 casi di rango 3 non esiste alcuna combinazione non nulla dei tre contributi che annulli tutte le coordinate esterne.

**Conclusione:** se \(\lambda>0\), nessuno dei 35 indicatori uniformi \(y_T\) è un autovettore di \(H_8\), indipendentemente da \(\mu,\nu\). La conclusione è limitata a questi 35 indicatori: non esclude autovettori con supporto di tre coordinate e coefficienti non uniformi, né altri tipi di autovettori.

## 4. Contesto Singer/Fano

Le 35 triple si dividono in cinque orbite del gruppo ciclico di Singer, tutte di cardinalità 7. Con la numerazione \(p_k=\alpha^k\) in \(\mathbb F_8\), i rappresentanti sono
\[
012,\;013,\;014,\;015,\;024.
\]
Solo l'orbita di 013 è costituita da rette Fano; le altre quattro orbite sono non-Fano. L'orbita dei sette casi di rango 2 è quella di 014, quindi è non-Fano.

Il termine quadratico Fano non distingue i 35 indicatori:
\[
MM^T=2I+J,\qquad x_T^TMM^Tx_T=15
\]
per ogni tripla T. Per riconoscere l'incidenza delle rette occorre un dato cubico, per esempio
\[
F(x)=\sum_{\{i,j,k\}\in\mathcal L}x_ix_jx_k,
\]
dove \(\mathcal L\) è l'insieme delle sette rette. Per gli indicatori, \(F(x_T)=1\) esattamente sulle rette Fano e vale 0 sulle triple non-Fano.

## 5. Interpretazione e limiti

1. Il risultato è un test di autovettorialità degli indicatori uniformi, non una diagonalizzazione di \(H_8\).
2. La riduzione 8x8 riguarda il sottospazio delle funzioni costanti sulle fibre; restano 56 modi nello spazio originario a 64 stati.
3. Il canale cubico dipende dalla base \(\mathbb F_2^3\). Il lift Singer non conserva in generale l'adiacenza cubica; per \(\lambda>0\), questa è la fonte dell'anisotropia rispetto a Singer.
4. Il risultato non identifica automaticamente due sottospazi reali tridimensionali A/B con le componenti complesse tridimensionali di \(PSL(2,7)\). La rappresentazione reale naturale sui sette punti non nulli è \(\mathbf1\oplus V_6\), con \(V_6\) irriducibile reale di dimensione 6; la sua decomposizione in due sottospazi di dimensione 3 non è canonica né necessariamente invariante.
5. Le matrici A/B storiche non sono certificate da questo audit. Un documento precedente include un percorso di fallback che genera matrici sintetiche quando mancano gli array sorgente. Senza gli array primari e la loro provenienza, gli spettri A/B vanno etichettati **UNVERIFIED**, non usati come evidenza fisica o rappresentativa.

## 6. Prossimi test necessari

- Diagonalizzare esattamente o numericamente \(H_8\) per famiglie di pesi, classificando molteplicità e autospazi, non soltanto indicatori.
- Estendere il controllo ai 56 modi ortogonali al sottospazio costante sulle fibre.
- Per i vettori a supporto tre non uniformi, imporre il sistema completo \(H_8y=\rho y\) e classificare le soluzioni senza assumere coefficienti uguali.
- Recuperare e fissare gli array primari A/B, hash, generatore e passaggi di proiezione prima di ripetere i test di rappresentazione.

## 7. Stato epistemico

| Affermazione | Stato |
|---|---|
| Formula di compressione \(H_8\) dalle identità di fibra dichiarate | PROVED sotto le definizioni del modello |
| Rango 2 per esattamente 7 indicatori e rango 3 per gli altri 28 | EXACT_CERTIFICATE, calcolo razionale riprodotto indipendentemente |
| Nucleo proporzionale a \((0,1,3)\) nei sette casi | EXACT_CERTIFICATE |
| Nessun indicatore uniforme è autovettore se \(\lambda>0\) | EXACT_CERTIFICATE |
| Assenza di ogni autovettore a supporto tre | OPEN |
| Spettro completo 64x64 | OPEN |
| Identificazione dei sottospazi A/B con rappresentazioni di \(PSL(2,7)\) | OPEN |
| Provenienza primaria e certificazione dei dati A/B storici | UNVERIFIED |
