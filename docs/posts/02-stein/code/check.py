"""The Quiet Theorems No. 02: numerical check.

Prints every number in the PDF's tables.
Requires Python >= 3.8, NumPy >= 1.20 and
SciPy >= 1.6.
Tested with Python 3.13, NumPy 2.5, SciPy 1.18.
Run: python3 check.py
"""
from fractions import Fraction
from math import erfc, factorial, gamma, pi, sqrt

import numpy as np
from scipy.integrate import quad

def phi(z):
    return np.exp(-z * z / 2) / sqrt(2 * pi)

def E(f, pts=(0,), L=40.0):
    """E f(Z), adaptive quadrature split at pts."""
    e = [-L, *pts, L]
    return sum(quad(lambda z: f(z) * phi(z), a, b,
                    limit=400, epsabs=1e-13,
                    epsrel=1e-12)[0]
               for a, b in zip(e, e[1:]))

# 1. Polynomial g(z) = z^7, exact rationals. Moments
#    from the series of E exp(tZ) = exp(t^2/2).
def m(n):          # E Z^n
    if n % 2:
        return Fraction(0)
    k = n // 2
    return Fraction(factorial(n), 2**k * factorial(k))

print(f"z^7:  E Zg = {m(8)}, E g' = {7 * m(6)}")

# 2. Kink: g(z) = max(z - 1, 0), E g' = P(Z > 1).
a = E(lambda z: z * max(z - 1, 0), pts=(1,))
print(f"kink: E Zg = {a:.6f},"
      f" exact {erfc(1 / sqrt(2)) / 2:.6f}")

# 3. Unbounded g': g(z) = sign(z) |z|^(1/2).
#    The substitution |z| = s^2 removes the
#    singularity of g' at 0.
a = E(lambda z: abs(z) ** 1.5)
b = 2 * quad(lambda s: phi(s * s), 0, 7,
             epsabs=1e-13)[0]
c = 2**0.75 * gamma(1.25) / sqrt(pi)
print(f"root: E Zg = {a:.6f}, E g' = {b:.6f},"
      f" exact {c:.6f}")

# 4. Fast growth: g(z) = z exp(z^2/4).
a = E(lambda z: z * z * np.exp(z * z / 4))
b = E(lambda z: (1 + z * z / 2) * np.exp(z * z / 4))
print(f"grow: E Zg = {a:.6f}, E g' = {b:.6f},"
      f" exact {2 * sqrt(2):.6f}")

# 5. Jump: g(z) = 1{z > 0}; g' = 0 almost everywhere.
a = E(lambda z: z * (z > 0))
print(f"jump: E Zg = {a:.6f},"
      f" phi(0) = {phi(0):.6f}, E g' = 0")

# 6. Two dimensions: X ~ N(mu, S), g = x1 x2^2.
#    Gauss-Hermite with 8 nodes, exact for this g.
S = np.array([[2.0, 1.0], [1.0, 3.0]])
mu = np.array([1.0, -1.0])
A = np.linalg.cholesky(S)
x, w = np.polynomial.hermite_e.hermegauss(8)
w = w / w.sum()
lhs, grad = np.zeros(2), np.zeros(2)
for i in range(8):
    for j in range(8):
        X = mu + A @ np.array([x[i], x[j]])
        p = w[i] * w[j]
        lhs += p * (X - mu) * X[0] * X[1] ** 2
        grad += p * np.array([X[1] ** 2,
                              2 * X[0] * X[1]])
rhs = S @ grad
print(f"2-d:  E(X-mu)g = ({lhs[0]:.6f},"
      f" {lhs[1]:.6f}), S E grad g ="
      f" ({rhs[0]:.6f}, {rhs[1]:.6f})")

# 7. Variance bound for g = sin.
v = E(lambda z: np.sin(z) ** 2) - E(np.sin) ** 2
d = E(lambda z: np.cos(z) ** 2)
print(f"sin:  Var = {v:.6f}, exact"
      f" {(1 - np.exp(-2)) / 2:.6f}")
print(f"sin:  E g'^2 = {d:.6f}, exact"
      f" {(1 + np.exp(-2)) / 2:.6f}")

# 8. Defect of W = a eps + sqrt(1 - a^2) Z for
#    g(w) = sin(u w): closed form and quadrature.
def Dexact(a, u):
    return (a * np.exp(-(1 - a * a) * u * u / 2)
            * (np.sin(a * u) - a * u * np.cos(a * u)))

def EW(f, a):      # E f(W)
    s = sqrt(1 - a * a)
    return sum(E(lambda z: f(e * a + s * z)) / 2
               for e in (-1, 1))

u = 2.0
for a in (1.0, 0.95, 0.9, 0.8, 0.0):
    l = EW(lambda w: w * np.sin(u * w), a)
    r = EW(lambda w: u * np.cos(u * w), a)
    d = round(l - r, 4) + 0.0
    print(f"a = {a:4.2f}: {l:7.4f} {r:7.4f}"
          f" {d:7.4f}  exact {Dexact(a, u):7.4f}")

# 9. Stein equation: E h(W) - E h(Z) = E[f'(W) -
#    W f(W)] for h = cos, a = 4/5.
Nh = np.exp(-0.5)

def f(w):          # solution, by its tail integral
    t = -abs(w)    # h even, so f is odd
    I = quad(lambda s: (np.cos(t - s) - Nh)
             * np.exp(t * s - s * s / 2), 0, 40,
             epsabs=1e-13, limit=400)[0]
    return I if w <= 0 else -I

a, H = 0.8, 1e-3
def df(w):         # f', 4-point difference
    return (f(w - 2 * H) - 8 * f(w - H)
            + 8 * f(w + H) - f(w + 2 * H)) / (12 * H)

x, w = np.polynomial.hermite_e.hermegauss(40)
w = w / w.sum()
s = sqrt(1 - a * a)
r = sum(p * (df(y) - y * f(y)) / 2
        for z, p in zip(x, w)
        for y in (a + s * z, -a + s * z))
l = np.cos(a) * np.exp(-s * s / 2) - Nh
print(f"E h(W) - E h(Z)   = {l:.6f}")
print(f"E[f'(W) - W f(W)] = {r:.6f}")
