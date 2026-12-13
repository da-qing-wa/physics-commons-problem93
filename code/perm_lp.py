"""LP relaxation of the 3x3 permanent lemma. Variables w_alpha (alpha in compositions of 3 into 3 parts).
Constraints: sum w = 1; for each mode m: sum alpha_m w = 1 (mean 1), w_{3e_m} <= 2/9, sum alpha_m(alpha_m-1) w <= 4/3.
Objective: sum w_alpha lam^alpha * sqrt((1-l2)(1-l3)), lam = (1,l2,l3)."""
import itertools, numpy as np
from scipy.optimize import linprog
AL = [a for a in itertools.product(range(4), repeat=3) if sum(a) == 3]
def lp(l2, l3, second=True):
    lam = np.array([1, l2, l3]); f = np.array([np.prod(lam ** np.array(a)) for a in AL]) * np.sqrt((1 - l2) * (1 - l3))
    Aeq = [np.ones(len(AL))] + [np.array([a[m] for a in AL]) for m in range(3)]; beq = [1, 1, 1, 1]
    Aub, bub = [], []
    for m in range(3):
        e = np.zeros(len(AL)); e[AL.index(tuple(3 if i == m else 0 for i in range(3)))] = 1; Aub.append(e); bub.append(2 / 9)
        if second: Aub.append(np.array([a[m] * (a[m] - 1) for a in AL])); bub.append(4 / 3)
    r = linprog(-f, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(AL))
    return -r.fun
worst = 0
for l2 in np.linspace(0, 1, 41):
    for l3 in np.linspace(0, l2, 21):
        v = lp(l2, l3); worst = max(worst, v)
        if v > 2 / 9 + 1e-12: print('exceeds at', round(l2, 3), round(l3, 3), v)
print('LP max over grid', worst, '2/9=', 2 / 9)
