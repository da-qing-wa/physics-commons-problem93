"""Numerical maximum of the 'Bell' relaxation B(Y) = 1/2 * sigma_4(T^{1/2} H(Y) conj(T)^{1/2})^2.

Y: 3x5 complex (herald rows; columns = (A0+A1), (B0+B1), anc4, anc5, anc6 of the '++' input).
T = diag(2,2,1,1,1) - Y^H Y must be PSD (contractivity of M on the '++' input vectors).
H(Y)_{ij} = per(Y with columns i,j removed) (3x3 permanent), H_ii = 0.
Every exact gate satisfies X H X^T = alpha*S with X^H X <= T, X 4x5, S S^H = 2I, hence p <= B(Y).
"""
import itertools, sys
import numpy as np
import torch
torch.set_default_dtype(torch.float64)
PERM3 = list(itertools.permutations(range(3)))
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]


def per3(A):
    return sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)


def Hmat(Y):
    H = torch.zeros(5, 5, dtype=torch.complex128)
    for (i, j) in PAIRS:
        cols = [k for k in range(5) if k not in (i, j)]
        v = per3(Y[:, cols])
        H = H.index_put((torch.tensor([i, j]), torch.tensor([j, i])), torch.stack([v, v]))
    return H


def B_of(Y):
    T = torch.diag(torch.tensor([2., 2., 1., 1., 1.], dtype=torch.complex128)) - Y.conj().T @ Y
    ev, V = torch.linalg.eigh(T)
    if ev.min() < -1e-12:
        return None, ev.min()
    Th = V @ torch.diag(ev.clamp(min=0).sqrt().to(torch.complex128)) @ V.conj().T
    G = Th @ Hmat(Y) @ Th.conj()
    s = torch.linalg.svdvals(G)
    return 0.5 * s[3] ** 2, ev.min()


def run(seed, iters=400):
    rng = np.random.default_rng(seed)
    # parametrize Y = W[:3,:] * Lambda^{1/2}, keep T PSD via Y = Z * diag(sqrt(2),sqrt(2),1,1,1), ||Z|| <= 1
    th = torch.tensor(rng.normal(scale=0.7, size=2 * 64), requires_grad=True)
    sc = torch.tensor([2 ** .5, 2 ** .5, 1, 1, 1], dtype=torch.complex128)

    def Yof(th):
        A = th[:64].reshape(8, 8) + 1j * th[64:].reshape(8, 8)
        U = torch.linalg.matrix_exp(A - A.conj().T)
        return U[:3, :5] * sc[None, :]     # Z = U[:3,:5] is a contraction
    opt = torch.optim.Adam([th], lr=0.02)
    best = 0
    for k in range(iters):
        opt.zero_grad()
        b, m = B_of(Yof(th))
        (-b).backward()
        opt.step()
        best = max(best, float(b))
    return best, Yof(th).detach()


if __name__ == '__main__':
    torch.set_num_threads(4)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    res = []
    for s in range(n):
        b, Y = run(s)
        res.append(b)
        print(s, round(b, 6), 'max so far', round(max(res), 6), '2/27=', round(2 / 27, 6), flush=True)
