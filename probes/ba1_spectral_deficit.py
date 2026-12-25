"""B-A1 (AMEND-1): Wick spectral deficit D_N(v) of the partial focusing operator.

Frozen methodology: docs/AMEND-1_vixhal_battery_2026-12-25.md.
Conventions vendored from vixhal-baraiya/null-clock-obstruction spectrum.py
(clone HEAD 58befb71e99947f95b0adb8938354acfbcadc151): hbar = kappa = 1,
EPS = 0.1, global sine basis e_n(tau) = sin(n*pi*tau), tau = (t-EPS)/(1-EPS),
phase-space dimension N (sine modes; canonical pairs = N/2),
Omega_mn from omega_matrix, commutator J = Omega^{-1},
Q_v[m,n] = (1/4) int_EPS^v (1/t) phi_m phi_n dt, phi = dx/dt - x/t,
quadrature leggauss with npts = max(400, 8*N).

Definitions (AMEND-1):
  E_N(v) = inf spec of the quantized quadratic Hamiltonian of Q_v
         = (1/2) * sum_k nu_k,  nu_k = symplectic eigenvalues of 2*Q_v w.r.t. J
         (same convention as spectrum.py "truncated zero-point = nu.sum()/2").
  S_N(v) = <Omega_{1,N}| Qhat_v |Omega_{1,N}> = Tr(Q_v Gamma_N),
         Gamma_N = 0.5 S S^T from Williamson vacuum modes of 2*Q_1.
         Cross-check: S_N = 0.5*Tr(M), M = S^T Q_v S.
  D_N(v) = S_N(v) - E_N(v) >= 0 (vacuum expectation minus ground energy).
  Uniform-lower-bound question for :Q_v: = Qhat_v - S_N(v):  sup_N D_N(v) < inf.

Modes of this script:
  --selftest : implementation checks only (v=1 control, vendored-constant
               reproduction). NOT primary results.
  --primary  : the registered confirmatory grid. Run only after the manifest
               (MANIFEST_ba1.md) is committed.
"""
import argparse, json, sys, time
import numpy as np
import scipy.linalg as sl
from numpy.polynomial.legendre import leggauss

EPS = 0.1
V_INTERIOR = [0.3, 0.55, 0.8]
V_CONTROL = 1.0
N_GRID = [8, 16, 32, 64, 128, 256, 512, 1024, 2048]
LAST_THREE = [(256, 512), (512, 1024), (1024, 2048)]  # final doubling steps

# ---------------- vendored from spectrum.py (58befb7), unmodified ----------------
def omega_matrix(N):
    m = np.arange(1, N + 1)[:, None]; n = np.arange(1, N + 1)[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        I = np.where(m == n, 0.0, n * (1 - (-1.0) ** (m + n)) / (np.pi * (n**2 - m**2)))
    A = m * np.pi * I
    return A - A.T

def q_matrix(N, v, npts=None):
    npts = npts or max(400, 8 * N)
    xs, ws = leggauss(npts)
    t = EPS + (v - EPS) * (xs + 1) / 2; w = ws * (v - EPS) / 2
    tau = (t - EPS) / (1.0 - EPS)
    k = np.arange(1, N + 1)[:, None]
    e = np.sin(k * np.pi * tau); de = (k * np.pi / (1.0 - EPS)) * np.cos(k * np.pi * tau)
    phi = de - e / t
    return 0.25 * (phi * (w / t)) @ phi.T

def comm_matrix(N):
    return np.linalg.inv(omega_matrix(N))

def sympl_eigs(Qm, J):
    ev = np.linalg.eigvals(J @ (2 * Qm))
    nu = np.sort(np.abs(ev.imag))[::2]
    return nu[nu > 1e-12], ev

def vacuum_modes(Q1, J):
    H = 2 * Q1; w, U = np.linalg.eigh(H)
    Hh = U @ np.diag(np.sqrt(w)) @ U.T; Hmh = U @ np.diag(1 / np.sqrt(w)) @ U.T
    K = Hh @ J @ Hh; K = (K - K.T) / 2
    T, O = sl.schur(K, output="real")
    n = K.shape[0]; d = np.zeros(n); om = np.zeros(n // 2)
    for i in range(0, n, 2):
        om[i // 2] = abs(T[i, i + 1]); d[i] = d[i + 1] = np.sqrt(om[i // 2])
    S = Hmh @ O @ np.diag(d)
    idx = np.argsort(om)
    perm = np.concatenate([[2 * i, 2 * i + 1] for i in idx])
    return S[:, perm], om[idx], w
# -------------------------------------------------------------------------------

def cell(N, v, J, S, Gamma):
    Qv = q_matrix(N, v)
    nu, ev = sympl_eigs(Qv, J)
    E = 0.5 * nu.sum()
    M = S.T @ Qv @ S
    Sexp = float(np.trace(Qv @ Gamma))
    Scheck = 0.5 * float(np.trace(M))
    wmin = float(np.linalg.eigvalsh(Qv)[0])
    q = M[0::2, 0::2]; p = M[1::2, 1::2]; x = M[0::2, 1::2]
    K11 = 0.5 * (q[0, 0] - p[0, 0] - 2j * x[0, 0])
    return dict(
        N=N, v=v,
        E_N=E, S_N=Sexp, S_N_cross=Scheck,
        D_N=Sexp - E,
        rel_cross=abs(Sexp - Scheck) / max(abs(Sexp), 1e-300),
        D_over_S=(Sexp - E) / max(abs(Sexp), 1e-300),
        K11_abs=float(abs(K11)),
        n_nu=nu.size, nu_1=float(nu[0]) if nu.size else None,
        min_matrix_eig=wmin,
        max_re_ev=float(np.abs(ev.real).max()),      # deviation from imaginary axis
        mode_contribs=[0.5 * float(M[2*i, 2*i] + M[2*i+1, 2*i+1]) for i in range(0, 4)],
    )

def conditioning(N, J, S):
    Om = omega_matrix(N)
    c2 = float(np.linalg.cond(Om))
    resJ = float(np.abs(S.T @ J @ S - J).max())      # symplecticity of S (in J coords)
    wminQ1 = float(np.linalg.eigvalsh(q_matrix(N, 1.0))[0])
    return dict(cond_Omega=c2, symplectic_res=resJ, q1_min_matrix_eig=wminQ1)

def verdict(vcells):
    """AMEND-1 ternary outcome per interior v. vcells: {N: cell} for N in grid."""
    floors = {c["N"]: 1e-10 * c.get("cond_Omega", 1.0) * max(c["S_N"], 1.0) for c in vcells.values()}
    for N, c in vcells.items():
        if c["D_N"] < -floors[N] or c["min_matrix_eig"] < -1e-9 * max(c["S_N"], 1.0):
            return "INCONCLUSIVE(NUMERICAL-FAILURE)"
    above = [c["D_N"] > floors[c["N"]] for c in vcells.values()]
    if not all(above):
        return "INCONCLUSIVE(NUMERICAL-FAILURE)" if any(above) else "INCONCLUSIVE"
    deltas = [(vcells[b]["D_N"] - vcells[a]["D_N"], vcells[b]["D_N"] / vcells[a]["D_N"])
              for a, b in LAST_THREE if a in vcells and b in vcells]
    if len(deltas) == 3:
        if all(d <= max(0.02 * vcells[a]["D_N"], floors[b]) for (d, r), (a, b) in zip(deltas, LAST_THREE)):
            return "BOUNDED-COMPATIBLE"
        if all(d > 0 for d, r in deltas) and min(r for d, r in deltas) >= 1.02:
            return "DIVERGENCE-COMPATIBLE"
    return "INCONCLUSIVE"

def run(primary=False):
    grid = N_GRID if primary else [8, 16, 32]
    out = dict(mode="primary" if primary else "selftest", eps=EPS,
               ts=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), cells=[], cond=[])
    for N in grid:
        t0 = time.time()
        J = comm_matrix(N)
        S, om, w1 = vacuum_modes(q_matrix(N, 1.0), J)
        Gamma = 0.5 * S @ S.T
        for v in V_INTERIOR + [V_CONTROL]:
            c = cell(N, v, J, S, Gamma)
            out["cells"].append(c)
        cd = conditioning(N, J, S)
        cd["N"] = N; out["cond"].append(cd)
        # v=1 control assertion (implementation check, all modes)
        ctl = [c for c in out["cells"] if c["N"] == N and c["v"] == V_CONTROL][0]
        ctl["control_pass"] = bool(abs(ctl["D_N"]) <= 100 * np.finfo(float).eps * cd["cond_Omega"] * max(ctl["S_N"], 1.0))
        print(f"N={N:5d}  {time.time()-t0:6.1f}s  cond(Om)={cd['cond_Omega']:.2e}  "
              f"|D_N(1)|={abs(ctl['D_N']):.3e} ctl={'PASS' if ctl['control_pass'] else 'FAIL'}", flush=True)
    if primary:
        for v in V_INTERIOR:
            vc = {c["N"]: dict(c, **next(x for x in out["cond"] if x["N"] == c["N"]))
                  for c in out["cells"] if c["v"] == v}
            out.setdefault("verdicts", {})[str(v)] = verdict(vc)
        print("\nVERDICTS:", json.dumps(out["verdicts"]))
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--primary", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    res = run(primary=a.primary)
    import os
    outp = a.out or os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "ba1_out_%s.json" % ("primary" if a.primary else "selftest"))
    with open(outp, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", outp)
