# Q6 — ostruzione per il numero di spigoli in un complesso affine Singer-invariante

**Stato:** EXACT_COMBINATORIAL (dimostrazione per conteggio di orbite).  
**Ambito:** azione affine generata dalle traslazioni di \\(\\mathbb F_2^6\\), da \\(GL(3,2)\\times GL(3,2)\\) e dallo scambio dei due blocchi.  
**Non è** un'ostruzione a ogni possibile azione Singer su un complesso con 64 vertici: riguarda precisamente l'azione affine completa qui dichiarata.

## 1. Azione e tipi di differenza

Poniamo
\\[
X=V\\oplus V,\\qquad V=\\mathbb F_2^3,\\qquad |X|=64.
\\]
Il gruppo affine contiene tutte le traslazioni (t_z(x)=x+z), le trasformazioni
\\[
(x,y)\\longmapsto (Ax,By),\\qquad A,B\\in GL(3,2),
\\]
e lo scambio dei blocchi. Per una coppia distinta non ordinata \\({p,q\\}), la differenza (d=p-q=p+q\\) è nonzero e, sotto le traslazioni, la sua classe di differenza determina l'orbita.

Sotto (GL(3,2)\\times GL(3,2)) e lo scambio, i vettori nonzero di (V\\oplus V) hanno esattamente tre tipi:
- ((a,0)), (a\\ne0);
- ((0,b)), (b\\ne0);
- ((a,b)), (a\\ne0,b\\ne0).

I primi due tipi sono fusi dallo scambio. Restano quindi due orbite di differenze: supporto in un solo blocco e supporto in entrambi i blocchi.

## 2. Conteggio degli spigoli

Per ciascuno dei 14 vettori di differenza a supporto singolo, la relazione non orientata \\({x,x+d\\}\\) produce (64/2=32) spigoli distinti. L'orbita completa contiene
\\[
14\\cdot32=448
\\]
spigoli.

Per i 49 vettori con entrambe le componenti non nulle si ottiene analogamente
\\[
49\\cdot32=1568
\\]
spigoli.

Di conseguenza, un grafo semplice non orientato su (X) invariante sotto l'intero gruppo affine dichiarato è unione di queste orbite di spigoli (oltre all'orbita vuota), e il suo numero di spigoli può essere soltanto
\\[
0,\\quad448,\\quad1568,\\quad2016.
\\]
In particolare **non può avere 192 spigoli**.

## 3. Conseguenza per il confronto con il cubo

Il grafo 1-scheletro del 6-cubo ha 64 vertici e 192 spigoli. Pertanto non esiste un'identificazione dei 64 stati con i vertici del 6-cubo che renda il suo grafo cubico invariante sotto l'azione affine completa sopra specificata.

Questo rafforza, ma non sostituisce, l'ostruzione di non-cubicalità già documentata nella PR #1945: qui l'argomento è un conteggio di orbite e mostra che non si può recuperare il numero di spigoli cubici imponendo tutta l'invarianza affine.

## 4. Cosa resta possibile

L'ostruzione non esclude:
1. un complesso con 64 vertici e (H_2\\cong\\mathbb Z^{111}) sotto un sottogruppo più piccolo;
2. un'azione Singer che agisca solo su una struttura d'incidenza diversa, senza richiedere tutte le traslazioni;
3. un confronto non equivarante con il 2-scheletro cubico;
4. un complesso con un numero diverso di spigoli e lo stesso rango di omologia, da costruire e verificare separatamente.

**Conclusione:** il requisito di invarianza affine completa è troppo forte per conservare già lo 1-scheletro del cubo. La prossima scelta matematica deve quindi dichiarare esplicitamente quale parte del gruppo si conserva; non è corretto attribuire al complesso di Hamming la topologia del Q6 cubico.
