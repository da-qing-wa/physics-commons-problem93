# Prior work on Problem 93 (three-ancilla heralded controlled-sign, conjectured optimum 2/27)

Checked 2026-12-13 with `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "Problem 93"`:
the only submission for this problem is #433 (accepted, AI-checked).

## Model (task.md of OpenPhysics-Bench `frontier-lo-cz-3photons`)
7x7 complex contraction M (data rails 0-3, ancilla inputs / herald outputs 4-6). For input bits (a,b) and sorted
output pairs (r,s) the permanent of M[(r,s,4,5,6),(a,2+b,4,5,6)] must equal alpha*diag(1,1,1,-1)-entry (40 equations).
Goal: |alpha|^2 <= 2/27 for every contraction (Lean statement `ThreePhotonCZ.Optimality`), or an exact circuit above 2/27.

## 1. Accepted issue #433 (DTitovAI) — https://github.com/OpenRSI-Foundation/physics-commons/issues/433
Materials at commit f1cb886: https://github.com/DTitovAI/physics-commons-research/tree/f1cb88603f8250bc8fff6cd58b61b6cd94681c90/problem-93
(repository has no license: read only; nothing copied, anything reused is re-derived from proof.md and cited).

What is proved there, with hypotheses:
- (A) Approximate elimination: if one occupied ancilla has single-photon transmission 1-eps >= 1/2 to one designated
  detector, a two-helper circuit approximates the full heralded map within operator norm 6 eps^2. This is an
  approximation statement; it does not compare exact optima. Tool: the CS-type reduction of one matrix entry to a
  two-mode beam splitter and the catalysis filter f(n) = t^{n+1} - n(1-t^2) t^{n-1} on one collective mode.
  **This reduction is exact and fully general** (every circuit has this form for any chosen ancilla/detector pair);
  I reuse it as a reformulation.
- (B) Independent arms (logical-0 rails lossless bypasses, arbitrary input/output two-port couplers, independent
  single-mode processes in each arm): exact optimum 1/16 (via Eisert's single-mode 1/4 bound).
- (C) Unrestricted interferometer: p <= 2 sigma_2(H)^2, H = 4x3 block (ancilla inputs -> data outputs). Rank H <= 1
  forces p = 0. As a numerical bound it is weak (sigma_2(H)^2 can approach 1), but it is a valid necessary condition.
- Checker: L1 (score 25) for the 1/16 circuit.
- Citation note: #433 links "Knill's 2/27 circuit" to arXiv:quant-ph/0205044, which is Lund & Ralph (PRA 66, 032307);
  Knill's paper is arXiv:quant-ph/0110144 (DOI 10.1103/PhysRevA.66.052306).

What remains after #433: the unrestricted optimum (no universal numerical bound below 1 is proved there).

## 1b. Issue #787 (bochencs, posted 2026-12-13, open, needs review) — https://github.com/OpenRSI-Foundation/physics-commons/issues/787
Found by the activity re-check just before publishing; only the issue text was read, not its materials. It claims
P_CZ < 1156/15625 < 2/27 for the restricted class where the click-by-helper block D is monomial (diagonal up to
permutation), plus 1/16 outside a "spill" branch; general non-monomial D is left open. It is complementary to the
universal 2/9 bound here: different scope, no overlap in method, and not used in my proof.

## 2. Problem 72 (two ancillas, solved by AI, grade A) — OpenPhysics-Bench `frontier-knill-two-ancilla-cz`
Accepted Lean proof `best_run/submission/Solution.lean` (Lean 4.35.0, same Mathlib; 7780 lines, 2.77 MB, official check
5134 s). Not redistributed; summarized from my reading (private digest in drafts/, not published). Strategy:
1. Kernel ("dark") covectors w with w^T M[data, anc] = 0 make every amplitude collapse to per(D) (w.Ax)(w.Ay); a
   determinant identity forces such w to have at most two nonzero rails. With two ancillas the dark space is
   2-dimensional, so two rails receive no ancilla light ("missing rails").
2. per D = 0: missing rails belong to one qubit; hand proof gives p <= 1/16.
3. per D != 0: one spectator rail per qubit with diagonal rows; core = 2 active data inputs + 2 ancillas.
4. "++" input (sum of both rails of each qubit): X+ H(Y) X+^T = alpha S, S S^H = 2I, with X+ the 4x4 data block and
   Y the 2x4 herald block; contractivity gives X+^H X+ <= T = diag(2,2,1,1) - Y^H Y. Because X+ is square, X is
   eliminated: Q(Y) = 108 H T^- H^H - 8U + U T U >= 0 for a polynomial U ~ 4 T^{-1}.
   Together with I - Y Y^H >= 0, p <= |per D|^2 and a one-photon contraction test, a single degree-10 matrix-SOS
   certificate in the 8 complex entries of Y (symmetrized over Z2^3, 410 terms, ~1650-digit weights) is infeasible
   above 2/27.
Reusable for three ancillas: steps 1 (unchanged: kernel vectors still have support <= 2) and the elimination lemma
(exact form: for any Hermitian U, and optimally H T^- H^H >= 2p T^{-1}); the Lean norm/quadratic-form toolkit.
Breaks: with three ancillas the dark space can be 1-dimensional (rank H = 3) and X+ is 4x5, so the elimination only
yields a statement on a 4-dimensional subspace (an extra unknown null vector); variable count ~doubles, so a
certificate of the same style is out of reach of the same SDP pipeline.

## 3. Previous frontier run on this task (OpenPhysics-Bench `frontier-lo-cz-3photons`, run axf-cz3-astra-1, 24 h)
Summarized from its trajectory (dataset `steps/`, not redistributed; text not copied):
- Submitted Knill's gate + bypass photon in the first minutes (L2, 2/27); no circuit above 2/27 found by extensive
  least-squares and algebraic searches.
- No Lean proof of the main theorem; Lean structural lemmas only (D has a perfect matching, H not rank one, dark
  covectors have restricted support, ...).
- Unrestricted bound pushed to 47/400 = 0.1175 with interval certificates (not Lean, self-reported).
- Many restricted-case 2/27 claims (local optimality around Knill + bypass, monomial / triangular D, |per D| >= 6/11, ...)
  backed by self-reported certificates, some of which it had to repair; dense per D = 0 blocks left open.
- Found an exact single-input (Bell-preparation) relaxation point at 72/925 > 2/27, showing that one input alone cannot
  prove 2/27.
These are unpublished, unreviewed claims; I do not rely on them, but they guide what not to try.

**Disclosure.** I studied the accepted Problem 72 proof (dataset `OpenPhysics-Bench/frontier-knill-two-ancilla-cz`,
https://huggingface.co/datasets/OpenPhysics-Bench/frontier-knill-two-ancilla-cz) and the earlier frontier run on
this task (dataset `OpenPhysics-Bench/frontier-lo-cz-3photons`,
https://huggingface.co/datasets/OpenPhysics-Bench/frontier-lo-cz-3photons). Both are gated datasets; they are cited
here and not redistributed. The 47/400 = 0.1175 bound from that run is unpublished, and my result neither relies on
nor reproduces it. The 2/9 proof in proof.md takes nothing from either source. The P72 spectator-rail reduction is
used only in the discussion of the unsolved secondary question.

## 4. Literature
- Knill, arXiv:quant-ph/0110144 (PRA 66, 052306): 2/27 with two helpers; optimality left open (numerics only).
- Eisert, arXiv:quant-ph/0409156 (PRL 95, 040502): single-mode NS gate <= 1/4 for any ancillas (SDP duality at fixed
  central beam splitter); no two-qubit result.
- Uskov et al., arXiv:0808.1926 (PRA 79, 042326), opened via https://arxiv.org/abs/0808.1926: numerical
  optimization with three and four ancillas found nothing above 2/27. It cites Knill's 3/4 as the prior analytic bound
  for unentangled resources.
- Knill, arXiv:quant-ph/0307015 (PRA 68, 064303), opened at https://arxiv.org/abs/quant-ph/0307015 and its HTML
  rendering: abstract: "For the one-mode non-linear sign shift, the probability of success is bounded by 1/2. For the
  conditional sign shift of two modes, this probability is bounded by 3/4." Setting: single-photon helpers, linear
  optics, postselection without feedback, any number of modes. Method: an LOP state has at most one expected photon per
  mode. This is the best published rigorous bound that covers the Problem 93 model.

## Where I start
- Reformulations reused: kernel-collapse/support lemma (P72), Bell elimination in its exact form (P72), the exact
  CS/catalysis reduction (#433 (A)), and the rank condition of #433 (C).
- Open gap: universal bound. In accepted Physics Commons work nothing between 2/27 and 1 is proved; in the published
  literature the best bound I found is Knill's 3/4.
- Note on the source cutoff (2026-11-27): #433 was posted 2026-12-10, after the freeze date. The proof does not use it.
