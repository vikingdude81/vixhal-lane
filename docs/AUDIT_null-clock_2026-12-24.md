# AUDIT — null-clock-obstruction (Baraiya vs Chandrasekaran arXiv:2611.34924)

Date: 2026-12-24. Auditor: hermes (hub). Artifacts: `data/null-clock-obstruction` (GitHub main,
shallow), `data/nullclock-v1.0.zip` (Zenodo 24577549, **md5 9a9f1805819ecaaa41c33f114b719305 —
exact match to record**), `data/chandrasekaran_2611.34924{,v1}.pdf` (v5 114pp, v1 83pp),
`data/mogni_comment_2611.40520.pdf`.

Coverage: PROOF.md read line-by-line; target-paper sections (4.7)/(4.20)-(4.27), C.15-C.24,
(5.8)-(5.19) anchors read via text extraction; rest of paper (114pp v5) skimmed. Honest gap:
we did not re-derive Chandrasekaran's construction itself, only the cited anchors.

## 1. Numerics — all reproduced exactly (independent code)

`probes/rederive_constants.py` (sympy):
- I₁ = ∫u₁'u₂ = π/4 ✓ ; ∫u₁² = 5/32 ✓ ; ∫u₂² = 1/16 ✓ ; ∫u₁u₂ = 0 ✓ ; D = 5/512 ✓
- α = I₁/√D = 4√10π/5 **symbolically** ✓ (claimed)
- u₁,u₂ boundary/admissibility conditions (C¹, vanish w/ derivatives at ends, zero mean) ✓
- admissibility chain ∫a = −∫f/t numerically zero (−3.9e-16) ✓
- ground-energy lemma E = ħ|c|/(4√det Gram) agrees with 5 random-trial numeric diagonalizations ✓

His scripts run under our venv (numpy/scipy):
- `partition_bound.py`: Σₙ Eₙ/N² → closed form to 6 digits (2.82410 @ v=1, ε=0.1, N=10⁴) — matches PROOF.md claim verbatim ✓
- `spectrum.py`: symplectic eigenvalues 2.8009, 6.0109, 9.2142, 12.4114 converge ✓; truncated zero-point ~O(N²) ✓; |K₁₁| table matches (0.10277, 0.00352, 0.32242, 0) ✓

## 2. Citation fidelity to the target paper — verified

- (4.7) v1 is literally ⊗_{j=1}^∞ Gaussian mode product — "every radial mode kept" is faithful ✓
- (4.22) v1: Ξ̂_y(v) = ¼∫[(∂ŷz₁)†∂ŷz₁ + (∂ŷz₂)†e^{2ẑ₁}∂ŷz₂]ds, "nonnegative since e^{2ẑ₁} is positive" — his ¼ factor and z₂-drop are faithful ✓
- (C.15b) v1 text: integral of f₀ against the Wigner function "also tends to zero, **even if ⟨ū*⟩ = ∞**" — i.e. the paper concedes infinite mean and leans on a.e. finiteness. Baraiya's Thm 2(a) targets exactly this hinge. ✓
- v5 retains the structure: "At fixed resolution Ξy(v) is bounded on this ball" (C.17 region); "At fixed resolution Ξy(1;φ) attains a finite maximum on K×S by continuity" (C.23 region). The fixed-resolution-vs-uniform-in-N diagnosis is verbatim-supported in v5. ✓
- Ordering gap: grep of v1 finds normal-ordering usage for graviton operators ((5.36a), (5.77a)) but **no normal ordering asserted for the clock**; C.2 "Weyl ordering and contact terms" concerns time-ordered correlators, not a clock subtraction. His "the paper does not say which ordering the clock carries" checks out. ✓

## 3. Assessment (where it is strong / where it stops)

STRONG: Lemma 1 is a plain uncertainty-principle floor: each partition cell contributes a
zero-point ≥ c/(c_n ℓ) from a 2-observable pair with nonvanishing Poisson bracket; the sum
diverges as N². Constants re-derived independently. Thm 2(a)'s Gaussian argument (Laplace
transform product bound; Q=∞ a.e. iff tr(Σ^{1/2}QΣ^{1/2})=∞) is standard and the λ_k ~ 1/k
condition is met by the widths (4.32). The dispute hinge is precise: **is ū* finite
μ-a.e. (paper's C.15b) or infinite μ-a.e. (his Thm 2a)?** For the unrenormalized
sum-of-squares reading, his side is the standard GFF fact (sample paths are distributions).

LIMITS (his own Scope section agrees):
- Model-restricted: one polarization, one angular harmonic, corner frozen, linearized radiative data, clock read as sum-of-squares. A renormalized clock reading (contact-term subtraction à la C.2, e.g. Wick-ordered :e^{Ξ}:) is NOT excluded by Thm 1 — and Prop 3 shows subtraction costs positivity (K₁₁ ≠ 0 for v<1 ⇒ ∃ states with ⟨:Q̂_v:⟩<0), which weakens (4.22)'s role but not necessarily (5.21a).
- Fluctuating-corner regime uncovered (brackets scale 1/Ķ(y)).
- Prop 3 is a converged *numerical* statement (one Galerkin coefficient), not a proof.
- Target-paper defense space: paper already acknowledges ⟨ū*⟩=∞; its answer is measure-
  theoretic (a.e. finiteness + dominated convergence in L), so the true battleground is
  the a.e.-finiteness claim, i.e. his Thm 2(a) — which assumes the Wigner measure of (4.7)
  with finite-variance smearings A_n,B_n. That assumption is standard for Hadamard states.
- Context: this is a THIRD-party objection on top of Mogni's published comment
  (arXiv:2611.40520, attacks spectral lower edge / shear bracket instead). Two independent
  objections in one month is itself a signal about §4.4/§5 of the paper. prove2.me hosts a
  formal-verification mission for the paper.

## 4. Verdict

Not crank output. Artifact integrity exact, numerics reproducible to 6 digits, citations
faithful, scope honestly bounded. The claim "**within the declared model** the clock form is
+∞ and the causal-diamond space collapses" is **SUPPORTED** (Lemma 1 constants independently
re-derived; the remaining steps are standard functional analysis we spot-checked but did not
fully re-prove). The implied claim "the paper's construction is refuted" is **OPEN** —
pending whether a renormalized clock reading exists that is both a.e. finite and keeps
positivity/uniform bounds. That question is decidable and is our front-run target
(see PREREG battery B-A1/B-A3).

## 5. Contribution / grab opportunities found

1. His two named open flanks (uniform :Ξ̂: ≥ −C?; fluctuating corner) are exactly PREREG
   arms B-A1/B-A2 — timestamp ours before he closes them (Zenodo watch cron live).
2. `hepp-martin-conflict`: finite graph pairs in `data/graphs.json` + Lean. Cheap fleet
   win: independently re-compute Hepp bounds/Martin sequences cross-host (X99+4070Ti),
   then optionally PR/issue the reproduction.
3. `microgpt-blood`: Blood is same-day pre-alpha; Windows x86-64 target is "experimental" —
   a Windows perf/bench report is a real upstream contribution but low research value. Skip
   unless user wants standing in that community.
4. Target paper (Chandrasekaran v5): v2+ "UV finiteness from focusing made explicit" sits
   on the same fixed-resolution structure — the obstruction likely applies a fortiori to the
   newer claim; worth a sentence in any future note.
