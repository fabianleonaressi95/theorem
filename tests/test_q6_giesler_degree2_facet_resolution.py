import unittest
import csv
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data" / "q6_giesler_degree2_facet_resolution.csv"


def test_exact_degree_two_facet_resolution_table():
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 62
    assert len({row["facet"] for row in rows}) == 62

    expected = {
        1: (51, 1281, 1026, 6),
        2: (0, 79, 79, 15),
        3: (1, 49, 44, 20),
        4: (0, 79, 79, 15),
        5: (51, 1281, 1026, 6),
    }
    for k, (gamma, twice_gamma, d2, multiplicity) in expected.items():
        group = [row for row in rows if int(row["subset_size"]) == k]
        assert len(group) == multiplicity
        assert {
            (int(row["relative_interior_lattice_points_Gamma"]),
             int(row["relative_interior_lattice_points_2Gamma"]),
             int(row["dim_D_Gamma_degree2"]))
            for row in group
        } == {(gamma, twice_gamma, d2)}

    assert sum(int(row["relative_interior_lattice_points_Gamma"]) for row in rows) == 632
    assert sum(int(row["dim_D_Gamma_degree2"]) for row in rows) == 15562
    assert 23921 - 632 == 23289


class GieslerDegreeTwoFacetResolutionTests(unittest.TestCase):
# unittest (used by the repository CI) does not discover module-level pytest functions.
import unittest


class TestExactDegreeTwoFacetResolution(unittest.TestCase):
    def test_exact_degree_two_facet_resolution_table(self):
        test_exact_degree_two_facet_resolution_table()
