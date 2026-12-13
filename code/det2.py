"""Two-ancilla determinant relaxation: max over Y (2x4) of sqrt(det(T)|det H|)/2, T = diag(2,2,1,1)-Y^H Y."""
import itertools, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
sc = torch.tensor([2 ** .5, 2 ** .5, 1, 1], dtype=torch.complex128)
def Yof(th):
    A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8)
    U = torch.linalg.matrix_exp(A - A.conj().T); return U[:2, :4] * sc[None, :]
def H2(Y):
    H = torch.zeros(4, 4, dtype=torch.complex128)
    for i, j in itertools.combinations(range(4), 2):
        k, l = [m for m in range(4) if m not in (i, j)]
        v = Y[0, k] * Y[1, l] + Y[0, l] * Y[1, k]
        E = torch.zeros(4, 4, dtype=torch.complex128); E[i, j] = 1; E[j, i] = 1
        H = H + v * E
    return H
def f(Y):
    T = torch.diag(torch.tensor([2., 2., 1., 1.], dtype=torch.complex128)) - Y.conj().T @ Y
    return (torch.linalg.det(T).real.clamp(min=0) * torch.linalg.det(H2(Y)).abs()).sqrt() / 2
best = 0
for s in range(8):
    th = torch.tensor(np.random.default_rng(s).normal(scale=.7, size=128), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.02)
    for k in range(600):
        opt.zero_grad(); v = f(Yof(th)); (-v).backward(); opt.step()
    best = max(best, float(f(Yof(th))))
print('two-ancilla det relaxation max ~', best, ' 4/(27 sqrt3)=', 4 / (27 * 3 ** .5))
