# Dossier 22 — Cubo, stella tetraedrica (Merkaba), esagono e bipiramide: relazioni esatte e limiti

**Progetto:** Q6 / fibratura Fano su B7  
**Stato:** NOTA MATEMATICA — risultati combinatori esatti; nessuna identificazione fisica o topologica non dimostrata.  
**Dipendenze concettuali:** Dossier 21 (fibratura Fano su B7); audit Q6/B7 primale-duale.

## 1. Scopo e correzione della premessa

La frase «ruotando un cubo ottengo una Merkaba» va precisata.

Una rotazione rigida del cubo conserva il suo tipo combinatorio: 8 vertici, 12 spigoli e 6 facce quadrate. Non lo trasforma in un composto di due tetraedri. La stella tetraedrica, detta anche *stella octangula* o Merkaba in alcune convenzioni geometriche, si ottiene invece prendendo gli stessi 8 vertici del cubo e cambiando la relazione di adiacenza: i vertici si separano nelle due classi di parità e ciascuna classe forma un tetraedro regolare.

Quindi il legame cubo–Merkaba è esatto come **configurazione degli stessi otto vertici**, non come rotazione del solido.

## 2. Modello coordinato del cubo e della stella tetraedrica

Sia
\[
C=\{(x_1,x_2,x_3):x_i\in\{-1,+1\}\}.
\]
Il cubo ha 8 vertici. Definiamo la parità
\[
\epsilon(x)=x_1x_2x_3\in\{-1,+1\}.
\]
Le due classi
\[
T_+=\{x\in C:\epsilon(x)=+1\},\qquad
T_-=\{x\in C:\epsilon(x)=-1\}
\]
contengono 4 vertici ciascuna. In ciascuna classe, ogni coppia di vertici differisce in due coordinate; la distanza euclidea è quindi \(2\sqrt2\), e ciascuna classe è un tetraedro regolare. I due tetraedri sono congruenti, hanno lo stesso centro e sono interpenetrati.

Le 6 coppie di vertici di ciascun tetraedro sono le diagonali di sei facce del cubo. I due tetraedri hanno complessivamente 12 spigoli distinti: sono le 12 diagonali delle facce quadrate del cubo. Non sono gli 12 spigoli del cubo.

**Conclusione esatta:** il cubo fornisce il supporto a 8 vertici della stella tetraedrica; la Merkaba è una nuova struttura di spigoli sullo stesso insieme di vertici.

## 3. Da dove viene l'esagono

Consideriamo la proiezione ortogonale lungo una diagonale principale del cubo, per esempio la direzione \(u=(1,1,1)\). I due vertici \((1,1,1)\) e \((-1,-1,-1)\) si proiettano nel centro della sezione; gli altri sei vertici si proiettano sui sei vertici di un esagono regolare.

La proiezione ha dunque:
- sei punti distinti sul contorno esagonale;
- un punto centrale, immagine dei due estremi della diagonale principale.

Questa è una proiezione, non una trasformazione del cubo in un esagono: la proiezione perde informazione e identifica due vertici distinti.

## 4. Relazione con la bipiramide esagonale

La bipiramide esagonale astratta ha:
\[
V=8,\qquad E=18,\qquad F=12.
\]
I suoi vertici sono sei vertici equatoriali e due apici; ogni apice è connesso a tutti i sei vertici equatoriali, e questi ultimi formano un ciclo esagonale.

Il cubo e la bipiramide esagonale hanno quindi lo stesso numero di vertici (8) e di facce triangolari nella bipiramide (12), ma **non** lo stesso grafo di spigoli:
- cubo: \((V,E,F)=(8,12,6)\), con facce quadrate;
- bipiramide esagonale: \((V,E,F)=(8,18,12)\), con facce triangolari.

La proiezione assiale del cubo produce un esagono come contorno, ma non dimostra che il cubo sia una bipiramide esagonale. Per ottenere la bipiramide occorre specificare una nuova struttura d'incidenza (sei lati equatoriali e dodici spigoli apice-equatore). Il fatto che i numeri dei vertici coincidano non basta.

La stella tetraedrica e la bipiramide esagonale sono dunque due strutture differenti che possono essere costruite sullo stesso numero di vertici, ma non sono identiche né per facce né per spigoli.

## 5. Tabella comparativa

| Oggetto | Vertici | Spigoli | Facce | Dato caratteristico |
|---|---:|---:|---:|---|
| Cubo | 8 | 12 | 6 quadrati | grafo cubico |
| Tetraedro | 4 | 6 | 4 triangoli | simplesso 3D |
| Stella tetraedrica (come composto) | 8 | 12 diagonali di faccia | 8 facce tetraedriche, contando i due tetraedri | due tetraedri interpenetrati |
| Bipiramide esagonale | 8 | 18 | 12 triangoli | ciclo equatoriale C6 e due apici |

Per la stella tetraedrica, il conteggio delle facce si riferisce ai due tetraedri considerati separatamente; non è il conteggio delle facce della loro unione come poliedro convesso. Il suo inviluppo convesso è il cubo.

## 6. Il possibile ponte verso B7

La bipiramide eptagonale B7 ha 9 vertici (7 equatoriali e 2 apici), 21 spigoli e 14 facce triangolari:
\[
(V,E,F)=(9,21,14),\qquad V-E+F=2.
\]
La bipiramide esagonale e B7 appartengono alla stessa famiglia combinatoria:
\[
B_n:\quad (V,E,F)=(n+2,3n,2n).
\]
Il passaggio da esagono a eptagono non è una rotazione: è il cambio del numero di vertici del ciclo equatoriale da 6 a 7.

Il ponte rigoroso possibile è quindi:
1. usare la stella tetraedrica per studiare una decomposizione/parità dei vertici del cubo;
2. usare la proiezione assiale per individuare una configurazione esagonale di sei punti;
3. definire separatamente la bipiramide esagonale tramite il suo grafo d'incidenza;
4. passare alla famiglia \(B_n\) e in particolare a \(B_7\), esplicitando la modifica \(6\to7\);
5. studiare un'immersione o una mappa d'incidenza da B7 nel complesso Q6, senza identificarli.

## 7. Collegamento con Q6: cosa è lecito affermare

Il grafo del 6-cubo Q6 ha \(2^6=64\) vertici e \(6\cdot2^5=192\) spigoli. Una bipiramide B7 ha 9 vertici e 21 spigoli. Non possono essere lo stesso grafo.

È invece sensato cercare:
- un'immersione di B7 nel grafo o in uno scheletro di Q6;
- un'applicazione sui vertici che preservi un insieme dichiarato di incidenze;
- un'azione di simmetria che rispetti la partizione equatoriale/apicale;
- una fibratura o un quoziente, con fibre e mappe esplicitamente definite.

Ogni proposta deve specificare dominio, codominio, mappa sui vertici, comportamento sugli spigoli e proprietà preservate. La sola corrispondenza numerica tra 8 vertici del cubo/Merkaba e 8 vertici della bipiramide esagonale non costituisce un'immersione.

## 8. Prossimi audit proposti

**Audit A — coordinatizzazione esatta.** Generare i due tetraedri \(T_+,T_-\), verificare distanze, incidenze e che l'inviluppo convesso sia il cubo.

**Audit B — proiezione.** Costruire la proiezione ortogonale lungo \((1,1,1)\), verificare esattamente le sei immagini esterne e la coincidenza centrale dei due apici.

**Audit C — confronto di grafi.** Costruire i grafi di cubo, stella tetraedrica e bipiramide esagonale; confrontare sequenze dei gradi e invarianti di grafo. Questo impedisce di confondere uguaglianza del numero di vertici con isomorfismo.

**Audit D — famiglia B_n.** Costruire la matrice d'incidenza della bipiramide \(B_n\), verificare i conteggi \((n+2,3n,2n)\) e specializzare a \(n=7\).

**Audit E — immersione in Q6.** Solo dopo gli audit precedenti, cercare una mappa in Q6 e verificarne in modo macchina-controllabile le proprietà dichiarate. Non si presume in partenza che esista un'immersione indotta o che sia canonica.

## 9. Stato epistemico

- **PROVED (combinatorio/geometrico esatto):** partizione degli 8 vertici del cubo in due tetraedri regolari; 12 diagonali di faccia; proiezione assiale con sei immagini esterne e un'immagine centrale doppia; conteggi della bipiramide esagonale e di B7.
- **OPEN:** una trasformazione canonica cubo/Merkaba → bipiramide esagonale che preservi una struttura d'incidenza; un'immersione canonica B7 → Q6 derivata da questa costruzione.
- **NON AFFERMATO:** che una rotazione rigida trasformi il cubo in Merkaba; che cubo e bipiramide esagonale siano lo stesso poliedro; che la somiglianza visiva dimostri un'identità fisica o una derivazione di Q6.

**Conclusione.** Il collegamento che vale la pena sviluppare non è «il cubo ruota e diventa Merkaba», bensì: *gli otto vertici del cubo supportano sia il composto di due tetraedri sia, dopo una diversa scelta d'incidenza, una struttura bipiramidale; la proiezione lungo una diagonale principale mette in evidenza un esagono*. Il passaggio da questa osservazione a B7 e Q6 richiede mappe esplicite e audit separati.
