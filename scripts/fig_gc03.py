"""GC03 numbers + figure: off-equatorial (Lindzen-Hou) cells, baroclinic limit, eddy-driven cell.   .venv/bin/python -W ignore scripts/fig_gc03.py"""
from figlib import *
from scipy.optimize import fsolve
a, Om, g = R_EARTH, OMEGA, 9.81; Oa = Om * a; dg = np.degrees
def solve(phi0, DH, H, guess):
    """small-angle: T_E = -DH (p-p0)^2 ; cell T = t1 - A (p^2-p1^2)^2 ; continuity + equal area on each side of p1"""
    A = Oa**2 / (2 * g * H)
    def I(p, p1): return A * (p**5 / 5 - 2 * p1**2 * p**3 / 3 + p1**4 * p)     # int A (p^2-p1^2)^2
    def E(p): return DH * (p - phi0)**3 / 3
    def f(v):
        t1, p1, ps, pw = v
        c = lambda p: (t1 - A * (p**2 - p1**2)**2) + DH * (p - phi0)**2
        e = lambda p: t1 * (p - p1) - (I(p, p1) - I(p1, p1)) + (E(p) - E(p1))
        return [c(ps), c(pw), e(ps), e(pw)]
    return fsolve(f, guess, xtol=1e-12), A
DH, H, DV, tau = 60 / 295, 12e3, 30 / 295, 30 * 86400; res = {}
R = g * H * DH / Oa**2; pe = (5 * R / 3)**.5; guess = [-DH * pe**2 / 6, .001, pe, -pe]
print("params Schneider Fig 2: R %.3f, equinox edge %.1f deg" % (R, dg(pe)))
def flux(v, A, phi0, n=4001):
    t1, p1, ps, pw = v; p = np.linspace(pw, ps, n); h = -DH * (p - phi0)**2 - (t1 - A * (p**2 - p1**2)**2)
    F = np.concatenate([[0], np.cumsum((h[1:] + h[:-1]) / 2 * np.diff(p))]); return p, F * H * a / (tau * DV) * 2 * np.pi * a / 1e9
for q in np.arange(0, 10.01, .25):
    v, A = solve(np.radians(q), DH, H, guess); guess = v; res[q] = v
    if q in (0, 1, 2, 4, 6, 8, 10):
        p, F = flux(v, A, np.radians(q)); print("phi0 %4.1f: rising at %.1f, summer edge %.1f, winter edge %.1f ; winter cell %.1f, summer cell %.2f e9 kg/s ; u at equator %.1f" % (q, dg(v[1]), dg(v[2]), dg(v[3]), -F.min(), F.max(), -Oa * v[1]**2))
p0, F0 = flux(res[0], A, 0); x = np.radians(np.linspace(-45, 45, 1801))
def av(q):
    p, F = flux(res[q], A, np.radians(q)); f = np.interp(x, p, F, 0, 0); return (f - f[::-1]) / 2
print("small-angle annual-mean amplification at phi0=6: %.1f (sphere, gc03_sphere.py: 6.9; Schneider 2006 Fig. 2b: ~7)" % (av(6).max() / F0.max()), "; at 2: %.1f, 4: %.1f" % (av(2).max() / F0.max(), av(4).max() / F0.max()))
for DVk in (70, 37, 30): print("baroclinic edge (g H DV/(Oa)^2 T0)^(1/4), DV=%d K, H=15 km: %.1f deg" % (DVk, dg((g * 15e3 * DVk / 295 / Oa**2)**.25)))
f = 2 * Om * np.sin(np.radians(15)); S = 40 / (np.radians(15) * a); m = 2 * np.pi * a * np.cos(np.radians(15)) * 2e4 / g
print("eddy-driven: f(15)=%.2e S=%.2e m/s2 v(Ro=0)=%.2f v(Ro=.3)=%.2f v(.7)=%.2f ; psi %.0f %.0f %.0f e9" % (f, S, S / f, S / f / .7, S / f / .3, *[S / f / k * m / 1e9 for k in (1, .7, .3)]))
print("u at equator for rising at 6,10,15 deg: ", [round(float(-Oa * np.sin(np.radians(q))**2), 1) for q in (6, 10, 15)])
fig, ax = plt.subplots(1, 3, figsize=(14, 4.3)); d = dg(x)
b = ax[0]; q = 6; v = res[q]; TE = -DH * (x - np.radians(q))**2 * 295; T = np.where((x < v[2]) & (x > v[3]), (v[0] - A * (x**2 - v[1]**2)**2) * 295, TE)
b.plot(d, TE, color=ORANGE); b.plot(d, T, color=BLUE); b.fill_between(d, TE, T, color=BLUE, alpha=.15, lw=0); b.axvline(dg(v[1]), color=MUTED, ls=":", lw=1); b.set_ylim(-32, 3); b.set_xlabel("latitude (°)"); b.set_ylabel("K"); b.set_title("(a) heating maximum at 6° N"); b.text(dg(v[1]) + 1, 1, "air rises", color=MUTED)
b = ax[1]
for q, c in ((0, INK), (2, AQUA), (6, BLUE)):
    p, F = flux(res[q], A, np.radians(q)); b.plot(dg(p), F, color=c, label="%d°" % q)
b.legend(title="heating maximum", loc="lower right"); b.set_xlabel("latitude (°)"); b.set_ylabel("northward mass flux aloft (10$^9$ kg s$^{-1}$)"); b.set_title("(b) the winter cell takes over")
b = ax[2]; Ro = np.linspace(0, .9, 200); b.plot(Ro, S / f / (1 - Ro) * m / 1e9, color=BLUE); b.axhspan(80, 120, color=ORANGE, alpha=.18, lw=0); b.set_ylim(0, 300); b.set_xlabel("local Rossby number Ro"); b.set_ylabel("cell strength (10$^9$ kg s$^{-1}$)"); b.set_title("(c) cell needed by a given eddy stress"); b.text(.03, 95, "order of the Earth's cells", color=INK)
fig.tight_layout(); save(fig, "fig_gc03_seasons_eddies")
