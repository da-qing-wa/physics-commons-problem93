"""Cauchy-Schwarz (w = B) version of the two-body relaxation:
p <= per(Yt Yt^H) * sum_{c<d} |<B|phi_cd>|^2,  <B|phi_cd> = (1/2) x_c^T S x_d,  S = [[0,K],[K^T,0]], K=[[1,1],[1,-1]].
Also reports intermediate quantities at the maximizer."""
import sys, itertools, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
PERM3 = list(itertools.permutations(range(3)))
K = torch.tensor([[1., 1.], [1., -1.]])
S = torch.zeros(4, 4); S[:2, 2:] = K; S[2:, :2] = K.T; S = S.to(torch.complex128)
def per3(A): return sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)
def parts(G):
    X, Y = G[:4], G[4:]
    W = X.T @ S @ X / 2
    off = (W.abs() ** 2).sum() - (torch.diagonal(W).abs() ** 2).sum()
    return per3(Y @ Y.conj().T).real, off / 2
def F(G):
    a, b = parts(G); return a * b
def Gof(th):
    A = th[:196].reshape(14, 14) + 1j * th[196:].reshape(14, 14)
    U = torch.linalg.matrix_exp(A - A.conj().T); return U[:7, :5]
best = (0, None)
for s in range(int(sys.argv[1])):
    th = torch.tensor(np.random.default_rng(s).normal(scale=.6, size=392), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.02)
    for k in range(600):
        opt.zero_grad(); v = F(Gof(th)); (-v).backward(); opt.step()
    v = float(F(Gof(th)))
    if v > best[0]: best = (v, Gof(th).detach())
    print(s, round(v, 6), 'best', round(best[0], 6), flush=True)
G = best[1]; a, b = parts(G)
np.set_printoptions(precision=3, suppress=True, linewidth=160)
print('per(YY^H)=', float(a), ' sum|<B|phi>|^2=', float(b))
print('sv X', np.linalg.svd(G[:4].numpy(), compute_uv=False), ' sv Y', np.linalg.svd(G[4:].numpy(), compute_uv=False))
print('|G|=\n', np.abs(G.numpy()))
