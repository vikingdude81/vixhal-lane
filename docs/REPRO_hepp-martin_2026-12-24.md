# REPRO — hepp-martin-conflict on X99 (B-A0), 2026-12-24

Run: X99 (E5-2686 v4), /usr/bin/python3 3.14.4, CC=conda gcc 13.4.0, `verify.py --jobs 8`.
Wall time 516 s (theirs: 163 s). Log: `data/x99-hm_verify_20261224.txt`.

Diff vs published `results/verify_output.txt` (timing normalized):
- 54 lines vs 54 lines; the ONLY differences are the 12 `Hepp bound (float ...)` print
  lines (long-double accumulation order — theirs also vary between decompletion vertices).
- Every integer line identical: 24/24 Hepp residues per pair agree ⇒ **Hepp bounds
  EXACTLY EQUAL** by their CRT argument (product 2^719 > bound 2^550); Martin sequences
  DIFFER at r = 2, 2, 1 for pairs 1–3 (same lines as published); c2 differs only in pair 3
  (0,1 vs 0,0).
- M(G), M(G^[2]), ln-values match his dataset to all printed digits (e.g. pair 3:
  71544/71604, 268222963836147204096/268261011285444919296, ln to 10 dp).

Code audit notes:
- `hepp_check.c` correct: graphic-matroid rank by flood fill; ω=2rank−|S|; refuses
  non-primitive / non-log-divergent graphs; DP base case |S|=N−1 correctly excludes the
  ω(E)=0 factor; mod-p path uses inverses of 1..W (primes > W, < 2^31) — CRT sound.
- `verify.py` CRT bookkeeping sound: compares equal-residues + product-of-primes bound.
- Lean part: `#print axioms` shows `HM.not_both`/`HM.hepp_equal` depend on 22
  `native_decide` axioms (published honestly in `results/lean_axioms.txt`). Computer-assisted,
  not axiom-free. `hepp_eq_hq`, `heppMods_eq`, `omegaFast_eq_of_certAll` are clean
  (propext/Quot.choice only). mathlib v4.36.0 — full lake build not attempted (B-A4 gated).

Verdict: **REPLICATION PASS on independent hardware.** The computational core of the
counterexample (equal Hepp bounds, differing Martin/c2) reproduces exactly. The logical
corollary (three named conjectures cannot all hold) is verified in Lean modulo the
native_decide trust footprint.

Portability note (contribution candidate): build path hardcodes `cc` fallback; on Windows
no CC ⇒ crash. Small PR: detect CC (env → cc → clang → cl) — draft only with user greenlight.
