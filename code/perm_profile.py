"""For fixed eigenvalues (1, l2, l3) compute max_U per(U diag U^H) and the lemma value F = per*sqrt((1-l2)(1-l3))."""
import itertools, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
PERM3 = list(itertools.permutations(range(3)))
def per3(A): return sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)
def maxper(l2, l3, starts=30):
    lam = torch.tensor([1., l2, l3], dtype=torch.complex128); best = 0
    for s in range(starts):
        th = torch.tensor(np.random.default_rng(s).normal(size=18), requires_grad=True)
        opt = torch.optim.Adam([th], lr=0.05)
        for k in range(250):
            A = th[:9].reshape(3, 3) + 1j * th[9:].reshape(3, 3); U = torch.linalg.matrix_exp(A - A.conj().T)
            v = per3(U @ torch.diag(lam) @ U.conj().T).real
            opt.zero_grad(); (-v).backward(); opt.step()
        best = max(best, float(v))
    return best
print(' l2    l3   maxper   F      2/9-F')
for l2 in [0, .05, .1, .2, .3, .4, .5, .6, .7, .8, .9]:
    for l3 in sorted(set([0, l2 / 2, l2])):
        m = maxper(l2, l3, 12); F = m * np.sqrt((1 - l2) * (1 - l3))
        print(f'{l2:.2f} {l3:.3f} {m:.5f} {F:.5f} {2/9-F:.5f}', flush=True)
