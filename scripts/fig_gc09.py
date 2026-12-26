"""GC09 numbers + figure: Charney-Drazin window, downward control, a QBO from two waves.   .venv/bin/python -W ignore scripts/fig_gc09.py"""
from figlib import *
a, Om, DAY, R, H, N = 6.371e6, 7.2921e-5, 86400., 287., 7000., .02
# (a) Charney-Drazin at 60N:  0 < u - c < Uc = beta/(k^2+l^2+f^2/(4 N^2 H^2))
ph = np.radians(60); f, be = 2 * Om * np.sin(ph), 2 * Om * np.cos(ph) / a; l = np.pi / (np.radians(60) * a)
Uc = lambda n: be / ((n / (a * np.cos(ph)))**2 + l * l + f * f / (4 * N * N * H * H)); print("Charney-Drazin 60N, half-width 60 deg: " + ", ".join("n=%d %.0f m/s" % (n, Uc(n)) for n in range(1, 6)))
# (b) downward control: steady, QG; rho = exp(-z/H); F a drag blob
lat = np.linspace(5, 89.5, 400); z = np.linspace(8e3, 60e3, 500); P, Z = np.meshgrid(np.radians(lat), z); fz = lambda p: 2 * Om * np.sin(p)
F = -3 / DAY * np.exp(-((np.degrees(P) - 55) / 12)**2 - ((Z - 35e3) / 6e3)**2); rho = np.exp(-Z / H); v = -F / fz(P); dz = z[1] - z[0]
I = lambda q: np.cumsum(q[::-1], 0)[::-1] * dz; psi = np.cos(P) * I(rho * v); w = np.gradient(psi, P[0], axis=1) / (a * np.cos(P)) / rho      # rho w = (1/(a cos)) d/dphi int_z^inf rho v cos
print("force max -3 m/s/day: v* max %.2f m/s" % v.max()); i20, i50 = np.argmin(abs(z - 20e3)), np.argmin(abs(z - 50e3)); j = np.argmin(abs(lat - 75))
print("w* at 75N: 20 km %.2f mm/s, 30 km %.2f, 50 km %.4f mm/s" % (w[i20, j] * 1e3, w[np.argmin(abs(z - 30e3)), j] * 1e3, w[i50, j] * 1e3))
tau = 20 * DAY; dT = -w * N * N * H / R * tau; print("radiative tau 20 d: warming at 75N 30 km %.0f K, 20 km %.1f K; tropics 15N 25 km %.1f K" % (dT[np.argmin(abs(z - 30e3)), j], dT[i20, j], dT[np.argmin(abs(z - 25e3)), np.argmin(abs(lat - 25))]))
print("continuity check: total downward vs upward mass at 20 km %.1e" % abs(np.trapezoid(rho[i20] * w[i20] * np.cos(P[0]), P[0]) / np.trapezoid(np.abs(rho[i20] * w[i20]) * np.cos(P[0]), P[0])))
print("downward speed of the adjustment H_R^2/(H tau), H_R=13 km: %.0f m/day, one 7-km scale height in %.1f d" % (13e3**2 / 7e3 / 20, 7e3 / (13e3**2 / 7e3 / 20)))
# (c) two waves +-c, unit flux, damping over unit height at u=0 (Plumb-type):  u_t = L u_zz - d/dz sum
def qbo(L=.05, T=60., nz=121, top=4., sample=.05, u0=.05):
    z = np.linspace(0, top, nz); d = z[1] - z[0]; u = u0 * np.sin(np.pi * z / top); dt = min(.2 * d * d / L, .004); out = []; n = int(T / dt); every = max(1, int(sample / dt))
    for i in range(n):
        g1, g2 = 1 / np.maximum(1 - u, .03)**2, 1 / np.maximum(1 + u, .03)**2; c1 = np.concatenate([[0], np.cumsum((g1[1:] + g1[:-1]) / 2) * d]); c2 = np.concatenate([[0], np.cumsum((g2[1:] + g2[:-1]) / 2) * d])
        FF = np.exp(-c1) - np.exp(-c2); du = np.zeros(nz); du[1:-1] = L * (u[2:] - 2 * u[1:-1] + u[:-2]) / d**2 - (FF[2:] - FF[:-2]) / (2 * d); u = u + dt * du; u[0] = 0; u[-1] = u[-2]
        if i % every == 0: out.append(u.copy())
    return z, np.arange(len(out)) * every * dt, np.array(out).T
def period(t, s): s = s - s.mean(); i = np.where((s[:-1] < 0) & (s[1:] >= 0))[0]; i = i[t[i] > t[-1] * .4]; return np.diff(t[i]).mean() if len(i) > 2 else np.nan
if __name__ == "__main__":
    zq, tq, Uq = qbo(); k = np.argmin(abs(zq - 1)); per = period(tq, Uq[k]); z2, t2, U2 = qbo(nz=81); print("QBO model L=.05: period %.2f (nz=81: %.2f), amplitude at z=1 %.2f; max |u| %.2f" % (per, period(t2, U2[np.argmin(abs(z2 - 1))]), np.ptp(Uq[k][len(tq) // 2:]) / 2, abs(Uq).max()))
    for L in (.1, .2, .25, .3, .4): zz, tt, UU = qbo(L=L, nz=81); print("  L=%.2f: period %.2f, late amplitude %.2f" % (L, period(tt, UU[np.argmin(abs(zz - 1))]), np.ptp(UU[np.argmin(abs(zz - 1))][len(tt) // 2:]) / 2))
    c, dd = 30., 6e3; T28 = 28 * 30.44 * DAY; print("scaled: c=30 m/s, d=6 km, 28 months -> flux per unit density %.4f m2/s2; viscosity %.2f m2/s" % (per * c * dd / T28, .05 * dd * per * c * dd / T28 / c))
    fig, ax = plt.subplots(1, 3, figsize=(14, 4.5)); b = ax[0]; n = np.arange(1, 6); b.bar(n, [Uc(i) for i in n], color=BLUE, width=.6); b.axhline(0, color=INK, lw=.8); b.set_xlabel("zonal wavenumber"); b.set_ylabel("fastest wind it can enter (m s$^{-1}$)"); b.set_title("(a) who gets into the stratosphere")
    b = ax[1]; m = psi / psi.max(); b.contourf(lat, z / 1e3, F * DAY, levels=[-3, -2.2, -1.4, -.6], colors=["#e06a3a", "#eda07c", "#f6d3c2"], alpha=.8); b.contour(lat, z / 1e3, m, levels=[.02, .1, .25, .45, .65, .85], colors=INK, linewidths=1.2); b.set_ylim(10, 58); b.set_xlabel("latitude"); b.set_ylabel("height (km)"); b.set_title("(b) the drag pulls from above"); b.grid(False)
    b = ax[2]; s = (tq > tq[-1] - 4 * per); q = b.contourf((tq[s] - tq[s][0]) / per * 28, zq * 6 + 17, Uq[:, s] * 30, levels=np.arange(-30, 31, 5), cmap="RdBu_r", extend="both"); fig.colorbar(q, ax=b, label="wind (m s$^{-1}$)"); b.set_ylim(17, 35); b.set_xlabel("months"); b.set_ylabel("height (km)"); b.set_title("(c) a clock made of two waves"); b.grid(False)
    fig.tight_layout(); save(fig, "fig_gc09_stratosphere")
