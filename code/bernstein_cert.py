"""Exact certificate that every vertex w of the moment polytope satisfies
    g_w(a,b) = 4/81 - (sum_alpha w_alpha a^alpha2 b^alpha3)^2 (1-a)(1-b) >= 0   on [0,1]^2.
Method: tensor Bernstein expansion with exact rationals (fractions.Fraction) and adaptive bisection.
A box is certified when all Bernstein coefficients of g on it are >= 0 (then g >= 0 on the box).
Output: per-vertex number of boxes and minimal corner value; exits nonzero if any box fails at max depth.
Usage: python3 bernstein_cert.py ../certs/lp_vertices.jsonl
"""
import json, sys
from fractions import Fraction as Fr
from math import comb


def poly_mul(p, q):
    r = {}
    for (i, j), c in p.items():
        for (k, l), d in q.items():
            r[(i + k, j + l)] = r.get((i + k, j + l), 0) + c * d
    return {k: v for k, v in r.items() if v != 0}


def g_poly(alphas, w):
    S = {}
    for a, wa in zip(alphas, w):
        if wa != 0:
            S[(a[1], a[2])] = S.get((a[1], a[2]), 0) + wa
    sq = poly_mul(S, S)
    lin = {(0, 0): Fr(1), (1, 0): Fr(-1), (0, 1): Fr(-1), (1, 1): Fr(1)}
    prod = poly_mul(sq, lin)
    g = {k: -v for k, v in prod.items()}
    g[(0, 0)] = g.get((0, 0), 0) + Fr(4, 81)
    return g


def to_matrix(p):
    da = max(i for i, j in p); db = max(j for i, j in p)
    A = [[Fr(0)] * (db + 1) for _ in range(da + 1)]
    for (i, j), c in p.items():
        A[i][j] = c
    return A


def restrict(A, a0, a1, b0, b1):
    """Coefficients of p(a0 + (a1-a0) s, b0 + (b1-b0) t) in monomials s^i t^j."""
    def sub1(coeffs, x0, h):  # univariate: p(x0 + h s)
        n = len(coeffs) - 1
        out = [Fr(0)] * (n + 1)
        for k, c in enumerate(coeffs):
            if c == 0: continue
            for i in range(k + 1):
                out[i] += c * comb(k, i) * (x0 ** (k - i)) * (h ** i)
        return out
    rows = [sub1(row, b0, b1 - b0) for row in A]               # in t
    cols = list(zip(*rows))
    newcols = [sub1(list(col), a0, a1 - a0) for col in cols]   # in s
    return [list(r) for r in zip(*newcols)]


def bernstein(C):
    """Monomial coefficients C[i][j] (s^i t^j) on [0,1]^2 -> Bernstein coefficients."""
    da = len(C) - 1; db = len(C[0]) - 1
    B = [[Fr(0)] * (db + 1) for _ in range(da + 1)]
    for I in range(da + 1):
        for J in range(db + 1):
            B[I][J] = sum(C[i][j] * Fr(comb(I, i), comb(da, i)) * Fr(comb(J, j), comb(db, j))
                          for i in range(I + 1) for j in range(J + 1))
    return B


def certify(A, maxdepth=22):
    stack = [(Fr(0), Fr(1), Fr(0), Fr(1), 0)]; nbox = 0
    while stack:
        a0, a1, b0, b1, d = stack.pop()
        B = bernstein(restrict(A, a0, a1, b0, b1))
        if min(min(r) for r in B) >= 0:
            nbox += 1; continue
        if d >= maxdepth:
            return False, (a0, a1, b0, b1), nbox
        if (a1 - a0) >= (b1 - b0):
            m = (a0 + a1) / 2; stack += [(a0, m, b0, b1, d + 1), (m, a1, b0, b1, d + 1)]
        else:
            m = (b0 + b1) / 2; stack += [(a0, a1, b0, m, d + 1), (a0, a1, m, b1, d + 1)]
    return True, None, nbox


if __name__ == '__main__':
    ok_all = True; total = 0
    for line in open(sys.argv[1]):
        rec = json.loads(line)
        alphas = [tuple(a) for a in rec['alphas']]; w = [Fr(x) for x in rec['w']]
        g = g_poly(alphas, w)
        ok, bad, nb = certify(to_matrix(g))
        total += nb
        print(('OK  ' if ok else 'FAIL'), 'boxes', nb, 'g(0,0)=', g.get((0, 0), 0), 'w=', rec['w'], '' if ok else bad, flush=True)
        ok_all &= ok
    print('ALL VERTICES CERTIFIED' if ok_all else 'SOME VERTEX FAILED', 'total boxes', total)
    sys.exit(0 if ok_all else 1)
