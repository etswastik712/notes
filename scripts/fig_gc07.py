"""GC07 numbers + figure: Rossby waves, eddy momentum flux and jets from stirring.   .venv/bin/python -W ignore scripts/fig_gc07.py  (about 40 s)
(a) stationary/critical wavenumbers; (b) linear stirred wave: momentum flux and mean-flow tendency; (c) nonlinear stirred beta-plane: a jet appears at the spoon."""
from figlib import *
from scipy.linalg import solve_banded
beta = 1.6e-11; DAY = 86400.
# ---- plane waves
def cphase(u, k, l=0.): return u - beta / (k * k + l * l)
R45 = 6.371e6 * np.cos(np.radians(45))
for n in (1, 3, 5, 8):
    k = n / R45; print("n=%d at 45N: wavelength %.0f km, c - u = %.1f m/s (l=0), %.1f (l=k)" % (n, 2 * np.pi / k / 1e3, -beta / k**2, -beta / (2 * k * k)))
for u in (10, 15, 25): print("u=%d: stationary wavelength %.0f km, zonal number at 45N %.1f" % (u, 2 * np.pi * np.sqrt(u / beta) / 1e3, R45 * np.sqrt(beta / u)))
k = 5 / R45; l = k; A = 15 / k * np.sqrt(2) / np.sqrt(2); vrms = 10.; A = vrms * np.sqrt(2) / k
print("n=5, l=-k, v rms 10 m/s: u'v' = %.0f m2/s2, G_y = %.1f m/s, days to cross 3000 km %.1f" % (.5 * A * A * k * l, -2 * beta * k * l / (k * k + l * l)**2, 3e6 / (2 * beta * k * l / (k * k + l * l)**2) / DAY))
# ---- linear, stirred, damped:  ik(U-c) zeta + g ik psi = S - kap zeta,  zeta = psi'' - k^2 psi
def linear(U, c, k, y, y0=0., w=4e5, kap=1 / (8 * DAY)):
    n = len(y); d = y[1] - y[0]; g = beta - np.gradient(np.gradient(U, d), d); a = 1j * k * (U - c) + kap
    S = np.exp(-((y - y0) / w)**2) * 1e-10; ab = np.zeros((3, n), complex); ab[0, 1:] = a[:-1] / d**2; ab[2, :-1] = a[1:] / d**2; ab[1] = a * (-2 / d**2 - k * k) + 1j * k * g
    ps = solve_banded((1, 1), ab, S.astype(complex)); z = np.gradient(np.gradient(ps, d), d) - k * k * ps
    u, v = -np.gradient(ps, d), 1j * k * ps
    return ps, .5 * np.real(u * np.conj(v)), .5 * np.real(v * np.conj(z)), g
y = np.linspace(-6e6, 6e6, 4001); U = 25 * np.exp(-(y / 2.2e6)**2) - 3.; kk = 5 / R45
res = {c: linear(U, c, kk, y) for c in (4., 10.)}
for c, (ps, uv, vz, g) in res.items():
    d = y[1] - y[0]; err = np.max(np.abs(vz + np.gradient(uv, d))[20:-20]) / np.max(np.abs(vz)); yc = 2.2e6 * np.sqrt(np.log(25 / (c + 3)))
    lo = y[np.argmin(vz * (y < 0))]; hi = y[np.argmin(vz * (y > 0))]
    print("c=%g: Taylor identity error %.1e, integral of v'zeta' / peak %.1e, critical latitude +-%.0f km, strongest westward push at %.0f / %.0f km" % (c, err, np.sum(vz) * d / (np.max(np.abs(vz)) * 1e6), yc / 1e3, lo / 1e3, hi / 1e3))
# ---- nonlinear: doubly periodic, 2/3 dealiased, stirring in a central band only, drag r on the flow
def nonlinear(N=128, L=2 * np.pi, b=12., r=.04, T=160., dt=.02, kf=8, seed=2, amp=50.):
    rng = np.random.default_rng(seed); K = np.fft.fftfreq(N, 1 / N); kx, ky = K[None, :], K[:, None]; k2 = kx**2 + ky**2; ik2 = np.where(k2 > 0, 1 / np.where(k2 > 0, k2, 1), 0)
    msk = 1. * ((np.abs(kx) < N / 3) & (np.abs(ky) < N / 3)); ring = (np.abs(np.sqrt(k2) - kf) < 1) & (np.abs(kx) > 0); hyp = np.exp(-dt * (r + 2e-9 * k2**3 * (128 / N)**6 * 20))
    Y = np.arange(N) * L / N - L / 2; band = np.exp(-(Y / .7)**2)[:, None]; q = np.zeros((N, N), complex); F = 0; ph = np.exp(-dt / .5); acc = np.zeros(N); uva = np.zeros(N); m = 0
    f, F2 = np.fft.ifft2, np.fft.fft2
    def rhs(q):
        ps = -q * ik2; u, v = f(-1j * ky * ps).real, f(1j * kx * ps).real; zx, zy = f(1j * kx * q).real, f(1j * ky * q).real
        return -msk * F2(u * zx + v * zy + b * v), u, v
    for i in range(int(T / dt)):
        F = ph * F + np.sqrt(1 - ph**2) * ring * F2(rng.standard_normal((N, N))); s = f(F).real * band; s = s / 1.0; s -= s.mean(1, keepdims=True); S = msk * F2(s) * amp
        k1, u, v = rhs(q); q1 = (q + dt * (k1 + S)) * hyp; k2_, *_ = rhs(q1); q = (q + dt / 2 * (k1 + S)) * hyp + dt / 2 * (k2_ + S)
        if i * dt > T / 2: acc += u.mean(1); uva += ((u - u.mean(1, keepdims=True)) * v).mean(1); m += 1
    ps = -q * ik2; return Y, acc / m, uva / m, f(q).real, r
if __name__ == "__main__":
    import time; t = time.time(); Y, Um, UV, Z, r = nonlinear(); print("nonlinear run %.0f s; U max %.2f at y=%.2f, min %.2f; drag balance error %.2f; peak u'v' at y<0 %.3f, y>0 %.3f" % (time.time() - t, Um.max(), Y[Um.argmax()], Um.min(), np.max(np.abs(r * Um + np.gradient(UV, Y))) / np.max(np.abs(r * Um)), UV[Y < 0].max(), UV[Y > 0].min()))
    fig, ax = plt.subplots(1, 3, figsize=(14, 4.5))
    a = ax[0]; ps, uv, vz, g = res[4.]; x = np.linspace(0, 2 * np.pi / kk, 200); F = np.real(ps[:, None] * np.exp(1j * kk * x)); m = np.abs(F).max()
    a.contour(x / 1e6, y / 1e6, F / m, levels=np.arange(-.9, 1, .2), colors=INK, linewidths=1); a.axhspan(-.4, .4, color=ORANGE, alpha=.18, lw=0); a.set_ylim(-4, 4); a.set_xlabel("distance east (1000 km)"); a.set_ylabel("distance north (1000 km)"); a.set_title("(a) stirred wave: tilted troughs")
    a = ax[1]
    for (c, (ps, uv, vz, g)), co in zip(res.items(), (BLUE, ORANGE)): n = np.max(np.abs(uv)); a.plot(uv / n, y / 1e6, color=co, label="flux $\\overline{u'v'}$, c = %g m s$^{-1}$" % c); a.plot(vz / np.abs(vz).max(), y / 1e6, color=co, ls="--", lw=1.4, label="push on the mean wind")
    a.axvline(0, color=MUTED, lw=.8); a.set_ylim(-4, 4); a.set_xlim(-1.1, 1.9); a.set_xlabel("scaled"); a.legend(fontsize=8, loc="upper right"); a.set_title("(b) momentum flows to the spoon")
    a = ax[2]; m = np.abs(Z).max() * .6; a.pcolormesh(np.arange(len(Y)) * (Y[1] - Y[0]), Y, Z, cmap="RdBu_r", vmin=-m, vmax=m, alpha=.75, shading="auto"); a.grid(False); a.set_xlabel("east"); a.set_ylabel("north"); a.set_title("(c) nonlinear: a jet appears")
    b = a.twiny(); b.plot(Um, Y, color=INK, lw=2.4); b.axvline(0, color=INK, lw=.8, ls=":"); b.set_xlim(-abs(Um).max() * 2.2, abs(Um).max() * 2.2); b.set_xticks([]); b.grid(False)
    fig.tight_layout(); save(fig, "fig_gc07_momentum")
