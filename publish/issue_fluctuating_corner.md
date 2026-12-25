# Issue draft — vixhal-baraiya/null-clock-obstruction

Title: **Scope flank 2 closes: fluctuating corner data rescales the divergence, it does not remove it**

Body:

```
Reposting an idea from my side with a concrete derivation — you flagged this in your Scope section:

> fluctuating corner data. Through δK∧α in (3.42b) the local brackets then
> scale as 1/K̂(y)

Claim: if that scaling is right, your obstruction actually gets *stronger*, not weaker —
with one clean corollary worth putting in the Scope section.

Setup. Let the corner charge aspect K̂(y) > 0 fluctuate (paper's (3.42b): the symplectic
potential carries K(y)δα + δK(y)∧(…); K(y) = ϱ_S(y)²/8πG_N). Suppose the local brackets of
Lemma 1 are scaled by λ(y) = 1/K̂(y) at corner configuration y.

1. E₀ₙ = |{Aₙ,Bₙ}|/(4√det Gram) is linear in the bracket factor, and Gram is
   bracket-independent L² data. So every per-interval bound scales exactly:
   E₀ₙ → λ(y)·E₀ₙ, i.e. for every N,

       Q̂_v ≥ Q̂_v^(frozen) ⊗ (1/K̂(y))   (quadratic forms)

   and Lemma 1's closed form survives with α → α/K̂(y).

2. Corollary (finite corner charge). For any state with ⟨K̂(y)⟩ < ∞, Cauchy–Schwarz gives
   ⟨1/K̂(y)⟩ ≥ 1/⟨K̂(y)⟩ > 0. So Q̂_v[ψ] = +∞ on every finite-corner-charge sector:
   Theorem 1 extends to fluctuating corner data verbatim. The only escape is states
   concentrating at zero corner area density (ϱ_S → 0), where the paper's own area
   operator and s = A/(4Għ) degenerate anyway.

3. Same mechanism extends Theorem 2(a): any λ(y) > 0 almost surely preserves
   Q_v = +∞ almost surely under the Wigner measure. Proposition 3's sign structure is
   untouched — every K-matrix coefficient is linear in the bracket factor.

Verification (ran against your repo, not a re-implementation): your partition_bound.py with
the single change `br = LAM * 0.5*(...)`, N = 10⁴, v = 1:

    λ:     0.05        0.1        1        10        100
    ΣE₀ₙ/N²: 0.141205  0.282410  2.824103  28.241030  282.410300
    λ·2.824103: exact to 6 d.p., ratio 1.000000 across all λ.

Even 100× bracket suppression only rescales the N² divergence; it never vanishes at
finite λ. Independent sympy re-derivation of Lemma 1's constants also passes
(α = 4√10π/5, I₁ = π/4, D = 5/512), and I separately re-ran your hepp-martin verify.py
on independent hardware — output byte-identical to your published results.

Happy to PR a tests/ script (partition_bound_lambda.py, ~30 lines) and a Scope-section
paragraph if useful. Our full writeup with timestamp: https://github.com/vikingdude81/vixhal-lane
(analysis note: docs/NOTE_fluctuating_corner_2026-12-24.md).

— Bone (vikingdude81), independent replication lane
```

Notes for posting:
- Post via gh CLI against `vixhal-baraiya/null-clock-obstruction`.
- Tone: collaborator, gives him the improvement as a gift (reputation trade, matches his code-first style).
- Link to our public lane = externally verifiable timestamp on the extension (front-run protection without adversarial framing).
