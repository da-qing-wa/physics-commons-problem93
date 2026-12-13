"""Test invariances of the compound (determinant) relaxation value under Y -> W Y and Y -> Y R."""
import sys, numpy as np, torch, itertools
sys.path.insert(0, 'code')
from compound_bound import bound, C4
from bell_relax import Hmat
torch.set_default_dtype(torch.float64)
rng = np.random.default_rng(5)
def haar(n):
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Q, R = np.linalg.qr(Z); return Q * (np.diag(R) / abs(np.diag(R)))
def randY():
    Z = haar(8)[:3, :5] * np.array([2 ** .5, 2 ** .5, 1, 1, 1]); return torch.tensor(Z)
for trial in range(3):
    Y = randY()
    W = torch.tensor(haar(3)); R = torch.tensor(np.block([[haar(2), np.zeros((2, 3))], [np.zeros((3, 2)), haar(3)]]))
    Rd = torch.tensor(np.diag(np.exp(1j * rng.uniform(0, 6.3, 5))))
    print('f(Y)', float(bound(Y)), ' f(WY)', float(bound(W @ Y)), ' f(YR)', float(bound(Y @ R)), ' f(Y Rdiag)', float(bound(Y @ Rd)))
    # covariance of H under column unitary: compare H(YR) with R^T H(Y) R, and with permanental structure
    H = Hmat(Y); HR = Hmat(Y @ R)
    print('   |H(YR) - R^T H R| =', float((HR - R.T @ H @ R).abs().max()), '  sv H(Y)', np.round(torch.linalg.svdvals(H).numpy(), 4), ' sv H(YR)', np.round(torch.linalg.svdvals(HR).numpy(), 4))
