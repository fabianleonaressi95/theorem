import unittest
from collections import Counter

from experiments.networking import q6_64_fabric_inferential as q6


class Q6FabricIncidenceTests(unittest.TestCase):
    def test_exact_f_vector_and_regular_incidence(self):
        self.assertEqual(len(q6.q6_vertices()), 64)
        self.assertEqual(len(q6.EDGES), 192)
        self.assertEqual(len(q6.FACES), 240)
        edge_face_count = Counter()
        for face in q6.FACES:
            a, b, c, d = face["vertices"]
            face_edges = ((a, b), (a, c), (b, d), (c, d))
            self.assertEqual(len(set(face["vertices"])), 4)
            for edge in face_edges:
                edge_face_count[tuple(sorted(edge))] += 1
        self.assertEqual(set(edge_face_count), q6.EDGES)
        self.assertEqual(set(edge_face_count.values()), {5})

    def test_every_q6_pair_has_shortest_path_and_face_witnesses(self):
        for src in range(64):
            for dst in range(64):
                links, face_ids = q6.q6_face_aware_path(src, dst, {})
                self.assertEqual(len(links), (src ^ dst).bit_count())
                self.assertEqual(len(face_ids), (src ^ dst).bit_count() // 2)
                self.assertTrue(all(tuple(sorted(e)) in q6.EDGES for e in links))
                self.assertTrue(all(0 <= f < 240 for f in face_ids))

    def test_traffic_and_run_reproducibility(self):
        for pattern in q6.PATTERNS:
            flows = q6.make_flows(pattern, 12345)
            self.assertEqual(len(flows), 64)
            self.assertTrue(all(s != d for s, d in flows))
            self.assertEqual(flows, q6.make_flows(pattern, 12345))
        a = q6.simulate("Q6-face-aware", "uniform", 20261206)
        b = q6.simulate("Q6-face-aware", "uniform", 20261206)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 64)
        self.assertTrue(all(r["latency_cycles"] > 0 for r in a))

    def test_all_topologies_return_64_flow_records(self):
        for topology in q6.TOPOLOGIES:
            for pattern in q6.PATTERNS:
                rows = q6.simulate(topology, pattern, 987654)
                self.assertEqual(len(rows), 64)
                self.assertTrue(all(r["topology"] == topology for r in rows))
                self.assertTrue(all(r["pattern"] == pattern for r in rows))


    def test_seed_block_mixed_model_aic_bic(self):
        run_rows = []
        for seed in (101, 202, 303):
            for pattern in q6.PATTERNS:
                for topology in q6.TOPOLOGIES:
                    rows = q6.simulate(topology, pattern, seed)
                    lat = [r["latency_cycles"] for r in rows]
                    run_rows.append({
                        "topology": topology, "pattern": pattern, "seed": seed,
                        "mean_latency_cycles": sum(lat) / len(lat),
                    })
        for model, expected_parameters in (
            ("null", 3), ("topology", 5), ("workload", 6), ("additive", 8)
        ):
            result = q6.fit_aic_bic(run_rows, model)
            self.assertEqual(result["n_runs"], 36)
            self.assertEqual(result["n_seed_blocks"], 3)
            self.assertEqual(result["parameters"], expected_parameters)
            self.assertTrue(result["AIC"] < float("inf"))
            self.assertTrue(result["BIC"] < float("inf"))


if __name__ == "__main__":
    unittest.main()
