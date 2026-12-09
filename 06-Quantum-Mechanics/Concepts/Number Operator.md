---
title: Number Operator
aliases: ["N operator"]
subject: qm
type: concept
scope: [taught, extra-beyond]
by: [lecture-notes]
status: draft
tags: [subject/qm, type/concept, taught, extra/beyond, src/lecture-notes, status/draft]
---
# Number Operator

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-beyond">extra · beyond</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** implicit in [[Tutorial2.pdf#page=1|Tutorial II eq. 4]]. · 🔵 **extra · beyond:** the name and the norm calculation.

> [!definition] Definition
> $\hat N=\hat a_+\hat a_-$, $\hat N\psi_n=n\psi_n$, $\hat H=\hbar\omega(\hat N+\tfrac12)$. $\|\hat a_+\psi_n\|^2=n+1$, $\|\hat a_-\psi_n\|^2=n$.

> [!intuition] In one picture
> It simply counts the rung.

## Use
Moments follow from $\hat x^2=\frac\hbar{2m\omega}(\hat a_+^2+\hat a_-^2+\hat a_+\hat a_-+\hat a_-\hat a_+)$: only the last two have diagonal elements, $n+(n+1)$, so

$$
\langle x^2\rangle=(n+\tfrac12)\hbar/m\omega.
$$

$\hat a_-\hat a_+=\hat N+1$.

> [!pitfall] $\hat N$ is Hermitian, $\hat a_\pm$ are not
> $\hat N^\dagger=(\hat a_+\hat a_-)^\dagger=\hat a_+\hat a_-$: a genuine observable with integer eigenvalues.

Used in: [[QM05 The Harmonic Oscillator]]. Related: [[Ladder Operators]] · [[Harmonic Oscillator]] · [[Hermitian Operator]].

## Added with QM06 (oscillator toolbox)
- $\hat N=\hat a^\dagger\hat a$ is Hermitian ($\hat N^\dagger=\hat N$), $\hat N|n\rangle=n|n\rangle$, $\hat a\hat a^\dagger=\hat N+1$, $[\hat N,\hat a]=-\hat a$, $[\hat N,\hat a^\dagger]=\hat a^\dagger$.
- Its mean and variance identify the state: Fock $|n\rangle$: $(n,0)$; coherent $|\alpha\rangle$: $(|\alpha|^2,|\alpha|^2)$; thermal: $\big(\tfrac1{e^x-1},\langle n\rangle(1+\langle n\rangle)\big)$ ([[Photon Statistics]]).
- Energy: $\hat H=\hbar\omega(\hat N+\tfrac12)$. See [[Number Basis]], [[QM06 The Oscillator Toolbox]] §2, §7–§8.

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
