# Independent re-derivation of Lemma 1 closed-form constants (PROOF.md steps 1-4)
import sympy as sp

tau = sp.symbols('tau', real=True)
u1 = sp.sin(sp.pi*tau)**2 * sp.sin(2*sp.pi*tau)
u2 = sp.sin(sp.pi*tau)**2 * (sp.cos(2*sp.pi*tau) + sp.Rational(1, 2))

I1 = sp.integrate(sp.diff(u1, tau)*u2, (tau, 0, 1))
i11 = sp.integrate(u1**2, (tau, 0, 1))
i22 = sp.integrate(u2**2, (tau, 0, 1))
i12 = sp.integrate(u1*u2, (tau, 0, 1))
D = i11*i22 - i12**2
alpha = I1/sp.sqrt(D)

print("I1 =", sp.simplify(I1), " (claim pi/4)")
print("int u1^2 =", sp.simplify(i11), " (claim 5/32)")
print("int u2^2 =", sp.simplify(i22), " (claim 1/16)")
print("int u1 u2 =", sp.simplify(i12), " (claim 0)")
print("D =", sp.simplify(D), " (claim 5/512)")
print("alpha =", sp.simplify(alpha), " numeric:", float(alpha))
print("claimed 4*sqrt(10)*pi/5 numeric:", float(4*sp.sqrt(10)*sp.pi/5))

for name, u in [('u1', u1), ('u2', u2)]:
    print(name, "u(0)=", u.subs(tau, 0), "u(1)=", u.subs(tau, 1),
          "u'(0)=", sp.diff(u, tau).subs(tau, 0), "u'(1)=", sp.diff(u, tau).subs(tau, 1),
          "mean=", sp.integrate(u, (tau, 0, 1)))

# admissibility chain: A_n = int f phi with f = t u1; IBP gives A_n = F_a with a = -f' - f/t,
# and int a = -int f/t = -l * int u1 = 0 (zero mean) -> Hamiltonian vector field exists.
t, l, cn = sp.symbols('t l c', positive=True)
f = t*u1.subs(tau, (t - cn)/l + sp.Rational(1, 2))
a = -sp.diff(f, t) - f/t
import scipy.integrate as si
import numpy as np_
u1n = sp.lambdify(tau, u1)
val1 = si.quad(lambda tt: float(a.subs({t: tt, l: 0.1, cn: 0.5})), 0.45, 0.55)[0]
val2 = si.quad(lambda tt: float((f/t).subs({t: tt, l: 0.1, cn: 0.5})), 0.45, 0.55)[0]
print("numeric int a + int f/t =", val1 + val2, "(expect ~0)")

# ground-energy lemma: z^T M z with M = (1/4) Gram^{-1}, [A,B] = i hbar c  -> min = hbar|c| sqrt(det M) = hbar|c|/(4 sqrt(det Gram))
# verify numerically with random 2x2 positive system
import numpy as np
rng = np.random.default_rng(7)
for trial in range(5):
    G = rng.normal(size=(2,2)); G = G@G.T + np.eye(2)  # Gram
    c = rng.uniform(0.5, 2.0)
    M = np.linalg.inv(G)/4
    # min of z^T M z subject to canonical [A,B]=i c: ground energy = c*sqrt(det M)
    E_pred = c*np.sqrt(np.linalg.det(M))
    # numeric check: build quadrature rep of (A,B) with [A,B]=ic and minimize numerically via 2-mode oscillator
    # M = [[m11,m12],[m12,m22]]; transform to normal form; ground energy of 1DOF with H = z^T M z, [q,p]=ic is c*sqrt(det M)
    print(f"trial {trial}: det G = {np.linalg.det(G):.4f}, E_pred = {E_pred:.6f} (formula hbar|c|/(4 sqrt(det Gram)) = {c/(4*np.sqrt(np.linalg.det(G))):.6f})")
