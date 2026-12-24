#!/usr/bin/env python3
"""Exact audit: Singer-equivariant flag-to-edge incidence obstruction.

Standard library only. Run:
    python3 scripts/audits/fano_singer_flag_edge_incidence_obstruction.py
"""

from itertools import product

N = 7
SHIFTS = (0, 1, 3)
FLAGS = [(i, a) for i in range(N) for a in range(3)]

# Heawood incidence Q: rows P_0..P_6, L_0..L_6; columns (i,a).
Q = [[0] * 21 for _ in range(14)]
for k, (i, a) in enumerate(FLAGS):
    Q[(i + SHIFTS[a]) % N][k] = 1
    Q[N + i][k] = 1

# Bipyramid incidence B: rows F_0+..F_6+, F_0-..F_6-;
# columns e_0..e_6, t_0..t_6, b_0..b_6.
B = [[0] * 21 for _ in range(14)]
for i in range(N):
    # Equatorial edge e_i is shared by F_i+ and F_i-.
    B[i][i] = 1
    B[N + i][i] = 1

    # North spoke t_i belongs to F_(i-1)+ and F_i+.
    B[(i - 1) % N][N + i] = 1
    B[i][N + i] = 1

    # South spoke b_i belongs to F_(i-1)- and F_i-.
    B[N + (i - 1) % N][2 * N + i] = 1
    B[N + i][2 * N + i] = 1

# Phi(i,0)=e_i; Phi(i,1)=t_(i+1); Phi(i,2)=b_(i+3).
def phi_edge_index(i, a):
    if a == 0:
        return i
    if a == 1:
        return N + (i + 1) % N
    return 2 * N + (i + 3) % N

PHI = [phi_edge_index(i, a) for i, a in FLAGS]
assert sorted(PHI) == list(range(21)), "Phi must be a bijection"

# Singer shift on flags and on each edge family.
for k, (i, a) in enumerate(FLAGS):
    shifted_flag = ((i + 1) % N, a)
    shifted_k = FLAGS.index(shifted_flag)
    edge = PHI[k]
    family, index = divmod(edge, N)
    shifted_edge = family * N + (index + 1) % N
    assert PHI[shifted_k] == shifted_edge
assert all(sum(row) == 3 for row in Q)
assert all(sum(Q[r][c] for r in range(14)) == 2 for c in range(21))
assert all(sum(row) == 3 for row in B)
assert all(sum(B[r][c] for r in range(14)) == 2 for c in range(21))

# A Singer-equivariant bijection from the two Heawood vertex orbits
# to the two bipyramid-face orbits is determined by:
#   - which face orbit receives the point orbit (2 choices);
#   - one cyclic offset for points (7 choices);
#   - one cyclic offset for lines (7 choices).
# Check every one of these 98 candidates against the fixed Phi.
solutions = []
for point_to_plus, point_offset, line_offset in product(
    (True, False), range(N), range(N)
):
    preserves_incidence = True
    for k, (i, a) in enumerate(FLAGS):
        p = (i + SHIFTS[a]) % N

        if point_to_plus:
            image_point = (p + point_offset) % N
            image_line = N + (i + line_offset) % N
        else:
            image_point = N + (p + point_offset) % N
            image_line = (i + line_offset) % N

        image_edge = PHI[k]
        edge_support = {
            r for r in range(14) if B[r][image_edge] == 1
        }
        if edge_support != {image_point, image_line}:
            preserves_incidence = False
            break

    if preserves_incidence:
        solutions.append((point_to_plus, point_offset, line_offset))

assert len(solutions) == 0, solutions

# Explicit orbit-type contradiction, also checked directly:
# a=0 maps to equatorial edges (one + and one - face);
# a=1 maps to north spokes (two + faces).
for i in range(N):
    e_support = {r for r in range(14) if B[r][phi_edge_index(i, 0)]}
    t_support = {r for r in range(14) if B[r][phi_edge_index(i, 1)]}
    assert len({r // N for r in e_support}) == 2
    assert len({r // N for r in t_support}) == 1

print("PASS: Q and B have the required 14x21 incidence degrees.")
print("PASS: Phi is a bijection and is Singer-equivariant.")
print("PASS: all 98 Singer-equivariant vertex bijections were checked.")
print("PASS: no incidence-preserving solution exists for the fixed Phi.")
print("Classification: exact obstruction for this Phi; broader maps remain open.")
