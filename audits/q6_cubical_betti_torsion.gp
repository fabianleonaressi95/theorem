\\ Integral torsion certificate for the Q6 cubical 2-skeleton.
\\ Requires PARI/gp. Run from repo root after generating B1.gp, B2.gp
\\ (e.g. with python audits/q6_cubical_betti_exact.py extended to dump
\\ the matrices, or any equivalent exact boundary construction).
\\
\\ Logic: H_1(X^(2); Z) = ker_Z(d1) / im_Z(d2).
\\   K  = Z-basis of ker(d1)               (192 x 129)
\\   X  = coordinates of d2 columns in K  (129 x 240, must be integral)
\\   H  = HNF basis of the lattice col(X) (129 x 129)
\\   det(H) = index [ker d1 : im d2] = |H_1 torsion|
\\   det(H) = 1  =>  H_1(X^(2); Z) = 0  (no torsion)

K = matkerint(B1);
print("ker d1 basis dims: ", matsize(K));

X = matinverseimage(mattranspose(K)*K, mattranspose(K)*B2);
print("X dims: ", matsize(X));
print("K*X - B2 max abs: ", vecmax(abs(K*X - B2)));
bad = 0;
for(i=1, matsize(X)[1], for(j=1, matsize(X)[2],
    if(denominator(X[i,j]) != 1, bad++)));
print("non-integer coordinate entries: ", bad);

H = mathnf(X);
print("HNF basis dims: ", matsize(H));
d = matdet(H);
print("det(H) = ", d);
if(d == 1 || d == -1,
    print("RESULT: H_1 of the cubical 2-skeleton vanishes over Z (torsion-free)."),
    print("RESULT: torsion of order |det H| = ", abs(d), " present."));
