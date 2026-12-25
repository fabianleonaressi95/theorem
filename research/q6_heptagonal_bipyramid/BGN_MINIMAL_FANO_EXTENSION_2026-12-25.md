# Minimal BGN-compatible Fano extension by observability quotient

**Status:** exact algebraic construction; exact rational rank is computed by the audit.  
**Purpose:** repair the failed direct descent \(K:\mathbb Q^{64}\not\to\mathbb Q^7\) without discarding the Fano observation.

## 1. The obstruction to direct descent

Let
\[
\pi:\mathbb Q^{64}\to\mathbb Q^7,\qquad
\pi(e_{(x,y)})=
\begin{cases}
e_{x+y},&x+y\ne0,\\
0,&x+y=0,
\end{cases}
\]
and let \(K=\varepsilon(e^{012}-e^{345})+\varepsilon(e^{012}-e^{345})^*\).
The previous exact witness \(v=e_8-e_{26}\) satisfies \(\pi(v)=0\), but \(\pi(Kv)=e_6\ne0\). Thus the 57-dimensional kernel of \(\pi\) is not \(K\)-invariant.

## 2. Observability map

The BGN annihilator identity gives
\[
K(K^2-I)(K^2-2I)=0
\quad\Longleftrightarrow\quad
K^5=3K^3-2K.
\]
Define the finite observability map
\[
\mathcal O:\mathbb Q^{64}\longrightarrow(\mathbb Q^7)^5,\qquad
\mathcal O(v)=
(\pi v,\pi Kv,\pi K^2v,\pi K^3v,\pi K^4v).
\tag{2.1}
\]
Its matrix is the \(35\times64\) block matrix
\[
\mathcal O=
\begin{pmatrix}
\pi\\
\pi K\\
\pi K^2\\
\pi K^3\\
\pi K^4
\end{pmatrix}.
\]

Let \(N=\ker\mathcal O\). The first block shows \(N\subseteq\ker\pi\). Also \(N\) is \(K\)-invariant: if \(v\in N\), then the first four blocks of \(\mathcal O(Kv)\) vanish by definition, while the last one is
\[
\pi K^5v=3\pi K^3v-2\pi Kv=0.
\]
Therefore \(K\) induces a well-defined endomorphism on
\[
W=\mathbb Q^{64}/N.
\]
Since \(N\subseteq\ker\pi\), the Fano observation factors:
\[
W\xrightarrow{\;\bar\pi\;}\mathbb Q^7,\qquad
\bar\pi([v])=\pi(v).
\]
This map remains surjective.

## 3. Explicit induced operator

On \((\mathbb Q^7)^5\), define the block companion operator
\[
S(z_0,z_1,z_2,z_3,z_4)
=(z_1,z_2,z_3,z_4,-2z_1+3z_3).
\tag{3.1}
\]
Then the annihilator relation gives the exact intertwining identity
\[
\boxed{\mathcal O K=S\mathcal O}.
\tag{3.2}
\]
Thus \(\operatorname{im}\mathcal O\) is \(S\)-invariant, and \(W\cong\operatorname{im}\mathcal O\) carries the induced BGN operator \(S|_{\operatorname{im}\mathcal O}\). Projection to the first seven coordinates recovers \(\pi\).

## 4. Minimality theorem

The subspace \(N\) is not just one possible invariant kernel. It is the **largest \(K\)-invariant subspace contained in \(\ker\pi\)**.

Indeed, if \(M\subseteq\ker\pi\) is \(K\)-invariant, then for every \(v\in M\) and every \(j\ge0\), \(K^jv\in M\subseteq\ker\pi\). In particular \(\pi K^jv=0\) for \(0\le j\le4\), so \(v\in N\). Hence \(M\subseteq N\).

Consequently \(W=\mathbb Q^{64}/N\) is the **smallest-dimensional quotient of the 64-state BGN module through which the seven Fano observations factor and on which \(K\) descends**. Its dimension is
\[
\dim W=\operatorname{rank}\mathcal O,
\]
computed exactly over \(\mathbb Q\) by the accompanying audit. The CI computation gives
\[
\boxed{\dim W=21},\qquad \dim N=43.
\]
Since \(\bar\pi:W\to\mathbb Q^7\) is surjective, its kernel has dimension 14. Thus the minimal BGN-compatible coefficient stalk has 21 dimensions: the seven Fano observations plus a 14-dimensional extension sector.

## 5. Relation to the cellular-sheaf construction

This quotient is the correct coefficient stalk for a BGN-compatible Fano observation. It can replace the naive seven-dimensional Fano stalk in the local-system/sheaf construction. The induced endomorphism is now well-defined. To obtain a full cellular sheaf over \(Q_6^{(2)}\), the next step is to specify the face restrictions using this quotient operator and verify all square compatibility relations; the previous flat transport construction supplies one commuting family, but the physical BGN edge assignments still require independent justification.

## 6. Reproducible audit

Run:
\`\`\`bash
python3 scripts/audits/q6_bgn_minimal_fano_extension.py
python3 -m unittest discover -s tests -p 'test_q6_bgn_minimal_fano_extension.py' -v
\`\`\`
The script computes the exact rational rank of \(\mathcal O\), the quotient dimension, and verifies \(\mathcal O K=S\mathcal O\) as an integer matrix identity.

## 7. Status ledger

| Claim | Status |
|---|---|
| \(N=\ker\mathcal O\subseteq\ker\pi\) | **PROVED** |
| \(N\) is \(K\)-invariant | **PROVED** using \(K^5=3K^3-2K\) |
| \(K\) induces an operator on \(W=\mathbb Q^{64}/N\) | **PROVED** |
| \(\bar\pi:W\to\mathbb Q^7\) is surjective | **PROVED** |
| \(W\) is the minimal quotient retaining \(\pi\) on which \(K\) descends | **PROVED** |
| \(\dim W=21\), \(\dim N=43\), \(\dim\ker\bar\pi=14\) | **EXACT_CERTIFICATE (CI)** |
| Physical interpretation of the induced BGN coefficient stalk | **OPEN** |
| Full Q6–Heawood Hodge intertwining | **OPEN** |
