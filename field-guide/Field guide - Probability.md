---
title: "Field guide - Probability"
type: reference
scope: [extra-beyond]
tags: [field-guide, agent-written, extra/beyond, src/web]
made: 2026-12-28
---
# Field guide: Probability

> [!extra-beyond] 🔵 Extra · beyond
> 49 short entries around [Probability theory](https://en.wikipedia.org/wiki/Probability_theory). The texts are the openings of Wikipedia articles, shortened, CC BY-SA 4.0. Nothing here was taught or checked against a course.

**Papers per year** with these words in title or abstract: 336 in 1950, 108,955 in 2025 (OpenAlex, 2026-12-28).

## In time

- **1623** Blaise Pascal, born
- **1655** Jacob Bernoulli, born
- **1667** Abraham de Moivre, born
- **1702** Thomas Bayes, born
- **1749** Pierre-Simon Laplace, born
- **1763** Bayes' theorem, discovered
- **1781** Siméon Denis Poisson, born
- **1873** Galton board, began
- **1893** Prasanta Chandra Mahalanobis, born
- **1903** Andrey Kolmogorov, born
- **1938** Benford's law, founded

## Ideas

### Probability theory
Probability theory or probability calculus is the branch of mathematics concerned with probability. Although there are several different probability interpretations, probability theory treats the concept in a rigorous mathematical manner by expressing it through a set of axioms. Typically these axioms formalise probability in terms of a probability space, which assigns a measure taking values between 0 and 1, termed the probability measure, to a set of outcomes called the sample space. Any specified subset of the sample space is called an event.

- Next to: [[#Jacob Bernoulli]], [[#Blaise Pascal]], [[#Andrey Markov]], [[#Andrey Kolmogorov]], [[#Buffon's needle problem]], [[#Markov's inequality]], [[#Chebyshev's inequality]]
- [Article](https://en.wikipedia.org/wiki/Probability_theory)

### Probability axioms
The standard probability axioms are the foundations of probability theory introduced by Russian mathematician Andrey Kolmogorov in 1933. Like all axiomatic systems, they outline the basic assumptions underlying the application of probability to fields such as pure mathematics and the physical sciences, while avoiding logical paradoxes. The probability axioms do not specify or assume any particular interpretation of probability, but may be motivated by starting from a philosophical definition of probability and arguing that the axioms are satisfied by this definition. For example, Cox's theorem derives the laws of probability based on a "logical" definition of probability as the likelihood or credibility of arbitrary logical propositions.

- Next to: [[#Andrey Kolmogorov]], [[#Bayes' theorem]], [[#Markov chain]], [[#Random walk]], [[#Conditional probability]], [[#Exponential distribution]], [[#Independence]]
- [Article](https://en.wikipedia.org/wiki/Probability_axioms)

### Conditional probability
In probability theory, conditional probability is a measure of the probability of an event occurring, given that another event (by assumption, presumption, assertion, or evidence) is already known to have occurred. This particular method relies on event A occurring with some sort of relationship with another event B. In this situation, the event A can be analyzed by a conditional probability with respect to B. If the event of interest is A and the event B is known or assumed to have occurred, "the conditional probability of A given B", or "the probability of A under the condition B", is usually written as P(A|B) or occasionally PB(A).

- In these notes: [[Conditional Probability]]
- Next to: [[#Base rate fallacy]], [[#Thomas Bayes]], [[#Andrey Kolmogorov]], [[#Monty Hall problem]], [[#Birthday problem]], [[#Wiener process]], [[#Probability axioms]]
- [Article](https://en.wikipedia.org/wiki/Conditional_probability)

### Bayes' theorem
In probability theory, Bayes' theorem (alternatively Bayes' law or Bayes' rule), named after Thomas Bayes, gives a mathematical rule for inverting conditional probabilities, allowing the probability of a cause to be found given its effect. For example, with Bayes' theorem, the probability that a patient has a disease given that they tested positive for that disease can be found using the probability that the test yields a positive result when the disease is present. The theorem was developed in the 18th century by Bayes and independently by Pierre-Simon Laplace.

- In these notes: [[Bayes' Theorem]]
- Next to: [[#Base rate fallacy]], [[#Thomas Bayes]], [[#Andrey Kolmogorov]], [[#Monty Hall problem]], [[#Pierre-Simon Laplace]], [[#Probability axioms]], [[#Markov chain]]
- [Article](https://en.wikipedia.org/wiki/Bayes%27_theorem)

### Independence
Independence is a fundamental notion in probability theory, as in statistics and the theory of stochastic processes. Two events are independent, statistically independent, or stochastically independent if, informally speaking, the occurrence of one does not affect the probability of occurrence of the other or, equivalently, does not affect the odds. Similarly, two random variables are independent if the realization of one does not affect the probability distribution of the other. Conversely, dependence is when the occurrence of one event does affect the likelihood of another. When dealing with collections of more than two events, two notions of independence need to be distinguished.

- Next to: [[#Andrey Kolmogorov]], [[#Monty Hall problem]], [[#Covariance]], [[#Correlation]], [[#Wiener process]], [[#Probability axioms]], [[#Benford's law]]
- [Article](https://en.wikipedia.org/wiki/Independence_%28probability_theory%29)

### Random variable
A random variable (also called random quantity, aleatory variable, or stochastic variable) is a mathematical formalization of a quantity or object which depends on random events. The term 'random variable' in its mathematical definition refers to neither randomness nor variability but instead is a mathematical function in which the domain is the set of possible outcomes in a sample space (e.g. the set {H,T} (which are the possible upper sides of a flipped coin heads H or tails T as the result from tossing a coin); and the range is a measurable space (e.g. corresponding to the domain above, the range might be the set {−1,1} if say heads H mapped to −1 and T mapped to 1). Typically, the range of a random variable is a subset of the real numbers.

- In these notes: [[Random Variable]]
- Next to: [[#Chebyshev's inequality]], [[#Markov's inequality]], [[#Martingale]], [[#Covariance]], [[#Order statistic]], [[#Coupon collector's problem]], [[#Correlation]]
- [Article](https://en.wikipedia.org/wiki/Random_variable)

### Expected value
In probability theory, the expected value (also called expectation, mean, or first moment) is a generalization of the weighted average. Provided that it is finite, the expected value can be interpreted as the long-run average of results from independent repetitions of the same random experiment, as formalized by the law of large numbers. For a random variable that takes finitely many values, the expected value is the weighted average of those values, with their probabilities as weights. More generally, it is the Lebesgue integral of the random variable with respect to the underlying probability measure. The expected value of a random variable X is often denoted by E(X), E[X], or EX, with E also often stylized as 𝔼, ℰ or E.

- Next to: [[#Base rate fallacy]], [[#Blaise Pascal]], [[#St. Petersburg paradox]], [[#Buffon's needle problem]], [[#Chebyshev's inequality]], [[#Markov's inequality]], [[#Covariance]]
- [Article](https://en.wikipedia.org/wiki/Expected_value)

### Variance
In probability theory and statistics, variance is a measure of dispersion, meaning it is a measure of how far a set of numbers are spread out from their average value. It is defined as the expected value of the squared deviation from the mean of a random variable. The standard deviation is the square root of the variance. Technically, it is the second central moment of a distribution, and the covariance of the random variable with itself, and it is often represented by ⁠σ2⁠, ⁠s2⁠, ⁠Var⁡(X)⁠, ⁠V(X)⁠, or ⁠𝕍(X)⁠.

- In these notes: [[Variance]]
- Next to: [[#Chebyshev's inequality]], [[#Markov's inequality]], [[#Order statistic]], [[#Covariance]], [[#Coupon collector's problem]], [[#Correlation]], [[#Wiener process]]
- [Article](https://en.wikipedia.org/wiki/Variance)

### Covariance
In probability theory and statistics, covariance is a measure of the joint variability of two random variables. The sign of the covariance shows the tendency in the linear relationship between the variables. Covariance is positive when variables tend to show similar behavior and negative when variables tend to show opposite behavior. The magnitude of the covariance is the geometric mean of the variances that are shared for the two random variables, where a larger magnitude means two variables more strongly depend on each other. Covariance has units of measurement, and the magnitude of the covariance is affected by said units.

- Next to: [[#Order statistic]], [[#Correlation]], [[#Multivariate normal distribution]], [[#Beta distribution]], [[#Independence]], [[#Central limit theorem]], [[#Variance]], [[#Random variable]]
- [Article](https://en.wikipedia.org/wiki/Covariance)

### Correlation
In statistics, correlation is a type of statistical relationship between two random variables or bivariate data. It usually refers to the extent to which a pair of quantities are linearly related. More generally, an arbitrary relationship between variables is called an association, meaning the degree to which the variability in one can be accounted for by the other. The presence of a correlation is not sufficient to infer the presence of a causal relationship, and this is often stated as "correlation does not imply causation".

- Next to: [[#Simpson's paradox]], [[#Covariance]], [[#Order statistic]], [[#Multivariate normal distribution]], [[#Random walk]], [[#Independence]], [[#Central limit theorem]], [[#Poisson distribution]]
- [Article](https://en.wikipedia.org/wiki/Correlation)

### Binomial distribution
In probability theory and statistics, the binomial distribution with parameters n and p is the discrete probability distribution of the number of successes in a sequence of n independent experiments, each asking a yes–no question, and each with its own Boolean-valued outcome: success (with probability p) or failure (with probability q = 1 − p). A single success/failure experiment is also called a Bernoulli trial or Bernoulli experiment, and a sequence of outcomes is called a Bernoulli process. For a single trial, that is, when n = 1, the binomial distribution is a Bernoulli distribution. The binomial distribution is the basis for the binomial test of statistical significance.

- In these notes: [[Binomial Distribution]]
- Next to: [[#Galton board]], [[#Jacob Bernoulli]], [[#Thomas Bayes]], [[#Blaise Pascal]], [[#Markov's inequality]], [[#Abraham de Moivre]], [[#Birthday problem]]
- [Article](https://en.wikipedia.org/wiki/Binomial_distribution)

### Poisson distribution
In probability theory and statistics, the Poisson distribution (US: pwahss-ON, UK: PWA(H)SS-on) is a discrete probability distribution that expresses the probability of a given number of events occurring in a fixed interval of time if these events occur with a known constant mean rate and independently of the time since the last event. It can also be used for the number of events in other types of intervals than time, and in dimension greater than 1 (e.g., number of events in a given area or volume). The Poisson distribution is named after French mathematician Siméon Denis Poisson. It plays an important role for discrete-stable distributions.

- In these notes: [[Poisson Distribution]]
- Next to: [[#Siméon Denis Poisson]], [[#Abraham de Moivre]], [[#Birthday problem]], [[#Correlation]], [[#Benford's law]], [[#Gamma distribution]], [[#Moment generating function]]
- [Article](https://en.wikipedia.org/wiki/Poisson_distribution)

### Geometric distribution
In probability theory and statistics, the geometric distribution is either one of two discrete probability distributions: The probability distribution of the number X of Bernoulli trials needed to get one success, supported on ℕ={1,2,3,…}; The probability distribution of the number Y=X−1 of failures before the first success, supported on ℕ0={0,1,2,…}. These two different geometric distributions are slightly different. Often, the name shifted geometric distribution is adopted for the former one (distribution of X); however, to avoid ambiguity, the support can be mentioned explicitly. The geometric distribution gives the probability that the first occurrence of success requires k independent trials, each with success probability p.

- In these notes: [[Geometric Distribution]]
- Next to: [[#Coupon collector's problem]], [[#Gamma distribution]], [[#Benford's law]], [[#Moment generating function]], [[#Characteristic function]], [[#Multivariate normal distribution]], [[#Cauchy distribution]]
- [Article](https://en.wikipedia.org/wiki/Geometric_distribution)

### Normal distribution
In probability theory and statistics, a normal distribution or Gaussian distribution is a type of continuous probability distribution for a real-valued random variable. The general form of its probability density function is f(x)=12πσ2exp⁡(−(x−μ)22σ2). The parameter ⁠μ⁠ is the mean or expectation of the distribution (and also its median and mode), while the parameter σ2 is the variance. The standard deviation of the distribution is the positive value ⁠σ⁠ (sigma). A random variable with a Gaussian distribution is said to be normally distributed and is called a normal deviate. Normal distributions are important in statistics and are often used in the natural and social sciences to represent real-valued random variables whose distributions are not known.

- In these notes: [[Normal Distribution]]
- Next to: [[#Galton board]], [[#Siméon Denis Poisson]], [[#Chebyshev's inequality]], [[#Abraham de Moivre]], [[#Order statistic]], [[#Birthday problem]], [[#Pierre-Simon Laplace]]
- [Article](https://en.wikipedia.org/wiki/Normal_distribution)

### Exponential distribution
In probability theory and statistics, the exponential distribution or negative exponential distribution is the probability distribution of the distance between events in a Poisson point process, i.e., a process in which events occur continuously and independently at a constant average rate; the distance parameter could be any meaningful mono-dimensional measure of the process, such as time between production errors, or length along a roll of fabric in the weaving manufacturing process. It is a particular case of the gamma distribution. It is the continuous analogue of the geometric distribution, and it has the key property of being memoryless. In addition to being used for the analysis of Poisson point processes it is found in various other contexts.

- In these notes: [[Exponential Distribution]]
- Next to: [[#Order statistic]], [[#Gamma distribution]], [[#Probability axioms]], [[#Benford's law]], [[#Moment generating function]], [[#Characteristic function]], [[#Markov chain]]
- [Article](https://en.wikipedia.org/wiki/Exponential_distribution)

### Gamma distribution
In probability theory and statistics, the gamma distribution is a versatile two-parameter family of continuous probability distributions. The exponential distribution, Erlang distribution, and chi-squared distribution are special cases of the gamma distribution. There are two equivalent parameterizations in common use: With a shape parameter α and a scale parameter θ With a shape parameter α and a rate parameter ⁠β=1/θ⁠ In each of these forms, both parameters are positive real numbers. The distribution has important applications in various fields, including econometrics, Bayesian statistics, and life testing.

- In these notes: [[Gamma Distribution]]
- Next to: [[#Benford's law]], [[#Moment generating function]], [[#Characteristic function]], [[#Geometric distribution]], [[#Multivariate normal distribution]], [[#Cauchy distribution]], [[#Beta distribution]], [[#Exponential distribution]]
- [Article](https://en.wikipedia.org/wiki/Gamma_distribution)

### Beta distribution
In probability theory and statistics, the beta distribution is a family of continuous probability distributions defined on the interval [0, 1] or (0, 1) in terms of two positive parameters, denoted by alpha (α) and beta (β), that appear as exponents of the variable and its complement to 1, respectively, and control the shape of the distribution. The beta distribution has been applied to model the behavior of random variables limited to intervals of finite length in a wide variety of disciplines. The beta distribution is a suitable model for the random behavior of percentages and proportions.

- Next to: [[#Thomas Bayes]], [[#Order statistic]], [[#Covariance]], [[#Pierre-Simon Laplace]], [[#Gamma distribution]], [[#Benford's law]], [[#Moment generating function]]
- [Article](https://en.wikipedia.org/wiki/Beta_distribution)

### Cauchy distribution
The Cauchy distribution, named after Augustin-Louis Cauchy, is a continuous probability distribution. It is also known, especially among physicists, as the Lorentz distribution (after Hendrik Lorentz), Cauchy–Lorentz distribution, Lorentz(ian) function, or Breit–Wigner distribution. The Cauchy distribution f(x;x0,γ) is the distribution of the x-intercept of a ray issuing from (x0,γ) with a uniformly distributed angle. It is also the distribution of the ratio of two independent normally distributed random variables with mean zero. The Cauchy distribution is often used in statistics as the canonical example of a "pathological" distribution since both its expected value and its variance are undefined (but see § Moments below).

- In these notes: [[Cauchy Distribution]]
- Next to: [[#Siméon Denis Poisson]], [[#Pierre-Simon Laplace]], [[#Benford's law]], [[#Gamma distribution]], [[#Moment generating function]], [[#Characteristic function]], [[#Multivariate normal distribution]], [[#Geometric distribution]]
- [Article](https://en.wikipedia.org/wiki/Cauchy_distribution)

### Multivariate normal distribution
In probability theory and statistics, the multivariate normal distribution, multivariate Gaussian distribution, or joint normal distribution is a generalization of the one-dimensional (univariate) normal distribution to higher dimensions. One definition is that a random vector is said to be k-variate normally distributed if every linear combination of its k components has a univariate normal distribution. Its importance derives mainly from the multivariate central limit theorem. The multivariate normal distribution is often used to describe, at least approximately, any set of (possibly) correlated real-valued random variables, each of which clusters around a mean value.

- In these notes: [[Multivariate Normal Distribution]]
- Next to: [[#Covariance]], [[#Order statistic]], [[#Correlation]], [[#Wiener process]], [[#Gamma distribution]], [[#Benford's law]], [[#Moment generating function]], [[#Cauchy distribution]]
- [Article](https://en.wikipedia.org/wiki/Multivariate_normal_distribution)

### Central limit theorem
In probability theory, the central limit theorem (CLT) states that, under appropriate conditions, the distribution of a normalized version of the sample mean converges to a standard normal distribution. This holds even if the original variables themselves are not normally distributed. There are several versions of the CLT, each applying in the context of different conditions. The theorem is a key concept in probability theory because it implies that probabilistic and statistical methods that work for normal distributions can be applicable to many problems involving other types of distributions. This theorem has seen many changes during the formal development of probability theory.

- In these notes: [[Central Limit Theorem]]
- Next to: [[#Galton board]], [[#Andrey Markov]], [[#Andrey Kolmogorov]], [[#Siméon Denis Poisson]], [[#Abraham de Moivre]], [[#Martingale]], [[#Order statistic]], [[#Covariance]]
- [Article](https://en.wikipedia.org/wiki/Central_limit_theorem)

### Law of large numbers
In probability theory, the law of large numbers is a mathematical law which states that the average of the results obtained from a large number of independent random samples converges to the true value, if it exists. More formally, the law of large numbers states that given a sample of independent and identically distributed values, the sample mean converges to the true mean. The law of large numbers is important because it guarantees stable long-term results for the averages of some random events. For example, while a casino may lose money in a single spin of the roulette wheel, its earnings will tend towards a predictable percentage over a large number of spins.

- In these notes: [[Law of Large Numbers]]
- Next to: [[#Jacob Bernoulli]], [[#Andrey Markov]], [[#Siméon Denis Poisson]], [[#Andrey Kolmogorov]], [[#Chebyshev's inequality]], [[#Monty Hall problem]], [[#Martingale]]
- [Article](https://en.wikipedia.org/wiki/Law_of_large_numbers)

### Moment generating function
In probability theory and statistics, the moment generating function of a real-valued random variable is a generating function that provides an alternative specification of the random variable's probability distribution. Thus, it provides the basis of an alternative route to analytical results compared with working directly with probability density functions or cumulative distribution functions. There are particularly simple results for the moment generating functions of distributions defined by the weighted sums of random variables. However, not all random variables have moment generating functions.

- In these notes: [[Moment Generating Function]]
- Next to: [[#Markov's inequality]], [[#Martingale]], [[#Gamma distribution]], [[#Characteristic function]], [[#Multivariate normal distribution]], [[#Cauchy distribution]], [[#Geometric distribution]], [[#Beta distribution]]
- [Article](https://en.wikipedia.org/wiki/Moment_generating_function)

### Characteristic function
In probability theory and statistics, the characteristic function of any real-valued random variable completely defines its probability distribution. If a random variable admits a probability density function, then the characteristic function is the Fourier transform (with sign reversal) of the probability density function. Thus it provides an alternative route to analytical results compared with working directly with probability density functions or cumulative distribution functions. There are particularly simple results for the characteristic functions of distributions defined by the weighted sums of random variables.

- In these notes: [[Characteristic Function]]
- Next to: [[#Coupon collector's problem]], [[#Pierre-Simon Laplace]], [[#Gamma distribution]], [[#Moment generating function]], [[#Cauchy distribution]], [[#Geometric distribution]], [[#Exponential distribution]]
- [Article](https://en.wikipedia.org/wiki/Characteristic_function_%28probability_theory%29)

### Markov's inequality
In probability theory, Markov's inequality gives an upper bound on the probability that a non-negative random variable is greater than or equal to some positive constant. Markov's inequality is tight in the sense that for each chosen positive constant, there exists a random variable such that the inequality is in fact an equality. It is named after the Russian mathematician Andrey Markov, although it appeared earlier in the work of Pafnuty Chebyshev (Markov's teacher), and many sources, especially in analysis, refer to it as Chebyshev's inequality (sometimes, calling it the first Chebyshev inequality, while referring to Chebyshev's inequality as the second Chebyshev inequality) or Bienaymé's inequality.

- Next to: [[#Andrey Markov]], [[#Chebyshev's inequality]], [[#Moment generating function]], [[#Variance]], [[#Random variable]], [[#Binomial distribution]], [[#Expected value]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Markov%27s_inequality)

### Chebyshev's inequality
In probability theory, Chebyshev's inequality (also called the Bienaymé–Chebyshev inequality) provides an upper bound on the probability of deviation of a random variable (with finite variance) from its mean. More specifically, the probability that a random variable deviates from its mean by more than kσ is at most 1/k2, where k is any positive constant and σ is the standard deviation (the square root of the variance). The rule is often called Chebyshev's theorem, about the range of standard deviations around the mean, in statistics. The theorem is also sometimes called Chevyshev's rule as it is used as a shortcut. The inequality has great utility because it can be applied to any probability distribution in which the mean and variance are defined.

- Next to: [[#Andrey Markov]], [[#Markov's inequality]], [[#Law of large numbers]], [[#Variance]], [[#Random variable]], [[#Normal distribution]], [[#Expected value]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Chebyshev%27s_inequality)

### Markov chain
In probability theory and statistics, a Markov chain or Markov process is a stochastic process describing a sequence of possible events in which the probability of each event depends only on the state attained in the previous event. A countably infinite sequence, in which the chain moves state at discrete time steps, gives a discrete-time Markov chain (DTMC). A continuous-time process is called a continuous-time Markov chain (CTMC). Markov processes are named in honor of the Russian mathematician Andrey Markov. Markov chains have many applications as statistical models of real-world processes.

- Next to: [[#Andrey Markov]], [[#Martingale]], [[#Gambler's ruin]], [[#Wiener process]], [[#Probability axioms]], [[#Bayes' theorem]], [[#Random walk]], [[#Exponential distribution]]
- [Article](https://en.wikipedia.org/wiki/Markov_chain)

### Random walk
In mathematics, a random walk is a stochastic process that describes a path that consists of a succession of random steps on some mathematical space. An elementary example of a random walk is one on the integer number line ℤ which starts at 0, and at each step moves +1 or −1 with equal probability. Other examples include the path traced by a molecule as it travels in a liquid or a gas (see Brownian motion), the search path of a foraging animal, or the price of a fluctuating stock and the financial status of a gambler. Random walks have applications to engineering and many scientific fields including ecology, psychology, computer science, physics, chemistry, biology, economics, and sociology.

- In these notes: [[Random Walk]]
- Next to: [[#Martingale]], [[#Correlation]], [[#Gambler's ruin]], [[#Wiener process]], [[#Probability axioms]], [[#Benford's law]], [[#Markov chain]]
- [Article](https://en.wikipedia.org/wiki/Random_walk)

### Martingale
In probability theory, a martingale is a stochastic process in which the expected value of the next observation, given all prior observations, is equal to the most recent value. In other words, the conditional expectation of the next value, given the past, is equal to the present value. Martingales are used to model fair games, where future expected winnings are equal to the current amount regardless of past outcomes.

- Next to: [[#Abraham de Moivre]], [[#Gambler's ruin]], [[#Wiener process]], [[#Moment generating function]], [[#Markov chain]], [[#Random walk]], [[#Central limit theorem]], [[#Law of large numbers]]
- [Article](https://en.wikipedia.org/wiki/Martingale_%28probability_theory%29)

### Wiener process
In mathematics, the Wiener process (or Brownian motion, due to its historical connection with the physical process of the same name) is a real-valued continuous-time stochastic process named after Norbert Wiener. It is one of the best known Lévy processes (càdlàg stochastic processes with stationary independent increments). It occurs frequently in pure and applied mathematics, economics, quantitative finance, evolutionary biology, and physics. The Wiener process plays an important role in both pure and applied mathematics. In pure mathematics, the Wiener process gave rise to the study of continuous time martingales. It is a key process in terms of which more complicated stochastic processes can be described.

- Next to: [[#Martingale]], [[#Gambler's ruin]], [[#Markov chain]], [[#Multivariate normal distribution]], [[#Random walk]], [[#Conditional probability]], [[#Independence]], [[#Variance]]
- [Article](https://en.wikipedia.org/wiki/Wiener_process)

### Order statistic
In statistics, the kth order statistic of a statistical sample is equal to its kth-smallest value. Given a sample of size n, the kth order statistic is denoted x(k), with 1≤k≤n. Together with rank statistics, order statistics are among the most fundamental tools in non-parametric statistics and inference. Important special cases of the order statistics are the minimum and maximum value of a sample, and (with some qualifications discussed below) the sample median and other sample quantiles. When using probability theory to analyze order statistics of random samples from a continuous distribution, the cumulative distribution function is used to reduce the analysis to the case of order statistics of the uniform distribution.

- Next to: [[#Covariance]], [[#Correlation]], [[#Multivariate normal distribution]], [[#Beta distribution]], [[#Exponential distribution]], [[#Central limit theorem]], [[#Variance]], [[#Random variable]]
- [Article](https://en.wikipedia.org/wiki/Order_statistic)

### Benford's law
Benford's law, also known as the Newcomb–Benford law, the law of anomalous numbers, or the first-digit law, is an observation that in many real-life sets of numerical data, the leading digit is likely to be small. In sets that obey the law, the number 1 appears as the leading significant digit about 30% of the time, while 9 appears as the leading significant digit less than 5% of the time. Uniformly distributed digits would each occur about 11.1% of the time. Benford's law also makes predictions about the distribution of second digits, third digits, digit combinations, and so on. Benford's law may be derived by assuming the dataset values are uniformly distributed on a logarithmic scale. The graph to the right shows Benford's law for base 10.

- Next to: [[#Gamma distribution]], [[#Cauchy distribution]], [[#Geometric distribution]], [[#Multivariate normal distribution]], [[#Beta distribution]], [[#Random walk]], [[#Exponential distribution]], [[#Independence]]
- [Article](https://en.wikipedia.org/wiki/Benford%27s_law)

### Birthday problem
In probability theory, the birthday problem asks for the probability that, in a set of n randomly chosen people, at least two will share the same birthday. The birthday paradox is the counterintuitive fact that only 23 people are needed for that probability to exceed 50%. The birthday paradox is a veridical paradox: it seems wrong at first glance but is, in fact, true. While it may seem surprising that only 23 individuals are required to reach a 50% probability of a shared birthday (the number being less than 1/15th of the number of days in a year), this result is made more intuitive by considering that the birthday comparisons will be made between every possible pair of individuals. With 23 individuals, there are 23×222=253 pairs to consider.

- Next to: [[#St. Petersburg paradox]], [[#Buffon's needle problem]], [[#Monty Hall problem]], [[#Coupon collector's problem]], [[#Gambler's ruin]], [[#Conditional probability]], [[#Poisson distribution]], [[#Normal distribution]]
- [Article](https://en.wikipedia.org/wiki/Birthday_problem)

### Monty Hall problem
The Monty Hall problem is a brain teaser, in the form of a probability puzzle, based nominally on the American television game show Let's Make a Deal and named after its original host, Monty Hall. The problem was originally posed in a letter by Steve Selvin to the American Statistician in 1975. It became famous as a question from reader Craig F. Whitaker's letter quoted in (and solved by) Marilyn vos Savant's "Ask Marilyn" column in Parade magazine in 1990: Suppose you're on a game show, and you're given the choice of three doors: Behind one door is a car; behind the others, goats. You pick a door, say No. 1, and the host, who knows what's behind the doors, opens another door, say No. 3, which has a goat.

- In these notes: [[Monty Hall Problem]]
- Next to: [[#St. Petersburg paradox]], [[#Buffon's needle problem]], [[#Birthday problem]], [[#Coupon collector's problem]], [[#Gambler's ruin]], [[#Bayes' theorem]], [[#Conditional probability]], [[#Independence]]
- [Article](https://en.wikipedia.org/wiki/Monty_Hall_problem)

### Gambler's ruin
In statistics, gambler's ruin is the fact that a gambler playing a game with non-positive expected value will eventually go bankrupt, regardless of their betting system. The concept was initially stated: A persistent gambler who raises his bet to a fixed fraction of the gambler's bankroll after a win, but does not reduce it after a loss, will eventually and inevitably go broke, even if each bet has a positive expected value. Another statement of the concept is that a persistent gambler with finite wealth, playing a fair game (that is, each bet has expected value of zero to both sides) will eventually and inevitably go broke against an opponent with infinite wealth. Such a situation can be modeled by a random walk on the real number line.

- In these notes: [[Gambler's Ruin]]
- Next to: [[#Blaise Pascal]], [[#St. Petersburg paradox]], [[#Buffon's needle problem]], [[#Martingale]], [[#Monty Hall problem]], [[#Birthday problem]], [[#Coupon collector's problem]], [[#Wiener process]]
- [Article](https://en.wikipedia.org/wiki/Gambler%27s_ruin)

### St. Petersburg paradox
The St. Petersburg paradox or St. Petersburg lottery is a paradox involving the game of flipping a coin where the expected payoff of the lottery game is infinite but nevertheless seems to be worth only a very small amount to the participants. The St. Petersburg paradox is a situation where a naïve decision criterion that takes only the expected value into account predicts a course of action that presumably no actual person would be willing to take. Several resolutions to the paradox have been proposed, including the impossible amount of money a casino would need to continue the game indefinitely. The problem was invented by Nicolas Bernoulli, who stated it in a letter to Pierre Raymond de Montmort on September 9, 1713.

- Next to: [[#Buffon's needle problem]], [[#Monty Hall problem]], [[#Birthday problem]], [[#Coupon collector's problem]], [[#Gambler's ruin]], [[#Expected value]]
- [Article](https://en.wikipedia.org/wiki/St._Petersburg_paradox)

### Simpson's paradox
Simpson's paradox is a phenomenon in probability and statistics in which a trend appears in several groups of data but disappears or reverses when the groups are combined. This result is often encountered in social science and medical science statistics, and is particularly problematic when frequency data are unduly given causal interpretations. The paradox can be resolved when confounding variables and causal relations are appropriately addressed in the statistical modeling (e.g., through cluster analysis). Simpson's paradox has been used to illustrate the kind of misleading results that the misuse of statistics can generate. Edward H.

- Next to: [[#Base rate fallacy]], [[#Correlation]]
- [Article](https://en.wikipedia.org/wiki/Simpson%27s_paradox)

### Base rate fallacy
The base rate fallacy, also called base rate neglect or base rate bias, is a type of fallacy in which people tend to ignore the base rate (e.g., general prevalence) in favor of the information pertaining only to a specific case. Base rate neglect is a specific form of the more general extension neglect. It is also called the prosecutor's fallacy or defense attorney's fallacy when applied to the results of statistical tests (such as DNA tests) in the context of law proceedings. These terms were introduced by William C.

- Next to: [[#Simpson's paradox]], [[#Bayes' theorem]], [[#Conditional probability]], [[#Expected value]]
- [Article](https://en.wikipedia.org/wiki/Base_rate_fallacy)

### Coupon collector's problem
In probability theory, the coupon collector's problem refers to mathematical analysis of "collect all coupons and win" contests. It asks the following question: if each box of a given product (e.g., breakfast cereals) contains a coupon, and there are n different types of coupons, what is the probability that more than t boxes need to be bought to collect all n coupons? An alternative statement is: given n coupons, how many coupons do you expect you need to draw with replacement before having drawn each coupon at least once? The mathematical analysis of the problem reveals that the expected number of trials needed grows as Θ(nlog⁡(n)). For example, when n = 50 it takes about 225 trials on average to collect all 50 coupons.

- Next to: [[#St. Petersburg paradox]], [[#Buffon's needle problem]], [[#Monty Hall problem]], [[#Birthday problem]], [[#Pierre-Simon Laplace]], [[#Gambler's ruin]], [[#Characteristic function]], [[#Geometric distribution]]
- [Article](https://en.wikipedia.org/wiki/Coupon_collector%27s_problem)

### Buffon's needle problem
In probability theory, Buffon's needle problem is a question first posed in the 18th century by Georges-Louis Leclerc, Comte de Buffon: Suppose we have a floor made of parallel strips of wood, each the same width, and we drop a needle onto the floor. What is the probability that the needle will lie across a line between two strips? Buffon's needle was one of the earliest problems in geometric probability to be solved; it can be solved using integral geometry. The solution for the sought probability p, in the case where the needle length l is not greater than the width t of the strips, is p=2π⋅lt. This can be used to design a Monte Carlo method for approximating the number π, although that was not the original motivation for de Buffon's question.

- Next to: [[#St. Petersburg paradox]], [[#Monty Hall problem]], [[#Birthday problem]], [[#Coupon collector's problem]], [[#Gambler's ruin]], [[#Expected value]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Buffon%27s_needle_problem)

## Tools

### Galton board
The Galton board, also known as the Galton box or quincunx or bean machine (or incorrectly Dalton board), is a device invented by Francis Galton to demonstrate the central limit theorem, in particular that with sufficient sample size the binomial distribution approximates a normal distribution. Galton designed it to illustrate his idea of regression to the mean, which he called "reversion to mediocrity" and made part of his eugenist ideology.

- Next to: [[#Central limit theorem]], [[#Binomial distribution]], [[#Normal distribution]]
- [Article](https://en.wikipedia.org/wiki/Galton_board)

## People

### Pierre-Simon Laplace
Pierre-Simon, Marquis de Laplace (French: [pjɛʁ simɔ̃ laplas]; 23 March 1749 – 5 March 1827) was a French polymath, a scholar whose work has been instrumental in the fields of physics, astronomy, mathematics, engineering, statistics, and philosophy. He summarized and extended the work of his predecessors in his five-volume Mécanique céleste (Celestial Mechanics) (1799–1825). This work translated the geometric study of classical mechanics to one based on calculus, opening up a broader range of problems. Laplace also popularized and further confirmed Sir Isaac Newton's work. In statistics, the Bayesian interpretation of probability was developed mainly by Laplace.

- Next to: [[#Thomas Bayes]], [[#Blaise Pascal]], [[#Siméon Denis Poisson]], [[#Coupon collector's problem]], [[#Bayes' theorem]], [[#Characteristic function]], [[#Cauchy distribution]], [[#Beta distribution]]
- [Article](https://en.wikipedia.org/wiki/Pierre-Simon_Laplace)

### Jacob Bernoulli
Jacob Bernoulli (6 January 1655 [O.S. 27 December 1654] – 16 August 1705) was a Swiss mathematician. He was an early proponent of Leibnizian calculus, to which he made numerous contributions. A member of the Bernoulli family, he, along with his brother Johann, was one of the founders of the calculus of variations. He also discovered the fundamental mathematical constant e. However, his most important contribution was in the field of probability, where he derived the first version of the law of large numbers in his work Ars Conjectandi. He sided with Gottfried Wilhelm Leibniz during the Leibniz–Newton calculus controversy. Bernoulli's given name is also sometimes given as Jakob (which was his name in German).

- Next to: [[#Law of large numbers]], [[#Binomial distribution]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Jacob_Bernoulli)

### Abraham de Moivre
Abraham de Moivre (French pronunciation: [abʁaam də mwavʁ]; 26 May 1667 – 27 November 1754) was a French mathematician known for de Moivre's formula, a formula that links complex numbers and trigonometry, and for his work on the normal distribution and probability theory. He moved to England at a young age due to the religious persecution of Huguenots in France which reached a climax in 1685 with the Edict of Fontainebleau. He was a friend of Isaac Newton, Edmond Halley, and James Stirling. Among his fellow Huguenot exiles in England, he was a colleague of the editor and translator Pierre des Maizeaux. De Moivre wrote a book on probability theory, The Doctrine of Chances, said to have been prized by gamblers.

- Next to: [[#Thomas Bayes]], [[#Blaise Pascal]], [[#Siméon Denis Poisson]], [[#Martingale]], [[#Central limit theorem]], [[#Poisson distribution]], [[#Binomial distribution]], [[#Normal distribution]]
- [Article](https://en.wikipedia.org/wiki/Abraham_de_Moivre)

### Thomas Bayes
Thomas Bayes ( BAYZ; c. 1701 – 7 April 1761) was an English statistician, philosopher and Presbyterian minister who is known for formulating a specific case of the theorem that bears his name: Bayes' theorem. Bayes never published what would become his most famous accomplishment; his notes were edited and published posthumously by Richard Price.

- Next to: [[#Abraham de Moivre]], [[#Pierre-Simon Laplace]], [[#Bayes' theorem]], [[#Conditional probability]], [[#Beta distribution]], [[#Binomial distribution]]
- [Article](https://en.wikipedia.org/wiki/Thomas_Bayes)

### Andrey Kolmogorov
Andrey Nikolaevich Kolmogorov was a Soviet mathematician who played a central role in the creation of modern probability theory. He also gave fundamental contributions to the mathematics of topology, intuitionistic logic, turbulence, classical mechanics, functional analysis, algorithmic information theory and computational complexity.

- Next to: [[#Probability axioms]], [[#Bayes' theorem]], [[#Conditional probability]], [[#Independence]], [[#Central limit theorem]], [[#Law of large numbers]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Andrey_Kolmogorov)

### Andrey Markov
Andrey Andreyevich Markov (14 June [O.S. 2 June] 1856 – 20 July 1922) was a Russian mathematician celebrated for his pioneering work in stochastic processes. He extended foundational results—such as the law of large numbers and the central limit theorem—to sequences of dependent random variables, laying the groundwork for what would become known as Markov chains. To illustrate his methods, he analyzed the distribution of vowels and consonants in Alexander Pushkin's Eugene Onegin, treating letters purely as abstract categories and stripping away any poetic or semantic content. He was also a strong chess player. Markov and his younger brother Vladimir Andreyevich Markov (1871–1897) proved the Markov brothers' inequality.

- Next to: [[#Chebyshev's inequality]], [[#Markov's inequality]], [[#Markov chain]], [[#Central limit theorem]], [[#Law of large numbers]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Andrey_Markov)

### Blaise Pascal
Blaise Pascal (19 June 1623 – 19 August 1662) was a French mathematician, physicist, inventor, philosopher, and Catholic writer. Pascal was a child prodigy who was educated by his father Étienne Pascal, a tax collector in Rouen. His earliest mathematical work was on projective geometry; he wrote a significant treatise on the subject of conic sections at the age of 16. He later corresponded with Pierre de Fermat on probability theory, strongly influencing the development of modern economics and social science. In 1642, he started some pioneering work on calculating machines (called Pascal's calculators and later Pascalines), establishing him as one of the first two inventors of the mechanical calculator.

- Next to: [[#Abraham de Moivre]], [[#Gambler's ruin]], [[#Pierre-Simon Laplace]], [[#Binomial distribution]], [[#Expected value]], [[#Probability theory]]
- [Article](https://en.wikipedia.org/wiki/Blaise_Pascal)

### Siméon Denis Poisson
Baron Siméon Denis Poisson (US: pwahss-ON, UK: PWA(H)SS-on; French: [simeɔ̃ dəni pwasɔ̃]; 21 June 1781 – 25 April 1840) was a French mathematician and physicist who worked on statistics, complex analysis, partial differential equations, the calculus of variations, analytical mechanics, electricity and magnetism, thermodynamics, elasticity, and fluid mechanics. Moreover, he predicted the Arago spot in his attempt to disprove the wave theory of Augustin-Jean Fresnel. While his interpretations of physical phenomena were often proven wrong by later researchers, his contributions to mathematics have stood the test of time. He demonstrated that physical problems could suggest new mathematical ideas.

- Next to: [[#Abraham de Moivre]], [[#Pierre-Simon Laplace]], [[#Cauchy distribution]], [[#Central limit theorem]], [[#Poisson distribution]], [[#Law of large numbers]], [[#Normal distribution]]
- [Article](https://en.wikipedia.org/wiki/Sim%C3%A9on_Denis_Poisson)

### Prasanta Chandra Mahalanobis
Prasanta Chandra Mahalanobis (29 June 1893 – 28 June 1972) was an Indian scientist and statistician. He is best remembered for the Mahalanobis distance, a statistical measure, and for being one of the members of the first economic Planning Commission of independent India. He made pioneering studies in anthropometry in India. He founded the Indian Statistical Institute, and contributed to the design of large-scale sample surveys. For his contributions, Mahalanobis has been considered the father of statistics in India. Since 2007, 29 June is celebrated as National Statistics Day in India to commemorate the birth anniversary of P. C. Mahalanobis and his contributions to statistical science and planning.

- [Article](https://en.wikipedia.org/wiki/Prasanta_Chandra_Mahalanobis)

<!-- vanta: above this line is rewritten, below it is yours -->
