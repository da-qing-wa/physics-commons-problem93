"""Numerical test of: per(P) * sqrt((1-l2)(1-l3)) <= 2/9 for 3x3 PSD P, eigenvalues 1 >= l1 >= l2 >= l3 >= 0."""
import itertools, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
PERM3 = list(itertools.permutations(range(3)))
def per3(A): return sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)
def f(th):
    A = th[:9].reshape(3, 3) + 1j * th[9:18].reshape(3, 3)
    U = torch.linalg.matrix_exp(A - A.conj().T)
    l = torch.sigmoid(th[18:21]); l = torch.sort(l, descending=True).values
    l = torch.cat([torch.ones(1), l[1:]])        # monotonicity: take l1 = 1
    P = U @ torch.diag(l.to(torch.complex128)) @ U.conj().T
    return per3(P).real * torch.sqrt((1 - l[1]) * (1 - l[2])), l
best = 0
for s in range(200):
    th = torch.tensor(np.random.default_rng(s).normal(size=21), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.03)
    for k in range(400):
        opt.zero_grad(); v, _ = f(th); (-v).backward(); opt.step()
    v, l = f(th)
    if float(v) > best: best = float(v); bl = l.detach().numpy()
print('max', best, '2/9=', 2 / 9, 'at eigenvalues', bl)
