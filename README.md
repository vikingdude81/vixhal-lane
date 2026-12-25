# vixhal-lane — V. S. Baraiya (@TheVixhal) claim lane

Opened 2026-12-24. Claimant: Vishal Singh Baraiya, GitHub `vixhal-baraiya` / X `@TheVixhal`.
Frozen artifacts under `data/` (git clones + Zenodo zip + arXiv PDFs of both sides of the dispute).

## Who / what
A "conjecture-breaker" pattern: target recent, falsifiable, tool-checkable claims and
attack them with code + Lean + a Zenodo DOI. Repos audited so far:

- `null-clock-obstruction` — obstruction to arXiv:2611.34924 (Chandrasekaran, null-cone
  quantum gravity): zero-point shear fluctuations make the gravitational clock form +∞,
  so the model's causal-diamond space is {0}. Zenodo 24577549 (md5-verified).
- `hepp-martin-conflict` — counterexample pairs (13-loop φ⁴ graphs) showing Panzer's
  Hepp-bound conjecture contradicts Panzer–Yeats Martin conjecture; Lean 4. Zenodo 24560046.
- `local-hopf-problem` — computer-assisted "yes" to Bettiol's Local Hopf Problem I on
  S²×S²; Lean + paper. Zenodo 24534221.
- `microgpt-blood` / `microgpt-c` — honest atomic-GPT demos (Blood / C). Low drama.
- `qwenGPU` / `qwenFS` — compiled computers inside Qwen weights; independent teardown
  (ai.satyajit.si) grades end-to-end claims as author-reported, circuit tests rebuild.

## Stance (one sentence, per lane convention)
Neutral engagement lane: the null-clock obstruction is internally sound and citation-faithful
within its declared model; its force against the target paper's full claim is an open,
decidable question that our battery (docs/PREREG_...) attacks.

## Map to our lanes
Connects to our standing work on record/bearer structure in physical theories (a record
built from products of fluctuating bearer-field operators cannot be separated from the
bearer's zero-point floor). Detailed mapping kept in private lab notes.
`hepp-martin-conflict` is a finite combinatorial object — candidate for our fleet
replication muscle (cross-host byte-identical re-compute).

## Status
- [x] Artifacts frozen, Zenodo md5 verified, citations checked against v1+v5 of the target paper
- [x] Numerics re-derived independently (probes/rederive_constants.py) — all exact
- [x] Audit doc: docs/AUDIT_null-clock_2026-12-24.md
- [x] Battery frozen: docs/PREREG_vixhal_battery_2026-12-24.md (awaiting fresh-context review lane per standing gate)
- [x] B-A0 replication: hepp-martin `verify.py` on X99 = byte-identical to published output
  except 12 long-double float lines (docs/REPRO_hepp-martin_2026-12-24.md)
- [x] Watch cron: zenodo-baraiya-watch 189146c6e2b1 (Mon 09:00, no_agent; docs/cron_registry.md)
- [x] B-A2 fluctuating-corner extension: PASS — divergence prefactor scales exactly
  linearly in bracket factor (ratio 1.000000, λ∈[0.05,100]); Jensen corollary closes
  the corner loophole for finite-corner-charge states (docs/NOTE_fluctuating_corner_2026-12-24.md)
- [x] Public timestamp push: github.com/vikingdude81/vixhal-lane (2026-12-24)
- [ ] B-A1 (Wick-ordered rescue attempt) — gated on fresh-context review of the PREREG
