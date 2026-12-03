"""Finite audit of the Bagua/T-V state space and the SO(10) Clifford bridge.

Standard-library only. Run:
    python audits/bagua_rishon_so10_exact_checks.py

The script verifies combinatorial facts and a 32-dimensional complex Clifford
module built from five fermionic modes. It does NOT identify these states with
physical particles or establish a phenomenological SO(10) model.
"""
from __future__ import annotations

import unittest
from collections import Counter

# Fixed binary convention: T=1, V=0. The order of the three positions is
# held fixed throughout; changing line-order convention permutes labels.
BAGUA = {
    "Qian": "TTT",
    "Dui": "TTV",
    "Li": "TVT",
    "Zhen": "VTT",
    "Xun": "TVV",
    "Kan": "VTV",
    "Gen": "VVT",
    "Kun": "VVV",
}


def bitstring_to_int(word: str) -> int:
    return int(word.replace("T", "1").replace("V", "0"), 2)


def q3_edges():
    states = tuple(range(8))
    return tuple(
        (u, u ^ (1 << bit))
        for u in states
        for bit in range(3)
        if u < (u ^ (1 << bit))
    )


def q3_degrees():
    degree = [0] * 8
    for u, v in q3_edges():
        degree[u] += 1
        degree[v] += 1
    return tuple(degree)


def gamma_action(mode: int, kind: str, state: int, n_modes: int = 5):
    """Jordan-Wigner gamma action on the occupation basis |state>."""
    lower_mask = (1 << mode) - 1
    jordan_wigner_sign = (-1) ** ((state & lower_mask).bit_count())
    occupation = (state >> mode) & 1
    if kind == "X":
        coefficient = jordan_wigner_sign
    elif kind == "Y":
        # Pauli Y|0> = i|1>, Y|1> = -i|0>.
        coefficient = jordan_wigner_sign * (1j * (-1) ** occupation)
    else:
        raise ValueError("kind must be X or Y")
    return state ^ (1 << mode), coefficient


def apply_gamma_word(word, state: int):
    """Apply a product gamma_1 ... gamma_k; rightmost factor acts first."""
    coefficient = 1 + 0j
    target = state
    for mode, kind in reversed(word):
        target, factor = gamma_action(mode, kind, target)
        coefficient *= factor
    return target, coefficient


GAMMAS = tuple((mode, kind) for mode in range(5) for kind in ("X", "Y"))


def chirality_eigenvalues():
    # For ten Hermitian Euclidean generators, Gamma_* = i gamma_1...gamma_10.
    values = []
    for state in range(32):
        target, coefficient = apply_gamma_word(GAMMAS, state)
        if target != state:
            raise AssertionError("chirality operator must be diagonal here")
        eigenvalue = 1j * coefficient
        if abs(eigenvalue.imag) > 1e-12:
            raise AssertionError("chirality eigenvalue is not real")
        values.append(round(eigenvalue.real))
    return tuple(values)


class BaguaRishonSO10Checks(unittest.TestCase):
    def test_eight_distinct_bagua_states(self):
        words = tuple(BAGUA.values())
        self.assertEqual(len(words), 8)
        self.assertEqual(len(set(words)), 8)
        self.assertEqual(set(words), {
            "".join(bits) for bits in __import__("itertools").product("TV", repeat=3)
        })

    def test_q3_is_three_regular_with_twelve_edges(self):
        self.assertEqual(len(q3_edges()), 12)
        self.assertEqual(set(q3_degrees()), {3})

    def test_hamming_weight_multiplicities(self):
        multiplicities = Counter(word.count("T") for word in BAGUA.values())
        self.assertEqual(dict(multiplicities), {0: 1, 1: 3, 2: 3, 3: 1})

    def test_three_bits_plus_sheet_have_dimension_sixteen(self):
        states = {
            (word, sheet)
            for word in BAGUA.values()
            for sheet in (0, 1)
        }
        self.assertEqual(len(states), 16)

    def test_ten_jordan_wigner_generators_satisfy_clifford_relations(self):
        # {gamma_i, gamma_j} = 2 delta_ij I on all 32 occupation states.
        for i, gamma_i in enumerate(GAMMAS):
            for j, gamma_j in enumerate(GAMMAS):
                for state in range(32):
                    a, ca = apply_gamma_word((gamma_i, gamma_j), state)
                    b, cb = apply_gamma_word((gamma_j, gamma_i), state)
                    terms = {}
                    terms[a] = terms.get(a, 0j) + ca
                    terms[b] = terms.get(b, 0j) + cb
                    terms = {key: value for key, value in terms.items()
                             if abs(value) > 1e-12}
                    expected = {state: 2} if i == j else {}
                    self.assertEqual(terms, expected)

    def test_chirality_splits_32_into_two_sixteens(self):
        counts = Counter(chirality_eigenvalues())
        self.assertEqual(counts, {-1: 16, 1: 16})

    def test_four_qubits_cannot_be_a_full_cl10_complex_dirac_module(self):
        # Complex Cl_10 has irreducible module dimension 2^5=32.
        # A 16-dimensional chiral Weyl module is a module for the even
        # Clifford algebra / Spin(10), not for the full odd-generator set.
        self.assertEqual(2 ** 5, 32)
        self.assertEqual(2 ** 4, 16)
        self.assertNotEqual(2 ** 4, 2 ** 5)


    def test_multiplication_by_i_is_a_quarter_turn_on_realified_complex_plane(self):
        # z=x+iy -> i*z=-y+i*x, represented by J=[[0,-1],[1,0]].
        def J(v):
            x, y = v
            return (-y, x)
        self.assertEqual(J((1, 0)), (0, 1))
        self.assertEqual(J((0, 1)), (-1, 0))
        self.assertEqual(J(J((1, 0))), (-1, 0))
        self.assertEqual(J(J((0, 1))), (0, -1))
        # Hence J^2=-I: complex structure, i.e. a 90-degree rotation
        # on each complex coordinate plane, not automatically a spacetime rotation.

    def test_chirality_factor_i_makes_ten_gamma_product_hermitian_and_involutive(self):
        # In this representation P=gamma_1...gamma_10 is anti-Hermitian
        # and P^2=-I; Gamma_*=iP is Hermitian and Gamma_*^2=I.
        values = chirality_eigenvalues()
        self.assertEqual(set(values), {-1, 1})
        self.assertEqual(sum(values), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
