# NOTE — B-A2: the corner loophole does not close the obstruction

**Date:** 2026-12-24 (PT) · **Arm:** B-A2 of `PREREG_vixhal_battery_2026-12-24.md`
**Target:** `null-clock-obstruction` PROOF.md "Scope", open flank 2 (line 144):
"fluctuating corner data. Through δK∧α in (3.42b) the local brackets then scale as 1/K̂(y)".

## Statement (our extension)

Let the corner charge aspect K̂(y) > 0 fluctuate (arXiv:2611.34924 (3.42b):
the symplectic potential carries K(y)δα + δK(y)∧α, with K(y) = ϱ_S(y)²/8πG_N).
Suppose, as the scope note says, the local brackets of Lemma 1 are scaled by
1/K̂(y) at corner configuration y. Then for every N:

    Q̂_v ≥ Q̂_v^(frozen) ⊗ (1/K̂(y))     (as quadratic forms)

because (i) E₀ₙ = |bracket|/(4√det Gram) is **linear** in the bracket factor
(Gram is bracket-independent L² data), and (ii) sums of the per-interval
bounds commute with the corner factor. Hence the Lemma 1 divergence survives
with α → α/K̂(y), and:

**Corollary (finite corner charge).** For any state ψ with ⟨K̂(y)⟩_ψ < ∞,
Cauchy–Schwarz/Jensen gives ⟨1/K̂(y)⟩_ψ ≥ 1/⟨K̂(y)⟩_ψ > 0. Therefore
Q̂_v[ψ] = +∞ still: **Theorem 1 extends verbatim to fluctuating corner data
on every sector of finite corner charge.** The clock cannot be rescued by
letting the corner fluctuate; the only escape is states localizing at zero
corner area density (ϱ_S → 0), where the paper's own construction (area
operator, s = A/4Għ) degenerates.

Theorem 2(a) (Wigner-measure step) extends the same way: λ(y) = 1/K̂(y) is
finite and positive a.s., so Q_v = +∞ a.s. is preserved by pointwise scaling.
Proposition 3's sign structure is invariant: every K-matrix coefficient is
linear in the bracket factor, so normal-ordering still breaks positivity for
v < 1 at any finite K̂.

## Verification (this repo)

1. `probes/b_a2_fluctuating_corner.py`
   - symbolic: α(λ) = λ·4√10π/5 exactly (sympy, I₁ → λI₁, Gram untouched)
   - Jensen check: min ⟨1/K̂⟩·⟨K̂⟩ = 1.21 ≥ 1 over 2000 random positive
     spectra × random states
2. `probes/partition_bound_lambda.py` — **his own** `partition_bound.py`
   with the single bracket-line change `br = LAM*0.5*(...)`, N = 10⁴, v = 1:

   | λ | Σ E₀ₙ/N² | predicted λ·2.824103 | ratio |
   |---|---|---|---|
   | 0.05 | 0.141205 | 0.141205 | 1.000000 |
   | 0.1 | 0.282410 | 0.282410 | 1.000000 |
   | 1 | 2.824103 | 2.824103 | 1.000000 |
   | 10 | 28.241030 | 28.241031 | 1.000000 |
   | 100 | 282.410300 | 282.410307 | 1.000000 |

   Exact linear scaling across four decades of bracket suppression: even with
   brackets 100× weaker than the frozen-corner value, the N² divergence only
   rescales — it never vanishes at finite λ.

## Verdict

**B-A2 PASS — corner loophole closed.** Baraiya's open flank 2 does not
weaken his Theorem 1 for finite-corner-charge sectors; it rescales the
divergence prefactor. We will offer this as an issue/PR against his Scope
section (see `publish/issue_fluctuating_corner.md`).

## Limits

- The premise itself ("brackets scale as 1/K̂(y)") is his scope-note claim
  about (3.42b); we verified the paper's (3.42b) couples K(y) and δK(y)∧α to
  the shear sector as quoted, but the precise operator-valued scaling law is
  his, not ours. Our extension is conditional on that premise, and its
  conclusion (divergence survives) is conservative: any state-dependent
  scaling λ(y) > 0 a.s. with ⟨λ⟩ > 0 suffices.
