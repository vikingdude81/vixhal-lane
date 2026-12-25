# AMEND-1 — vixhal battery methodology (frozen 2026-12-25)

This amendment modifies the FROZEN PREREG (docs/PREREG_vixhal_battery_2026-12-24.md, which
is preserved unmodified). It is issued BEFORE any B-A1 primary results are inspected, per
the fresh-context review (docs/reviews/dot-review-prereg-2026-12-25.md; full text at
https://chatgpt.com/c/6b2e1e85-33d4-83e8-9700-ca5c9f2d9f68). Reviewer verdicts adopted:
B-A1 NO-GO-as-frozen → restructured below; B-A2 original prediction FALSIFIED and preserved
as falsified; B-A3/B-A4 GO-WITH-AMENDMENT.

Language rule: the phrases "front-run value", "gift-issue", "fleet muscle", "headline",
"priority marker", "closing the two flanks" are retired from all public-facing methodology
text. A timestamped registration records when a question/method was recorded, never when a
result was "obtained". Competitive timing is not part of any decision rule.

## Global gate (supersedes the B-A3-scoped gate)
NO writes to any upstream (issues, comments, PRs, edits, DMs) without explicit user
greenlight, at every stage, including follow-ups to already-authorized threads. (Issue #1
on null-clock-obstruction was posted under an explicit 2026-12-25 greenlight; nothing
further is authorized by it.)

## Execution manifest (replaces "RNG namespace discipline")
Every arm ships a manifest: source file hashes, upstream commit IDs reviewed, cutoff grid,
reference vacuum definition, subtraction prescription definition, arithmetic precision
(dtype/long-double behavior), environment (compiler, flags, arch, math lib), and recorded
deviations from this document. Deterministic arms still declare their degrees of freedom.

## B-A1 (restructured; confirmatory once frozen here)

Question (kept, de-conflated): does a renormalized partial-focusing observable satisfy a
UNIFORM (in cutoff N) lower bound as a quadratic form? This is the question raised in the
discussion after PROP 3 (area-bound context) — NOT Baraiya's Theorem 2 (smoothness /
divergent correction) and NOT Theorem 1 (divergent clock form / trivial domain). Three
targets stay separately labeled.

Primary implementation: the GLOBAL sine-Galerkin truncation (his spectrum.py family) — one
finite-dimensional symplectic representation carrying Q_{1,N}, Q_{v,N}, the full-cone
vacuum, and the subtraction. The per-cell partition construction is retained ONLY as a
separate unsubtracted lower-bound benchmark; per-cell ground energies are never transferred
into a Galerkin subtraction (non-commuting pairs; Lemma 1 additivity is a bound, not an
attainable joint ground energy; independent per-cell subtraction can manufacture a zero
floor by construction).

Definitions (single canonical-pair convention fixed at manifest time, N = canonical pair count):
  E_N(v)   = inf spec Q_{v,N}                      (unsubtracted spectral floor)
  S_N(v)   = <Ω_{1,N}| Q_{v,N} |Ω_{1,N}>           (reference-vacuum subtraction value)
  D_N(v)   = S_N(v) − E_N(v) >= 0                  (Wick spectral deficit)
  uniform-lower-bound question = sup_N D_N(v) < ∞.
Candidate-prescription caveat: the C.2 counterterm is NOT established to equal this
normal-ordering for the partial focusing observable; three prescriptions (Weyl-ordered sum
of squares / per-partial ground-energy subtraction / full-cone-vacuum normal ordering) may
differ. The executed arm is labeled a CANDIDATE renormalization prescription with paper
correspondence unresolved. Subtracting E_N(v) itself is tautological (floor → 0) and is
never used as a prescription.

Grid: v ∈ {0.3, 0.55, 0.8} (interior) + v = 1 as EXACT-CANCELLATION CONTROL
(S_N(1) = E_N(1), D_N(1) = 0 identically; any nonzero D_N(1) beyond tolerance =
implementation failure, and log-scale diagnostics are undefined at v=1).
N doubling grid from 8 to 2048 (extends the endpoint; still <2.5 decades — hence no
decade-based fit).

Registered outcomes per interior v (numerical, not asymptotic):
  BOUNDED-COMPATIBLE      — D_N(v) stabilizes within preregistered tolerance across the
                            final three doubling steps, with conditioning residuals clean.
  DIVERGENCE-COMPATIBLE   — D_N(v) grows monotonically over the final three doubling steps
                            with successive-ratio diagnostics reported.
  INCONCLUSIVE            — everything else, including conditioning failure: symplectic
                            residuals, Gram conditioning, or |D_N| below the cancellation
                            noise floor (D_N is a difference of large positives; a small
                            negative raw eigenvalue is a numerical category, not a finding).
No finite grid ever licenses "BOUNDED"/"UNBOUNDED"; those words are reserved for analytic
work. Conclusions are stated per sampled v only — never "uniform in v".

Withdrawn interpretation: "|λ_min| superlinear ⟹ obstruction survives renormalization" —
a divergent negative spectral floor defeats the uniform lower bound but does NOT establish
the renormalized clock stays infinite on every nonzero vector. P2-as-registered is void.

Two-step discipline (registered; only step 1 is computational here):
  Step 1: semiboundedness of :Q_{v,N}: (the D_N question above).
  Step 2: clock-domain finiteness — needs a common nonzero state with cutoff-coherent
    embedding controlling ∫⟨ψ_N| e^{:Q_{v,N}:} |ψ_N⟩ dv (Chandrasekaran (5.5) is the
    strong target). Negative-tail control ≠ exponential finiteness; finite first moment ≠
    finite exponential moment; a.e. finiteness ≠ integrability. Step 2 is declared OUT OF
    SCOPE for numerics; any B-A1 result is labeled accordingly.

Subtraction-survival caveat: Ξ̄_N ≥ Q_N does NOT descend to renormalized operators
(the subtraction-difference term can itself diverge). Any inference about the full
focusing operator from the projected sector requires accounting that term — otherwise
stays model-restricted.

## B-A2 (status amendments; original text preserved upstream)
- Registered prediction alpha/Khat(y)^2: FALSIFIED (kept on record).
- Inverse-linear scalar identity E0(λ) = |λ| E0(1), λ = K^{-1}: ANALYTICALLY ESTABLISHED
  (exact homogeneity of |λb|/(4√detG)); numerics = exploratory corroboration. No
  confirmatory rerun required for the scalar identity; exploratory run is NOT
  retroactively promoted to confirmation.
- Fluctuating-corner extension: CONDITIONAL claim only. Strongest defensible wording
  (approved for the note / issue thread): "Under bracket rescaling by a positive scalar
  K^{-1}, the partition lower bound retains its quadratic cutoff divergence with an
  inverse-linear prefactor. An extension to fluctuating corner data follows conditionally
  if the corresponding operator-valued commutator and quadratic-form inequalities hold on
  an appropriate common domain." The unconditional "Theorem 1 extended to fluctuating
  corners" is retired (scalar sweep [A,B]=iλbI ≠ operator [A,B]=ib K̂^{-1}; δK∧α mixed
  term untouched by numerics).
- Jensen corollary qualifications adopted: kernel-at-zero / inverse definition; global
  charge vs local operator statement; fixed-state vs cutoff-sequence distinction
  (⟨K⟩_{ψ_N}=N² counterexample); uniform charge cap as the resolution.
- Optional arm B-A2R (only if an independent computational check is wanted for
  publication): independent covariance/uncertainty reconstruction of the canonical
  minimum; K ∈ {2,5,20,100} × v ∈ {0.3,0.55,0.8,1.0} × N ∈ {16,64,256}; primary quantity
  K·L_N(K,v)/L_N(1,v), expected exactly 1, tol 1e-6 relative in all cells; claim ceiling
  "scalar homogeneity verified independently"; does not close the operator gap.
- The pending issue-#1 thread with the claimant must use the conditional wording on any
  follow-up (already-posted body flagged for correction on next authorized contact).

## B-A3 (acceptance amended)
Drop blanket byte-identity. Classwise acceptance:
  integer residues / exact rationals / discrete invariants: exact equality;
  verification assertions: identical logical outcomes;
  float diagnostics: |x−y| ≤ atol + rtol·max(|x|,|y|), preregistered from algorithmic
    precision + conditioning (not fitted to the 12 known long-double diffs);
  timing lines excluded; platform metadata recorded.
Verdict label: CROSS-HOST REPRODUCTION — EXACT CORE MATCH (three comparison sources ≠
three independent implementations; GPU on the 4070Ti adds no evidentiary independence for
native CPU code — host+toolchain is the axis).

## B-A4 (label conditional on evidence)
Permitted conclusions by outcome: build OK + expected deps → "native-evaluation-assisted
formal result reproduced"; build OK + different deps → "dependency discrepancy requiring
review"; build failure → "reproduction unsuccessful"; not executed → "upstream-reported
trust dependencies only". Compare dependency identities/categories, not count-22. Pin Lean
toolchain + mathlib rev + source commit; flag any sorryAx. Public description: "Lean
formalization relying on native-evaluation axioms, with a trusted computing base extending
beyond kernel checking alone."

## Researcher-degrees-of-freedom register (severity-adopted)
Undisclosed hypothesis replacement = CRITICAL (B-A2 already executed this honestly —
disclosed pre-review). Post-inspection window/v/prescription changes = CRITICAL/HIGH.
Finite-size → asymptotic leaps = CRITICAL. Cancellation error → physical divergence =
HIGH. Reproduction ≠ theoretical validation = HIGH. Omitting INCONCLUSIVE = HIGH.

## Execution order (revised)
1. (done) preserve frozen registration + amendment + review archive.
2. B-A1 restructured implementation (Galerkin spectral-deficit harness) — freeze harness
   config in manifest BEFORE inspecting primary results.
3. Optional B-A2R if publication check wanted.
4. B-A3 re-run under classwise acceptance (the 2026-12-24 X99 run already satisfies the
   exact-core class; relabel to CROSS-HOST REPRODUCTION — EXACT CORE MATCH going forward).
5. B-A4 only on user opt-in.
If upstream publishes a Wick analysis first: continue only if the question remains
meaningful; log timestamps (registration, amendment, first execution, upstream version
reviewed, awareness time, any post-exposure methodology change); disclose any influence;
classify output as reproduction / extension / discrepancy accordingly.
