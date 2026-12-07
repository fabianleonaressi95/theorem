# Nota integrativa: proiezione Q6 verso lo shear tridimensionale

Data: 2026-12-07  
Collegata alla nota docs/research/q6_vesica_extrinsic_curvature_bridge.md e al PR #846.

## 1. Il passaggio lineare 6 -> 5

Lo spazio Sym(3) dei tensori simmetrici reali 3x3 ha dimensione sei. Nelle coordinate ortonormali di Frobenius (xx, yy, zz, xy, xz, yz), la direzione di traccia normalizzata è

\[
t=\frac{1}{\sqrt3}(1,1,1,0,0,0)^T.
\]

La proiezione ortogonale sul sottospazio senza traccia è

\[
P_0=I_6-tt^T.
\]

Per costruzione:

\[
P_0^T=P_0,\quad P_0^2=P_0,\quad \operatorname{rank}P_0=5,\quad \ker P_0=\operatorname{span}\{t\}.
\]

Se \(Q:\mathbb R^6_{\rm FEEC}\to\operatorname{Sym}(3)\) è una mappa ortogonale geometricamente giustificata, la mappa verso i tensori senza traccia è \(A_0=P_0Q\). Il suo kernel è la direzione FEEC \(Q^Tt\).

Questo identifica il grado di libertà scalare rimosso dalla traccia. Non identifica ancora quel grado di libertà con uno specifico modo del PR #846.

## 2. Test implementato

Lo script scripts/audit_q6_shear_rank_obstruction.py implementa:
- verifica di idempotenza, simmetria e rango di P0;
- calcolo del rango e del kernel di P0 Q;
- misura del contributo di ciascuna tripletta alla direzione di traccia;
- confronto del kernel con una direzione proposta.

Il test canonico si esegue con:

    python -m scripts.audit_q6_shear_rank_obstruction

Il test automatico certifica soltanto l'algebra della proiezione. Per applicarlo ai sei modi FEEC serve costruire Q dalla geometria immersa e dalla corrispondenza tra i modi FEEC e le componenti tensoriali. Non è lecito scegliere Q a posteriori per far coincidere il kernel con un modo desiderato.

## 3. Gate geometrico

La letteratura sulla curvatura discreta distingue la curvatura di superfici triangolate, rappresentata tramite normali e angoli diedri, dalla curvatura estrinseca di una ipersuperficie spaziale in uno spazio-tempo. Per la prima si può usare un operatore di forma discreto o un oggetto debole di Weingarten; per la seconda occorrono una 3-varietà spaziale, la metrica indotta e la normale temporale.

Riferimenti:
- Neunteufel e Schöberl, Extrinsic Curvature on a Triangulated Surface: https://jschoeberl.github.io/ESI-Elasticity-Geometry-NGSolve/unit-3.1-extrinsic_curvature/01_ddg_motivation.html
- Sullivan, Discrete Differential Geometry: https://www.geometry.caltech.edu/pubs/GSD06.pdf
- Wang et al., An analysis and comparison of parameterization-based computation of differential quantities for discrete surfaces: https://www.ams.stonybrook.edu/~jiao/papers/compdiff.pdf

## 4. Conseguenza per le due triplette

Le due triplette non possono essere entrambe identificate in modo iniettivo con lo shear simmetrico senza traccia in tre dimensioni: il dominio ha dimensione sei, il codominio cinque. La proiezione P0 Q fornisce un test concreto: occorre mostrare che il kernel è una direzione scalare, gauge o vincolata già presente nella costruzione geometrica, e non un modo eliminato arbitrariamente.

Fino a quel momento, la lettura delle triplette come due polarizzazioni gravitazionali resta un'ipotesi, non un risultato.
