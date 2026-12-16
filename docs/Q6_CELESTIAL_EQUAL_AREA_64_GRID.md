# Q6: partizione equal-area della sfera celeste in 64 celle

**Stato:** `EXACT_CERTIFICATE` per l'area e la combinatoria della griglia parametrica; `NON-CANONICAL` rispetto a Q6 e al sistema astronomico di coordinate.  
**Script:** `python scripts/audit_q6_celestial_equal_area_grid.py`

## 1. Definizione della griglia

Sia \(\varphi\in[0,2\pi)\) la longitudine e sia
\[
z=\sin\lambda\in[-1,1],
\]
dove \(\lambda\) è la latitudine. L'elemento di angolo solido è
\[
d\Omega=d\varphi\,dz.
\]

Definiamo gli otto settori longitudinali
\[
\varphi_a=\frac{2\pi a}{8},\qquad a=0,\ldots,8,
\]
e le otto fasce
\[
z_b=-1+\frac{2b}{8},\qquad b=0,\ldots,8.
\]
La cella \(C_{a,b}\) è il prodotto dell'intervallo longitudinale
\([\varphi_a,\varphi_{a+1})\) con la fascia \([z_b,z_{b+1}]\), con la consueta identificazione della cucitura \(\varphi=0\sim2\pi\).

La sua area è esattamente
\[
\operatorname{area}(C_{a,b})
=\frac{2\pi}{8}\frac{2}{8}
=\boxed{\frac{\pi}{16}\;\mathrm{sr}}.
\]
Le 64 celle coprono quindi \(64\cdot\pi/16=4\pi\) steradianti.

## 2. Etichettatura Q6

Usiamo una convenzione esplicita, senza attribuire ai trigrammi significati astrologici:
- \(a\in\{0,\ldots,7\}\) codifica il settore di longitudine;
- \(b\in\{0,\ldots,7\}\) codifica la fascia latitudinale, ordinata da sud a nord;
- ciascun indice è scritto come parola binaria di tre bit, MSB-first;
- l'identificatore è \(\mathrm{id}=8a+b\).

Pertanto \((a,b)\) è una coppia ordinata di trigrammi e individua un esagramma Q6. La corrispondenza è una codifica di celle, non una dimostrazione che la geometria sferica sia intrinsecamente il grafo ipercubo Q6.

La griglia non è ancora ancorata a coordinate equatoriali, eclittiche o galattiche: per farlo occorrono un sistema di riferimento, un meridiano zero e, se necessario, un'epoca.

## 3. Bordi latitudinali

I bordi in latitudine sono
\[
\lambda_b=\arcsin\left(-1+\frac{b}{4}\right).
\]
In gradi, approssimativamente:
\[
-90^\circ,\;-48.590^\circ,\;-30^\circ,\;-14.478^\circ,\;
0^\circ,\;14.478^\circ,\;30^\circ,\;48.590^\circ,\;90^\circ.
\]
Le fasce hanno uguale area, non uguale ampiezza angolare in latitudine. Le celle non sono congruenti e i poli sono punti singolari delle coordinate; la cucitura longitudinale è una scelta di chart, non un bordo fisico.

\(\sqrt{\pi/16}\) radianti (circa 25.4°) è soltanto una scala lineare caratteristica ricavata dall'area, non il diametro massimo garantito delle celle.

## 4. Adiacenza geometrica e limite rispetto al grafo Q6

La matrice di adiacenza geometrica considera due celle adiacenti quando condividono un arco di bordo di lunghezza positiva. Il reticolo ha:
- 64 celle;
- 64 adiacenze tra settori longitudinali consecutivi (inclusa la cucitura);
- 56 adiacenze tra fasce latitudinali consecutive;
- 120 archi nel grafo duale;
- 16 celle di fascia polare con grado 3 e 48 celle interne con grado 4.

Questa adiacenza non coincide con le 192 connessioni del grafo ipercubo Q6. Inoltre, per una tassellazione sferica con grafo duale semplice e planare, il limite planare è \(E\leq3V-6=186\) per \(V=64\). Quindi non è possibile realizzare tutte le 192 adiacenze Q6 come distinti confini tra celle in una tale tassellazione. Le relazioni mancanti devono restare relazioni non-locali/di stato, oppure si deve cambiare la nozione di adiacenza; non vanno aggiunti falsi confini.

## 5. Relazione con Minkowski e Hopf

La sfera celeste è lo spazio delle direzioni spaziali dei raggi nulli osservati da un osservatore; una volta fissato l'osservatore, tali direzioni formano \(S^2\). Il ponte con il cono nullo di Minkowski è quindi geometrico e continuo.

Questa griglia 8×8 è una nuova partizione parametrica di tale \(S^2\). **Non** è la mappa di Hopf già auditata nel documento [Q6, cono nullo conforme di Minkowski e sfera \(S^2\)](Q6_MINKOWSKI_HOPF_S2_BRIDGE.md): quella mappa, con il chart scelto, manda i 64 vertici su quattro punti equatoriali. La nuova griglia non rende densa o uniforme quella mappa e non ne eredita automaticamente l'equivarianza.

## 6. Verifiche e limiti

Lo script usa solo la libreria standard Python e verifica:
- 64 identificatori unici e codifica binaria coerente;
- area di ogni cella \(\pi/16\) e area totale \(4\pi\), a precisione floating-point;
- 120 archi duali e distribuzione dei gradi \(16\times3+48\times4=240\).

L'espressione dell'area è esatta per integrazione analitica; l'audit numerico controlla la sua implementazione. Le coordinate dei bordi in latitudine e i valori stampati sono numerici.

**OPEN:** confrontare l'operatore di Laplace della griglia con gli armonici sferici \(Y_{\ell m}\); valutare distorsione e convergenza; studiare una discretizzazione alternativa con simmetria più elevata (ad esempio una pixelizzazione sferica gerarchica). Nessuna interpretazione fisica o astrologica dei 64 settori è assunta.
