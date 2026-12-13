"""Summarize optimizer results: distribution of p and structure of near-optimal solutions."""
import json, sys, glob
import numpy as np
recs = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
ps = np.array([r['p'] for r in recs]); Rs = np.array([r['R'] for r in recs])
feas = Rs < 1e-8
print('n', len(recs), 'feasible', feas.sum(), 'max p feasible', ps[feas].max() if feas.any() else None, '2/27=', 2/27)
print('top p (feasible):', np.sort(ps[feas])[-10:])
hist = np.histogram(ps[feas], bins=[0, .01, .02, .03, .04, .05, .0625-1e-4, .0625+1e-4, .07, 2/27-1e-5, 2/27+1e-5, 1])
print('hist', hist[0], '\nbins', np.round(hist[1], 5))
np.set_printoptions(precision=3, suppress=True, linewidth=180)
for r in sorted([r for r in recs if r['R'] < 1e-8], key=lambda r: -r['p'])[: int(sys.argv[0] and 3)]:
    M = np.array([[complex(*z) for z in row] for row in r['M']])
    H = M[:4, 4:]; C = M[4:, :4]; D = M[4:, 4:]
    print('p', r['p'], 'sv(M)', np.linalg.svd(M, compute_uv=False))
    print(' sv(H)', np.linalg.svd(H, compute_uv=False), 'sv(C)', np.linalg.svd(C, compute_uv=False), 'sv(D)', np.linalg.svd(D, compute_uv=False))
    print(' |M| ancilla cols:\n', np.abs(M))
