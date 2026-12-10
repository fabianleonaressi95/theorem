# T239 — Canonical Borel fibration and Leray–Serre calculation with V6 coefficients

**Status: EXACT_CERTIFICATE for the two explicitly tested actions on (T^6).**  
**Related:** H2 issue #1232, H3 issue #1233, T201, T212, T216, T217, T238.  
**Audit:** `scripts/audits/audit_q6_h3_borel_serre_v6.py`  
**Certificate:** `audits/Q6_H3_BOREL_SERRE_V6.json`

## 1. The actual fibration

For a finite group (G=(B_3\times B_3)\rtimes C_2), (|G|=4608), acting continuously on (T^6=(S^1)^6), the universal principal bundle (EG\to BG) gives the associated bundle
\[
T^6\longrightarrow E_G:=EG\times_G T^6
\overset{p}{\longrightarrow}BG,
\qquad [e,x]\longmapsto[e].
\]
The fiber over the base point ([e_0]) is (T^6), via (x\mapsto[e_0,x]). The structure group is (G). The action of (pi_1(BG)=G) on the fiber cohomology is the action induced by the chosen action on (T^6).

Let (V_6) be the rational (G)-module certified in H1. Use the local system on (BG) associated to (V_6), pulled back to (E_G). The Serre spectral sequence is
\[
E_2^{p,q}
=H^p\!\left(G;H^q(T^6;\mathbb Q)\otimes V_6\right)
\Longrightarrow H^{p+q}(E_G;p^*\mathcal V_6).
\]
The action on the coefficient module is diagonal: monodromy on (H^q(T^6;\mathbb Q)) together with the given (V_6)-representation.

The fiber has finite CW type and the base is a CW classifying space. The first-quadrant Serre spectral sequence converges to the associated graded of the total cohomology with its standard filtration; each total degree has a finite filtration.

## 2. Exact collapse of the spectral sequence

Since (G) is finite and the coefficient field is (mathbb Q), the invariants functor is exact by the averaging idempotent
\[
P_G=\frac1{|G|}\sum_{g\in G}g.
\]
Thus
\[
H^p(G;M)=0\quad(p>0)
\]
for every rational (G)-module (M). Only the column (p=0) can remain:
\[
E_2^{0,q}
=\left(\Lambda^q H^1(T^6;\mathbb Q)\otimes V_6\right)^G.
\]

The exact H2 character audit computes the seven invariant multiplicities (q=0,\ldots,6). They are all zero for both candidate lifts recorded in T212:
- signed coordinate reflections on (H^1);
- coordinate permutations, with bit-flip translations acting trivially on (H^1).

Consequently every (E_2^{p,q}) is zero. Hence every differential, including every possible transgression, is zero; there are no extension problems; and
\[
H_G^n(T^6;V_6)=0\qquad\text{for all }n.
\]
This is an (E_2)-vanishing theorem for this coefficient system and these two actions, not a nonzero-class survival statement.

## 3. Why this is not the métro fibration

Theorem 9.2 and the manifold métro construction in Adiprasito §§9.2–9.4 do not assume a fibration (F\to E\to B). The relevant proof obligations are instead:
1. a fixed PL manifold and a codimension-zero métro;
2. regular-neighbourhood and strong-deformation-retraction identities for all required star unions;
3. boundary and terminal-link conditions;
4. ambient homology-injection conditions (5′)–(6′);
5. the Artinian reduction modulo the interior socle and the required Lefschetz isomorphisms / biased Poincaré pairings.

The two Q6 targets remain distinct:
- **Track A:** (M_3=D(H)\cong\#^{129}(S^1\times S^2)), with its genus-129 core. No metro fibration (F\to E\to B) has been defined by the existing handlebody certificates.
- **Track B:** (M_6=D([0,1]^6)\cong S^6), with (Delta=C^{(2)}). No metro fibration has been defined by the cubical railway/link screens.

The Borel fibration above is a valid associated bundle, but its fiber is the torus (T^6), its base is (BG), and its total space is (EG\times_G T^6). None is the manifold métro, its regular-neighbourhood piece, or the ambient target in either Adiprasito track. Therefore this calculation cannot certify Conditions (1)–(3), the (H_0/H_1) railway gates, the global face ring, or any of the four Track-B Lefschetz maps.

**Conclusion:** H3 is **EXACT_CERTIFICATE** for the canonical Borel fibration of the two specified torus actions. H3 does not produce a new fibration for Adiprasito's métro; that proposed geometric route is **OPEN / not currently defined**, and it is not required by the statement of Theorem 9.2.

**Scope note:** This is the specified rational Borel calculation for the two recorded torus actions.
