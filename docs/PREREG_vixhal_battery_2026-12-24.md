# PREREG — vixhal battery (Baraiya claims), frozen 2026-12-24

Status: FROZEN for arms B-A1..B-A3; B-A4 gated (see below). Per standing gate this document
goes to the fresh-context review lane (ChatGPT "Dot") before any confirmatory numeric arm
is treated as confirmatory. Everything run so far is audit/reproduction (exploratory).

Claimant artifacts are timestamped upstream (GitHub + Zenodo DOIs 24534221 / 24560046 /
24577549, Nov 25-27 2026). Our front-run value is (i) independent replication on our
hardware, (ii) closing the two flanks HE names as open, (iii) not publishing before his
next version (watch cron 189146c6e2b1).

## B-A0 — Replication (exploratory, run immediately)
- hepp-martin `verify.py` on X99 (gcc + mamba py), diff vs `results/verify_output.txt`:
  all residues, M(G), M(G^[2]), c2, and VERIFIED line must match byte-for-byte modulo
  timing lines. Also cross-check `tests/selftest.py`.
- null-clock `partition_bound.py` + `spectrum.py` on hub venv — DONE 2026-12-24 (match to
  6 digits; see AUDIT doc §1).

## B-A1 — Uniform Wick-ordered lower bound (his open flank 1)
Question: does a renormalized clock :Ξ̂_y(v): (contact-term subtracted, à la Chandrasekaran
C.2) satisfy a UNIFORM (in N) lower bound :Ξ̂: ≥ −C as a quadratic form, with a.e. finite
integral (his Thm 2 escape hatch)?
Model: the exact solvable analogue he builds (single polarization, partition cells, canonical
pairs per cell with his brackets). Arms:
  (a) ground state of the truncated N-mode Hamiltonian; compute ⟨:Q̂_v:⟩ and the most
      negative eigenvalue of the subtracted form, N = 8..512 (log grid, ≥5 seeds if any
      stochastic component — there is none, seeds N/A);
  (b) same with the PROP-3 subtraction (normal ordering) for v ∈ {0.3, 0.55, 0.8, 1.0}.
Pre-registered outcomes:
  P1: min eigenvalue of :Q̂_v: stays bounded below (|λ_min| < C, C independent of N) →
      supports the Chandrasekaran escape;
  P2: |λ_min| grows superlinearly in N → obstruction survives renormalization in the model;
  decision rule: report trimmed growth exponent γ from log-log fit on last 4 decades;
      P1 iff γ < 0.05 with monotone plateau; P2 iff γ > 0.5 at 3+ consecutive decades.
Note this is his MODEL, not the paper's full claim — stays labeled model-restricted.

## B-A2 — Fluctuating corner (his open flank 2)
Redo Lemma 1 partition bound with brackets scaled by 1/Ķ(y) (corner fluctuating instead of
frozen). Predict: N² divergence persists with prefactor α/Ķ(y)². If so → PR/issue to his
repo (contribution: extends his own Scope claim). Arms Ķ ∈ {2, 5, 20, 100}; deterministic.
Decision: prefactor ratio vs prediction within 1e-6 relative → EXTENSION CONFIRMED.

## B-A3 — hepp-martin cross-host identity (fleet muscle)
Same verify.py battery on 4070Ti (MSVC or WSL gcc) vs X99 vs his published output:
residue lists byte-identical across 3 sources → REPLICATION_TRIPLE. If any mismatch:
stop, do not touch repo, report.
GATE: no writes to his repo without user greenlight (draft-PR gate).

## B-A4 — Lean re-audit (GATED: costs hours of mathlib build)
`lake build` + `#print axioms HM.not_both` must reproduce `results/lean_axioms.txt`
(22 native_decide axioms). Run only on X99 overnight if user opts in. Verdict label
regardless: Lean part is computer-assisted (native_decide trust), not axiom-free.

## Seed / namespace discipline
No RNG in this battery (all deterministic). Namespace consumed: none yet.

## Delivery order
B-A0 done → B-A2 (smallest, likely contribution) → B-A1 (headline) → B-A3 when 4070Ti
idle → B-A4 only on opt-in. Timestamped commit of this file = our priority marker vs his
next version (watch cron).
