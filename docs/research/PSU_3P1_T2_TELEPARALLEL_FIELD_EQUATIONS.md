# PSU–Anti-Twin: 3+1D T2 teleparallel field equations and throat constraint

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the Einstein tensor of the stated diagonal metric and the resulting TEGR-equivalent field-equation components; `EXACT_CERTIFICATE` for the negative throat density and radial NEC violation under the stated positive parameters and smooth positive lapse; `OPEN` for deriving a unique lapse (N(l)), because no PSU–Anti-Twin matter action, equation of state, or complete stress tensor has yet been supplied.

## 1. Scope and convention

Keep the existing (3+1)-dimensional metric and its fixed scale factors:
[
ds^2=-N(l)^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
]
[
H_1=c_1sqrt{r_0^2+l^2},qquad
H_2=c_2igl(R+sqrt{r_0^2+l^2}igr),
]
with (r_0,R,c_1,c_2>0), (N(l)>0), and (N) smooth. Coordinates (x,y) are periodic.

Use the TEGR convention in which the teleparallel action (including its standard boundary-equivalent formulation) yields exactly the Einstein equations
[
G_{mu
u}=8pi G_N T_{mu
u}.
]
The vanishing Weitzenböck curvature is a kinematic identity and does **not** set the Levi-Civita Einstein tensor to zero. No matter equation of state is assumed.

Define the logarithmic rates
[
u=rac{N'}N,qquad a=rac{H_1'}{H_1}=a_1=rac{l}{r^2},
qquad b=rac{H_2'}{H_2}=a_2=rac{l}{r(R+r)},
quad r=sqrt{r_0^2+l^2}.
]
The PSU anisotropy identity remains (a_3=a-b), so (a_1=a_2+a_3).

## 2. Exact orthonormal field equations

For a diagonal orthonormal stress tensor
[
T_{hat ahat b}=operatorname{diag}(ho,p_l,p_x,p_y),
]
the independent Einstein tensor components give
[
oxed{8pi G_Nho=-(a'+b'+a^2+b^2+ab),}
]
[
oxed{8pi G_Np_l=u(a+b)+ab,}
]
[
oxed{8pi G_Np_x=u'+u^2+b'+b^2+ub,}
]
[
oxed{8pi G_Np_y=u'+u^2+a'+a^2+ua.}
]
These are the complete four diagonal equations for this ansatz; the symbolic audit constructs the metric Christoffels, Ricci tensor, scalar curvature, and Einstein tensor independently, then checks all four expressions exactly.

The density equation is independent of (N). The radial-pressure equation can be rearranged, only where (a+b
e0), as
[
u=rac{8pi G_Np_l-ab}{a+b}.
]
At the reflection-symmetric throat (l=0), (a+b=0), so this rearrangement is singular and cannot be used to assign a value to (u(0)). Smooth even (N) gives (u(0)=0), but this is a parity/regularity condition, not a field-equation derivation of the lapse profile.

## 3. Exact throat obstruction: radial NEC

At the throat,
[
a(0)=b(0)=0,qquad
a'(0)=rac1{r_0^2},qquad
b'(0)=rac1{r_0(R+r_0)}.
]
Consequently,
[
oxed{ho(0)=
-rac1{8pi G_N}left(
rac1{r_0^2}+rac1{r_0(R+r_0)}
ight)<0,}
qquad
oxed{p_l(0)=0.}
]
Thus the radial null-energy combination is
[
oxed{(ho+p_l)_{l=0}<0.}
]
This is an exact geometric obstruction for this static (T^2)-throat ansatz: in TEGR/GR it requires radial NEC-violating support at the throat. It is not a statement that a particular PSU matter model has already been derived. Any proposed PSU–Anti-Twin source must reproduce this stress component, or the metric ansatz / gravitational action must change.


## 3a. Global exact no-vacuum identity and lapse reconstruction

For the fixed scale factors, the density combination simplifies at every radial point, not only at the throat:
\[
a'+a^2=\frac{H_1''}{H_1}=\frac{r_0^2}{r^4},\quad
b'+b^2=\frac{H_2''}{H_2}=\frac{r_0^2}{r^3(R+r)},\quad
ab=\frac{l^2}{r^3(R+r)}.
\]
Using \(r^2=r_0^2+l^2\),
\[
\boxed{a'+b'+a^2+b^2+ab
=\frac{r_0^2}{r^4}+\frac1{r(R+r)}>0.}
\]
Therefore
\[
\boxed{\rho(l)=-\frac1{8\pi G_N}
\left(\frac{r_0^2}{r(l)^4}+\frac1{r(l)(R+r(l))}\right)<0}
\]
for every finite \(l\), independently of the lapse. No choice of \(N(l)\) can make this fixed spatial geometry a vacuum TEGR/GR solution.

The radial equation can be inverted away from the throat:
\[
u(l)=\frac{8\pi G_Np_l(l)-a(l)b(l)}{a(l)+b(l)},\qquad
N(l)=N_0\exp\!\left(\int_0^l u(s)\,ds\right).
\]
This is a conditional reconstruction from a supplied radial pressure, not a prediction: the quotient must extend smoothly through \(l=0\), and the transverse pressure equations must be satisfied by the same source. For an even smooth lapse, \(u\) is odd and finite; since \(a+b=O(l)\) and \(ab=O(l^2)\), the source must have \(p_l(0)=0\) and sufficient even-order vanishing to keep the quotient regular. The metric still does not select \(p_l\).

## 4. What is and is not determined

The metric fixes the required stress tensor through (G_{mu
u}/(8pi G_N)). Conversely, it does not select a unique (N(l)) without an independent matter model. To determine the lapse dynamically, the next input must be a covariant source action (S_{m PSU}[e,Psi]), its field equations for matter fields (Psi), and the resulting (T_{mu
u}), including any throat-localized layer if a junction is used. A verbal label such as “PSU–Anti-Twin”, a flat Weitzenböck connection, or the Frolov matching normalization is not a substitute for this closure.

Required gates before solving for (N):
1. Specify the PSU and Anti-Twin matter fields and their covariant action.
2. Derive (T_{hat ahat b}), rather than postulating (ho,p_l,p_x,p_y) to fit the metric.
3. Check (
abla_mu T^{mu
u}=0) and the two-ended matching conditions.
4. Verify that the matter model supplies the negative radial NEC at the throat, or explicitly modify the gravitational dynamics.
5. Solve the coupled matter/lapse boundary-value problem with (N>0) and stated asymptotic normalization.

## 5. Reproducibility

Run:
```bash
python scripts/audit_psu_3p1_t2_field_equations.py
python -m unittest tests.test_psu_3p1_t2_field_equations
```

The audit is symbolic and exact. It does not claim a unique lapse, a solved PSU matter model, a Green kernel, or a physical Q6 Hamiltonian.

## 6. Status ledger

| Claim | Status |
|---|---|
| Full diagonal Einstein tensor for the stated (3+1) metric | `EXACT_CERTIFICATE` |
| Four TEGR-equivalent field equations | `EXACT_CERTIFICATE` |
| Negative throat density and radial NEC violation | `EXACT_CERTIFICATE` |
| Unique (N(l)) | `OPEN` — source action/EOS absent |
| PSU–Anti-Twin matter action and stress tensor | `OPEN` |
| Dynamical two-ended matching and throat support | `OPEN` |
