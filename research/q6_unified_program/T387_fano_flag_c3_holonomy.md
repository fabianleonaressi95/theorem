# T387 — Exact Fano-flag C3 equilibrium and line-channel holonomy

**Status:** `EXACT_CERTIFICATE` for the finite algebraic model below. This is not yet a Cartan geometry on Q6 and not a physical foam realization.

## 1. Cyclic Fano model

Use points and line labels in \(\mathbb Z_7\), with difference set
\[
D=\{0,1,3\},\qquad L_i=i+D\pmod 7.
\]
There are seven points, seven lines and 21 incidence flags. Every pair of distinct lines meets in exactly one point.

Assign phase exponents
\[
k(0)=0,\quad k(1)=1,\quad k(3)=2\quad\text{in }\mathbb Z_3.
\]
At the incidence \(p=i+d\in L_i\), put the local unit vector
\[
f_{p,L_i}=\omega^{k(d)},\qquad \omega=e^{2\pi i/3}.
\]
Each line sees the three exponents \(0,1,2\), hence
\[
\sum_{p\in L_i}f_{p,L_i}=1+\omega+\omega^2=0.
\]
This gives seven exact local equilibria. The calculation takes place in the cyclotomic field \(\mathbb Q(\omega)\).

## 2. Incidence transports

For distinct lines \(L_i,L_j\), let their unique intersection be
\(p=i+d_i=j+d_j\pmod 7\). Define the directed line-channel transport
\[
P_{i\to j}=R\!\left(\frac{2\pi}{3}(k(d_j)-k(d_i))\right).
\]
It maps the incidence vector on \(L_i\) at \(p\) to the incidence vector on \(L_j\) at the same point. Also \(P_{j\to i}=P_{i\to j}^{-1}\).

At each Fano point, the three incident line channels form a triangle in the line-intersection graph. Its transport product is the identity because the three phase differences telescope. The exact audit confirms all seven point-star holonomies are zero in \(\mathbb Z_3\).

## 3. Global loop audit

The line-intersection graph is \(K_7\), with 7 vertices, 21 edges and cycle rank
\[
\beta_1(K_7)=21-7+1=15.
\]
Enumerating all 35 triangles gives this exact distribution:

| Holonomy exponent | Number of triangles | Rotation |
|---:|---:|---:|
| 0 | 14 | identity |
| 1 | 7 | \(+120^\circ\) |
| 2 | 14 | \(-120^\circ\) |

The seven concurrent triples (the seven point-stars) all have identity holonomy. Among the 28 nonconcurrent triples, seven happen to have identity holonomy, seven have \(+120^\circ\), and fourteen have \(-120^\circ\).

Thus the local equilibrium equations and all point-star compatibility conditions hold, while the induced connection on the full line-intersection graph is not globally flat.

## 4. Interpretation and limits

This is the first concrete bridge between Fano incidence, vesica/trifase/Plateau local 120-degree balance, and discrete transport/loop holonomy.

It is a finite \(\mathbb Z_3\)-valued rotation model. The nontrivial triangle holonomies are loop invariants of the chosen connection on \(K_7\); they are **not yet** curvature 2-cells of a specified cellular complex, not torsion, and not a physical Cartan connection. To call them Cartan curvature we must choose a 2-complex filling the relevant loops and specify the structure group and representation. To connect with Q6, we must next define an equivariant fibre-module map from the Fano flag module to a Q6 fibre and check the 240 square holonomies.

## 5. Reproduction

Run:
```bash
python3 scripts/audits/q6_fano_flag_c3_holonomy.py
```
The script uses only the Python standard library and integer arithmetic modulo 3; no floating-point trigonometry is used. It asserts the incidence counts, all seven line balances, all seven point-star holonomies, and the complete triangle-holonomy distribution.

The GitHub Actions workflow `.github/workflows/t387-fano-flag-equilibrium.yml` runs this audit and uploads its JSON output as an artifact.

**Epistemic label:** `EXACT_CERTIFICATE` for this explicit finite model; `OPEN` for its lift to Q6, Cartan \(D_{IV}\), foam or Jessen/Jitterbug geometry.
