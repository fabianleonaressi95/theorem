# GEOM-NARESSI-06P — intersezione completa spread Fano–ortogonale

## Domanda

Sia (V=\mathbb F_{2^{12}}\cong\mathbb F_8^4), con la spread Desarguesiana di 585 piani Fano. Il suo stabilizzatore completo è
\[
\Gamma L(4,8)=GL(4,8)\rtimes\operatorname{Gal}(\mathbb F_8/\mathbb F_2).
\]
La forma QArena nella base polinomiale di \(\mathbb F_{2^{12}}\) è
\[
q_{\rm poly}(x)=\sum_{j=0}^{5}x_jx_{j+6}.
\]
Si determina l'intersezione completa, non soltanto quella con il normalizzatore di Singer.

## Identificazione esatta

Si usa \(\alpha=z\), con polinomio irriducibile
\[
z^{12}+z^6+z^4+z+1,
\]
e \(\gamma=\alpha^{585}=0x3a9\), generatore di \(\mathbb F_8^*\). Vale
\[
\gamma^3+\gamma+1=0.
\]
Una base di \(\mathbb F_{2^{12}}\) su \(\mathbb F_8\) è
\[
(1,\alpha,\alpha^2,\alpha^3)=(0x001,0x002,0x004,0x008).
\]
Il controllo di rango binario verifica che i dodici vettori
\[
\gamma^k\alpha^i,\quad 0\leq i<4,\quad 0\leq k<3,
\]
formano una base di \(V\) su \(\mathbb F_2\).

## Metodo esaustivo

Ogni elemento dello stabilizzatore semilineare ha forma
\[
T=M\circ\sigma_s,\qquad s\in\{0,1,2\},
\]
dove \(M\in GL(4,8)\) e \(\sigma_s(a)=a^{2^s}\) agisce coordinata per coordinata.

Per ogni componente \(s\), si enumerano le quattro colonne \(u_i=M(e_i)\), ciascuna in \(V\). Per una colonna candidata si impongono:
- i tre valori di \(q_{\rm poly}\) sui vettori immagine della base \(\gamma^k e_i\);
- i tre valori della forma polare fra le coppie interne allo stesso blocco.

Per ogni coppia di colonne \(u_i,u_j\) si impongono inoltre i nove valori polari fra
\[
\gamma^k e_i,\quad\gamma^l e_j,\qquad 0\leq k,l<3.
\]
Questi sono esattamente i controlli sui dodici valori diagonali e sui 66 coefficienti misti che determinano una forma quadratica binaria in dodici variabili. Sono dunque condizioni necessarie e sufficienti per
\[
q_{\rm poly}(T v)=q_{\rm poly}(v)\quad\forall v\in V.
\]
La ricerca verifica anche il rango binario 12 delle dodici immagini, per imporre \(M\in GL(4,8)\).

Script riproducibile:
`scripts/audit_geom_naressi_06p_full_spread_orthogonal_intersection.py`.

## Risultato esatto

L'enumerazione restituisce:

| Frobenius \(s\) | Candidati per colonna | Tuple compatibili | Matrici invertibili |
|---:|---:|---:|---:|
| 0 | 75, 75, 75, 75 | 1 | 1 |
| 1 | 75, 75, 75, 75 | 0 | 0 |
| 2 | 75, 75, 75, 75 | 0 | 0 |

Per \(s=0\), l'unica quadrupla di colonne è
\[
(0x001,0x002,0x004,0x008),
\]
cioè la matrice identità. Per le due componenti semilineari non banali non esiste alcuna quadrupla compatibile, nemmeno prima del controllo finale di invertibilità.

Pertanto:
\[
\boxed{\Gamma L(4,8)\cap O(q_{\rm poly})=\{I\}.}
\]

Questo rafforza 06M: non soltanto il normalizzatore di Singer, ma l'intero stabilizzatore della spread Desarguesiana non contiene simmetrie non banali della forma QArena.

## Stato epistemico

- **EXACT_CERTIFICATE:** enumerazione esaustiva delle quattro colonne per tutte e tre le componenti di Gal\((\mathbb F_8/\mathbb F_2)\), con tutti i 78 coefficienti quadratici controllati implicitamente tramite valori diagonali e forma polare.
- **PROVED:** il test su base e polarizzazione è sufficiente per l'identità di due forme quadratiche binarie.
- **OPEN:** classificazione di sottogruppi comuni se si cambia la spread, si cambia la forma o si trasporta simultaneamente la coppia; connessione geometrica non piatta e monodromia Möbius; intertwiner con CSS Q6 e Majorana.

## Conseguenza per il ponte Q6–Majorana

Non è corretto cercare una simmetria non banale che preservi separatamente sia la spread QArena fissa sia \(q_{\rm poly}\). Il dato geometrico naturale resta la coppia trasportata
\[
(V,q_y,\mathcal S_y),
\]
come in 06O. Per ottenere una struttura non banale occorre introdurre un trasporto geometrico indipendente, oppure confrontare stabilizzatori relativi di coppie diverse; il cociclo \(H_z^{-1}H_y\) da solo resta gauge-triviale e non genera olonomia.
