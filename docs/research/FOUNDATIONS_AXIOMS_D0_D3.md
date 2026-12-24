# Fondazioni assiomatiche D0–D3: esistenza, relazioni e geometria

**Versione:** 1.0  
**Data:** 2026-12-15  
**Stato:** SPECIFICA MATEMATICA — risultati condizionati agli assiomi qui dichiarati  
**Documento padre:** `PHYSICS_METAPHYSICS_D1_D6_Q6_ARCHITECTURE.md`

## 0. Scopo

Questo documento rende rigorosa la prima parte dell'architettura D0–D6. Il suo compito non è dedurre la geometria dall'esistenza di un punto, ma mostrare esattamente quali strutture aggiuntive sono necessarie per passare:
- dall'esistenza di elementi;
- a relazioni tra elementi;
- a geometria affine;
- a geometria euclidea metrica.

**Principio di non-importazione:** nessuna proprietà di D1, D2 o D3 può essere usata prima di essere introdotta da una definizione o da un assioma esplicito.

## 1. Linguaggio e semantica

Usiamo una teoria a un solo sort (X), i cui elementi sono chiamati punti. L'uguaglianza (=) è logica. Un predicato unario (\mathrm{Pt}(x)) può essere omesso perché il sort (X) contiene soltanto punti.

Una struttura del linguaggio è un insieme (X), eventualmente dotato di simboli relazionali o operazionali dichiarati. Le strutture vuote sono escluse quando si assume D0.

La parola «punto» è un nome di sort: non implica coordinate, dimensione, distanza o rappresentabilità nello spazio euclideo.

## 2. D0 — esistenza

### Assioma AX0

\[
\boxed{\exists p\in X}
\]

Equivalentemente, (X\ne\varnothing).

### Conseguenze

Da AX0 segue soltanto che il dominio contiene almeno un elemento. Non segue:
- che esistano due elementi distinti;
- che esista una relazione non banale;
- che il dominio abbia cardinalità finita o infinita;
- che siano definite coordinate, topologia, ordine o metrica.

### Modelli di controllo

- (X=\{a\}) soddisfa AX0.
- (X=\{a,b\}), con (a\ne b), soddisfa AX0.
- Entrambi i modelli sono compatibili con AX0: dunque AX0 non decide se esistano punti distinti.

**Stato:** AX0 è un assioma scelto, non un teorema derivato da una teoria più debole.

## 3. D1 — distinzione e relazione

D1 non è ancora geometria metrica. Introduciamo due estensioni indipendenti.

### AX1 — pluralità/distinzione

\[
\boxed{\exists p,q\in X\;(p\ne q)}
\]

AX1 implica (|X|\ge2). AX1 non specifica alcun rapporto tra (p) e (q).

### Definizione REL — relazione binaria

Una relazione binaria su (X) è un sottoinsieme:

\[
R\subseteq X\times X.
\]

Scriviamo (R(p,q)) quando ((p,q)\in R).

La sola dichiarazione che (R) sia una relazione non impone riflessività, simmetria, transitività, antisimmetria, connettività o proprietà metriche.

### Assiomi opzionali di relazione

Le proprietà seguenti sono alternative o combinabili soltanto quando il problema lo richiede:

- riflessiva: (\forall x\;R(x,x));
- simmetrica: (\forall x,y\;(R(x,y)\Rightarrow R(y,x)));
- transitiva: (\forall x,y,z\;(R(x,y)\land R(y,z)\Rightarrow R(x,z)));
- antisimmetrica: (\forall x,y\;(R(x,y)\land R(y,x)\Rightarrow x=y)).

Non esiste una «relazione universale D1» da assumere senza motivazione. Incidenza, adiacenza, ordine e causalità sono strutture differenti.

### Proposizione 1 — AX0 non implica AX1

**Enunciato.** AX0 (\not\models) AX1.

**Certificato.** Il modello (X=\{a\}) soddisfa AX0 e falsifica AX1. Quindi AX1 è indipendente da AX0 nel senso che non è conseguenza logica di AX0.

### Proposizione 2 — una relazione non è una metrica

**Enunciato.** La definizione (R\subseteq X\times X) non implica l'esistenza di una funzione distanza.

**Motivo.** (R) è un predicato a valori vero/falso; una metrica è una funzione numerica (d:X\times X\to\mathbb R_{\ge0}) soggetta ad assiomi. Per passare da (R) a (d) occorre una costruzione e un insieme di ipotesi aggiuntive. Una relazione può codificare adiacenza o incidenza senza contenere lunghezze.

## 4. D2 — struttura affine bidimensionale

Per parlare rigorosamente di dimensione introduciamo una struttura affine. La dimensione non è dedotta dal numero di punti o dalla sola relazione binaria.

### Definizione AFF(K,V,A)

Sia (K) un campo, (V) uno spazio vettoriale su (K), e (A) un insieme non vuoto. Una struttura affine modellata su (V) è un'azione:

\[
\tau:A\times V\to A,\qquad (a,v)\mapsto a+v
\]

tale che:

1. (a+0=a);
2. ((a+v)+w=a+(v+w));
3. per ogni (a,b\in A) esiste un unico (v\in V) con (a+v=b).

La terza proprietà rende l'azione libera e transitiva. Equivalentemente, per ogni coppia (a,b\in A) esiste un unico vettore differenza (\overrightarrow{ab}\in V).

L'insieme (A) è un torsore affine: non possiede un'origine privilegiata. Scegliere un'origine identifica (A) con (V), ma tale identificazione dipende dalla scelta.

### AX2 — piano affine

\[
\boxed{\mathrm{AFF}(K,V,A)\quad\land\quad\dim_K V=2}
\]

Questa è la definizione strutturale di piano affine su (K). Non richiede ancora una metrica o un angolo.

Per (K=\mathbb R), il piano è affine reale. La struttura affine consente combinazioni affini e rette, ma non seleziona lunghezze o angoli.

## 5. D3 — struttura affine tridimensionale

### AX3 — spazio affine tridimensionale

\[
\boxed{\mathrm{AFF}(K,V,A)\quad\land\quad\dim_K V=3}
\]

D3 introduce uno spazio affine tridimensionale sul campo (K). Le coordinate si ottengono scegliendo un'origine (o\in A) e una base di (V). Se (K=\mathbb R), ogni punto (p\in A) è rappresentato da tre coordinate reali rispetto a tali scelte.

Le coordinate non sono intrinseche: cambiano al cambiare di origine e base. Le proprietà affini (per esempio allineamento e parallelismo) sono invarianti sotto trasformazioni affini invertibili.

### Nota sulla gerarchia

D2 e D3 sono teorie alternative di dimensione affine, non assiomi che si deducono l'uno dall'altro. Un piano affine reale può essere immerso in uno spazio affine tridimensionale, ma l'immersione richiede una scelta aggiuntiva e non rende il piano stesso tridimensionale.

## 6. Metrica euclidea — estensione separata di D2/D3

Per ottenere lunghezze e angoli si aggiunge una forma bilineare simmetrica positiva definita:

\[
\langle\cdot,\cdot\rangle:V\times V\to\mathbb R.
\]

Positività definita significa:

\[
\langle v,v\rangle>0\quad\text{per ogni }v\ne0.
\]

La norma e la distanza affine indotte sono:

\[
\|v\|=\sqrt{\langle v,v\rangle},
\qquad
d(a,b)=\|\overrightarrow{ab}\|.
\]

### Proposizione 3 — la metrica deriva dall'inner product, non dal punto

Se (V) è uno spazio vettoriale reale con prodotto interno positivo definito e (A) è un torsore affine su (V), allora (d(a,b)=\|\overrightarrow{ab}\|) è una metrica su (A).

**Dimostrazione.**
- Non negatività: (d(a,b)\ge0), perché è una norma.
- Identità degli indiscernibili: (d(a,b)=0\iff\overrightarrow{ab}=0\iff a=b).
- Simmetria: (\overrightarrow{ba}=-\overrightarrow{ab}) e (\|-v\|=\|v\|).
- Disuguaglianza triangolare: (\overrightarrow{ac}=\overrightarrow{ab}+\overrightarrow{bc}), quindi per la disuguaglianza triangolare della norma (d(a,c)\le d(a,b)+d(b,c)). (\square)

**Dipendenza:** la prova usa la struttura affine, lo spazio vettoriale reale e il prodotto interno positivo definito. Non è conseguenza di AX0 o della sola relazione D1.

## 7. Modelli di non-derivabilità e separazione delle strutture

La seguente tabella riassume i controesempi concettuali da usare negli audit logici.

| Tesi che non segue | Modello/argomento di separazione |
|---|---|
| AX0 ⇒ esistono due punti distinti | (X=\{a\}) |
| AX0 ⇒ relazione non banale | su (X=\{a\}), relazione vuota e relazione totale sono entrambe possibili |
| relazione binaria ⇒ metrica | una relazione booleana non è una funzione a valori reali e non soddisfa da sola gli assiomi metrici |
| AX1 ⇒ dimensione 1, 2 o 3 | insiemi con almeno due elementi possono essere dotati di strutture differenti o di nessuna struttura affine |
| piano affine ⇒ metrica euclidea canonica | la struttura affine non seleziona un prodotto interno |
| coordinate ⇒ origine intrinseca | le coordinate dipendono da origine e base scelte |

Questi sono argomenti semantici di non-implicazione; non vanno etichettati come teoremi geometrici su strutture che non sono state assiomatizzate.

## 8. Dipendenze logiche

\[
\begin{array}{c}
D0:\;X\ne\varnothing\\
\Downarrow\;\text{aggiungere AX1 e/o una relazione}\
D1:\;|X|\ge2,\;R\subseteq X\times X\\
\Downarrow\;\text{aggiungere torsore affine e }\dim V=2\text{ o }3\\
D2:\;\dim_K V=2
\qquad
D3:\;\dim_K V=3\\
\Downarrow\;\text{aggiungere }K=\mathbb R\text{ e prodotto interno positivo}\
\text{geometria euclidea}
\end{array}
\]

Le frecce indicano «estensione con nuove ipotesi», non implicazione logica automatica.

## 9. Collegamento con D4–D6 e Q6

- D4 può usare una varietà spazio-temporale e una metrica lorentziana, ma questa struttura deve essere introdotta dalla teoria fisica scelta; non deriva automaticamente da D3.
- D5 descrive campi propaganti su un modello spazio-temporale. La propagazione richiede equazioni del campo, sorgenti e condizioni al contorno.
- D6 descrive la mappa di misura/proiezione, che dipende da geometria e calibrazione dello strumento.
- Q6 è una struttura combinatoria (T\times T) con (|T|=8). La sua decomposizione (1+7+7+49) è un fatto algebrico sullo spazio delle funzioni. Non dimostra che D0–D3 abbiano cardinalità 64 né che la geometria fisica sia generata da Q6.

## 10. Criteri di accettazione per la fase A

La fase A è considerata formalmente specificata quando:
1. ogni simbolo ha un dominio dichiarato;
2. ogni proprietà geometrica è introdotta da assiomi o definizioni esplicite;
3. ogni dimostrazione cita le ipotesi effettivamente usate;
4. i controesempi di non-implicazione sono mantenuti;
5. coordinate, metrica e dimensione non sono inferite dal solo AX0;
6. la distinzione tra relazione, struttura affine e struttura metrica è rispettata in tutti i documenti successivi.

## 11. Registro epistemico

| Risultato | Stato |
|---|---|
| AX0: dominio non vuoto | **ASSIOMA** |
| AX0 non implica AX1 | **EXACT_CERTIFICATE** (modello a un elemento) |
| relazione binaria non equivale a metrica | **DEFINIZIONE / NON-IMPLICAZIONE** |
| definizione di spazio affine come torsore | **DEFINIZIONE** |
| dimensione 2/3 sotto AX2/AX3 | **ASSUNZIONE STRUTTURALE** |
| prodotto interno positivo induce metrica | **PROVED** |
| derivazione fisica dello spazio da AX0 | **OPEN** |
| scelta ontologica della priorità di punti o relazioni | **INTERPRETATIVA / OPEN** |

## 12. Conclusione

Il passaggio corretto non è «esiste un punto, dunque esiste lo spazio». È:

\[
\boxed{
\text{esistenza}
\;\xrightarrow{\text{distinzione}}
\text{pluralità}
\;\xrightarrow{\text{relazioni}}
\text{struttura relazionale}
\;\xrightarrow{\text{assiomi affini}}
\text{dimensione}
\;\xrightarrow{\text{prodotto interno}}
\text{metrica euclidea}
}
\]

Ogni freccia introduce nuove ipotesi. Questa separazione è il fondamento logico necessario per collegare in seguito geometria, spazio-tempo, luce, osservazione e Q6 senza confondere un postulato ontologico con una legge fisica.
