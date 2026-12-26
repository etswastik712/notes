"""GC01 numbers + figure (energy budget and heat transport).   .venv/bin/python -W ignore scripts/fig_gc01.py"""
from figlib import *
a, A = R_EARTH, 4 * np.pi * R_EARTH**2
# --- AR6 Fig 7.2 (read) closure checks, W m-2
sol, refl, olr, aS, aA, up, dn, LE, SH = 340, 100, 239, 160, 80, 398, 342, 82, 21
print("TOA net", sol - refl - olr, "| surface net", aS - (up - dn) - LE - SH, "| atmosphere net", aA + (up - dn) + LE + SH - olr)
print("net surface LW", up - dn, "| atmos radiative cooling", aA + (up - dn) - olr, "| convective supply", LE + SH, "| latent share %.2f" % (LE / (LE + SH)))
print("Bowen ratio %.2f" % (SH / LE), "| precip equiv of 82 W/m2: %.2f m/yr" % (82 / 2.5e6 * 3.156e7 / 1000))
print("0.7 W/m2 -> %.2f PW ; per year %.1f ZJ ; warms 4e18... ocean 1.4e21 kg by %.4f K/yr" % (0.7 * A / 1e15, 0.7 * A * 3.156e7 / 1e21, 0.7 * A * 3.156e7 / (1.335e18 * 1025 * 3990)))
print("358 ZJ over 1971-2018 (47-48 yr): %.2f W/m2" % (358e21 / A / (47.5 * 3.156e7)))
cp = 1004; col = 1.0e5 / 9.81 * cp
print("atmos column heat capacity %.3g J/m2/K = %.1f m of water" % (col, col / (1025 * 3990)))
# --- P2 model: net TOA = -R2 P2(x);  F = 2 pi a^2 R2 (x - x^3)/2
C = 2 * np.pi * a**2
print("2 pi a^2 = %.3g m2 ; max of (x-x^3)/2 = %.4f at lat %.2f" % (C, 1 / (3 * 3**.5), np.degrees(np.arcsin(3**-.5))))
for F in (5, 5.5, 6): print("F_max %.1f PW needs R2 = %.0f W/m2 (net +%.0f at equator, -%.0f at pole)" % (F, F * 1e15 / C / (1 / (3 * 3**.5)), F * 1e15 / C / (1 / (3 * 3**.5)) / 2, F * 1e15 / C / (1 / (3 * 3**.5))))
R2 = 110.; x = np.linspace(-1, 1, 801); lat = np.degrees(np.arcsin(x))
F = C * R2 * (x - x**3) / 2 / 1e15
print("R2=110: Fmax %.2f PW, per metre of latitude circle at 35.26: %.3g W/m" % (F.max(), F.max() * 1e15 / (2 * np.pi * a * np.cos(np.arcsin(3**-.5)))))
i45 = np.argmin(abs(lat - 45)); print("F(45)/Fmax %.3f  F(15)/Fmax %.3f" % (F[i45] / F.max(), F[np.argmin(abs(lat - 15))] / F.max()))
# diffusion: F = 2 pi a cos * D dMSE/dy*ps/g ... check with 4 PW at 40 deg
ps = 1e5; lat0 = np.radians(40); L = 2 * np.pi * a * np.cos(lat0)
for dT in (0.7, 1.0): print("K needed for 4 PW at 40N with d(h/cp)/dy = %.1f K per 100 km: %.2g m2/s" % (dT, 4e15 / (L * ps / 9.81 * cp * dT / 1e5)))
# transport by a Hadley cell: mass flux * gross moist stability
for V in (80e9, 160e9): print("Hadley V=%g kg/s * dm (cp*10K)= %.2f PW ; dry (cp*45K) = %.2f PW" % (V, V * cp * 10 / 1e15, V * cp * 45 / 1e15))
# insolation annual-mean P2 coefficient check: s(x) = 1 - 0.482 P2
S0q = 340.; sin_eq, sin_pole = S0q * (1 + .482 / 2), S0q * (1 - .482)
print("annual insolation 340(1-0.482P2): equator %.0f pole %.0f" % (sin_eq, sin_pole))
print("uniform albedo 0.29: ASR P2 amplitude %.0f; needs OLR amplitude %.0f to leave 110" % (.71 * 340 * .482, .71 * 340 * .482 - 110))
fig, ax = plt.subplots(1, 3, figsize=(14, 4.3))
P2 = (3 * x**2 - 1) / 2
b = ax[0]; b.plot(x, 240 - 110 * P2 - 50 * P2, color=ORANGE); b.plot(x, 240 - 50 * P2, color=BLUE)
b.fill_between(x, 240 - 160 * P2, 240 - 50 * P2, where=P2 < 0, color=ORANGE, alpha=.18, lw=0); b.fill_between(x, 240 - 160 * P2, 240 - 50 * P2, where=P2 > 0, color=BLUE, alpha=.18, lw=0)
b.text(0, 325, "absorbed sunlight", ha="center", color=INK); b.text(0, 246, "emitted infrared", ha="center", color=INK); b.set_ylabel("W m$^{-2}$"); b.set_title("(a) surplus and deficit")
b = ax[1]; b.plot(x, F, color=INK); b.axvline(3**-.5, color=MUTED, lw=.8, ls=":"); b.axvline(-3**-.5, color=MUTED, lw=.8, ls=":"); b.text(.6, .4, "35.3°", color=MUTED); b.set_ylabel("northward transport (PW)"); b.set_title("(b) the transport this demands")
for b in ax[:2]: b.set_xticks(np.sin(np.radians([-90, -50, -30, 0, 30, 50, 90])), ["90S", "50S", "30S", "0", "30N", "50N", "90N"])
b = ax[2]; names = ["solar\nabsorbed", "LW from\nsurface (net)", "latent", "sensible", "LW to\nspace"]; v = [80, 56, 82, 21, -239]
b.bar(names, v, color=[ORANGE, ORANGE, BLUE, AQUA, MUTED], width=.62); b.axhline(0, color=INK, lw=.8); b.set_ylabel("W m$^{-2}$ into the atmosphere"); b.set_title("(c) what heats the atmosphere (AR6)")
for i, q in enumerate(v): b.text(i, q + (6 if q > 0 else -16), str(q), ha="center")
b.grid(axis="x", visible=False); b.tick_params(axis="x", labelsize=8); b.set_ylim(-275, 110); fig.tight_layout(); save(fig, "fig_gc01_energy_transport")
