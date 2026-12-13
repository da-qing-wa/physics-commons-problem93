"""Penalty-method search for exact three-ancilla CZ circuits with large |alpha|^2.

M = top-left 7x7 block of a 14x14 unitary exp(X - X^H) (every 7x7 contraction arises this way).
Loss = w * R(M)/|alpha|^2 - |alpha|^2, R = sum |leakage|^2 + sum |signed target - alpha|^2, alpha = mean signed target.
Penalty weight w is increased in stages; final candidates are reported with their residual.
Usage: OMP_NUM_THREADS=4 python3 optimize.py --restarts 200 --seed 0 --out results.jsonl
"""
import argparse, json, time, sys, os
import numpy as np
import torch
sys.path.insert(0, os.path.dirname(__file__))
from amps import ROWS, COLS, TARGET, TARGET_IDX, LEAK_IDX, PERMS5

torch.set_default_dtype(torch.float64)
ROWS_t = torch.tensor(ROWS); COLS_t = torch.tensor(COLS)
PERMS_t = torch.tensor(PERMS5)
SIGN_t = torch.tensor(TARGET[TARGET_IDX], dtype=torch.complex128)
TI = torch.tensor(TARGET_IDX); LI = torch.tensor(LEAK_IDX)
AR5 = torch.arange(5)


def perms(M):
    sub = M[ROWS_t[:, :, None], COLS_t[:, None, :]]        # 40x5x5
    vals = sub[:, PERMS_t, AR5[None, :]]                   # 40x120x5
    return vals.prod(dim=2).sum(dim=1)


def unpack(theta, n=14, k=7):
    A = theta[: n * n].reshape(n, n) + 1j * theta[n * n:].reshape(n, n)
    X = A - A.conj().T
    U = torch.linalg.matrix_exp(X)
    return U[:k, :k]


def resid(M):
    P = perms(M)
    t = P[TI] * SIGN_t
    alpha = t.mean()
    R = (P[LI].abs() ** 2).sum() + ((t - alpha).abs() ** 2).sum()
    return alpha, R


def run_one(rng, n=14, scale=0.6, stages=(0.01, 0.1, 1.0, 10.0, 100.0, 1e3, 1e4), iters=300):
    theta = torch.tensor(rng.normal(scale=scale, size=2 * n * n), requires_grad=True)
    for w in stages:
        opt = torch.optim.LBFGS([theta], lr=1, max_iter=iters, line_search_fn='strong_wolfe',
                                tolerance_grad=1e-12, tolerance_change=1e-15)

        def closure():
            opt.zero_grad()
            alpha, R = resid(unpack(theta, n))
            L = w * R / (alpha.abs() ** 2 + 1e-12) - alpha.abs() ** 2
            L.backward()
            return L
        opt.step(closure)
    with torch.no_grad():
        M = unpack(theta, n)
        alpha, R = resid(M)
    return M.numpy(), complex(alpha), float(R)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--restarts', type=int, default=50)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--scale', type=float, default=0.6)
    ap.add_argument('--out', default='results.jsonl')
    a = ap.parse_args()
    torch.set_num_threads(int(os.environ.get('OMP_NUM_THREADS', '4')))
    rng = np.random.default_rng(a.seed)
    best = 0
    with open(a.out, 'a') as fo:
        for k in range(a.restarts):
            t0 = time.time()
            M, alpha, R = run_one(rng, scale=a.scale)
            p = abs(alpha) ** 2
            rec = dict(seed=a.seed, k=k, p=p, R=R, sec=time.time() - t0,
                       M=[[[z.real, z.imag] for z in row] for row in M])
            fo.write(json.dumps(rec) + '\n'); fo.flush()
            if R < 1e-8: best = max(best, p)
            print(f'{k:4d} p={p:.6f} R={R:.2e} best_feasible={best:.6f} ({time.time()-t0:.1f}s)', flush=True)
