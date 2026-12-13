"""Numerically evaluate a circuit.json in the task format (for sanity checks only)."""
import json, sys
import numpy as np
from mpmath import mp, polyroots, mpf
sys.path.insert(0, __import__('os').path.dirname(__file__))
from amps import herald, contraction_defect_min_eig

def load(path):
    d = json.load(open(path))
    f = d['polynomial']; iv = d['interval']; D = d['denominator']
    mp.dps = 60
    if len(f) == 2 and f == [0, 1]:
        x = mpf(0)
    else:
        lo = mpf(iv['lower']) / 2**iv['bits']; hi = mpf(iv['upper']) / 2**iv['bits']
        roots = polyroots(f[::-1], maxsteps=500, extraprec=500)
        x = [r.real for r in roots if abs(r.imag) < 1e-30 and lo <= r.real <= hi][0]
    ev = lambda c: sum(mpf(ci) * x**i for i, ci in enumerate(c))
    M = np.array([[complex(float(ev(R)) / D, float(ev(I)) / D) for (R, I) in row] for row in d['matrix']])
    return M

if __name__ == '__main__':
    M = load(sys.argv[1])
    a, res = herald(M)
    print('alpha', a, '|alpha|^2', abs(a)**2, '2/27=', 2/27, 'res', res, 'min eig defect', contraction_defect_min_eig(M))
    np.set_printoptions(precision=4, suppress=True, linewidth=200)
    print(M)
