# Audit: cuboide aureo, superaurea e passaggio alla sfera

**Data:** 2026-12-15  
**Classificazione:** identità algebriche e geometriche **EXACT**; controlli floating-point **NUMERIC**; identificazione canonica con Q6 e trasporto FEEC anisotropo **OPEN**.

## 1. Contesto e vincoli ereditati

Questo audit estende il ponte già integrato in PR #1334, senza ridefinirne le costanti:

- rapporto aureo \\(\\varphi=(1+\\sqrt5)/2\\);
- superaurea \\(s\\) definita come unica radice reale positiva di \\(s^3-s^2-1=0\\);
- contrazione \\(q=s-1=s^{-2}\\);
- scale continue \\(R_\\varphi(t)=R_0\\varphi^{-t}\\) e \\(R_s(t)=R_0q^t\\);
- corda della vesica \\(L(d)=2\\sqrt{R^2-d^2/4}\\), identica al diametro della sezione sferica al piano di offset \\(d/2\\).

Non si identifica la gerarchia aurea con quella superaurea e non si assume che il blocco 7×7=49 sia già una discretizzazione geometrica della sfera.

## 2. Cuboide aureo: diagonale e proiezione radiale

Per il cuboide con spigoli \\(1,\\varphi,\\varphi^2\\), la diagonale è

\\[
D^2=1+\\varphi^2+\\varphi^4=4\\varphi^2,
\\qquad D=2\\varphi.
\\]

La normalizzazione radiale di un vertice \\(v=(\\pm1,\\pm\\varphi,\\pm\\varphi^2)\\) dà

\\[
u=\\frac{v}{2\\varphi}
=\\left(\\pm\\frac1{2\\varphi},\\pm\\frac12,
\\pm\\frac{\\varphi}{2}\\right),\\qquad \\|u\\|=1.
\\]

La norma unitaria segue da

\\[
\\frac1{4\\varphi^2}+\\frac14+\\frac{\\varphi^2}{4}=1.
\\]

**Conclusione EXACT:** gli otto vertici del cuboide aureo si proiettano esattamente sulla sfera unitaria. Questa mappa radiale non manda gli spigoli in archi di cerchio massimo e non rende il cuboide una sfera: conserva solo la direzione dei vertici rispetto al centro.

## 3. Incrocio esatto fra le due gerarchie

Dalla cubica superaurea:

\\[
s^3-s^2-1=0
\\quad\\Longrightarrow\\quad
s^2(s-1)=1
\\quad\\Longrightarrow\\quad q=s^{-2}.
\\]

Cerchiamo il parametro reale in cui la scala superaurea raggiunge il raggio della sezione aurea della sfera unitaria:

\\[
q^{t_*}=\\varphi^{-1/2}.
\\]

Poiché \\(q=s^{-2}\\),

\\[
\\boxed{t_* = \\frac{\\ln\\varphi}{4\\ln s}}.
\\]

A tale parametro:

\\[
r_* = \\varphi^{-1/2},\\qquad
z_* = \\sqrt{1-r_*^2}=\\varphi^{-1},
\\]

perché \\(1-\\varphi^{-1}=\\varphi^{-2}\\). Quindi

\\[
r_*^2+z_*^2=\\varphi^{-1}+\\varphi^{-2}=1.
\\]

Il valore numerico è \\(t_*\\approx0.3147272802749544\\). Non è un livello intero: è un incrocio delle estensioni continue, non un'uguaglianza fra iterazioni discrete.

## 4. Vesica e sezione sferica: identità che chiude il ponte

Per due cerchi congruenti di raggio \\(R\\), separati di \\(d\\), la corda comune è

\\[
L(d)=2\\sqrt{R^2-\\frac{d^2}{4}}.
\\]

La sezione della sfera di raggio \\(R\\) al piano di offset \\(d/2\\) ha raggio

\\[
r(d/2)=\\sqrt{R^2-\\frac{d^2}{4}}.
\\]

Pertanto

\\[
\\boxed{L(d)=2r(d/2)}.
\\]

Nel caso aureo \\(d=2R/\\varphi\\):

\\[
L=\\frac{2R}{\\sqrt{\\varphi}},\\qquad
z=\\frac R{\\varphi},\\qquad
r=\\frac R{\\sqrt{\\varphi}}.
\\]

È la stessa sezione aurea individuata dall'incrocio delle scale. La vesica canonica \\(d=R\\), con corda \\(\\sqrt3R\\), è invece un diverso punto della medesima famiglia continua.

## 5. Audit spettrale e dimensionale Q6

Q6 è il cubo iperdimensionale \\(\\{-1,+1\\}^6\\), con 64 vertici e 192 spigoli. Il cuboide aureo qui studiato è invece tridimensionale e ha 8 vertici. Non esiste ancora una mappa canonica che identifichi questi due insiemi.

Si mantengono entrambe le decomposizioni registrate:

\\[
64=1+7+7+49,
\\qquad
64=1+6+15+20+15+6+1.
\\]

La seconda è la decomposizione per gradi della base di Walsh su sei bit. La prima è una partizione strutturale del modello. Nessuna delle due, da sola, dimostra che i 49 modi siano preservati dalla proiezione radiale del cuboide.

Una mappa da 64 stati a \\(S^2\\) può essere definita, ad esempio, normalizzando una mappa \\(X:\\{-1,+1\\}^6\\to\\mathbb R^3\\), ma per essere un ponte canonico deve specificare i coefficienti e verificare separatamente:
1. iniettività o fibre della mappa;
2. azione delle simmetrie;
3. trasporto di incidenza e adiacenza;
4. comportamento dei sottospazi 1+7+7+49 e dei 49 modi misti.

**OPEN:** non viene affermata una corrispondenza canonica Q6–cuboide–sfera.

## 6. Criteri FEEC per il trasporto anisotropo

Per una trasformazione regolare (F:\\widehat K\\to K), il pullback delle forme differenziali deve essere usato in modo coerente con il differenziale esterno:

\\[
F^*(d\\omega)=d(F^*\\omega).
\\]

Una discretizzazione FEEC deve inoltre usare proiettori/interpolatori che commutino con (d):

\\[
\\Pi_h^{k+1}d=d\\Pi_h^k.
\\]

Per una trasformazione affine (x=A\\widehat x+b), una metrica \\(G\\) in coordinate fisiche è rappresentata nelle coordinate di riferimento da

\\[
\\widehat G=A^TGA.
\\]

La trasformazione della metrica e dello star di Hodge deve essere coerente con il pullback delle forme; non basta trasportare i soli vertici o le sole lunghezze. Per mappe non affini occorrono il Jacobiano locale e le ipotesi standard di regolarità e shape-regularity della famiglia di elementi.

**OPEN:** questo audit enuncia i criteri di compatibilità, ma non dichiara ancora un teorema FEEC di convergenza per la specifica famiglia Q6 anisotropa. Per ottenerlo servono la triangolazione, la mappa elemento per elemento, la metrica discreta e stime uniformi.

## 7. Registro finale

- **EXACT:** diagonale del cuboide aureo; normalizzazione dei suoi 8 vertici; identità (q=s^{-2}); parametro di incrocio (t_*); sezione aurea della sfera; identità corda-vesica/diametro della sezione sferica; commutazione del pullback con (d).
- **NUMERIC:** valori decimali e test floating-point nello script associato.
- **OPEN:** cuboide superaureo come forma tridimensionale autonoma; mappa canonica dai 64 stati Q6; preservazione dei 49 modi; trasporto FEEC anisotropo e convergenza per la specifica discretizzazione; interpretazione fisica.

## 8. Riproducibilità

Eseguire:

\`\`\`bash
python experiments/q6_golden_superaurea_cuboid_sphere_audit.py
\`\`\`

Lo script controlla le identità algebriche e geometriche in aritmetica floating-point con tolleranze dichiarate. I controlli numerici non sostituiscono le dimostrazioni simboliche riportate sopra.
