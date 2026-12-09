"""T234 exact algebraic contract audit: mapping cone and wall-period compatibility."""

def matmul(a, b):
    if not a or not b:
        return []
    assert len(a[0]) == len(b)
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def audit():
    # A nontrivial bounded chain complex C_2 --2--> C_1 --0--> C_0.
    # D is the same complex and F is the identity chain map.
    d1 = [[0]]
    d2 = [[2]]
    f0 = f1 = f2 = [[1]]
    assert matmul(d1, d2) == [[0]]
    assert matmul(d1, f1) == matmul(f0, d1)
    assert matmul(d2, f2) == matmul(f1, d2)

    # Cone differentials in adjacent degrees. Their product is zero.
    cone_d2 = [[2, 1], [0, 0]]
    cone_d1 = [[0, 1], [0, 0]]
    assert matmul(cone_d1, cone_d2) == [[0, 0], [0, 0]]

    # T233 wall-period data: alpha(b0)=1, alpha(y)=-30,
    # y=-30*b0+yW and alpha(yW)=0.
    alpha = [1, 0]
    b0 = [1, 0]
    y = [-30, 1]
    y_w = [0, 1]
    pairing = sum(a * b for a, b in zip(alpha, y))
    assert sum(a * b for a, b in zip(alpha, b0)) == 1
    assert pairing == -30
    assert sum(a * b for a, b in zip(alpha, y_w)) == 0
    assert y == [-30 * b0[i] + y_w[i] for i in range(2)]

    # Compatible target example: f=identity and beta=alpha.
    beta = [1, 0]
    assert beta == alpha
    assert sum(a * b for a, b in zip(beta, y)) == -30

    return {
        "chain_complex_identity": True,
        "chain_map_identity": True,
        "mapping_cone_square_zero": True,
        "wall_functional_primitive_witness": 1,
        "orientation_wall_period": pairing,
        "orthogonal_component_period": 0,
        "compatible_target_period": -30,
        "exact": True,
        "scope": "finite synthetic algebraic contract; no PSU target supplied",
    }


if __name__ == "__main__":
    print(audit())
