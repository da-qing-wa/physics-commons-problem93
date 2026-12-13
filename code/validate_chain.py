"""Numerical validation of each step of the 2/9 proof chain.
(a) random contractions: det S, AM-GM step, Weyl step, permanent Cauchy-Binet step, Fock-weight constraints;
(b) actual gate solutions from the optimizer: alpha B = Gamma_2(Xt) u and the final inequality p <= per(YY^H) sqrt(...)."""
import itertools, json, glob, math, numpy as np
rng = np.random.default_rng(7)
PERM3 = list(itertools.permutations(range(3))); SUBS = list(itertools.combinations(range(5), 3))
PAIRS4 = [(r, s) for r in range(4) for s in range(r, 4)]; CD = list(itertools.combinations(range(5), 2))
per3 = lambda A: sum(A[0, p[0]] * A[1, p[1]] * A[2, p[2]] for p in PERM3)
K = np.array([[1, 1], [1, -1]]); S = np.zeros((4, 4)); S[:2, 2:] = K; S[2:, :2] = K.T
print('det S =', round(np.linalg.det(S), 12))
def haar(n):
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Q, R = np.linalg.qr(Z); return Q * (np.diag(R) / abs(np.diag(R)))
def fock2(x, y):
    return np.array([np.sqrt(2) * x[r] * y[r] if r == s else x[r] * y[s] + x[s] * y[r] for r, s in PAIRS4])
Bv = np.zeros(10); 
for (a, b), sg in {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): -1}.items(): Bv[PAIRS4.index((a, 2 + b))] = sg / 2
def msqrt_inv(R):
    ev, V = np.linalg.eigh(R); return V @ np.diag(ev ** -0.5) @ V.conj().T
def gamma2(A):  # matrix of Gamma_2(A) from Sym^2(C^n) (Fock basis) to Sym^2(C^m)
    m, n = A.shape; Pm = [(r, s) for r in range(m) for s in range(r, m)]; Pn = [(c, d) for c in range(n) for d in range(c, n)]
    G = np.zeros((len(Pm), len(Pn)), complex)
    for j, (c, d) in enumerate(Pn):
        v = np.array([np.sqrt(2) * A[r, c] * A[r, d] if r == s else A[r, c] * A[s, d] + A[s, c] * A[r, d] for r, s in Pm])
        G[:, j] = v / (np.sqrt(2) if c == d else 1)
    return G
viol = dict(amgm=0, weyl=0, cb=0, wconstr=0, wsum=0)
for t in range(2000):
    sc = rng.uniform(0.3, 1.0)
    G = haar(7 + 3)[:7, :5] * sc if t % 2 else haar(7)[:, :5]
    X, Y = G[:4], G[4:]
    R = X @ X.conj().T; Ri = msqrt_inv(R)
    lhs = np.linalg.norm(gamma2(Ri)[:, [k for k, (c, d) in enumerate([(c, d) for c in range(4) for d in range(c, 4)])]] @ Bv) ** 2 if False else None
    # ||Gamma_2(R^{-1/2}) B||^2 = (1/8) tr(S conj(R)^{-1} S R^{-1})
    tr = np.trace(S @ np.linalg.inv(R.conj()) @ S @ np.linalg.inv(R)).real / 8
    n2 = np.linalg.norm(gamma2(Ri) @ Bv) ** 2
    viol['amgm'] = max(viol['amgm'], abs(tr - n2), np.linalg.det(R).real ** -0.5 - tr)
    s = np.linalg.svd(Y, compute_uv=False)
    viol['weyl'] = max(viol['weyl'], np.linalg.det(R).real - (1 - s[1] ** 2) * (1 - s[2] ** 2))
    bud = sum(abs(per3(Y[:, list(Sx)])) ** 2 for Sx in SUBS); P = Y @ Y.conj().T
    viol['cb'] = max(viol['cb'], bud - per3(P).real)
    lam, U = np.linalg.eigh(P); lam, U = lam[::-1], U[:, ::-1]
    # Fock weights w_alpha = |<alpha_U|111>|^2 = |per(U^H rows repeated)|^2/alpha!
    tot = 0; perP = 0; mean = np.zeros(3); sec = np.zeros(3)
    for al in [a for a in itertools.product(range(4), repeat=3) if sum(a) == 3]:
        rows = sum([[m] * al[m] for m in range(3)], [])
        Ua = U.conj().T[rows, :]
        wa = abs(per3(Ua)) ** 2 / np.prod([math.factorial(k) for k in al])
        tot += wa; perP += wa * np.prod(lam ** np.array(al)); mean += wa * np.array(al); sec += wa * np.array(al) * (np.array(al) - 1)
        if max(al) == 3: viol['wconstr'] = max(viol['wconstr'], wa - 2 / 9)
    viol['wsum'] = max(viol['wsum'], abs(tot - 1), abs(perP - per3(P).real), abs(mean - 1).max(), (sec - 4 / 3).max())
print('max violations (should be <= ~1e-12):', {k: float(v) for k, v in viol.items()})
# (b) gate solutions
recs = [json.loads(l) for f in glob.glob('runs/opt_s*.jsonl') for l in open(f)]
recs = [r for r in recs if r['R'] < 1e-10 and r['p'] > 1e-3][:200]
E = np.zeros((7, 5)); E[0, 0] = E[1, 0] = E[2, 1] = E[3, 1] = 2 ** -.5; E[4, 2] = E[5, 3] = E[6, 4] = 1
worst_res = 0; worst_ratio = 0
for r in recs:
    M = np.array([[complex(*z) for z in row] for row in r['M']]); G = M @ E; X, Y = G[:4], G[4:]
    u = {cd: per3(Y[:, [k for k in range(5) if k not in cd]]) for cd in CD}
    Psi = sum(u[cd] * fock2(X[:, cd[0]], X[:, cd[1]]) for cd in CD)
    alpha = Psi @ Bv  # since ||B||=1
    worst_res = max(worst_res, np.linalg.norm(Psi - alpha * Bv))
    s = np.linalg.svd(Y, compute_uv=False)
    bound = per3(Y @ Y.conj().T).real * np.sqrt((1 - s[1] ** 2) * (1 - s[2] ** 2))
    worst_ratio = max(worst_ratio, abs(alpha) ** 2 / bound); 
    assert abs(abs(alpha) ** 2 - r['p']) < 1e-6
print(len(recs), 'gate solutions: max ||Psi - alpha B|| =', worst_res, ' max p/bound =', worst_ratio, ' (must be <= 1)')
