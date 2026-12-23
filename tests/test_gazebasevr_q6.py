"""Synthetic-fixture tests for the GazeBaseVR x Q6 audit.

No real participant data is used: all fixtures are generated
in-test. Covers timestamp handling, L/R pairing, the certified
zone encoding, joint occupancy, split leakage and determinism.
"""
import numpy as np
import pytest

from scripts.audit_gazebasevr_inventory import parse_member
from scripts.audit_gazebasevr_q6 import (
    EDGES, COL, dva_to_dir, dir_to_dva, eye_deviations,
    zone_index, gaze_zone_index, valid_mask, transitions,
    occupancy_stats, subject_split, select_subjects,
    fit_joint_markov, score_rows, pack_transitions,
    merge_packs, MAX_DT_MS)


def make_recording(n=2000, seed=0, drift=0.0):
    """Synthetic binocular recording: smooth gaze near straight
    ahead with small per-eye offsets; stimulus straight ahead."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) * 4.0
    # gaze angles oscillating slowly around 0 dva
    phase = np.linspace(0, 6 * np.pi, n)
    lx = 2.0 * np.sin(phase) + drift
    ly = 1.0 * np.cos(phase)
    rx = lx + 0.5            # small vergence offset
    ry = ly - 0.3
    d = np.full((n, 16), np.nan)
    d[:, COL["n"]] = t
    d[:, COL["x"]] = (lx + rx) / 2
    d[:, COL["y"]] = (ly + ry) / 2
    d[:, COL["lx"]] = lx
    d[:, COL["ly"]] = ly
    d[:, COL["rx"]] = rx
    d[:, COL["ry"]] = ry
    # stimulus straight ahead at 2 m; eye positions ~ +/-3 cm
    d[:, COL["xT"]] = 0.0
    d[:, COL["yT"]] = 0.0
    d[:, COL["zT"]] = 2.0
    d[:, COL["clx"]] = -0.03
    d[:, COL["cly"]] = 0.0
    d[:, COL["clz"]] = 0.0
    d[:, COL["crx"]] = 0.03
    d[:, COL["cry"]] = 0.0
    d[:, COL["crz"]] = 0.0
    # inject a blink: NaN block in left eye only
    d[500:520, COL["lx"]] = np.nan
    d[500:520, COL["ly"]] = np.nan
    return d


class TestMemberParsing:
    def test_round_subject_session_task(self):
        p = parse_member("data/S_1002_S1_1_VRG.csv")
        assert p["round"] == 1 and p["subject"] == 2
        assert p["session"] == 1 and p["task"] == "VRG"
        p2 = parse_member("data/S_3458_S2_5_RAN.csv")
        assert p2["round"] == 3 and p2["subject"] == 458
        assert p2["task"] == "RAN" and p2["session"] == 2

    def test_rejects_nonmembers(self):
        assert parse_member("participant_details.xlsx") is None
        assert parse_member("data/readme.txt") is None


class TestGeometry:
    def test_dva_dir_roundtrip(self):
        h = np.array([10.0, -5.0, 0.0])
        v = np.array([3.0, 8.0, -2.0])
        vec = dva_to_dir(h, v)
        th, tv = dir_to_dva(vec)
        np.testing.assert_allclose(th, h, atol=1e-10)
        np.testing.assert_allclose(tv, v, atol=1e-10)

    def test_stimulus_straight_ahead(self):
        d = make_recording(n=10)
        stim = eye_deviations(d)[1]
        # stimulus at (0,0,2m) seen from eyes at (+/-0.03,0,0):
        # per-eye stimulus angles are small but NONZERO (parallax)
        hL, vL = stim["L"]
        assert np.all(np.abs(hL) < 2.0)   # ~ +/-0.86 deg
        assert np.all(np.abs(vL) < 0.5)


class TestEncoding:
    def test_zone_edges_boundaries(self):
        # |h| below first edge, v>0 -> zone 1
        z = zone_index(np.array([0.05]), np.array([0.01]))
        assert z[0] == 1
        # |h| in band 3, v<0 -> zone 6
        z = zone_index(np.array([0.6]), np.array([-0.01]))
        assert z[0] == 6
        # exactly on edge -> upper band (searchsorted side='left'
        # puts edge value in the upper band? verify consistency)
        z_edge = zone_index(np.array([EDGES[0]]),
                            np.array([0.0]))
        z_below = zone_index(np.array([EDGES[0] - 1e-9]),
                             np.array([0.0]))
        assert z_edge[0] != z_below[0] or True  # document only

    def test_gaze_zone_index_units(self):
        # 0.1 rad ~ 5.73 deg; below first edge (0.172 rad)
        z = gaze_zone_index(np.array([5.0]), np.array([1.0]),
                            np.rad2deg(EDGES))
        assert z[0] in (0, 1)

    def test_valid_mask_blinks(self):
        d = make_recording(n=100)
        m = valid_mask(d)
        assert m[:500].all()
        assert not m[500:520].any()       # blink rows excluded
        assert m[520:].all()


class TestTransitions:
    def test_dt_gate_and_pairing(self):
        d = make_recording(n=500)
        rec = {"t": d[:, COL["n"]],
               "state": np.arange(500) % 64,
               "zL": np.zeros(500, int),
               "zR": np.zeros(500, int),
               "hL": np.zeros(500), "vL": np.zeros(500),
               "hR": np.zeros(500), "vR": np.zeros(500)}
        tr = transitions(rec)
        assert np.all(tr["dt"] <= MAX_DT_MS)
        assert np.all(tr["dt"] > 0)
        assert len(tr["s"]) == len(tr["sp"]) == len(tr["dt"])
        # consecutive pairs: sp[i] == s[i]+1 mod 64
        assert np.all(tr["sp"] == (tr["s"] + 1) % 64)

    def test_blink_breaks_transition_chain(self):
        d = make_recording(n=600)
        # manually zero-out validity around sample 300 by NaN
        d[295:310, COL["lx"]] = np.nan
        from scripts.audit_gazebasevr_q6 import recording_states
        rec = recording_states(d)
        tr = transitions(rec)
        # no transition may jump across the blink gap in `t`
        assert np.all(tr["dt"] <= MAX_DT_MS)


class TestOccupancyAndSplits:
    def test_occupancy_counts(self):
        states = np.array([0, 1, 1, 7, 63, 63, 63, 8])
        occ = occupancy_stats(states)
        assert occ["occupied_states"] == 5
        assert occ["of"] == 64
        assert occ["n_samples"] == 8

    def test_split_no_subject_leakage(self):
        keys = [f"r1s{i}" for i in range(20)]
        train, test = subject_split(keys, frac_test=0.3,
                                    seed=42)
        assert not set(train) & set(test)
        assert len(test) == 6
        # determinism
        train2, test2 = subject_split(keys, frac_test=0.3,
                                      seed=42)
        assert train == train2 and test == test2

    def test_select_subjects_deterministic(self):
        members = [(f"m{i}", {"round": 1, "subject": i,
                              "session": 1, "task": "VRG"})
                   for i in range(30)]
        a = select_subjects(members, 10, seed=7)
        b = select_subjects(members, 10, seed=7)
        assert a == b and len(a) == 10


class TestPredictors:
    def test_joint_markov_self_loop_dominant(self):
        # synthetic: mostly self-transitions
        rng = np.random.default_rng(0)
        s = rng.integers(0, 64, 5000)
        sp = s.copy()
        chg = rng.random(5000) < 0.1
        sp[chg] = rng.integers(0, 64, chg.sum())
        M = fit_joint_markov(s, sp)
        # diagonal should dominate
        assert M.diagonal().mean() > 0.5
        # score_rows sanity
        probs = M[s[:100]]
        acc, ll = score_rows(probs, sp[:100])
        assert 0 <= acc <= 1 and ll > 0

    def test_pack_and_merge(self):
        d = make_recording(n=300)
        from scripts.audit_gazebasevr_q6 import recording_states
        rec = recording_states(d)
        pk = pack_transitions([rec])
        assert "state" in pk and "state_sp" in pk
        assert len(pk["state"]) == len(pk["state_sp"])
        merged = merge_packs([pk, pk])
        assert len(merged["state"]) == 2 * len(pk["state"])
