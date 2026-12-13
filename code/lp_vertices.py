"""Exact vertex enumeration of the moment polytope used in the permanent lemma.

Variables w_alpha >= 0, alpha = (a1,a2,a3), a1+a2+a3 = 3 (10 variables).
Constraints (all valid for w_alpha = |<alpha_U|111>|^2, U unitary):
  mean:    sum_alpha alpha_m w_alpha = 1                      (m = 1,2,3)   [implies sum w = 1]
  triple:  w_{3 e_m} <= 2/9                                   (m = 1,2,3)
  second:  sum_alpha alpha_m (alpha_m - 1) w_alpha <= 4/3     (m = 1,2,3)
Prints the vertices (exact rationals) to stdout as JSON lines.
"""
import itertools, json
from fractions import Fraction as Fr
import sympy as sp

AL = [a for a in itertools.product(range(4), repeat=3) if sum(a) == 3]
n = len(AL)
# rows: (coeffs, rhs, kind) ; kind 'eq' or 'ub'
eqs = [([Fr(a[m]) for a in AL], Fr(1)) for m in range(3)]
ubs = []
for m in range(3):
    ubs.append(([Fr(1) if a == tuple(3 if i == m else 0 for i in range(3)) else Fr(0) for a in AL], Fr(2, 9)))
for m in range(3):
    ubs.append(([Fr(a[m] * (a[m] - 1)) for a in AL], Fr(4, 3)))
for j in range(n):   # nonnegativity as -w_j <= 0
    ubs.append(([Fr(-1) if i == j else Fr(0) for i in range(n)], Fr(0)))


def feasible(w):
    if any(sum(c * x for c, x in zip(row, w)) != r for row, r in eqs): return False
    return all(sum(c * x for c, x in zip(row, w)) <= r for row, r in ubs)


verts = set()
for act in itertools.combinations(range(len(ubs)), n - 3):
    A = sp.Matrix([list(map(sp.Rational, row)) for row, _ in eqs] + [list(map(sp.Rational, ubs[k][0])) for k in act])
    b = sp.Matrix([sp.Rational(r) for _, r in eqs] + [sp.Rational(ubs[k][1]) for k in act])
    if A.rank() < n: continue
    sol = A.gauss_jordan_solve(b)[0]
    w = tuple(Fr(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in sol)
    if feasible(w): verts.add(w)
for w in sorted(verts):
    print(json.dumps({'alphas': AL, 'w': [str(x) for x in w]}))
