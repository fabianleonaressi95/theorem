# Q6–Vesica Piscis–curvatura estrinseca: schema di ponte e audit

Data: 2026-12-07  
Stato: nota di ricerca; nessuna identificazione fisica non dimostrata.

## 1. Oggetti già certificati nel Q6

Sia (V={-1,+1}^6). L'antipodalità è
[
A(s_1,ldots,s_6)=(-s_1,ldots,-s_6),qquad A^2=I.
]
Con
[
z(s)=rac{1}{sqrt 6}sum_{i=1}^6s_i
]
si ha (z(A s)=-z(s)). La distribuzione dei livelli è
[
1,6,15,20,15,6,1
]
per (z=sqrt6,4/sqrt6,2/sqrt6,0,-2/sqrt6,-4/sqrt6,-sqrt6), rispettivamente. Quindi il livello equatoriale contiene 20 vertici e i due lati contengono 22 vertici ciascuno.

Questa è una proprietà combinatoria esatta della rappresentazione a sei coordinate. Non dimostra da sola che il Q6 sia una superficie di rivoluzione o una geometria dello spazio-tempo.

## 2. Risultato FEEC del PR #846

Il PR #846 (merge commit `3ea459d60d19a959242f50c0d5ee2e8cf0ad18fc`) stabilisce la decomposizione finito-dimensionale dell'energia Hodge-1 in parte esatta e coesatta. Con
[
\delta=M_0^{-1}d_0^TM_1,qquad
R_n=\delta_f I_1-I_0\delta_c,
]
il residuo di energia fine è
[
E_n=R_n^TM_{0,f}R_n\succeq0.
]
Sulla base grossolana (M_{1,c})-ortonormale (X_c) dei sei modi si considera
[
B_n=X_c^TE_nX_c.
]

I risultati CI riportati nel PR per i due blocchi da tre modi sono:

| n | primo blocco | secondo blocco | accoppiamento relativo |
|---:|---:|---:|---:|
| 2 | 1.735714 (molteplicità 3) | circa 0 (molteplicità 3) | 4.60e-15 |
| 3 | 2.900923 (molteplicità 3) | 0.138809 (molteplicità 3) | 4.35e-15 |
| 4 | 4.389935 (molteplicità 3) | 0.241302 (molteplicità 3) | 4.48e-15 |

Il termine coesatto si trasporta esattamente nei test; il termine esatto contiene l'eccesso positivo (E_n). Sono risultati numerici a livelli finiti, non una prova di convergenza spettrale.

### Avvertenza sulla simmetria

Lo script `scripts/audit_q6_feec_excess_symmetry.py` misura leakage del sottospazio dei sei modi, difetto di invarianza della massa e difetti di equivarianza. Il suo docstring specifica che il sottospazio completo presenta leakage misurabile e che il commutante compresso non certifica una rappresentazione. Pertanto non si può ancora invocare Schur per spiegare le due triplette come irriducibili o come settori scambiati dall'antipodalità.

## 3. Vesica Piscis e costruzione tridimensionale

Per due cerchi di raggio (R) con centri a distanza (R), i punti d'intersezione sono ((0,\pm\sqrt3R/2)). I due triangoli costruiti sui centri e su ciascun punto d'intersezione sono equilateri. Il rapporto geometrico associato è (\sqrt3).

La lente bidimensionale non determina univocamente una superficie tridimensionale a clessidra. Una famiglia esplicita di superfici di rivoluzione, da usare come modello di prova e non come conseguenza necessaria della Vesica, è
[
X(z,\phi)=
(r(z)\cos\phi,r(z)\sin\phi,z),\quad -L\le z\le L,
]
[
r(z)=r_e+(r_p-r_e)|z/L|^p,
\quad 0<r_e<r_p,\quad p>0.
]
Questa scelta impone simmetria equatoriale (r(-z)=r(z)) e un collo minimo all'equatore. I parametri (r_e,r_p,L,p) devono essere dichiarati: non sono fissati dal solo rapporto (\sqrt3).

## 4. Definizione operativa di curvatura estrinseca discreta

Per una superficie triangolata immersa (X:V_h\to\mathbb R^3), siano (N_f) le normali unitarie alle facce. Una definizione locale di operatore di forma discreto in un vertice (i) può essere ottenuta con un fit ai minimi quadrati:
[
N_j-N_i\simeq -S_i(X_j-X_i)_T
]
sui vertici (j) in un intorno di (i), dove ((\cdot)_T) è la proiezione sul piano tangente stimato. Si risolve il problema pesato per (S_i), poi si considera la sua parte simmetrica rispetto alla metrica tangente. In alternativa, su mesh poliedrali, si può partire dalle curvature concentrate sugli spigoli e costruire un oggetto debole di curvatura.

Questa è una curvatura estrinseca euclidea di una superficie bidimensionale. Per ottenere la (K_{ij}) ADM di una sezione spaziale (3)-dimensionale in uno spazio-tempo (3+1), servono una 3-varietà spaziale, una metrica indotta e una normale temporale; il Q6 FEEC attuale non fornisce automaticamente questi dati.

## 5. Ostacolo dimensionale da non ignorare

In relatività (3+1), lo shear spaziale è un tensore simmetrico senza traccia su uno spazio tangente tridimensionale. La sua fibra ha dimensione
[
\dim\operatorname{Sym}^2_0(\mathbb R^3)
=\frac{3(3+1)}2-1=5.
]
Le due triplette FEEC hanno insieme dimensione 6. Non esiste quindi un isomorfismo lineare iniettivo tra il loro spazio diretto di dimensione 6 e lo spazio dello shear (3+1) di dimensione 5.

Un ponte fisico deve dichiarare e dimostrare almeno una delle seguenti possibilità:
1. un vincolo indipendente elimina un grado di libertà;
2. una direzione è gauge o ridondante;
3. il sesto modo descrive un campo distinto dallo shear;
4. la geometria bersaglio ha dimensione spaziale diversa da tre.

Non si deve nascondere questa discrepanza in una scelta di coordinate.

## 6. Mappa da costruire e test

Una volta fornita un'immersione geometrica coerente, si può definire una mappa (T_h) dai modi discreti a campi tensoriali e testare:
[
\operatorname{tr}_h T_h(v)=0,
\qquad
\langle T_h(v_A),T_h(v_B)\rangle_h,
]
oltre alla compatibilità con l'operatore di forma discreto e alla convergenza sotto raffinamento.

La decomposizione candidata sarebbe
[
\sigma_h=\sigma_{A,h}+\sigma_{B,h},
\qquad
\sigma_{A,h}=T_h(X_A a),\quad
\sigma_{B,h}=T_h(X_B b).
]
La relazione energetica da verificare è
[
\|\sigma_h\|_h^2
=\|\sigma_{A,h}\|_h^2+\|\sigma_{B,h}\|_h^2
]
solo se l'ortogonalità è dimostrata nella metrica tensoriale pertinente. Il piccolo accoppiamento in (B_n) non prova da solo questa ortogonalità geometrica.

Infine, il termine di shear entra nell'equazione di Raychaudhuri:
[
\dot\theta=-\frac{\theta^2}{3}
-\sigma_{\mu\nu}\sigma^{\mu\nu}
+\omega_{\mu\nu}\omega^{\mu\nu}
-R_{\mu\nu}u^\mu u^\nu+\nabla_\mu a^\mu.
]
La vorticità è antisimmetrica e va trattata separatamente; non è identificata dalle due triplette simmetriche.

## 7. Gate per il prossimo risultato

Il ponte può essere promosso a risultato matematico solo dopo:

- definizione di una 3-varietà discreta o di una superficie immersa, con coordinate e orientazioni dichiarate;
- definizione indipendente di normali, metrica tangente e curvatura estrinseca;
- costruzione esplicita della mappa (T_h), senza adattarla a posteriori per forzare l'identità;
- risoluzione della discrepanza (6\to5) per lo shear in (3+1);
- test di equivarianza dell'antipodalità e della mappa (T_h);
- studio di stabilità e convergenza rispetto al raffinamento.

**Conclusione:** il Q6 offre una polarità antipodale esatta e il PR #846 offre una separazione energetica numerica in due triplette. Il collegamento alla curvatura estrinseca e allo shear resta un problema aperto ben formulato. La discrepanza dimensionale (6\) contro (5\) è il primo ostacolo strutturale da risolvere, prima di interpretare i due settori come due polarizzazioni gravitazionali.
