"""Maximize simple Y-only relaxations of the '++' Bell condition (numerical exploration)."""
import sys, numpy as np, torch
sys.path.insert(0, 'code')
from bell_relax import Hmat
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
sc = torch.tensor([2 ** .5, 2 ** .5, 1, 1, 1], dtype=torch.complex128)
def Yof(th):
    A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8)
    U = torch.linalg.matrix_exp(A - A.conj().T)
    return U[:3, :5] * sc[None, :]
def T_of(Y): return torch.diag(torch.tensor([2., 2., 1., 1., 1.], dtype=torch.complex128)) - Y.conj().T @ Y
def f_trace(Y):
    T = T_of(Y); H = Hmat(Y)
    return (torch.trace(T @ H @ T.conj() @ H.conj().T).real) / 8
def f_top4(Y):
    T = T_of(Y); H = Hmat(Y)
    ev, V = torch.linalg.eigh(T); Th = V @ torch.diag(ev.clamp(min=0).sqrt().to(torch.complex128)) @ V.conj().T
    s = torch.linalg.svdvals(Th @ H @ Th.conj()) ** 2
    return s[:4].sum() / 8
def f_geo4(Y):
    T = T_of(Y); H = Hmat(Y)
    ev, V = torch.linalg.eigh(T); Th = V @ torch.diag(ev.clamp(min=0).sqrt().to(torch.complex128)) @ V.conj().T
    s = torch.linalg.svdvals(Th @ H @ Th.conj()) ** 2
    return (s[:4].prod()) ** 0.25 / 2
F = dict(trace=f_trace, top4=f_top4, geo4=f_geo4)[sys.argv[1]]
best = 0
for seed in range(int(sys.argv[2])):
    th = torch.tensor(np.random.default_rng(seed).normal(scale=0.7, size=128), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.02)
    for k in range(400):
        opt.zero_grad(); v = F(Yof(th)); (-v).backward(); opt.step()
    best = max(best, float(F(Yof(th))))
print(sys.argv[1], 'max ~', best)
