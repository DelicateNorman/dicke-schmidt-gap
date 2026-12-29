"""Rational enclosures for the first two probabilities from cycle traces."""
from fractions import Fraction as F
from math import factorial
from functools import cache
from pathlib import Path
import json
import sys


def require(condition):
    if not condition:
        raise ValueError("failed check")


def trace(N, p):
    n = N // 2
    L = 2 * p

    def canonical(a):
        return min(b[j:] + b[:j] for b in (a, a[::-1]) for j in range(L))

    @cache
    def integral(a):
        if min(a) == n:
            return F(1)
        # Use the original edge rates. Integrate one ordered gap at a time.
        twice_rate = 0
        children = {}
        for i in range(L):
            h = a[i] + a[i - 1]
            twice_rate += (N - h) * (h + 1)
            if a[i] < n:
                k = canonical(a[:i] + (a[i] + 1,) + a[i + 1:])
                children[k] = children.get(k, 0) + 1
        require(twice_rate > 0)
        return sum(v * integral(k) for k, v in children.items()) * 2 / twice_rate

    value = integral((0,) * L) * factorial(n)**L * factorial(N)**p
    integral.cache_clear()
    return value


def check(record, N, s):
    require(set(record) == {"N", "first", "second", "gap"})
    require(type(record["N"]) is int and record["N"] == N)
    for key in ("first", "second", "gap"):
        q = record[key]
        require(type(q) is list and len(q) == 2 and all(type(a) is str for a in q))
    a, b = map(F, record["first"])
    c, d = map(F, record["second"])
    u, v = map(F, record["gap"])
    require(0 < c < d < a < b < 1 and 0 < u < v < N)
    require(s[1] == 1 and s[6] > a * s[5] and s[6] < b**6)
    e2, e3 = ((s[p]**2 - s[2*p]) / 2 for p in (2, 3))
    require(e2 > 0 and e3 > c * b * e2 and e3 < (a*d)**3)
    require(u <= N * (a - d) and v >= N * (b - c))


def main(path):
    data = json.loads(Path(path).read_text())
    require(type(data) is list and len(data) == 2)
    count = 0
    for n, row in zip((2, 4), data):
        s = [None] + [trace(n, p) for p in range(1, 7)]
        check(row, n, s)
        print(n, "moments", *s[1:])
        print(n, "certified", row)
        for key, vals in [
            ("first", ["0.1", "0.2"]), ("first", ["0.96", "0.97"]),
            ("second", ["0.001", "0.002"]), ("second", ["0.2", "0.3"]),
            ("gap", ["0.1", "0.2"]), ("gap", ["1.99", "1.999"]),
            ("gap", ["0", str(n)]), ("N", 3), ("extra", 42),
            ("first", row["first"][::-1]), ("second", row["first"]),
        ]:
            try:
                check({**row, key: vals}, n, s)
            except ValueError:
                count += 1
            else:
                raise AssertionError("accepted mutation")
    print(count, "negative controls rejected")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bounds.json")
