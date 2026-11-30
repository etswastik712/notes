"""Rebuild the quantitative figures for the QFT, NPP, GR and prerequisite notes."""

from figlib import AQUA, BLUE, INK, MUTED, ORANGE, VIOLET, np, plt, save


def plot(name, x, curves, xlabel, ylabel, *, ylim=None, guides=(), legend=None):
    fig, ax = plt.subplots(figsize=(6.5, 3.5), layout="constrained")
    for y, label, color in curves:
        ax.plot(x, y, label=label, color=color)
    for value, label in guides:
        ax.axvline(value, color=MUTED, lw=0.8, ls=":")
        ax.text(value, 0.96, f" {label}", transform=ax.get_xaxis_transform(),
                ha="left", va="top", color=MUTED)
    ax.set(xlabel=xlabel, ylabel=ylabel, ylim=ylim)
    if any(label for _, label, _ in curves):
        ax.legend(loc=legend or "best")
    save(fig, name)


def line_levels(name, values, labels, ylabel):
    fig, ax = plt.subplots(figsize=(6.5, 3.1), layout="constrained")
    for i, levels in enumerate(values):
        for level in levels:
            ax.hlines(level, i - 0.24, i + 0.24, color=(BLUE, ORANGE, AQUA)[i], linewidth=2.5)
    ax.set(xticks=np.arange(len(labels)), xticklabels=labels, ylabel=ylabel)
    ax.set_xlim(-0.4, len(labels) - 0.6)
    ax.grid(axis="x", visible=False)
    save(fig, name)


def qft():
    x = np.linspace(0, np.pi, 401)
    plot("fig_qf01_dispersion", x, [(x, "Continuum", ORANGE), (2*np.sin(x/2), "Chain", BLUE)],
         r"Dimensionless wavenumber $ka$", r"Scaled frequency $\omega a/c_s$")
    k = np.linspace(0, 4, 401)
    plot("fig_qf02_modes", k, [(np.hypot(k, 2), r"$m=2$ eV", BLUE), (k, "Massless", ORANGE)],
         "Momentum (eV)", "Mode energy (eV)")

    fig = plt.figure(figsize=(6.2, 3.5), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    z = np.linspace(0, 4*np.pi, 501)
    ax.plot(z, np.sin(z), np.zeros_like(z), color=BLUE, label=r"Electric $E_x$")
    ax.plot(z, np.zeros_like(z), np.sin(z), color=ORANGE, label=r"Magnetic $cB_y$")
    ax.set(xlabel="Propagation coordinate", ylabel="Electric axis", zlabel="Magnetic axis",
           yticks=[-1, 0, 1], zticks=[-1, 0, 1])
    ax.set_box_aspect((2.2, 1, 1))
    ax.legend(loc="upper right")
    save(fig, "fig_qf03_polarisation")

    line_levels("fig_qf04_fock", [[0, 2, 4, 6], [0, 5, 10, 15]],
                [r"Mode with $\omega=2$", r"Mode with $\omega=5$"], "Excitation energy")
    line_levels("fig_qf05_occupation", [[0, 1, 2, 3], [0, 1]],
                ["One bosonic mode (continues)", "One fermionic state"], "Allowed occupation")
    z = np.linspace(-1, 1, 401)
    plot("fig_qf06_qed", z, [(1 + z*z, "", BLUE)], r"$\cos\theta$", r"Angular factor $1+\cos^2\theta$")
    t = np.linspace(-4, 4, 401)
    plot("fig_qf07_saddle", t, [(np.tanh(t), "", VIOLET)], "Scaled Euclidean time", "Scaled position")
    k = np.geomspace(0.05, 30, 401)
    fig, ax = plt.subplots(figsize=(6.5, 3.5), layout="constrained")
    ax.loglog(k, k**3/(1+k*k)**2, color=BLUE, label=r"$k^3/(1+k^2)^2$")
    ax.loglog(k[k > 3], 1/k[k > 3], color=ORANGE, ls="--", label=r"$1/k$ tail")
    ax.set(xlabel="Loop momentum in mass units", ylabel="Radial integrand (scaled)")
    ax.legend()
    save(fig, "fig_qf08_loop")
    t = np.linspace(0, 2.1, 401)
    plot("fig_qf09_flow", t, [(np.exp(t), r"Relevant ($y=1$)", BLUE),
                              (np.exp(-t), r"Irrelevant ($y=-1$)", ORANGE)],
         r"Coarse-graining $\ln b$", "Relative deviation from fixed point")

    fig, ax = plt.subplots(figsize=(5.6, 3.3), layout="constrained")
    vertices = [(0,0), (1,0), (1,1), (0,1)]
    for i, (x, y) in enumerate(vertices):
        u, v = vertices[(i+1)%4]
        ax.annotate("", xy=(u, v), xytext=(x, y),
                    arrowprops={"arrowstyle": "->", "lw": 2, "color": (BLUE if i%2==0 else ORANGE)})
    ax.text(0.5, -0.14, r"$+x$ transport", ha="center", color=BLUE)
    ax.text(1.08, 0.5, r"$+y$ transport", va="center", color=ORANGE)
    ax.text(0.5, 0.5, "Loop measures\ncurvature", ha="center", va="center", color=INK)
    ax.set(xlim=(-0.22, 1.55), ylim=(-0.25, 1.22), aspect="equal")
    ax.axis("off")
    save(fig, "fig_qf10_commutator")
    scale = np.geomspace(1, 200, 401)
    fig, ax = plt.subplots(figsize=(6.5, 3.5), layout="constrained")
    ax.semilogx(scale, 4*np.pi/((23/3)*np.log((scale/0.2)**2)), color=BLUE)
    ax.axvspan(1, 5, color=ORANGE, alpha=0.14, label="Fixed five-flavour model unreliable here")
    ax.scatter([10, 100], 4*np.pi/((23/3)*np.log((np.array([10, 100])/0.2)**2)), color=BLUE, zorder=2)
    ax.set(xlabel="Scale (GeV)", ylabel=r"One-loop $\alpha_s$ (illustrative)")
    ax.legend()
    save(fig, "fig_qf11_running")
    f = np.linspace(-1.5, 1.5, 401)
    plot("fig_qf12_higgs", f, [((f*f-1)**2, "Radial slice", VIOLET)],
         "Real field component / vacuum radius", "Potential above minimum (scaled)")
    x = np.linspace(-4, 4, 401)
    plot("fig_qf13_kink", x, [(np.tanh(x), "Kink", BLUE), (-np.tanh(x), "Antikink", ORANGE)],
         "Position in inverse-width units", "Field / vacuum magnitude")
    z = np.linspace(0, 0.96, 401)
    plot("fig_qf14_split", z, [((4/3)*(1+z*z)/(1-z), "", BLUE)],
         "Outgoing quark's momentum fraction z", "Real quark splitting kernel")


def nuclear_particle():
    k = np.linspace(0, 3000, 401)
    m = 938.27
    plot("fig_np01_threshold", k, [(2*(m+k), "Two opposing beams", BLUE),
        (np.sqrt(4*m*m+2*m*k), "Fixed target", ORANGE)], "Kinetic energy per moving beam particle (MeV)",
        "Centre-of-momentum energy (MeV)")
    A = np.linspace(6, 260, 501)
    Z = A/(2+0.71*A**(2/3)/46)
    def binding(z):
        return (15.8*A-18.3*A**(2/3)-0.71*z*(z-1)/A**(1/3)-23*(A-2*z)**2/A)/A
    plot("fig_np02_binding", A, [(binding(Z), r"Near smooth optimum $Z_\star$", BLUE),
         (binding(A/2), r"Equal $N$ and $Z$", ORANGE)], "Mass number A", "Model binding per nucleon (MeV)")
    t = np.linspace(0, 5, 401)
    plot("fig_np03_decay", t, [(2**(-t), "Parent", BLUE), (0.3*(1-2**(-t)), "Stable daughter in 30% branch", ORANGE)],
         "Elapsed time / half-life", "Population / initial parent population")
    q = np.linspace(0.001, 10, 501)
    sphere = 3*(np.sin(q)-q*np.cos(q))/q**3
    plot("fig_np04_form", q, [(sphere**2, "Uniform sphere", BLUE), (np.ones_like(q), "Point target", ORANGE)],
         r"Resolution variable $qR$", r"Squared form factor $|F|^2$")

    fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
    states = [(.5, 0, "p"), (-.5, 0, "n"), (-1, -1, "Σ−"), (0, -1, "Σ⁰"),
              (1, -1, "Σ+"), (0, -1, "Λ⁰"), (-.5, -2, "Ξ−"), (.5, -2, "Ξ⁰")]
    for x, y, name in states:
        ax.scatter(x, y, color=BLUE, s=35)
        offset = (0, -18) if name == "Λ⁰" else (0, 10)
        ax.annotate(name, (x, y), xytext=offset, textcoords="offset points", ha="center", color=INK)
    ax.set(xlim=(-1.45, 1.45), ylim=(-2.35, 0.4), yticks=[-2,-1,0],
           xlabel="Isospin projection", ylabel="Strangeness")
    save(fig, "fig_np05_flavour")
    e = np.linspace(2.1, 18, 501)
    r = np.select([e < 3, e < 10], [2, 10/3], default=11/3)
    plot("fig_np06_r", e, [(r, "Three to five accessible flavours", BLUE)],
         "Centre-of-momentum energy (GeV, schematic thresholds)", r"Leading $R_{\mathrm{had}}$", ylim=(1.5, 4.1))
    z = np.linspace(0, 1500, 501)
    plot("fig_np07_oscillation", z, [(np.sin(1.267*0.0025*z)**2, "Maximal two-flavour mixing", BLUE)],
         "Baseline / energy (km/GeV)", "Transition probability", ylim=(0, 1.07))
    m = np.linspace(110, 140, 401)
    b = 20*np.exp(-(m-110)/23)
    plot("fig_np08_peak", m, [(b+10*np.exp(-0.5*((m-125)/1.5)**2), "Signal plus background", BLUE),
           (b, "Background", ORANGE)], "Reconstructed mass (GeV)", "Illustrative event density")
    e = np.linspace(0.4, 13, 501)
    thermal = np.exp(-e)
    barrier = np.exp(-np.sqrt(500/e))
    combined = thermal * barrier
    plot("fig_np09_window", e, [(thermal/thermal.max(), "Thermal factor", ORANGE),
          (barrier/barrier.max(), "Penetration factor", AQUA), (combined/combined.max(), "Product", BLUE)],
         "Energy (keV)", "Each curve scaled to its own maximum", guides=[(5, "Peak")])


def gravitation():
    x, y = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(-1, 1, 7))
    fig, ax = plt.subplots(figsize=(5.8, 4.0), layout="constrained")
    ax.quiver(x, y, 2*x, -y, color=BLUE, angles="xy", scale_units="xy", scale=9)
    ax.scatter([0], [0], color=ORANGE, label="Falling reference")
    ax.set(xlim=(-1.35, 1.35), ylim=(-1.3, 1.3), aspect="equal", xlabel="Radial separation (scaled)",
           ylabel="Transverse separation (scaled)")
    ax.legend(loc="upper left")
    save(fig, "fig_gr01_tides")
    fig, ax = plt.subplots(figsize=(5.8, 4.4), layout="constrained")
    x = np.linspace(-5, 5, 401)
    ax.fill_between(x, abs(x), 5, color=BLUE, alpha=0.13)
    ax.fill_between(x, -5, -abs(x), color=VIOLET, alpha=0.13)
    ax.plot(x, x, color=MUTED, ls="--")
    ax.plot(x, -x, color=MUTED, ls="--")
    t = np.linspace(0, 5, 201)
    ax.plot(.6*t, t, color=ORANGE, label="Traveller at 0.6c")
    ax.set(xlim=(-5, 5), ylim=(-5, 5), aspect="equal", xlabel="Position (light-seconds)", ylabel="Coordinate time (s)")
    ax.legend(loc="lower right")
    save(fig, "fig_gr02_cones")
    s = np.linspace(0, np.pi/2, 501)
    plot("fig_gr03_geodesics", s, [(np.cos(s), "Meridians on a sphere", BLUE), (np.ones_like(s), "Flat parallel lines", ORANGE)],
         r"Distance from equator / sphere radius $s/R$", "Separation / initial separation", ylim=(0, 1.13))
    r = np.linspace(10, 80, 401)
    plot("fig_gr04_weakfield", r, [(np.sqrt(1-2/r), "Schwarzschild lapse", BLUE), (1-1/r, "Weak-field lapse", ORANGE)],
         r"Areal radius $r/M$", "Stationary clock rate relative to infinity")
    r = np.linspace(2.8, 18, 501)
    plot("fig_gr05_orbit", r, [((1-2/r)*(1+l*l/r**2), label, color) for l,label,color in
         [(3.25,r"$\ell=3.25M$",AQUA),(np.sqrt(12),r"$\ell=\sqrt{12}M$",BLUE),(3.8,r"$\ell=3.8M$",ORANGE)]],
         r"Areal radius $r/M$", "Timelike effective potential", guides=[(6, "ISCO")], legend="lower right")
    t = np.linspace(0.03, 1.35, 501)
    plot("fig_gr06_expansion", t, [(t**.5, "Radiation", BLUE), (t**(2/3), "Matter", ORANGE), (np.exp(t-1), "de Sitter", VIOLET)],
         r"Normalised time $t/t_0$", r"Scale factor $a/a_0$")
    fig, ax = plt.subplots(figsize=(5.8, 3.8), layout="constrained")
    th = np.linspace(0, 2*np.pi, 401)
    ax.plot(np.cos(th), np.sin(th), color=MUTED, ls=":", label="Initial ring")
    ax.plot(1.12*np.cos(th), 0.88*np.sin(th), color=BLUE, label="Positive phase")
    ax.plot(0.88*np.cos(th), 1.12*np.sin(th), color=ORANGE, label="Opposite phase")
    ax.set(xlabel="Transverse x (scaled)", ylabel="Transverse y (scaled)", aspect="equal")
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1))
    save(fig, "fig_gr07_strain")
    th = np.linspace(0, 180, 401)
    plot("fig_gr08_horizons", th, [(1+np.sqrt(1-0.8**2*np.cos(np.deg2rad(th))**2), "Outer static limit", ORANGE),
          (np.full_like(th, 1.6), "Outer horizon", BLUE)], "Polar angle (degrees)", "Boyer–Lindquist r / M")
    time = np.linspace(-4, 4, 401)
    fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
    ax.plot(abs(time), time, color=MUTED, ls="--", label="Null boundaries")
    for rho, color in [(1, BLUE), (2, ORANGE)]:
        ax.plot(np.hypot(time, rho), time, color=color, label=fr"Observer $\rho={rho}$")
    ax.set(xlabel="Minkowski spatial coordinate", ylabel="Minkowski time coordinate", aspect="equal")
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1))
    save(fig, "fig_gr09_rindler")


def prerequisites():
    fig, ax = plt.subplots(figsize=(6, 2.9), layout="constrained")
    ax.barh(["Singlet", "Adjoint"], [1,8], color=[BLUE,ORANGE], height=0.45)
    ax.bar_label(ax.containers[0], padding=5)
    ax.set(xlim=(0,9), xlabel="Representation dimension", xticks=range(0,9,2))
    save(fig, "fig_gt11_colour")
    r = np.linspace(0.6, 5, 401)
    plot("fig_dm19_curvature", r, [(1/r**2, "Sphere with radius R", BLUE), (0*r, "Flat plane", ORANGE)],
         "Comparison radius R (m)", r"Gaussian curvature ($\mathrm{m}^{-2}$)")
    p = np.linspace(-8, 8, 401)
    plot("fig_qm14_branches", p, [(np.hypot(p, 3), "Positive frequency", BLUE), (-np.hypot(p, 3), "Negative frequency", ORANGE)],
         "Momentum (model units)", "Energy eigenvalue of free Dirac Hamiltonian")
    line_levels("fig_qm15_spin", [[-1,0,1], [0]], ["Triplet J=1", "Singlet J=0"], "Magnetic quantum number")


if __name__ == "__main__":
    qft()
    nuclear_particle()
    gravitation()
    prerequisites()
