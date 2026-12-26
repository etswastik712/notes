"""GC11 numbers + figure: the Matsuno-Gill response.  Matsuno units (length sqrt(c/beta)); damping eps; long-wave balance y u = -phi_y.   .venv/bin/python -W ignore scripts/fig_gc11.py"""
from figlib import *
be = 2 * 7.2921e-5 / 6.371e6; DAY = 86400.
def solve(x, F, eps):          # q0' + eps q0 = -F ;  q2' - 3 eps q2 = F/2     (heating Q = F(x) exp(-y^2/2))
    d = x[1] - x[0]; q0 = np.zeros_like(x); q2 = np.zeros_like(x)
    for i in range(1, len(x)): e = np.exp(-eps * d); q0[i] = q0[i - 1] * e - .5 * d * (F[i] + F[i - 1] * e)
    for i in range(len(x) - 2, -1, -1): e = np.exp(-3 * eps * d); q2[i] = q2[i + 1] * e - .25 * d * (F[i] + F[i + 1] * e)
    return q0, q2
def fields(x, y, F, eps):
    q0, q2 = solve(x, F, eps); d = x[1] - x[0]; Y = y[:, None]; E = np.exp(-Y**2 / 2); D2 = (4 * Y**2 - 2) * E; q = q0 * E + q2 * D2; r = 4 * q2 * E
    v = (eps * q2 + np.gradient(q2, d)) * 2 * Y * E; return (q - r) / 2, v, (q + r) / 2, eps * (q + r) / 2 + F * E          # u, v, phi, w (upward)
if __name__ == "__main__":
    eps, x, y = .1, np.linspace(-14, 24, 1901), np.linspace(-4, 4, 201); W = 2.; F = np.where(np.abs(x) < W, np.cos(np.pi * x / 2 / W), 0.); u, v, p, w = fields(x, y, F, eps); d, dy = x[1] - x[0], y[1] - y[0]
    s = (slice(20, -20), slice(20, -20)); gy = lambda f: np.gradient(f, dy, axis=0); gx = lambda f: np.gradient(f, d, axis=1); Q = F * np.exp(-y[:, None]**2 / 2)
    for n, e in (("zonal momentum", eps * u - y[:, None] * v + gx(p)), ("geostrophy", y[:, None] * u + gy(p)), ("mass", eps * p + gx(u) + gy(v) + Q)): print("residual %-14s %.1e" % (n, np.abs(e[s]).max() / np.abs(Q).max()))
    j0 = len(y) // 2; ue = u[j0]; i = lambda X: np.argmin(abs(x - X)); print("equatorial wind: max westerly %.2f at x=%.1f, max easterly %.2f at x=%.1f, ratio %.2f" % (ue.max(), x[ue.argmax()], ue.min(), x[ue.argmin()], -ue.max() / ue.min()))
    print("decay east per unit length %.3f (eps %.3f), west %.3f (3 eps %.3f)" % (np.log(ue[i(4)] / ue[i(10)]) / 6, eps, np.log(ue[i(-4)] / ue[i(-10)]) / 6, 3 * eps))
    k = np.unravel_index(np.argmin(p), p.shape); print("lowest pressure at x=%.1f, y=%.2f; equator at same x %.2f of it; upward total/heating total %.2f" % (x[k[1]], abs(y[k[0]]), p[j0, k[1]] / p[k], w.sum() / Q.sum()))
    for c, td in ((50., 2.5), (20., 2.5), (20., 5.)): L = np.sqrt(c / be); print("c=%d m/s, damping %.1f d: eps(nondim) %.2f, L %.0f km; Kelvin reach %.0f km, Rossby reach %.0f km" % (c, td, L / (c * td * DAY), L / 1e3, c * td * DAY / 1e3, c * td * DAY / 3e3))
    # asymmetric heating: Q = F y exp(-y^2/2): no Kelvin wave
    print("weak temperature gradient: dT across 1000 km for U=10, f=2.5e-5 (10N): %.1f K vs f=1e-4: %.1f K" % (2.5e-5 * 10 * 1e6 / 287 / 1, 1e-4 * 10 * 1e6 / 287))
    # walker: two heat sources / sink
    x2 = np.linspace(-20, 20, 2001); G = lambda a, b: np.exp(-((x2 - a) / b)**2); tot = 1. * G(0, 2.5) - .6 * G(9, 3.); u2, v2, p2, w2 = fields(x2, y, tot, .1)
    fig, ax = plt.subplots(1, 3, figsize=(14.5, 4.4), gridspec_kw=dict(width_ratios=[1.35, 1, 1])); b = ax[0]; m = np.abs(p).max(); b.contourf(x, y, p / m, levels=np.linspace(-1, 1, 15), cmap="RdBu_r", alpha=.85); b.contour(x, y, Q, levels=[.2, .7], colors=ORANGE, linewidths=1.8); st = (slice(8, None, 16), slice(40, None, 75)); b.quiver(x[st[1]], y[st[0]], u[st], v[st], color=INK, width=.0028, scale=9); b.set_xlim(-10, 14); b.set_ylim(-3.2, 3.2); b.set_xlabel("east (units $\\sqrt{c/\\beta}$)"); b.set_ylabel("north"); b.set_title("(a) low-level wind and pressure"); b.grid(False)
    b = ax[1]; b.plot(x, u[j0], color=BLUE, label="low-level wind"); b.plot(x, p[j0], color=ORANGE, label="low-level pressure"); b.fill_between(x, 0, F * .5, color=MUTED, alpha=.25, lw=0, label="heating"); b.axhline(0, color=INK, lw=.8); b.set_xlim(-10, 14); b.set_xlabel("east"); b.legend(fontsize=9); b.set_title("(b) along the equator")
    b = ax[2]; z = np.linspace(0, 1, 60); ub = u2[j0]; ps = np.outer(np.sin(np.pi * z), np.cumsum(w2[np.abs(y) < 1].mean(0) - w2[np.abs(y) < 1].mean())) * 0; ww = w2[np.abs(y) < 1].mean(0); X = np.linspace(-8, 14, 24); Zq = np.linspace(.08, .92, 9); UU = np.array([[np.interp(a, x2, ub) * np.cos(np.pi * q) for a in X] for q in Zq]); WW = np.array([[np.interp(a, x2, ww) * np.sin(np.pi * q) for a in X] for q in Zq]); b.quiver(X, Zq * 15, UU, WW * 2, color=BLUE, width=.004, scale=14); b.set_xlabel("east"); b.set_ylabel("height (km)"); b.set_title("(c) warm west, cold east: Walker cell"); b.axvspan(-2.5, 2.5, color=ORANGE, alpha=.15, lw=0); b.axvspan(6, 12, color=AQUA, alpha=.15, lw=0); b.set_xlim(-8.5, 14.5); b.grid(False)
    fig.tight_layout(); save(fig, "fig_gc11_gill")
