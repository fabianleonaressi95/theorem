"""Constrained Z2 plaquette-Ising dynamics on the cubical Q6 2-skeleton.

Links are Z2 variables s_e in {+1,-1}; square holonomies are
W_f = product_{e in boundary(f)} s_e. The admissible face configurations
are exactly im(d_1) = ker(d_2) over GF(2), i.e. they obey every 3-cube
Bianchi constraint. Link flips provide local, constraint-preserving moves.

This is a finite statistical-mechanical model, not a black-hole entropy
derivation or a Lorentzian/Weitzenbock continuum theory.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def gf2_rank(matrix):
    """Exact rank over GF(2), using Python integer bit rows."""
    a = np.asarray(matrix, dtype=np.uint8) & 1
    rows, cols = a.shape
    packed = []
    for row in a:
        value = 0
        for j in np.flatnonzero(row):
            value |= 1 << int(j)
        packed.append(value)
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows)
                      if (packed[i] >> col) & 1), None)
        if pivot is None:
            continue
        packed[rank], packed[pivot] = packed[pivot], packed[rank]
        p = packed[rank]
        for i in range(rows):
            if i != rank and ((packed[i] >> col) & 1):
                packed[i] ^= p
        rank += 1
        if rank == rows:
            break
    return rank


def build_q6_z2_gauge_data():
    """Build link/face/cube incidences, dual adjacency and exact GF(2) ranks."""
    c = build_q6_cochain_complex()
    edges, faces = c["edges"], c["faces"]
    d1 = np.asarray(c["D1"], dtype=np.int8) & 1

    # A 3-cell is specified by three varying coordinate directions and
    # a base vertex whose bits in those directions are all zero.
    masks = tuple(1 << (5 - d) for d in range(6))
    cubes = []
    for i, j, k in combinations(range(6), 3):
        for base in range(64):
            if base & (masks[i] | masks[j] | masks[k]):
                continue
            cube_faces = []
            for p, q, fixed in ((i, j, k), (i, k, j), (j, k, i)):
                for side in (0, 1):
                    v = base ^ (masks[fixed] if side else 0)
                    cycle = (v, v ^ masks[p], v ^ masks[p] ^ masks[q],
                             v ^ masks[q])
                    idx = c["face_index"].get(frozenset(cycle))
                    if idx is None:
                        raise ArithmeticError("3-cube boundary face missing")
                    cube_faces.append(idx)
            cubes.append(tuple(cube_faces))

    d2 = np.zeros((len(cubes), len(faces)), dtype=np.uint8)
    for ci, boundary in enumerate(cubes):
        d2[ci, list(boundary)] = 1

    edge_faces = tuple(
        tuple(int(f) for f in np.flatnonzero(d1[:, e]))
        for e in range(len(edges))
    )
    if any(len(fs) != 5 for fs in edge_faces):
        raise ArithmeticError("each Q6 edge must belong to five square faces")

    # Dual interaction graph: two square faces interact if they share an edge.
    adjacency = set()
    for fs in edge_faces:
        for f, g in combinations(fs, 2):
            adjacency.add((min(f, g), max(f, g)))
    adjacency = np.asarray(sorted(adjacency), dtype=np.int32)
    edge_boundary_pairs = []
    for fs in edge_faces:
        affected = set(fs)
        boundary_pairs = [
            (int(f), int(g)) for f, g in adjacency
            if (int(f) in affected) != (int(g) in affected)
        ]
        edge_boundary_pairs.append(np.asarray(boundary_pairs, dtype=np.int32))

    rank_d1 = gf2_rank(d1)
    rank_d2 = gf2_rank(d2)
    chain_residual = (d2 @ d1) & 1
    if np.any(chain_residual):
        raise ArithmeticError("GF(2) chain identity d2*d1 != 0")
    if rank_d1 != 129 or rank_d2 != 111:
        raise ArithmeticError(
            f"unexpected GF(2) ranks: rank(d1)={rank_d1}, rank(d2)={rank_d2}"
        )
    if d1.shape[0] - rank_d2 != rank_d1:
        raise ArithmeticError("im(d1) and ker(d2) dimensions disagree")

    return {
        **c,
        "D1_gf2": d1,
        "D2_gf2": d2,
        "cubes": tuple(cubes),
        "edge_faces": edge_faces,
        "face_adjacency": adjacency,
        "edge_boundary_pairs": tuple(edge_boundary_pairs),
        "rank_D1_gf2": rank_d1,
        "rank_D2_gf2": rank_d2,
        "n_independent_plaquette_bits": rank_d1,
    }


def _validate_links(links):
    s = np.asarray(links, dtype=np.int8)
    if s.shape != (192,) or not np.all(np.isin(s, (-1, 1))):
        raise ValueError("links must be a 192-vector with entries +/-1")
    return s.copy()


def plaquette_fluxes(links, data=None):
    """Return W_f=product of the four Z2 link variables around each square."""
    d = build_q6_z2_gauge_data() if data is None else data
    s = _validate_links(links)
    return np.prod(np.where(d["D1_gf2"] != 0, s[None, :], 1), axis=1).astype(np.int8)


def cube_bianchi_products(fluxes, data=None):
    """Return the six-face product for each elementary 3-cube; all must be +1."""
    d = build_q6_z2_gauge_data() if data is None else data
    w = np.asarray(fluxes, dtype=np.int8)
    if w.shape != (240,) or not np.all(np.isin(w, (-1, 1))):
        raise ValueError("fluxes must be a 240-vector with entries +/-1")
    return np.asarray([np.prod(w[list(boundary)]) for boundary in d["cubes"]],
                      dtype=np.int8)


def z2_gauge_transform(links, vertex_gauge, data=None):
    """Apply s_(vw) -> g_v s_(vw) g_w; all plaquette fluxes are invariant."""
    d = build_q6_z2_gauge_data() if data is None else data
    s = _validate_links(links)
    g = np.asarray(vertex_gauge, dtype=np.int8)
    if g.shape != (64,) or not np.all(np.isin(g, (-1, 1))):
        raise ValueError("vertex_gauge must be a 64-vector with entries +/-1")
    out = s.copy()
    for e, (a, b, _direction) in enumerate(d["edges"]):
        out[e] *= g[a] * g[b]
    return out


def ising_energy(fluxes, coupling=1.0, field=0.0, data=None):
    """H(W)=-J sum_<fg> W_f W_g - h sum_f W_f on the face-dual graph."""
    d = build_q6_z2_gauge_data() if data is None else data
    w = np.asarray(fluxes, dtype=np.int8)
    if w.shape != (240,) or not np.all(np.isin(w, (-1, 1))):
        raise ValueError("fluxes must be a 240-vector with entries +/-1")
    pairs = d["face_adjacency"]
    interaction = float(np.sum(w[pairs[:, 0]] * w[pairs[:, 1]]))
    return -float(coupling) * interaction - float(field) * float(np.sum(w))


def _edge_flip_delta(w, edge, data, coupling, field):
    affected = set(data["edge_faces"][edge])
    delta = 2.0 * float(field) * float(np.sum(w[list(affected)]))
    for f, g in data["edge_boundary_pairs"][edge]:
        delta += 2.0 * float(coupling) * float(w[int(f)] * w[int(g)])
    return delta


def run_q6_z2_ising(
    sweeps=2000, beta=0.5, coupling=1.0, field=0.0,
    burn_in=500, seed=20261207, initial_links=None,
):
    """Run single-link Metropolis dynamics and return reproducible diagnostics.

    One sweep attempts each of the 192 links once, in random order. Flipping
    one link flips its five incident plaquette fluxes and preserves all
    elementary cube Bianchi products exactly.
    """
    if int(sweeps) != sweeps or sweeps < 1:
        raise ValueError("sweeps must be a positive integer")
    if int(burn_in) != burn_in or not (0 <= burn_in < sweeps):
        raise ValueError("burn_in must be an integer in [0, sweeps)")
    if beta < 0 or not np.isfinite(beta):
        raise ValueError("beta must be finite and nonnegative")
    d = build_q6_z2_gauge_data()
    rng = np.random.default_rng(seed)
    links = (rng.choice(np.array([-1, 1], dtype=np.int8), size=192)
             if initial_links is None else _validate_links(initial_links))
    w = plaquette_fluxes(links, d)
    if not np.all(cube_bianchi_products(w, d) == 1):
        raise ArithmeticError("initial links violate cube Bianchi identities")

    energies = np.empty(sweeps, dtype=float)
    magnetizations = np.empty(sweeps, dtype=float)
    acceptances = np.empty(sweeps, dtype=float)
    accepted_total = 0
    attempts_total = 0

    for t in range(sweeps):
        accepted = 0
        for edge in rng.permutation(192):
            edge = int(edge)
            delta = _edge_flip_delta(w, edge, d, coupling, field)
            attempts_total += 1
            if delta <= 0.0 or rng.random() < np.exp(-beta * delta):
                links[edge] *= -1
                w[list(d["edge_faces"][edge])] *= -1
                accepted += 1
        accepted_total += accepted
        energies[t] = ising_energy(w, coupling, field, d)
        magnetizations[t] = float(np.mean(w))
        acceptances[t] = accepted / 192.0
        if not np.all(cube_bianchi_products(w, d) == 1):
            raise ArithmeticError("link update violated a cube Bianchi identity")

    kept_e = energies[burn_in:]
    kept_m = magnetizations[burn_in:]
    def lag_one(x):
        if len(x) < 2 or np.std(x) == 0:
            return float("nan")
        return float(np.corrcoef(x[:-1], x[1:])[0, 1])

    return {
        "model": "Q6 constrained Z2 plaquette-Ising",
        "seed": int(seed),
        "parameters": {
            "sweeps": int(sweeps), "burn_in": int(burn_in),
            "beta": float(beta), "J": float(coupling), "h": float(field),
        },
        "topology": {
            "vertices": 64, "edges": 192, "square_faces": 240,
            "three_cubes": 160, "rank_D1_GF2": d["rank_D1_gf2"],
            "rank_D2_GF2": d["rank_D2_gf2"],
            "independent_face_flux_bits": d["n_independent_plaquette_bits"],
            "face_dual_interaction_edges": int(len(d["face_adjacency"])),
        },
        "counting": {
            "admissible_face_flux_configurations": "2^129",
            "link_configurations": "2^192",
            "vertex_gauge_orbit_size": "2^63",
            "physical_configuration_count_after_gauge_quotient": "2^129",
            "equal_weight_entropy_nats": float(129 * np.log(2.0)),
        },
        "observables_after_burn_in": {
            "mean_energy": float(np.mean(kept_e)),
            "energy_variance": float(np.var(kept_e)),
            "mean_magnetization": float(np.mean(kept_m)),
            "mean_absolute_magnetization": float(np.mean(np.abs(kept_m))),
            "magnetization_variance": float(np.var(kept_m)),
            "energy_lag1_autocorrelation": lag_one(kept_e),
            "magnetization_lag1_autocorrelation": lag_one(kept_m),
            "mean_acceptance_per_sweep": float(np.mean(acceptances[burn_in:])),
        },
        "diagnostics": {
            "attempts": attempts_total,
            "accepted": accepted_total,
            "acceptance_fraction": accepted_total / attempts_total,
            "all_cube_bianchi_constraints_satisfied": True,
            "all_updates_are_local_link_flips": True,
        },
        "time_series": {
            "energy": energies.tolist(),
            "magnetization": magnetizations.tolist(),
            "acceptance": acceptances.tolist(),
        },
        "epistemic_scope": {
            "exact": [
                "GF(2) ranks and im(D1)=ker(D2) on the cubical Q6 complex",
                "cube Bianchi constraints for every realizable plaquette flux",
                "local link-flip preservation of all Bianchi constraints",
                "Z2 vertex gauge invariance of plaquette fluxes",
                "finite combinatorial count 2^129 after gauge quotient",
            ],
            "model_dependent": [
                "Ising interaction on the face-dual graph",
                "Metropolis dynamics and selected beta, J, h",
            ],
            "not_established": [
                "Bekenstein-Hawking area law or Planck-area calibration",
                "black-hole horizon interpretation of Q6",
                "continuum limit, Lorentz invariance, or Weitzenbock connection",
                "thermodynamic phase transition from this finite graph",
            ],
        },
    }
