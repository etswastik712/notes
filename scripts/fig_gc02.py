"""GC02 numbers + figure: Held-Hou (1980) nearly inviscid Hadley cell.   .venv/bin/python -W ignore scripts/fig_gc02.py"""
from figlib import *
from scipy.optimize import brentq, fsolve
from scipy.integrate import quad
Oa = OMEGA * R_EARTH; a = R_EARTH; g = 9.81
uM = lambda p: Oa * np.sin(p)**2 / np.cos(p)
print("Omega a = %.1f ; u_M(10,20,25,30) = %s" % (Oa, [round(float(uM(np.radians(q))), 1) for q in (10, 20, 25, 30)]))
def small(DH, H, DV, tau, rho=1.0, Om=OMEGA):
    R = g * H / (Om * a)**2; pH = (5 / 3 * R * DH)**.5; pM = (R * DH)**.5
    dT = DH * pH**2 / 6; V = rho * H * a / (tau * DV) * DH * pH**3 / 6
    w = H / tau * dT / DV
    return R, pM, pH, dT, w, V * 2 * np.pi * a * (1 / 5**.5) * .64
T0 = 295.
for lab, DH, H, DV in (("Schneider 2006", 80 / 295, 15e3, 70 / 295), ("Held-Hou-like 1/3,1/8", 1 / 3, 15e3, 1 / 8)):
    R, pM, pH, dT, w, psi = small(DH, H, DV, 30 * 86400)
    print("%s: R %.3f  R*DH %.3f  phi_M %.1f  phi_H %.1f deg ; tropics cooler than RE at eq by %.1f K ; w %.2g mm/s ; psi_max %.1f e9 kg/s ; u_M at edge %.0f" % (
        lab, R, R * DH, np.degrees(pM), np.degrees(pH), dT * T0, w * 1e3, psi / 1e9, uM(pH)))
# exact on the sphere: Theta_E = Theta_E0 - DH sin^2 ; Theta(0)-Theta = (Oa)^2/(2 g H) * sin^4/cos^2 (gradient wind)
def sphere(DH, H, Om=OMEGA):
    A = (Om * a)**2 / (2 * g * H)
    M = lambda p: A * np.sin(p)**4 / np.cos(p)**2; E = lambda p: DH * np.sin(p)**2
    f = lambda p: quad(lambda q: ((M(p) - M(q)) - (E(p) - E(q))) * np.cos(q), 0, p)[0]
    return brentq(f, .05, 1.45), M, E
for DH, H in ((80 / 295, 15e3), (.3, 15e3), (1 / 3, 15e3)):
    p, M, E = sphere(DH, H); print("exact sphere DH=%.3f: phi_H = %.1f deg ; T(0) below T_E(0) by %.1f K" % (DH, np.degrees(p), (E(p) - M(p)) * T0))
for Om in (.25, .5, 1, 2, 4): print("Omega x%g: small-angle %.1f, sphere %.1f" % (Om, np.degrees(small(80 / 295, 15e3, .237, 1, Om=Om * OMEGA)[2]), np.degrees(sphere(80 / 295, 15e3, Om * OMEGA)[0])))
y = np.linspace(0, 1, 10001); us = -(y**2) * (1 - y**2) * (3 - 7 * y**2)
print("surface wind zero at y = %.3f ; peak easterly y %.2f westerly y %.2f ratio %.2f" % ((3 / 7)**.5, y[us.argmin()], y[us.argmax()], us.max() / -us.min()))
print("torque check int u_s dy = %.1e (small-angle momentum flux vanishes at both ends)" % np.trapezoid(us, y))
# temperature flatness
A = Oa**2 / (2 * g * 15e3)
print("AM-conserving T drop: 10deg %.2f K, 20deg %.1f K, 30deg %.1f K ; RE drop %.1f %.1f %.1f" % (*[A * np.sin(np.radians(q))**4 / np.cos(np.radians(q))**2 * T0 for q in (10, 20, 30)], *[80 * np.sin(np.radians(q))**2 for q in (10, 20, 30)]))
pH, M, E = sphere(80 / 295, 15e3); p = np.linspace(0, np.radians(60), 600); d = np.degrees(p); T_E = -E(p) * T0; Th = np.where(p < pH, (E(pH) * -1 + M(pH) - M(p)) * T0, T_E)
ue = Oa * np.cos(p) * (np.sqrt(1 + 2 * g * 15e3 * (80 / 295) / Oa**2) - 1); u = np.where(p < pH, uM(p), ue)
print("RE wind at equator (gradient) %.0f m/s ; at edge: uM %.0f, uRE %.0f" % (ue[0], uM(pH), Oa * np.cos(pH) * (np.sqrt(1 + 2 * g * 15e3 * (80 / 295) / Oa**2) - 1)))
fig, ax = plt.subplots(1, 3, figsize=(14, 4.3))
b = ax[0]; b.plot(d, T_E, color=ORANGE); b.plot(d[p <= pH], Th[p <= pH], color=BLUE); b.fill_between(d, T_E, Th, where=p < pH, color=BLUE, alpha=.15, lw=0); b.set_xlim(0, 60)
b.text(33, -14, "radiative equilibrium", color=INK); b.text(3, -9.5, "with the cell", color=INK); b.set_xlabel("latitude (°)"); b.set_ylabel("K relative to equilibrium at 0°"); b.set_title("(a) the equal-area rule")
b = ax[1]; b.plot(d, uM(p), color=MUTED, lw=1.1, ls="--"); b.plot(d, ue, color=ORANGE, lw=1.1, ls="--"); b.plot(d, u, color=BLUE); b.set_ylim(0, 160); b.set_xlim(0, 60); b.set_xlabel("latitude (°)"); b.set_ylabel("upper-level wind (m s$^{-1}$)"); b.set_title("(b) the wind aloft")
b.text(35, 152, "$u_M$", color=MUTED); b.text(1, ue[0] + 4, "radiative equilibrium", color=MUTED)
b = ax[2]; b.plot(y, us / -us.min(), color=INK); b.axhline(0, color=MUTED, lw=.8); b.fill_between(y, 0, us / -us.min(), where=us < 0, color=BLUE, alpha=.18, lw=0); b.fill_between(y, 0, us / -us.min(), where=us > 0, color=ORANGE, alpha=.18, lw=0)
b.text(.33, -.45, "easterlies", color=INK); b.text(.76, .45, "westerlies", color=INK); b.set_xlabel("latitude / cell edge"); b.set_ylabel("surface wind (scaled)"); b.set_title("(c) the wind at the ground"); fig.tight_layout(); save(fig, "fig_gc02_held_hou")
