# MANIFEST — B-A1 primary run (frozen 2026-12-25, BEFORE any primary result inspected)

Governs `probes/ba1_spectral_deficit.py --primary`. Methodology: docs/AMEND-1_vixhal_battery_2026-12-25.md.
Commit this manifest + the harness BEFORE running; primary results append afterwards.

## Environment (recorded)
- python 3.13.14 (Windows, E:\lpf_pipeline\.venv), numpy 2.4.3, scipy 1.17.1
- harness sha256 `121a29ea42ec1888d5ad6db8d0f931d6fb86f098f9be019d5521a13b73ce2dfd` (this freeze)
- upstream source: vixhal-baraiya/null-clock-obstruction @ `58befb71e99947f95b0adb8938354acfbcadc151`
  (spectrum.py conventions vendored verbatim; reference run snapshot
  `probes/ba1_ref_spectrum.txt` sha256 `68ccb387a9821110fde1830f75456c149f43b55ff5f3de179d482cb3dad9d3cd`)
- arithmetic: float64 throughout; leggauss quadrature npts = max(400, 8N) (upstream convention)

## Model conventions (single canonical-pair convention)
hbar = kappa = 1; EPS = 0.1; global sine basis e_n(tau)=sin(n*pi*tau), tau=(t-EPS)/(1-EPS).
N = phase-space dimension (= number of sine modes; canonical pairs = N/2, N always even).
Phase space = span{e_n} with symplectic form Omega (upstream omega_matrix); [c_m,c_n] = i J_mn, J = Omega^{-1}.
Q_v[m,n] = (1/4) int_EPS^v (1/t) phi_m phi_n dt, phi_n = de_n/dt - e_n/t. (Q_1 = full cone.)
NOTE (prescription label): the subtraction below is full-cone-vacuum normal ordering, a
CANDIDATE renormalization prescription; correspondence with the paper's C.2 counterterm is
NOT established (AMEND-1 §B-A1). No result in this arm may claim to test "the" C.2 prescription.

## Registered quantities per (N, v)
- E_N(v)  = (1/2) * sum of symplectic eigenvalues nu_k of 2*Q_v w.r.t. J
          = inf spec of the quantized quadratic Hamiltonian (upstream zero-point convention).
- S_N(v)  = <Omega_{1,N}| Qhat_v |Omega_{1,N}> = Tr(Q_v Gamma_N), Gamma_N = 0.5 S S^T from
            Williamson vacuum modes of 2*Q_1. Cross-checked against 0.5*Tr(S^T Q_v S).
- D_N(v)  = S_N(v) - E_N(v). Question: sup_N D_N(v) < inf ? (uniform lower bound for
            :Q_v: = Qhat_v - S_N(v), at one-body/Hamiltonian level only).
- Diagnostics recorded: D_N/S_N; |K_11| (Prop-3 pair-creation coeff); nu count and nu_1;
  min eigenvalue of the matrix Q_v (Euclidean); max |Re| of eigvals(i-part) of J(2Q_v);
  cond2(Omega); symplecticity residual max|S^T J S - J|; first four mode-by-mode
  subtraction contributions 0.5(M_2k,2k + M_2k+1,2k+1); S_N cross-check relative error.
- Grid: N in {8,16,32,64,128,256,512,1024,2048}; v in {0.3, 0.55, 0.8} (interior) + v = 1.0
  (EXACT-CANCELLATION CONTROL: S_N(1) = E_N(1) identically; excluded from growth
  classification; log diagnostics undefined).
- Final doubling steps: (256,512), (512,1024), (1024,2048).

## Noise floor and decision rule (per interior v; preregistered)
floor(N,v) = 1e-10 * cond2(Omega_N) * max(S_N(v), 1).
Implementation-failure gates (any cell): D_N(v) < -floor  OR  matrix min eig of Q_v <
-1e-9*max(S_N,1)  OR  |D_N(1)| > 100*eps_mach*cond2(Omega)*max(S_N(1),1)  OR
S_N cross-check rel err > 1e-8. On failure: INCONCLUSIVE(NUMERICAL-FAILURE).
If D_N is not strictly above floor at all recorded N: INCONCLUSIVE.
Otherwise, on the three final doubling steps with deltas d = D_2N - D_N and ratios r = D_2N/D_N:
- BOUNDED-COMPATIBLE: d <= max(0.02 * D_N, floor) for all three steps.
- DIVERGENCE-COMPATIBLE: d > 0 for all three steps and min r >= 1.02.
- else INCONCLUSIVE.
No outcome licenses "bounded"/"unbounded" (finite grid); conclusions stated per sampled v
only; Step-2 (clock-domain/exponential-moment finiteness) is OUT OF SCOPE by AMEND-1.

## Pre-primacy implementation validation (already run, reported honestly)
1. selftest grid N in {8,16,32} (`ba1_out_selftest.json`, sha256
   `b2094388e0028720d0344fd77cdd3791bbed24a03115f67c752a13448b3cea5b`):
   v=1 control PASS at all N (|D_N(1)| <= 4.5e-13).
2. vendored-constant reproduction (`ba1_selftest_repro.py`): upstream nu_1..4 and truncated
   zero-point at N=20/40/80/160 and |K_11| at N=40/80/160/240 reproduced to within the
   printed precision of the reference (diffs <= 3.8e-4 abs / 4.8e-6 K_11). REPRO_CHECK PASS.
   (These are B-A0 constants already verified 2026-12-24; no interior-v deficit inspected.)
