#!/usr/bin/env python3
"""T378 numerical regression for exact heptagonal-bipyramid covariance formulas.

The mathematical identities are derived in the accompanying T378 note. This
script is a standard-library floating-point regression, not their proof.
"""
import math
import unittest

N = 7
PI = math.pi


def dot_cov(points):
    """Equal-weight population covariance of 3D points."""
    mean = [sum(p[k] for p in points) / len(points) for k in range(3)]
    return [[sum((p[i]-mean[i])*(p[j]-mean[j]) for p in points)/len(points)
             for j in range(3)] for i in range(3)]


def bipyramid(R=1.0, h=1.0):
    vertices = [(R*math.cos(2*PI*i/N), R*math.sin(2*PI*i/N), 0.0)
                for i in range(N)]
    faces = []
    for i in range(N):
        j = (i+1) % N
        for sign in (1.0, -1.0):
            apex = (0.0, 0.0, sign*h)
            faces.append(tuple((apex[k]+vertices[i][k]+vertices[j][k])/3
                               for k in range(3)))
    return vertices, faces


def local_covariances(R=1.0, h=1.0):
    vertices, faces = bipyramid(R, h)
    # Face order: N_0,S_0,N_1,S_1,... .
    equatorial = []
    for i in range(N):
        equatorial.append([faces[2*((i-1) % N)], faces[2*i],
                           faces[2*((i-1) % N)+1], faces[2*i+1]])
    north = [faces[2*i] for i in range(N)]
    south = [faces[2*i+1] for i in range(N)]
    return [dot_cov(star) for star in equatorial], dot_cov(north), dot_cov(south)


def close(a, b, tol=1e-12):
    return abs(a-b) <= tol


class T378BipyramidBarycenterTests(unittest.TestCase):
    def test_face_and_vertex_counts(self):
        vertices, faces = bipyramid()
        self.assertEqual(len(vertices), 7)
        self.assertEqual(len(faces), 14)

    def test_global_covariance(self):
        R, h = 1.7, 0.8
        _, faces = bipyramid(R, h)
        got = dot_cov(faces)
        c = math.cos(PI/7)
        expected = (2*R*R*c*c/9, 2*R*R*c*c/9, h*h/9)
        for i in range(3):
            for j in range(3):
                target = expected[i] if i == j else 0.0
                self.assertTrue(close(got[i][j], target), (i, j, got[i][j], target))

    def test_equatorial_local_covariance_in_radial_frame(self):
        R, h = 1.3, 0.9
        covs, _, _ = local_covariances(R, h)
        got = covs[0]
        theta = 0.0
        radial = (math.cos(theta), math.sin(theta), 0.0)
        tangent = (-math.sin(theta), math.cos(theta), 0.0)
        vertical = (0.0, 0.0, 1.0)
        basis = (radial, tangent, vertical)
        local = [[sum(basis[i][a]*got[a][b]*basis[j][b]
                      for a in range(3) for b in range(3))
                  for j in range(3)] for i in range(3)]
        expected = (0.0, R*R*math.sin(2*PI/7)**2/9, h*h/9)
        for i in range(3):
            for j in range(3):
                target = expected[i] if i == j else 0.0
                self.assertTrue(close(local[i][j], target), (i, j, local[i][j], target))

    def test_apex_local_covariances(self):
        R, h = 2.0, 0.7
        _, north, south = local_covariances(R, h)
        c = math.cos(PI/7)
        target = 2*R*R*c*c/9
        for cov in (north, south):
            for i in range(3):
                for j in range(3):
                    value = target if i == j and i < 2 else 0.0
                    self.assertTrue(close(cov[i][j], value), (i, j, cov[i][j], value))

    def test_north_south_fold_removes_vertical_variance(self):
        R, h = 1.1, 1.4
        _, faces = bipyramid(R, h)
        folded = [tuple((faces[2*i][k]+faces[2*i+1][k])/2 for k in range(3))
                  for i in range(N)]
        got = dot_cov(folded)
        c = math.cos(PI/7)
        target = 2*R*R*c*c/9
        self.assertTrue(close(got[0][0], target))
        self.assertTrue(close(got[1][1], target))
        self.assertTrue(close(got[2][2], 0.0))
        self.assertTrue(all(close(got[i][j], 0.0) for i in range(3) for j in range(3) if i != j))


if __name__ == "__main__":
    unittest.main()
