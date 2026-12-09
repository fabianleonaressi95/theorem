"""Analytic first variation of the Q6 link-based Palatini functional.

Derivatives are forward-mode directional derivatives of the *implemented*
finite matrix-log polynomial (80 terms), not finite differences.  The log
branch/truncation remains an explicit approximation to the principal Log.
"""
from __future__ import annotations

import itertools
from audits import rgs_q6_link_cartan_feec as q

ZERO = ((0j, 0j), (0j, 0j))


def add(A, B):
    return q.madd(A, B)


def scale(c, A):
    return q.mscale(c, A)


def mul(A, B):
    return q.mm(A, B)


def inverse_derivative(P, dP):
    Pinv = q.inv(P)
    return scale(-1, mul(mul(Pinv, dP), Pinv))


def link_and_derivative(u, v, links, varied_key=None, X=None):
    """Return oriented link and d/dt at U_e(t)=exp(tX)U_e, t=0."""
    a, b, _ = q.edge_key(u, v)
    U = links[(a, b)]
    if (u, v) == (a, b):
        value = U
        deriv = mul(X, U) if varied_key == (a, b) else ZERO
    else:
        value = q.inv(U)
        deriv = scale(-1, mul(value, X)) if varied_key == (a, b) else ZERO
    return value, deriv


def path_and_derivative(path, links, varied_key=None, X=None):
    P, dP = q.I2, ZERO
    for u, v in zip(path, path[1:]):
        L, dL = link_and_derivative(u, v, links, varied_key, X)
        dP = add(mul(dP, L), mul(P, dL))
        P = mul(P, L)
    return P, dP


def spin_action_derivative(P, dP, E, dE=ZERO):
    return add(add(mul(mul(dP, E), q.dagger(P)),
                   mul(mul(P, dE), q.dagger(P))),
               mul(mul(P, E), q.dagger(dP)))


def cell_coframe_and_derivative(free, base, links, edge_values,
                                varied_link=None, X=None,
                                varied_coframe=None):
    out, dout = [], []
    for direction in free:
        total, dtotal = [0.0] * 4, [0.0] * 4
        transverse = [i for i in free if i != direction]
        for bits in itertools.product((0, 1), repeat=3):
            start = base | sum(bit << i for bit, i in zip(bits, transverse))
            path = [base]
            current = base
            for bit in free:
                if start & (1 << bit):
                    current |= 1 << bit
                    path.append(current)
            P, dP = path_and_derivative(path, links, varied_link, X)
            end = start | (1 << direction)
            a, b, _ = q.edge_key(start, end)
            E = edge_values[(a, b)]
            dE = ZERO
            if varied_coframe is not None and varied_coframe[0] == (a, b):
                dE = varied_coframe[1]
            # The cell's positively oriented directional edge is canonical.
            transported = q.spin_action(P, E)
            dtransported = spin_action_derivative(P, dP, E, dE)
            v = q.vector_from_hermitian(transported)
            dv = q.vector_from_hermitian(dtransported)
            for aidx in range(4):
                total[aidx] += v[aidx] / 8.0
                dtotal[aidx] += dv[aidx] / 8.0
        out.append(tuple(total))
        dout.append(tuple(dtotal))
    return tuple(out), tuple(dout)


def face_holonomy_and_derivative(face, links, varied_key=None, X=None):
    H, dH = q.I2, ZERO
    for n in range(4):
        L, dL = link_and_derivative(face[n], face[(n + 1) % 4],
                                    links, varied_key, X)
        dH = add(mul(dH, L), mul(H, dL))
        H = mul(H, L)
    return H, dH


def log_series_and_derivative(H, dH, terms=80):
    """Derivative of exactly the truncated Log(I+Z) polynomial used by q."""
    Z = q.msub(H, q.I2)
    power, dpower = Z, dH
    result, dresult = ZERO, ZERO
    for n in range(1, terms + 1):
        coefficient = (1 if n % 2 else -1) / n
        result = add(result, scale(coefficient, power))
        dresult = add(dresult, scale(coefficient, dpower))
        # D(Z^(n+1)) = D(Z^n) Z + Z^n D(Z), an O(n) recurrence.
        next_dpower = add(mul(dpower, Z), mul(power, dH))
        power = mul(power, Z)
        dpower = next_dpower
    return result, dresult

def cell_face_curvature_and_derivative(free, base, i, j, links,
                                        varied_link=None, X=None):
    transverse = [k for k in free if k not in (i, j)]
    total = [[0.0] * 4 for _ in range(4)]
    dtotal = [[0.0] * 4 for _ in range(4)]
    for bits in itertools.product((0, 1), repeat=2):
        start = base | sum(bit << k for bit, k in zip(bits, transverse))
        face = (start, start | (1 << i),
                start | (1 << i) | (1 << j), start | (1 << j))
        path = [base]
        current = base
        for bit in free:
            if start & (1 << bit):
                current |= 1 << bit
                path.append(current)
        P, dP = path_and_derivative(path, links, varied_link, X)
        H, dH = face_holonomy_and_derivative(face, links, varied_link, X)
        Omega, dOmega = log_series_and_derivative(H, dH)
        Pinv = q.inv(P)
        dPinv = inverse_derivative(P, dP)
        based = mul(mul(P, Omega), Pinv)
        dbased = add(add(mul(mul(dP, Omega), Pinv),
                         mul(mul(P, dOmega), Pinv)),
                     mul(mul(P, Omega), dPinv))
        F = q.lorentz_generator_from_sl2(based)
        dF = q.lorentz_generator_from_sl2(dbased)
        for a in range(4):
            for b in range(4):
                total[a][b] += F[a][b] / 4.0
                dtotal[a][b] += dF[a][b] / 4.0
    return (tuple(tuple(row) for row in total),
            tuple(tuple(row) for row in dtotal))


def action_directional_derivative(links=q.LINKS, edge_values=q.EDGE_COFRAMES,
                                  varied_link=None, X=None,
                                  varied_coframe=None, cells=None):
    """Exact directional derivative of the implemented action on selected cells."""
    total = 0.0
    for free, base in (q.q6_four_cells() if cells is None else cells):
        e, de = cell_coframe_and_derivative(
            free, base, links, edge_values, varied_link, X, varied_coframe)
        for p in range(4):
            for r in range(p + 1, 4):
                i, j = free[p], free[r]
                k, l = [z for z in free if z not in (i, j)]
                F, dF = cell_face_curvature_and_derivative(
                    free, base, k, l, links, varied_link, X)
                cell_sign = q.epsilon((p, r, free.index(k), free.index(l)))
                for a, b, c, d in itertools.permutations(range(4)):
                    prefactor = (cell_sign * q.epsilon((a, b, c, d))
                                 / q.ETA[d])
                    total += prefactor * (
                        de[p][a] * e[r][b] * F[c][d]
                        + e[p][a] * de[r][b] * F[c][d]
                        + e[p][a] * e[r][b] * dF[c][d])
    return total



def action_directional_derivative_split(
        links=q.LINKS, edge_values=q.EDGE_COFRAMES,
        varied_link=None, X=None, varied_coframe=None, cells=None):
    """Split the exact derivative into coframe-sector and curvature-sector terms.

    The coframe sector differentiates the transported cell coframes e_p.
    The curvature sector differentiates the averaged based face logarithms F_kl.
    For a link variation these include, respectively, derivatives of the
    cell-base transports in cell_coframe_and_derivative(), and derivatives
    of both face holonomies/logarithms and their base transports in
    cell_face_curvature_and_derivative().

    Returns a dictionary whose three entries satisfy total = coframe + curvature
    up to floating-point summation error. This is the exact forward derivative
    of the implemented 80-term logarithm polynomial.
    """
    coframe_part = 0.0
    curvature_part = 0.0
    selected = q.q6_four_cells() if cells is None else cells
    for free, base in selected:
        e, de = cell_coframe_and_derivative(
            free, base, links, edge_values, varied_link, X, varied_coframe)
        for p in range(4):
            for r in range(p + 1, 4):
                i, j = free[p], free[r]
                k, l = [z for z in free if z not in (i, j)]
                F, dF = cell_face_curvature_and_derivative(
                    free, base, k, l, links, varied_link, X)
                cell_sign = q.epsilon((p, r, free.index(k), free.index(l)))
                for a, b, c, d in itertools.permutations(range(4)):
                    prefactor = cell_sign * q.epsilon((a, b, c, d)) / q.ETA[d]
                    coframe_part += prefactor * (
                        de[p][a] * e[r][b] * F[c][d]
                        + e[p][a] * de[r][b] * F[c][d])
                    curvature_part += prefactor * (
                        e[p][a] * e[r][b] * dF[c][d])
    return {
        "coframe_sector": coframe_part,
        "curvature_sector": curvature_part,
        "total": coframe_part + curvature_part,
    }


def link_covector_split(links=q.LINKS, edge_values=q.EDGE_COFRAMES,
                        cells=None):
    """Return the full 192x6 left-trivialized link covector, split by sector.

    Each component is an exact directional derivative in the fixed real
    six-generator basis of sl(2,C), for the implemented truncated-log action.
    """
    basis = q.lorentz_sl2_basis()
    result = {}
    for edge in q.q6_edges():
        key = edge[:2]
        for n, X in enumerate(basis):
            result[(key, n)] = action_directional_derivative_split(
                links, edge_values, varied_link=key, X=X, cells=cells)
    return result


def full_coframe_gradient(links=q.LINKS, edge_values=q.EDGE_COFRAMES):
    """All 192x4 exact coordinate derivatives (no step-size parameter)."""
    result = {}
    for key in edge_values:
        for component in range(4):
            direction = q.hermitian_vector(tuple(
                1.0 if n == component else 0.0 for n in range(4)))
            result[(key, component)] = action_directional_derivative(
                links, edge_values, varied_coframe=(key, direction))
    return result


def full_link_gradient(links=q.LINKS, edge_values=q.EDGE_COFRAMES):
    """All 192x6 analytic left-trivialized derivatives."""
    result = {}
    for key in links:
        for n, X in enumerate(q.lorentz_sl2_basis()):
            result[(key, n)] = action_directional_derivative(
                links, edge_values, varied_link=key, X=X)
    return result



def action_value_on_cells(links, edge_values, cells):
    return sum(q.palatini_cell_from_links(free, base, links, edge_values)
               for free, base in cells)

def gauge_covariance_residual(links=q.LINKS, edge_values=q.EDGE_COFRAMES,
                              key=None, generator_index=0, cells=None):
    """Compare directional derivative before/after a finite vertex gauge map."""
    if key is None:
        key = next(iter(links))
    X = q.lorentz_sl2_basis()[generator_index]
    gauge = {
        v: q.mm(q.boost(v % 3, 0.001 * ((v % 5) + 1)),
                q.rotation((v + 1) % 3, 0.001 * ((v % 7) + 1)))
        for v in range(64)
    }
    transformed_links = q.gauge_transform_links(links, gauge)
    transformed_edges = q.gauge_transform_coframe(edge_values, gauge)
    source = key[0]
    Xprime = q.mm(q.mm(gauge[source], X), q.inv(gauge[source]))
    lhs = action_directional_derivative(
        links, edge_values, varied_link=key, X=X, cells=cells)
    rhs = action_directional_derivative(
        transformed_links, transformed_edges, varied_link=key, X=Xprime,
        cells=cells)
    return abs(lhs - rhs), lhs, rhs


def infinitesimal_gauge_orbit_derivative(vertex, generator_index=0,
                                         links=q.LINKS,
                                         edge_values=q.EDGE_COFRAMES,
                                         cells=None):
    """Noether contraction for one vertex gauge generator."""
    eps = q.lorentz_sl2_basis()[generator_index]
    total = 0.0
    selected = q.q6_four_cells() if cells is None else cells
    active_edges = set()
    for free, base in selected:
        for bits in itertools.product((0, 1), repeat=4):
            v = base | sum(bit << direction for bit, direction in zip(bits, free))
            for direction in free:
                if not (v & (1 << direction)):
                    active_edges.add(q.edge_key(v, v | (1 << direction))[:2])
    for key in sorted(active_edges):
        U = links[key]
        a, b = key
        if vertex not in (a, b):
            continue
        if vertex == a:
            X = eps
            E = edge_values[key]
            dE = add(mul(eps, E), mul(E, q.dagger(eps)))
            coframe_direction = (key, dE)
        else:
            X = scale(-1, mul(mul(U, eps), q.inv(U)))
            coframe_direction = None
        total += action_directional_derivative(
            links, edge_values, varied_link=key, X=X,
            varied_coframe=coframe_direction, cells=selected)
    return total


if __name__ == "__main__":
    import json
    key = next(iter(q.LINKS))
    residual, before, after = gauge_covariance_residual(key=key)
    print(json.dumps({
        "link_directional_derivative": action_directional_derivative(
            varied_link=key, X=q.lorentz_sl2_basis()[0]),
        "gauge_covariance_residual": residual,
        "directional_before_gauge": before,
        "directional_after_gauge": after,
        "scope": "analytic derivative of the 80-term Log polynomial; not the exact untruncated principal logarithm",
    }, indent=2))
