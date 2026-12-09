---
title: Aliasing
aliases: ["aliasing", "folding", "wagon-wheel effect"]
subject: foundations
type: concept
scope: [extra-beyond]
by: [own-notes]
status: draft
tags: [subject/foundations, type/concept, extra/beyond, src/own-notes, status/draft]
---
# Aliasing

> [!result] Key facts
> Apparent frequency $=\lvert\nu-f_s\,\mathrm{round}(\nu/f_s)\rvert$. 9 Hz sampled at 10 Hz appears at 1 Hz; a 40 m wavelength on a 30 m DEM appears as 120 m.

> [!intuition] In one picture
> Frequencies above the Nyquist frequency are folded onto lower ones and cannot be told apart from them.

> [!derivation]+ Why two different frequencies give the same readings · 🔵 Extra beyond
> Sample at $t_n=n/f_s$ with integer $n$. Let the two frequencies differ by $m f_s$, where $m$ is another integer. Their complex sinusoidal samples have ratio
> $$
> \frac{e^{2\pi i(f+mf_s)t_n}}{e^{2\pi ift_n}}
> =e^{2\pi i mf_s(n/f_s)}
> =e^{2\pi i mn}=1 .
> $$
> - Taking real parts proves equality for cosine samples. For $f_s=10$ Hz and $f=9$ Hz, subtract one sampling frequency to get $-1$ Hz.
> - Since $\cos(-\theta)=\cos\theta$, the same cosine samples fit a $1$ Hz signal. A restriction on the original bandwidth supplies the information needed to choose between them.

## In this vault
Slopes and curvature from a coarse DEM; seasonal cycle aliasing in monthly-sampled records.

> [!pitfall] Watch out
> Cannot be undone after sampling.

Used in: [[Fourier and Laplace Transforms]]. Related: [[Sampling Theorem]] · [[Discrete Fourier Transform]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
