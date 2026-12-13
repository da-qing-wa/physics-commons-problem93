import itertools, numpy as np
from scipy.optimize import linprog
AL = [a for a in itertools.product(range(4), repeat=3) if sum(a) == 3]
def lpd(l2, l3):
    lam = np.array([1, l2, l3]); s = np.sqrt((1 - l2) * (1 - l3))
    f = np.array([np.prod(lam ** np.array(a)) for a in AL]) * s
    Aeq = [np.ones(len(AL))] + [np.array([a[m] for a in AL], float) for m in range(3)]; beq = [1, 1, 1, 1]
    Aub, bub = [], []
    for m in range(3):
        e = np.zeros(len(AL)); e[AL.index(tuple(3 if i == m else 0 for i in range(3)))] = 1; Aub.append(e); bub.append(2 / 9)
    for m in range(3):
        Aub.append(np.array([a[m] * (a[m] - 1) for a in AL], float)); bub.append(4 / 3)
    r = linprog(-f, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(AL), method='highs')
    return -r.fun, -r.eqlin.marginals, -r.ineqlin.marginals, r.x
np.set_printoptions(precision=4, suppress=True, linewidth=200)
print('alphas', AL)
for l2, l3 in [(0, 0), (0.1, 0), (0.1, 0.05), (0.3, 0), (0.3, 0.3), (0.5, 0), (0.5, 0.25), (0.8, 0.1), (0.9, 0.9)]:
    v, ye, yi, x = lpd(l2, l3)
    print(f'l=({l2},{l3}) val={v:.5f} y_eq={ye} y_ub(trip,2nd)={yi}\n   w={x}')
