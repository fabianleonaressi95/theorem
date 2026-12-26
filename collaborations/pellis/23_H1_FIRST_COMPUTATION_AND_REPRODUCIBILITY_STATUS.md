# First H^1(A5,Q*) computation: preliminary record and reproducibility requirements

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 21–22  
**Target:** PR #1973, branch `research/vesica-triphase-icosahedral-q6`  
**Status:** PRELIMINARY COMPUTATIONAL REPORT — NOT YET REPRODUCIBILITY-VERIFIED

## 1. Purpose

For each of the four possible five-dimensional quotients
[
Qin{W_1oplusmathbf 1,;W_2oplusmathbf 1,;E_1,;E_2},
]
the six-dimensional modules with invariant line are extensions
[
0longrightarrowmathbf 1longrightarrow Vlongrightarrow Qlongrightarrow0,
]
classified, with the quotient and kernel fixed, by
[
operatorname{Ext}^1_{mathbb F_2[A_5]}(Q,mathbf 1)
cong H^1(A_5,Q^*).
]

This note records the first reported linear-algebra output and specifies the checks required before treating it as an exact certificate.

## 2. Cocycle convention

Use row covectors and block matrices
[
ho(g)=egin{pmatrix}1&b_g\0&A_gend{pmatrix}.
]
Then
[
A_{gh}=A_gA_h,qquad b_{gh}=b_h+b_gA_h.
]
For a presentation
[
A_5=langle s,tmid s^2=t^3=(st)^5=1angle,
]
a cocycle is determined by (b_s,b_tinmathbb F_2^{1	imes5}). Each relator must be evaluated recursively with the displayed product convention. The resulting linear equations define (Z^1). Coboundaries are obtained by varying a row vector (win Q^*), with
[
delta w(g)=wA_g-w.
]
Their span is (B^1), and
[
dim H^1=dim Z^1-dim B^1.
]

## 3. Preliminary output reported for the split quotients

The first calculation reported the following dimensions:

| Quotient | Reported (dim Z^1) | Reported (dim B^1) | Reported (dim H^1) |
|---|---:|---:|---:|
| (W_1oplusmathbf1) | 4 | 4 | 0 |
| (W_2oplusmathbf1) | 6 | 4 | 2 |

These values are **provisional**. The generating matrices, explicit coefficient matrices, row-reduction certificates, and an independently executable script have not yet been attached to this report. They must therefore not be cited as a completed or independently verified classification.

The first row is consistent with the AOV statement that (W_1) is projective/injective, which forces the corresponding extension to split. This consistency check is not a substitute for reproducing the computation.

For the second row, the reported value (dim H^1=2), if confirmed, gives four cohomology classes before quotienting by the action of (operatorname{Aut}_{A_5}(Q)). It does not imply four non-isomorphic six-dimensional modules.

## 4. Required reproducibility checks

Before upgrading this report to EXACT_CERTIFICATE:

1. Record explicit (5\times5) generator matrices for each quotient and verify their defining relators.
2. Verify that the matrices generate a group of order exactly (60), with the (A_5) conjugacy-class sizes (1,15,20,12,12).
3. Construct the relator equations by recursive cocycle multiplication, not by an unverified closed-form convention.
4. Compute bases of (Z^1) and (B^1) over (mathbb F_2); record the actual ranks and verify (B^1\subseteq Z^1).
5. Produce explicit representatives for a basis of (H^1).
6. For every cohomology class, construct the (6\times6) block matrices and check the presentation and group order.
7. Compute the odd-sector fixed-point counts on all conjugacy classes and the two icosahedral multiplicities exactly in (mathbb Q(\sqrt5)).
8. Identify equivalent extensions under (operatorname{Aut}_{A_5}(Q)).

The same procedure must then be carried out for the two indecomposable five-dimensional quotients (E_1,E_2).

## 5. Epistemic status

| Statement | Status |
|---|---|
| Extension classes with fixed kernel and quotient are parametrized by (H^1(A_5,Q^*)) | PROVED |
| Cocycle convention and relator-linearization procedure above | PROVED |
| Reported dimensions for (W_1\oplus\mathbf1) and (W_2\oplus\mathbf1) | NUMERIC / REPRODUCIBILITY PENDING |
| Explicit representatives and classification modulo quotient automorphisms | OPEN |
| (H^1(A_5,E_1^*)) and (H^1(A_5,E_2^*)) | OPEN |
| Universal conclusion for all faithful six-dimensional actions fixing (j) | OPEN |

## 6. Reference

K. K. S. Andersen, B. Oliver, J. Ventura, *Reduced fusion systems over 2-groups of small order*, Appendix A, especially Lemma A.8 and the discussion immediately following its proof. The paper states that there are two indecomposable five-dimensional modules satisfying the relevant hypothesis, and three such six-dimensional modules. The five-dimensional quotient reduction used in the present programme is recorded separately in note 22.
