import unittest
from itertools import combinations
import jessen_fano_csaszar as m

class CyclicFanoCsaszarTests(unittest.TestCase):
    def test_two_distinct_fano_line_families(self):
        self.assertEqual(len(set(m.A_FACES)),7)
        self.assertEqual(len(set(m.B_FACES)),7)
        self.assertTrue(set(m.A_FACES).isdisjoint(set(m.B_FACES)))
        for family in (m.A_FACES,m.B_FACES):
            counts={edge:0 for edge in combinations(m.VERTICES,2)}
            for face in family:
                for edge in combinations(face,2): counts[edge]+=1
            self.assertEqual(set(counts.values()),{1})

    def test_fourteen_faces_cover_each_edge_twice(self):
        self.assertEqual(len(m.FACES),14)
        self.assertEqual(len(set(m.FACES)),14)
        incidence=m.edge_face_incidence()
        self.assertEqual(set(incidence),set(combinations(m.VERTICES,2)))
        self.assertTrue(all(len(fs)==2 for fs in incidence.values()))

    def test_all_vertex_links_are_single_six_cycles(self):
        for vertex in m.VERTICES:
            self.assertTrue(m.link_is_single_cycle(vertex),vertex)
            adjacency=m.vertex_link(vertex)
            self.assertEqual(len(adjacency),6)
            self.assertTrue(all(len(ns)==2 for ns in adjacency.values()))

    def test_coherent_orientation_exists(self):
        signs=m.oriented_face_signs()
        self.assertEqual(len(signs),14)
        boundary={edge:0 for edge in combinations(m.VERTICES,2)}
        for sign,(a,b,c) in zip(signs,m.FACES):
            for edge,coefficient in (((b,c),1),((a,c),-1),((a,b),1)):
                boundary[edge]+=sign*coefficient
        self.assertEqual(set(boundary.values()),{0})

    def test_euler_characteristic_and_torus_classification(self):
        result=m.audit()
        self.assertEqual((result["vertices"],result["edges"],result["faces"]),(7,21,14))
        self.assertEqual(result["euler_characteristic"],0)
        self.assertTrue(result["link_cycles"])
        self.assertTrue(result["orientable"])
        # The complete 1-skeleton is connected.
        graph={v:set() for v in m.VERTICES}
        for u,v in combinations(m.VERTICES,2): graph[u].add(v); graph[v].add(u)
        seen=set(); todo=[0]
        while todo:
            u=todo.pop()
            if u not in seen: seen.add(u); todo.extend(graph[u]-seen)
        self.assertEqual(seen,set(m.VERTICES))

    def test_dihedral_actions_and_family_exchange(self):
        for i in m.VERTICES:
            x=i
            for _ in range(7): x=m.rotate_vertex(x)
            self.assertEqual(x,i)
            self.assertEqual(m.reflect_vertex(m.reflect_vertex(i)),i)
        for i in m.VERTICES:
            self.assertEqual(m.reflect_face(m.A_FACES[i]),m.B_FACES[(-i-3)%7])
        self.assertTrue(m.audit()["rotation_preserves_A"])
        self.assertTrue(m.audit()["rotation_preserves_B"])

    def test_f8_multiplication_matrix_has_order_seven(self):
        values=m.field_power_table()
        self.assertEqual(values,(1,2,4,3,6,7,5))
        self.assertEqual(len(set(values)),7)
        self.assertNotIn(0,values)
        for start in range(1,8):
            x=start; seen=set()
            for _ in range(7): seen.add(x); x=m.field_multiply_alpha(x)
            self.assertEqual(len(seen),7)
            self.assertEqual(x,start)

if __name__=="__main__": unittest.main()
