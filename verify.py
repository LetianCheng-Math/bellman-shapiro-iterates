"""Finite checks and outward bounds for the constants in bellman-shapiro.tex.

Run with Python 3.10 or newer. No third-party packages are required.
All interval bounds use integer arithmetic or fractions. The checks of
finite identities are separate from the analytic arguments of the paper.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod

P = 10**18
S = 10**8


def factor(n):
    assert n > 0
    f = {}
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                e += 1
                n //= p
            f[p] = e
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = 1
    return f


def tau(f):
    return prod(e + 1 for e in f.values())


@lru_cache(None)
def split(count):
    # Return b and F in d(Bst)=2^b w, F=d(w), for count=d(Bst).
    binary = count & -count
    return binary.bit_length() - 1, tau(factor(count // binary))


def check_identities():
    nmax, bmax = 4096, 48
    d = [0] * (nmax * bmax + 1)
    for i in range(1, len(d)):
        for j in range(i, len(d), i):
            d[j] += 1
    for v in range(1, nmax + 1):
        f = factor(v)
        s = prod(p**e for p, e in f.items() if e >= 2)
        for B in range(1, bmax + 1):
            t = gcd(v // s, B)
            u = v // (s * t)
            omega = sum(e == 1 and B % p != 0 for p, e in f.items())
            b, F = split(d[B * s * t])
            assert gcd(u, B * s * t) == 1
            assert d[B * v] == 2**omega * d[B * s * t]
            assert d[d[B * v]] == F * (omega + b + 1)
    print("Two-step identities checked for", nmax * bmax, "pairs")

    # Work with the exponent of 2. The actual multiplier may be enormous.
    checks = 0
    D = 96
    for F, j, shift in product(range(1, 41), range(40), range(D + 1)):
        i = D - shift
        exponent = (1 << i) * 3**(F - 1) - 1
        b0, f0 = split(exponent + 1)
        assert b0 == i and f0 == F
        assert f0 * (j + shift + b0 + 1) == F * (j + D + 1)
        checks += 1
    print("Shift choices checked for", checks, "triples")


def squarefull(limit):
    # Unique representation s=a^2 b^3 for squarefree b. The two
    # factors need not be coprime. Recover exponents by addition.
    fats = [factor(n) for n in range(1, isqrt(limit) + 1)]
    for b, fb in enumerate(fats, 1):
        if b**3 > limit:
            break
        if any(e != 1 for e in fb.values()):
            continue
        for a in range(1, isqrt(limit // (b**3)) + 1):
            f = {p: 2 * e for p, e in fats[a - 1].items()}
            for p in fb:
                f[p] = f.get(p, 0) + 3
            s = a * a * b**3
            assert prod(p**e for p, e in f.items()) == s
            assert all(e >= 2 for e in f.values())
            yield s, f


def zeta_upper():
    # Upper bound for P*zeta(2) from the integral tail.
    N = 10**6
    return sum((P - 1) // (n * n) + 1 for n in range(1, N + 1)) + P // N


def transition(B, states, zeta):
    """Integer lower masses for P*T(B,F), grouped by F."""
    mass = defaultdict(int)
    fb = factor(B)
    for s, fs in states:
        g = fs.copy()
        for p, e in fb.items():
            g[p] = g.get(p, 0) + e
        # Start at t=1. Adding p|t raises the exponent of p in B*s by
        # one but leaves the set of primes dividing B*s*t unchanged.
        pairs = [(1, tau(g))]
        for p, e in fb.items():
            if p not in fs:
                pairs += [(t * p, n // (e + 1) * (e + 2)) for t, n in pairs]
        num = P * P * prod(g)
        den = zeta * s * prod(p + 1 for p in g)
        for t, n in pairs:
            _, F = split(n)
            mass[F] += num // (den * t)
    assert 0 < sum(mass.values()) <= P
    return dict(mass)


def reciprocal(row):
    # The unassigned probability has a payoff in [0,1].
    lo = sum(Fraction(w, P * j) for j, w in row.items())
    hi = lo + Fraction(P - sum(row.values()), P)
    return lo, hi


def log_lo(n):
    # 2*atanh(z) with z <= 1/3. The tail of 24 terms is < 1/P.
    def series(z):
        return 2 * sum(z**k / k for k in range(1, 49, 2))
    k = n.bit_length() - 1
    t = 1 << k
    return k * series(Fraction(1, 3)) + series(Fraction(n - t, n + t))


def kappa(row):
    lo = sum(w * log_lo(j) for j, w in row.items()) / P
    # On s<=S^2 we have F<=2*sqrt(2)*S^(1/2)<exp(11).
    # The number of squarefull integers <=t is <=3*sqrt(t).
    # Integration by parts gives a tail <=6*(log(S^2)+1)/S.
    # This includes an extra allowance for any unassigned mass above S^2.
    assert S == 10**8 and max(row).bit_length() < 60
    hi = lo + Fraction(60, P) + Fraction(11 * (P - sum(row.values())), P)
    hi += Fraction(6 * 41, S)
    return lo, hi


def show(name, lo, hi):
    prec = 10**7
    left = (lo * prec).__floor__()
    right = (hi * prec).__ceil__()

    def fixed(n):
        return f"{n // prec}.{n % prec:07d}"

    print(f"{fixed(left)} <= {name} <= {fixed(right)}")


def main():
    check_identities()
    states = list(squarefull(S))
    assert len({s for s, _ in states}) == len(states)
    small = {s for s, _ in states if s <= 50000}
    assert small == {n for n in range(1, 50001)
                     if all(e >= 2 for e in factor(n).values())}
    print("Squarefull integers through", S, "counted:", len(states))
    zeta = zeta_upper()
    first = transition(1, states, zeta)
    print("First-step multiplier values in the truncation:", len(first))
    show("D2", *reciprocal(first))
    show("kappa", *kappa(first))
    lower = Fraction(0)
    upper = Fraction(P - sum(first.values()), P)
    for B, w in first.items():
        lo, hi = reciprocal(transition(B, states, zeta))
        lower += w * lo / P
        upper += w * hi / P
    assert 0 < lower < upper < 1
    show("D4", lower, upper)


if __name__ == "__main__":
    main()
