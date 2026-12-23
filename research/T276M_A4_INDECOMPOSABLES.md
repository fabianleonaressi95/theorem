# T276-M — Indecomposable decomposition of the restricted A4 modules

## Result

Work over \\(k=\\mathbb F_2\\), with the diagonal subgroup \\(A_4\\) used in T276-J/K/L. The exact T276-K decompositions are
\\[
Q_{\\rm GAP}\\downarrow_{A_4}
  \\cong 6k[A_4/C_2]\\oplus 2k[A_4],
\\qquad
k[C_{60}]\\downarrow_{A_4}\\cong 5k[A_4].
\\]

T276-M refines these into indecomposables:
\\[
\\boxed{Q_{\\rm GAP}\\downarrow_{A_4}
  \\cong 6M_6\\oplus 2P(1)\\oplus 2P(2)}
\\]
and
\\[
\\boxed{k[C_{60}]\\downarrow_{A_4}
  \\cong 5P(1)\\oplus 5P(2).}
\\]
Here \\(M_6=k[A_4/C_2]\\) is indecomposable of dimension 6, while the regular module splits as \\(k[A_4]\\cong P(1)\\oplus P(2)\\), with projective indecomposables of dimensions 4 and 8.

## Exact certificates

1. **The 6-dimensional transitive permutation module.** Construct its six cosets and all twelve A4 permutation matrices. Solve the commutation equations \\(XM_g=M_gX\\) over GF(2). The endomorphism algebra has dimension 4. Enumerating all 16 elements of that algebra gives exactly two idempotents, 0 and 1. A module is decomposable iff its endomorphism algebra contains a nontrivial idempotent; hence \\(M_6\\) is indecomposable.

2. **The regular module.** Choose a complement \\(C_3=\\langle c\\rangle\\) in A4 and set
\\[
e_1=1+c+c^2,\\qquad e_2=c+c^2.
\\]
In the group algebra over GF(2), exact multiplication gives \\(e_i^2=e_i\\), \\(e_1e_2=e_2e_1=0\\), and \\(e_1+e_2=1\\). Thus the regular left module splits as \\(k[A_4]e_1\\oplus k[A_4]e_2\\). The two left-ideal dimensions are 4 and 8. For each corner algebra \\(e_i k[A_4]e_i\\), the audit enumerates all elements and finds only the idempotents 0 and \\(e_i\\); hence each \\(e_i\\) is primitive and both summands are indecomposable projective modules.

3. **Comparison.** The Q6 quotient therefore has six nonprojective-looking 6-dimensional indecomposable summands plus two copies of each projective indecomposable. The C60 permutation module has five copies of each projective indecomposable and no 6-dimensional summand. This sharpens the T276-J non-isomorphism: the difference is visible in the indecomposable multiplicities, not in the Jordan–Hölder factors (T276-L).

Dimension checks:
\\[
6\\cdot6+2\\cdot4+2\\cdot8=60,
\\qquad
5\\cdot4+5\\cdot8=60.
\\]

## Scope

- **EXACT_CERTIFICATE:** finite group enumeration, GF(2) centralizer computation, idempotent enumeration, group-algebra products, and left-ideal ranks in the accompanying Python audit.
- This identifies the restricted modules as GF(2)[A4]-modules. It does not construct an A5-equivariant map, a canonical geometric C60-to-Q6 map, or a Q6 Hamming/cubical chain map.
- The labels P(1), P(2) denote the two projective covers corresponding to the 1D and 2D simple modules inflated from A4/V4 ≅ C3.

