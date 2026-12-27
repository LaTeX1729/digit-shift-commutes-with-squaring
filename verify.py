#!/usr/bin/env python3
"""Numerical checks for "When the Digit Shift Commutes with Squaring".

S replaces every base-b digit d of n by (d+1) mod b.  We study S(n^2) = S(n)^2.

    python3 verify.py            # all checks, rigidity search for b <= 200, k <= 200
    python3 verify.py 1000 500   # rigidity search as quoted in the paper (slow)

Standard library only.
"""
import sys
import time


def digits(n, b):
    """Base-b digits of n, most significant first."""
    r = []
    while n:
        r.append(n % b)
        n //= b
    return r[::-1] or [0]


def S(n, b):
    v = 0
    for d in digits(n, b):
        v = v * b + (d + 1) % b
    return v


def is_solution(n, b):
    return S(n * n, b) == S(n, b) ** 2


def n_k(b, k):
    """n_k = (b^k + 1 - R_k)/2, or None if that is not an integer."""
    R = (b**k - 1) // (b - 1)
    return (b**k + 1 - R) // 2 if (b**k + 1 - R) % 2 == 0 else None


def expected_lengths(b, K=10**9):
    """Lengths k for which Theorem 1.2 says n_k is a solution (n = 1 in base 2 added)."""
    if b % 4 == 0 and b >= 8:
        return list(range(1, min(b - 2, K) + 1))
    if b % 4 == 2 and b >= 6:
        return [k for k in (1, 2) if k <= K]
    if b % 2 == 1 and b >= 7:
        return [2] if K >= 2 else []
    if b in (2, 4):
        return [1]
    return []


def check_brute_force(bmax=36, nmax=300000):
    """Every solution n < min(b^6, nmax) is n_k with k as in Theorem 1.2 (or n = 1, b = 2)."""
    for b in range(2, bmax + 1):
        lim = min(b**6, nmax)
        found = [n for n in range(1, lim) if is_solution(n, b)]
        want = [1] if b == 2 else [n_k(b, k) for k in expected_lengths(b) if n_k(b, k) < lim]
        assert found == want, (b, found, want)
    print(f"brute force: bases 2..{bmax}, n < min(b^6, {nmax}): as in Theorem 1.2")


def check_family(bmax=120):
    """n_k is a solution exactly for the lengths in Theorem 1.2, for all k < 2b + 10."""
    for b in range(3, bmax + 1):
        ok = [k for k in range(1, 2 * b + 10) if n_k(b, k) is not None and is_solution(n_k(b, k), b)]
        assert ok == expected_lengths(b), (b, ok)
    print(f"family n_k: bases 3..{bmax}, k < 2b + 10: as in Theorem 1.2")


def check_digit_formula(mmax=40):
    """Lemma 4.1, Theorem 4.2 and the cut-off of Theorem 4.3 for b = 4m."""
    for m in range(2, mmax + 1):
        b = 4 * m
        for k in range(3, b + 1):
            n = n_k(b, k)
            upper = (m * b**(k - 1) - 2 * m * b**(k - 2) - m * b**(k - 3)
                     + m * sum(y * b**(k - 4 - y) for y in range(0, k - 3)))
            lower = m * sum(i * b**i for i in range(1, k))
            assert n * n == b**k * upper + lower, ("Lemma 4.1", b, k)
            d = [m - 1, 2 * m - 1, 3 * m] + [m * (y % 4) + (y + 1) // 4 for y in range(0, k - 4)]
            if k >= 4:
                d.append(m * ((k - 4) % 4) + (k - 1) // 4)
            d += [m * (i % 4) + (i - 1) // 4 for i in range(k - 1, 0, -1)] + [0]
            assert d == digits(n * n, b), ("Theorem 4.2", b, k)
            assert ((b - 1) in d) == (k >= b - 1), ("Theorem 4.3", b, k)
        for k in range(b + 1, 3 * b):
            n = n_k(b, k)
            assert digits(n * n, b)[-b] == b - 1, ("Theorem 4.3, k > b", b, k)
    print(f"digit formula: b = 4m <= {4 * mmax}, k < 3b: as in Lemma 4.1 and Theorems 4.2, 4.3")


def candidates(b, K):
    """Yield (k, n, S(n)) for every n with k <= K digits that satisfies the trailing-digit
    conditions of Proposition 5.2.  By Theorem 5.3 there are at most two for each k."""
    G = [(d, (d + 1) % b) for d in range(b) if (2 * d) % b == 0]
    for r, s in G:
        if r:
            yield 1, r, s
    M = b
    for t in range(1, K):
        H = []
        for r, s in G:
            rhs = ((r * r // M) % b - (s * s // M) % b - 1) % b
            if b % 2:
                ds = [rhs * ((b + 1) // 2) % b]
            elif rhs % 2:
                ds = []
            else:
                ds = [rhs // 2, rhs // 2 + b // 2]
            for d in ds:
                r2, s2 = r + d * M, s + ((d + 1) % b) * M
                H.append((r2, s2))
                if d:
                    yield t + 1, r2, s2
        G, M = H, M * b
        if not G:
            return


def is_solution_fast(n, s, b):
    """S(n^2) == s^2, comparing digits from the last; s must be S(n)."""
    X, Y = n * n, s * s
    while X:
        if Y % b != (X % b + 1) % b:
            return False
        X //= b
        Y //= b
    return Y == 0


def check_candidates_against_brute_force(bmax=36, nmax=300000):
    for b in range(2, bmax + 1):
        lim = min(b**6, nmax)
        K = len(digits(lim - 1, b))
        cand = list(candidates(b, K))
        assert all(S(n, b) == s for _, n, s in cand)
        for k in range(1, K + 1):
            assert sum(1 for kk, _, _ in cand if kk == k) <= (1 if b % 2 else 2)
        found = sorted(n for _, n, s in cand if n < lim and is_solution_fast(n, s, b))
        assert found == [n for n in range(1, lim) if is_solution(n, b)], b
    print(f"rigidity: candidates agree with brute force for bases 2..{bmax}")


def rigidity_search(bmax, K):
    """All solutions with at most K digits, bases 2..bmax, via Theorem 5.3."""
    t0 = time.time()
    for b in range(2, bmax + 1):
        sols = [(k, n) for k, n, s in candidates(b, K) if is_solution_fast(n, s, b)]
        assert [k for k, _ in sols] == expected_lengths(b, K), (b, sols[:5])
        for k, n in sols:
            assert n == (1 if b == 2 else n_k(b, k)), (b, k)
            wraps = (b - 1) in digits(n, b) or (b - 1) in digits(n * n, b)
            assert wraps == (b == 2), ("wrapping solution", b, n)
    print(f"rigidity search: bases 2..{bmax}, at most {K} digits: the only solutions are those of "
          f"Theorem 1.2 and n = 1 in base 2  ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    bmax, K = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (200, 200)
    check_brute_force()
    check_family()
    check_digit_formula()
    check_candidates_against_brute_force()
    rigidity_search(bmax, K)
    print("all checks passed")
