import json, io
j = json.load(io.open(r"E:/research/vixhal-lane/probes/ba1_out_primary_2026-12-25.json", encoding="utf-8"))
cells = j["cells"]; cond = {c["N"]: c for c in j["cond"]}
Ns = sorted({c["N"] for c in cells})
hdr = f"{'v':>5} {'N':>5} {'E_N':>12} {'S_N':>12} {'D_N':>10} {'D/S':>10} {'r=D2N/DN':>9} {'floor':>10} {'K11':>8} {'relX':>8} {'minEig':>10} {'maxRe':>9} {'symplRes':>9}"
print(hdr)
for v in [0.3, 0.55, 0.8, 1.0]:
    prev = None
    for N in Ns:
        c = next(x for x in cells if x["v"] == v and x["N"] == N)
        cd = cond[N]
        floor = 1e-10 * cd["cond_Omega"] * max(c["S_N"], 1)
        r = c["D_N"] / prev if prev else float("nan")
        print(f"{v:>5} {N:>5} {c['E_N']:>12.4f} {c['S_N']:>12.4f} {c['D_N']:>10.4f} {c['D_over_S']:>10.2e} {r:>9.4f} {floor:>10.2e} {c['K11_abs']:>8.5f} {c['rel_cross']:>8.1e} {c['min_matrix_eig']:>10.2e} {c['max_re_ev']:>9.1e} {cd['symplectic_res']:>9.1e}")
    print()
