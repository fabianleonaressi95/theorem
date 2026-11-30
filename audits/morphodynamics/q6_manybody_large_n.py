"""Fixed-geometry N-boson convergence audit on Q6.

Uses exact bosonic Fock spaces, Kac-scaled on-site interaction U/(N-1),
and the same Hartree equation for every N. Geometry is held fixed to isolate
the many-body-to-Hartree limit before adding nonlinear geometry feedback.
"""
from __future__ import annotations

from functools import lru_cache
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

from audits.morphodynamics.q6_quantum_geometry import q6_incidence


@lru_cache(maxsize=None)
def fock_basis(particles, sites=64):
    """Weak compositions of particles into sites, in deterministic order."""
    if particles < 1 or sites < 2:
        raise ValueError("particles >=1 and sites >=2 required")
    out = []
    def visit(prefix, remaining, slots):
        if slots == 1:
            out.append(tuple(prefix + [remaining]))
            return
        for value in range(remaining + 1):
            visit(prefix + [value], remaining - value, slots - 1)
    visit([], particles, sites)
    return tuple(out)


def product_fock_state(phi, particles):
    """Normalized N-fold bosonic product state in the occupation basis."""
    phi = np.asarray(phi, dtype=complex)
    if phi.shape != (64,) or not np.isclose(np.vdot(phi, phi).real, 1.0):
        raise ValueError("phi must be normalized in C^64")
    basis = fock_basis(int(particles))
    state = np.empty(len(basis), dtype=complex)
    for k, occ in enumerate(basis):
        log_amp = 0.5 * (math.lgamma(particles + 1)
                         - sum(math.lgamma(n + 1) for n in occ))
        amp = np.exp(log_amp)
        for site, count in enumerate(occ):
            if count:
                amp *= phi[site] ** count
        state[k] = amp
    state /= np.linalg.norm(state)
    return state


def q6_manybody_hamiltonian(particles, interaction, *, hopping=1.0):
    """Sparse dGamma(h)+U/(N-1)/2 sum_v n_v(n_v-1) on Q6."""
    N = int(particles)
    if N < 2 or not np.isfinite(interaction) or not np.isfinite(hopping) or hopping <= 0:
        raise ValueError("N>=2, finite interaction and positive hopping required")
    basis = fock_basis(N)
    lookup = {occ: i for i, occ in enumerate(basis)}
    B = q6_incidence()
    h = float(hopping) * (B @ B.T)
    adjacency = [np.flatnonzero(np.abs(h[:, q]) > 1e-14) for q in range(64)]
    rows, cols, data = [], [], []
    scaled_u = float(interaction) / (N - 1)
    for col, occ_tuple in enumerate(basis):
        occ = np.asarray(occ_tuple, dtype=np.int16)
        onsite = 0.5 * scaled_u * float(np.sum(occ * (occ - 1)))
        if onsite:
            rows.append(col); cols.append(col); data.append(onsite)
        for q in np.flatnonzero(occ):
            nq = int(occ[q])
            for p in adjacency[q]:
                p = int(p)
                new_occ = occ.copy()
                new_occ[q] -= 1
                new_occ[p] += 1
                amp = (float(nq) if p == q else
                       float(np.sqrt(nq * (int(occ[p]) + 1)))) * h[p, q]
                rows.append(lookup[tuple(int(v) for v in new_occ)])
                cols.append(col)
                data.append(float(amp))
    H = coo_matrix((data, (rows, cols)), shape=(len(basis), len(basis))).tocsr()
    H.sum_duplicates()
    return H


def one_body_density_matrix(state, particles):
    """Return gamma[p,q]=<a_q^dagger a_p>, with trace gamma=N."""
    N = int(particles)
    basis = fock_basis(N)
    state = np.asarray(state, dtype=complex)
    if state.shape != (len(basis),):
        raise ValueError("state dimension does not match the N-boson Fock basis")
    lookup = {occ: i for i, occ in enumerate(basis)}
    gamma = np.zeros((64, 64), dtype=complex)
    for source, occ_tuple in enumerate(basis):
        occ = np.asarray(occ_tuple, dtype=np.int16)
        amplitude = state[source]
        for p in np.flatnonzero(occ):
            np_count = int(occ[p])
            for q in range(64):
                if p == q:
                    target = source
                    factor = float(np_count)
                else:
                    new_occ = occ.copy()
                    new_occ[p] -= 1
                    nq = int(new_occ[q])
                    new_occ[q] += 1
                    target = lookup[tuple(int(v) for v in new_occ)]
                    factor = float(np.sqrt(np_count * (nq + 1)))
                gamma[p, q] += np.conjugate(state[target]) * amplitude * factor
    return gamma


def hartree_fixed_geometry(phi0, interaction, *, final_time=0.1, samples=9,
                           hopping=1.0, hbar=1.0, rtol=2e-9, atol=2e-11):
    """Integrate i phi_dot=[h+U diag(|phi|^2)]phi."""
    phi0 = np.asarray(phi0, dtype=complex)
    if phi0.shape != (64,) or not np.isclose(np.vdot(phi0, phi0).real, 1.0):
        raise ValueError("phi0 must be normalized in C^64")
    if final_time <= 0 or samples < 2 or hbar <= 0:
        raise ValueError("invalid integration controls")
    B = q6_incidence()
    h = float(hopping) * (B @ B.T)
    times = np.linspace(0.0, final_time, samples)
    def rhs(_t, z):
        phi = z[:64] + 1j * z[64:]
        dphi = -1j * (h @ phi + interaction * np.abs(phi) ** 2 * phi) / hbar
        return np.r_[dphi.real, dphi.imag]
    y0 = np.r_[phi0.real, phi0.imag]
    sol = solve_ivp(rhs, (0.0, final_time), y0, t_eval=times,
                    method="DOP853", rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError(sol.message)
    states = sol.y[:64].T + 1j * sol.y[64:].T
    return times, states


def run_large_n_convergence(*, particle_numbers=(2, 3), interaction=0.5,
                            final_time=0.1, samples=9, hopping=1.0):
    """Compare exact N-body 1-RDM/N against Hartree for each N."""
    phi0 = np.zeros(64, dtype=complex)
    phi0[0] = 1.0
    times, hartree_states = hartree_fixed_geometry(
        phi0, interaction, final_time=final_time, samples=samples, hopping=hopping
    )
    records = []
    for N in particle_numbers:
        N = int(N)
        if N < 2:
            raise ValueError("particle_numbers must contain integers >=2")
        H = q6_manybody_hamiltonian(N, interaction, hopping=hopping)
        psi0 = product_fock_state(phi0, N)
        generator = (-1j) * H
        exact_states = expm_multiply(generator, psi0, start=0.0, stop=final_time,
                                     num=samples, endpoint=True)
        errors = []
        norm_drifts = []
        for k, psi in enumerate(exact_states):
            gamma = one_body_density_matrix(psi, N) / N
            hartree_rdm = np.outer(hartree_states[k], hartree_states[k].conj())
            errors.append(float(np.linalg.norm(gamma - hartree_rdm, ord="fro")))
            norm_drifts.append(abs(float(np.vdot(psi, psi).real) - 1.0))
        records.append({
            "N": N,
            "fock_dimension": int(H.shape[0]),
            "max_normalized_1rdm_frobenius_error": max(errors),
            "max_norm_drift": max(norm_drifts),
            "interaction_scaling": "U/(N-1)",
            "classification": "finite-N exact evolution versus Hartree numerical comparison",
        })
    return {
        "schema": "q6-fixed-geometry-large-n/v1",
        "graph": "Q6, 64 vertices, 192 edges",
        "interaction": float(interaction),
        "times": times.tolist(),
        "records": records,
        "scope": "fixed geometry; nonlinear geometry backreaction deliberately excluded",
        "interpretation": (
            "The sequence is a numerical probe of the mean-field scaling. "
            "It is not a proof of convergence as N tends to infinity."
        ),
    }
