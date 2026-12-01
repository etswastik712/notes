---
title: Covariance and Correlation
aliases: ["covariance", "correlation coefficient"]
subject: probability
type: concept
scope: [extra-book]
by: [lecture-notes]
status: draft
tags: [subject/probability, type/concept, extra/book, src/lecture-notes, status/draft, quiz/probability, quiz/pr-hw4]
---
# Covariance and Correlation

<span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟡 **extra · book:** the 11–12 Sep sheet remarks that the variance of a sum of independent variables is 'not proved in class'; Blitzstein and Hwang Ch. 7.

> [!definition] Definition
> $\mathrm{Cov}(X,Y)=E[XY]-E[X]E[Y]$; $\rho=\frac{\mathrm{Cov}}{\sigma_X\sigma_Y}\in[-1,1]$; $\mathrm{Var}[\sum X_i]=\sum\mathrm{Var}[X_i]+2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$.

> [!intuition] In one picture
> The tendency of two variables to move together.

Independent $\Rightarrow\mathrm{Cov}=0$ (so variances add), but $\mathrm{Cov}=0\not\Rightarrow$ independent. Two dice: $\mathrm{Cov}(\text{sum},\text{max})=\frac{35}{12}=2.917$, $\rho=0.860$.

Used in: [[PR04 Joint Distributions Expectation and Variance]]. Related: [[08-Probability/Concepts/Variance|Variance]] · [[Independence of Random Variables]] · [[Linearity of Expectation]].

See also: [[Covariance Matrix]] and [[Cauchy-Schwarz Inequality]] (the proof of $|\rho|\le1$ from $\mathrm{Var}(X+tY)\ge0$ is in [[PR07 Sums of Independent Variables Covariance and Correlation]] §5).

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
