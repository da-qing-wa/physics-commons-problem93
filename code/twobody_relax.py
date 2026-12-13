"""Two-body relaxation: p <= per(Yt Yt^H) / <B|(Phi Phi^H)^{-1}|B>, normalized '++' input.
G = [Xt; Yt] (7x5 contraction), Xt 4x5 data rows, Yt 3x5 herald rows (normalized input modes).
Phi columns: Fock vectors of (x_c . a^dag)(x_d . a^dag)|0>, c<d, in the 10-dim 2-photon space of 4 data modes.
B: normalized Fock vector of the target state for the ++ input, prop. to sum_{a,b} s_ab a_a^dag a_{2+b}^dag |0>.
"""
import sys, itertools, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
PAIRS4 = [(r, s) for r in range(4) for s in range(r, 4)]
CD = list(itertools.combinations(range(5), 2))
PERM3 = list(itertools.permutations(range(3)))
def fock2(x, y):   # Fock amplitudes of (x.a)(y.a)|0> in basis |r,s>, r<=s (normalized basis)
    out = []
    for r, s in PAIRS4:
        if r == s: out.append(np.sqrt(2) * x[r] * y[r] if not torch.is_tensor(x) else (2 ** .5) * x[r] * y[r])
        else: out.append(x[r] * y[s] + x[s] * y[r])
    return torch.stack(out)
sgn = {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): -1}
Bv = torch.zeros(10, dtype=torch.complex128)
for (a, b), sg in sgn.items():
    Bv[PAIRS4.index((a, 2 + b))] = sg
Bv = Bv / torch.linalg.norm(Bv)
def per3(A): return sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)
def bound(G):
    X, Y = G[:4], G[4:]
    Phi = torch.stack([fock2(X[:, c], X[:, d]) for c, d in CD], dim=1)   # 10x10
    Gm = Phi @ Phi.conj().T + 1e-14 * torch.eye(10)
    q = (Bv.conj() @ torch.linalg.solve(Gm, Bv)).real
    perP = per3(Y @ Y.conj().T).real
    return perP / q
def Gof(th):
    A = th[:196].reshape(14, 14) + 1j * th[196:].reshape(14, 14)
    U = torch.linalg.matrix_exp(A - A.conj().T); return U[:7, :5]
best = 0
for s in range(int(sys.argv[1])):
    th = torch.tensor(np.random.default_rng(s).normal(scale=.6, size=392), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.02)
    for k in range(500):
        opt.zero_grad(); v = bound(Gof(th)); (-v).backward(); opt.step()
    best = max(best, float(bound(Gof(th))))
    print(s, round(float(bound(Gof(th))), 5), 'best', round(best, 5), flush=True)
