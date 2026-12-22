# T276-N — Ext^1 comparison for the restricted A4 modules

## Result

Over \\(k=\\mathbb F_2\\), let \\(M_6=k[A_4/C_2]\\), and let \\(P(1),P(2)\\) be the two projective indecomposable summands of the regular module, of dimensions 4 and 8.

T276-M established
\\[
Q_{\\rm GAP}\\downarrow_{A_4}\\cong
6M_6\\oplus2P(1)\\oplus2P(2),
\\qquad
k[C_{60}]\\downarrow_{A_4}\\cong5P(1)\\oplus5P(2).
\\]

The only nonzero first extension space between these indecomposable types is
\\[
\\boxed{\\dim_k\\operatorname{Ext}^1_{k[A_4]}(M_6,M_6)=2.}
\\]
All Ext^1 spaces involving either projective indecomposable vanish. Consequently,
\\[
\\boxed{\\dim_k\\operatorname{Ext}^1_{k[A_4]}(Q_{\\rm GAP},Q_{\\rm GAP})=72,}
\\qquad
\\boxed{\\operatorname{Ext}^1_{k[A_4]}(k[C_{60}],k[C_{60}])=0.}
\\]

## Proof of the M6 calculation

Put \\(G=A_4\\), \\(H=C_2\\), and \\(M_6=\\operatorname{Ind}_H^G k\\). Since induction is exact and sends projectives to projectives, adjunction on projective resolutions gives
\\[
\\operatorname{Ext}^1_G(\\operatorname{Ind}_H^G k,N)
\\cong
\\operatorname{Ext}^1_H(k,\\operatorname{Res}_H^G N).
\\]
Apply this with \\(N=M_6\\). Mackey's formula gives
\\[
\\operatorname{Res}_H^G\\operatorname{Ind}_H^G k
\\cong
\\bigoplus_{HgH\\in H\\backslash G/H}
\\operatorname{Ind}_{H\\cap gHg^{-1}}^H k.
\\]
For a subgroup \\(H=C_2\\) in \\(A_4\\), its normalizer has order 4. There are exactly two double cosets with intersection order 2, and two with trivial intersection. Thus
\\[
\\operatorname{Res}_H^G M_6
\\cong 2k\\oplus2k[H].
\\]
Over \\(k=\\mathbb F_2\\), \\(\\dim H^1(C_2,k)=1\\), while \\(H^1(C_2,k[H])=0\\) because the regular module is projective (equivalently by Shapiro, since the trivial subgroup has no positive cohomology). Hence
\\[
\\dim\\operatorname{Ext}^1_G(M_6,M_6)=2.
\\]

## Vanishing for projective summands

The group algebra \\(k[G]\\) is a finite-dimensional symmetric algebra, hence self-injective. Its projective modules are injective as well. Therefore Ext^1 vanishes if either argument is projective. This applies to \\(P(1)\\) and \\(P(2)\\).

By additivity in both arguments, six copies of \\(M_6\\) contribute \\(6\\times6\\times2=72\\) dimensions to the self-Ext space of Q6. The C60 restriction is a direct sum of projectives, so its self-Ext^1 vanishes.

## Exact finite-group checkpoint

The accompanying script enumerates A4 as even permutations on four letters, fixes a subgroup C2, computes its normalizer and all double cosets, and checks the intersection profile:
- two double cosets with intersection C2;
- two double cosets with trivial intersection;
- normalizer order 4.

The Ext dimensions then follow from the stated Mackey-Shapiro and projective-injective arguments. The script is an exact combinatorial certificate for the finite-group input; the homological-algebra deductions are proved in this note.

## Scope

**EXACT_CERTIFICATE + PROVED:** exact subgroup/double-coset enumeration and the Ext^1 deductions above. This is a comparison of restricted \\(k[A_4]\\)-modules. It is not an A5-equivariant identification or a geometric C60-Q6 correspondence.
