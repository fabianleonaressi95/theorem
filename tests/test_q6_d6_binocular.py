import math
import pytest

from src.q6_d6_binocular import (
    CANONICAL_ZONE_EDGES, build_spherical_q6_sheaf,
    observe_binocular_angles, project_point_to_binocular_angles,
    q6_decode, q6_encode, q6_sector, tangent_frame, tangent_transport,
    triangulate_deviations, zone_index,
)


def test_zone_map_is_bijective_over_band_and_vertical_sign():
    labels = {zone_index((0.05, 0.20, 0.40, 0.70)[band],
                        -1.0 if sign == 0 else 1.0)
              for band in range(4) for sign in range(2)}
    assert labels == set(range(8))
    assert len(CANONICAL_ZONE_EDGES) == 3


def test_q6_pair_encoding_and_sector_dimensions():
    assert all(q6_decode(q6_encode(a, b)) == (a, b)
               for a in range(8) for b in range(8))
    counts = {"1": 0, "7_L": 0, "7_R": 0, "49": 0}
    for a in range(8):
        for b in range(8):
            counts[q6_sector(a, b)] += 1
    assert counts == {"1": 1, "7_L": 7, "7_R": 7, "49": 49}


def test_observation_keeps_continuous_disparity_and_discrete_state():
    obs = observe_binocular_angles(-0.2, 0.1, 0.25, -0.1)
    assert obs.q6_index == 8 * obs.z_left + obs.z_right
    assert obs.disparity == pytest.approx((0.45, -0.2))
    assert obs.sector in {"1", "7_L", "7_R", "49"}


def test_pinhole_projection_and_triangulation_recover_point():
    point = (0.025, -0.012, 0.42)
    angles = project_point_to_binocular_angles(point)
    recovered = triangulate_deviations(*angles)
    assert recovered is not None
    assert recovered == pytest.approx(point, abs=1e-10)


def test_tangent_frame_is_orthonormal_and_transport_is_orthogonal():
    ray, eh, ev = tangent_frame(0.23, -0.17)
    assert sum(x*x for x in ray) == pytest.approx(1.0)
    assert sum(x*x for x in eh) == pytest.approx(1.0)
    assert sum(x*x for x in ev) == pytest.approx(1.0)
    assert sum(ray[i]*eh[i] for i in range(3)) == pytest.approx(0.0, abs=1e-12)
    u = tangent_transport((0.1, 0.2), (-0.3, 0.15))
    for i in range(2):
        for j in range(2):
            value = sum(u[k][i]*u[k][j] for k in range(2))
            assert value == pytest.approx(1.0 if i == j else 0.0, abs=1e-10)


def test_spherical_sheaf_has_all_q6_edge_transports():
    frames = [(0.01*i, 0.002*(i % 7)) for i in range(64)]
    sheaf = build_spherical_q6_sheaf(frames)
    assert len(sheaf.transports) == 192
    assert sheaf.curvature_energy() >= 0.0
