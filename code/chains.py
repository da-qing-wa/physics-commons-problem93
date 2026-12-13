"""Numerical maxima of elementary upper-bound chains (to pick a provable route)."""
import sys, numpy as np, torch
sys.path.insert(0, 'code')
from bell_relax import Hmat
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
sc = torch.tensor([2 ** .5, 2 ** .5, 1, 1, 1], dtype=torch.complex128)
L = torch.diag(torch.tensor([2., 2., 1., 1., 1.], dtype=torch.complex128))
def Yof(th):
    A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8)
    U = torch.linalg.matrix_exp(A - A.conj().T); return U[:3, :5] * sc[None, :]
def f1(Y):   # decoupled spectra: prod top4 eig(T) * prod top4 sv(H)
    T = L - Y.conj().T @ Y; ev = torch.linalg.eigvalsh(T).clamp(min=0).flip(0); s = torch.linalg.svdvals(Hmat(Y))
    return (ev[:4].prod() * s[:4].prod()).sqrt() / 2
def f2(Y):   # AM-GM on both: (sum top4 eig/4)^4 * (sum top4 sv^2/4)^2
    T = L - Y.conj().T @ Y; ev = torch.linalg.eigvalsh(T).clamp(min=0).flip(0); s = torch.linalg.svdvals(Hmat(Y))
    return ((ev[:4].sum() / 4) ** 4 * ((s[:4] ** 2).sum() / 4) ** 2).sqrt() / 2
def f3(Y):   # cruder: (tr T/4)^4 (||H||_F^2/4)^2
    T = L - Y.conj().T @ Y; H = Hmat(Y)
    return ((torch.trace(T).real / 4) ** 4 * ((H.abs() ** 2).sum() / 4) ** 2).sqrt() / 2
F = dict(f1=f1, f2=f2, f3=f3)[sys.argv[1]]
best = 0
for s in range(int(sys.argv[2])):
    th = torch.tensor(np.random.default_rng(s).normal(scale=.7, size=128), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.02)
    for k in range(500):
        opt.zero_grad(); v = F(Yof(th)); (-v).backward(); opt.step()
    best = max(best, float(F(Yof(th))))
print(sys.argv[1], 'max ~', round(best, 6))
