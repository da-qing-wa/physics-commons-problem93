"""Re-polish top candidates with larger penalty weights to show the excess over 2/27 is penalty slack."""
import json, glob, sys, numpy as np, torch
sys.path.insert(0, 'code')
from optimize import resid
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
recs = sorted([json.loads(l) for f in glob.glob('runs/opt_s*.jsonl') for l in open(f)], key=lambda r: -r['p'] if r['R'] < 1e-8 else 0)[:5]
for r in recs:
    M0 = np.array([[complex(*z) for z in row] for row in r['M']])
    # dilate to unitary 14x14 and optimize directly over the 7x7 block parametrized by the Cayley-free route:
    # here we optimize M = M0 + dM with a hard contraction penalty instead (simple and sufficient for a check)
    dM = torch.zeros(2, 7, 7, requires_grad=True)
    M0t = torch.tensor(M0)
    for w in [1e5, 1e6, 1e7, 1e8]:
        opt = torch.optim.LBFGS([dM], lr=1, max_iter=500, line_search_fn='strong_wolfe', tolerance_grad=1e-16, tolerance_change=1e-20)
        def cl():
            opt.zero_grad()
            M = M0t + dM[0] + 1j * dM[1]
            a, R = resid(M)
            s = torch.linalg.svdvals(M)[0]
            pen = w * (R / a.abs() ** 2 + torch.relu(s - 1) ** 2)
            L = pen - a.abs() ** 2
            L.backward(); return L
        opt.step(cl)
    with torch.no_grad():
        M = M0t + dM[0] + 1j * dM[1]; a, R = resid(M); s = torch.linalg.svdvals(M)[0]
        M = M / max(1.0, float(s)); a2, R2 = resid(M)
    print(f"before p={r['p']:.10f} R={r['R']:.1e} | after p={abs(complex(a2))**2:.12f} R={float(R2):.1e}  p-2/27={abs(complex(a2))**2-2/27:.2e}")
