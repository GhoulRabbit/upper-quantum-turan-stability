"""Supplementary exact checks for 'Sharp stability for the upper quantum Turán problem'.

All operations use integers or rational numbers. The paper's proofs are independent
of this program. Run with Python 3.10+ and assertions enabled.
"""

from fractions import Fraction
from itertools import combinations
from math import comb


def rational_rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for j in range(len(row)):
            entry = row[j]
            if not entry:
                continue
            if j in pivots:
                row = [x - entry*y for x, y in zip(row, pivots[j])]
            else:
                pivots[j] = [x/entry for x in row]
                break
    return len(pivots)


def skew_check(q):
    # Columns of [I; X] for a real 2q-by-2 matrix X. Store just the entries
    # strictly above the diagonal of [I; X] [[0,1],[-1,0]] [I; X]^T.
    n = 2*q + 2
    basis = [[int(i == j) for j in range(n)] for i in range(n)]
    samples = []
    for a in [None] + list(range(2, n)):
        for b in [None] + list(range(2, n)):
            u, v = basis[0][:], basis[1][:]
            if a is not None:
                u[a] = 1
            if b is not None:
                v[b] = 1
            S = [[u[i]*v[j]-v[i]*u[j] for j in range(n)] for i in range(n)]
            assert rational_rank(S) == 2
            samples.append([S[i][j] for i, j in combinations(range(n), 2)])
    dimension = rational_rank(samples)
    assert dimension == comb(n, 2)
    deficit = dimension - (q*q + 4*q + 1)
    assert deficit == 2*q - 2
    print(f"q={q}: skew support {n}, span dimension {dimension}, deficit {deficit}")


def mixed_cost(q, b):
    # The first b columns of a general skew matrix. The real dimension of
    # the complex image is twice the rational rank of these basis vectors.
    rows = []
    for i, j in combinations(range(q), 2):
        row = [int(k == i and h == j) - int(k == j and h == i)
               for k in range(q) for h in range(b)]
        rows.append(row)
    cost = 2*rational_rank(rows)
    assert cost == 2*(comb(q, 2)-comb(q-b, 2))
    return cost


def schur_coefficient(shape):
    # Multiply the series (8) by the Vandermonde determinant. By the alternant
    # formula the coefficient of x^(shape+delta) is exactly the Schur coefficient.
    # Each pair i<j contributes (x_i-x_j)/(1-(x_i-x_j)^2).
    t = len(shape)
    target = tuple(shape[i] + t-1-i for i in range(t))
    assert all(a > b for a, b in zip(target, target[1:]))
    poly = {(0,)*t: 1}
    for i, j in combinations(range(t), 2):
        new = {}
        for exps, coef in poly.items():
            for a in range(target[i] - exps[i] + 1):
                for b in range((1-a) % 2, target[j] - exps[j] + 1, 2):
                    key = list(exps)
                    key[i] += a
                    key[j] += b
                    key = tuple(key)
                    term = coef*(-1)**b*comb(a+b, a)
                    new[key] = new.get(key, 0) + term
        poly = {key: c for key, c in new.items() if c}
    return poly.get(target, 0)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for q in (1, 2):
        skew_check(q)
    for q in range(1, 11):
        equality = [b for b in range(1, q+1) if mixed_cost(q, b) <= 2*q-2]
        assert equality == ([1, 2] if q == 2 else [1])
    print("Mixed-block costs checked for 1 <= b <= q <= 10")
    print("t, Schur coefficient for (2^t), coefficient for (3,3,2^(t-2))")
    for t in range(2, 7):
        even = schur_coefficient([2]*t)
        odd = schur_coefficient([3, 3]+[2]*(t-2))
        assert even > 0 and odd < 0
        print(t, even, odd)


if __name__ == "__main__":
    main()

