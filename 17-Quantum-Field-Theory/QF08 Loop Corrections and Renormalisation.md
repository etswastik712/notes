---
title: "QF08 Loop Corrections and Renormalisation"
subject: qft
type: chapter
chapter: 8
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF07 Path Integrals and Semiclassical Physics]]","[[QF06 Perturbation Theory and QED Scattering]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF08 Loop Corrections and Renormalisation

◀ [[QF07 Path Integrals and Semiclassical Physics]] · [[Quantum Field Theory - Course Map]] · [[QF09 Running Couplings and Effective Actions]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** One-loop scalar integrals, power counting, counterterms, schemes, QED Ward identity and soft cancellation.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Diagnose a superficially divergent graph.
> - Separate a regularisation convention from a physical renormalisation condition.

## Diagnose the ultraviolet behaviour

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7 and 10; Schwartz Part III*

A scalar propagator behaves as $1/k^2$ at large Euclidean loop momentum. For connected $4$-dimensional $\phi^4$, the superficial degree is $D=4L-2I$. The topology gives $L=I-V+1$ and leg counting gives $4V=2I+E$. Thus $D=4-E$. Candidate UV counterterms have at most four fields, with derivative terms constrained by dimension and symmetry. A six-point graph overall converges by power counting but can contain divergent two- or four-leg subdiagrams.

> [!intuition] A loop samples unresolved structure
> Its integration includes wavelengths much shorter than those of external particles. The external momenta can often be expanded relative to the large loop momentum. The divergent pieces then look like local terms in the Lagrangian.

## Reduce a scalar bubble

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7 and 10; Schwartz Part III*

For Euclidean momentum $p$, combine denominators with $1/(AB)=\int_0^1 dx/[xA+(1-x)B]^2$. Shift loop momentum to obtain $k^2+\Delta$ with $\Delta=m^2+x(1-x)p^2$. In $d=4-\epsilon$,
$$
\mu^\epsilon\int\frac{d^dk}{(2\pi)^d}\frac{1}{(k^2+\Delta)^2}
=\frac{\mu^\epsilon\Gamma(\epsilon/2)}{(4\pi)^{2-\epsilon/2}}\Delta^{-\epsilon/2}
=\frac{1}{16\pi^2}\left(\frac{2}{\epsilon}-\gamma_E+\ln4\pi-\ln\frac{\Delta}{\mu^2}+O(\epsilon)\right).
$$
To derive the gamma factor, insert $1/(k^2+\Delta)^2=\int_0^\infty ds\,s e^{-s(k^2+\Delta)}$ and do the Gaussian momentum integral. The pole is independent of $p$, so a local $\phi^4$ counterterm cancels it in the four-point function. Each of the three channels contributes a symmetry factor $1/2$. In $\overline{\rm MS}$ remove the pole and its conventional constants. In an on-shell scheme fix physical pole mass and residues by conditions directly on the propagator and amplitudes. Physical predictions agree to the calculated order after parameter conversion.

> [!example] A cutoff check · 🔵 Extra beyond
> At $p=0$ the radial bubble integral with a cutoff is $(16\pi^2)^{-1}[\ln(1+\Lambda^2/m^2)+m^2/(\Lambda^2+m^2)-1]$. With $\Lambda/m=10$ the bracket is $3.625$. Differentiating for $\Lambda\gg m$ gives $2/\Lambda$, consistent with logarithmic scaling.

## QED and different origins of divergences

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7 and 10; Schwartz Part III*

The physical mass follows from the propagator pole, its residue fixes field strength, and the renormalised charge needs a measurement or subtraction convention. Vertex and fermion field renormalisations in QED satisfy $Z_1=Z_2$ by the Ward–Takahashi identity. The photon vacuum polarisation is transverse. In momentum space it has tensor structure $(q^2\eta_{\mu\nu}-q_\mu q_\nu)\Pi(q^2)$ up to overall sign. Gauge-respecting regularisation and consistent counterterms retain these relations.

Soft photon divergences come from low energy. Real emission below experimental resolution and virtual corrections both contribute to the same inclusive rate. Their infrared singularities cancel in the combined quantity. Soft logarithms and resolution dependence can remain. UV renormalisation sets short-distance parameters; it does not perform this real–virtual combination.

> [!example] Identify the regulator to remove · 🔵 Extra beyond
> $\int_m^\Lambda dk/k=\ln(\Lambda/m)$ grows as the upper limit $\Lambda$ rises. $\int_\lambda^E dk/k=\ln(E/\lambda)$ grows as the lower regulator falls. Both are logarithms, but the first models a UV effect and the second an infrared effect.


![[fig_qf08_loop.png|650]]
*The four-dimensional radial integrand of a scalar bubble tends to $1/k$ at high momentum, giving a logarithm.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Large-loop momenta"] --> B
  B["Regularised amplitudes"] --> C
  C["Counterterms"] --> D["Finite observables"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Power counting detects candidate UV divergences. Regularisation defines intermediate expressions. Counterterms absorb local UV contributions, while soft infrared effects cancel only in inclusive quantities with the appropriate resolution.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is $D$ for a six-point graph in four-dimensional $\phi^4$ theory?
2. Which equality does the QED Ward identity enforce in common renormalisation notation?

> [!example]- Solutions
> 1. $D=-2$. Subgraphs can still diverge.
> 2. $Z_1=Z_2$ for the vertex and fermion wavefunction factors.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `6.1–6.5, 7.1, 7.4–7.5, 10.1–10.4.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] Part III, regulator dependence and loops.

