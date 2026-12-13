# A universal bound p ≤ 2/9 for the three-ancilla heralded controlled-sign gate

Problem 93 (Physics Commons / OpenPhysics-Bench `frontier-lo-cz-3photons`). Partial result.

## Statement

**Theorem.** Let M be any complex 7×7 matrix with I − M†M ⪰ 0 and α ∈ ℂ such that the 40 permanent equations of
Problem 93 hold (`ThreePhotonCZ.ImplementsCZ M α`). Then

  |α|² ≤ 2/9.

So every exact three-ancilla controlled-sign gate in the Problem 93 model (two dual-rail qubits, three single-photon
ancillas, one static passive interferometer with any number of vacuum modes, one fixed three-click pattern) succeeds
with probability at most 2/9 ≈ 0.222. The conjectured optimum is 2/27 ≈ 0.074; the bound is not sharp.

For comparison: Knill (arXiv:quant-ph/0307015, PRA 68, 064303) proved p ≤ 3/4 for the conditional sign shift with any
number of single-photon helpers and postselection without feed-forward. That bound applies to this model, and the bound here
improves it by a factor 27/8 for three helpers and a fixed pattern. Accepted issue #433 gives p ≤ 2σ₂(H)² (H the 4×3
ancilla-to-data block), which is not a numerical bound by itself. As far as I know, no universal numerical bound below 3/4
was previously proved for this model.

The proof uses only one superposed logical input, contractivity, and a lemma on 3×3 permanents. The lemma is reduced to
78 explicit two-variable polynomial inequalities, which are certified in exact rational arithmetic.

## Notation and Fock-space facts

- Modes: data rails 0,1 (qubit A), 2,3 (qubit B); ancilla inputs / herald outputs 4,5,6. M[row, col] = M[output, input].
- For an m×n matrix A, Γ_k(A) denotes the induced map on k-boson Fock spaces, Γ_k(A)(a_j†) = Σ_i A_ij a_i†, from the
  k-boson space of ℂⁿ to that of ℂᵐ, with orthonormal occupation bases |ν⟩. Standard facts used:
  (F1) Γ_k(AB) = Γ_k(A)Γ_k(B), Γ_k(A†) = Γ_k(A)†, and ‖Γ_k(A)‖ ≤ ‖A‖ᵏ. Γ_k(A) is the restriction of A^{⊗k} to
  symmetric tensors.
  (F2) For |T| = k, ⟨1_T|Γ_k(A)|1_{[k]}⟩ = per(A[T, [k]]), where |1_T⟩ has one boson in each mode of T. In particular
  per(A) = ⟨1…1|Γ_k(A)|1…1⟩ for square A. Expand ⟨0|∏_{t∈T}a_t ∏_{j≤k}(Σ_i A_ij a_i†)|0⟩.
  (F3) For a complex symmetric m×m matrix β, put |β⟩ = ½ Σ_{r,s} β_rs a_r†a_s†|0⟩. Then ‖|β⟩‖² = ½ tr(β β̄) and
  Γ₂(A)|β⟩ = |Aβ Aᵀ⟩.
- K = [[1,1],[1,−1]], S = [[0,K],[Kᵀ,0]] (4×4, real symmetric), det S = 4.
  B := |S/2⟩ = ½ Σ_{a,b∈{0,1}} s_ab |1_a 1_{2+b}⟩ with s_ab = (−1)^{ab}. ‖B‖ = 1. This is CZ|+⟩|+⟩ in the data
  Fock space.

## Step 1. One superposed input gives αB = Γ₂(X)u

Let E be the 7×5 isometry with columns ê₁ = (e₀+e₁)/√2, ê₂ = (e₂+e₃)/√2, e₄, e₅, e₆, and let G = ME. Then
‖G‖ ≤ ‖M‖ ≤ 1, so G†G ⪯ I. Split G = [X; Y], where X (4×5) holds the data rows, Y (3×5) holds the herald rows,
x_c is the c-th column of X and h = (4,5,6).

The permanent is multilinear in columns. Summing the 40 equations over (a,b) with weights 1 gives, for every r ≤ s,

  Σ_{a,b} per M[(r,s,h),(a,2+b,4,5,6)] = per M[(r,s,h),·]·[e₀+e₁, e₂+e₃, e₄, e₅, e₆] = 2 per G[(r,s,h), :],

while the right-hand sides add up to α σ_rs, where σ_rs = s_ab if (r,s) = (a,2+b) and 0 otherwise. Hence
per G[(r,s,h),:] = α σ_rs / 2.

Laplace expansion of a 5×5 permanent along its first two rows gives

  per G[(r,s,h),:] = Σ_{c<d} (x_rc x_sd + x_rd x_sc) u_cd,  u_cd := per Y[:, {1..5}∖{c,d}].

Let u := Σ_{c<d} u_cd |1_c 1_d⟩ (a 2-boson vector on the 5 input modes) and Ψ := Γ₂(X)u. By the definition of Γ₂,
Γ₂(X)|1_c1_d⟩ = (x_c·a†)(x_d·a†)|0⟩. Its |1_r1_s⟩ component (r<s) is x_rc x_sd + x_rd x_sc, and its |2_r⟩ component
is √2 x_rc x_rd. Therefore ⟨1_r1_s|Ψ⟩ = per G[(r,s,h),:] and ⟨2_r|Ψ⟩ = per G[(r,r,h),:]/√2. Comparing with B:

  (1) αB = Γ₂(X) u.

(Physically, Ψ is the heralded output for the normalized input |+⟩|+⟩, and (1) says that output is α·CZ|++⟩.)

## Step 2. Eliminating X: |α|² ≤ ‖u‖² √det R, with R = XX†

**R singular.** Some unit v satisfies v†X = 0, so every vector Γ₂(X)u = |β⟩ has a coefficient matrix β with β v̄ = 0.
But αB = |αS/2⟩ and S is invertible, so α = 0.

**R invertible.** W := R^{−1/2}X satisfies WW† = I, so ‖W‖ = 1. By (F1), (1) gives Γ₂(R^{−1/2})·αB = Γ₂(W)u, hence

  |α|² ‖Γ₂(R^{−1/2})B‖² ≤ ‖Γ₂(W)‖²‖u‖² ≤ ‖u‖².

By (F3), ‖Γ₂(R^{−1/2})B‖² = ½·‖R^{−1/2}(S/2)(R^{−1/2})ᵀ‖_F² = ⅛ tr(S R̄⁻¹ S R⁻¹). (R is Hermitian, so (R^{−1/2})ᵀ = R̄^{−1/2}.)
Both N := R⁻¹ and S R̄⁻¹ S are positive definite. By AM–GM on the eigenvalues of N^{1/2}(SR̄⁻¹S)N^{1/2},

  tr(S R̄⁻¹ S R⁻¹) ≥ 4 (det S)^{1/2} (det R)^{−1/2} = 8 (det R)^{−1/2}.

So ‖Γ₂(R^{−1/2})B‖² ≥ (det R)^{−1/2}, and

  (2) |α|² ≤ ‖u‖² √det R.

## Step 3. det R ≤ (1−s₂²)(1−s₃²)

Let s₁ ≥ s₂ ≥ s₃ be the singular values of Y. From G†G = X†X + Y†Y ⪯ I we get X†X ⪯ I − Y†Y. The eigenvalues of
I − Y†Y, in decreasing order, are 1, 1, 1−s₃², 1−s₂², 1−s₁². R = XX† has the same nonzero eigenvalues as X†X, which has
rank ≤ 4. By Weyl's monotonicity λ_k(X†X) ≤ λ_k(I − Y†Y), so

  (3) det R = ∏_{k≤4} λ_k(X†X) ≤ (1−s₃²)(1−s₂²).

## Step 4. ‖u‖² ≤ per(YY†)

The pairs c<d correspond bijectively to 3-subsets T = {1..5}∖{c,d}, so ‖u‖² = Σ_{|T|=3} |per Y[:,T]|².
By (F1)–(F2),

  per(YY†) = ⟨111|Γ₃(Y)Γ₃(Y†)|111⟩ = ‖Γ₃(Y†)|111⟩‖² ≥ Σ_{|T|=3} |⟨1_T|Γ₃(Y†)|111⟩|² = Σ_T |per Y[:,T]|².

(This is the nonnegative-term Cauchy–Binet expansion of per(YY†) over multisets, restricted to sets.) Hence

  (4) ‖u‖² ≤ per(P),  P := YY† (3×3, 0 ⪯ P ⪯ I, eigenvalues λ_m = s_m²).

Combining (2)–(4):

  (5) |α|² ≤ per(P) · √((1−λ₂)(1−λ₃)).

## Step 5. Lemma: per(P)·√((1−λ₂)(1−λ₃)) ≤ 2/9 for every 3×3 matrix 0 ⪯ P ⪯ I

Let P = Σ_m λ_m u_m u_m† with orthonormal u_m and 1 ≥ λ₁ ≥ λ₂ ≥ λ₃ ≥ 0. Let |α;U⟩ (α ∈ ℕ³, |α| = 3) be the
3-boson occupation basis for the modes u₁,u₂,u₃. Then Γ₃(P)|α;U⟩ = λ^α|α;U⟩, and by (F2)

  per(P) = ⟨111|Γ₃(P)|111⟩ = Σ_α w_α λ^α,  w_α := |⟨α;U|111⟩|²,

where |111⟩ has one boson in each coordinate mode. Since λ₁ ≤ 1, per(P) ≤ Σ_α w_α a^{α₂} b^{α₃} with a = λ₂, b = λ₃.

The weights satisfy, for each m ∈ {1,2,3} (write ν_m for the number operator of mode u_m):
- (W0) w_α ≥ 0 and Σ_α w_α = 1 (|111⟩ is a unit vector);
- (W1) Σ_α α_m w_α = ⟨111|ν_m|111⟩ = Σ_i |u_mi|² = 1;
- (W2) w_{3e_m} = |⟨3;u_m|111⟩|² = 6|u_m1 u_m2 u_m3|² ≤ 6·(1/3)³ = 2/9 (AM–GM);
- (W3) Σ_α α_m(α_m−1) w_α = ‖a_{u_m}² |111⟩‖² = 4 Σ_{i<j} |u_mi|²|u_mj|² ≤ 4/3, where
  a_{u}² |111⟩ = 2Σ_{i<j} ū_i ū_j |1_k⟩ ({i,j,k} = {1,2,3}) and Σ_{i<j} x_i x_j ≤ (Σ x_i)²/3.

Let Π ⊂ ℝ¹⁰ be the polytope cut out by (W0)–(W3). It is bounded. Then

  per(P) √((1−a)(1−b)) ≤ max_{w∈Π} √((1−a)(1−b)) Σ_α w_α a^{α₂} b^{α₃},

and the maximum of a linear function over Π is attained at a vertex. The vertices of Π were enumerated exactly
(`code/lp_vertices.py`: every basic feasible solution, from all choices of 7 active inequalities among 16, solved in exact
rational arithmetic). There are 78 vertices (`certs/lp_vertices.jsonl`). For each vertex w the claim is

  g_w(a,b) := 4/81 − (Σ_α w_α a^{α₂} b^{α₃})² (1−a)(1−b) ≥ 0  on [0,1]².

This is certified in `code/bernstein_cert.py` by tensor Bernstein expansion with exact fractions and adaptive bisection:
on each box all Bernstein coefficients of g_w are ≥ 0. All 78 vertices pass, using 116 boxes in total
(`certs/bernstein_cert_output.txt`). The certificate covers the whole square [0,1]² for every vertex, so no symmetry
or ordering of a, b is needed. Equality g_w(0,0) = 0 occurs exactly at the 16 vertices with w_{300} = 2/9. For these
vertices (W3) for m = 1 forces w_{210} = w_{201} = 0, so g_w grows linearly away from the origin, and the certificate
handles them directly. This proves the lemma; the constant 2/9 is attained only in the limit λ₂ = λ₃ = 0, with u₁ uniform.

## Conclusion

By (5) and the lemma, |α|² ≤ 2/9. ∎

## Secondary question: the rank-H = 2 stratum (not solved)

H denotes the 4×3 block of M from ancilla inputs to data outputs. If rank H = 2, the dark space {w : wᵀH = 0} is
2-dimensional. The support lemma for dark covectors from the Problem 72 proof (support ≤ 2) still applies, so as in
Problem 72 there are two spectator rails. In the branch per D ≠ 0 (D the 4×4 data block) the problem becomes
Knill's two-mode conditional sign shift with k = 3 helpers: a 5×5 contraction acting on 2 active data modes and
3 helpers. Knill (quant-ph/0110144, Sec. IV) states its optimum as open. What blocks the Problem 72 route is that the
"++" elimination needs a square data block. With 3 helpers the data block is 4×5, exactly as in the general case.
Step 2 above eliminates it only through the determinant, and that is lossy. In the general model the full
single-input ("++") relaxation already has numerical maximum 72/925 > 2/27. I did not check whether its restriction to
this stratum stays above 2/27. If it does, the sharp constant needs more than one input, and the certificate grows well
beyond the degree-10 SOS of Problem 72.
Numerically, all optima found lie on this stratum and equal 2/27 (Knill's gate plus a decoupled photon). Points with a
coupled third photon reached only p ≈ 0.027–0.034 (`log.md`). I did not obtain a proof.

## Sources and cutoff

Only pre-freeze sources (freeze 2026-11-27) are cited as background: Knill quant-ph/0110144 (2001/2002) and
quant-ph/0307015 (2003). The proof above does not use any external result beyond standard linear algebra (Weyl
inequalities, AM–GM, the Fock-space representation of permanents). It does not use #433 (posted 2026-12-10), the
Problem 72 proof, or the earlier frontier run, except that the spectator-rail reduction in the secondary section comes
from Problem 72.

## Remarks

1. **What is used.** Only the image of the single superposed input |+⟩|+⟩ (all 40 equations enter through their sum)
   and ‖M‖ ≤ 1. Of the target, only det S = 4 (rank 4) is used. Numerically the chain (1)–(5) is tight for the relaxation
   "permanent budget + Bell output": its maximum is 2/9 (`code/twobody_relax.py`). Actual gates are far below it: for
   200 exact gate solutions found numerically, p/(right side of (5)) ≤ 0.5 (`code/validate_chain.py`).
2. **Possible sharpening.** Replacing per(YY†) by the exact budget Σ_T |per Y[:,T]|² lowers the numerical maximum of
   the right side of (2)+(3) to ≈ 0.166 (`code/budget_test.py`), with an interior maximizer; not proved here. The
   determinant relaxation of the same input has numerical maximum 4/(27√3) ≈ 0.0855, and the full single-input (Bell
   preparation) relaxation has 72/925 ≈ 0.0778 (`code/compound_bound.py`, `code/bell_polish.py`). Since 72/925 > 2/27,
   no argument based on this input alone can prove 2/27.
3. **Checks.** Every step was also tested in floating point on 2000 random contractions (`code/validate_chain.py`:
   AM–GM step, Weyl step, permanent Cauchy–Binet, the Fock-weight constraints (W0)–(W3) and the identity
   per(P) = Σ w_α λ^α). The vertex maxima agree with independent LP solves to 1.5e−13 at 300 random points
   (`code/check_cert.py`). A negative control with the false constant 3.9/81 fails exactly at the 16 tight vertices.
4. **Lean.** Not formalized. The argument needs Fock-space operators, eigenvalue (Weyl) inequalities, a vertex enumeration
   and 78 Bernstein certificates, which is not short in Lean 4 / Mathlib.

## Reproduction

```
cd code/..        # repository root
python3 code/lp_vertices.py > certs/lp_vertices.jsonl          # ~20 s, exact (sympy + fractions)
python3 code/bernstein_cert.py certs/lp_vertices.jsonl         # <1 s, exact; prints ALL VERTICES CERTIFIED
python3 code/check_cert.py                                     # LP cross-check, negative control
python3 code/validate_chain.py                                 # floating-point checks of steps 1-5 (uses runs/)
```
Python 3.10, sympy 1.13, numpy 2.2, scipy 1.15 (LP cross-check only).
