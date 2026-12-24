# Fano–Singer oriented incidence and the heptagonal bipyramid

**Status: RESEARCH / CONDITIONAL.** This note records an exact finite incidence construction and an explicit negative test. It does not claim a Euclidean realization of Fano semirays or a face-preserving identification with the bipyramid.

## 1. Objects and terminology

We distinguish: (i) Fano points; (ii) Fano projective lines; (iii) oriented combinatorial rays attached to point–line incidences; (iv) ordinary Euclidean rays and complete Euclidean lines.

The Fano plane is an abstract finite incidence structure. Its lines are triples of points, not continuous Euclidean lines. In this note, an **oriented combinatorial ray** means a point–line flag equipped with a chosen successor on that finite three-point line. It is not an infinite Euclidean half-line. A Euclidean realization would require additional ambient geometry; none is asserted here. The Fano matroid is not representable over the real numbers.

## 2. Fano plane on Z/7Z

Let
\[
P=\mathbb Z/7\mathbb Z,\qquad L_i=\{i,i+1,i+3\}\quad(i\in\mathbb Z/7\mathbb Z).
\]
Set \(L=\{L_0,\ldots,L_6\}\), with incidence \(p\,I\,L_i\) iff \(p\in L_i\).

The seven lines are
\[
\begin{array}{lll}
L_0=\{0,1,3\},&L_1=\{1,2,4\},&L_2=\{2,3,5\},\\
L_3=\{3,4,6\},&L_4=\{4,5,0\},&L_5=\{5,6,1\},\\
L_6=\{6,0,2\}.&&
\end{array}
\]
This is the cyclic difference-set model of the Fano plane. Every line contains three points; every point lies on three lines; every pair of distinct points lies on exactly one line. Thus there are 7·3 = 21 point–line incidences (flags).

Let H be the 7×7 incidence matrix, with rows indexed by points and columns by lines:
\[
H_{p,i}=1\iff p\in L_i.
\]
Then
\[
HH^T=2I_7+J_7.
\]
The diagonal entries are 3 and the off-diagonal entries are 1. In particular H has real rank 7.

## 3. Oriented combinatorial rays

Write \(s_0=0,s_1=1,s_2=3\). Index the 21 flags by
\[
X=\{(i,a):i\in\mathbb Z_7,\ a\in\{0,1,2\}\},\qquad
p(i,a)=i+s_a\pmod7.
\]
The flag (i,a) represents the incidence (p(i,a), L_i).

Choose a cyclic orientation on each three-point line:
\[
i\longrightarrow i+1\longrightarrow i+3\longrightarrow i.
\]
Equivalently, on L_i define the successor i↦i+1, i+1↦i+3, i+3↦i. For each flag (p,L_i), define its oriented combinatorial ray as the directed step from p to its successor on L_i. This gives exactly three oriented combinatorial rays at each point and 21 in total.

**Terminological safeguard:** these are directed incidence steps on a finite three-point line. They are not Euclidean half-lines. In an ordinary Euclidean line, a point has two opposite rays along that line; that is a different notion.

## 4. Singer action

Define τ(p)=p+1 mod 7. Then τ(L_i)=L_(i+1), and T(i,a)=(i+1,a). The chosen cyclic orientation is shift-invariant. Its permutation matrix is
\[
P=C_7\otimes I_3,\qquad P^7=I_{21}.
\]
The action is free on the 21 flags and has three orbits, each of size seven (one for each local label a).

## 5. Flag adjacency operator

Define a graph on X by declaring two distinct flags adjacent when they share their Fano point or their Fano line. Its adjacency matrix is
\[
A_{(i,a),(j,b)}=
\begin{cases}
1,&i=j,\ a\ne b,\\
1,&i\ne j,\ i+s_a=j+s_b\pmod7,\\
0,&\text{otherwise}.
\end{cases}
\]
The two nonzero cases are disjoint. Each flag has two other flags on its line and two other flags at its point. Hence A is symmetric, has zero diagonal, is 4-regular, and has 84 ordered nonzero entries, i.e. 42 undirected edges. This graph is the line graph of the 14-vertex, 21-edge Fano incidence (Heawood) graph.

Simultaneous translation of all point and line labels preserves incidence, so
\[
AP=PA.
\]

## 6. Heptagonal bipyramid and a set-theoretic bijection

Let the bipyramid vertices be N,S,v_0,...,v_6. Its 21 edges are
\[
e_i=\{v_i,v_{i+1}\},\quad t_i=\{N,v_i\},\quad b_i=\{S,v_i\}.
\]
There are seven edges of each type.

Define a bijection Φ:X→E by
\[
\Phi(i,0)=e_i,\qquad \Phi(i,1)=t_{i+1},\qquad \Phi(i,2)=b_{i+3},
\]
with indices modulo 7. It is bijective because each of the three edge families is hit exactly once as i varies.

Let M be its permutation matrix, with rows indexed by flags and columns by bipyramid edges:
\[
M_{x,e}=1\iff e=\Phi(x).
\]
Then MM^T=M^TM=I_21. Transport the flag adjacency to the edge set by
\[
A_B=M^TAM.
\]
The Singer action transports to P_B=M^TPM, and A_B P_B=P_B A_B. This establishes an equivariant bijection of sets with a transported graph structure. It does not by itself establish an isomorphism with the natural edge-adjacency graph of the bipyramid.

## 7. Face–edge incidence test: explicit negative result

The 14 triangular faces are
\[
F_i^+=(N,v_i,v_{i+1}),\qquad F_i^-=(S,v_i,v_{i+1}).
\]
Let B be the 14×21 face–edge incidence matrix. Each row has three 1s; each column has two 1s. The natural adjacency matrix on bipyramid edges, where two edges are adjacent when they belong to a common triangular face, is
\[
C=B^TB-2I_{21}.
\]
It is symmetric, has zero diagonal, is 4-regular, and has 84 ordered nonzero entries.

For the explicit bijection Φ above, direct finite calculation gives A_B ≠ C. Their supports overlap in exactly 42 ordered entries. Both have 84 ordered nonzero entries, and there are 84 entries at which they differ. More decisively, the fourth spectral moments differ: tr(A^4)=588 whereas tr(C^4)=644. Since trace of the fourth power is invariant under graph isomorphism (indeed under matrix conjugation by any permutation), the two 4-regular graphs are **not isomorphic**. Consequently no bijection—Singer-equivariant or otherwise—can identify the Fano flag-adjacency graph with the natural bipyramid edge-adjacency graph.

## 8. Exact verification script (Python standard library)

The script below checks the finite incidence identities, flag graph, bijection, bipyramid face–edge incidence, and the negative adjacency result.

~~~python
n = 7
s = (0, 1, 3)
X = [(i, a) for i in range(n) for a in range(3)]

def point(flag):
    i, a = flag
    return (i + s[a]) % n

# Fano incidence matrix
H = [[int((p - i) % n in s) for i in range(n)] for p in range(n)]
assert all(sum(row) == 3 for row in H)
assert all(sum(H[p][i] for p in range(n)) == 3 for i in range(n))
for p in range(n):
    for q in range(n):
        dot = sum(H[p][i] * H[q][i] for i in range(n))
        assert dot == (3 if p == q else 1)

# Flag adjacency
A = [[0] * 21 for _ in range(21)]
for r, x in enumerate(X):
    i, a = x
    for c, y in enumerate(X):
        j, b = y
        if r != c and (i == j or point(x) == point(y)):
            A[r][c] = 1

assert all(A[r][c] == A[c][r] for r in range(21) for c in range(21))
assert all(A[r][r] == 0 for r in range(21))
assert all(sum(row) == 4 for row in A)
assert sum(map(sum, A)) == 84

# Flag-to-edge bijection: e_i=0..6, t_i=7..13, b_i=14..20
phi = []
for i, a in X:
    if a == 0:
        phi.append(i)
    elif a == 1:
        phi.append(7 + (i + 1) % n)
    else:
        phi.append(14 + (i + 3) % n)
assert sorted(phi) == list(range(21))

# Transport adjacency to bipyramid edges
AB = [[A[phi.index(e)][phi.index(f)] for f in range(21)]
      for e in range(21)]

# Singer shift on flags
shift_flag = [X.index(((i + 1) % n, a)) for i, a in X]
assert sorted(shift_flag) == list(range(21))
assert all(A[r][c] == A[shift_flag[r]][shift_flag[c]]
           for r in range(21) for c in range(21))
for r in range(21):
    q = r
    for _ in range(7):
        q = shift_flag[q]
    assert q == r

# Bipyramid face-edge incidence B (rows F_i^+, F_i^-)
B = [[0] * 21 for _ in range(14)]
for i in range(n):
    B[i][i] = 1
    B[i][7 + i] = 1
    B[i][7 + (i + 1) % n] = 1
    B[7 + i][i] = 1
    B[7 + i][14 + i] = 1
    B[7 + i][14 + (i + 1) % n] = 1

assert all(sum(row) == 3 for row in B)
assert all(sum(B[f][e] for f in range(14)) == 2 for e in range(21))
C = [[sum(B[f][e] * B[f][g] for f in range(14))
      - (2 if e == g else 0) for g in range(21)] for e in range(21)]
assert all(sum(row) == 4 for row in C)
assert sum(map(sum, C)) == 84

# Fourth spectral moments are graph-isomorphism invariants.
def matmul(U, V):
    return [[sum(U[i][k] * V[k][j] for k in range(21))
             for j in range(21)] for i in range(21)]

def trace_power_four(U):
    U2 = matmul(U, U)
    U4 = matmul(U2, U2)
    return sum(U4[i][i] for i in range(21))

trA4 = trace_power_four(A)
trC4 = trace_power_four(C)
assert trA4 == 588
assert trC4 == 644
assert trA4 != trC4

# The proposed bijection is NOT a face-edge adjacency isomorphism.
assert AB != C
assert sum(AB[e][f] != C[e][f]
           for e in range(21) for f in range(21)) == 84
assert sum(AB[e][f] * C[e][f]
           for e in range(21) for f in range(21)) == 42

print("PASS: Fano incidence, 21 flags, flag graph, Singer invariance.")
print("PASS: explicit flag-edge bijection and bipyramid incidence.")
print("PASS: fourth moments tr(A^4)=588 and tr(C^4)=644.")
print("CONFIRMED: no graph isomorphism exists, hence no Singer-equivariant one.")
~~~

## 9. Epistemic status and next tasks

- **EXACT_COMBINATORIAL:** Fano incidence model, 21 flags, cyclic orientation on each finite line, 4-regular flag graph, Singer invariance, and explicit flag–edge bijection.
- **EXACT_NEGATIVE_CHECK:** the displayed bijection does not preserve natural face–edge adjacency; moreover, tr(A^4)=588 and tr(C^4)=644 prove that the two adjacency graphs are not isomorphic under any bijection.
- **NOT CLAIMED:** a Euclidean realization by 21 ordinary semirays; an incidence-preserving geometric identification of Fano and bipyramid; a face-preserving isomorphism.
- **CLOSED NEGATIVE RESULT:** no graph isomorphism, and therefore no Singer-equivariant graph isomorphism, exists between these two adjacency graphs.
- **OPEN:** specify any intended Euclidean/projective ambient construction and its ray equivalence relation; investigate alternative incidence structures or operators if a face-preserving correspondence is still desired.

No merge is implied by this research note.
