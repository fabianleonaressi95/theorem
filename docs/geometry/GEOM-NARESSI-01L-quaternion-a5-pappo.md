# GEOM-NARESSI-01L — Rivestimento quaternionico, A5 e non-commutatività proiettiva

**Repository:** `fabianleonaressi95/theorem`  
**Base audit:** `audits/t035_exact_binary_icosahedral_model.py`  
**Stato:** risultati esatti distinti; nessuna fusione automatica fra strutture.

## 1. Obiettivo

Raccordare tre oggetti già presenti o matematicamente canonici:

1. il corpo non commutativo dei quaternioni \\(\\mathbb H\\);
2. il gruppo icosaedrico binario \\(2I\\), costruito esattamente sui vertici quaternionici del 600-celle su \\(\\mathbb Q(\\sqrt5)\\);
3. il quoziente centrale \\(2I/\\{\\pm1\\}\\cong A_5\\).

Il dossier separa la geometria proiettiva su \\(\\mathbb H\\) dal gruppo finito \\(2I\\): il fatto che alcuni quaternioni appartengano a \\(2I\\) non identifica il piano \\(PG(2,\\mathbb H)\\) con il piano coordinatizzato sul gruppo.

## 2. Pappo fallisce in \\(PG(2,\\mathbb H)\\)

Adottiamo coordinate affini con punti \\((x,y)\\), vettori colonna e rette scritte con coefficienti a sinistra. La retta per \\((p,0)\\) e \\((0,q)\\), con \\(p,q\\ne0\\), ha equazione

\\[
y=-q p^{-1}x+q.
\\]

Scegliamo \\(a=i\\), \\(c=j\\), dove

\\[
i^2=j^2=k^2=-1,\\qquad ij=k,\\qquad ji=-k.
\\]

Sulla prima retta coordinata prendiamo

\\[
A_1=(1,0),\quad A_2=(i,0),\quad A_3=(j,0),
\\]

e sulla seconda

\\[
B_1=(0,1),\quad B_2=(0,-i),\quad B_3=(0,-j).
\\]

I punti incrociati di Pappo sono

\\[
X=A_1B_2\\cap A_2B_1,\quad
Y=A_1B_3\\cap A_3B_1,\quad
Z=A_2B_3\\cap A_3B_2.
\\]

Le prime due coppie di rette sono parallele distinte: entrambe le rette che definiscono \\(X\\) hanno pendenza \\(i\\), ma intercette \\(-i\\) e \\(1\\); analogamente quelle che definiscono \\(Y\\) hanno pendenza \\(j\\), con intercette distinte. Pertanto \\(X\\) e \\(Y\\) sono due punti distinti della retta all'infinito, e \\(XY\\) è la retta all'infinito.

Per la terza coppia, le pendenze sono

\\[
m_{A_2B_3}=-(-j)i^{-1}=k,
\\qquad
m_{A_3B_2}=-(-i)j^{-1}=-k.
\\]

Poiché \\(k\\ne-k\\), le due rette non sono parallele: la loro intersezione \\(Z\\) è affine. Quindi \\(Z\\notin XY\\), e Pappo fallisce.

Questo è un certificato esatto del fallimento di Pappo in \\(PG(2,\\mathbb H)\\), non una dimostrazione di una proprietà del solo gruppo \\(2I\\).

## 3. Il rivestimento binario

Il certificato T035 costruisce i 120 quaternioni unitari del 600-celle esattamente su \\(\\mathbb Q(\\sqrt5)\\), verifica la chiusura di tutti i \\(120^2=14.400\\) prodotti Hamiltoniani, le norme unitarie, gli inversi e la rappresentazione fondamentale \\(SU(2)\\).

Il gruppo risultante è il gruppo icosaedrico binario \\(2I\\). Il suo centro è \\(Z(2I)=\\{1,-1\\}\\), e il quoziente è il gruppo delle rotazioni icosaedriche:

\\[
1\\longrightarrow\\{\\pm1\\}
\\longrightarrow 2I
\\longrightarrow A_5
\\longrightarrow1.
\\]

Quindi \\( |2I|=120\\) e \\( |A_5|=60\\).

## 4. Perdita dell'informazione centrale

Nel sottogruppo quaternionico generato da \\(i,j\\):

\\[
ij=k,\\qquad ji=-k.
\\]

Nel quoziente centrale, \\(k\\) e \\(-k\\) rappresentano la stessa classe. Pertanto

\\[
[i][j]=[ij]=[k]=[-k]=[ji]=[j][i]
\\]

in \\(2I/\\{\\pm1\\}\\).

Il quoziente rende commutanti queste due classi, pur non rendendo commutanti i sollevamenti quaternionici. Questo è un esempio concreto di informazione persa passando al quoziente centrale.

**Attenzione:** non segue che \\(A_5\\) sia abeliano. L'uguaglianza riguarda soltanto le classi di \\(i\\) e \\(j\\); il gruppo \\(A_5\\) resta non abeliano.

## 5. Risultati e limiti

| Affermazione | Stato |
|---|---|
| \\(ij=k\\), \\(ji=-k\\) | EXACT |
| Pappo fallisce in \\(PG(2,\\mathbb H)\\) per la configurazione sopra | EXACT_CERTIFICATE |
| T035 costruisce \\(2I\\) con 120 elementi e aritmetica esatta | EXACT_CERTIFICATE (audit T035) |
| \\(2I/Z(2I)\\cong A_5\\) | THEOREM / identificazione standard del gruppo icosaedrico |
| Le classi di \\(i,j\\) commutano nel quoziente | EXACT_CERTIFICATE |
| \\(A_5\\) è commutativo | FALSO |
| Il gruppo \\(2I\\) coordinatizza \\(PG(2,\\mathbb H)\\) | NON AFFERMATO |
| Derivazione di Pappo dal solo gruppo armonico \\(V_4\\) | FALSA |

## 6. Prossimi controlli

1. Eseguire T036 insieme a T035 e conservare i report JSON.
2. Estendere il controllo al quoziente: 60 classi centrali, prodotto ben definito sulle classi e confronto \\([i][j]=[j][i]\\).
3. Costruire, in un dossier separato, l'azione di \\(A_5\\) sulle cinque classi appropriate e verificare esplicitamente l'identificazione con il gruppo alterno.
4. Non confondere la rappresentazione \\(SU(2)\\), il quoziente \\(SO(3)\\), il piano proiettivo quaternionico e la coordinatizzazione di un piano su un gruppo finito.

## 7. Riferimento riproducibile

- T035: `audits/t035_exact_binary_icosahedral_model.py`
- Commit di riferimento T035: `9a60d887e434ef3b0c4a954942e228587fdc4052`
- Nuovo audit: `audits/t036_pappo_quaternion_a5_bridge.py`

