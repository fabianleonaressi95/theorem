# INTEGRATED_DEPENDENCY_GRAPH — Adiprasito–Giesler–Kim–Pellis–Rizzo & Frolov–Kerr–Möbius

```mermaid
flowchart TB
    Q6["Q6 = (Z_2)^6<br/>(64, 192, 240, 160, 60, 12, 1)"]
    TRI["Q6 Square Triangulation<br/>240 squares -> 480 triangles<br/>Max preserving subgroup: S_6 x C_2 (1440)"]
    KIM["Kim Diagonal-Coherent Codes<br/>[8,5,3]_3, [8,4,4]_2, [9,4,3]_2 (PROVED)<br/>d>=5 (OPEN)"]
    ADIP["Adiprasito Theorem 9.2<br/>Track A (d=4, M_3) & Track B (d=7, S^6)<br/>C4 deg 1-2 (EXACT_CERT); deg 3 (#1876 OPEN); Global (OPEN)"]
    GIES["Giesler Jacobian / Hesse E_lambda<br/>lambda^3!=1, I_3^4, SL(2,Z) T^3 (PROVED)<br/>Naturality rank-2 bridge (OPEN)"]
    SPIN["720 deg Spinors & Mobius<br/>U(2pi)=-I, U(4pi)=I; M_PSU mapping torus<br/>[R^2, A_e]=0; R^2=+I vs R^2=-I (EXACT_ID)"]
    PSU["PSU-Anti-Twin<br/>Planck Spherical Unit (l<0 / l>0 / l=0)<br/>Q6_AT (128 states), AT = tau_x x P_A"]
    FK["Frolov-Kerr-PSU<br/>Frolov 2016 (even in l), Kerr (a->-a vs (a,phi)->(-a,-phi))<br/>Rotating Frolov & Israel matching (OPEN)"]
    PELLIS["Pellis Programme<br/>D^IV_5 Bergman (20 I_10), so(5,2) roots -> J(t1,t2) (PROVED)<br/>Mosco 6D/10D, alpha^-1, PRISM Krist-All (OPEN)"]
    RIZZO["Rizzo Programme<br/>p.3 square (EXACT), 160-cube Bianchi, GL(4) irred.<br/>cap-0/cap-7 (U_e,E_e) & nonlinear stability (OPEN)"]
    SG["Supergolden & 4pi Atlas<br/>P_core(phi)=(264373-88447 sqrt5)/486; S009 f(i sqrt31)=sqrt2 psi<br/>4pi geometric vs conventional vs spinorial"]

    Q6 -- "PROVED / EXACT_CERT" --> TRI
    Q6 -- "EXACT_CERT" --> KIM
    TRI -- "CONDITIONAL (Track B 2-skel)" --> ADIP
    KIM -- "COMBINATORIAL MAP (not PL sphere)" --> ADIP
    ADIP -- "RANK-1 EXACT / RANK-2 OPEN" --> GIES
    Q6 -- "EXACT_CERT (Q6_AT)" --> PSU
    PSU -- "EXACT_ID (M_PSU, det=-1)" --> SPIN
    SPIN -- "EXACT_ID (R^2=+-I)" --> FK
    PSU -- "CONDITIONAL (junction l=0)" --> FK
    PSU -- "EXACT_CERT ([R^2,A_e]=0)" --> PELLIS
    Q6 -- "EXACT_CERT (p.3, Bianchi)" --> RIZZO
    FK -- "EXACT_ID (tetrad, J=0 trace)" --> RIZZO
    PELLIS -- "EXACT_ID (S009, P_core)" --> SG
    SPIN -- "PROVED (4pi topological)" --> SG
```

**Legend:** Solid arrows with `EXACT_CERT` / `PROVED` / `EXACT_ID` denote certified finite or symbolic links; arrows marked `CONDITIONAL` or `OPEN` denote research bridges not yet closed.
