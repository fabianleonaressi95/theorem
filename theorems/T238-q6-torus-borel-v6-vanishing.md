# T238 — Exact Borel V6-coefficient vanishing on the six-torus

**Status: EXACT_CERTIFICATE for both explicit signed/unsigned coordinate actions tested.**  
**Related:** H2 issue #1232, T212, T216, T236, T237.  
**Audit:** `scripts/audits/audit_q6_h2_torus_borel_v6.py`  
**Certificate:** `audits/Q6_H2_T6_BOREL_V6.json`

## 1. Borel spectral sequence

Let (G=(B_3\times B_3)\rtimes C_2), (|G|=4608), act on (T^6=(S^1)^6). Let (V_6) be the rational irreducible representation from H1/T236. For the associated local coefficient system, the Borel spectral sequence has
\[
E_2^{p,q}=H^p\!\left(G;H^q(T^6;\mathbb Q)\otimes V_6^*\right)
\Longrightarrow H_G^{p+q}(T^6;V_6).
\]
Because (G) is finite and the coefficient field is (mathbb Q), (H^p(G;M)=0) for every rational (G)-module (M) and every (p>0). Thus only the invariant spaces
\[
E_2^{0,q}=\left(\Lambda^q H^1(T^6;\mathbb Q)\otimes V_6^*\right)^G
\]
can remain.

The audit computes the exact integer character inner products for every (q=0,\ldots,6), using the exact integral matrices defining (V_6) and exact signed-permutation cycle characters for the exterior powers. The character of (V_6^*) is computed from inverse group elements; self-duality is checked rather than assumed.

## 2. Sign/translation convention audit

There is a convention discrepancy in the existing T212 source: its prose says bit flips act as translations and hence trivially on (H^1), while its `sp6_matrix` routine retains them as signs. To avoid silently choosing one interpretation, the audit computes both:
1. signed coordinate reflections on (H^1);
2. coordinate permutations with bit-flip translations acting trivially on (H^1).

For both actions, all seven exact character inner products are zero. The result is therefore robust under this specific convention choice, although the intended geometric lift still needs to be frozen in the T212/T217 documentation.

## 3. Exact result

For both tested actions,
\[
\dim\left(\Lambda^q H^1(T^6;\mathbb Q)\otimes V_6^*\right)^G=0
\quad(q=0,\ldots,6).
\]
Consequently the entire (E_2)-page is zero and
\[
H_G^k(T^6;V_6)=0\quad\text{for every }k.
\]
There are no differentials or extension problems: the spectral sequence is already zero on (E_2).

## 4. Scope

This is an exact Borel calculation for the two explicit coordinate actions above. It is distinct from:
- T237, the Borel construction of the discrete 64-vertex set, where (H_G^0(X;V_6)\cong\mathbb Q);
- T217, the age-graded fixed-subtorus orbifold construction;
- the Artinian/socle face-ring quotients on the two manifold targets in Adiprasito 9.2.

The mismatch in T212's action convention must be resolved before claiming that this is the unique intended torus action. The geometric bridge from either Borel model to Adiprasito's manifold hypotheses remains **OPEN**.
