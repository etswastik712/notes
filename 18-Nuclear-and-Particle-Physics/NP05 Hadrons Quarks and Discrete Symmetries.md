---
title: "NP05 Hadrons Quarks and Discrete Symmetries"
subject: nuclear-particle
type: chapter
chapter: 5
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GT11 Matrix Lie Groups and Colour Representations]]","[[QM15 Angular Momentum Addition and Identical Particles]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP05 Hadrons Quarks and Discrete Symmetries

◀ [[NP04 Scattering Form Factors and Detectors]] · [[Nuclear and Particle Physics - Course Map]] · [[NP06 QCD Phenomenology and Partons]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Particle families, flavour and isospin multiplets, meson/baryon spectroscopy and discrete symmetries.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Construct charge, strangeness and baryon number from quark content.
> - Apply parity and charge conjugation to simple particle states.

## Choose the quantum numbers that track the interaction

<span class="scope-extra-book">extra · book</span> *Griffiths chs. 1–2, 4–5; Avtar group.product-representations*

Quarks and leptons are spin-half matter fields. Hadrons are colour-neutral composite states. The valence picture of a baryon uses three quarks, and an ordinary meson uses a quark and an antiquark. Gluons and sea quarks contribute to the full state. For light quarks $Q_u=+2/3$, $Q_d=Q_s=-1/3$ in units of $e$. Quarks contribute baryon number $1/3$, and strange quarks contribute strangeness $-1$. Antiquarks reverse the signs.

> [!example] Two strange hadrons · 🔵 Extra beyond
> $\Lambda^0$ has valence content $uds$, so charge $0$, baryon number $1$, strangeness $-1$. $K^+$ has $u\bar s$ with charge $+1$, baryon number $0$ and strangeness $+1$. The opposite strange signs are a useful check in strong production.

Isospin treats $u,d$ as a doublet. Neglect their small mass difference and electromagnetism and the strong interaction approximately respects this SU(2). Proton and neutron form a doublet and pions a triplet. The approximate flavour SU(3) of $u,d,s$ gives octets and decuplets, with larger breaking from the strange-quark mass. Flavour SU(3) relates different quark types. Colour SU(3) is a gauge symmetry acting on each type and generates the QCD interaction.

> [!intuition] Sort the same cards by two independent labels
> One label says which quark flavour is present. Another labels its internal colour component. Multiplying or rearranging the flavour multiplets does not change the requirement that physical hadrons be colour singlets.

Spin, spatial, flavour and colour factors together give the correct exchange symmetry. The $\Delta^{++}$ with three $u$ quarks in a spatially symmetric spin-$3/2$ state is compatible with Pauli exchange because its colour factor is antisymmetric. Heavy quarkonium can sometimes be modelled by a short-range attractive potential joined to confinement physics. In light hadrons relativistic and chiral effects are more significant. The valence picture explains quantum numbers more directly than it predicts masses.

## Parity, charge conjugation, time reversal and CP

<span class="scope-extra-book">extra · book</span> *Griffiths chs. 1–2, 4–5; Avtar group.product-representations*

Parity sends $\mathbf x\to-\mathbf x$; a relative orbital state of angular momentum $L$ contributes $(-1)^L$. A $q\bar q$ pair carries $P=(-1)^{L+1}$. For a neutral self-conjugate $q\bar q$ eigenstate, $C=(-1)^{L+S}$. Charge conjugation exchanges particles with antiparticles and flips charges. Time reversal reverses momenta and angular momenta and is antiunitary. The CPT theorem assumes locality, Lorentz invariance and ordinary unitary QFT. CP may still be violated, as neutral kaon mixing and decays demonstrate.

> [!example] Classify a vector quarkonium state · 🔵 Extra beyond
> For $L=0,S=1$ the total $J=1$. Then $P=-1$ and $C=-1$, giving $1^{--}$. For $S=0$ at the same $L$ one gets $0^{-+}$. The different spin assignments help explain distinct decay patterns.


![[fig_np05_flavour.png|650]]
*The light baryon octet is organised by isospin projection and strangeness.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Quark flavours"] --> B
  B["Composite states"] --> C
  C["Symmetry multiplets"] --> D["Decay selection rules"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Flavour organises approximate multiplets and colour confines physical hadrons to singlets. Discrete symmetries constrain allowable amplitudes and diagnose weak-interaction effects.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find charge and baryon number for $udd$.
2. Find $J^{PC}$ for neutral flavour-self-conjugate $q\bar q$ with $L=S=0$.

> [!example]- Solutions
> 1. $0$ and $1$, the neutron valence assignment.
> 2. $0^{-+}$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] chs. 1–2, 4–5.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on hadrons and symmetries.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/representations.pdf#page=30|Avtar, Product representations and selection rules (group.product-representations), PDF p. 30]].

