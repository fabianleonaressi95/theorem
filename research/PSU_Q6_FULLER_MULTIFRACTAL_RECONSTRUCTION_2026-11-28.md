# PSU–Q6–Fuller multifractal reconstruction

**Date:** 2026-11-28  
**Status:** explicit finite-level reconstruction + symbolic graph-directed multifractal candidate  
**Repository target:** `fabianleonaressi95/theorem`, branch `rgs-q6-antitwin-spacetime-bridge`  
**Reproducibility:** `scripts/psu_q6_fuller_multifractal.py`

## 1. Scope and provenance

This note reconstructs an explicit realization of the previously discussed 8-by-8 base/fibre model. It must not be confused with recovery of the original historical coordinate file: the exact old vectors and the old representation matrices were not available in the retrieved record. The formulas below are therefore a **new explicit reconstruction**, constrained to reproduce the recorded structural data (64 states, Q6 adjacency, 13 distinct edge lengths, and the two covariance normalizations).

The model is deliberately split into four layers:

1. a finite vector-valued Q6 carrier;
2. the Fuller cuboctahedral/Vector-Equilibrium direction frame;
3. a Markov measure and scale cocycle on the infinite path space of Q6;
4. independent discrete connection and torsion observables.

Only the first two layers and the symbolic Markov construction are explicit here. A Euclidean graph-directed embedding, a four-dimensional Lorentzian cell complex, and a continuum gravitational limit are **not** claimed.

## 2. Base/fibre carrier and explicit golden-coordinate reconstruction

Let
[
mathcal B=mathbb Z_2^3,qquad mathcal F=mathbb Z_2^3,
qquad mathcal V=mathcal B	imesmathcal F.
]
Write (b=(b_1,b_2,b_3)) and (s=(s_1,s_2,s_3)), with entries in ({0,1}). Thus (|mathcal V|=64).

Set
[
phi=rac{1+sqrt5}{2},qquad phi^2=phi+1,
]
and define
[
A=egin{pmatrix}
-phi^{-1}&phi^{-1}&phi^2\
-phi^2&phi^{-1}&-phi^{-1}\
phi^2&phi^{-1}&phi^{-1}
end{pmatrix},qquad
t=egin{pmatrix}1\-1\-phiend{pmatrix},
]
[
Gamma=operatorname{diag}(gamma,gamma,delta),quad
gamma=sqrt{rac{5}{16+8phi}},quad
delta=sqrt{rac58}.
]
For (binmathbb Z_2^3), interpreted as its 0/1 column vector, set
[
p_b=Gamma(t+Ab).
]
The fibre representation is the sign representation
[
ho(s)=operatorname{diag}((-1)^{s_1},(-1)^{s_2},(-1)^{s_3}),
]
and the 64-vector map is
[
Phi(b,s)=ho(s)p_b=(2s-mathbf1)odot p_b.
]

The eight (p_b) vectors, rounded to six decimals, are:

| (b) | (p_{b,1}) | (p_{b,2}) | (p_{b,3}) |
|---|---:|---:|---:|
| 000 | 0.415627 | -0.415627 | -1.279168 |
| 001 | 1.503752 | -0.672499 | -0.790569 |
| 010 | 0.672499 | -0.158755 | -0.790569 |
| 011 | 1.760624 | -0.415627 | -0.301971 |
| 100 | 0.158755 | -1.503752 | 0.790569 |
| 101 | 1.246881 | -1.760624 | 1.279168 |
| 110 | 0.415627 | -1.246881 | 1.279168 |
| 111 | 1.503752 | -1.503752 | 1.767767 |

All components are nonzero. The eight absolute profiles (|p_b|) are distinct, so the 8 sign choices in each fibre give 64 distinct vectors.

The Anti-Twin involution is
[
mathfrak A(b,s)=(b,soplus111),
]
and obeys
[
Phi(mathfrak A(b,s))=-Phi(b,s),qquad mathfrak A^2=1.
]
Thus the 64 states split into 32 antipodal pairs.

## 3. Exact covariance identities

Averaging over the eight fibre signs kills all off-diagonal coordinate moments:
[
rac18sum_{sinmathbb Z_2^3}
ho(s)p_bp_b^Tho(s)^T
=operatorname{diag}(p_{b,1}^2,p_{b,2}^2,p_{b,3}^2).
]
For the above eight base vectors, direct substitution gives
[
rac18sum_boperatorname{diag}(p_{b,1}^2,p_{b,2}^2,p_{b,3}^2)
=rac54 I_3.
]
Consequently,
[
C_{m RGS}:=rac1{64}sum_{b,s}Phi(b,s)Phi(b,s)^T
=rac54I_3.
]
With the recorded Q6 normalization (X_{m Q6}=Phi/sqrt5),
[
C_{m Q6}=rac1{64}sum_{b,s}X_{m Q6}(b,s)X_{m Q6}(b,s)^T
=rac14I_3.
]
These identities are checked numerically to (10^{-12}) by the companion script. The covariance statement is not inferred from a plot.

## 4. Q6 adjacency and the 13 edge lengths

The carrier graph is the six-dimensional hypercube
[
Q_6=Q_3Box Q_3,
]
where the first three bits are (b) and the last three are (s). Hence
[
|V|=64,qquad |E|=rac{64cdot6}{2}=192,qquad deg(v)=6.
]
The number of elementary square 2-faces is
[
F_2=inom62 2^{6-2}=240.
]
For the graph as a one-dimensional CW complex,
[
eta_1=E-V+1=129.
]
This (eta_1) is the graph cycle rank; it does not assert that the square-filled complex has the same homology or is a 4-manifold.

For a base-bit flip in direction (j),
[
L^B_j=|Gamma A e_j|,qquad j=1,2,3.
]
For a fibre-bit flip at base vertex (b),
[
L^F_{b,j}=2|p_{b,j}|.
]
The reconstruction gives the following 13 distinct dimensionless lengths (six decimals):

- base: (0.608847, 1.220135, 2.352406);
- fibre: (0.317511, 0.603941, 0.831254, 1.344997, 1.581139, 2.493762, 2.558336, 3.007505, 3.521248, 3.535534).

The script recomputes these from the defining formulas and asserts that there are exactly 3 base and 10 fibre values. The numbers are dimensionless in the chosen coordinate normalization; they are not, by themselves, a calibrated physical PSU length spectrum.

## 5. Fuller Vector Equilibrium frame

The six unoriented edge axes of the cuboctahedral Vector Equilibrium can be represented by
[
egin{aligned}
m_1&=(1,1,0)/sqrt2,&m_2&=(1,-1,0)/sqrt2,\
m_3&=(1,0,1)/sqrt2,&m_4&=(1,0,-1)/sqrt2,\
m_5&=(0,1,1)/sqrt2,&m_6&=(0,1,-1)/sqrt2.
end{aligned}
]
They satisfy the tight-frame identity
[
sum_{a=1}^6m_am_a^T=2I_3.
]
This is the six-axis cuboctahedral frame, not the separate six golden axes sometimes used in icosahedral projections. The two constructions must not be conflated.

For a local weighted frame operator
[
G_v=sum_{einoperatorname{Out}(v)}
c_e,m_{sigma(e)}m_{sigma(e)}^T,
]
isotropy (G_v=lambda_v I_3) is a condition to test after assigning the six outgoing Q6 edges to the six Fuller axes and inserting the geometric weights. The unweighted tight-frame identity alone does not prove weighted local isotropy.

## 6. Infinite path space, scales, and Markov measure

Let (Sigma) be the space of all infinite admissible directed paths in the Q6 graph. Every vertex has six outgoing transitions. For an edge (e:v	o w), let (L_e) be its length from Section 4. Choose the explicit conductance rule
[
c_e=L_e^{-1},qquad
P(emid v)=rac{c_e}{sum_{finoperatorname{Out}(v)}c_f}.
]
This is a reconstruction choice, not a recovered historical weight matrix. It gives a positive row-stochastic transition kernel.

Choose the dimensionless parent diameter (L_*=4) and define
[
r_e=rac{L_e}{L_*}.
]
All 13 ratios satisfy (0<r_e<1). For a finite path (w=e_1cdots e_n), define its cylinder mass and scale by
[
mu([w])=prod_{k=1}^nP(e_kmid v_{k-1}),qquad
r_w=prod_{k=1}^nr_{e_k}.
]
The consistent cylinder probabilities define a Markov probability measure on (Sigma). Since the graph is finite and all edge ratios are bounded above by a number strictly below 1, cylinder scales tend to zero uniformly with path length.

**Important distinction:** this constructs a symbolic graph-directed measure and scale cocycle on (Sigma). It does not yet construct a compact subset of (mathbb R^3) or (mathbb R^4). For that one must specify actual contraction maps (including rotations/translations), prove compatibility at shared vertices, and establish an appropriate separation or overlap theory. The symbolic path space is uncountable; this does not mean that a finite graph has acquired infinitely many independent local coordinates.

## 7. Transfer matrix and pressure

For (q,	auinmathbb R), define the (64	imes64) nonnegative matrix
[
M(q,	au)_{vw}=
egin{cases}
P(v	o w)^q r_{vw}^{-	au},&v	o w	ext{ is an edge},\
0,&	ext{otherwise}.
end{cases}
]
If there are parallel edges, their contributions are summed; in this Q6 carrier the six neighbours are distinct. Define
[
mathcal P(q,	au)=logho(M(q,	au)).
]
The pressure root is determined by
[
ho(M(q,	au(q)))=1.
]
At (q=1), (M(1,0)) is the row-stochastic transition matrix, so (	au(1)=0).

The accompanying SciPy audit computes the Perron spectral radius and the root (	au(q)) by bracketing and Brent's method. For the stated conductance and scale choices, the computed values are:

| (q) | (	au(q)) |
|---:|---:|
| -1.0 | -11.673… |
| 0.0 | -5.144288764450 |
| 0.5 | -0.854726584552 |
| 1.0 | 0.000000000000 |
| 1.5 | 0.376094720609 |
| 2.0 | 0.592198013885 |
| 3.0 | 0.937961263331 |

The (q=-1) value is not part of the default compact table and should be treated as a numerical diagnostic only; the script is the source of truth for reruns. The generalized dimensions, under this pressure convention, are
[
D_q=rac{	au(q)}{q-1}quad(q
e1),qquad D_1=	au'(1).
]
The Legendre candidate is
[
f(alpha)=inf_q(qalpha-	au(q)).
]

The nonlinearity of the displayed (	au(q)) is evidence for a nontrivial multifractal spectrum in this particular Markov-scale model. A full spectrum still requires controlled differentiation/Legendre evaluation and, for a Euclidean Hausdorff-spectrum interpretation, the geometric coding/separation hypotheses. The pressure formalism is established; the identification with the physical PSU spectrum remains a model claim to test.

## 8. Metric transport, independent connection, and torsion observable

For (v=(b,s)), put
[
D_v=operatorname{diag}(Phi(b,s)),qquad h_v=D_v^TD_v.
]
All diagonal entries are nonzero. The reference transport
[
U_{wleftarrow v}=D_w^{-1}D_v
]
obeys
[
U_{wleftarrow v}^T h_w U_{wleftarrow v}=h_v.
]
It is a pure-gauge, path-telescoping reference transport and has trivial holonomy around every closed path. It is not the independent Cartan connection and does not produce torsion.

For a separate rotational connection ansatz, assign each directed edge an axis (m_{sigma(e)}) and set
[
Omega_e=exp!left(kappalog(r_e)[m_{sigma(e)}]_	imesight),
qquad Omega_{ar e}=Omega_e^{-1},
]
where ([m]_	imes x=m	imes x). For a square with successive directions (i,j), the face holonomy is
[
W_{ij}=Omega_iOmega_jOmega_i^{-1}Omega_j^{-1}.
]
For small angles (	heta_i=kappalog r_i),
[
W_{ij}=I+	heta_i	heta_j[[m_i]_	imes,[m_j]_	imes]+O(|	heta|^3).
]
Nonparallel Fuller axes make a nontrivial commutator possible; nonzero curvature must still be checked for the actual edge assignment and face.

A discrete torsion observable must be defined using the coframe/edge displacement and the independent connection, for example as the covariant closure defect of the two transported edge vectors around an oriented square. It is not identified with the curvature commutator. A full Cartan discretization must specify the coframe variables, orientation, face transport convention, and gauge transformation laws before this expression can be promoted to a theorem.

## 9. Status ledger

| Item | Status |
|---|---|
| Explicit golden-coordinate (p_b) reconstruction | Constructed; new reconstruction, not recovered old file |
| 64-state sign-fibre map and Anti-Twin pairing | Algebraically verified |
| Covariance (5I_3/4) and normalized (I_3/4) | Numerically verified from explicit coordinates |
| Q6 counts (V=64,E=192,F_2=240), graph cycle rank 129 | Exact combinatorics |
| 13 distinct edge lengths | Numerically verified from exact formulas |
| Fuller cuboctahedral six-axis tight frame | Exact identity |
| Markov kernel and path-space measure | Defined |
| Transfer matrix and pressure root | Defined; numerical (	au(q)) audit included |
| Nontrivial multifractal spectrum | Candidate supported by pressure data; full (f(alpha)) audit pending |
| Euclidean graph-directed PSU embedding | Open |
| Weighted Fuller isotropy | Open |
| Independent Cartan connection and discrete torsion | Ansatz/observable programme; full gauge-covariant construction open |
| 4D Lorentzian complex, action variation, spin lift, Mosco/continuum limit | Open |

## 10. Reproduction

From the repository root:

```bash
python scripts/psu_q6_fuller_multifractal.py
python scripts/psu_q6_fuller_multifractal.py --spectrum
```

The script asserts the 64 distinct states, 192 undirected Q6 edges, 240 square faces, graph cycle rank 129, both covariance normalizations, the 3+10 split of the 13 edge lengths, and stochastic row sums. It computes the pressure-root table with NumPy/SciPy.

No theorem number is assigned in this note: it is a research construction and computational audit, not a proved theorem.
