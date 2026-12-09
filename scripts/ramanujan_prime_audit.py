#!/usr/bin/env python3
"""Numerical audit: exact pi(n), Ramanujan finite Mobius-li truncation, Gram R(n).
Requires mpmath. Approximations are never asserted to equal pi(n).
The source's practical cutoff includes the first square-free-index term
whose unweighted offset-li integral is below 1, then stops.
"""
import argparse
import math
import mpmath as mp


def mobius(n):
    if n == 1:
        return 1
    sign, p, q = 1, 2, n
    while p * p <= q:
        if q % (p * p) == 0:
            return 0
        if q % p == 0:
            sign = -sign
            while q % p == 0:
                q //= p
        p += 1 if p == 2 else 2
    if q > 1:
        sign = -sign
    return sign


def prime_pi_sieve(n):
    if n < 2:
        return 0
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            start = p * p
            sieve[start:n + 1:p] = b"\x00" * (((n - start) // p) + 1)
    return sum(sieve)


def soldner_constant():
    return mp.findroot(lambda y: mp.ei(mp.log(y)),
                       (mp.mpf("1.4"), mp.mpf("1.5")))


def finite_mobius_li(n, mu_s):
    """Include the first nonzero-Mobius term with offset-li integral < 1."""
    terms, k = [], 1
    while mp.power(n, mp.mpf(1) / k) >= mu_s:
        mu = mobius(k)
        if mu:
            endpoint = mp.power(n, mp.mpf(1) / k)
            integral = mp.ei(mp.log(endpoint))
            value = mp.mpf(mu) / k * integral
            terms.append((k, mu, endpoint, integral, value))
            if integral < 1:
                break
        k += 1
    return terms


def gram_R(x, dps=60):
    if x <= 1:
        raise ValueError("Gram series requires x > 1")
    with mp.workdps(dps):
        z, total, small = mp.log(x), mp.mpf(1), 0
        for k in range(1, 10000):
            term = z**k / (k * mp.factorial(k) * mp.zeta(k + 1))
            total += term
            if abs(term) < mp.mpf(10) ** (-(dps - 10)):
                small += 1
                if small >= 5:
                    return +total
            else:
                small = 0
        raise RuntimeError("Gram series did not reach stopping criterion")


def audit_one(n, mu_s, dps):
    exact = prime_pi_sieve(n)
    terms = finite_mobius_li(n, mu_s)
    trunc = mp.fsum(t[4] for t in terms)
    R = gram_R(mp.mpf(n), dps)
    print(f"\nn={n}; exact pi(n)={exact}")
    print(" k   mu(k)       n^(1/k)        integral          weighted term")
    for k, mu, endpoint, integral, value in terms:
        print(f"{k:3d} {mu:7d} {mp.nstr(endpoint, 12):>14} "
              f"{mp.nstr(integral, 12):>14} {mp.nstr(value, 18):>24}")
    print("finite Mobius-li truncation =", mp.nstr(trunc, 20))
    print("truncation minus pi(n)      =", mp.nstr(trunc-exact, 20))
    print("Gram R(n)                   =", mp.nstr(R, 20))
    print("Gram R(n) minus pi(n)       =", mp.nstr(R-exact, 20))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("n", nargs="*", type=int,
                        default=[8, 10, 24, 26, 38, 40, 50, 300,
                                 1000, 1729, 4096])
    parser.add_argument("--dps", type=int, default=60)
    args = parser.parse_args()
    mp.mp.dps = args.dps
    mu_s = soldner_constant()
    print("Soldner constant =", mp.nstr(mu_s, args.dps))
    for n in args.n:
        if n < 2:
            raise SystemExit("all n must be >= 2")
        audit_one(n, mu_s, args.dps)


if __name__ == "__main__":
    main()
