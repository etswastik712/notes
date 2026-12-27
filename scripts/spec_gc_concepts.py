"""Concept notes of the Global Circulation sub-vault (self-study: no scope chips).   .venv/bin/python scripts/spec_gc_concepts.py [--force]"""
import os, sys, glob, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "01-Climate", "Global Circulation and Air-Sea Interaction", "Concepts")
G1, G2, G3 = "GC01 Energy In, Energy Moved, Energy Out", "GC02 The Hadley Cell - Held and Hou's Theory", "GC03 The Real Hadley Cell - Seasons, Eddies and the Edge"
C = []
def c(title, aliases, picture, definition, body, used, related, by="paper"): C.append(dict(title=title, aliases=aliases, picture=picture, definition=definition, body=body, used=used, related=related, by=by))
c("Moist Static Energy", ["MSE", "Dry static energy"],
  "A bank account in three currencies. Warmth is cash, height is a deposit returned on descending, vapour is a cheque that clears when it rains. Rising and raining move money between columns; only radiation and the surface change the total.",
  r"$$m=c_pT+gz+L_vq .$$ Without the vapour term, $s=c_pT+gz$ is the **dry static energy**. In a steady state $\nabla\cdot(\rho\mathbf v\,m)$ equals heating by radiation and surface fluxes alone.",
  r"""**Why $c_pT$ and not $c_vT$.** What is stored is internal energy, but air crossing a boundary also pushes the air ahead of it, adding $p/\rho=R_dT$.

**Why no kinetic energy.** A 30 m s⁻¹ wind holds $450$ J kg⁻¹, as much as 0.45 K of warming.

**Example.** Near-surface tropical air at 300 K with $q=17$ g kg⁻¹ has $m/c_p=300+0+42=342$ K. Dry air at 15 km must be at $342-146=196$ K to match it.

**Pitfall.** In the tropics $m$ aloft exceeds $m$ near the surface only slightly, although $s$ aloft is far larger. See [[Gross Moist Stability]].""", [G1], ["Gross Moist Stability", "Poleward Energy Transport", "Lapse Rate"])
c("Gross Moist Stability", ["GMS"],
  "The lever arm of an overturning cell: how much energy each kilogram exports by going out at the top and coming back at the bottom.",
  r"For an overturning mass flux $V$ carrying energy flux $F$, $\Delta_M=F/V=m_{\rm top}-m_{\rm bottom}$, with $m$ the [[Moist Static Energy]].",
  r"""**Why it is small.** The dry part, about $45\ \mathrm K\times c_p$ (Held 2000, §7), is largely cancelled because the low-level inflow is so moist.

**Why it matters.** If the required export $F$ is fixed, $V=F/\Delta_M$: a smaller $\Delta_M$ means a *stronger* circulation. With $F=1.6$ PW and $V=1.6\times10^{11}$ kg s⁻¹, $\Delta_M/c_p=10$ K.

**Pitfall.** It is not a fixed property of air; it depends on the vertical shape of the flow.""", [G1], ["Moist Static Energy", "Hadley Cell", "Intertropical Convergence Zone"])
c("Bjerknes Compensation", ["Energy transport compensation"],
  "Two porters carry a load whose weight is fixed by the Sun. If one slackens, the other must take more.",
  "If the net radiation at the top of the atmosphere does not change, the total poleward energy transport cannot change, so a change in ocean transport is offset by an opposite change in the atmosphere.",
  r"""**Why.** Total transport is the integral of the net radiation, $F(x)=2\pi a^2\int_{-1}^xN\,\mathrm dx'$, whatever moves it.

**When it fails.** Any response of cloud, ice, water vapour or temperature changes $N$, so real compensation is partial.

**Pitfall.** It concerns zonal-mean totals only. It does not say that regional climates are unaffected.

The idea goes back to Bjerknes (1964), as cited by Armour et al. (2019).""", [G1], ["Poleward Energy Transport", "Atlantic Meridional Overturning Circulation", "Top-of-Atmosphere Radiation Budget"])
c("Polar Amplification", ["Arctic amplification"],
  "Warm the whole planet and the poles warm most.",
  "The tendency of surface warming to be larger at high latitudes than in the global mean.",
  r"""**The transport argument** (Armour et al. 2019). Eddies diffuse [[Moist Static Energy]] down its gradient. By the Clausius–Clapeyron relation the same warming adds more vapour in the warm tropics than near the poles, so the gradient of $m$ steepens and more latent heat is carried poleward. The pole must warm more until the balance is restored.

**It is not the only cause.** Loss of reflecting snow and ice ([[Ice-Albedo Feedback]]) and the trapping of warming near the surface in stable polar air also act.

**Pitfall.** Do not credit one mechanism alone. A moist diffusive model with the same feedback at every latitude amplifies at the poles without any ice; yet full models of an ice-free water planet often show little or no amplification, because their feedbacks damp warming more strongly at the poles than in the tropics (both from Armour et al. 2019, §4).""", [G1], ["Ice-Albedo Feedback", "Water-Vapour Feedback", "Poleward Energy Transport"])
c("Earth's Energy Imbalance", ["EEI", "Energy imbalance"],
  "A bath whose tap runs very slightly faster than its drain. You can hardly see the difference in the flows, but the level tells you.",
  "The difference between absorbed sunlight and emitted infrared radiation at the top of the atmosphere, averaged over the globe and over years.",
  r"""**Size.** About 0.7 (0.5–0.9) W m⁻² (IPCC AR6, Fig. 7.2), against flows of 240 W m⁻². This is 0.36 PW or 11 ZJ per year.

**How it is measured.** By weighing the bath: $358\pm37$ ZJ accumulated in 1971–2018, equal to $0.47\pm0.1$ W m⁻², with $0.87\pm0.12$ W m⁻² in 2010–2018 (von Schuckmann et al. 2020). The ocean took 89 %, land 6 %, melting ice 4 %, the air 1 %.

**Why it matters.** It measures warming still to come: heat already in, not yet shown at the surface.

**Pitfall.** Divided over the whole sphere, not the ocean's area; for the flux into the ocean alone divide by 0.71.""", [G1], ["Ocean Heat Capacity and Seasonal Storage", "Top-of-Atmosphere Radiation Budget", "Radiative Forcing"])
c("Hide's Theorem", ["Hide's constraint"],
  "You cannot be richer than the richest lender. Air borrows angular momentum from the ground; the best lender is the equator.",
  r"In a steady axisymmetric circulation with any down-gradient diffusion, angular momentum has no interior maximum and $M\le\Omega a^2$, so $$u\le u_M=\Omega a\,\frac{\sin^2\varphi}{\cos\varphi}.$$",
  r"""**Proof in two lines.** Around an interior maximum draw a contour of constant $M$. The flow carries no net $M$ across it (net mass flux is zero), but diffusion always carries $M$ outward. So no steady maximum is possible.

**Consequence.** Radiative equilibrium with a temperature falling as $\varphi^2$ from the equator requires westerlies *at* the equator, which are forbidden. An overturning circulation must exist.

**Pitfall.** Waves can carry momentum *up* its gradient. Then equatorial westerlies are possible, as in Jupiter's atmosphere or in the stratosphere's quasi-biennial oscillation.""", [G2], ["Held-Hou Model", "Absolute Angular Momentum of Air", "Hadley Cell"])
c("Held-Hou Model", ["Held–Hou model", "Nearly inviscid axisymmetric Hadley cell"],
  "Two curves of temperature against latitude: the one the Sun wants, and the flat one that angular momentum allows. The cell ends where they meet with equal areas between them.",
  r"With $R=gH\Delta_H/\Omega^2a^2$, the cell edge at small angles is $$\varphi_H=\sqrt{\tfrac53R}.$$",
  r"""**Ingredients.** Upper branch conserves angular momentum; surface wind small; temperature continuous at the edge; no net heating of the cell.

**Successes.** Width (29° on the sphere for Schneider's 2006 parameters), flat tropical temperature, trades and westerlies with the switch at $0.65\,\varphi_H$.

**Failures.** Mass flux ten times too small; jet over 120 m s⁻¹. Both point to missing eddies.

**Which value for the width?** It depends on inputs: $\Delta_H=\tfrac13$, $H=15$ km gives 31° on the sphere. The 20° quoted in [[Hadley Cell]] belongs to a different choice of parameters.""", [G2], ["Hide's Theorem", "Thermal Rossby Number", "Lindzen-Hou Model", "Hadley Cell"])
c("Thermal Rossby Number", [],
  "The wind the heating asks for, measured in units of the speed of the spinning ground.",
  r"$$R=\frac{gH\Delta_H}{\Omega^2a^2}$$ with $H$ the depth of the circulation and $\Delta_H$ the fractional equator-to-pole contrast in radiative equilibrium.",
  r"""**Size.** About 0.19–0.23 for the Earth.

**Meaning.** $u_E\approx\Omega aR$ near the equator is the balanced wind of radiative equilibrium. Small $R$ (fast rotation) gives narrow Hadley cells; large $R$ gives cells that reach high latitudes.

**Pitfall.** Some authors (Held 2000) leave $\Delta_H$ out of $R$ and write $R\Delta_H$.""", [G2], ["Rossby Number", "Held-Hou Model", "Thermal Wind"])
c("Lindzen-Hou Model", ["Lindzen–Hou model", "Off-equatorial Hadley cell"],
  "Move the heating slightly off the equator and one cell swallows the tropics.",
  r"The [[Held-Hou Model]] with heating centred at $\varphi_0\ne0$. Air rising at $\varphi_1$ gives $u=\Omega a(\sin^2\varphi-\sin^2\varphi_1)/\cos\varphi$ and a temperature drop $\propto(\varphi^2-\varphi_1^2)^2$, symmetric about the equator.",
  r"""**Result.** For heating centred at 6° the ascent lies at 20° and the winter cell is 15 times the equinoctial one (sphere, parameters of Schneider 2006).

**In reality** the seasonal swing is far gentler: friction and eddies keep most of the cell away from angular-momentum conservation.

**Use.** It explains why the winter cell dominates, why upper-level *easterlies* appear over the equator, and why tropical temperature stays nearly symmetric between the hemispheres.""", [G3], ["Held-Hou Model", "Cross-Equatorial Flow", "Monsoon", "Local Rossby Number"])
c("Local Rossby Number", [],
  "How much of the planet's spin the wind's own spin has cancelled.",
  r"$$\mathrm{Ro}=-\frac{\zeta}{f},\qquad f+\zeta=f(1-\mathrm{Ro}).$$",
  r"""**Two limits of a Hadley cell.** From $(1-\mathrm{Ro})f\bar v=\mathcal S$, with $\mathcal S$ the eddy momentum flux divergence:
- $\mathrm{Ro}\to1$: angular momentum conserved, strength set by heating.
- $\mathrm{Ro}\to0$: $\bar v=\mathcal S/f$, strength set by eddies.

**Values.** About 0.3 in equinox and summer cells and 0.5 in the winter cell of Schneider's (2006) simulations with eddies.

**Pitfall.** Not the usual $U/fL$ estimate: this one has a sign and a position. Compare [[Rossby Number]].""", [G3], ["Rossby Number", "Hadley Cell", "Absolute Angular Momentum of Air"])
c("Baroclinic Instability", ["Baroclinically unstable"],
  "A sloping pile of cold air beside warm air. If parcels slide along a path less steep than the slope, warm air rises and cold air sinks, and the pile feeds a storm.",
  "The growth of waves on a horizontal temperature gradient (hence a vertical wind shear) by conversion of the available potential energy of the mean state into eddy energy.",
  r"""**Two-layer criterion** (Held 2000). Growth requires the shear to exceed about $\beta g^*H_0/f^2$: a strong enough temperature gradient, weak enough stability, high enough latitude.

**What it does.** Its storms carry heat poleward and momentum into the jet, and end the Hadley cell's freedom.

**Pitfall.** The sharp threshold belongs to the two-layer model. A continuously stratified atmosphere has no critical gradient (Schneider 2006, p. 669).""", [G3], ["Storm Tracks and Eddy Fluxes", "Thermal Wind", "Subtropical Jet"], "lecture-notes")
c("Critical Latitude", ["Critical line", "Critical layer"],
  "A wave rides on the wind. Where the wind blows at the wave's own speed, the wave stops moving relative to the air, and breaks like surf on a beach.",
  r"The latitude where the mean zonal wind equals the zonal phase speed of a wave, $\bar u(\varphi)=c$.",
  r"""**Why waves stop.** For a Rossby wave $\bar u-c=\beta/(k^2+l^2)$. As $\bar u\to c$, $l\to\infty$: the wave gets ever finer in latitude and its group velocity vanishes, so it is absorbed.

**Consequence.** Mid-latitude waves with $c$ of 5–12 m s⁻¹ (Held 2000) cannot reach the deep tropics where $\bar u$ is lower. Their drag falls in the subtropics.

**Stationary waves** have $c=0$, so their critical latitude is where the mean wind changes from westerly to easterly.""", [G3], ["Jet Streams", "Storm Tracks and Eddy Fluxes", "Subtropical Jet"], "lecture-notes")
c("Tropical Widening", ["Hadley cell expansion", "Widening of the tropical belt"],
  "The edges of the desert belts creeping poleward.",
  "A poleward shift of the edges of the Hadley cells, usually defined by the zero of the 500 hPa [[Mass Stream Function]].",
  r"""**Rate.** 0.25–0.5° of latitude per decade in recent decades, once unsuitable measures and spurious trends are removed (Staten et al. 2020). Early estimates ran up to 3°.

**Cause.** In the south, greenhouse gases and ozone loss likely contributed. In the north most of it is consistent with natural variability, notably the Pacific Decadal Oscillation.

**Mechanism.** If the cell ends where the flow becomes baroclinically unstable, the more stable troposphere of a warmer world moves the edge poleward as $\Delta_V^{1/4}$.""", [G3, "GC31 The Circulation under Warming"], ["Baroclinic Instability", "Hadley Cell", "Mass Stream Function", "Held-Hou Model", "Reanalysis Data"])
G4, G5, G6 = "GC04 Vorticity and Potential Vorticity", "GC05 Available Potential Energy and the Lorenz Cycle", "GC06 Baroclinic Instability"
c("Kelvin's Circulation Theorem", ["Circulation theorem", "Absolute circulation"],
  "A necklace of parcels carries its total spin with it wherever it drifts and however it is stretched.",
  r"$$\frac{\mathrm d\Gamma_a}{\mathrm dt}=-\oint\frac{\mathrm dp}{\rho},$$ which is zero if density depends on pressure only and friction is negligible. $\Gamma_a=\Gamma+2\Omega A_n$ includes the planet's rotation.",
  r"""**The term that spoils it** is baroclinic: loops crossing both warm and cold air gain circulation. This makes the [[Land-Sea Thermal Circulation|sea breeze]].

**Use.** Shrink the loop inside a surface of constant potential temperature and the baroclinic term vanishes: that gives [[Potential Vorticity]].

**Pitfall.** The loop must move with the fluid. Circulation round a *fixed* latitude circle can change, and does.""", [G4], ["Potential Vorticity", "Rossby Wave"], "lecture-notes")
c("Potential Vorticity", ["PV", "Ertel potential vorticity"],
  "A skater's spin corrected for the position of the arms. Stretch a column and it spins faster, but spin divided by depth stays the same.",
  r"One layer: $Q=\dfrac{f+\zeta}{H}$. Stratified fluid: $q=\dfrac{\boldsymbol\omega_a\cdot\nabla\theta}{\rho}$. Conserved by each parcel in adiabatic, frictionless flow.",
  r"""**Rules.** Stretching → cyclonic. Moving poleward → anticyclonic.

**Values.** About 0.6 PVU in the troposphere and 10 PVU in the lower stratosphere (1 PVU = $10^{-6}$ K m² kg⁻¹ s⁻¹), so it marks stratospheric air.

**Why it rules the large scale.** Given $q$ everywhere and the temperature at the boundaries, balance lets you solve for wind and temperature: *advect, then invert*.

**Pitfall.** Heating and friction change it. Those exceptions drive and brake the circulation.""", [G4, G6], ["Kelvin's Circulation Theorem", "Rossby Wave", "Rossby Radius of Deformation"], "lecture-notes")
c("Rossby Wave", ["Rossby waves", "Planetary wave"],
  "Push air north and the planet's spin makes it swing back. The push becomes a wave whose crests travel west through the air.",
  r"A wave restored by the poleward increase of planetary vorticity, $\beta=\mathrm df/\mathrm dy$. In a uniform wind $\bar u$: $$\omega=\bar uk-\frac{\beta k}{k^2+l^2}.$$",
  r"""**Phase.** Always westward relative to the air; long waves fastest. A wave with $k^2+l^2=\beta/\bar u$ stands still over the ground.

**Energy and momentum.** The northward group velocity has the sign of $kl$, but the momentum flux $\overline{u'v'}=-\tfrac12A^2kl$ has the opposite sign. Waves leaving a region therefore bring eastward momentum *into* it (Held 2000, §2). This maintains the mid-latitude westerlies.

**Example.** $\bar u=15$ m s⁻¹, $\beta=1.6\times10^{-11}$: stationary wavelength $2\pi\sqrt{\bar u/\beta}=6100$ km for $l=0$.""", [G4], ["Potential Vorticity", "Critical Latitude", "Jet Streams"], "lecture-notes")
c("Rossby Radius of Deformation", ["Deformation radius", "Rossby radius"],
  "How far a slumping pile of cold air gets before the planet's rotation turns it aside and holds it up.",
  r"$$L_d=\frac{NH}{f}$$ for a stratified layer of depth $H$; $\sqrt{gH}/f$ for a single layer with a free surface.",
  r"""**Values.** Troposphere 500–1200 km (depending on the $N$, $H$ and numerical factors chosen); ocean about 50 km in mid-latitudes. It grows toward the equator, where $f\to0$.

**Meaning.** Features smaller than $L_d$ are mainly spin; larger ones mainly temperature.

**Use.** It sets the size of storms and ocean eddies: the fastest [[Eady Model|Eady]] wave has wavelength $3.9L_d$.""", [G4, G6], ["Baroclinic Instability", "Geostrophic Balance", "Potential Vorticity"], "lecture-notes")
c("Available Potential Energy", ["APE"],
  "A mill-owner cares about the drop from lake to valley, not the height above the Earth's centre.",
  r"Total potential energy minus that of the state reached by *adiabatic* rearrangement into flat, stable layers. Approximately $$P=\frac12\int_0^{p_s}\frac{\langle T'^2\rangle}{\tilde T(\Gamma_d-\tilde\Gamma)}\,\mathrm dp .$$",
  r"""**Size.** About $5\times10^6$ J m⁻², 0.2 % of the total potential energy.

**Depends on** the square of the temperature contrast, and inversely on static stability.

**Pitfall.** Uniform warming adds potential energy but *no* available energy.""", [G5], ["Lorenz Energy Cycle", "Baroclinic Instability"], "lecture-notes")
c("Lorenz Energy Cycle", ["Energy cycle of the atmosphere"],
  "Four tanks and the pipes between them. The Sun fills one; storms empty it into motion; friction drains the motion.",
  r"The balance of the stores $P_M,P_E,K_E,K_M$ (available potential and kinetic energy of the zonal mean and of the eddies) and the conversions between them.",
  r"""**Main road.** $G\to P_M\to P_E\to K_E\to$ friction, about 2 W m⁻², under 1 % of absorbed sunlight.

**Side roads.** $K_E\to K_M$ (0.3): eddies feed the jets. $K_M\to P_M$ (0.16): the [[Ferrel Cell and Polar Cell|Ferrel cell]] runs backwards.

**Memory.** Kinetic energy is replaced in a week, available potential energy in a month.

Values: Northern Hemisphere annual means of Oort and Peixoto (1983) as reproduced in MIT 12.812.""", [G5], ["Available Potential Energy", "Storm Tracks and Eddy Fluxes", "Ferrel Cell and Polar Cell"], "lecture-notes")
c("Eady Model", ["Eady problem"],
  "One wave on the ground, one at the tropopause. A quarter wavelength apart, each pushes the other.",
  r"The simplest model of [[Baroclinic Instability]]: constant $f$, $N$ and shear $\Lambda$ between two rigid lids. $$\sigma_{\max}=0.31\,\frac{f\Lambda}{N},\qquad\lambda_{\max}=3.9\,\frac{NH}{f},\qquad c=\tfrac12\Lambda H.$$",
  r"""**Air** (30 m s⁻¹ over 10 km): 4700 km, 1.5 days, 15 m s⁻¹. **Sea** (5 cm s⁻¹ over 1 km): 200 km, 37 days.

**Structure.** Pressure leans west with height; heat flows poleward at all levels.

**Limits.** No $\beta$, no moisture, no interior PV gradient; waves shorter than $2.6L_d$ do not grow.""", [G6], ["Rossby Radius of Deformation", "Thermal Wind", "Storm Tracks and Eddy Fluxes"], "own-notes")
G7 = "GC07 Eddy Momentum Fluxes, Rossby Waves and Jets"
c("Eddy Momentum Flux", ["Eddy momentum fluxes", "Eddy angular momentum flux"],
  "Leaning troughs work like slanted oars: every passing wave shoves eastward momentum toward the pole.",
  r"$\overline{u'v'}$, the northward transport of eastward momentum by departures from the zonal mean.",
  r"""**Key identity** (two-dimensional flow): $\overline{v'\zeta'}=-\partial_y\overline{u'v'}$. Eddies push the mean wind by moving vorticity.

**Observed.** Poleward, largest near 200 hPa and 30°, mostly by transient eddies.

**Consequence.** Surface westerlies stand where the column-integrated flux converges: $\bar\tau_s=-\partial_y\int\rho\overline{u'v'}\,\mathrm dz$.

**Pitfall.** The flux can go *up* the wind gradient. That is not negative friction: vorticity, not momentum, is what gets mixed.""", [G7], ["Rossby Wave", "Eddy-Driven Jet", "Storm Tracks and Eddy Fluxes"], "lecture-notes")
c("Eliassen-Palm Flux", ["EP flux", "Eliassen–Palm flux", "Transformed Eulerian mean"],
  "An arrow showing where wave activity goes. Where arrows end, the wind is slowed.",
  r"$$\mathbf F=\Big(-\overline{u'v'},\ \frac{f\,\overline{v'\theta'}}{\partial_z\theta_0}\Big),\qquad\nabla\cdot\mathbf F=\overline{v'q'}$$ (quasi-geostrophic, constant density).",
  r"""**Use.** With the residual circulation $(\bar v^*,\bar w^*)$ the zonal wind obeys $\partial_t\bar u=f\bar v^*+\nabla\cdot\mathbf F$: heat and momentum fluxes act only in this combination.

**Reading it.** Up: poleward heat flux, i.e. eastward momentum handed downward. Equatorward: poleward momentum flux.

**Non-acceleration.** Steady, frictionless waves without heating have $\nabla\cdot\mathbf F=0$ and leave the mean flow alone.""", [G7], ["Eddy Momentum Flux", "Potential Vorticity", "Critical Latitude"], "own-notes")
c("Eddy-Driven Jet", ["Polar-front jet", "Mid-latitude jet"],
  "Stir a rotating planet and a wind rises at the spoon.",
  r"A deep band of westerlies, reaching the ground, maintained by the convergence of [[Eddy Momentum Flux|eddy momentum flux]] in the storm-track latitudes.",
  r"""**Mechanism.** Rossby waves leave the storm track and break elsewhere. They carry westward momentum away, so the source gains eastward momentum.

**Contrast.** The subtropical jet sits at the edge of the [[Hadley Cell]], owes its strength to angular momentum conservation and has little wind at the ground.

**Climate change.** Models shift it poleward in the Southern Hemisphere under high emissions; the north is less certain (IPCC AR6, Ch. 4).""", [G7], ["Jet Streams", "Rossby Wave", "Baroclinic Instability"], "lecture-notes")
G8 = "GC08 Stationary Waves, Storm Tracks and Annular Modes"
c("Stationary Wave", ["Stationary waves", "Stationary eddies", "Standing Rossby wave"],
  "A ripple standing behind a stone in a brook: the pattern stays, the water runs through.",
  r"A time-mean departure from zonal symmetry, understood as a [[Rossby Wave]] with zero phase speed: $K_s=\sqrt{\beta/\bar u}$.",
  r"""**Forced by** mountains and by heating contrasts between land and sea.

**Mountain response** (channel): $\psi=\dfrac{fh/H}{K^2-K_s^2-i\varepsilon}$, resonant at $K=K_s$.

**Propagation.** Eastward energy at $2\bar u$ (for $l=0$), along great circles, absorbed where $\bar u=0$. None in easterlies.

**Example.** Wave 3 at 45° is resonant for about 15 m s⁻¹.

**Why it matters.** Winter troughs off Asia and North America, storm-track positions, and the mild climate of western coasts.""", [G8], ["Critical Latitude", "Storm Tracks and Eddy Fluxes", "Potential Vorticity"], "paper")
c("Annular Mode", ["Annular modes", "Southern Annular Mode", "Northern Annular Mode", "SAM", "NAM", "Arctic Oscillation"],
  "The belt of westerlies slides toward the pole and back, over weeks.",
  r"The leading pattern of month-to-month variability outside the tropics: a pressure seesaw between polar and middle latitudes, i.e. a shift of the [[Eddy-Driven Jet]].",
  r"""**Positive phase:** low pressure over the pole, jet nearer the pole.

**Memory.** Friction alone gives about a week. Storms follow the jet and push it farther: $\tau_{\text{eff}}=\tau/(1-b\tau)$.

**Trends.** The southern mode rose in the second half of the 20th century and slackened after about 2000 as ozone influence weakened (IPCC AR6, Annex IV).

**Pitfall.** Whether the northern mode is one physical mode, or a statistical blend of Atlantic and Pacific patterns, is debated.""", [G8], ["North Atlantic Oscillation", "Eddy Momentum Flux"], "report")
c("North Atlantic Oscillation", ["NAO"],
  "Iceland and the Azores on two ends of a seesaw of air.",
  r"The leading mode of large-scale variability over the North Atlantic: opposite pressure anomalies at the Icelandic Low and the Azores High.",
  r"""**Positive:** both centres strong, jet and storm track farther north and stronger. Winters mild and wet in northern Europe, dry around the Mediterranean, cold over the Labrador Sea.

**Index.** Pressure difference between stations (Azores or Iberia minus Iceland), or the leading pattern of a pressure map.

**Cause.** Mostly internal: interaction of storms and jet. Partly steered by sea-surface temperature and the stratosphere.

**Puzzle.** Models underestimate its predictability.

**To the ocean.** It changes wind stress and heat loss, and hence gyres and overturning.""", [G8, "GC28 Decadal Variability - NAO, PDO, AMV"], ["Annular Mode", "Atmospheric Blocking", "Eddy-Driven Jet", "Atlantic Multidecadal Variability"], "report")
c("Atmospheric Blocking", ["Blocking", "Blocking high"],
  "A boulder of slow air in the stream; storms must go round it.",
  r"A long-lived, nearly stationary high-pressure system, often with the jet displaced poleward, that interrupts the usual westerly flow.",
  r"""**Effects.** Cold spells in winter, heatwaves in summer.

**Picture.** Low-[[Potential Vorticity|PV]] air from the subtropics is carried poleward and cut off; its westward drift holds it against the wind.

**Models** underestimate blocking in the Euro-Atlantic sector, even at high resolution, and end blocks too early (IPCC AR6, Ch. 3).

**Open.** No complete theory of onset.""", [G8], ["Stationary Wave", "North Atlantic Oscillation", "Rossby Wave"], "report")
G9 = "GC09 The Stratosphere - Brewer-Dobson, QBO and Sudden Warmings"
c("Brewer-Dobson Circulation", ["Brewer–Dobson circulation", "BDC"],
  "A slow pump at the top of a well: it draws air up in the tropics and lets it down at the winter pole.",
  r"The overturning of the stratosphere: ascent through the tropical tropopause, poleward drift, descent in high latitudes, strongest in winter.",
  r"""**Driven by waves,** not by heating: $\bar v^*=-\mathcal F/f$, with $\mathcal F$ the westward force of breaking planetary waves.

**Evidence.** Extremely dry stratospheric air (freeze-dried at the cold tropical tropopause); ozone piled up in high latitudes, far from where it is made.

**Consequences.** Winter pole warmer, tropical tropopause colder than radiation alone would give. Sets the lifetime of CFCs.

**Trend.** Models: faster with warming.""", [G9], ["Downward Control", "Eliassen-Palm Flux", "Quasi-Biennial Oscillation"], "paper")
c("Downward Control", ["Downward control principle"],
  "Pull the top card of a hanging chain and everything below it moves; nothing above does.",
  r"In a steady state the vertical motion at a level, outside the tropics, is fixed by the wave force *above* that level: $$\rho_0\bar w^*=-\frac{1}{a\cos\varphi}\,\partial_\varphi\Big[\cos\varphi\int_z^\infty\frac{\rho_0\mathcal F}f\,\mathrm dz'\Big].$$",
  r"""**Why.** Air can cross surfaces of constant angular momentum only where a force acts, and nothing flows out at the top.

**Meaning.** Extra cooling of the polar stratosphere changes its temperature, not its long-term rate of sinking.

**Time scale.** After a change the cell burrows down in days to weeks; above the force it dies away within about a radiative time.

Source: Haynes et al. 1991.""", [G9], ["Brewer-Dobson Circulation", "Eliassen-Palm Flux", "Sudden Stratospheric Warming"], "paper")
c("Quasi-Biennial Oscillation", ["QBO"],
  "Two teams of waves take turns building the wind, each from the top down.",
  r"The alternation of easterly and westerly winds in the equatorial stratosphere with a mean period of 28–29 months; each regime descends by about 1 km a month.",
  r"""**Mechanism.** Eastward and westward waves from tropical convection are absorbed where the wind approaches their speed, so each wind layer grows downward and shields the space above it from its own wave.

**Period** ∝ (wave speed × damping height)/(wave momentum flux); unrelated to the seasons.

**Influence.** Easterly phases go with more sudden warmings; the QBO modulates ozone.

**Surprise.** The cycle was disrupted in 2016 for the first time on record.""", [G9], ["Sudden Stratospheric Warming", "Critical Latitude", "Brewer-Dobson Circulation"], "web")
c("Sudden Stratospheric Warming", ["SSW", "Sudden warming", "Polar vortex breakdown"],
  "The polar vortex trips over a giant wave and falls.",
  r"A collapse of the winter polar vortex within days: the polar stratosphere warms by up to 50 °C, and in major events the westerlies reverse.",
  r"""**Chain.** Planetary wave pulse → breaks aloft → westward force → poleward and downward motion → warming by compression. The reversed layer blocks later waves and moves down.

**Frequency.** One every 2–3 years in the north; a single major event in the south (2002).

**Below.** Negative [[Annular Mode|northern annular mode]] for weeks, on average: cold spells become more likely.

**Trend.** Low confidence (IPCC AR6, Ch. 3).""", [G9], ["Atmospheric Blocking", "Downward Control", "Stationary Wave"], "report")
G10, G11 = "GC10 Equatorial Waves", "GC11 The Gill Response and the Walker Circulation"
c("Equatorial Kelvin Wave", ["Equatorial Kelvin waves"],
  "The northern half of the wave leans on the southern half: each is the other's coast.",
  r"The eastward, non-dispersive wave trapped at the equator with no north–south wind: $$u=\frac\phi c=F(x-ct)\,e^{-\beta y^2/2c}.$$",
  r"""**Speed** $c$: about 2.7 m s⁻¹ in the ocean (64 days across the Pacific), 15 m s⁻¹ with clouds in the atmosphere.

**Only eastward.** For a westward current the Coriolis force would push the water away from the equator.

**Roles.** Carries the start of El Niño east; makes the easterlies east of tropical heating; helps drive the [[Quasi-Biennial Oscillation]].""", [G10], ["Equatorial Rossby Wave", "Matsuno-Gill Response", "ENSO"], "paper")
c("Equatorial Rossby Wave", ["Equatorial Rossby waves"],
  "Two whirls side by side across the equator, drifting west at a third of the Kelvin wave's speed.",
  r"The slow westward waves of the equatorial $\beta$-plane, $\omega\approx-\dfrac{\beta k}{k^2+(2n+1)\beta/c}$; long ones travel at $c/(2n+1)$.",
  r"""**Trapped** within about $\sqrt{(2n+1)c/\beta}$ of the equator.

**Structure** ($n=1$): a pair of highs or lows astride the equator with strong zonal wind between; nearly geostrophic even there.

**Ocean.** 0.9 m s⁻¹ for $n=1$: 193 days across the Pacific. Reflected in the west as [[Equatorial Kelvin Wave|Kelvin waves]], they carry the memory of ENSO.""", [G10], ["Rossby Wave", "Matsuno-Gill Response", "Mixed Rossby-Gravity Wave"], "paper")
c("Mixed Rossby-Gravity Wave", ["Yanai wave", "Mixed Rossby–gravity wave"],
  "The wave that will not choose: long, it behaves like a gravity wave; short, like a Rossby wave.",
  r"The $n=0$ equatorial wave, $\omega=\tfrac k2+\sqrt{\tfrac{k^2}4+1}$ in units $1/\sqrt{\beta c}$.",
  r"""**Structure.** Wind blows *across* the equator; high pressure on one side faces low on the other.

**Why it matters.** It closes the frequency gap between slow and fast motion, so gravity waves cannot be cleanly filtered out of the tropics (Matsuno 1966).

**Example.** Zonal number 4, westward, $c=15$ m s⁻¹: period 5 days.""", [G10], ["Equatorial Kelvin Wave", "Equatorial Rossby Wave"], "paper")
c("Matsuno-Gill Response", ["Gill response", "Gill model", "Matsuno–Gill model"],
  "The heating sends a fast messenger east and a slow one west; where the news arrives, air sets out toward the heat.",
  r"The steady, damped circulation forced by a patch of tropical heating: easterlies to its east (Kelvin part), westerlies and a pair of cyclones to its west (Rossby part), the reverse aloft.",
  r"""**Reach.** $c/\varepsilon$ eastward, $c/3\varepsilon$ westward, with $\varepsilon$ the damping rate.

**Off-equatorial heating:** no Kelvin part; flow across the equator and one cyclone in the heated hemisphere: a monsoon.

**Limits.** Strong artificial damping; heating is prescribed, not predicted.

**Uses.** Trade winds, [[Walker Circulation]], wind response to El Niño, links between the tropical oceans.""", [G11], ["Weak Temperature Gradient", "Equatorial Kelvin Wave", "Equatorial Rossby Wave"], "paper")
c("Weak Temperature Gradient", ["WTG", "Weak temperature gradient approximation"],
  "Pour water into a bathtub: no heap forms, the flow is decided by where you pour.",
  r"In the tropical free troposphere horizontal temperature differences are so small that heating is balanced by ascent alone: $wS\simeq Q$.",
  r"""**Why.** Small $f$: rotation cannot hold a contrast ($\Delta T\sim fUL/R$), and gravity waves spread any excess within days.

**Consequences.** Heating *is* vertical motion. Clear regions sink at the rate set by radiative cooling, about 0.4 km a day.

**Warming.** Stability grows faster than radiative cooling, so sinking slows (Held and Soden 2006).""", [G11], ["Matsuno-Gill Response", "Moist Static Energy", "Walker Circulation"], "paper")
G12, G13, G14 = "GC12 The Energetics of the ITCZ", "GC13 Monsoons as Circulation Regimes", "GC14 The Madden-Julian Oscillation"
c("Energy Flux Equator", ["EFE", "Energy-flux equator"],
  "The watershed of atmospheric energy: north of it energy flows north, south of it south.",
  r"The latitude at which the vertically integrated northward flux of moist static energy vanishes and diverges: $\delta\simeq-F_0/[a(S-L-O)_0]$.",
  r"""**Today.** $F_0=-0.3$ PW and a net input of 18 W m⁻² give about 4° N, close to the mean rain belt.

**Use.** Predicts the *direction* in which a remote forcing moves tropical rain: toward the hemisphere that gains energy.

**Limits.** The formula gives 12.5° per PW; the rain centroid is observed to move about 3° per PW. Over the seasons the two part company because gross moist stability changes.""", [G12], ["Intertropical Convergence Zone", "Moist Static Energy", "Gross Moist Stability"], "paper")
c("Double ITCZ", ["Double-ITCZ bias"],
  "Two rain belts, one on each side of a cold equator.",
  r"A state with two zonal rain bands astride the equator; it appears in the energy budget when the net energy input at the equator is negative.",
  r"""**Mechanism.** With $(S-L-O)_0<0$ the flux converges at the equator and changes sign again on both sides: two energy flux equators.

**Model error.** Many climate models show a false southern belt, partly linked to too few clouds over the Southern Ocean.""", [G12], ["Energy Flux Equator", "Intertropical Convergence Zone"], "paper")
c("Convective Quasi-Equilibrium", ["CQE", "Quasi-equilibrium of convection"],
  "Clouds answer so quickly that the air aloft always wears the temperature its base prescribes.",
  r"The assumption that frequent deep convection keeps the tropical troposphere on the moist adiabat set by the moist static energy (or $\theta_e$) of the sub-cloud layer.",
  r"""**Consequence.** Horizontal temperature gradients aloft follow gradients of sub-cloud $h_b$; the edge of a tropical cell lies at its maximum and rain falls just equatorward.

**Limits.** Fails where clouds are triggered and wait for a threshold, in strong shear, and in dry shallow circulations over deserts. One MJO theory rejects it.""", [G13], ["Moist Static Energy", "Monsoon Onset"], "paper")
c("Monsoon Onset", ["Onset of the monsoon"],
  "The dam breaks: rotation holds the warm patch back until it is too strong.",
  r"The rapid change, within weeks, from an eddy-controlled equinox circulation to a cross-equatorial cell that nearly conserves angular momentum, with rain far from the equator.",
  r"""**Threshold.** Off the equator an energy maximum must exceed a critical strength before air overturns (about 3 K in $\theta_e$ at 20°).

**Feedbacks.** Easterlies aloft keep out mid-latitude eddies; low-level inflow of cool, dry air steepens the energy gradient.

**Land** is needed for its small heat capacity only: ocean-covered model planets have an onset as well. In them the belt becomes unstable near 7°.""", [G13], ["Monsoon", "Tropical Easterly Jet", "Local Rossby Number", "Hide's Theorem"], "paper")
c("Tropical Easterly Jet", ["TEJ"],
  "Air flowing from the monsoon rain to the equator falls behind the Earth's rotation.",
  r"The upper-tropospheric easterly wind (40–50 m s⁻¹) from South Asia to Africa in northern summer.",
  r"""**From angular momentum:** $u=\Omega a(\cos^2\varphi_0-\cos^2\varphi)/\cos\varphi$; with rain at $\varphi_0=20°$, −41 m s⁻¹ at 10° N.

**From thermal wind:** the air over South Asia is warmer than over the equator.

**Role.** Shields the cross-equatorial cell from the eddies of the winter hemisphere.""", [G13], ["Monsoon Onset", "Monsoon", "Critical Latitude"], "paper")
c("Madden-Julian Oscillation", ["MJO", "Madden–Julian oscillation", "Intraseasonal oscillation"],
  "A cluster of thunderstorms the size of a continent, walking east at the speed of a cyclist.",
  r"The dominant intraseasonal (30–90 day) variation of the tropics: a planetary-scale area of rain and its circulation moving eastward at about 5 m s⁻¹ over the Indo-Pacific warm pool.",
  r"""**Not an equatorial wave:** no dry wave is both slow and eastward.

**Theories.** Moisture mode, skeleton, gravity-wave envelope, trio interaction; no consensus.

**Effects.** Active and break monsoon, clusters of tropical cyclones, westerly bursts that start ocean Kelvin waves before El Niño, mid-latitude weather weeks ahead.

**Tracking.** RMM index with eight phases.""", [G14], ["Moisture Mode", "Equatorial Kelvin Wave", "ENSO", "Monsoon"], "paper")
c("Moisture Mode", ["Moisture-mode theory"],
  "Temperature forgets, moisture remembers.",
  r"A tropical disturbance whose memory and motion come from the moisture field alone: $\omega\simeq A/(\tau_ck)$, growing if $M(1+r)<r$.",
  r"""**Three rules.** Rain is proportional to moisture; wind is the instantaneous Gill response to rain; wind and radiation change moisture.

**Predicts** slow eastward crests, westward group velocity, preference for large scales if cloud radiation acts broadly.

**Numbers.** Zonal number 2: 5.9 m s⁻¹, 39 days without damping.""", [G14], ["Madden-Julian Oscillation", "Weak Temperature Gradient", "Matsuno-Gill Response", "Gross Moist Stability"], "paper")
G15, G16, G17 = "GC15 The Surface Layer - Log Law and Monin-Obukhov Theory", "GC16 Bulk Fluxes of Momentum, Heat and Water", "GC17 The Ocean Mixed Layer"
c("Friction Velocity", ["u-star", "Shear velocity"],
  "Stress written as a speed: how fast the eddies move that carry the momentum.",
  r"$u_*=\sqrt{\tau/\rho}$; constant through the surface layer.",
  r"""**Values.** Air: 0.3 m s⁻¹ for a 9 m s⁻¹ wind over the sea, up to 1 m s⁻¹ in storms. Water below it: the same stress, $\sqrt{\rho_w/\rho_a}\approx29$ times slower, 1 cm s⁻¹.

**Uses.** Log law, [[Obukhov Length]], roughness of the sea ($z_0\propto u_*^2$), stirring power of the wind ($\propto u_*^3$).""", [G15], ["Wind Stress", "Logarithmic Wind Profile"], "paper")
c("Logarithmic Wind Profile", ["Log law", "Law of the wall"],
  "Every doubling of the height brings the same gain in wind.",
  r"$\bar u(z)=\dfrac{u_*}{\kappa}\ln\dfrac{z}{z_0}$ with $\kappa=0.4$, for neutral air in the surface layer.",
  r"""**Why.** The only scale for the shear at height $z$ is $u_*/z$.

**Roughness length** $z_0$: where the profile extrapolates to zero. Village 1 m, prairie 3 cm, sea 0.03–3 mm.

**With stability:** subtract $\psi_m(z/L)$ from the logarithm.""", [G15], ["Friction Velocity", "Obukhov Length", "Charnock Relation"], "textbook")
c("Obukhov Length", ["Monin-Obukhov length", "Monin–Obukhov similarity"],
  "The height at which buoyancy matters as much as the wind's shear.",
  r"$L=-u_*^3\big/\!\left(\kappa\,\frac{g}{\theta_v}\overline{w'\theta_v'}\right)$; negative when heated from below.",
  r"""**Similarity.** Dimensionless gradients are universal functions of $z/L$ alone.

**Values.** Sunny land −8 m; clear night +10 m; trade winds −70 m.

**Limits.** Very stable nights, uneven ground, the layer directly above waves.""", [G15], ["Friction Velocity", "Logarithmic Wind Profile"], "paper")
c("Charnock Relation", ["Charnock coefficient", "Sea surface roughness"],
  "The wind makes its own rough ground.",
  r"$z_0=\alpha u_*^2/g$ with $\alpha\approx0.011$–$0.018$; in light wind the smooth-flow value $0.11\,\nu/u_*$ is added.",
  r"""**Why.** Stress roughens the short waves, gravity flattens them.

**Result.** Drag coefficient about $1.0\times10^{-3}$ at 5 m s⁻¹ and $2.1\times10^{-3}$ at 20 m s⁻¹.

**Open.** Dependence on wave age; swell in light wind; saturation in hurricanes.""", [G15], ["Logarithmic Wind Profile", "Bulk Aerodynamic Formulas"], "paper")
c("Bowen Ratio over the Sea", ["Ocean Bowen ratio"],
  "Does the sea sweat or does it warm the air?",
  r"The ratio of sensible to latent heat flux, $c_p\Delta T/(L_v\Delta q)$.",
  r"""**Values** for air 1 K colder than the sea at 80 % humidity: 0.08 at 28 °C, 0.23 at 10 °C, 0.46 at 0 °C.

**Why.** Saturation humidity grows exponentially with temperature.

**In a warmer climate** the ocean loses a larger share of its heat by evaporation.""", [G16], ["Bulk Aerodynamic Formulas", "Sea Surface Energy Budget"], "own-notes")
c("Cool Skin", ["Ocean skin temperature", "Thermal skin layer"],
  "The sea wears a thin cold skin, because its heat must leave through a layer that cannot stir.",
  r"The upper fraction of a millimetre of the ocean, about 0.2 K colder than the water below, through which heat passes by conduction.",
  r"""**Size.** $\Delta T=Q\delta/k$ with $\delta\sim6\nu/u_{*w}$: 0.2 K at 7 m s⁻¹.

**Why it counts.** Satellites and evaporation "see" the skin, buoys the water below; 0.1 K is worth about 5 W m⁻².

**Counterpart.** The diurnal warm layer of calm sunny days (1–3 K).""", [G16], ["Sea Surface Energy Budget", "Mixed Layer"], "paper")
c("Wind-Evaporation-SST Feedback", ["WES feedback", "Wind–evaporation–SST feedback"],
  "A warm side draws the wind, and the wind cools the other side.",
  r"A positive feedback of the trade-wind zones: wind anomalies toward warmer water are turned by the Coriolis force so that they weaken the trades and evaporation there, and strengthen them on the cold side.",
  r"""**Effects.** Holds rain belts in one hemisphere; lets temperature anomalies spread westward and equatorward; helps winter anomalies of the subtropics reach the equator and favour El Niño.

**Ingredients.** Trades, Coriolis, evaporation proportional to wind.""", [G16], ["Trade Winds and Westerlies", "Intertropical Convergence Zone", "ENSO"], "paper")
c("Entrainment (Ocean Mixed Layer)", ["Entrainment velocity", "Ocean entrainment"],
  "Eating downward into cold water: work, paid by wind and by cooling.",
  r"The incorporation of water from below as the mixed layer deepens, with the power balance $\tfrac12g\alpha\Delta T\,h\,w_e=mu_{*w}^3-\tfrac12g\alpha Qh/(\rho_0c_p)$.",
  r"""**One-way.** Deepening entrains; shallowing just detaches a new layer above the old one.

**Effect.** Cools the surface without loss of heat to the air: most of the cold wake of a storm.""", [G17], ["Mixed Layer", "Friction Velocity", "Barrier Layer"], "own-notes")
c("Barrier Layer", ["Barrier layers", "Salinity barrier layer"],
  "A fresh lid with equally warm water below it.",
  r"The layer between the base of a thin, fresh mixed layer and the deeper top of the thermocline; it has the temperature of the surface but is saltier.",
  r"""**Effect.** Mixing brings up warm water, so wind and cyclones cool the surface less; heat stays near the surface.

**Where.** Bay of Bengal, western Pacific warm pool, off the Amazon.""", [G17], ["Mixed Layer", "Seawater Salinity", "Entrainment (Ocean Mixed Layer)"], "own-notes")
c("Langmuir Turbulence", ["Langmuir circulation", "Langmuir cells"],
  "Waves drift forward and roll the water beneath them into long cylinders.",
  r"Turbulence made by the interaction of wind-driven shear with the Stokes drift $u_s$ of waves, measured by $\mathrm{La}=\sqrt{u_{*w}/u_s}$.",
  r"""**Sign.** Foam lines along the wind, above sinking water.

**Strength.** For wind and waves in balance $\mathrm{La}\approx0.3$; waves then give most of the turbulence in the mixed layer.

**Climate.** Its neglect may be one reason for too-shallow mixed layers in models of the Southern Ocean (Belcher et al. 2012).""", [G17], ["Mixed Layer", "Friction Velocity"], "paper")
c("Reemergence of Winter Anomalies", ["Reemergence", "Winter-to-winter reemergence"],
  "Winter is stored under the summer lid and comes back in autumn.",
  r"The return of temperature anomalies of one winter in the next, after they were cut off from the surface by the shallow summer mixed layer.",
  r"""**Mechanism.** Deep winter layer, sudden spring detachment, autumn entrainment.

**Effect.** Lengthens the memory of middle-latitude sea temperature beyond that of a fixed slab.""", [G17], ["Mixed Layer", "Entrainment (Ocean Mixed Layer)"], "own-notes")
G18, G19, G20 = "GC18 Freshwater, Salinity and Buoyancy", "GC19 Gas Exchange and the Ocean Carbon Sink", "GC20 Tropical Cyclones"
c("Atmospheric Moisture Transport", ["Water vapour transport", "Moisture flux divergence"],
  "Rivers of vapour: what evaporates here rains there.",
  r"$\mathbf F=\frac1g\int q\,\mathbf u\,dp$, with $\nabla\cdot\mathbf F=E-P$ in the long-term mean.",
  r"""**Who.** In the tropics the lower branch of the Hadley cell (equatorward), beyond 25° the transient eddies (poleward).

**How much.** 0.5 Sv northward at 30° N, 1.3 PW of latent heat. The ocean returns the same mass as liquid.

**Use.** The most accurate way to get $E-P$ over the oceans.""", [G18], ["Hadley Cell", "Intertropical Convergence Zone"], "lecture-notes")
c("Surface Buoyancy Flux", ["Buoyancy flux", "Ocean surface buoyancy loss"],
  "Cooling and salting on the same scale.",
  r"$B=\dfrac{g\alpha}{\rho c_p}Q+g\beta S(E-P)$, positive when the surface becomes heavier.",
  r"""**Rule.** Warm sea: heat decides. Cold sea: salt decides, since $\alpha$ falls from $3.2$ to $0.5\times10^{-4}$ K⁻¹ between 28 and 0 °C.

**Exchange rate.** One metre of water a year equals 10 W m⁻² at 28 °C and 66 W m⁻² at 0 °C.""", [G18], ["Seawater Salinity", "Water Mass and T-S Diagram", "Mixed Layer"], "own-notes")
c("Salinity Pattern Amplification", ["Fresh gets fresher salty gets saltier", "Ocean rain gauge"],
  "The sea keeps the books of the water cycle in salt.",
  r"The observed growth of surface salinity contrasts, 0.14 (0.07–0.20) between 1950 and 2019, caused mainly by stronger evaporation-minus-rain patterns.",
  r"""**Theory.** Vapour +7 % per K at unchanged winds amplifies $P-E$ by the same factor.

**Limits.** Contrast is $S_0eA/\psi$: weaker mixing has the same effect as a stronger water cycle. The rule does not hold over land.

**Confidence (AR6).** Increase virtually certain; human contribution extremely likely.""", [G18], ["Seawater Salinity", "Atmospheric Moisture Transport"], "report")
c("Gas Transfer Velocity", ["Piston velocity", "Gas exchange coefficient"],
  "How many metres of water exchange their gas with the air each day.",
  r"$k$ in $F=kK_0\,\Delta p$; approximately $0.25\,\langle U^2\rangle(\mathrm{Sc}/660)^{-1/2}$ cm h⁻¹ for wind $U$ in m s⁻¹.",
  r"""**Value.** 3–5 m a day in average wind.

**Why quadratic.** The resistance lies in a thin film of water, broken up by ripples and breaking waves.

**Care.** Use the mean of the squared wind.""", [G19], ["Bulk Aerodynamic Formulas", "Air-Sea CO2 Equilibration Time"], "own-notes")
c("Air-Sea CO2 Equilibration Time", ["Carbon equilibration time"],
  "CO₂ is slow since for each molecule of gas about 150 others must be moved.",
  r"$\tau=\dfrac hk\cdot\dfrac{\mathrm{DIC}}{R\,[\mathrm{CO_2}]}$, about 230 days for a 60 m layer; oxygen needs 16.",
  r"""**Result.** Surface water is hardly ever in CO₂ equilibrium with the air; deep winter layers sink undersaturated.

**But** for the decades-long uptake of human CO₂ this delay counts little: the exchange with the deep ocean is the bottleneck.""", [G19], ["Revelle Factor", "Gas Transfer Velocity", "Ocean Carbon Sink and Airborne Fraction"], "own-notes")
c("Tropical Cyclone", ["Hurricane", "Typhoon", "Tropical cyclones"],
  "A heat engine that runs on the difference between a warm sea and a cold tropopause.",
  r"A warm-core rotating storm over tropical oceans, with sustained winds of at least 33 m s⁻¹ in the hurricane or typhoon stage.",
  r"""**Needs.** Deep warm layer (≥ 26.5 °C today), distance from the equator, moist unstable air, weak wind shear, a seed disturbance.

**Structure.** Inflow, eyewall, outflow; dry, warm sinking air in the eye.

**Death.** Land, cold water, shear.""", [G20], ["Potential Intensity", "Cyclone Cold Wake", "Carnot Engine"], "textbook")
c("Potential Intensity", ["Maximum potential intensity", "Emanuel potential intensity"],
  "Income grows like the wind, spending like its cube: somewhere they meet.",
  r"$V_p^2=\dfrac{C_K}{C_D}\dfrac{T_s-T_o}{T_o}(k^*-k)$, the wind at which the work gained from the sea equals friction.",
  r"""**Value.** 84 m s⁻¹ for 28 °C, outflow at 200 K and equal coefficients.

**Sensitive to** the ratio $C_K/C_D$ (poorly known in strong wind), cooling of the sea (1 K costs 14 m s⁻¹), humidity.

**Not in it:** shear, dry air, number of storms.""", [G20], ["Tropical Cyclone", "Carnot Engine", "Bulk Aerodynamic Formulas"], "paper")
c("Cyclone Cold Wake", ["Cold wake"],
  "The trail of cold water a storm leaves, and the brake it puts on itself.",
  r"Cooling of the sea surface, usually by 1–6 K, along a cyclone's track, mostly by mixing with water from below.",
  r"""**Mechanism.** Inertial shear at the base of the mixed layer, added upwelling for slow storms.

**Prevented by** thick warm layers, warm eddies and barrier layers.

**Afterwards** the surface warms again, the heat mixed down remains.""", [G20], ["Entrainment (Ocean Mixed Layer)", "Barrier Layer", "Potential Intensity"], "own-notes")
G21, G22, G23, G24 = "GC21 Wind-Driven Gyres - Sverdrup, Stommel, Munk", "GC22 The Thermocline and Mesoscale Eddies", "GC23 The Southern Ocean", "GC24 The Overturning - Energetics and Stability"
c("Sverdrup Balance", ["Sverdrup relation", "Sverdrup transport"],
  "Squeeze a column of water and it drifts to where the Earth spins it less.",
  r"$\beta M_y=\operatorname{curl}_z\tau$: the depth-integrated meridional mass transport of the ocean interior follows from the wind-stress curl above it.",
  r"""**Mechanism.** Ekman pumping changes the height of columns; to conserve potential vorticity they move in latitude: $\beta v=f\,\partial_zw$.

**Size.** 31 Sv for 0.1 N m⁻² over a 6000 km wide basin.

**Limits.** Fails in boundary currents, over topography, where inertia matters.""", [G21], ["Ekman Pumping", "Potential Vorticity", "Western Intensification", "Sverdrup (Unit)"], "textbook")
c("Western Intensification", ["Stommel boundary layer", "Munk boundary layer", "Western boundary layer"],
  "The return flow of every gyre is pressed against its western coast, since the Earth's spin grows toward the pole.",
  r"The confinement of the gyre's return transport to a western boundary layer of width $r/\beta$ (bottom drag, Stommel) or $(A/\beta)^{1/3}$ (side friction, Munk).",
  r"""**Why west.** Only there does wall friction supply spin of the sign needed to balance wind plus planetary vorticity.

**Without $\beta$** the gyre is symmetric; with reversed $\beta$ the jet would be in the east.

**Friction** sets width and speed, the wind the transport.""", [G21], ["Western Boundary Current", "Sverdrup Balance", "Subtropical Gyre"], "own-notes")
c("Ventilated Thermocline", ["Subduction", "Thermocline ventilation"],
  "The depths of the subtropics are the winter surface laid flat.",
  r"The upper thermocline formed by wind-driven subduction along density surfaces, of depth $H\sim(f^2w_EL/\beta g')^{1/2}$.",
  r"""**No mixing needed.** Water keeps density and $f/h$ after leaving the mixed layer.

**Shadow zones** in the south-east of gyres are not reached: old, oxygen-poor water.

**Age.** Years to a few decades.""", [G22], ["Thermocline and Pycnocline", "Ekman Pumping", "Sverdrup Balance", "Mixed Layer"], "own-notes")
c("Abyssal Recipe", ["Munk balance", "Advective-diffusive balance"],
  "Cold rises, warmth seeps down, and a gradient stands between them.",
  r"$w\,\partial_zT=\kappa\,\partial_z^2T$, an exponential profile with scale height $\kappa/w$.",
  r"""**Number.** 25–30 Sv of deep water rising over the world ocean need $\kappa\approx10^{-4}$ m² s⁻¹; the open thermocline shows only $10^{-5}$.

**Resolution.** Strong mixing over rough topography, and upwelling without mixing in the Southern Ocean.""", [G22], ["Eddy Diffusivity", "Thermocline and Pycnocline", "Residual Overturning"], "own-notes")
c("Mesoscale Ocean Eddies", ["Mesoscale eddies", "Ocean eddies"],
  "The weather of the sea: thirty times smaller than the weather of the air, and thirty times slower to pass.",
  r"Vortices of 50–200 km size and months of life, born from baroclinic instability at the ocean's deformation radius (about 30 km at 30°).",
  r"""**Motion.** Westward at about $\beta L_d^2$.

**Effects.** Stir along density surfaces ($K\sim10^3$ m² s⁻¹), flatten slopes, carry heat, imprint on winds.

**Models.** Need grids of a few km; otherwise parameterised.""", [G22], ["Baroclinic Instability", "Rossby Radius of Deformation", "Eddy Saturation and Compensation"], "own-notes")
c("Drake Passage Effect", ["Drake Passage rule"],
  "No wall, no pressure difference, no flow: only the deep can feed the wind.",
  r"In latitudes without continental barriers there is no net meridional geostrophic flow above the ridge tops, so water carried north by Ekman transport must be replaced from below 1500–2500 m.",
  r"""**Amount.** About 15 Sv.

**Consequence.** Westerlies over the Southern Ocean influence the sinking in the North Atlantic (Toggweiler and Samuels 1995).

**Also** keeps warm surface water away from Antarctica.""", [G23], ["Antarctic Circumpolar Current", "Ekman Pumping", "Residual Overturning"], "paper")
c("Residual Overturning", ["Residual mean overturning", "Residual circulation of the Southern Ocean"],
  "Wind lifts, eddies lower; what is left over is the climate.",
  r"$\psi_\text{res}=\dfrac{\tau}{\rho|f|}-K\,s$, the sum of wind-driven Ekman cell and opposing eddy transport.",
  r"""**Size.** At 50° S roughly 36 − 26 = 10 Sv (idealised wind).

**Constraint.** Must equal the transformation of water by surface buoyancy fluxes.

**Relative** of the atmosphere's residual circulation (Brewer–Dobson).""", [G23], ["Drake Passage Effect", "Mesoscale Ocean Eddies", "Surface Buoyancy Flux"], "own-notes")
c("Eddy Saturation and Compensation", ["Eddy saturation", "Eddy compensation"],
  "Push the current harder and it answers with more whirls instead of more speed.",
  r"Saturation: transport of the circumpolar current is insensitive to wind. Compensation: eddy transport offsets part of the wind-driven change of overturning.",
  r"""**Why.** Extra wind energy feeds eddies, which flatten the density surfaces again.

**Status (AR6).** Weak sensitivity of the current: medium confidence.

**Models** with constant eddy coefficient overestimate the response.""", [G23], ["Antarctic Circumpolar Current", "Mesoscale Ocean Eddies", "Residual Overturning"], "report")
c("Sandstrom Theorem", ["Sandström's theorem", "Sandström theorem"],
  "A pot heated and cooled at the lid does not circulate.",
  r"A steady circulation driven by heat alone needs the heating at higher pressure than the cooling; the ocean, heated and cooled at its surface, therefore needs mechanical energy.",
  r"""**Bill.** About 0.4 TW for raising 30 Sv, supplied by winds and tides through mixing, or by wind-driven upwelling in the Southern Ocean.

**Contrast.** The atmosphere, heated from below, is a true heat engine.""", [G24], ["Atlantic Meridional Overturning Circulation", "Abyssal Recipe", "Carnot Engine"], "paper")
c("Salt-Advection Feedback", ["Salt advection feedback"],
  "The current brings the salt that keeps it sinking.",
  r"A weaker overturning carries less salt to the sinking regions, which lowers density there and weakens the overturning further.",
  r"""**Needs** that the overturning imports salt into the Atlantic: freshwater transport $F_\text{ovS}<0$ at 34° S, as observed; many models have the wrong sign.

**Result.** Two stable states are possible.""", [G24], ["Stommel Two-Box Model", "Atlantic Meridional Overturning Circulation", "Critical Slowing Down"], "paper")
G25, G26, G27, G28 = "GC25 Stochastic Climate and Local Air-Sea Coupling", "GC26 ENSO Dynamics", "GC27 The Indian Ocean", "GC28 Decadal Variability - NAO, PDO, AMV"
G29, G30, G31, G32 = "GC29 Teleconnections", "GC30 Mesoscale Air-Sea Interaction", "GC31 The Circulation under Warming", "GC32 Observing and Modelling the Coupled System"
c("Reduced Thermal Damping", ["Reduced damping of SST"],
  "The sea warms its own blanket, and then loses less.",
  r"The weaker damping of large-scale SST anomalies when the air above adjusts: $\lambda_\text{eff}=\lambda_r+\lambda_s\lambda_a/(\lambda_s+\lambda_a)\approx4.5$ instead of 25 W m⁻² K⁻¹.",
  r"""**Effect.** Memory of 50 m of water grows from 3 to about 18 months; variance of the sea more than fivefold.

**Scale.** Holds for basin-wide anomalies; over a small eddy the air has no time to adjust.

**Warning.** Atmosphere models over prescribed SST have wrong low-frequency fluxes.""", [G25], ["Hasselmann Stochastic Climate Model", "Climate Response Time", "Mixed Layer"], "own-notes")
c("SST-Flux Correlation Test", ["Who drives whom test"],
  "If warm water loses more heat, the sea is speaking; if lost heat makes cold water, the air is.",
  r"Lag correlation of SST with upward heat flux: positive at all lags when the ocean drives, changing sign near zero lag when the atmosphere drives.",
  r"""**Ocean drives:** western boundary currents, eddies, equatorial Pacific.

**Air drives:** open ocean at more than 1000 km.""", [G25], ["Reduced Thermal Damping", "Mesoscale Ocean Eddies", "Bulk Aerodynamic Formulas"], "own-notes")
c("Recharge Oscillator", ["ENSO recharge oscillator", "Recharge-discharge oscillator"],
  "A cistern that empties itself as it overflows.",
  r"$\dot T=RT+Fh,\ \dot h=-\epsilon h-\alpha T$, with $T$ the eastern Pacific temperature and $h$ the equatorial warm-water depth.",
  r"""**Period** $\approx2\pi/\sqrt{F\alpha}$, about four years.

**Forecast value.** $h$ leads $T$ by a quarter period, 6–9 months in observations.

**Discharge** works by Sverdrup transport away from the equator during El Niño.""", [G26], ["ENSO", "Delayed Oscillator", "Bjerknes Feedback", "Sverdrup Balance"], "paper")
c("Spring Predictability Barrier", ["Spring barrier"],
  "In spring El Niño whispers, and any wind is louder.",
  r"The loss of skill of ENSO forecasts that have to pass March–May, when anomalies are smallest and air–sea coupling is weakest.",
  r"""**Cause.** Low signal-to-noise, present even in a perfect model.

**Loophole.** Equatorial heat content carries information across the spring, but not always (2012, 2014, 2017).""", [G26], ["Recharge Oscillator", "Westerly Wind Events", "ENSO"], "paper")
c("ENSO Diversity", ["Central Pacific El Niño", "El Niño Modoki", "Eastern Pacific El Niño"],
  "No two El Niños warm the same water.",
  r"The continuum between eastern Pacific events (thermocline feedback, strong discharge) and central Pacific events (zonal advection, weaker, little discharge).",
  r"""**Examples.** 1997/98 east; 2004/05 centre; 2015/16 mixed.

**Why it matters.** Rain and remote effects follow the position of the warm water.

**Models** underestimate it.""", [G26], ["ENSO", "Recharge Oscillator", "Walker Circulation"], "paper")
c("Westerly Wind Events", ["Westerly wind bursts"],
  "A few weeks of wrong-way wind, and a wave sets out for Peru.",
  r"Episodes of westerly wind over the western equatorial Pacific lasting weeks, which launch downwelling Kelvin waves.",
  r"""**Role.** Trigger and amplifier of El Niño; more frequent when the warm pool extends east (multiplicative noise).

**Arrival** in the east after about two months.""", [G26], ["Equatorial Kelvin Wave", "Spring Predictability Barrier", "Recharge Oscillator"], "paper")
c("Indian Ocean Dipole", ["IOD"],
  "A small El Niño with an expiry date in December.",
  r"Interannual mode with cold water off Sumatra and warm water in the west (positive phase), growing by the Bjerknes feedback from June to November.",
  r"""**Season.** Needs easterlies and a shallow thermocline in the east; the monsoon reversal ends it.

**Effects.** Positive: floods in East Africa, drought in Indonesia and Australia.

**ENSO.** Correlated, but able to occur alone.""", [G27], ["Bjerknes Feedback", "ENSO", "Indian Ocean Basin Mode"], "report")
c("Indian Ocean Basin Mode", ["IOB mode", "Indian Ocean capacitor"],
  "A capacitor charged by El Niño that discharges the next summer.",
  r"Basin-wide warming (or cooling) of the Indian Ocean that lags ENSO by a season and peaks in spring.",
  r"""**Cause.** Less evaporation and more sun under the shifted Walker cell.

**Effect.** Anticyclone over the north-west Pacific, wet East Asian summer, faster end of El Niño.""", [G27], ["Indian Ocean Dipole", "ENSO", "Matsuno-Gill Response"], "report")
c("Somali Current", [],
  "A Gulf Stream that is switched on in June and reversed in winter.",
  r"Western boundary current of the northern Indian Ocean, northward in the summer monsoon (about 37 Sv in September) and reversed in winter.",
  r"""**Speciality.** Major upwelling on a *western* boundary.

**Speed.** Up to 3.5 m s⁻¹; appears within weeks because equatorial waves are fast.""", [G27], ["Western Boundary Current", "Monsoon", "Upwelling"], "web")
c("Indonesian Throughflow", ["ITF"],
  "The Pacific's overflow into the Indian Ocean.",
  r"Flow from the Pacific to the Indian Ocean through the Indonesian seas, carrying mass, heat and fresh water.",
  r"""**Driver.** Higher sea level in the western Pacific, set by the trades.

**Variation.** Increased with the strong trades of recent decades; assessed as multidecadal variability rather than a trend (AR6).""", [G27], ["Walker Circulation", "Atlantic Meridional Overturning Circulation"], "report")
c("Pacific Decadal Variability", ["PDO", "Pacific Decadal Oscillation", "IPO", "Interdecadal Pacific Oscillation"],
  "El Niño, remembered by a slow ocean.",
  r"Slow basin-wide variations of Pacific SST, ENSO-like but broader in latitude, without a distinct spectral peak.",
  r"""**Recipe.** ENSO teleconnection + random Aleutian Low + winter-to-winter memory + gyre adjustment.

**Effect.** Modulates global warming rate, drought in the western USA, monsoons.""", [G28], ["ENSO", "Reemergence of Winter Anomalies", "Red-Noise Null Hypothesis"], "report")
c("Atlantic Multidecadal Variability", ["AMV", "AMO", "Atlantic Multidecadal Oscillation"],
  "The North Atlantic's slow warm and cool spells, with several suspects.",
  r"Multidecadal variations of North Atlantic SST that remain after subtracting the forced signal.",
  r"""**Suspects.** Overturning, integrated weather noise, aerosols, imperfect subtraction.

**Positive phase.** Rain belt north, wet Sahel, more hurricanes.

**Not** a proven oscillation: broad spectrum.""", [G28], ["Atlantic Meridional Overturning Circulation", "Red-Noise Null Hypothesis", "Energy Flux Equator"], "report")
c("Red-Noise Null Hypothesis", ["Red noise test"],
  "Before you believe a cycle, ask what the dice would have shown.",
  r"The hypothesis that a climate record is a first-order autoregressive process $x_n=rx_{n-1}+\text{noise}$, against which cycles and regimes must be tested.",
  r"""**How treacherous.** With $r=0.6$, 43 % of 120-year random records have their strongest period at 40 years or more.

**Error to avoid.** Testing against white noise; showing only smoothed data.""", [G28], ["Hasselmann Stochastic Climate Model", "Pacific Decadal Variability", "Atlantic Multidecadal Variability"], "own-notes")
c("Rossby Wave Source", [],
  "The rain is on the equator; the wave starts in the subtropics.",
  r"Generation of vorticity by divergent flow acting on absolute vorticity, $-\nabla\cdot(\mathbf v_\chi\,\zeta_a)$.",
  r"""**Where.** At 20–30° latitude, where the outflow of tropical heating meets the strong vorticity gradient of the jet.

**Why important.** Explains how equatorial heating in easterlies reaches middle latitudes.""", [G29], ["Rossby Wave", "Pacific-North American Pattern", "Matsuno-Gill Response"], "own-notes")
c("Pacific-North American Pattern", ["PNA"],
  "High, low, high, low: from Hawaii to Florida.",
  r"Four-centred wave train over the North Pacific and North America; its positive phase is favoured by El Niño winters.",
  r"""**Weather.** Deep Aleutian Low, mild Alaska and western Canada, wet southern USA.

**Nature.** Preferred response at the exit of the Asian jet; nearly fixed in place.""", [G29], ["Rossby Wave Source", "ENSO", "Stationary Wave"], "report")
c("Tropical Tropospheric Warming", [],
  "In the tropics no one keeps warmth to himself.",
  r"The uniform warming of the tropical upper troposphere after El Niño, spread by equatorial waves within a week or two since horizontal temperature contrasts cannot persist at small $f$.",
  r"""**Consequence.** Convection over other tropical oceans is suppressed until their surface has warmed as well.""", [G29], ["Weak Temperature Gradient", "Equatorial Kelvin Wave", "ENSO"], "own-notes")
c("Signal-to-Noise of Teleconnections", ["Teleconnection significance"],
  "A teleconnection shifts the dice, it does not throw them.",
  r"Mean effect divided by the spread of single seasons, $s$; about $(2.8/s)^2$ events are needed to establish it.",
  r"""**Examples.** $s=1.2$: 6 events; 0.3: 88, more than a century of El Niños.""", [G29], ["Pacific-North American Pattern", "Red-Noise Null Hypothesis"], "own-notes")
c("Vertical Mixing Mechanism", ["Downward momentum mixing"],
  "Warm water stirs fast air down to the surface.",
  r"Increase of near-surface wind over warm water by enhanced turbulent mixing of momentum from aloft.",
  r"""**Fingerprint.** Stress divergence follows the downwind, stress curl the crosswind SST gradient.

**Size.** About 0.3 m s⁻¹ per K.""", [G30], ["Pressure Adjustment Mechanism", "Obukhov Length", "Wind Stress"], "paper")
c("Pressure Adjustment Mechanism", ["Lindzen-Nigam mechanism"],
  "Warm water makes light air, and air flows towards it.",
  r"Surface wind convergence over warm water caused by low pressure in the warmed boundary layer: convergence $\propto\nabla^2p\propto-\nabla^2T$.",
  r"""**Evidence.** Mean convergence over the Gulf Stream matches $\nabla^2p$ with correlation 0.70 (Minobe et al. 2008).""", [G30], ["Vertical Mixing Mechanism", "Matsuno-Gill Response"], "paper")
c("Eddy Killing", ["Relative wind effect", "Current feedback"],
  "Whichever way it blows, the wind brakes the whirl.",
  r"Damping of ocean eddies because wind stress depends on wind relative to the current; the wind work on the eddy is always negative.",
  r"""**Example.** 20 cm high eddy under 8 m s⁻¹: 13 cm of upwelling a day in the centre, energy lost over months to years.

**In models** it stabilises western boundary currents.""", [G30], ["Mesoscale Ocean Eddies", "Wind Stress", "Ekman Pumping"], "paper")
c("Marine Heatwave", ["Marine heatwaves", "MHW"],
  "A summer that the sea does not end.",
  r"At least five consecutive days with SST above the seasonally varying 90th percentile.",
  r"""**Budget.** Air–sea flux over a thin mixed layer, warm currents, less mixing from below.

**Trend.** 54 % more heatwave days a year from 1925 to 2016, mostly from the rise of the mean (Oliver et al. 2018).""", [G30], ["Mixed Layer", "Climate Anomaly", "ENSO"], "paper")
c("Weakening of the Tropical Overturning", ["Convective mass flux scaling"],
  "Each parcel carries more, so fewer parcels are needed.",
  r"$\delta M/M=\delta P/P-\delta q/q\approx2-7=-5$ % per kelvin.",
  r"""**Reason.** Vapour follows saturation, rain follows the radiative cooling of the air.

**Where.** Mostly in the Walker circulation, less in the Hadley cell.""", [G31], ["Clausius-Clapeyron Relation", "Walker Circulation", "Hadley Cell"], "paper")
c("Wet-Get-Wetter Scaling", ["Rich-get-richer", "E-P amplification"],
  "The same winds carry a heavier load.",
  r"$\delta(E-P)\approx0.07\,\delta T\,(E-P)$ if winds and relative humidity do not change.",
  r"""**Valid** over the oceans; recorded in salinity.

**Not valid** over land, and overruled wherever circulation shifts.""", [G31], ["Salinity Pattern Amplification", "Atmospheric Moisture Transport", "Clausius-Clapeyron Relation"], "paper")
c("Jet Tug of War", ["Tug of war on the storm track"],
  "The Arctic pulls the jet south, the tropical heights push it north.",
  r"Opposing influence of reduced low-level and increased upper-level temperature gradients on jets and storm tracks in a warming climate.",
  r"""**South.** Little surface amplification: poleward shift.

**North.** Nearly balanced: small, model-dependent changes.""", [G31], ["Baroclinic Instability", "Eddy-Driven Jet", "Tropical Widening"], "own-notes")
c("Argo Programme", ["Argo", "Argo floats"],
  "Robots that dive for ten days and phone home.",
  r"Global array of autonomous floats measuring temperature and salinity to 2000 m every ten days since 1999.",
  r"""**Yield.** Over two million profiles in twenty years; accuracy 0.002 °C and 0.01 in salinity.

**Extensions.** Deep Argo (6000 m), Biogeochemical Argo.""", [G32], ["Water Mass and T-S Diagram", "Climate Predictability"], "paper")
c("Parameterisation", ["Parameterization", "Subgrid parameterisation"],
  "What falls through the grid is replaced by a rule.",
  r"Representation of unresolved processes in a model by formulas that depend on resolved quantities.",
  r"""**Examples.** Convection, clouds, bulk fluxes, ocean mixing, ocean eddies.

**Cost of avoiding it.** Ten times finer cells cost about a thousand times more.""", [G32], ["Bulk Aerodynamic Formulas", "Eddy Diffusivity", "Climate Predictability"], "own-notes")
c("Climate Predictability", ["Predictability of the first and second kind"],
  "Nobody knows the weather of 15 July; everybody knows it is summer.",
  r"First kind: from the initial state, limited by error growth and memory. Second kind: of statistics, from boundary conditions such as CO₂.",
  r"""**Horizons.** Weather two weeks, MJO three to four, El Niño 6–12 months, subpolar Atlantic several years.""", [G32], ["Climate vs Weather", "Spring Predictability Barrier", "Madden-Julian Oscillation"], "own-notes")
# ---- added 2026-12-26 with the sections written from the books
def gc(n): return next(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(os.path.dirname(OUT), f"GC{n:02d} *.md")))
c("Ice Line Instability", ["Budyko ice line", "Small ice cap instability", "Large ice cap instability"],
  "A family that shares its income. As long as many earn, nobody freezes. When too few are left to earn, all go under together.",
  r"In an energy-balance model with ice–albedo feedback and heat transport $C(T-\bar T)$, the sunshine that holds the ice line at $x_s=\sin\varphi_s$ has a minimum. Ice lines equatorward of it are unstable.",
  r"""**Formula.** $Q(x_s)=\dfrac{(1+C/B)\,I_s}{\frac{\alpha+\beta}2s(x_s)+\frac CB\,m(x_s)}$, with $m$ the mean absorbed fraction.

**Why transport matters.** Without it every ice line is stable, but today's ice would reach 32°. With it the ice stays at 72°, and a Sun weaker by about 3 % gives a white Earth.

**Pitfall.** The margin depends strongly on $C/B$ and on clouds, which the model does not have.""", [gc(1)], ["Ice-Albedo Feedback", "Snowball Earth", "Poleward Energy Transport"], "book")
c("Ekman Spin-Down", ["Spin-down time", "Frictional spin-down"],
  "Stir tea and watch it stop: long before friction could diffuse through the cup, a slow circulation through the bottom layer has braked it.",
  r"Decay of a vortex by the secondary circulation of its frictional layer: $\tau_E=\dfrac{2H}{f\delta}$, with $\delta=\sqrt{2\nu/f}$ the Ekman depth and $H$ the depth of the vortex.",
  r"""**Chain.** Friction → inflow towards low pressure → ascent $w_E=\frac12\delta\zeta$ → the column above is squeezed → its spin falls.

**Size.** $\nu=10$ m² s⁻¹, $H=10$ km, mid-latitudes: 5 days. Diffusion alone would need four months.

**Pitfall.** In a tropical cyclone the same inflow brings the fuel. Friction brakes and feeds at once.""", [gc(4), gc(20)], ["Ekman Pumping", "Ekman Spiral", "Potential Vorticity"], "book")
c("Critical Level", ["Critical layer", "Critical line"],
  "A swimmer in a current that gets as fast as the swimmer: they never arrive, and tire out just before.",
  r"Height (or latitude) at which the mean wind equals the phase speed of a wave, $U=c$. There the vertical group velocity goes to zero and the wave is absorbed.",
  r"""**Transmission.** For $\mathrm{Ri}>\frac14$ the momentum flux beyond it is smaller by $e^{-2\pi\sqrt{\mathrm{Ri}-1/4}}$: 0.4 % at $\mathrm{Ri}=1$.

**What it does.** Momentum is deposited there. That is how the [[Quasi-Biennial Oscillation]] descends.

**Pitfall.** With strong waves and little damping the nonlinear critical layer can reflect.""", [gc(9)], ["Quasi-Biennial Oscillation", "Eliassen-Palm Flux", "Rossby Wave"], "book")
c("Ocean Thermostat", ["Sun-Liu model", "Dynamical ocean thermostat"],
  "A heated room whose window opens wider the hotter it gets. It works as long as it is cold outside.",
  r"Upwelling of cold water, driven by the trade wind that the east–west temperature contrast itself maintains, limits the warming of the tropical Pacific and increases the contrast while the deep water stays cold.",
  r"""**Three-box result.** With $\beta=\alpha(T_e-T_c)/c>1$: contrast $=(T_e-T_c)\dfrac{\sqrt\beta-1}\beta$, at most a quarter of $T_e-T_c$. Per degree of forcing the west warms by $1/\sqrt\beta$, the east by half of that.

**When it ends.** When the water of the undercurrent has warmed too, after some decades.

**Counter-force.** The [[Weakening of the Tropical Overturning]].""", [gc(11), gc(31)], ["Walker Circulation", "Bjerknes Feedback", "Weakening of the Tropical Overturning"], "book")
c("Nocturnal Low-Level Jet", ["Nocturnal jet", "Inertial oscillation of the boundary layer"],
  "A swing held back all day and released at sunset. At midnight it is on the other side.",
  r"Wind maximum a few hundred metres above ground at night. When turbulence stops after sunset, the frictional wind deficit rotates freely with period $2\pi/f$, and becomes an excess after half a period.",
  r"""**Size.** A day wind of 7 out of 10 m s⁻¹ gives up to 13 at night.

**Time.** Half a period: 8.5 h at 45°, 12 h at 30°, where it is in step with the day.

**Why it matters.** Moisture for nocturnal storms, wind power, spread of smoke.""", [gc(15)], ["Friction Velocity", "Logarithmic Wind Profile"], "book")
c("Stommel's Demon", ["Late-winter subduction", "Effective subduction period"],
  "A doorkeeper of the deep who works four weeks a year.",
  r"Selection of late-winter water by the seasonal cycle of the mixed layer: a parcel leaving the layer at $t_0$ reaches the thermocline only if $h(t_0)+w(t_w-t_0)>h_{\max}$ of the following winter.",
  r"""**Numbers.** Pumping 40 m a year and a winter layer of 150 m: a window of 25 days.

**Consequence.** Temperature, salinity and carbon of the thermocline are those of the *winter* surface, not of the annual mean.""", [gc(22), gc(17)], ["Ventilated Thermocline", "Mixed Layer", "Reemergence of Winter Anomalies"], "book")
c("Sea Ice Growth (Stefan's Law)", ["Stefan's law", "Stefan problem for sea ice"],
  "A lake knits its own blanket, and with every row it freezes more slowly.",
  r"Thickness of ice growing by conduction: $h=\sqrt{\dfrac{2k\,\Delta T\,t}{\rho_iL}}$.",
  r"""**Numbers.** 20 K below freezing: 17 cm in a day, 0.9 m in a month, 2 m in five months; less under snow.

**Consequence.** Thin ice and open leads lose ten to twenty times more heat than thick ice. Most salt is released where wind keeps the water open.""", [gc(23)], ["Sea Ice", "Surface Buoyancy Flux"], "own-notes")
c("Almost Intransitive System", ["Transitive system", "Intransitive system", "Lorenz 1984 model"],
  "A ball in a landscape with two valleys and weather that shakes it. How long must you watch before you know that there is a second valley?",
  r"Transitive: one set of long-term statistics. Intransitive: several, chosen by the starting point. Almost intransitive: one in the long run, but with stays so long that finite records differ without a cause.",
  r"""**Smallest example.** Lorenz's model of 1984 with three variables has two summers and one winter; with a seasonal cycle quiet and active summers alternate irregularly.

**Laboratory.** Rotating annulus with four or five waves at the same settings ([[Dishpan Experiments]]).

**Pitfall.** A shift in a short record proves neither forcing nor regimes. First test against [[Red-Noise Null Hypothesis|red noise]].""", [gc(25)], ["Deterministic Chaos", "Red-Noise Null Hypothesis", "Climate Predictability"], "book")
c("Dishpan Experiments", ["Rotating annulus", "Vacillation"],
  "Weather in a kitchen vessel on a turntable: rim warm, centre cold.",
  r"Laboratory flows in rotating, differentially heated water. The regime is set by the [[Thermal Rossby Number]]: above about 0.3 a symmetric Hadley flow, below it waves and storms.",
  r"""**What they settled.** Storms need neither moisture nor the β-effect. The Earth, at 0.03, lies far inside the wave regime.

**Vacillation.** Waves that pulsate with a fixed period; found by Hide in the annulus.""", [gc(6)], ["Thermal Rossby Number", "Baroclinic Instability", "Hadley Cell"], "book")
c("Empirical Orthogonal Function", ["EOF", "EOF analysis"],
  "The one photograph that, made brighter and darker in time, comes closest to the whole film.",
  r"Eigenvector of the covariance matrix of a field, $\sum_jC_{ij}e_j=\lambda e_i$. $\lambda$ is the variance explained by the pattern.",
  r"""**Traps.** Second and higher patterns are orthogonal by construction. Patterns with similar $\lambda$ mix: $\delta\lambda\approx\lambda\sqrt{2/N}$. The choice of region changes the result.

**Example.** Two stations with correlation $r$: "together" with $1+r$, "see-saw" with $1-r$. The see-saw is no discovery.""", [gc(28)], ["Pacific Decadal Variability", "Atlantic Multidecadal Variability", "Annular Mode"], "own-notes")
c("Equatorial Undercurrent", ["Cromwell Current", "EUC"],
  "Water pushed uphill by the wind runs back down beneath it, on a rail called the equator.",
  r"Eastward current in the thermocline on the equator, up to 1.5 m s⁻¹, 200 m deep in the west and 40 m in the east of the Pacific, driven by the pressure gradient that the trades maintain.",
  r"""**Why only there.** Off the equator the Coriolis force balances the gradient. An eastward current is steered back to the equator by $f$ of either side.

**Why it matters.** It supplies the cold tongue with water that left the subtropical surface about a decade earlier.""", [gc(26)], ["Equatorial Kelvin Wave", "Ocean Thermostat", "Recharge Oscillator"], "book")
c("Leeuwin Current", ["Eastern boundary current of the Indian Ocean"],
  "The only eastern boundary current that goes the wrong way: warm, to the pole, against the wind.",
  r"Poleward current off Western Australia, about 5 Sv, up to 1.5 m s⁻¹ in May, driven by an alongshore difference of about 0.5 m in steric height that overcomes the equatorward wind.",
  r"""**Why there.** Warm water through Indonesia raises the sea level in the north; cooling lowers it in the south.

**Consequence.** No upwelling, poor fishery, coral at 29°S. Strong in La Niña years.""", [gc(27)], ["Indonesian Throughflow", "Coastal Upwelling Balance", "Marine Heatwave"], "book")
c("Coastal Upwelling Balance", ["Coastal upwelling", "Coastal jet", "Poleward undercurrent"],
  "The wind pulls the tablecloth away from the wall, and what lies below comes up in the gap.",
  r"Alongshore wind $\tau$ removes $\tau/(\rho f)$ of surface water per metre of coast. It is replaced from 30–300 m depth within a deformation radius of the coast.",
  r"""**Numbers.** 0.1 N m⁻² at 15°: 2.6 m² s⁻¹; width 66 km; up to 3 m a day.

**Companions.** A surface jet with the wind and an undercurrent toward the pole.

**When it fails.** If the pressure gradient along the coast exceeds the wind ([[Leeuwin Current]]). Without local wind it can be made by a distant Kelvin wave (Ghana).""", [gc(21)], ["Upwelling", "Ekman Transport", "Rossby Radius of Deformation"], "book")
c("Sea Spray Aerosol", ["Sea salt aerosol", "Marine aerosol"],
  "Each bursting bubble throws a handful of salt into the sky.",
  r"Particles left by drops from bursting bubbles and torn crests. Mass flux about $1.37\times10^{-13}\,U_{10}^{3.41}$ kg m⁻² s⁻¹.",
  r"""**Size.** About 3.5 Gt a year; most of it falls back within hours.

**Climate.** Scatters sunlight and makes cloud drops in clean air, where clouds are most sensitive.

**Sensitivity.** 10 % more wind, 38 % more spray. Models differ by a factor of five.""", [gc(16)], ["Bulk Aerodynamic Formulas", "Gas Transfer Velocity"], "paper")
c("Data Assimilation", ["Variational assimilation", "Analysis (weather)", "Observation operator"],
  "Do not ask the satellite for the temperature. Ask the model what the satellite should see, and correct until both agree.",
  r"Estimate of the state $A$ that minimises $J=\frac12\Big[\frac{(F-A)^2}{\sigma_f^2}+\frac{(Y-H(A))^2}{\sigma_y^2}\Big]$: a compromise between a forecast $F$ and observations $Y$.",
  r"""**Linear case.** Weights in inverse proportion to the error variances; the result is better than either source.

**Pitfall.** Where nothing is measured the analysis is the old forecast. Trends may come from changes of the observing system.""", [gc(32)], ["Climate Predictability", "Argo Programme", "Bayes' Theorem"], "book")
# ---- GC33-GC36
c("Stratocumulus", ["Marine stratocumulus", "Low cloud deck"],
  "A grey ceiling a few hundred metres thick over cool water, stirred from the top.",
  r"Closed deck of low cloud below a strong temperature inversion in the subsidence regions west of the continents. Its top radiates away about 60 W m⁻² and the cold sinking air stirs the layer.",
  r"""**Why it cools the Earth.** White against dark sea, but almost as warm as the sea: more reflection, little greenhouse effect.

**Height.** $h=w_e/\mathcal D$, typically 1 km, with a memory of three days.

**Where it ends.** Over warmer water evaporation outweighs cooling at the top, the layer splits, and trade cumulus remains.""", [gc(33)], ["Cloud Radiative Effect", "Cloud-Top Entrainment", "Estimated Inversion Strength"], "book")
c("Estimated Inversion Strength", ["EIS", "Lower-tropospheric stability", "Trade inversion"],
  "The weight of the lid, measured without lifting it.",
  r"$\mathrm{EIS}=(\theta_{700}-\theta_0)-\Gamma_m(z_{700}-z_{LCL})$: stability of the lower troposphere minus the part that any moist adiabat would have.",
  r"""**Use.** The best single predictor of marine low cloud; inversion strength explains over 80 % of the seasonal variance (Klein et al. 2017).

**Under warming.** Grows by about 0.2 K per K of local sea warming, since the upper air follows the warmest seas.

**Pitfall.** The simple stability $\theta_{700}-\theta_0$ grows even without a stronger lid.""", [gc(33)], ["Stratocumulus", "Weak Temperature Gradient", "Pattern Effect"], "paper")
c("Cloud-Top Entrainment", ["Entrainment (atmosphere)", "Entrainment velocity"],
  "The deck eats its way up into dry air, and the dry air comes in with every bite.",
  r"Flow of air from above through the inversion into the mixed layer, $E=\rho w_e$. The jump condition: $-E\,\Delta A=F_B+\int S\,dz$ for each property $A$.",
  r"""**Size.** 2 to 6 mm s⁻¹, in balance with subsidence.

**Price.** Moistening the incoming air by 6 g kg⁻¹ takes 66 W m⁻² of evaporation at 4 mm s⁻¹.

**Counterpart in the sea.** [[Entrainment (Ocean Mixed Layer)]]: same equation, upside down.""", [gc(33)], ["Stratocumulus", "Entrainment (Ocean Mixed Layer)"], "book")
c("Cloud-Controlling Factors", ["Cloud controlling factor analysis"],
  "Do not ask the model what the clouds will do. Ask the clouds what they did, and the model only for the weather.",
  r"$\dfrac{dC}{dT_g}=\sum_i\dfrac{\partial C}{\partial x_i}\dfrac{dx_i}{dT_g}$: sensitivities from observations, changes of the large-scale factors from climate models.",
  r"""**Factors.** Sea temperature, inversion strength, subsidence, humidity above, downward longwave radiation, wind, cold advection.

**Result.** Tropical low clouds: $1.0\pm0.7$ W m⁻² K⁻¹ locally, $0.25\pm0.18$ in the global mean.

**Assumption.** Sensitivities are the same for weather and for climate.""", [gc(33)], ["Estimated Inversion Strength", "Stratocumulus", "Pattern Effect"], "paper")
c("Pattern Effect", ["SST pattern effect"],
  "It matters who in the family has the fever.",
  r"Dependence of the radiative feedback on *where* the sea warms. Warming in regions of deep convection strengthens the inversion over cool seas and increases low cloud; warming of the cool seas themselves removes it.",
  r"""**Consequence.** The Earth can look less sensitive while the eastern Pacific lags, and more sensitive later.

**Limit.** A negative low-cloud feedback needs about 1 K of EIS per K of sea warming, five times the usual ratio.""", [gc(33), gc(31)], ["Ocean Thermostat", "Cloud-Controlling Factors", "Estimated Inversion Strength"], "paper")
c("Sea Ice Insulation Feedback", ["Ice insulation feedback", "Thin ice growth feedback"],
  "The thinner the coat, the faster the body freezes, and what freezes becomes coat.",
  r"Less or thinner ice lets more heat out of the sea in winter. For the *ice* this is stabilising (thin ice grows quickly, below $h=k/F_T\approx0.7$ m). For the *air* it is a source of warming.",
  r"""**Why it matters.** It outweighs the albedo feedback as long as there is ice in winter, so summer ice has no tipping point.

**Pitfall.** One process, two signs: negative feedback on ice volume, positive on Arctic air temperature.""", [gc(34)], ["Sea Ice Growth (Stefan's Law)", "Ice-Albedo Feedback", "Polar Amplification"], "paper")
c("Seasonally Ice-Free State", ["Ice-free September", "Blue ocean event"],
  "A lake that is open in summer and frozen in winter, the size of a continent.",
  r"Climate in which the Arctic Ocean loses its ice in late summer and regains it in winter. 'Practically ice-free': less than 1 million km².",
  r"""**How it comes.** Gradually, about 3 m² of September ice per tonne of CO₂.

**What follows it.** In a one-column model a sudden loss of the winter ice at stronger warming, with hysteresis; in comprehensive models a fast but reversible decline.""", [gc(34)], ["Sea Ice Insulation Feedback", "Ice Line Instability", "Sea Ice"], "paper")
c("Arctic Air-Mass Transformation", ["Moist intrusion", "Radiatively clear and cloudy states"],
  "A warm guest who loses vapour, then warmth, and leaves as a stranger.",
  r"Cooling of moist mid-latitude air over ice: first a liquid cloud with a surface net loss near zero, after some days glaciation, a clear sky and a loss of about 40 W m⁻² with a surface inversion of 10–15 K.",
  r"""**Two states.** Arctic winter weather is either clear or cloudy, seldom between.

**Consequence.** Frequency of intrusions, not only their warmth, sets the winter mean.""", [gc(34)], ["Polar Amplification", "Atmospheric Moisture Transport", "Atmospheric Blocking"], "paper")
c("Atlantic Niño", ["Atlantic zonal mode", "Atlantic equatorial mode", "ATL3"],
  "El Niño's small sister: comes more often, stays shorter, and prefers the summer.",
  r"Warming of the eastern equatorial Atlantic (index: 3°S–3°N, 20°W–0°) through the [[Bjerknes Feedback]], with a maximum in June–August.",
  r"""**Why weak and short.** Narrow basin: adjustment in 120 days, short path for the wind, growth possible only in early summer.

**Effects.** Rain on the Guinea coast, late Sahel monsoon, weaker Indian monsoon, La Niña favoured half a year later.""", [gc(35)], ["Bjerknes Feedback", "Recharge Oscillator", "Benguela Niño", "Pantropical Interaction"], "paper")
c("Atlantic Meridional Mode", ["AMM", "Atlantic dipole", "Interhemispheric gradient mode"],
  "A seesaw across the equator, moved by evaporation.",
  r"Opposite temperature anomalies of the northern and southern tropical Atlantic with winds toward the warmer side, maintained by the [[Wind-Evaporation-SST Feedback]]; peak in March–May.",
  r"""**Threshold.** About 0.9 m s⁻¹ of wind per kelvin balances damping: close to neutral.

**Origin.** Often a winter of strong or weak North Atlantic trades whose signal reaches the equator in spring.

**Effects.** Rain or drought in north-east Brazil, hurricane seasons.""", [gc(35)], ["Wind-Evaporation-SST Feedback", "North Atlantic Oscillation", "Intertropical Convergence Zone"], "paper")
c("Benguela Niño", ["Benguela warm event"],
  "Tropical water where penguins live.",
  r"Southward advance of warm water along Angola and Namibia, usually started by weak trades in the western equatorial Atlantic: Kelvin wave along the equator, then along the coast.",
  r"""**Time.** Five to seven weeks from cause to effect.

**Effects.** Collapse of the fishery, rain in the desert.""", [gc(35)], ["Atlantic Niño", "Equatorial Kelvin Wave", "Coastal Upwelling Balance"], "paper")
c("Pantropical Interaction", ["Interbasin interaction", "Tropical basin interaction"],
  "Three rooms with thin walls.",
  r"Mutual influence of the tropical Pacific, Atlantic and Indian Oceans through the Walker circulation and equatorial atmospheric waves.",
  r"""**Examples.** El Niño warms the northern tropical Atlantic in the following spring; an Atlantic Niño favours La Niña; a warm Indian Ocean ends El Niño early.

**Tool.** Pacemaker experiments: one ocean follows observations, the rest is free. The Atlantic explains about a quarter of Indo-Pacific temperature variance.""", [gc(35), gc(26)], ["Atlantic Niño", "Indian Ocean Basin Mode", "Walker Circulation"], "paper")
c("Coupled Model Bias", ["Tropical Atlantic warm bias", "Coupled bias"],
  "A feedback amplifies what it is given, signal or mistake.",
  r"Systematic error of the mean state in coupled climate models that is maintained by the same loops which produce natural variability.",
  r"""**Example.** South-east tropical Atlantic too warm: too little low cloud, weak coastal upwelling, a front 10° too far south.

**Diagnosis.** Compare with runs with prescribed sea temperature: an error that remains belongs to the atmosphere.""", [gc(35), gc(33)], ["Double ITCZ", "Parameterisation", "Bjerknes Feedback"], "paper")
c("Dansgaard-Oeschger Events", ["Dansgaard–Oeschger events", "D-O events", "Stadial and interstadial"],
  "A saw drawn by the ice: up in decades, down in a thousand years.",
  r"Abrupt warmings of Greenland by 5–16 °C during the last ice age, followed by slow cooling and a sudden return to the cold state (stadial). 25 are counted in the last glacial cycle.",
  r"""**Reach.** Rain belt, monsoons and methane changed at the same time; Antarctica answered slowly and with the opposite sign.

**Condition.** Mostly with ice sheets of middle size.

**Cause.** Changes of the overturning with sea ice as amplifier; the trigger is open.""", [gc(36)], ["Thermal Bipolar Seesaw", "Heinrich Stadial", "Relaxation Oscillation"], "paper")
c("Heinrich Stadial", ["Heinrich event", "Ice-rafted debris"],
  "Stones on the floor of the Atlantic that only icebergs can have carried.",
  r"Long, very cold phase of the ice age with massive discharge of icebergs, mainly from Hudson Strait. Six are known in the last glacial period and its end.",
  r"""**Circulation.** Overturning very weak or stopped, rain belt south by 1–2° in the zonal mean, northern trades stronger, southern weaker, Antarctica warmer by 2–3 °C.

**Order.** Some evidence puts the cooling *before* the icebergs.""", [gc(36)], ["Dansgaard-Oeschger Events", "Drake Passage Effect", "Intertropical Convergence Zone"], "paper")
c("Thermal Bipolar Seesaw", ["Bipolar seesaw", "Thermal seesaw"],
  "One side jumps, the other side leans.",
  r"$\tau\,\dot S=-N(t)-S$ with $\tau\sim1000$ years: southern temperature $S$ integrates the state $N$ of the northern Atlantic, with the opposite sign.",
  r"""**Consequence.** The slope in Antarctica mirrors the state in Greenland. The longer the northern cold, the larger the southern warming.

**Limit.** Models with a stopped overturning give only 0.5 °C in Antarctica; the Southern Ocean must take an active part.""", [gc(36)], ["Dansgaard-Oeschger Events", "Red-Noise Null Hypothesis", "Residual Overturning"], "paper")
c("Green Sahara", ["African Humid Period"],
  "Hippos where today there is sand, and all by a shift of the seasons.",
  r"Humid phase of northern Africa, about 11,000 to 5,000 years ago, caused by stronger northern summer insolation and amplified by vegetation, soil moisture and less dust.",
  r"""**Test for models.** With the right orbit alone they bring too little rain, in all generations so far.

**Transitions.** Faster than the forcing; the north dried thousands of years before the south.""", [gc(36)], ["Precession of the Equinoxes", "Monsoon Onset", "Relaxation Oscillation"], "paper")
c("Relaxation Oscillation", ["Slow-fast oscillation", "Self-sustained oscillation"],
  "A bucket that fills slowly and tips quickly.",
  r"Oscillation of a fast variable with two stable states that drives a slow store, which in turn ends each state: $\tau_f\dot q=q-q^3-S+F$, $\tau_s\dot S=\mathrm{sign}(q)\,S_0-S$ with $\tau_s\gg\tau_f$.",
  r"""**Marks.** Sudden jumps, slow drifts, a period set by the slow part, no external beat needed.

**Window.** Exists only for intermediate $F$; outside, the system stays in one state.

**Elsewhere.** Heartbeat, geysers, stick–slip of glaciers and faults.""", [gc(36)], ["Salt-Advection Feedback", "Dansgaard-Oeschger Events", "Recharge Oscillator"], "own-notes")
c("Climate Proxy", ["Palaeoclimate proxy", "Proxy record"],
  "A witness who does not know what they saw.",
  r"Measurable property of ice, mud, stalagmites or wood that depends on a past climate variable, and always on something else too.",
  r"""**Rule.** One record suggests, agreement of records with *different* weaknesses convinces.

**Trap.** Seasonality: a record that forms in summer knows nothing of winter.""", [gc(36)], ["Dansgaard-Oeschger Events", "Heinrich Stadial"], "paper")
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); have = {os.path.basename(p)[:-3].lower(): p for p in glob.glob(ROOT + "/[01]*/**/*.md", recursive=True)}
    made = 0
    names=[k["title"] for k in C]; dup={n for n in names if names.count(n)>1}
    if dup: raise SystemExit(f"defined twice: {dup}")
    for k in C:
        p = os.path.join(OUT, k["title"] + ".md"); other = have.get(k["title"].lower())
        if other and os.path.abspath(other) != p: print("EXISTS ELSEWHERE, skipped:", other); continue
        only = [x[7:] for x in sys.argv if x.startswith("--only=")]   # --force rewrites all and drops "Across subjects": re-run cross_links.py --apply after it
        if only and k["title"] not in only: continue
        if os.path.exists(p) and not only and "--force" not in sys.argv: continue
        t = ["---", f'title: "{k["title"]}"', "aliases: [" + ", ".join(f'"{a}"' for a in k["aliases"]) + "]", "subject: climate", "subvault: global-circulation", "type: concept", f"by: [{'own-notes' if k['by']=='own-notes' else k['by']+', own-notes'}]", "status: draft",
             f"tags: [subject/climate, subvault/global-circulation, type/concept, {'' if k['by']=='own-notes' else 'src/'+k['by']+', '}src/own-notes, status/draft]", "---", f"# {k['title']}", "", "> [!intuition] In one picture", "> " + k["picture"], "", "> [!key] Definition", "> " + k["definition"], "", k["body"], "",
             "Used in: " + ", ".join(f"[[{u}]]" for u in k["used"]) + ". Related: " + " · ".join(f"[[{r}]]" for r in k["related"]) + ".", "", "## Linked from", "```dataview", "LIST FROM [[]] AND -#type/moc SORT file.name ASC", "```", ""]
        open(p, "w").write("\n".join(t)); made += 1
    print("written", made, "of", len(C))
