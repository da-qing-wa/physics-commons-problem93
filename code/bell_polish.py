"""Polish the Bell relaxation maximum: Adam warm start then LBFGS, many seeds; prints best and saves Y."""
import sys, numpy as np, torch
sys.path.insert(0, 'code')
from bell_relax import B_of
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
sc = torch.tensor([2 ** .5, 2 ** .5, 1, 1, 1], dtype=torch.complex128)
def Yof(th):
    A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8)
    U = torch.linalg.matrix_exp(A - A.conj().T)
    return U[:3, :5] * sc[None, :]
best = (0, None)
for seed in range(int(sys.argv[1]), int(sys.argv[2])):
    rng = np.random.default_rng(seed)
    th = torch.tensor(rng.normal(scale=0.7, size=128), requires_grad=True)
    opt = torch.optim.Adam([th], lr=0.02)
    for k in range(300):
        opt.zero_grad(); b, _ = B_of(Yof(th)); (-b).backward(); opt.step()
    opt = torch.optim.LBFGS([th], lr=0.5, max_iter=2000, line_search_fn='strong_wolfe', tolerance_grad=1e-14, tolerance_change=1e-16)
    def cl():
        opt.zero_grad(); b, _ = B_of(Yof(th)); (-b).backward(); return -b
    try: opt.step(cl)
    except Exception as e: pass
    b = float(B_of(Yof(th))[0])
    if b > best[0]: best = (b, Yof(th).detach().numpy())
    print(seed, f'{b:.8f}', 'best', f'{best[0]:.8f}', '72/925=', f'{72/925:.8f}', flush=True)
np.save(f'runs/bell_best_{sys.argv[1]}.npy', best[1])
