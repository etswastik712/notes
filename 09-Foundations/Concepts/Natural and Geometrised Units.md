---
title: "Natural and Geometrised Units"
subject: foundations
type: concept
status: draft
scope: [extra-book, extra-beyond]
tags: [subject/foundations, type/concept, extra/book, extra/beyond, src/book, status/draft]
---
# Natural and Geometrised Units

> [!syllabus] 🟡 Extra · book
> Griffiths ch. 3; Schutz §1.3. Derivation and context in [[Dimensional Analysis]].

> [!result] Result
> - Particle theory uses $\hbar=c=1$ so energies, masses and momenta have the same dimension, and inverse length or time also has energy dimension.
> - Restore distance with $\hbar c\simeq197.33\,\mathrm{MeV\,fm}$. In GR, $G=c=1$ gives a physical mass $M_{\rm SI}$ a length $GM_{\rm SI}/c^2$.
> - One solar mass corresponds to about $1.477$ km in this convention. Always state which constants are set to one.
> - Metric signature is a separate convention.

> [!intuition]
> Using light-seconds lets a time interval and a distance use the same numerical scale. Setting a constant to one chooses scales that make the conversion automatic.

> [!derivation]+ Why one convention turns energy into inverse length and another turns mass into length
> **1. Start with a measured wave.** Its phase $kx-\omega t$ is dimensionless, so $k$ has units of inverse length.
>
> - The quantum relations $p=\hbar k$ and $E=\hbar\omega$ turn wave numbers and frequencies into momenta and energies.
> - For a massless particle in vacuum, $E=pc$, hence $k=E/(\hbar c)$. The length $1/k$ is the distance for one radian of phase.
> - The full wavelength is $2\pi/k$.
>
> **2. Recover ordinary units from an inverse-energy length.** If a natural-unit calculation returns a length in $\mathrm{MeV}^{-1}$, multiply by $\hbar c$ in $\mathrm{MeV\,fm}$ to obtain femtometres.
>
> - To convert an inverse-energy *time* use $\hbar$ in $\mathrm{MeV\,s}$. The units on the desired answer determine the conversion.
>
> **3. In gravity start from a different measurement.** The dimensionless Newtonian potential comparing gravitational and rest energy is $GM/(rc^2)$.
>
> - The numerator $GM/c^2$ must itself be a length. Calling that length $M$ makes the potential simply $M/r$ in geometrised units.
> - The exterior Schwarzschild horizon in those units is at $r=2M$. The factor of two follows from the metric solution in [[GR05 Schwarzschild Geometry and Classical Tests]].

> [!example] Check a missing factor of $2\pi$ · 🔵 Extra beyond
> - A photon with $E=100\,\mathrm{MeV}$ has $1/k=(197.33/100)\,\mathrm{fm}=1.97\,\mathrm{fm}$. Adjacent wave crests are $2\pi/k\simeq12.4\,\mathrm{fm}$ apart.
> - Either length can appear in a discussion of resolution. Stating which definition is used makes the numerical answer reproducible.

Use alongside [[NP01 Scales Relativistic Kinematics and Thresholds]], [[QF02 Relativistic Fields Modes and Propagators]] and [[GR05 Schwarzschild Geometry and Classical Tests]].

## Linked from

```dataview
LIST FROM [[]]
```
