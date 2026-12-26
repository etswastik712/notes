"""GC04 + GC05 numbers and figures.   .venv/bin/python -W ignore scripts/fig_gc04.py"""
from figlib import *
a, Om, g = R_EARTH, OMEGA, 9.81; f = lambda d: 2 * Om * np.sin(np.radians(d)); beta = lambda d: 2 * Om * np.cos(np.radians(d)) / a
print("f(30,40,45) = %.3e %.3e %.3e ; beta(45) = %.3e" % (f(30), f(40), f(45), beta(45)))
print("30->45N at constant H: zeta = %.2e = %.2f f45" % (f(30) - f(45), (f(30) - f(45)) / f(45)), "| 10->8 km at 40N: %.2e" % (-.2 * f(40)))
print("ridge 2 km, H 10 km, equivalent latitude shift: %.0f km" % (.2 * f(40) / beta(40) / 1e3), "| deg", .2 * f(40) / beta(40) / 111e3)
print("PV trop %.2f PVU, strat %.1f PVU" % (g * f(45) * 50 / 8e4 * 1e6, g * f(45) * 100 / 1e4 * 1e6))
print("L_D: atmosphere N=0.012,H=10km %.0f km ; ocean N=5e-3,D=1km %.0f km (f=1e-4)" % (.012 * 1e4 / 1e-4 / 1e3, 5e-3 * 1e3 / 1e-4 / 1e3))
print("sea breeze: circulation accel R ln(p0/p1) dT = %.2f m2/s2 (1000->900 hPa, 10 K); /(2(L+h)), L=20km h=1km: %.2e m/s2, after 1 h %.0f m/s" % (287 * np.log(1000 / 900) * 10, 287 * np.log(1000 / 900) * 10 / 42e3, 287 * np.log(1000 / 900) * 10 / 42e3 * 3600))
# mixing PV: homogenise absolute vorticity over a band -> jet  u change; width L
for L in (1000e3, 2000e3): print("homogenising beta over %d km: u jump deficit beta L^2/12 = %.1f m/s" % (L / 1e3, beta(45) * L * L / 12))
fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
b = ax[0]; H = np.linspace(4, 14, 200); b.plot(H, H / 10 - 1, color=BLUE); b.axhline(0, color=MUTED, lw=.8); b.axvline(10, color=MUTED, lw=.8, ls=":"); b.set_xlabel("column depth H (km), from 10 km"); b.set_ylabel(r"$\zeta/f$"); b.set_title("(a) stretch and spin"); b.text(4.6, .12, "squashed: anticyclonic", color=INK); b.text(10.3, -.35, "stretched: cyclonic", color=INK)
b = ax[1]; la = np.linspace(20, 70, 200); b.plot(la, (f(45) - f(la)) * 1e5, color=ORANGE); b.axhline(0, color=MUTED, lw=.8); b.set_xlabel("latitude reached (°), from 45°"); b.set_ylabel(r"$\zeta$ (10$^{-5}$ s$^{-1}$)"); b.set_title("(b) drift north, spin anticyclonically")
b = ax[2]; y = np.linspace(-3000, 3000, 1201) * 1e3; be = beta(45); L = 1000e3; q = be * y; m = np.where((y > -3 * L) & (y < 0), be * (-1.5 * L), np.where((y > 0) & (y < 3 * L), be * 1.5 * L, q))
b.plot(q * 1e5, y / 1e6, color=ORANGE, ls="--"); b.plot(m * 1e5, y / 1e6, color=BLUE); z = m - q; u = -np.concatenate([[0], np.cumsum((z[1:] + z[:-1]) / 2 * np.diff(y))]); u -= u.mean(); b2 = b.twiny(); b2.plot(u, y / 1e6, color=INK, lw=1.4); b2.set_xlabel("wind created (m s$^{-1}$, black)"); b.set_xlabel(r"$f-f_0+\zeta$ (10$^{-5}$ s$^{-1}$)"); b.set_ylabel("northward distance (1000 km)"); b.set_title("(c) mix on both sides: a jet", pad=8); print("staircase jet: max %.0f min %.0f m/s" % (u.max(), u.min()))
fig.tight_layout(); save(fig, "fig_gc04_vorticity")
# ---- GC05
G = np.array([1.26, .7]); E = dict(PM=33.6, PE=14.1, KM=3.8, KE=7.8)
print("GC05 residuals: PM %.2f PE %.2f KE %.2f KM %.2f" % (1.26 + .16 - .20 - 1.22, .7 + 1.22 - 2.0, 2.0 - .29 - 1.7, .29 - .16 - .13), "| gen %.2f, diss %.2f, eff of 239: %.2f %%" % (G.sum(), 1.83, 100 * 1.83 / 239))
print("K/D = %.1f days ; P/G = %.0f days ; mean wind sqrt(2K g/p) = %.1f m/s" % (11.6e5 / 1.83 / 86400, 47.7e5 / 1.96 / 86400, (2 * 11.6e5 / 1.02e4)**.5), "| TPE = cp T p/g = %.2e ; P/TPE = 1/%.0f" % (1004 * 250 * 1.02e4, 1004 * 250 * 1.02e4 / 47.7e5))
print("Lorenz estimate: 0.5*p/g*cp*(T'^2/T)*Gd/(Gd-G)... T'=15 rms, T=250, G=6: %.1e J/m2" % (.5 * 1.02e4 * g * 15**2 / (250 * (9.8 - 6) * 1e-3)))
# two-fluid tank, exact: widths L/2 each, depth H, densities r1<r2
H0 = 1e4; print("two-room tank: APE/PE = drho/(rho) * 1/4 ; dT 30/270 -> speed sqrt(g H dr/r /4) = %.0f m/s" % (g * H0 * 30 / 270 / 4)**.5)
