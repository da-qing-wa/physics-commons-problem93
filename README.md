# Physics Commons Problem 93: universal bound p ≤ 2/9 for the three-ancilla heralded CZ

**Result (partial).** Every exact heralded controlled-sign gate in the Problem 93 model has success probability
|α|² ≤ 2/9 ≈ 0.222. The model is two dual-rail qubits, three single-photon ancillas, one static passive interferometer
with any vacuum modes, and one fixed three-click pattern. Equivalently: for every complex 7×7 contraction M and every α
satisfying the 40 permanent equations (`ThreePhotonCZ.ImplementsCZ M α`), |α|² ≤ 2/9. The conjectured optimum 2/27 is
not reached.

Full proof: [`proof.md`](proof.md). Not formalized in Lean. This is a written proof with exact rational certificates
for the one non-elementary inequality.

## What is new relative to accepted work

- Accepted issue #433 (Problem 93) proves 1/16 for independent arms, an approximate elimination of a nearly bypassed
  helper, and the necessary condition p ≤ 2σ₂(H)². None of these is a universal numerical bound below 1.
- Issue #787 (posted 2026-12-13, open, not yet reviewed) claims P < 1156/15625 < 2/27 for the restricted class where
  the click-by-helper block D is monomial. The bound here covers every interferometer, with a weaker constant.
- The best published rigorous bound covering this model is Knill's p ≤ 3/4 for the conditional sign shift
  (arXiv:quant-ph/0307015, PRA 68, 064303). The bound here is 27/8 times smaller, for three helpers and a fixed
  pattern.
- New ingredients:
  1. The superposed input |+⟩|+⟩ gives αB = Γ₂(X)u, with B = CZ|++⟩, X the data block and u the 2-photon herald vector.
  2. X is eliminated via R = XX†, an AM–GM step using det S = 4, and Weyl's inequalities. This gives
     p ≤ ‖u‖² √((1−s₂²)(1−s₃²)).
  3. A permanent Cauchy–Binet bound ‖u‖² ≤ per(YY†).
  4. A lemma per(P)√((1−λ₂)(1−λ₃)) ≤ 2/9 for 0 ⪯ P ⪯ I (3×3). It is proved by Fock-weight moment constraints, exact
     enumeration of the 78 vertices of the moment polytope, and exact Bernstein certificates.

## Reproduction (from the repository root)

```
python3 -I code/lp_vertices.py > certs/lp_vertices.jsonl        # ~20 s; exact vertex enumeration (sympy, fractions)
python3 -I code/bernstein_cert.py certs/lp_vertices.jsonl       # <1 s; exact; last line: ALL VERTICES CERTIFIED total boxes 116
python3 -I code/check_cert.py                                   # LP cross-check (scipy) and negative control
python3 -I code/validate_chain.py                               # floating-point checks of every step; uses runs/opt_s*.jsonl
```
Expected output of the second command: `certs/bernstein_cert_output.txt`. Tested with Python 3.10.12, sympy 1.13.1,
numpy 2.2.6, scipy 1.15.3.

Problem 93 has no checking program for a written universal bound: `check.py` accepts only `circuit.json` or a Lean
`Solution.lean`.

## Files

- `proof.md`: theorem, proof, remarks, the unsolved secondary question (rank-H = 2 stratum), sources.
- `prior_work.md`: accepted issue #433, Problem 72, the earlier frontier run, literature, disclosure.
- `log.md`: work log, including the numerics (684 optimizer restarts, none above 2/27) and the other relaxations tried.
- `code/`: certificates (`lp_vertices.py`, `bernstein_cert.py`), checks (`check_cert.py`, `validate_chain.py`), and
  exploration scripts (optimizer, relaxations).
- `certs/`: vertex list and certificate output. `runs/`: optimizer results used by `validate_chain.py`.

## Sources

- E. Knill, arXiv:quant-ph/0110144, PRA 66, 052306 (2002): the 2/27 gate; optimality open.
- E. Knill, arXiv:quant-ph/0307015, PRA 68, 064303 (2003): p ≤ 3/4.
- D. B. Uskov et al., arXiv:0808.1926, PRA 79, 042326 (2009): numerics with 3–4 ancillas.
- J. Eisert, arXiv:quant-ph/0409156, PRL 95, 040502 (2005): single-mode NS bound 1/4 (background).
- Physics Commons issues #433 and #787: https://github.com/OpenRSI-Foundation/physics-commons/issues/433, https://github.com/OpenRSI-Foundation/physics-commons/issues/787 (context; not used in the proof)
- OpenPhysics-Bench datasets `frontier-knill-two-ancilla-cz` and `frontier-lo-cz-3photons` (gated, studied, cited, not
  redistributed; see the disclosure in `prior_work.md`).
