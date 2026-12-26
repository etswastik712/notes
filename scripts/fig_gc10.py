"""GC10 numbers + figure: equatorial waves (Matsuno 1966). Units: length sqrt(c/beta), time 1/sqrt(beta c); waves exp i(kx - w t), w > 0, k < 0 = westward.   .venv/bin/python -W ignore scripts/fig_gc10.py"""
from figlib import *
from numpy.polynomial.hermite import hermval
be = 2 * 7.2921e-5 / 6.371e6; DAY = 86400.
def roots(n, k): return np.sort(np.roots([1, 0, -(k * k + 2 * n + 1), -k]).real)      # w^3 - (k^2+2n+1) w - k = 0  (from w^2 - k^2 - k/w = 2n+1)
D = lambda n, y: hermval(y, [0] * n + [1]) * np.exp(-y * y / 2) if n >= 0 else 0 * y
def struct(kind, k, y):       # returns w, u, v, phi with common factor exp(ikx)
    if kind == "kelvin": return k, D(0, y), 0 * y, D(0, y)
    if kind == "mrg": w = k / 2 + np.sqrt(k * k / 4 + 1); n = 0
    elif kind == "rossby": n = 1; w = roots(1, k); w = w[w > 0][0] if k < 0 else np.nan
    elif kind == "ig": n = 1; w = roots(1, k)[-1]
    v = 1j * D(n, y); up, dn = D(n + 1, y) / (w - k) / 2, n * D(n - 1, y) / (w + k)          # u = up + dn-part, phi = up - dn-part (up to sign, checked numerically)
    return w, -(up) * 1 - dn, v, -(up) * 1 + dn
def residual(kind, k):          # check the three equations on a fine grid
    y = np.linspace(-7, 7, 14001); w, u, v, p = struct(kind, k, y); d = y[1] - y[0]; g = lambda f: np.gradient(f, d, edge_order=2)
    e1, e2, e3 = -1j * w * u - y * v + 1j * k * p, -1j * w * v + y * u + g(p), -1j * w * p + 1j * k * u + g(v); return max(np.abs(e).max() for e in (e1, e2, e3)) / max(np.abs(u).max(), np.abs(p).max(), np.abs(v).max())
if __name__ == "__main__":
    for kd, k in (("kelvin", .7), ("mrg", -1.), ("mrg", .8), ("rossby", -.7), ("ig", .5)): print("%-7s k=%.1f w=%.3f residual %.1e" % (kd, k, struct(kd, k, np.zeros(1))[0], residual(kd, k)))
    # independent check: matrix eigenvalues on a staggered-free spectral grid
    N = 161; y = np.linspace(-6, 6, N); d = y[1] - y[0]; D1 = (np.eye(N, k=1) - np.eye(N, k=-1)) / (2 * d); k = -.7; I = np.eye(N); O = 0 * I; Yd = np.diag(y); A = np.block([[O, 1j * Yd, k * I], [-1j * Yd, O, -1j * D1], [k * I, -1j * D1, O]]); ev = np.linalg.eigvals(A); ev = ev.real[np.abs(ev.imag) < 1e-6]
    for nm, w in (("rossby n=1", struct("rossby", k, y)[0]), ("mrg", struct("mrg", k, y)[0]), ("kelvin(k)", k)): print("matrix vs formula %-10s formula %.4f nearest %.4f" % (nm, w, ev[np.argmin(abs(ev - w))]))
    for nm, c in (("dry troposphere", 50.), ("moist, observed", 15.), ("ocean", 2.7)):
        L, T = np.sqrt(c / be), 1 / np.sqrt(be * c); print("%s c=%.1f: L %.0f km (%.1f deg), T %.2f d; Kelvin across 15000 km %.0f d; long Rossby n=1 %.2f m/s, %.0f d; round Earth %.0f d" % (nm, c, L / 1e3, L / 1.112e5, T / DAY, 1.5e7 / c / DAY, c / 3, 1.5e7 / (c / 3) / DAY, 4.0e7 / c / DAY))
    for n in (1, 2, 3): kk = -.01; w = roots(n, kk); print("n=%d long Rossby speed %.3f (theory %.3f)" % (n, (w[w > 0][0]) / kk, -1 / (2 * n + 1)))
    kk = -np.linspace(.01, 6, 600); w = np.array([struct("rossby", q, y)[0] for q in kk]); i = np.argmax(w); print("Rossby n=1 max frequency %.3f at k=%.2f; ocean period %.0f d" % (w[i], kk[i], 2 * np.pi / w[i] / np.sqrt(be * 2.7) / DAY)); kk = 6 / 6.371e6
    L, T = np.sqrt(15 / be), 1 / np.sqrt(be * 15); q = -4 / 6.371e6 * L; print("MRG zonal number 4 west, c=15: period %.1f d, speed %.1f m/s; Kelvin n=5: period %.1f d" % (2 * np.pi / struct("mrg", q, y)[0] * T / DAY, struct("mrg", q, y)[0] / q * 15, 2 * np.pi * 6.371e6 / 5 / 15 / DAY))
    fig, ax = plt.subplots(2, 2, figsize=(13, 8.6)); a = ax[0, 0]; k = np.linspace(-4, 4, 801)
    for n in (1, 2, 3):
        r = np.array([roots(n, q) for q in k]); a.plot(k, r[:, 2], color=MUTED, lw=1.5, label="gravity, n = 1, 2, 3" if n == 1 else None); m = k < 0; a.plot(k[m], r[m, 1], color=BLUE, lw=2, label="Rossby, n = 1, 2, 3" if n == 1 else None)
    a.plot(k[k > 0], k[k > 0], color=ORANGE, lw=2.6, label="Kelvin"); a.plot(k, k / 2 + np.sqrt(k * k / 4 + 1), color=AQUA, lw=2.6, label="mixed Rossby–gravity"); a.set_ylim(0, 4); a.set_xlim(-4, 4); a.axvline(0, color=INK, lw=.8); a.set_xlabel("zonal wavenumber (← westward | eastward →)"); a.set_ylabel("frequency"); a.set_title("(a) all waves of the equatorial ocean of air"); a.legend(fontsize=9, loc="lower right")
    yy = np.linspace(-3.2, 3.2, 141)
    for b, kd, q, t in ((ax[0, 1], "kelvin", .7, "(b) Kelvin: eastward"), (ax[1, 0], "rossby", -.7, "(c) Rossby, n = 1: westward"), (ax[1, 1], "mrg", -1., "(d) mixed Rossby–gravity")):
        x = np.linspace(0, 2 * np.pi / abs(q), 161); w, u, v, p = struct(kd, q, yy); E = np.exp(1j * q * x); P, Uu, V = [np.real(f[:, None] * E) for f in (p, u, v)]; m = np.abs(P).max(); b.contourf(x, yy, P / m, levels=np.linspace(-1, 1, 13), cmap="RdBu_r", alpha=.8); s = (slice(4, None, 9), slice(4, None, 10)); b.quiver(x[s[1]], yy[s[0]], Uu[s], V[s], color=INK, width=.003); b.axhline(0, color=INK, lw=.7, ls=":"); b.set_title(t); b.set_xlabel("east"); b.set_ylabel("north (units $\\sqrt{c/\\beta}$)"); b.grid(False)
    fig.tight_layout(); save(fig, "fig_gc10_equatorial")
