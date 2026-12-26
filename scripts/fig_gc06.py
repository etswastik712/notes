"""GC06 numbers + figure: slantwise convection and the Eady problem.   .venv/bin/python -W ignore scripts/fig_gc06.py"""
from figlib import *
from scipy.optimize import brentq, minimize_scalar
def disc(m): return (m / 2 - np.tanh(m / 2)) * (m / 2 - 1 / np.tanh(m / 2))      # c = LH/2 +- (LH/m) sqrt(disc)
s = lambda m: np.sqrt(np.maximum(-disc(m), 0))                                      # growth in units of Lambda H/L_d = f Lambda/N  (l = 0)
r = minimize_scalar(lambda m: -s(m), bounds=(.5, 2.3), method="bounded"); mm = r.x; cut = brentq(disc, 2, 3)
print("Eady: mu_max %.4f sigma_max %.4f cut-off %.4f ; wavelength/L_d %.2f, short-wave limit %.2f" % (mm, -r.fun, cut, 2 * np.pi / mm, 2 * np.pi / cut))
def case(n, f, N, H, dU):
    Ld = N * H / f; La = dU / H; sg = -r.fun * f * La / N
    print("%s: L_d %.0f km, growth %.2e /s, e-fold %.1f d, doubling %.1f d, wavelength %.0f km, c %.3g m/s, isentrope slope %.1e, w/v~half slope" % (n, Ld / 1e3, sg, 1 / sg / 86400, np.log(2) / sg / 86400, 2 * np.pi * Ld / mm / 1e3, dU / 2, f * La / N**2))
case("air 30 m/s", 1e-4, .012, 1e4, 30); case("air 45 m/s", 1e-4, .012, 1e4, 45); case("sea 5 cm/s", 1e-4, 5e-3, 1e3, .05)
be = 1.6e-11; print("two-layer critical shear beta L_d^2: L_d 700 km %.1f, 1000 km %.1f m/s" % (be * .49e12, be * 1e12))
print("wedge: energy release dy=500 km, f La/N^2 slope a: max -> (N^2/8?) ", .5 * (.012 * .5 * 1e-4 * 3e-3 / .012**2 * 5e5)**2 * 2)
# eigenfunction of fastest wave, z in H, c in Lambda H
def mode(m):
    ci = s(m) / m; c = .5 + 1j * ci; z = np.linspace(0, 1, 201); ph = np.cosh(m * z) - np.sinh(m * z) / (m * c); d = m * np.sinh(m * z) - np.cosh(m * z) / c; return z, ph / np.abs(ph).max(), d / np.abs(ph).max(), c
z, ph, d, c = mode(mm); print("bc check top: %.1e" % abs((1 - c) * d[-1] - ph[-1]))
an = np.degrees(np.unwrap(np.angle(ph))); print("phase of psi: top minus bottom %.0f deg; psi at top %.2f of max, mid %.2f" % (an[-1] - an[0], abs(ph[-1]), abs(ph[100])))
hf = np.real(1j * ph * np.conj(d)) / 2; print("v'T' positive at all levels:", hf.min() > 0, "ratio max/min %.3f" % (hf.max() / hf.min()))
corr = np.real(1j * ph * np.conj(d)) / np.abs(ph) / np.abs(d); print("v-T correlation bottom, mid, top: %.2f %.2f %.2f" % (corr[0], corr[100], corr[-1]))
print("nonnormalised growth 3 m/s -> 15 m/s: %.1f e-folds" % np.log(5))
if __name__ == "__main__":
    fig, ax = plt.subplots(1, 3, figsize=(14, 4.3))
    b = ax[0]; x = np.linspace(-.5, 1.6, 300); b.plot(x, 4 * x * (1 - x), color=BLUE); b.axhline(0, color=MUTED, lw=.8); b.fill_between(x, 0, 4 * x * (1 - x), where=(x > 0) & (x < 1), color=BLUE, alpha=.18, lw=0); b.set_ylim(-2, 1.3); b.set_xlabel("slope of the exchange / slope of the isentropes"); b.set_ylabel("energy released (scaled)"); b.set_title("(a) the wedge"); b.text(.2, .35, "releases\nenergy", color=INK); b.text(.62, -1.5, "costs\nenergy", color=INK)
    b = ax[1]; lam = np.linspace(1500, 14000, 600)
    for dU, co in ((20, AQUA), (30, BLUE), (45, ORANGE)): b.plot(lam / 1e3, s(2 * np.pi / lam * 1200) * 1e-4 * dU / 1e4 / .012 * 86400, color=co, label="%d m s$^{-1}$" % dU)
    b.legend(title="wind change, 10 km"); b.set_xlabel("wavelength (1000 km)"); b.set_ylabel("growth rate (per day)"); b.set_title("(b) which waves grow")
    b = ax[2]; X = np.linspace(0, 2 * np.pi, 200); XX, ZZ = np.meshgrid(X, z); F = np.real(ph[:, None] * np.exp(1j * XX)); TT = np.real(d[:, None] * np.exp(1j * XX)); b.contourf(X / 2 / np.pi, z, TT, 11, cmap="RdBu_r", alpha=.55); b.contour(X / 2 / np.pi, z, F, 9, colors=INK, linewidths=1); b.set_xlabel("distance east (wavelengths)"); b.set_ylabel("height / H"); b.set_title("(c) fastest wave: pressure tilts west"); b.grid(False)
    fig.tight_layout(); save(fig, "fig_gc06_eady")
