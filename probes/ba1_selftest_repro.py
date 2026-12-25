# BA1 selftest 2: reproduction of frozen spectrum.py reference constants
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ba1_spectral_deficit as B

ok = True
ref_nu = {20:[2.8015,6.016,9.235,12.4783], 40:[2.801,6.0115,9.2163,12.4168],
          80:[2.8009,6.011,9.2144,12.412], 160:[2.8009,6.0109,9.2142,12.4114]}
ref_zp = {20:133.907, 40:502.224, 80:1920.106, 160:7457.760}
for N in ref_nu:
    J = B.comm_matrix(N); nu,_ = B.sympl_eigs(B.q_matrix(N,1.0), J)
    dnu = np.max(np.abs(nu[:4]-np.array(ref_nu[N]))); dzt = abs(nu.sum()/2 - ref_zp[N])
    print(f"N={N}: max|nu diff|={dnu:.2e}  zp diff={dzt:.3e}")
    ok &= bool(dnu < 1e-3 and dzt < 0.005)
ref_k = {40:[0.10276,0.00352,0.32243], 80:[0.10277,0.00352,0.32243],
         160:[0.10277,0.00352,0.32242], 240:[0.10277,0.00352,0.32242]}
for N in ref_k:
    J = B.comm_matrix(N); S,om,_ = B.vacuum_modes(B.q_matrix(N,1.0), J)
    got=[]
    for v in [0.3,0.55,0.8]:
        M = S.T @ B.q_matrix(N,v) @ S
        q=M[0::2,0::2]; p=M[1::2,1::2]; x=M[0::2,1::2]
        got.append(abs(0.5*(q[0,0]-p[0,0]-2j*x[0,0])))
    diffs=[abs(g-r) for g,r in zip(got,ref_k[N])]
    print(f"N={N}: K11 {np.round(got,5)}  diffs {['%.1e'%d for d in diffs]}")
    ok &= bool(max(diffs) < 1e-5)
print("REPRO_CHECK:", "PASS" if ok else "FAIL")
