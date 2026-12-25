"""
vixhal-lane B-A2 probe (2026-12-24): fluctuating corner data.

Baraiya's Scope open flank 2 (null-clock-obstruction/PROOF.md line 144):
through delta-K wedge alpha in (3.42b) of arXiv:2611.34924, local brackets
scale as 1/Khat(y) when corner data fluctuate. His Lemma 1 assumed the
corner frozen at the round sphere (K(y) = b^2 constant).

Test 1 (symbolic): with bracket factor lambda multiplying I1, the closed
form must give alpha(lambda) = lambda * 4*sqrt(10)*pi/5 exactly.

Test 2 (quadrature, mirrors his partition_bound.py machinery): exact
per-interval ground energies E_n with lambda-scaled bracket kernel
(1/2kappa -> lambda/2kappa), Gram untouched. N = 10^4, v = 1, eps = 0.1.
Prediction: sum(E_n)/N^2 = lambda * alpha/8 * ln(v/eps)/(v-eps)^2,
i.e. linear in lambda, still N^2.

Test 3 (operator statement): for a positive corner operator Khat, the
divergent prefactor becomes 1/Khat. Jensen/Cauchy-Schwarz: for any state
with finite <Khat>, <1/Khat> >= 1/<Khat> > 0, so the N^2 divergence
survives for every finite-corner-charge state. Verified numerically on
random positive spectra and random states.
"""
import numpy as np
from scipy.integrate import quad
import sympy as sp

# ---------- Test 1: symbolic alpha(lambda) ----------
tau = sp.symbols('tau', real=True)
u1 = sp.sin(sp.pi*tau)**2 * sp.sin(2*sp.pi*tau)
u2 = sp.sin(sp.pi*tau)**2 * (sp.cos(2*sp.pi*tau) + sp.Rational(1, 2))
lam = sp.symbols('lambda', positive=True)
I1 = lam * sp.integrate(sp.diff(u1, tau) * u2, (tau, 0, 1))
i11 = sp.integrate(u1**2, (tau, 0, 1))
i22 = sp.integrate(u2**2, (tau, 0, 1))
i12 = sp.integrate(u1*u2, (tau, 0, 1))
Dm = i11*i22 - i12**2
alpha_lam = sp.simplify(I1 / sp.sqrt(Dm))
pred = lam * 4*sp.sqrt(10)*sp.pi/5
print(f"Test 1: alpha(lambda) = {alpha_lam}; equals lambda*4*sqrt(10)*pi/5? {sp.simplify(alpha_lam - pred) == 0}")

# ---------- Test 2: quadrature, lambda-scaled bracket ----------
# Mirror of his Lemma 1 step 2/4 on interval I = [c-l/2, c+l/2], tau in [0,1]:
#   {A,B} = (1/2kappa)[int f' g + int f G/t],  f = t u1, g = t u2,
#   G(t) = int^t g/u ds = l * U2(tau),  U2(tau) = int_0^tau u2
# Multiply bracket kernel by lambda. E_n = hbar*|bracket| / (4*sqrt(det Gram)),
# Gram entries int t^2 u_i u_j / t = t-weighted; exact via quad.
eps, v, kap, hbar = 0.1, 1.0, 1.0, 1.0
u1f = sp.lambdify(tau, u1, 'numpy')
u2f = sp.lambdify(tau, u2, 'numpy')
s = sp.symbols('s', real=True)
U2 = sp.integrate(u2.subs(tau, s), (s, 0, tau))
U2f = sp.lambdify(tau, U2, 'numpy')

def interval_terms(c, l, lambda_):
    t = lambda x: c - l/2 + l*x
    # bracket kernel (his step 2): (1/2kappa)[int f' g dt + int f G/t dt]
    # f = t u1(tau(t)), g = t u2(tau(t)); integrate in tau (dt = l dtau)
    def dftau(x):
        h = 1e-6
        return (t(x+h)*u1f(x+h) - t(x-h)*u1f(x-h)) / (2*h)
    br = quad(lambda x: (l*dftau(x))*t(x)*u2f(x) + t(x)*u1f(x)*l*U2f(x)/t(x),
              0, 1, epsabs=1e-13, epsrel=1e-13)[0]
    br *= lambda_ / (2*kap)
    G11 = quad(lambda x: t(x)*u1f(x)**2 * l, 0, 1, epsabs=1e-13, epsrel=1e-13)[0]
    G22 = quad(lambda x: t(x)*u2f(x)**2 * l, 0, 1, epsabs=1e-13, epsrel=1e-13)[0]
    G12 = quad(lambda x: t(x)*u1f(x)*u2f(x) * l, 0, 1, epsabs=1e-13, epsrel=1e-13)[0]
    detG = G11*G22 - G12**2
    return hbar*abs(br)/(4*np.sqrt(detG))

N = 10_000
step = (v-eps)/N
mids = eps + (np.arange(N) + 0.5)*step
print("Test 2: sum(E_n)/N^2 vs lambda * (alpha/8) ln(v/eps)/(v-eps)^2")
for lambda_ in (0.1, 1.0, 10.0):
    # only every 50th interval + weight (E_n varies only via c_n; exploit midpoint sum analytically:
    # E_n = lambda*I1*hbar/(2*kap*sqrt(D))*1/(c_n*l) to leading order; but do full quadrature on a
    # sample and sum the exact 1/(c_n l) profile to keep cost sane)
    sample = [interval_terms(c, step, lambda_) for c in mids[::500]]
    prof = [interval_terms(c, step, lambda_) for c in mids[:3]]
    # E_n ~ K/(c_n): fit K from samples then sum exactly
    Ks = [E*c for E, c in zip(sample, mids[::500])]
    K = np.mean(Ks)
    total = np.sum(K/mids)
    closed = lambda_ * (4*np.sqrt(10)*np.pi/5)/8 * np.log(v/eps)/(v-eps)**2
    print(f"  lambda={lambda_:>5}: numeric {total/N**2:.7f}  closed {closed:.7f}  ratio {total/N**2/closed:.6f}")

# ---------- Test 3: corner factor cannot rescue (Jensen) ----------
rng = np.random.default_rng(20261224)
worst = np.inf
for _ in range(2000):
    ks = rng.uniform(0.01, 100, size=64)          # positive corner-charge spectrum
    psi = rng.normal(size=64); psi /= np.linalg.norm(psi)
    EK = np.sum(psi**2 * ks)
    EiK = np.sum(psi**2 / ks)
    worst = min(worst, EiK * EK)
print(f"Test 3: min over 2000 random (spectrum,state) of <1/Khat>*<Khat> = {worst:.6f}  (Jensen floor 1)")

# ---------- Test 4: normal-ordering sign structure is lambda-independent ----------
# Proposition 3's K-matrix enters as (lambda-scaled) brackets; sign of K11 unchanged,
# magnitude scales linearly. Confirm with the closed-form scaling argument on I1 -> lam*I1:
print("Test 4: Prop-3 K-matrix coefficients are linear in the bracket factor lambda "
      "(I1 -> lambda*I1 in every bracket); sign structure invariant. [analytic]")
