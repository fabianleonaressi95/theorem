#!/usr/bin/env python3
"""Reproducible elementary checks for the supplied NUME transcription.

This script checks arithmetic only. It does not validate the source PDFs or
establish any physical interpretation of the NUME.
"""
from __future__ import annotations

import json
import math


def compact_mother_identity_literal() -> float:
    """Evaluate the CMMI exactly as transcribed in the user-supplied formula."""
    a = math.exp(13.0 / 12.0) * math.sqrt(11.0 / (2.0 * math.pi)) / (2.0 ** 0.25)
    first = math.sqrt(64.0 * ((-a) ** (-24)))
    second = (
        math.exp(-math.pi * math.sqrt(22.0))
        + 12.0**3
        + 1.0
        - 1.0 / (12.0**3 + 1.0)
    )
    return first * second


def main() -> None:
    dn = 2.0 * math.sqrt(2.0) / math.pi
    arithmetic_closure = 5825.0 ** (1.0 / 18.0)
    golden_ratio = (1.0 + math.sqrt(5.0)) / 2.0
    cmmi = compact_mother_identity_literal()
    derivative_claim = 1.0 / (7.0 * 17.944 * 5.412)

    report = {
        "dn": dn,
        "pi2_dn2": math.pi**2 * dn**2,
        "fourth_power": (math.pi**2 * dn**2) ** 4,
        "root18_4096_plus_1729": arithmetic_closure,
        "golden_ratio": golden_ratio,
        "root18_minus_phi": arithmetic_closure - golden_ratio,
        "cmmi_literal_transcription": cmmi,
        "cmmi_declared_value": 1.6181840272,
        "cmmi_difference_from_declared": cmmi - 1.6181840272,
        "claimed_derivative_expression": derivative_claim,
        "claimed_derivative_decimal": 0.0423,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
