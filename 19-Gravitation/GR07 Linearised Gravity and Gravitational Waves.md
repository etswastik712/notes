---
title: "GR07 Linearised Gravity and Gravitational Waves"
subject: gravitation
type: chapter
chapter: 7
part: "III · GR II"
depth: "GR II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR04 Einstein Equation and the Newtonian Limit]]","[[GR03 Geodesics Curvature and Geodesic Deviation]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR07 Linearised Gravity and Gravitational Waves

◀ [[GR06 FLRW Geometry and Cosmological Expansion]] · [[Gravitation - Course Map]] · [[GR08 Horizons Kerr Geometry and Compact Stars]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Linearisation, coordinate gauge, transverse-traceless waves, strain, quadrupole radiation and energy flux.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A small dimensionless perturbation $h_{\mu\nu}$ changes the metric from Minkowski space. Coordinate changes also alter its components.
> - Require an observable effect on separated free masses, then determine which components describe polarisation and which just reflect the coordinate choice.

> [!key] After this chapter you can
> - Derive the wave equation for a weak metric perturbation.
> - Compute how a plus polarisation deforms free test masses.

> [!definition] Definition · Strain and chirp
> Strain is the fractional relative length response to a passing gravitational wave. The chirp measures the change of the wave frequency as the binary evolves.

> [!assumption] Assumption · Linear and far-zone limits
> Linearise the metric for wave propagation. To obtain the leading quadrupole emission and chirp, also assume a distant observer and a slowly moving, approximately circular source.

## Expand about flat spacetime

<span class="scope-extra-book">extra · book</span> *Schutz ch. 9; Carroll §6*

> [!derivation] Derivation
> **1.** Set $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$, $|h|\ll1$, and $\eta=(-+++)$.
>
> - To first order the connection is made of derivatives of $h$, and its quadratic terms in the Ricci tensor drop.
> - Define $\bar h_{\mu\nu}=h_{\mu\nu}-\eta_{\mu\nu}h/2$. An infinitesimal coordinate change generates $h_{\mu\nu}\mapsto h_{\mu\nu}-\partial_\mu\xi_\nu-\partial_\nu\xi_\mu$.
>
> **2.** Choose $\partial_\mu\bar h^{\mu\nu}=0$ by solving a wave equation for $\xi$.
>
> Direct insertion into the linearised Ricci tensor then gives
>
> $$
> G^{(1)}_{\mu\nu}=-\tfrac12\Box\bar h_{\mu\nu}.
> $$
>
> **3.** The field equation is
> $$
> \Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}/c^4,\qquad
> \Box=-c^{-2}\partial_t^2+\nabla^2.
> $$
> In vacuum its plane waves travel at $c$. Further gauge choice for a free plane wave puts it in transverse-traceless (TT) form with two physical polarisations.
>
> **4.** For propagation in $z$ the spatial transverse block is $\left(\begin{smallmatrix}h_+&h_\times\\h_\times&-h_+\end{smallmatrix}\right)$.

### Expose the linear terms and the freedom that removes the others

To find the inverse, write $g^{\mu\nu}=\eta^{\mu\nu}+k^{\mu\nu}$ and impose the defining equation. Keep first powers of each perturbation:
$$
\begin{aligned}
\delta^\mu_\nu&=(\eta^{\mu\alpha}+k^{\mu\alpha})(\eta_{\alpha\nu}+h_{\alpha\nu})\\
&=\delta^\mu_\nu+h^\mu{}_\nu+k^\mu{}_\nu+O(h^2),\\
k^\mu{}_\nu&=-h^\mu{}_\nu
\quad\Longrightarrow\quad g^{\mu\nu}=\eta^{\mu\nu}-h^{\mu\nu}+O(h^2).
\end{aligned}
$$
Indices on the perturbation here are raised with the background metric. Insert it into the connection formula and neglect products of small quantities:
$$
\Gamma^{(1)\rho}_{\mu\nu}
=\tfrac12(\partial_\mu h^\rho{}_\nu+\partial_\nu h^\rho{}_\mu-\partial^\rho h_{\mu\nu}).
$$
- Use $R^{(1)}_{\mu\nu}=\partial_\rho\Gamma^{(1)\rho}_{\nu\mu}-\partial_\nu\Gamma^{(1)\rho}_{\rho\mu}$.
- The result is half the sum of $\partial_\rho\partial_\mu h^\rho{}_\nu$, $\partial_\rho\partial_\nu h^\rho{}_\mu$, $-\Box h_{\mu\nu}$ and $-\partial_\mu\partial_\nu h$.
- In the trace-reversed harmonic condition, $\partial_\rho h^\rho{}_\nu=\partial_\nu h/2$; the three trace-derivative pieces cancel.
- Subtract half the trace to obtain the wave equation for $\bar h$.
- Under a coordinate displacement, $\partial^\mu\bar h_{\mu\nu}$ changes by $-\Box\xi_\nu$, so a residual transformation can preserve the condition when $\Box\xi_\nu=0$.

> [!intuition] Keep the small deformation and change the grid
> - Two descriptions of a flat spacetime can display different small changes in metric components because the grid moved.
> - A physical wave survives the residual coordinate freedom in its tidal effect on separated bodies. TT gauge makes that surviving pattern especially easy to see.

## Detect strain through relative motion

<span class="scope-extra-book">extra · book</span> *Schutz ch. 9; Carroll §6*

- For a short baseline in direction $\mathbf n$, $L^2\simeq(\delta_{ij}+h_{ij}^{\rm TT})L_0^2n^i n^j$, and $\Delta L/L_0\simeq h_{ij}^{\rm TT}n^i n^j/2$.
- Geodesic deviation gives the same strain response for free mirrors. In an interferometer the light travel time along two arms changes differently.
- The simplified expression assumes arm length short compared with the wavelength and a suitable wave orientation.

> [!intuition] A ring becomes an ellipse whose axes swap
> The plus mode stretches one transverse direction while squeezing its perpendicular partner. Half a cycle later those roles reverse. The cross mode rotates this pattern by $45^\circ$.

> [!example] Arm-length response · 🔵 Extra beyond
> For $h_+=10^{-21}$ and orthogonal arms of length $4\,\mathrm{km}$ aligned with the axes, one arm length grows by $2\times10^{-18}\,\mathrm m$ and the other falls by the same amount at maximum. The differential change is $4\times10^{-18}\,\mathrm m$.

### Rotate a baseline to test polarisation

> [!derivation] Derivation
> **1.** For transverse unit vector $\mathbf n=(\cos\theta,\sin\theta,0)$, contract $h_{ij}^{\rm TT}n^in^j=h_+\cos2\theta+h_\times\sin2\theta$. A perpendicular arm has the negative of this response.
>
> **2.** At $45^\circ$ a plus-only wave gives no leading strain in those two arms, while a cross-only wave has maximal response.
>
> **3.** This relation follows from the tensor nature of the perturbation rather than from a single transverse displacement. A real detector needs its antenna orientation, baseline length and signal wavelength in the model.

> [!example] Use the angle as a calibration check · 🔵 Extra beyond
> For plus-only strain $10^{-21}$ and arms rotated $30^\circ$ about the propagation axis, $\cos60^\circ=1/2$. Their ideal differential length signal with $4$ km arms is $2\times10^{-18}$ m, half the aligned result.

## Source motion and energy

<span class="scope-extra-book">extra · book</span> *Schutz ch. 9; Carroll §6*

For a slow compact source in the far zone, $\bar h$ is set by the retarded integral of $T_{\mu\nu}$. Stress conservation converts the integral over spatial stresses to one half the second time derivative of the mass quadrupole. After transverse-traceless projection,
$$
h_{ij}^{\rm TT}\simeq\frac{2G}{c^4r}\ddot I_{ij}^{\rm TT}(t-r/c),\qquad
P_{\rm GW}\simeq\frac{G}{5c^5}\langle\dddot I_{ij}\dddot I_{ij}\rangle
$$
- for trace-free $I_{ij}$. The local energy density of the gravitational field is coordinate dependent.
- The averaged far-zone flux from rapidly varying small waves and the associated radiated power are meaningful under the conditions used to derive them.

> [!example] A binary frequency check · 🔵 Extra beyond
> In a circular orbit the quadrupole has the same shape after half a revolution, so $f_{\rm GW}=2f_{\rm orb}$ at leading order. A $20\,\mathrm{ms}$ orbital period gives $f_{\rm orb}=50\,\mathrm{Hz}$ and $f_{\rm GW}=100\,\mathrm{Hz}$.


![[fig_gr07_strain.png|650]]
*A plus-polarised wave produces opposite fractional displacements along the two transverse axes.*

### Why the quadrupole starts at two time derivatives

> [!proposition] A conserved localised source and its second moment
> For symmetric, locally conserved stress–energy in flat coordinates with $x^0=ct$, define $I_{ij}=\int (T^{00}/c^2)x_ix_j\,d^3x$. Assume surface flux terms vanish at the integration boundary. The identity to prove is $\ddot I_{ij}=2\int T^{ij}\,d^3x$.

> [!derivation]+ Integrate each divergence once
> **1. Move the energy divergence onto the coordinates.** From $\partial_\mu T^{\mu0}=0$ we have $\partial_t T^{00}=-c\partial_kT^{k0}$. Integrate by parts. The boundary term contains $x_ix_jT^{k0}$ and vanishes by the source assumption.
> $$
> \begin{aligned}
> \dot I_{ij}&=-\frac1c\int x_ix_j\,\partial_k T^{k0}\,d^3x\\
> &=\frac1c\int T^{k0}(\delta_{ki}x_j+x_i\delta_{kj})\,d^3x
> =\frac1c\int (T^{i0}x_j+T^{j0}x_i)\,d^3x .
> \end{aligned}
> $$
> **2. Apply momentum conservation.** Symmetry gives $T^{i0}=T^{0i}$ and the spatial conservation equations give $\partial_tT^{0i}=-c\partial_kT^{ki}$. Repeat the integration by parts:
> $$
> \begin{aligned}
> \ddot I_{ij}&=-\int(x_j\partial_kT^{ki}+x_i\partial_kT^{kj})\,d^3x\\
> &=\int(\delta_{kj}T^{ki}+\delta_{ki}T^{kj})\,d^3x\\
> &=\int(T^{ji}+T^{ij})\,d^3x=2\int T^{ij}\,d^3x .
> \end{aligned}
> $$
> **3. See why lower moments drop out.** For $M=\int T^{00}/c^2\,d^3x$ the first integration differentiates a constant, hence $\dot M=0$. For $D_i=\int(T^{00}/c^2)x_i\,d^3x$ it differentiates one power of $x_i$, so
>
> $$
> \dot D_i=\int T^{0i}/c\,d^3x=P_i.
> $$
>
> The second integration then gives $\ddot D_i=\dot P_i=0$.
>
> In the slow-source far-zone solution the transverse-traceless projection keeps the radiating part of $\ddot I_{ij}$. This is how a time-varying mass quadrupole enters the leading strain.

> [!pitfall] Radiated power is a far-zone result with a validity regime
> - The lowest quadrupole approximation uses slow source motion and a distance large compared with source size and relevant wavelengths.
> - Close to compact mergers higher orders or numerical relativity can be essential. The simple strain formula still explains what a far-zone interferometer measures in its small-detector limit.

> [!connection] A wave is a changing tidal field
> [[GR03 Geodesics Curvature and Geodesic Deviation]] relates curvature to separation. [[GR04 Einstein Equation and the Newtonian Limit]] supplies the stress–energy source that is linearised here. [[QF03 Noether Currents and the Electromagnetic Field]] is a useful comparison for constrained wave polarisations.

## Convert curvature to a model strain and check dimensions

<span class="scope-extra-book">extra · book</span> *Schutz §§9.2–9.5; Carroll §6*

- For a TT wave on flat spacetime, the spatially transverse perturbation has $h_{0\mu}=0$. In the linearised Riemann tensor the electric tidal entry is $R^i{}_{0j0}=-\ddot h^i{}_j/(2c^2)$ for $x^0=ct$.
- Inserting into the local geodesic deviation equation gives $\ddot\xi^i\simeq\ddot h^i{}_j\xi_0^j/2$ to leading order in strain.
- Integrating with matching initial conditions gives the same fractional displacement as the metric-length argument.
- One approach uses the measured curvature of a local free-fall frame. The other uses the proper separation of fixed-coordinate endpoints in TT gauge.

### A circular binary explains the twice-orbital frequency

- In its centre-of-mass frame, the trace-free quadrupole is $I_{ij}=\mu(x_ix_j-r^2\delta_{ij}/3)$ for relative orbit vector $\mathbf x=r(\cos\omega t,\sin\omega t,0)$ and reduced mass $\mu$.
- The constant part of $x_ix_j$ drops under differentiation. In the plane, $I_{xx}-I_{yy}=\mu r^2\cos2\omega t$ and $2I_{xy}=\mu r^2\sin2\omega t$.
- A face-on distant observer has plus strain $h_+=G(\ddot I_{xx}-\ddot I_{yy})/(c^4D)$ and cross strain $h_\times=2G\ddot I_{xy}/(c^4D)$, up to orientation signs.
- The scale is $4G\mu r^2\omega^2/(c^4D)$. The factor $\mu r^2\omega^2$ has energy units, so its product with $G/(c^4D)$ is dimensionless as required.

> [!intuition] The mass picture repeats twice per revolution
> - Rotate a binary by half a turn. Its quadrupole pattern is already the same even though individual masses have moved.
> - The radiation frequency tracks the rotating quadrupole, not which individual star is at a particular angle.

### Derive the chirp of a circular binary from energy balance

<span class="scope-extra-book">extra · book</span> *Leading weak-field waveform · source-frame masses and frequencies*

> [!proposition] Proposition · Leading chirp of a circular binary
> For a slow circular inspiral, orbital energy balance and quadrupole power determine the rate of increase of the gravitational-wave frequency.

> [!intuition] What can a recording determine by timing alone?
> - The leading sweep measures a combination of masses even without knowing the distance or the strain calibration.
> - Different mass pairs can share that chirp mass. Amplitude, higher-order phasing and other observations provide different information.

> [!derivation]+ Derivation · Leading chirp of a circular binary
>
> **1. Determine the circular-orbit energy.**
>
> - Why should the pitch rise as a system *loses* energy? Let $M=m_1+m_2$, $\mu=m_1m_2/M$, and $r$ be the separation.
> - For a slow circular orbit $\Omega^2=GM/r^3$ and $E=-G\mu M/(2r)$. The kinetic part supplies half the magnitude of the negative potential energy.
> - Removing energy makes the bound orbit smaller, and a smaller circular orbit is faster.
>
> **2. Compute the varying quadrupole components.**
>
> - To find the rate, the trace-free quadrupole of the relative motion is $I_{ij}=\mu(x_ix_j-\delta_{ij}r^2/3)$. Put $x=r\cos\Omega t$, $y=r\sin\Omega t$.
> - The varying entries are $I_{xx}=-I_{yy}=(\mu r^2/2)\cos2\Omega t$ up to constants, and $I_{xy}=I_{yx}=(\mu r^2/2)\sin2\Omega t$.
>
> **3. Evaluate the power emitted per orbit.**
>
> - Take three derivatives. Each multiplies the amplitude by $2\Omega$. Squaring and adding the four entries cancels the phase because $\sin^2+\cos^2=1$.
> - Thus
>
>   $$
>   \dddot I_{ij}\dddot I_{ij}=32\mu^2r^4\Omega^6.
>   $$
> - The quadrupole law above gives $P=32G\mu^2r^4\Omega^6/(5c^5)$.
>
> **4. Relate energy loss to the frequency sweep.**
>
> Eliminate $r$ in both $E$ and $P$ using Kepler's law. The energy becomes $-\mu(GM)^{2/3}\Omega^{2/3}/2$. Its derivative with respect to $\Omega$ is negative. Using $(dE/d\Omega)\dot\Omega=-P$ yields
> $$
> \dot f=\frac{96}{5}\pi^{8/3}
> \left(\frac{G\mathcal M}{c^3}\right)^{5/3} f^{11/3},
> \qquad f=\frac{\Omega}{\pi},\quad
> \mathcal M=\mu^{3/5}M^{2/5}.
> $$
> - Here $f$ is the wave frequency in cycles per second: the quadrupole repeats twice per orbit. The combination $G\mathcal M/c^3$ is a time, so the right side has units $\mathrm{s}^{-2}$.
> - A frequency increase by a factor of two at fixed masses raises $\dot f$ by $2^{11/3}\simeq12.7$.

> [!derivation] Derivation
> **1.** This calculation assumes slow motion, negligible eccentricity and an orbit evolving little over one cycle.
>
> **2.** The quadrupole flux prefactor uses the averaged wave energy from the second-order Einstein equations. Fully relativistic merger and ringdown waveforms are outside this approximation.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Metric perturbation"] --> B
  B["Gauge and wave equation"] --> C
  C["Physical polarisations"] --> D["Strain and radiation"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Two physical tensor polarisations shear separated test masses. Conserved total mass and momentum remove leading monopole and dipole radiation.
> - The quadrupole provides the leading slow-source signal.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Why does zero coordinate displacement in TT gauge allow a nonzero strain?
2. What does a time-independent quadrupole radiate at leading order?

> [!solution]- Solutions
> 1. The spatial metric changes the proper length between the coordinate positions.
> 2. Nothing, since its time derivatives vanish.

### Guided problem · Infer an orientation effect from two measurements

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A wave arrives normal to the plane of two ideal orthogonal short-arm interferometers. The first is aligned with reference axes and sees differential strain $4\times10^{-22}$.
- The second is rotated by $45^\circ$ and sees $-2\times10^{-22}$ at the same phase. Infer the two polarisation components under this toy model.

> [!solution]- Worked solution
> 1. The two arms of one detector differ in orientation by $\pi/2$, so their changes have opposite sign at leading order. The differential change divided by the arm length is $h_+\cos2\theta+h_\times\sin2\theta$. At $\theta=0$ this reads $h_+$.
> 2. At $\theta=\pi/4$ the cosine term vanishes and the sine is one. That reads $h_\times$. Hence $h_+=4\times10^{-22}$ and $h_\times=-2\times10^{-22}$ in the specified reference basis.
> 3. One strain time series gives one linear combination of the polarisations. With unknown direction or unequal transfer functions, the network problem includes more parameters. Calibration, arrival timing and the model relating amplitudes and phase help break degeneracies.
>
> **Final check.** If both instruments were rotated by the same physical angle, their response relative to fixed source axes would change. A simultaneous change of coordinate axes and components leaves each physical response the same.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. What is the response of a short baseline in the transverse plane at $45^\circ$ to the principal axes of a pure plus wave?
2. At fixed wave frequency, double the chirp mass of a slow circular binary. By what factor does the leading frequency derivative change?
3. Can a perfectly spherical time-dependent pulsation of an isolated star radiate a quadrupole wave?

> [!derivation]- Reasoning and checks
> 1. The first-order fractional length change is $\tfrac12h_+(\cos^2\theta-\sin^2\theta)$. At $45^\circ$ it vanishes. Rotating the baseline changes the projection, so zero in this orientation does not imply zero wave.
> 2. $\dot f\propto\mathcal M^{5/3}f^{11/3}$ follows by dividing radiated power by the magnitude of the orbital-energy derivative. At unchanged $f$ the factor is $2^{5/3}\simeq3.17$.
> 3. Angular averaging gives a second moment proportional to $\delta_{ij}$ at all times. Subtracting its trace leaves zero, hence all time derivatives of the trace-free quadrupole are zero. A nonspherical mode can give a signal.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] §§9.1–9.5.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §6, weak fields and gravitational radiation.

