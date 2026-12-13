"""max over 3x5 contractions Yt of  B(Yt) * sqrt((1-s2^2)(1-s3^2)), B = sum_{|S|=3} |per Yt_S|^2 (exact budget)
versus per(Yt Yt^H) (relaxed budget)."""
import sys, itertools, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
PERM3 = list(itertools.permutations(range(3))); SUBS = list(itertools.combinations(range(5), 3))
def per3(A): return sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)
def val(Y, exact):
    s = torch.linalg.svdvals(Y)
    Bud = sum(per3(Y[:, list(S)]).abs() ** 2 for S in SUBS) if exact else per3(Y @ Y.conj().T).real
    return Bud * torch.sqrt((1 - s[1] ** 2).clamp(min=0) * (1 - s[2] ** 2).clamp(min=0))
def Yof(th):
    A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8); U = torch.linalg.matrix_exp(A - A.conj().T); return U[:3, :5]
for exact in [True, False]:
    best = 0
    for s in range(int(sys.argv[1])):
        th = torch.tensor(np.random.default_rng(s).normal(scale=.7, size=128), requires_grad=True)
        opt = torch.optim.Adam([th], lr=0.02)
        for k in range(500):
            opt.zero_grad(); v = val(Yof(th), exact); (-v).backward(); opt.step()
        best = max(best, float(val(Yof(th), exact)))
    print('exact budget' if exact else 'per budget', 'max ~', round(best, 6))
