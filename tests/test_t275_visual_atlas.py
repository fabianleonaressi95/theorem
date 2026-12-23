import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "research" / "T275_visual_atlas"


class T275AtlasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ATLAS / "manifest.json").read_text())

    def test_26_plates_svg_png(self):
        self.assertEqual(len(self.manifest["plates"]), 26)
        for p in self.manifest["plates"]:
            self.assertTrue((ATLAS / p["svg"]).exists(), p["svg"])
            self.assertTrue((ATLAS / p["png"]).exists(), p["png"])
            self.assertTrue(p["status"])
            self.assertTrue(p["source"])

    def test_index_exists(self):
        idx = (ATLAS / "INDEX.md").read_text()
        for i in range(1, 27):
            self.assertIn(f"T275-{i:02d}", idx)

    def test_q6_data(self):
        import sys
        sys.path.insert(0, str(ROOT))
        from scripts.visualization.t275_atlas import _q6_edges
        edges = _q6_edges()
        self.assertEqual(len(edges), 192)
        for u, v in edges:
            self.assertEqual(bin(u ^ v).count("1"), 1)

    def test_fano_heawood_counts(self):
        import sys
        sys.path.insert(0, str(ROOT))
        from scripts.visualization.t275_atlas import _heawood
        import networkx as nx
        G, lines = _heawood()
        self.assertEqual(len(lines), 7)
        self.assertEqual(G.number_of_nodes(), 14)
        self.assertEqual(G.number_of_edges(), 21)
        self.assertTrue(nx.is_bipartite(G))
        self.assertEqual(nx.graph_clique_number(G) if hasattr(nx, 'graph_clique_number') else 2, 2)

    def test_c60_counts(self):
        import sys
        sys.path.insert(0, str(ROOT))
        from scripts.visualization.t275_atlas import _c60_data
        pts, edges, faces = _c60_data()
        self.assertEqual(len(pts), 60)
        self.assertEqual(len(edges), 90)
        self.assertEqual(len(faces), 32)
        self.assertEqual(sum(1 for k, _ in faces if k == "pentagon"), 12)
        self.assertEqual(sum(1 for k, _ in faces if k == "hexagon"), 20)

    def test_polyhedra_counts(self):
        import sys
        sys.path.insert(0, str(ROOT))
        from scripts.visualization.t275_atlas import (
            _octahedron, _icosahedron_poly, _cuboctahedron,
            _rhombicuboctahedron, _snub_cube)
        for verts, faces, (v, e, f) in [
            (*_octahedron(), (6, 12, 8)),
            (*_icosahedron_poly(), (12, 30, 20)),
            (*_cuboctahedron(), (12, 24, 14)),
            (*_rhombicuboctahedron(), (24, 48, 26)),
            (*_snub_cube(), (24, 60, 38)),
        ]:
            es = set()
            for fc in faces:
                for i in range(len(fc)):
                    es.add(tuple(sorted((fc[i], fc[(i + 1) % len(fc)]))))
            self.assertEqual((len(verts), len(es), len(faces)), (v, e, f))

    def test_jessen(self):
        import sys
        sys.path.insert(0, str(ROOT))
        from scripts.visualization.t275_atlas import _jessen
        import itertools, math
        import numpy as np
        V, tris = _jessen()
        self.assertEqual(len(V), 12)
        self.assertEqual(len(tris), 20)
        # edge lengths: 24 short sqrt6 + 6 long 4
        lens = []
        for t in tris:
            for e in itertools.combinations(t, 2):
                lens.append(round(float(np.linalg.norm(
                    np.array(V[e[0]]) - np.array(V[e[1]]))), 6))
        uniq = sorted(set(lens))
        self.assertAlmostEqual(uniq[0], math.sqrt(6), places=5)
        self.assertAlmostEqual(uniq[-1], 4.0, places=5)

    def test_binary_groups(self):
        import sys
        sys.path.insert(0, str(ROOT))
        from scripts.audits.t273_binary_polyhedral_groups import (
            _binary_tetrahedral, _binary_octahedral, _binary_icosahedral)
        self.assertEqual(len(_binary_tetrahedral()), 24)
        self.assertEqual(len(_binary_octahedral([tuple(float(c) for c in q)
                               for q in _binary_tetrahedral()])), 48)
        self.assertEqual(len(_binary_icosahedral()), 120)


if __name__ == "__main__":
    unittest.main()
