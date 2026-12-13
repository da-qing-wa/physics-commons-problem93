"""Sanity checks for the vertex enumeration and Bernstein certificate."""
import json, sys, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, 'code')
import bernstein_cert as bc
from perm_lp import lp
V = [json.loads(l) for l in open('certs/lp_vertices.jsonl')]
AL = [tuple(a) for a in V[0]['alphas']]
W = np.array([[float(Fr(x)) for x in v['w']] for v in V])
# 1) vertex max == LP max at random points
rng = np.random.default_rng(0); worst = 0
for _ in range(300):
    a, b = sorted(rng.uniform(0, 1, 2), reverse=True)
    f = np.array([a ** al[1] * b ** al[2] for al in AL]) * np.sqrt((1 - a) * (1 - b))
    worst = max(worst, abs((W @ f).max() - lp(a, b)))
print('max |vertex max - LP| over 300 random points:', worst)
# 2) tight vertices
for v, w in zip(V, W):
    if abs(w[AL.index((3, 0, 0))] - 2 / 9) < 1e-12:
        g = bc.g_poly(AL, [Fr(x) for x in v['w']]); print('w300=2/9 vertex: g(0,0)=', g.get((0, 0), 0), ' w=', v['w'])
# 3) negative control: target 3.9/81 must fail for some vertex
def g_bad(alphas, w):
    g = bc.g_poly(alphas, w); g[(0, 0)] -= Fr(1, 810); return g
fails = 0
for v in V:
    ok, bad, nb = bc.certify(bc.to_matrix(g_bad(AL, [Fr(x) for x in v['w']])), maxdepth=12)
    fails += (not ok)
print('negative control (constant 3.9/81): vertices failing =', fails)
# 4) float grid check of all g_w
aa, bb = np.meshgrid(np.linspace(0, 1, 201), np.linspace(0, 1, 201))
mn = min((4 / 81 - (sum(w[k] * aa ** al[1] * bb ** al[2] for k, al in enumerate(AL))) ** 2 * (1 - aa) * (1 - bb)).min() for w in W)
print('min over vertices and 201x201 grid of g:', mn)
