"""GC03 check: the Lindzen-Hou problem solved exactly on the sphere (y = sin phi), compared with the small-angle numbers and with Schneider 2006 Fig. 2."""
import numpy as np
from scipy.optimize import fsolve
Oa, a, g = 7.2921e-5 * 6.371e6, 6.371e6, 9.81; dg = lambda y: np.degrees(np.arcsin(y))
gx, gw = np.polynomial.legendre.leggauss(80)
def quad(f, lo, hi): return (hi - lo) / 2 * np.sum(gw * f((hi - lo) / 2 * gx + (hi + lo) / 2))
def cell(y0, DH, H, guess):
    A = Oa**2 / (2 * g * H)                       # gradient wind with u = Oa (y^2-y1^2)/sqrt(1-y^2): drop = A (y^2-y1^2)^2/(1-y^2)
    h = lambda y, t1, y1: -DH * (y - y0)**2 - t1 + A * (y * y - y1 * y1)**2 / (1 - y * y)
    f = lambda v: [h(v[2], v[0], v[1]), h(v[3], v[0], v[1]), quad(lambda y: h(y, v[0], v[1]), v[1], v[2]), quad(lambda y: h(y, v[0], v[1]), v[1], v[3])]
    v = fsolve(f, guess, xtol=1e-12); assert max(map(abs, f(v))) < 1e-9; return v, h
def run(DH, H, DV, tau=30 * 86400, qs=(0, 2, 4, 6)):
    e = min((5 * g * H * DH / Oa**2 / 3)**.5, .9) * .92; v = [-DH * e * e / 6, 1e-3, e, -e]; y = np.linspace(-.8, .8, 1601); out = {}
    for q in np.arange(0, max(qs) + .01, .25):
        v, h = cell(np.sin(np.radians(q)), DH, H, v)
        if q in qs:
            F = np.array([0. if (t >= v[2] or t <= v[3]) else quad(lambda s: h(s, v[0], v[1]), v[3], t) for t in y]) * 2 * np.pi * a * a * H / (tau * DV) / 1e9
            mean = (F - F[::-1]) / 2; out[q] = (F, mean)
            print("  phi0 %d: rise %.1f, edges %.1f / %.1f, winter %.1f, summer %.2f, +-mean max %.1f (ratio %.1f), winter/equinox %.1f, u_eq %.1f" % (q, *dg(v[1:4]), -F.min(), F.max(), mean.max(), mean.max() / out[0][1].max(), -F.min() / out[0][1].max(), -Oa * v[1]**2))
print("Schneider Fig. 2 values 60/30 K, 12 km"); run(60 / 295, 12e3, 30 / 295)
print("1/3, 1/8, 15 km"); run(1 / 3, 15e3, 1 / 8)
