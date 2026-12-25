# Fresh-context review — PREREG vixhal battery (Dot lane)

Date: 2026-12-25 (PT). Reviewer lane: ChatGPT "Dot" Space (model label "6.3 Astra Medium"),
fresh chat, main-Edge CDP. Chat: https://chatgpt.com/c/6b2e1e85-33d4-83e8-9700-ca5c9f2d9f68

Prompt fed: full frozen PREREG verbatim + claimant context + deviation note disclosing that
B-A2 was EXECUTED ahead of review with a falsified registered prediction (alpha/Khat^2) and
an observed inverse-linear mechanism (lambda=1/Khat, ratio 1.000000 on his own
partition_bound.py). Reviewer was told to be adversarial. Reviewer reports checking
Chandrasekaran v5 + Baraiya PROOF.md/partition_bound.py/spectrum.py; could not retrieve the
Zenodo records; treated our runs as supplied evidence.

ARCHIVE NOTE: captured from page innerText. Display-math duplication artifacts of the
extraction were linearized; prose, numbering, thresholds, and verdict tables preserved.
Chat URL above is authoritative for the full verbatim text.

---

## Overall verdict — NOT READY for confirmatory execution as frozen

B-A1 needs substantial redesign. B-A2 contains a worthwhile analytic result, but the
proposed fluctuating-corner corollary currently outruns that result. B-A3 needs a narrower
acceptance criterion. B-A4 fundamentally sound with a qualification about failed builds.

## I. Per-arm verdict

| Arm | Verdict | Principal reason |
|---|---|---|
| B-A0 | GO | Appropriate exploratory reproduction, subject to accurate completion status |
| B-A1 | NO-GO | Undefined decision rule, mismatched truncations, insufficient endpoint |
| B-A2 original | NO-GO | Registered quantitative prediction falsified |
| B-A2 revised analytic result | GO-WITH-AMENDMENT | Linear scaling follows algebraically; operator extension remains conditional |
| B-A3 | GO-WITH-AMENDMENT | Separate exact arithmetic from floating-point reproducibility |
| B-A4 | GO-WITH-AMENDMENT | Correct trust concern, but verdict must depend on observed evidence |

## II. Numbered faults and fixes (1–7, B-A1)

1. CRITICAL — B-A1 decision rule mathematically unexecutable. log10(512/8) = 1.80618
   decades: "last four decades" and "three consecutive decades" do not exist. Doubling grid
   gives 7 observations / 6 adjacent growth estimates. Trim unspecified; monotone-plateau
   tolerance unspecified. gamma<0.05 does not establish boundedness; gamma>0.5 does not
   establish superlinearity (N^0.7 passes P2 despite sublinear... i.e. threshold logic
   broken both ways); dead band 0.05..0.5 unadjudicated. Fix: abandon binary exponent
   adjudication; register three NUMERICAL outcomes — BOUNDED-COMPATIBLE (stabilization
   within specified tolerance), DIVERGENCE-COMPATIBLE (sustained growth of negative spectral
   floor with finite-size diagnostics), INCONCLUSIVE (everything else, incl. numerical
   instability). Reserve BOUNDED/UNBOUNDED for analytic results. No finite cutoff grid
   establishes a uniform infinite-dimensional bound.

2. CRITICAL — two different truncations being combined. partition_bound.py = local canonical
   observables lower bound via Bessel; spectrum.py = global sine-Galerkin truncation with
   full-cone vacuum. Lemma 1 permits adding interval bounds without commutativity — does NOT
   establish the sum of per-cell ground energies is the jointly attainable ground energy.
   Dangerous failure mode: independent per-cell oscillators + per-cell ground-energy
   subtraction can manufacture an exactly zero lower bound by construction. Fix: one finite-
   dimensional symplectic representation for Q_1, Q_v, vacuum, and subtraction; use the
   Galerkin construction as primary; keep partition calc as a separate UNSUBTRACTED
   lower-bound benchmark; do not transfer partition ground-energy sums into Galerkin
   subtraction without proving the identification.

3. CRITICAL — better exact endpoint. Define E_N(v) = inf spec Q_{v,N}; Omega_{1,N} = ground
   state of full-cone Q_{1,N}; S_N(v) = <Omega_{1,N}| Q_{v,N} |Omega_{1,N}>; Wick prescription
   :Q_{v,N}: = Q_{v,N} - S_N(v) I. Target quantity: inf spec :Q_{v,N}: = E_N(v) - S_N(v), or
   the nonnegative deficit D_N(v) = S_N(v) - E_N(v) >= 0. Uniform lower-bound question
   becomes sup_N D_N(v) < infinity. Mandatory recorded quantities: E_N(v), S_N(v), D_N(v),
   D_N/S_N (relative cancellation), number of canonical pairs (cutoff accounting), subtraction
   contributions (detect omitted/duplicated contractions — a COUNT alone cannot establish
   correct cancellation, record magnitudes), symplectic residuals and conditioning.

4. HIGH — v=1 arm is an exact control, not an outcome: S_N(1) = E_N(1) exactly, so D_N(1)=0.
   Nonzero = implementation bug; log D_N(1) undefined; exclude from growth classification;
   vanishing result supplies no evidence for v<1. Also specify whether conclusions apply per
   interior v, to all sampled v, or uniformly over the continuum (4 samples cannot establish
   uniformity in v).

5. HIGH — C.2 is not established as a Wick prescription. Chandrasekaran's C.2 covers contact
   terms from source differentiation, Weyl products, ordered expansion of the exponential —
   does not automatically identify a vacuum normal-ordering subtraction for the partial
   focusing operator; Baraiya himself flags ordering ambiguity. Three prescriptions blurred:
   (i) Weyl-ordered sum of squares; (ii) subtraction of each partial operator's ground
   energy; (iii) normal ordering relative to the full-cone vacuum. Define every subtraction
   explicitly before execution; if the C.2 counterterm cannot be derived for this observable,
   label the arm a CANDIDATE renormalization prescription, correspondence to the paper
   unresolved. Note: subtracting E_N(v) makes the spectral floor zero tautologically.

6. CRITICAL — semiboundedness vs clock-domain finiteness are separate questions; also a
   source-attribution error: Baraiya's Theorem 2 is the smoothness/divergent-correction
   argument; the uniform-lower-bound question appears in the discussion after Proposition 3
   (area bound); Theorem 1 is the divergent clock form/trivial domain. Three distinct
   targets. Chandrasekaran eq (5.5) controls ∫dϵ0(y) ∫dv || e^{Ξ̄_y(v)/2 ρ̂_S(y)} a^{-1/2}ψ ||²
   — much stronger than controlling an ordinary expectation. Correct two-step check:
   (1) lower-bound question: :Q_{v,N}: >= -C(v) I uniformly in N (single constant in v would
   suffice but may be stronger than necessary); (2) nontrivial clock-domain question: a
   common nonzero physical state with specified embedding across cutoffs with control of
   ∫⟨ψ_N| e^{:Q_{v,N}:} |ψ_N⟩ dv including convergence. Uniform lower bound controls the
   negative tail; exponential finiteness depends on the POSITIVE tail; finite first moment
   does not guarantee finite exponential moment; a.e. finiteness does not guarantee
   integrability. IMPORTANT: spectral infimum -> -inf defeats the uniform lower bound but
   does NOT establish the renormalized clock remains infinite on every nonzero vector —
   the registered P2 interpretation ("obstruction survives renormalization") must be
   withdrawn.

7. HIGH — raw lower-bound proof does not automatically survive subtraction: from
   Ξ̄_N >= Q_N, after separate subtractions Ξ̄_N - C_Ξ >= Q_N - C_Q - (C_Ξ - C_Q); the last
   difference may itself diverge. Keep the model restriction rigorous; account for the
   discarded sector's subtraction before any inference about the full focusing operator —
   especially if B-A1 produces a dramatic negative result.

## III. B-A2 deviation + fluctuating corner (8–11)

8. Registered prediction FAILED; replacement mechanism sound. E0(λ)=|λ b|/(4 sqrt det G) =
   |λ| E0(1) — exact homogeneity identity at every finite partition size under stipulated
   scaling; λ = K^{-1} gives E0(K) = E0(1)/K. Exploratory computation consistent.
   NO confirmatory rerun needed for the scalar identity (algebra doesn't gain validity from
   repeated numerics). Report as: original inverse-square prediction FALSIFIED; inverse-linear
   scaling under scalar bracket rescaling ANALYTICALLY ESTABLISHED; numerics EXPLORATORY
   CORROBORATION; physical fluctuating-corner extension CONDITIONAL. Do NOT retroactively
   reclassify the exploratory run as confirmation. Preserve the failed prediction in
   amendment history — it demonstrates the audit can reject its own expectations.

9. CRITICAL — scalar bracket rescaling does not establish the fluctuating-corner theorem.
   Code tests [A,B] = i λ b I; the physical extension needs [A,B] = i b K̂^{-1} (operator).
   Upstream scope flags the mixed symplectic term δK ∧ α. Must establish: operator-valued
   commutator identity with domains; ordering; mixed corner-radiation terms; positivity and
   support of K̂; common form domain for the uncertainty argument; angular projection still
   yields the bound; fluctuating clock weights preserve conclusion. A numerical scalar sweep
   resolves none of these. Promising analytic route: if the exact weak commutator identity
   holds for the smeared observables, the uncertainty inequality directly supplies
   ⟨Q_n⟩_ψ >= |b_n|/(4 sqrt det G_n) · ⟨K̂^{-1}⟩_ψ for normalized admissible states —
   may avoid requiring the corner sector to commute with the radiative sector. The
   commutator identity + uncertainty-bound applicability is the missing bridge.

10. Jensen correct with qualifications: ⟨K̂⟩⟨K̂^{-1}⟩ >= 1 for normalized states, positive
    operator with suitable spectral support; 0<⟨K̂⟩<∞ ⟹ ⟨K̂^{-1}⟩ >= 1/⟨K̂⟩ > 0; the inverse
    expectation can also be infinite. Qualifications: (i) handle kernel at zero / define the
    inverse precisely; (ii) finite GLOBAL corner charge ≠ local operator statement —
    establish the relation integrated charge → local corner data → projected bracket;
    (iii) fixed states vs cutoff-dependent sequences: ⟨K⟩_{ψ_N} = N² is finite at every
    cutoff while N²⟨K⟩_{ψ_N} = 1 — fixed-state conclusion ≠ uniform-across-cutoffs
    conclusion; a uniform charge cap resolves it. STRONGEST DEFENSIBLE STATEMENT (approved
    for a technical note): "Under bracket rescaling by a positive scalar K^{-1}, the
    partition lower bound retains its quadratic cutoff divergence with an inverse-linear
    prefactor. An extension to fluctuating corner data follows conditionally if the
    corresponding operator-valued commutator and quadratic-form inequalities hold on an
    appropriate common domain." The unconditional "Theorem 1 now extended to fluctuating
    corners" is REJECTED.

11. Optional minimal confirmation arm B-A2R: independent covariance/uncertainty calculation
    (reconstruct the canonical uncertainty minimum — re-multiplying the original code's
    bracket adds little); K in {2,5,20,100} × v in {0.3,0.55,0.8,1.0} × N in {16,64,256};
    primary quantity K·L_N(K,v)/L_N(1,v), expected exactly 1, tolerance 1e-6 relative all
    cells; failure = any unexplained violation; claim ceiling = "scalar homogeneity verified
    independently"; cannot close the operator-extension gap.

## IV. B-A3, B-A4 (12–13)

12. Byte-identity criterion unnecessarily broad (12 long-double lines already known to
    differ). Acceptance by output class: integer residues / exact rationals / discrete
    invariants = exact equality; verification assertions = identical logical outcomes;
    floating-point diagnostics = preregistered atol+rtol |x−y| <= atol + rtol·max(|x|,|y|)
    chosen from precision requirements and conditioning, NOT derived from the 12 observed
    diffs; timing lines excluded; platform metadata recorded separately. Record compiler,
    flags, arch, long-double characteristics, math library. NAMING: two local runs +
    author's published output = three comparison SOURCES, not three independent
    implementations — verdict label: CROSS-HOST REPRODUCTION — EXACT CORE MATCH. The 4070Ti
    GPU contributes no evidentiary independence for native CPU code; the relevant distinction
    is host + toolchain.

13. B-A4 trust label broadly correct (native_decide adds compiled-evaluation trust and
    records an axiom dependency, lean-lang.org). But "regardless of build result" too strong:
    successful build + expected deps = "native-evaluation-assisted formal result reproduced";
    different deps = "dependency discrepancy requiring review"; build failure =
    "reproduction unsuccessful"; not executed = "upstream-reported trust dependencies only".
    Compare dependency IDENTITIES and categories, not the count 22. Pin Lean toolchain,
    mathlib revision, source commit; separate foundational deps from native-evaluation deps
    from unexpected assumptions (sorryAx). Precise public description: "Lean formalization
    relying on native-evaluation axioms, with a trusted computing base extending beyond
    kernel checking alone" — avoids implying the declared trust dependency invalidates the
    theorem.

## V. Sequencing and priority (14–15)

14. Delivery order defensible after narrowing B-A2. Sequence: preserve original frozen
    registration → commit dated amendment recording B-A2 failed prediction + exploratory
    discovery → freeze corrected B-A1 methodology BEFORE inspecting primary results →
    prepare conditional B-A2 analytic note → execute B-A1 → complete independent
    reproducibility → communicate via authorized channel. B-A2 first is reasonable as a
    constructive contribution, but calling it "an extension of his theorem" before the
    operator-valued issue is resolved invites a justified objection.

15. Priority language is a research-integrity risk. Remove from public-facing methodology:
    "front-run value", "gift-issue", "fleet muscle", "headline", "priority marker vs his
    next version", "closing the two flanks" (assumes outcome). A timestamped preregistration
    documents when a QUESTION and METHODOLOGY were recorded — not when a result was
    obtained. Matters especially because B-A2's registered prediction was wrong. If Baraiya
    publishes a Wick analysis first: continue if the question remains meaningful; preserve
    registration timestamp, amendment timestamp, first-execution timestamp, exact upstream
    version reviewed, time-of-awareness of his result, any post-exposure methodology changes;
    classify as independent reproduction / extension / discrepancy analysis; disclose any
    influence of his update on our methodology. Monitoring public releases is reasonable;
    competitive timing stays OUT of scientific decision rules.

## VI. Statistical hygiene (16)

Deterministic ≠ free of researcher degrees of freedom. No sampling hypothesis-testing
problem; no artificial seeds/bootstrap/Bonferroni needed. Real risks (severity): replacing
the failed inverse-square hypothesis after seeing results — CRITICAL if undisclosed;
choosing the growth window after inspecting curves — HIGH; selecting favorable v after
execution — HIGH; treating finite-size observations as asymptotic proofs — CRITICAL;
treating cancellation error as physical divergence — HIGH; changing the subtraction
prescription after execution — CRITICAL; treating reproduction as independent theoretical
validation — HIGH; omitting inconclusive outcomes — HIGH. Replace the empty RNG-namespace
discipline with an EXECUTION MANIFEST: source hashes, upstream commits, cutoff grid,
reference vacuum, subtraction definition, arithmetic precision, recorded deviations. For
B-A1: numerical conditioning gets its own failure category — D_N is a difference of large
positive quantities and partial-cone Galerkin forms can be poorly conditioned; a tiny
negative numerical eigenvalue is not automatically a physical finding.

## VII. Internal contradictions — twelve material

1. Four-decade fit prescribed over 1.806 decades
2. Three consecutive decades required where fewer than two exist
3. Superlinear growth defined using a threshold of 0.5
4. Boundedness inferred from an exponent compatible with divergence
5. Logarithmic-growth fit applied to an exactly zero control (v=1)
6. Theorem 2 misidentified as source of the Proposition 3 lower-bound question
7. Semiboundedness treated as establishing integral finiteness
8. Partition lower-bound construction treated as attained joint ground energy
9. B-A2 inverse-square prediction retained despite known inverse-linear scaling
10. Scalar parameter sweep treated as a fluctuating-operator proof
11. Byte-exact expectations retained despite known floating-point differences
12. B-A0 declared done while its hepp-martin component lacked an explicit completion result
    (NOTE: since resolved — X99 replication byte-identical on 2026-12-24)
+ procedural: the no-write gate sits under B-A3 while B-A2 proposes an issue/PR — make the
  gate GLOBAL, explicitly covering issues, comments, PRs, and any upstream writes.

## Final assessment (reviewer)

Strongest result in this battery may be the Wick spectral deficit
D_N(v) = <Ω_{1,N}|Q_{v,N}|Ω_{1,N}> − inf spec Q_{v,N} — it isolates precisely the question
left open by Proposition 3. B-A2's inverse-linear correction is already a legitimate
analytic observation; no confirmatory rerun required for the scalar identity. The
fluctuating-corner extension remains conditional; the distinction matters.
RECOMMENDATION: issue AMEND-1 before executing B-A1. Preserve the failed B-A2 prediction,
separate spectral semiboundedness from exponential-domain finiteness, require explicit
operator assumptions for the corner extension. Those changes make this a substantially
stronger adversarial audit regardless of whether results favor Baraiya or Chandrasekaran.
