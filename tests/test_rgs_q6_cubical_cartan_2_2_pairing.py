import unittest
from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cubical_cartan_2_2_pairing as p

def biv(seed):
    return tuple(tuple(0.01*(seed+1)*(a-b)*(a+b+1) if a != b else 0.0
                       for b in range(4)) for a in range(4))

class Q6CubicalCartan22PairingTests(unittest.TestCase):
    def _data(self):
        faces = c.q6_face_indices()
        return ({f:biv(n+1) for n,f in enumerate(faces)},
                {f:biv(n+3) for n,f in enumerate(faces)})

    def test_face_domain_has_240_faces(self):
        self.assertEqual(len(p.all_face_keys()), 240)

    def test_one_four_cell_pairing_is_nonzero(self):
        B,F = self._data()
        axes,base = q.q6_four_cells()[0]
        self.assertNotEqual(p.pairing_2_2(B,F,cells=((axes,base),)),0.0)

    def test_bilinearity_in_second_argument(self):
        B,F = self._data()
        G = {k:tuple(tuple(0.37*x for x in row) for row in v) for k,v in F.items()}
        self.assertAlmostEqual(p.pairing_2_2(B,G),0.37*p.pairing_2_2(B,F),places=8)

    def test_bilinearity_in_first_argument(self):
        B,F = self._data()
        G = {k:tuple(tuple(-0.23*x for x in row) for row in v) for k,v in B.items()}
        self.assertAlmostEqual(p.pairing_2_2(G,F),-0.23*p.pairing_2_2(B,F),places=8)

    def test_global_lorentz_covariance(self):
        B,F = self._data()
        G = q.mm(q.boost(1,0.021),q.rotation(2,0.017))
        Bt = {k:c.transport_bivector(G,v) for k,v in B.items()}
        Ft = {k:c.transport_bivector(G,v) for k,v in F.items()}
        gauge = {vertex:G for vertex in range(64)}
        links_t = q.gauge_transform_links(q.LINKS,gauge)
        self.assertAlmostEqual(p.pairing_2_2(B,F),
                               p.pairing_2_2(Bt,Ft,links=links_t),places=6)

if __name__ == "__main__":
    unittest.main(verbosity=2)
