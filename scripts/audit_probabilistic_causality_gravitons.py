#!/usr/bin/env python3
"""Statistical benchmark for the thermal graviton light-cone spread formula.

This samples the Gaussian effective displacement implied by the published
variance. It is not a Q6/DEC derivation or a quantum-gravity simulation.
"""
import argparse
import json
import math
import random


def thermal_variance(G_N: float, temperature: float, elapsed_time: float) -> float:
    """Thermal contribution: Var(delta_x) = 4 G_N T t / 3, natural units."""
    if G_N < 0 or temperature < 0 or elapsed_time < 0:
        raise ValueError("physical inputs must be non-negative")
    return 4.0 * G_N * temperature * elapsed_time / 3.0


def empirical_moments(values):
    if len(values) < 2:
        raise ValueError("at least two samples are required")
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    return mean, variance


def run_benchmark(G_N=1.0, temperature=0.25, elapsed_time=12.0,
                  n_samples=200_000, seed=20261129):
    if n_samples < 2:
        raise ValueError("n_samples must be at least 2")
    target = thermal_variance(G_N, temperature, elapsed_time)
    rng = random.Random(seed)
    sigma = math.sqrt(target)
    samples = [rng.gauss(0.0, sigma) for _ in range(n_samples)]
    mean, measured = empirical_moments(samples)
    relative_error = abs(measured - target) / target if target else abs(measured)
    tolerance = 6.0 * math.sqrt(2.0 / (n_samples - 1))
    return {
        "status": "PASS" if relative_error <= tolerance else "FAIL",
        "scope": "thermal contribution only; Gaussian effective displacement",
        "units": "natural units (c=hbar=k_B=1)",
        "G_N": G_N, "temperature": temperature, "elapsed_time": elapsed_time,
        "n_samples": n_samples, "seed": seed,
        "target_variance": target, "target_standard_deviation": sigma,
        "sample_mean": mean, "sample_variance": measured,
        "relative_variance_error": relative_error,
        "six_sigma_relative_tolerance": tolerance,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--G", type=float, default=1.0)
    parser.add_argument("--temperature", type=float, default=0.25)
    parser.add_argument("--time", type=float, default=12.0)
    parser.add_argument("--samples", type=int, default=200_000)
    parser.add_argument("--seed", type=int, default=20261129)
    args = parser.parse_args()
    result = run_benchmark(args.G, args.temperature, args.time,
                           args.samples, args.seed)
    print(json.dumps(result, indent=2, sort_keys=True))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
