# HANDOFF — Problem 93 (three-ancilla CZ, 2/27)

## Status (2026-12-13)
- **Result: rigorous universal bound p <= 2/9** for the full Problem 93 model (written proof `proof.md`, exact
  certificates `code/lp_vertices.py` + `code/bernstein_cert.py`, outputs in `certs/`). Published prior bound: 3/4 (Knill 2003).
- Not in Lean (needs Fock-space operators, Weyl inequalities, 78 Bernstein certificates).
- README.md, prior_work.md (with the disclosure about the P72 proof and the earlier run, 0.1175 not relied on), and
  log.md are up to date. Draft issue: `drafts/issue_draft.md` (gitignored). **Nothing has been posted.**
- Numerics: 684 optimizer restarts, none above 2/27. All optima are Knill + a decoupled photon (rank H = 2).

## Next steps
1. Wait for the user's decision on publishing (repo da-qing-wa/physics-commons-problem93 + issue). Before posting:
   re-run the gh activity check; export the trace (`export_trace.py`) plus the extra redaction pass from memory
   (id-tagged reminders, username); grep for emails/tokens/home paths; keep PROMPT.md, downloads/, drafts/ out of git;
   pin the issue to the commit sha; fill in the trajectory link.
2. Possible sharpening: exact-budget lemma (sum_T |per Y_T|^2 instead of per(YY^H); numerical max ~0.166), or the
   determinant relaxation 4/(27 sqrt3) ~ 0.0855 via the Shilov-boundary reduction (log.md).
3. Sharp 2/27 on the rank-H = 2 stratum (Knill's two-mode CS with 3 helpers): blocked by the non-square data block;
   one input alone may not suffice (72/925 single-input relaxation in the general model).

## Continuation prompt
"Continue Problem 93 in ~/projects/toys/physics_commons_p93: read PROMPT.md (brief), HANDOFF.md, log.md, proof.md,
prior_work.md, then resume from 'Next steps'. Do not post anything without the user's explicit yes."
