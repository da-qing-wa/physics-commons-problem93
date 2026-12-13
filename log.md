# Work log: Physics Commons Problem 93 (three-ancilla controlled-sign, bound 2/27)

## 2026-12-13
- Read the brief (PROMPT.md, kept out of git), join.txt, the task package `OpenPhysics-Bench/frontier-lo-cz-3photons`
  (task.md, check.py, files/lean; did not open solution/ or private/), accepted issue #433 (DTitovAI) and its proof.md.
- Activity check: `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "Problem 93"` -> only #433
  concerns this problem (accepted 2026-12-13, AI-checked). Broader searches ("controlled-sign", "3photons") found no other.
- DTitovAI/physics-commons-research has no license (GitHub API `license: null`): read only, re-implement from proof.md.
- Downloaded (gitignored, `downloads/`): P93 package incl. previous frontier run `axf-cz3-astra-1` (L2, 2/27),
  P72 package `frontier-knill-two-ancilla-cz` incl. accepted Lean proof `best_run/submission/Solution.lean` (7780 lines,
  2.7 MB, rejudge 5134 s, L4).
- Note: task.md freeze date 2026-11-27 and "downloading ... benchmark artifacts is prohibited" are benchmark-run rules;
  #433 (2026-12-10) postdates the freeze. Building on #433 / P72 as instructed by the brief; flag to user.
- Own amplitude code `code/amps.py` (40 permanents of 5x5 submatrices, from task.md). Sanity: the previous run's L2 circuit
  gives |alpha|^2 = 0.0740740741 = 2/27 (residual 8e-17); #433's circuit gives 1/16.
- Literature opened (via fetch agent): Eisert quant-ph/0409156 (NS gate <= 1/4 for any ancillas; SDP relaxation in real
  weights x at fixed central beam splitter, explicit dual family; single-mode only, no CZ result).
  Knill = arXiv:quant-ph/0110144 (DOI 10.1103/PhysRevA.66.052306 via abs page): Sec. III 2/27 with two helpers, explicit
  V_180 (Eq. 11); optimality stated as open problem, supported by numerics only; no 3-photon remark.
  NOTE: #433 links "Knill's 2/27 circuit" to arXiv:quant-ph/0205044, which is actually Lund & Ralph (PRA 66, 032307).
- Optimizer `code/optimize.py`: 14x14 unitary dilation exp(X-X^H), loss w R/|alpha|^2 - |alpha|^2, LBFGS, w = 0.01..1e4.
  Plain penalty w R - |alpha|^2 collapsed to alpha=0. First 20 restarts: max feasible p = 0.0740741 (= 2/27 within
  penalty slack); every optimum seen is Knill's circuit plus one fully decoupled ancilla (row and column = unit vector).
  Other local optima near 0.0218, 0.0336.
- Digests (private, drafts/): P72 proof structure (support lemma -> spectators -> Bell elimination with square X ->
  degree-10 matrix SOS in Y 2x4); previous P93 run (no Lean main theorem, unrestricted 47/400 uncertified).
  `prior_work.md` written.
- Rank of H across optimizer solutions: all 2/27 optima have rank H = 2 (sigma_3 <= 4e-3, penalty slack); some
  rank-2 solutions at p ~ 0.027-0.034 have a genuinely coupled third photon (max |D_ij| ~ 0.5-0.65), so rank H = 2 does
  NOT reduce exactly to P72. Low-p solutions (~0.02) can have full-rank H.
- Bell relaxation (exact form of P72's elimination, any X 4x5): p <= 1/2 sigma_4(T^{1/2} H(Y) T^-^{1/2})^2,
  T = diag(2,2,1,1,1) - Y^H Y, Y 3x5 herald block of the '++' input. `code/bell_relax.py`, `code/bell_polish.py`:
  max over Y -> 0.07783123 (16 seeds, LBFGS), matching 72/925 = 0.07783784 (the previous run's exact single-input
  value). So the '++' input alone cannot prove 2/27 (gap 5%).
- Simpler relaxations (`code/relax_family.py`): trace version max = 1 (useless); geometric mean of top-4 eigenvalues
  (determinant-type) max ~ 0.0855 (same value P72's run reported for its determinant-only bound).
- Uskov et al., arXiv:0808.1926 (PRA 79, 042326), read via fetch agent: dual-rail CS, numerics with 2,3,4 unentangled
  ancillas, maxima unchanged (2/27); no analytic bound of their own; cite the prior analytic bound 3/4 for unentangled
  resources (Knill, PRA 68, 064303) — the best published analytic bound we know of.
- Determinant/compound relaxation (`code/compound_bound.py`): from XHX^T = alpha S, Cauchy-Binet and
  Lambda^4(X)^H Lambda^4(X) <= Lambda^4(T): p^2 <= 1/4 sigma_max(C4(T)^{1/2} C4(H) C4(T^-)^{1/2}).
  Max over Y (3x5) = 0.08553337321327793 = 4/(27 sqrt 3) (LBFGS polish), attained with the third ancilla bypassed
  (Y row 3 = e_5). Two-ancilla version (`code/det2.py`): same max 4/(27 sqrt 3).
  => candidate universal theorem: p <= 4/(27 sqrt3) ~ 0.0855 for three ancillas (needs a proof of the Y-inequality).
- Optimizer batches (seeds 1,2; stopped at 684 restarts total, jobs killed): 600 feasible (R<1e-8); 223 at 2/27
  within penalty slack; none above. Re-polishing the 5 best with weights up to 1e8 (`code/repolish.py`) gives
  residual ~1e-18 and p = 2/27 - (3..7)e-8: the apparent excess was penalty slack. Local optima seen: ~0.0141,
  ~0.0218, ~0.027-0.029, ~0.0336, ~0.047, 1/16.
- Elementary chains (`code/chains.py`): decoupled spectra prod_4 eig(T) * prod_4 sv(H) -> 0.122; AM-GM chains 0.32.
- Structural: on the rank-H=2 stratum with per D != 0 the problem is exactly Knill's two-mode CS with k=3 helpers
  (5x5 contraction N; c00 c11 = -c10 c01; p = |c10 c01 / c00|^2 with |c10|,|c01| <= |c00|; four leakage permanents 0),
  posed as open in Knill quant-ph/0110144 Sec. IV.
- Checkpoint: no new rigorous result yet. Reported to the user with options.

## 2026-12-13 (cont.) — user chose direction 1 (universal bound via determinant relaxation)
- Invariance test (`code/invariance_test.py`): the compound/determinant bound is invariant only under diagonal phases
  (not under herald-row unitaries or block column unitaries). No symmetry reduction.
- Lemma (rigorous, simple): det(X H(Y) X^T) is holomorphic in G = [X;Y]; with G = G~ Lambda^{1/2}, |det| attains its
  max over the matrix ball at isometries (Shilov boundary; max-modulus). There T = Lambda - Y^H Y is singular, X is
  fixed by Y up to U(4) (which leaves |det| invariant), and the relaxation is 4p^2 <= det_+(T) |n^T adj(H) n|,
  n spanning ker T. Still 23 real parameters after phase gauge.
- Identity (sympy): two-ancilla det H2(Y) = -4 Q, Q = sum_{i != l} a_i^2 b_l^2 prod_{m != i,l} a_m b_m
  = P[(sum r_i)(sum 1/r_i) - 4], r_i = a_i/b_i, P = prod a_m b_m (a,b herald rows). With Yt = Y Lambda^{-1/2}:
  two-ancilla relaxation <=> (1-s1^2)(1-s2^2)|Q(Yt)| <= 3^-7; only |a_m b_m|, |a_m/b_m|, arg(a_m/b_m) matter
  (11 real parameters). Three-ancilla compression has no comparable factorization found.
- Herald-row-3 expansion: H = sum_c y_{3c} E_c(Y12) (E_c = two-ancilla H of Y12 without column c); on the boundary
  4p^2 <= det(T') |w^T adj(H(r)) w|, T' = Lambda - Y12^H Y12, w = T'^{-1} r^H, r T'^{-1} r^H = 1.
- Two-body relaxation (`code/twobody_relax.py`): p <= per(Yt Yt^H)/<B|(Phi Phi^H)^{-1}|B> (Phi = 2-photon data vectors
  x_c v x_d, budget sum_S |per Yt_S|^2 <= per(Yt Yt^H) <= 1): numerical max 2/9 (attained near rank-1 Yt, per = 6/27).
- Assessment: no proof of the determinant inequality (sharp 4/(27 sqrt3)) in sight; brute-force SOS infeasible
  (degree >= 20 in >= 16 real variables). Reported to user.

## 2026-12-13 (cont.) — user directive: clean partial result (two-body / permanent-budget route), time box ~6 h
- Chain derived and checked (proof.md): "++" input => alpha B = Gamma_2(X) u; R = XX^H, W = R^{-1/2}X, AM-GM with
  det S = 4 => p <= ||u||^2 sqrt(det R); Weyl => det R <= (1-s2^2)(1-s3^2); permanent Cauchy-Binet => ||u||^2 <= per(YY^H).
- Lemma per(P) sqrt((1-l2)(1-l3)) <= 2/9: write per(P) = sum_alpha w_alpha lambda^alpha (Fock weights of |111> in the
  eigenbasis). Constraints: mean occupation 1 per mode, w_{3e_m} <= 2/9, second factorial moment <= 4/3.
  LP over these constraints: max 2/9 (`code/perm_lp.py`). Without the second-moment constraints: sqrt2/6 = 0.2357, so
  they are needed.
- Exact: 78 vertices of the moment polytope (`code/lp_vertices.py`, sympy/fractions, 20 s), Bernstein certificate
  4/81 - S_w^2 (1-a)(1-b) >= 0 on [0,1]^2 for every vertex (`code/bernstein_cert.py`, exact, 116 boxes): ALL CERTIFIED.
  Cross-checks (`code/check_cert.py`): vertex max equals LP max to 1.5e-13 at 300 random points. Negative control
  (constant 3.9/81) fails at the 16 tight vertices (w_300 = 2/9). Reproduced in a clean directory with python3 -I.
- Floating-point validation of every step (`code/validate_chain.py`): 2000 random contractions, all violations <= 1e-8
  relative (AM-GM checked separately in relative terms, 0 violations in 20000). 200 exact gate solutions: p/bound <= 0.5.
- Knill quant-ph/0307015 opened (fetch agent): abstract states NS <= 1/2, CS <= 3/4, LOP without feedback, any number
  of helpers. That is the published 3/4.
- Secondary (rank-H = 2 stratum): not attempted beyond stating the obstruction (non-square data block; see proof.md).
- Exact-budget variant (numerical max ~0.166) and determinant variant (4/(27 sqrt3)) left open.
- Activity re-check: only #433 for Problem 93 (posted 2026-12-10, after the 2026-11-27 freeze; not used in the proof).
- No jobs of mine running.
- Pre-publication activity check (user approved publishing): new issue #787 (bochencs, open) claims < 1156/15625 for
  monomial D only (restricted class). Added to prior_work/README/issue as complementary; not used.
