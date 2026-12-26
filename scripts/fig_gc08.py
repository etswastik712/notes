"""GC08 numbers + figure: stationary waves on the sphere, mountain resonance, a jet that wanders.   .venv/bin/python -W ignore scripts/fig_gc08.py
Linear barotropic vorticity equation on the sphere, steady, damping r:  U/(a cos) dlam zeta + v (dphi of absolute vorticity)/a = -f U/(a cos) dlam h/H - r zeta."""
from figlib import *
from scipy.linalg import solve_banded
from scipy.special import lpmv, gammaln
a, Om, g, DAY = 6.371e6, 7.2921e-5, 9.81, 86400.; r0 = 1 / (10 * DAY); Hs = 8000.
def mount(lat, lon, lat0, lon0, w=15., h0=2000.):   # smooth hill, great-circle distance
    c = np.sin(lat) * np.sin(lat0) + np.cos(lat) * np.cos(lat0) * np.cos(lon - lon0); d = np.degrees(np.arccos(np.clip(c, -1, 1))); return h0 * np.exp(-(d / w)**2)
def sphere(Uf, lat0=30., nlat=721, nlon=256, M=30, r=r0, w=15.):
    th = np.linspace(-np.pi / 2, np.pi / 2, nlat); d = th[1] - th[0]; lon = np.arange(nlon) * 2 * np.pi / nlon; c = np.cos(th); U = Uf(th)
    h = mount(th[:, None], lon[None, :], np.radians(lat0), np.pi / 2, w); hm = np.fft.fft(h, axis=1) / nlon; om = np.where(c > 1e-9, U / np.maximum(c, 1e-9), 0) / a    # angular speed
    zb = np.zeros(nlat); zb[1:-1] = -(U[2:] * c[2:] - U[:-2] * c[:-2]) / (2 * d) / (a * c[1:-1]); zb[0], zb[-1] = zb[1], zb[-2]; G = np.gradient(2 * Om * np.sin(th) + zb, d) / a
    P = np.zeros((nlat, nlon), complex); ch = np.cos(th[:-1] + d / 2)
    for m in range(1, M + 1):
        n = nlat; A = 1j * m * om + r; ab = np.zeros((3, n), complex); rhs = np.zeros(n, complex); i = np.arange(1, n - 1)
        lo = ch[i - 1] / (c[i] * d * d * a * a); up = ch[i] / (c[i] * d * d * a * a); di = -(lo + up) - m * m / (a * c[i])**2
        ab[2, i - 1] = A[i] * lo; ab[0, i + 1] = A[i] * up; ab[1, i] = A[i] * di + G[i] * 1j * m / (a * c[i]); ab[1, 0] = ab[1, -1] = 1
        rhs[i] = -2 * Om * np.sin(th[i]) / Hs * om[i] * 1j * m * hm[i, m]; p = solve_banded((1, 1), ab, rhs); P[:, m] = p
    psi = 2 * np.real(np.fft.ifft(P, axis=1) * nlon); return np.degrees(th), np.degrees(lon), psi, U, P, hm
al = 15. / a; sup = lambda th: al * a * np.cos(th)
def winter(th): p = np.degrees(th); return 32 * np.exp(-((p - 32) / 14)**2) + 9 * np.exp(-((p - 55) / 14)**2) + 25 * np.exp(-((p + 45) / 16)**2) - 5 * np.exp(-(p / 14)**2)
def exact(m, th, hm, r=r0, N=70):          # spherical harmonics, super-rotation only
    from numpy.polynomial.legendre import leggauss
    x, w = leggauss(400); f = np.interp(np.arcsin(x), th, hm.real) + 1j * np.interp(np.arcsin(x), th, hm.imag); F = -2 * Om * x / Hs * al * 1j * m * f; out = np.zeros(len(th), complex)
    for n in range(m, N):
        nr = np.exp(.5 * (np.log((2 * n + 1) / 2) + gammaln(n - m + 1) - gammaln(n + m + 1))); Pn = nr * lpmv(m, n, x); L = -n * (n + 1) / a**2
        out += np.sum(w * F * Pn) / ((1j * m * al + r) * L + 1j * m * 2 * (Om + al) / a**2) * nr * lpmv(m, n, np.sin(th))
    return out
lt, ln, p1, U1, P1, hm = sphere(sup); lt, ln, p2, U2, P2, _ = sphere(winter)
if __name__ == "__main__":
    th = np.radians(lt)
    for m in (2, 5): e = exact(m, th, hm[:, m]); print("m=%d: grid vs spherical harmonics, max relative error %.1e" % (m, np.max(np.abs(P1[:, m] - e)) / np.max(np.abs(e))))
    print("stationary total wavenumber n(n+1)=2(Om+al)/al: n = %.2f, wavelength %.0f km" % (-.5 + np.sqrt(.25 + 2 * (Om + al) / al), 2 * np.pi * a / np.sqrt(2 * (Om + al) / al) / 1e3))
    f45 = 2 * Om * np.sin(np.radians(45)); zone = lambda p, lo, hi: np.sqrt(np.mean(p[(lt > lo) & (lt < hi)]**2))
    print("rms psi 35-65N: super %.1e winter %.1e ; 40-10S: super %.1e winter %.1e (ratio S/N %.2f, %.3f)" % (zone(p1, 35, 65), zone(p2, 35, 65), zone(p1, -40, -10), zone(p2, -40, -10), zone(p1, -40, -10) / zone(p1, 35, 65), zone(p2, -40, -10) / zone(p2, 35, 65)))
    print("max height anomaly (f45 psi/g): super %.0f m, winter %.0f m; zero-wind latitudes winter:" % (np.abs(p1).max() * f45 / g, np.abs(p2).max() * f45 / g), lt[1:][np.diff(np.sign(U2)) != 0])
    dl = np.radians(ln[1]); v = np.gradient(p2, dl, axis=1) / (a * np.cos(th))[:, None]; u = -np.gradient(p2, th, axis=0) / a; uv = np.mean((u - u.mean(1, keepdims=True)) * v, 1); s = (lt > 10) & (lt < 30); print("u'v' stationary at %.0fN: %.1f m2/s2 (poleward > 0)" % (lt[s][np.argmax(uv[s])], uv[s].max()))
    # mountain resonance in a beta channel
    be, R45 = 1.6e-11, a * np.cos(np.radians(45)); l = np.pi / 4e6; h, r5 = 500., 1 / (5 * DAY); ub = np.linspace(2, 40, 400)
    res = lambda n, r, u: f45 * h / Hs / ((n / R45)**2 + l * l - be / u - 1j * r * ((n / R45)**2 + l * l) / (n / R45 * u))
    for n in (2, 3, 4): K2 = (n / R45)**2 + l * l; print("n=%d resonance at %.1f m/s; amplitude there %.0f m; at 25 m/s %.0f m, phase %.0f deg" % (n, be / K2, abs(res(n, r5, be / K2)) * f45 / g, abs(res(n, r5, 25.)) * f45 / g, np.degrees(np.angle(res(n, r5, 25.)))))
    # annular mode: red noise with feedback  dz/dt = m - z/tau + b z
    rng = np.random.default_rng(0); T, dt = 400000, .25; tau = 6.
    def run(b):
        z = np.zeros(T); e = rng.standard_normal(T) * np.sqrt(dt); k = 1 / tau - b
        for i in range(1, T): z[i] = z[i - 1] * (1 - k * dt) + e[i]
        Z = z - z.mean(); L = int(60 / dt); return np.array([np.mean(Z[:T - j] * Z[j:]) for j in range(L)]) / Z.var(), z
    a0, z0 = run(0.); a1, z1 = run(.07); tt = np.arange(len(a0)) * dt; ef = lambda A: tt[np.argmax(A < np.exp(-1))]
    mon = lambda z: z[:T // 120 * 120].reshape(-1, 120).mean(1).var(); print("annular toy: e-folding %.1f d without, %.1f d with feedback (theory %.1f, %.1f); variance of monthly means x%.1f" % (ef(a0), ef(a1), tau, 1 / (1 / tau - .07), mon(z1) / mon(z0)))
    fig, ax = plt.subplots(2, 2, figsize=(13.5, 8))
    for b, p, t in ((ax[0, 0], p1, "(a) one mountain, uniform super-rotation"), (ax[0, 1], p2, "(b) same mountain, winter-like winds")):
        q = p * f45 / g; m = np.abs(q).max() * .5; b.contourf(ln - 90, lt, q, levels=np.linspace(-m, m, 14), cmap="RdBu_r", extend="both", alpha=.85); b.contour(ln - 90, lt, mount(th[:, None], np.radians(ln)[None, :], np.radians(30.), np.pi / 2), levels=[500, 1500], colors=INK, linewidths=1.4); b.set_xlim(-60, 240); b.set_ylim(-70, 85); b.set_xlabel("degrees east of the mountain"); b.set_ylabel("latitude"); b.set_title(t); b.grid(False)
    z = lt[1:][np.diff(np.sign(U2)) != 0]
    for q in z[(z > -40) & (z < 40)]: ax[0, 1].axhline(q, color=INK, ls="--", lw=1)
    b = ax[1, 0]
    for n, co in ((2, AQUA), (3, BLUE), (4, ORANGE)): b.plot(ub, np.abs(res(n, r5, ub)) * f45 / g, color=co, label="zonal number %d" % n)
    b.set_xlabel("mean wind (m s$^{-1}$)"); b.set_ylabel("wave amplitude (m)"); b.set_title("(c) resonance over a 500 m ridge"); b.legend()
    b = ax[1, 1]; b.plot(tt, a0, color=BLUE, label="friction only"); b.plot(tt, a1, color=ORANGE, label="with eddy feedback"); b.axhline(np.exp(-1), color=MUTED, ls=":", lw=1); b.set_xlim(0, 45); b.set_xlabel("lag (days)"); b.set_ylabel("autocorrelation of jet position"); b.set_title("(d) a jet that remembers"); b.legend()
    fig.tight_layout(); save(fig, "fig_gc08_stationary")
