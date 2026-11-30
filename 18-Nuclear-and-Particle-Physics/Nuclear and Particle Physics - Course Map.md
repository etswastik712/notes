---
title: Nuclear and Particle Physics - Course Map
subject: nuclear-particle
type: moc
scope: [extra-book, extra-beyond]
status: draft
tags: [subject/nuclear-particle, type/moc, extra/book, extra/beyond, status/draft]
---
# Nuclear and Particle Physics · Course Map

There are two routes through the same physics. Start from measured nuclear masses, levels and lifetimes to infer how nucleons bind. Start from collision debris to infer which elementary fields interacted. The two routes meet at the strong interaction and at the habit of selecting an appropriate description for the energy scale.

**Depth.** *NPP I* is final-year undergraduate. *Advanced NPP* develops postgraduate core calculations and the Standard Model. See the official [IISER Pune curriculum](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf) and [PH4154 opening lecture](https://sites.iiserpune.ac.in/~sdube/ph4154/Lecture1.pdf) for the institutional context. The reading order here is for self-study.

**Canvas.** [[Nuclear and Particle Physics - Course Map.canvas|Follow the course on the canvas]].

~~~mermaid
flowchart LR
  A["Resolution, thresholds and observables"] --> B["Nuclear stability and models"]
  A --> C["Scattering and detector signals"]
  B --> D["Decays and reactions"]
  C --> E["Quarks, flavours and colour"]
  D --> F["Weak interaction"]
  E --> F
  F --> G["Standard Model"]
~~~

| Chapter | Depth | Main question |
|---|---|---|
| [[NP01 Scales Relativistic Kinematics and Thresholds]] | NPP I | What can a given probe resolve or produce? |
| [[NP02 Nuclear Binding and Nuclear Models]] | NPP I | What do masses, radii and level spacings reveal? |
| [[NP03 Nuclear Decay and Reaction Rates]] | NPP I | Which processes are allowed, and what sets their rates? |
| [[NP04 Scattering Form Factors and Detectors]] | NPP I | How do angles, rates and tracks turn into evidence? |
| [[NP05 Hadrons Quarks and Discrete Symmetries]] | NPP I | Which quantum numbers organise and constrain particles? |
| [[NP06 QCD Phenomenology and Partons]] | Advanced NPP | How do jets, deep inelastic scattering and running test QCD? |
| [[NP07 Weak Interactions Mixing and Neutrinos]] | Advanced NPP | How do chirality, flavour change and interference enter data? |
| [[NP08 The Standard Model in Measurements]] | Advanced NPP | How do the three gauge sectors show up in measurements? |
| [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]] | Advanced NPP | How do partial waves, line strengths and stellar temperatures affect rates? |

## Prerequisites and reading

- Use [[ED11 Relativistic Electrodynamics]] for boosts and four-momentum, [[QM07 The Finite Square Well]] and [[QM08 Quantum Tunnelling]] for nuclear states and alpha decay, and [[CM05 Scattering]] for the differential cross section.
- Use [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] for spinors and [[QM15 Angular Momentum Addition and Identical Particles]] for the shell model. [[GT11 Matrix Lie Groups and Colour Representations]] owns the underlying group theory.
- **Particle spine:** Griffiths, *Introduction to Elementary Particles*, 2nd ed. Start with the classification and kinematics, then use the chapters on symmetries, strong and weak interactions and gauge theory. Use Martin & Shaw for a second explanation and the [Particle Data Group reviews](https://pdg.lbl.gov/) when you need measured values or conventions.
- **Nuclear spine:** Krane, *Introductory Nuclear Physics*. Martin & Shaw and Povh et al. are helpful for drawing the nuclear–particle connection. Aitchison & Hey is a second route into electroweak gauge theory after the first QFT pass.
- Read [[QF06 Perturbation Theory and QED Scattering]] after NP01 and NP04. For colour algebra, running and gauge fields, return to [[QF10 Yang–Mills Fields and Gauge Fixing]] and [[QF11 QCD and Colour Dynamics]]. See [[Advanced Physics Coverage and Sources]] for the detailed crosswalk.
