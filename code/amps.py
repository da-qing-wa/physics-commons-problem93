"""Herald amplitudes for Problem 93 (three single-photon ancillas), written from task.md.

M is a 7x7 complex matrix, M[row=output, col=input]. Data rails 0..3 (qubit A = 0,1; qubit B = 2,3),
occupied ancilla inputs / designated herald outputs 4,5,6.
For input bits (a,b): columns (a, 2+b, 4, 5, 6). For sorted output pairs (r,s), 0<=r<=s<=3: rows (r, s, 4, 5, 6).
P(r,s;a,b) = permanent of that 5x5 submatrix (repeated rows retained).
Exact CZ: P = alpha * target, target = +1 at (r,s)=(a,2+b) except -1 for (a,b)=(1,1), else 0.
"""
import itertools
import numpy as np

PAIRS = [(r, s) for r in range(4) for s in range(r, 4)]          # 10 sorted pairs
INPUTS = [(0, 0), (0, 1), (1, 0), (1, 1)]
PERMS5 = np.array(list(itertools.permutations(range(5))))        # 120 x 5

ROWS = np.array([[r, s, 4, 5, 6] for (a, b) in INPUTS for (r, s) in PAIRS])     # 40 x 5
COLS = np.array([[a, 2 + b, 4, 5, 6] for (a, b) in INPUTS for (r, s) in PAIRS])  # 40 x 5
TARGET = np.array([(-1.0 if (a, b) == (1, 1) else 1.0) if (r, s) == (a, 2 + b) else 0.0
                   for (a, b) in INPUTS for (r, s) in PAIRS])
TARGET_IDX = np.nonzero(TARGET)[0]
LEAK_IDX = np.nonzero(TARGET == 0)[0]


def perms_np(M):
    """All 40 permanents (numpy, complex)."""
    sub = M[ROWS[:, :, None], COLS[:, None, :]]              # 40 x 5 x 5
    # perm = sum_p prod_j sub[p[j], j]
    vals = sub[:, PERMS5, np.arange(5)[None, :]]             # 40 x 120 x 5
    return vals.prod(axis=2).sum(axis=1)


def herald(M):
    """Return (alpha, max leakage/inconsistency residual)."""
    P = perms_np(M)
    t = P[TARGET_IDX] * TARGET[TARGET_IDX]
    alpha = t.mean()
    res = np.concatenate([P[LEAK_IDX], t - alpha])
    return alpha, np.abs(res).max()


def contraction_defect_min_eig(M):
    return np.linalg.eigvalsh(np.eye(M.shape[1]) - M.conj().T @ M).min()
