#!/usr/bin/env python3
"""Exact 8-trigram to 8-panel label map extending the T142 six-state C6."""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_panel_frames import (
    panel_incidence,
    build_panel_frame_field,
    audit_panel_frame_field,
)

T142_PHASES = ("1", "-omega^2", "omega", "-1", "omega^2", "-omega")
T142_TRIGRAM_LABELS = (1, 3, 2, 6, 4, 5)


def hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def panel_label_from_trigram(t: int) -> tuple[int, int, int]:
    if not 0 <= t < 8:
        raise ValueError("trigram index must lie in 0..7")
    # T101 convention: bit 0 is bottom, bit 2 is top.
    # Panel coordinate order is (top, middle, bottom).
    bits_top_to_bottom = ((t >> 2) & 1, (t >> 1) & 1, t & 1)
    return tuple(1 if bit == 0 else -1 for bit in bits_top_to_bottom)


def audit(ds: float = 0.02) -> dict:
    incidence = panel_incidence()
    labels = {tuple(eps) for eps in incidence["panel_labels"]}
    trigram_map = {t: panel_label_from_trigram(t) for t in range(8)}
    if set(trigram_map.values()) != labels:
        raise ArithmeticError("trigram-to-panel map is not a bijection onto the eight panels")

    six_cycle = list(T142_TRIGRAM_LABELS)
    if any(hamming(six_cycle[i], six_cycle[(i + 1) % 6]) != 1 for i in range(6)):
        raise ArithmeticError("T142 six-state sequence does not induce a C6 in Q3")
    if any(six_cycle[i + 3] != (six_cycle[i] ^ 7) for i in range(3)):
        raise ArithmeticError("T142 antipode is not trigram complement XOR 7")
    if set(six_cycle) != set(range(1, 7)):
        raise ArithmeticError("six-state subset must omit exactly trigram labels 0 and 7")

    for t in range(8):
        if trigram_map[t ^ 7] != tuple(-x for x in trigram_map[t]):
            raise ArithmeticError("trigram complement does not map to antipodal panel")

    field = build_panel_frame_field(ds=ds)
    frame_audit = audit_panel_frame_field(ds=ds)
    field_labels = [tuple(x) for x in field["labels"]]
    panel_records = []
    for t in range(8):
        eps = trigram_map[t]
        j = field_labels.index(eps)
        panel_records.append({
            "trigram_index": t,
            "trigram_bits_top_to_bottom": [((t >> 2) & 1), ((t >> 1) & 1), (t & 1)],
            "panel_sign_label": list(eps),
            "panel_vertex_ids": list(incidence["panel_vertices"][eps]),
            "initial_centroid": field["centroids"][0, j].tolist(),
            "initial_SO3_frame": field["rotations"][0, j].tolist(),
        })

    six_state_records = [
        {
            "T142_phase": T142_PHASES[i],
            "trigram_index": six_cycle[i],
            "panel_sign_label": list(trigram_map[six_cycle[i]]),
        }
        for i in range(6)
    ]
    return {
        "audit": "T101_TRIGRAM_TO_EIGHT_JITTERBUG_PANEL_FRAME_MAP",
        "classification": {
            "eight_trigram_label_to_eight_panel_map": "EXACT_BIJECTION",
            "T142_six_state_restriction": "EXACT_C6_INDUCED_SUBGRAPH",
            "antipodal_compatibility": "EXACT_XOR7_TO_PANEL_NEGATION",
            "measured_phase_to_continuous_mechanical_parameter": "OPEN_NOT_INFERRED",
        },
        "counts": {
            "trigrams": 8,
            "panels": 8,
            "six_state_Vesica_labels": 6,
            "omitted_trigram_labels": [0, 7],
            "panel_vertex_incidences": incidence["panel_vertex_incidences"],
            "frame_path_samples": int(len(field["vertices"])),
        },
        "exact_checks": {
            "eight_label_map_bijective": len(set(trigram_map.values())) == 8,
            "T142_six_states_are_1_to_6": set(six_cycle) == set(range(1, 7)),
            "T142_cycle_edges_hamming_one": all(
                hamming(six_cycle[i], six_cycle[(i + 1) % 6]) == 1
                for i in range(6)
            ),
            "T142_antipode_xor7": all(
                six_cycle[i + 3] == (six_cycle[i] ^ 7) for i in range(3)
            ),
            "all_eight_complements_are_panel_antipodes": all(
                trigram_map[t ^ 7] == tuple(-x for x in trigram_map[t])
                for t in range(8)
            ),
            "panel_frame_SO3_audit_passed": max(
                frame_audit["residuals"].values()
            ) < 1e-8,
        },
        "T142_six_state_map": six_state_records,
        "full_T101_trigram_panel_frames": panel_records,
        "frame_audit": frame_audit,
        "interpretation": (
            "This completes the six-state C6 label map to all eight Jitterbug panels "
            "by using the two omitted complementary T101 trigram labels 000 and 111. "
            "The map is exact at the discrete label/incidence level and attaches the "
            "existing numerically reconstructed SO(3) panel frames. It does not derive "
            "a continuous function from measured circle angles theta_t^+/- to Gray "
            "pseudo-arclength or physical time. T101 phase measurements and the "
            "mechanical parameter remain distinct until a calibration/interpolation law is supplied."
        ),
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(ds=args.ds)
    rendered = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if not all(report["exact_checks"].values()):
        raise SystemExit("trigram-to-panel bridge audit failed")


if __name__ == "__main__":
    main()
