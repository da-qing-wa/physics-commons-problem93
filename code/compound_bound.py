"""Universal bound from the '++' determinant relation via 4th compound matrices (numerical max over Y).
4|alpha|^4 = |xi^T C4(H) xi| with xi = maximal minors of X (4x5), xi^* xi^T <= C4(T); hence
p^2 <= 1/4 * sigma_max(C4(T)^{1/2} C4(H) C4(conj T)^{1/2}).
"""
import sys, itertools, numpy as np, torch
sys.path.insert(0, 'code')
from bell_relax import Hmat
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
SUBS = list(itertools.combinations(range(5), 4))
def C4(A):
    return torch.stack([torch.stack([torch.linalg.det(A[list(I)][:, list(J)]) for J in SUBS]) for I in SUBS])
sc = torch.tensor([2 ** .5, 2 ** .5, 1, 1, 1], dtype=torch.complex128)
def Yof(th):
    A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8)
    U = torch.linalg.matrix_exp(A - A.conj().T)
    return U[:3, :5] * sc[None, :]
def psd_sqrt(A):
    ev, V = torch.linalg.eigh(A); return V @ torch.diag(ev.clamp(min=1e-30).sqrt().to(torch.complex128)) @ V.conj().T
def bound(Y):
    T = torch.diag(torch.tensor([2., 2., 1., 1., 1.], dtype=torch.complex128)) - Y.conj().T @ Y
    R = psd_sqrt(C4(T))
    s = torch.linalg.svdvals(R @ C4(Hmat(Y)) @ R.conj())[0]
    return (s / 4).sqrt()
if __name__ == '__main__':
    best = 0
    for seed in range(int(sys.argv[1])):
        th = torch.tensor(np.random.default_rng(seed).normal(scale=0.7, size=128), requires_grad=True)
        opt = torch.optim.Adam([th], lr=0.02)
        for k in range(400):
            opt.zero_grad(); v = bound(Yof(th)); (-v).backward(); opt.step()
        b = float(bound(Yof(th))); best = max(best, b)
        print(seed, round(b, 6), 'best', round(best, 6), flush=True)

    if len(sys.argv) > 2:
        # polish best seed with LBFGS and print structure
        seed = int(sys.argv[2])
        th = torch.tensor(np.random.default_rng(seed).normal(scale=0.7, size=128), requires_grad=True)
        opt = torch.optim.Adam([th], lr=0.02)
        for k in range(400):
            opt.zero_grad(); v = bound(Yof(th)); (-v).backward(); opt.step()
        opt = torch.optim.LBFGS([th], lr=0.5, max_iter=3000, line_search_fn='strong_wolfe', tolerance_grad=1e-15, tolerance_change=1e-18)
        def cl():
            opt.zero_grad(); v = -bound(Yof(th)); v.backward(); return v
        opt.step(cl)
        Y = Yof(th).detach()
        print('polished', float(bound(Y)), '4/(27 sqrt3)=', 4 / (27 * 3 ** .5))
        np.set_printoptions(precision=4, suppress=True, linewidth=150)
        print('|Y|=\n', np.abs(Y.numpy())); print('sv Y', np.linalg.svd(Y.numpy(), compute_uv=False))
        print('|H|=\n', np.abs(Hmat(Y).numpy()))
        np.save('runs/compound_Y.npy', Y.numpy())
