# Mosco convergence for quadratic Hodge forms on varying discrete complexes

**Preliminary mathematical note for Prof. Fabio Paronetto**  
**Author:** Fabian Leo Naressi  
**Date:** 7 December 2026  
**Status:** research note; the curvilinear refinement theorem is not claimed as proved.

## 1. Purpose and precise question

I would like to identify sufficient—and, if possible, close-to-minimal—hypotheses under which quadratic forms associated with discrete de Rham/Hodge complexes on a sequence of varying cellular or simplicial meshes converge in the sense of Mosco to a continuum Hodge–Dirichlet form.

The motivating case is a family of cubical refinements with non-affine (curvilinear) element maps and mesh-dependent metric/Hodge matrices. The main analytic issues are:

1. identifying the varying finite-dimensional Hilbert spaces with fixed continuum spaces;
2. obtaining uniform stability of the discrete inner products and Hodge operators;
3. proving consistency of both the discrete differential and its adjoint;
4. proving a uniform discrete compactness estimate when spectral convergence, rather than Mosco convergence alone, is required.

The question is deliberately narrower than the full geometric programme. No continuum or physical interpretation is needed for the problem below.

## 2. Discrete and continuum Hilbert complexes

Let \(\Omega\subset\mathbb R^n\) be a bounded Lipschitz domain, or a flat torus in the periodic model. Fix a form degree \(k\in\{0,\ldots,n\}\). Let \(h\to0\) index a family of meshes/complexes.

For each degree \(j\), let \(V_h^j\) be a finite-dimensional cochain space, equipped with an inner product
\[
 (u_h,v_h)_{h,j}=u_h^*M_{h,j}v_h,
 \qquad M_{h,j}=M_{h,j}^*>0.
\]
Let
\[
 d_h^j:V_h^j\longrightarrow V_h^{j+1}
\]
be the discrete exterior derivative. For a genuine cochain complex,
\[
 d_h^{j+1}d_h^j=0.
\]
The discrete codifferential is the Hilbert-space adjoint
\[
 \delta_h^j=(d_h^{j-1})^{*_{h}}:
 V_h^j\longrightarrow V_h^{j-1},
\]
where the adjoint is taken with respect to the degree-dependent inner products.

The degree-\(k\) discrete Hodge form is
\[
 q_h^k(u_h)
 =\|d_h^ku_h\|_{h,k+1}^2
  +\|\delta_h^ku_h\|_{h,k-1}^2,
 \qquad u_h\in V_h^k.
\]
At the endpoints the absent term is omitted. Since the spaces are finite-dimensional, the form domain is all of \(V_h^k\).

The candidate limit Hilbert space is
\[
 H^j=L^2\Lambda^j(\Omega,g),
\]
with a fixed limiting metric \(g\). The continuum form is
\[
 q^k(u)=\|du\|_{L^2(g)}^2+
       \|\delta_g u\|_{L^2(g)}^2,
 \qquad
 D(q^k)=D(d^k)\cap D(\delta_g^k).
\]
A boundary condition/extension of the de Rham complex must be fixed consistently (for example, the minimal or maximal extension). The boundary convention is part of the data.

## 3. Identification of varying spaces and Mosco convergence

Because \(V_h^k\) varies with \(h\), choose injective identification or reconstruction maps
\[
 J_h^j:V_h^j\longrightarrow H^j.
\]
The images need not equal all of \(H^j\). Define an extended form on the fixed Hilbert space:
\[
 Q_h^k(u)=
 \begin{cases}
 q_h^k(v_h),&u=J_h^kv_h,\\
 +\infty,&u\notin J_h^kV_h^k.
 \end{cases}
\]
(If the chosen identification is not injective, the quotient or a canonical representative must be specified.)

Mosco convergence \(Q_h^k\to q^k\) consists of:

- **(M1), weak liminf:** whenever \(u_h\rightharpoonup u\) weakly in \(H^k\),
  \[
  q^k(u)\leq\liminf_{h\to0}Q_h^k(u_h).
  \]
- **(M2), strong recovery:** for every \(u\in H^k\), there is \(u_h\to u\) strongly in \(H^k\) such that
  \[
  \limsup_{h\to0}Q_h^k(u_h)\leq q^k(u).
  \]

For varying Hilbert spaces, an equivalent formulation can be made using the appropriate notion of strong and weak convergence induced by the identification maps. I have written the fixed-space version to make the analytical obligations explicit.

## 4. A candidate abstract route to Mosco

The following is the abstract strategy I would like to validate and, if necessary, correct. It separates stability from approximation.

### 4.1 Uniform equivalence of discrete and transferred inner products

For the degrees \(j=k-1,k,k+1\), require constants independent of \(h\) such that
\[
 c\|v_h\|_{h,j}^2
 \leq \|J_h^jv_h\|_{H^j}^2
 \leq C\|v_h\|_{h,j}^2,
 \qquad 0<c\leq C<\infty.
\]
A stronger near-isometry assumption, useful in perturbative arguments, is
\[
 \left|
 (v_h,w_h)_{h,j}-
 (J_h^jv_h,J_h^jw_h)_{H^j}
 \right|
 \leq \varepsilon_h
 \|v_h\|_{h,j}\|w_h\|_{h,j},
 \qquad \varepsilon_h\to0.
 \tag{A1'}
\]
Uniform equivalence is a stability requirement; convergence of the inner products is a consistency requirement. They should not be conflated.

### 4.2 Consistency of the differential and its adjoint

A commuting diagram for \(d_h\) is useful but does not, by itself, establish consistency of the adjoint. A natural set of graph-approximation requirements is:

- **(R\(_k\)): joint recovery at degree \(k\).** For every \(u\) in a form core of \(q^k\), there are \(v_h\in V_h^k\) such that
  \[
  J_h^kv_h\to u,\qquad
  J_h^{k+1}d_h^kv_h\to du,\qquad
  J_h^{k-1}\delta_h^kv_h\to\delta_gu
  \]
  strongly in the corresponding Hilbert spaces.

- **(R\(_-\)): graph approximation for the incoming differential.** The discrete graph spaces approximate a core of \(D(d^{k-1})\) in the graph norm
  \(\|v\|_{H^{k-1}}+\|dv\|_{H^k}\).

- **(R\(_+\)): graph approximation for the outgoing adjoint.** The corresponding discrete graph spaces approximate a core of \(D(\delta_g^{k+1})\) in the graph norm
  \(\|v\|_{H^{k+1}}+\|\delta_gv\|_{H^k}\).

The exact formulation of (R\(_-\)) and (R\(_+\)) should be adapted to the chosen identifications and operator domains. The important point is that adjoint consistency is an independent issue: it does not follow merely from incidence matrices commuting with interpolation.

### 4.3 Liminf mechanism

For a sequence with bounded \(Q_h^k\)-energy, uniform inner-product stability gives boundedness of the discrete differential and codifferential in their target spaces. Weak compactness then gives weakly convergent subsequences. A discrete integration-by-parts/adjoint argument, together with graph consistency and the fixed boundary convention, is intended to identify the weak limits as \(du\) and \(\delta_gu\). Weak lower semicontinuity of the squared norms yields (M1).

This is the step where a precise discrete adjoint-consistency lemma is needed. It should be stated with all test spaces and boundary terms explicit.

### 4.4 Recovery mechanism

For \(u\) in a form core, (R\(_k\)) gives strong convergence of the field and both energy terms, hence the limsup inequality. A density argument extends recovery to all of \(D(q^k)\). This yields (M2).

**Status:** this is a candidate abstract proof architecture, not a claim that the curvilinear family below has already been shown to satisfy every hypothesis.

## 5. Uniform coercivity: the relevant distinction

The estimate
\[
 q_h^k(u_h)+\|u_h\|_{h,k}^2\geq\|u_h\|_{h,k}^2
\]
is automatic and is not the substantive coercivity question.

The useful estimate is a uniform Gaffney/Poincaré-type inequality, for example
\[
 \|u_h\|_{h,k}^2
 \leq C\left(
 q_h^k(u_h)+\|P_{\mathcal H_h}u_h\|_{h,k}^2
 \right),
 \tag{C}
\]
where \(P_{\mathcal H_h}\) is the orthogonal projection onto the discrete harmonic space and \(C\) is independent of \(h\). Equivalently, one may seek a uniform Poincaré inequality on the orthogonal complement of the harmonic space.

If a uniform positive spectral gap is needed, one must also rule out spurious almost-harmonic modes. Uniform equivalence of the mass-matrix norms alone does not imply (C).

For curvilinear elements, plausible geometric hypotheses include uniform shape regularity and uniform non-degeneracy of element Jacobians. Bounds on derivatives of the element maps may be needed to control the pullback metric and its variation. The precise scale-invariant assumptions are not yet established for the family of interest.

## 6. Uniform compactness: a separate requirement

For spectral convergence, a stronger property is usually needed:

**(AC), discrete compactness.** Every sequence \(u_h\in V_h^k\) satisfying
\[
 \sup_h\left(
 \|u_h\|_{h,k}^2+q_h^k(u_h)
 \right)<\infty
\]
has a subsequence for which \(J_h^ku_h\) converges strongly in \(H^k\).

This is the discrete analogue of a Rellich compactness statement. It must be proved from uniform discrete estimates that prevent high-frequency oscillation, concentration, or loss of mass. It is not a consequence of Mosco convergence alone.

The distinction matters:

- Mosco convergence of closed nonnegative forms gives strong resolvent convergence under the standard fixed-Hilbert-space hypotheses.
- Norm-resolvent convergence and full spectral convergence generally require additional compactness, such as (AC), together with suitable control of kernels and identifications.
- Stability of Betti numbers or dimensions of harmonic spaces is not automatic from Mosco convergence.

## 7. What is known and what remains open in the present programme

The current work contains an abstract Hilbert-complex route based on uniform inner-product control and graph approximation of both the differential and its adjoint. A flat periodic \(P_1\) model on a torus is used as a benchmark for the liminf/recovery strategy.

The target extension is a family of non-affine curvilinear refinements. For that family, the following are **not** claimed as established:

1. uniform stability/convergence of all relevant mass and Hodge matrices;
2. graph consistency of the discrete codifferential;
3. a uniform Gaffney/Poincaré estimate on the complement of the discrete harmonic space;
4. discrete compactness (AC);
5. stability of harmonic dimensions and convergence of the full spectrum.

The chain-complex identity \(d_h^{j+1}d_h^j=0\) is an algebraic property of a genuine cochain complex. It should be checked independently of metric approximation. The adjoint depends on the discrete inner products and therefore changes when the mass/Hodge matrices change.

## 8. Questions on which I would value your advice

1. **Minimal geometric hypotheses.** Which assumptions on curvilinear element maps (uniform Jacobian bounds, shape regularity, derivative bounds, metric convergence) are sufficient to obtain uniform equivalence and convergence of the discrete inner products in all relevant degrees?

2. **Adjoint consistency.** What is the cleanest route to (R\(_+\)) for \(\delta_h\)? Can it be deduced from commuting projections plus uniform mass-matrix consistency, or is a separate graph approximation/inf-sup estimate needed?

3. **Discrete compactness.** For cubical curvilinear complexes and differential forms of degree \(k\), would you recommend a discrete Gaffney inequality, a discrete compactness theorem, a translation estimate for suitable reconstructions, or another approach?

4. **Mosco versus spectral convergence.** Which hypotheses can be weakened if the immediate goal is only Mosco convergence and strong resolvent convergence? Which additional assumptions are indispensable for norm-resolvent or spectral convergence?

5. **Harmonic spaces.** How should one formulate convergence of the harmonic subspaces when the discrete cohomology may vary with \(h\), without inferring stability of Betti numbers from Mosco convergence alone?

A particularly helpful first orientation would be to identify the most decisive lemma to isolate: uniform stability of the Hodge/mass matrices, consistency of the adjoint, or discrete compactness.

## 9. References for the general framework

- D. N. Arnold, R. S. Falk, R. Winther, “Finite Element Exterior Calculus: from Hodge Theory to Numerical Stability,” *Bulletin of the AMS* 47 (2010), 281–354.
- K. Kuwae, T. Shioya, “Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry,” *Communications in Analysis and Geometry* 11 (2003), 599–673.
- U. Mosco, *Complex Potential Theory*, NATO ASI Series C 439, Kluwer, 1994.
- J. He, K. Hu, J. Xu, “Generalized Gaffney inequality and discrete compactness for discrete differential forms,” *Numerische Mathematik* 143 (2019), 781–795, DOI: 10.1007/s00211-019-01076-0.

These references provide the general variational, FEEC, and discrete-compactness background. They are not cited as proving the specific curvilinear-refinement statement posed here.

---

*This note is intended to make one mathematical question independently readable. It does not ask the recipient to assess the full monograph or to endorse any physical interpretation.*
