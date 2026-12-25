"""B-A2: Baraiya's partition_bound.py with lambda-scaled brackets (fluctuating corner).

Copy of data/null-clock-obstruction/partition_bound.py with one change: the
bracket line multiplies by LAM (corner factor 1/Khat(y) through delta-K wedge
alpha in (3.42b) of arXiv:2611.34924). Gram is bracket-independent, untouched.
Prediction: E0_n and sum_n E0_n / N^2 scale EXACTLY linearly in LAM; N^2
divergence (and hence Theorem 1's mechanism) survives with alpha -> LAM*alpha.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

EPS = 0.1
xs, ws = leggauss(400)
s = (xs + 1) / 2; wq = ws / 2
pi = np.pi
u1 = np.sin(pi*s)**2 * np.sin(2*pi*s)
u1p = 2*pi*np.sin(pi*s)*np.cos(pi*s)*np.sin(2*pi*s) + 2*pi*np.sin(pi*s)**2*np.cos(2*pi*s)
u2 = np.sin(pi*s)**2 * (np.cos(2*pi*s) + 0.5)
U2 = (0.5*(np.sin(2*pi*s)/(2*pi)) - 0.5*(s/2 + np.sin(4*pi*s)/(8*pi))) \
     + 0.5*(0.5*s - np.sin(2*pi*s)/(4*pi))

def interval_E0(c, l, LAM):
    t = c - l/2 + l*s; w = wq * l
    f, g = t*u1, t*u2
    fp = u1 + t*u1p/l
    G = l*U2
    br = LAM * 0.5*(np.sum(w*fp*g) + np.sum(w*f*G/t))   # <-- the only change
    gram = np.array([[np.sum(w*t*f*f), np.sum(w*t*f*g)],
                     [np.sum(w*t*f*g), np.sum(w*t*g*g)]])
    return abs(br) / (4*np.sqrt(np.linalg.det(gram)))

I1 = np.sum(wq*u1p*u2)
D = np.sum(wq*u1*u1)*np.sum(wq*u2*u2) - np.sum(wq*u1*u2)**2
alpha = I1/np.sqrt(D)
v = 1.0
for LAM in [0.05, 0.1, 0.5, 1.0, 3.0, 10.0, 100.0]:
    N = 10000
    l = (v - EPS)/N
    cs = EPS + l*(np.arange(N) + 0.5)
    lb = sum(interval_E0(c, l, LAM) for c in cs)
    pred = LAM*alpha/8*np.log(v/EPS)/(v-EPS)**2
    print(f"LAM={LAM:>6}:  sum E0_n/N^2 = {lb/N**2:.6f}   predicted {LAM}*2.824103 = {pred:.6f}   ratio {lb/N**2/pred:.6f}")
