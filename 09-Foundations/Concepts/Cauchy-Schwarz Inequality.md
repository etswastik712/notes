---
title: Cauchy-Schwarz Inequality
aliases: ["Cauchy–Schwarz", "Schwarz inequality", "correlation bound"]
subject: foundations
type: concept
by: [own-notes]
status: draft
tags: [subject/foundations, type/concept, src/own-notes, status/draft]
---
# Cauchy-Schwarz Inequality

> [!theorem] Cauchy–Schwarz inequality
> For vectors $u,v$ in a real inner-product space, $\langle u,v\rangle^2\le\|u\|^2\|v\|^2$. Equality holds exactly when the vectors are linearly dependent.

> [!proof]+ Minimise the squared length of a residual
> **1. Form a nonnegative quadratic.** If $v=0$, both sides vanish. For $v\ne0$ write $a=\langle u,v\rangle$ and $b=\|v\|^2>0$. Bilinearity and symmetry give
> $$
> 0\le q(t)=\|u+tv\|^2
> =\langle u,u\rangle+t\langle v,u\rangle+t\langle u,v\rangle+t^2\langle v,v\rangle
> =\|u\|^2+2at+bt^2 .
> $$
> **2. Find its smallest value.** Complete the square, then choose the coefficient that removes the parallel component of $u$:
> $$
> q(t)=b(t+a/b)^2+\|u\|^2-a^2/b,\qquad
> 0\le q(-a/b)=\|u\|^2-a^2/b .
> $$
> Multiplying by the positive $b$ gives $a^2\le b\|u\|^2$, equivalently the quadratic discriminant $4a^2-4b\|u\|^2$ is nonpositive.
>
> **3. Check equality.** A squared norm is zero exactly when its vector is zero. Thus $q(-a/b)=0\iff u-(a/b)v=0$. Equality means the residual after projection vanishes.

> [!example] Read the inequality in different spaces
> - **Probability:** $u=X-\mu_X$, $v=Y-\mu_Y$ with $\langle u,v\rangle=E[uv]$ gives $\mathrm{Cov}(X,Y)^2\le\mathrm{Var}X\,\mathrm{Var}Y$. For strictly positive finite variances, divide by $\sigma_X^2\sigma_Y^2$ to obtain $|\rho|\le1$, with equality exactly for $Y=aX+b$ almost surely and $a\ne0$.
> - **Quantum mechanics:** applied to $(A-\langle A\rangle)\psi$ and $(B-\langle B\rangle)\psi$ it gives the uncertainty relation.
> - **Integrals and sums:** $\big(\int fg\big)^2\le\int f^2\int g^2$ and $(\sum a_ib_i)^2\le\sum a_i^2\sum b_i^2$.

> [!intuition] In one picture
> A vector cannot overlap another by more than the product of their lengths: $|\langle u,v\rangle|\le\|u\|\|v\|$, with equality only when they are parallel.

> [!pitfall] Watch out
> The argument needs $\|v\|\ne0$ (if $\|v\|=0$ then $v=0$ and both sides vanish); for complex inner products rotate the phase of $v$ so that $\langle u,v\rangle$ is real and non-negative first.

Used in: [[PR07 Sums of Independent Variables Covariance and Correlation]], [[Generalised Uncertainty Principle]]. Related: [[Covariance Matrix]] · [[Covariance and Correlation]] · [[Heisenberg Uncertainty Principle]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
