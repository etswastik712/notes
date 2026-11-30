---
title: "GR09 Rindler Horizons and Constant Curvature Spacetimes"
subject: gravitation
type: chapter
chapter: 9
part: "III · GR II"
depth: "GR II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR02 Spacetime Clocks Light Cones and Redshift]]","[[GR04 Einstein Equation and the Newtonian Limit]]","[[GR08 Horizons Kerr Geometry and Compact Stars]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR09 Rindler Horizons and Constant Curvature Spacetimes

◀ [[GR08 Horizons Kerr Geometry and Compact Stars]] · [[Gravitation - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Uniform acceleration, Rindler horizons, global versus patch descriptions, de Sitter and anti-de Sitter.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive the Rindler metric directly from flat spacetime.
> - Use the sign of $\Lambda$ to compare de Sitter and anti-de Sitter geometry.

## A horizon from an accelerated observer

<span class="scope-extra-book">extra · book</span> *Carroll `7–8; Tong `4 and 6; IISER Pune Advanced Gravitation outline*

Set $c=1$ and in the Minkowski right wedge write $T=\rho\sinh\eta$, $X=\rho\cosh\eta$ with $\rho>0$. Differentiate and subtract to get $-dT^2+dX^2=-\rho^2d\eta^2+d\rho^2$. Constant $\rho$ observers have proper time $\tau=\rho\eta$ and worldlines $X^2-T^2=\rho^2$. Differentiating twice with respect to $\tau$ gives proper acceleration with norm $1/\rho$. The null lines $X=\pm T$ bound the chart. A worldline kept accelerated forever cannot receive all signals that inertial observers can exchange. A flat-spacetime Riemann measurement stays zero throughout the region.

> [!intuition] Who has access to the signal?
> An observer who keeps accelerating away approaches a null path but remains timelike. Some light signals can never catch that observer. Changing the observer or ending the acceleration changes this causal access.

> [!example] Compare two stationary clocks · 🔵 Extra beyond
> At $\rho_2=2\rho_1$, equal increments in $\eta$ contain twice as much proper time on the upper trajectory, and its proper acceleration is half as large. Near a nonextremal stationary horizon a suitable local radial-time metric approaches this form to leading order.

## Vacuum curvature set by the cosmological constant

<span class="scope-extra-book">extra · book</span> *Carroll `7–8; Tong `4 and 6; IISER Pune Advanced Gravitation outline*

With $T_{\mu\nu}=0$ in four dimensions, trace-reverse the Einstein equation to obtain $R_{\mu\nu}=\Lambda g_{\mu\nu}$. Maximal symmetry further fixes $R_{\mu\nu\rho\sigma}=K(g_{\mu\rho}g_{\nu\sigma}-g_{\mu\sigma}g_{\nu\rho})$ with $K=\Lambda/3$. For $\Lambda=+3/L^2$, de Sitter has a static patch with $f=1-r^2/L^2$ and a cosmological horizon at $r=L$. Its flat expanding slicing has $a\propto e^{t/L}$ in $c=1$ units. An observer has access to a bounded region even though a global chart covers more.

For $\Lambda=-3/L^2$ the anti-de Sitter static factor is $f=1+r^2/L^2$. Radial light travel from $r=0$ to the conformal boundary takes coordinate time $\int_0^\infty dr/(1+r^2/L^2)=\pi L/2$. The boundary is timelike, and a well-posed global wave evolution needs suitable boundary conditions. In the universal cover the periodic time of the simple embedding is unwrapped. De Sitter and anti-de Sitter diagram boundaries have different causal characters.

> [!example] Sign and scale · 🔵 Extra beyond
> For $L=10$ in length units, $R=+0.12$ in inverse-length squared for de Sitter and $-0.12$ for anti-de Sitter. The radial AdS light time from the centre to conformal infinity is $5\pi$ in the corresponding time units.


![[fig_gr09_rindler.png|650]]
*Uniformly accelerated worldlines approach null asymptotes within one Rindler wedge.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Observer trajectory"] -->
  B["Causal patch"] -->
  C["Constant curvature"] -->
  D["Boundary and horizons"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> A uniformly accelerated observer has a horizon even in flat spacetime. A cosmological constant sets the curvature scale of maximally symmetric spacetime. Different coordinate patches expose different parts of their causal diagrams.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Compute $R$ for vacuum $\Lambda=-3/L^2$ in four dimensions.
2. Does a finite-radius zero of the de Sitter static lapse make the curvature diverge?

> [!example]- Solutions
> 1. $R=4\Lambda=-12/L^2$.
> 2. No. The coordinate boundary is a horizon and the curvature scalars stay constant.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] `7–8, horizon charts and cosmological solutions.
- [David Tong, General Relativity](https://www.davidtong.org/teaching/general-relativity/), `4 and 6.
- [IISER Pune curriculum, Advanced Gravitation](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf), course depth.

