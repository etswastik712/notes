---
title: "Field guide - Lattice QCD"
type: reference
scope: [extra-beyond]
tags: [field-guide, agent-written, extra/beyond, src/web]
made: 2026-12-28
---
# Field guide: Lattice QCD

> [!extra-beyond] 🔵 Extra · beyond
> 44 short entries around [Lattice QCD](https://en.wikipedia.org/wiki/Lattice_QCD). The texts are the openings of Wikipedia articles, shortened, CC BY-SA 4.0. Nothing here was taught or checked against a course.

**Papers per year** with these words in title or abstract: 1 in 1965, 664 in 2025 (OpenAlex, 2026-12-28).

## In time

- **1936** Kenneth G. Wilson, born
- **1940** Franz Wegner, born
- **1940** Leonard Susskind, born
- **1944** Michael Creutz, born
- **1945** John Kogut, born
- **1947** Brookhaven National Laboratory, founded
- **1953** Metropolis–Hastings algorithm, discovered

## Ideas

### Lattice QCD
Lattice QCD is a well-established non-perturbative approach to solving the quantum chromodynamics (QCD) theory of quarks and gluons. It is a lattice gauge theory formulated on a grid or lattice of points in space and time. When the size of the lattice is taken infinitely large and its sites infinitesimally close to each other, the continuum QCD is recovered. Lattice QCD was developed in the 1970s by Nobel laureate Kenneth Wilson. It was developed within a short interval of time after the theory of quantum chromodynamics had been discovered. Analytic or perturbative solutions in low-energy QCD are hard or impossible to obtain due to the highly nonlinear nature of the strong force and the large coupling constant at low energies.

- Next to: [[#Hadron spectroscopy]], [[#Numerical sign problem]], [[#QCD matter]], [[#Supercomputer]], [[#Michael Creutz]], [[#Hamiltonian Monte Carlo]], [[#QCD vacuum]], [[#Quenched approximation]]
- [Article](https://en.wikipedia.org/wiki/Lattice_QCD)

### Lattice gauge theory
In physics, lattice gauge theory is the study of gauge theories on a spacetime that has been discretized into a lattice. Gauge theories are important in particle physics, and include the prevailing theories of elementary particles: quantum electrodynamics, quantum chromodynamics (QCD) and particle physics' Standard Model. Non-perturbative gauge theory calculations in continuous spacetime formally involve evaluating an infinite-dimensional path integral, which is computationally intractable. By working on a discrete spacetime, the path integral becomes finite-dimensional, and can be evaluated by stochastic simulation techniques such as the Monte Carlo method.

- Next to: [[#Franz Wegner]], [[#QCD vacuum]], [[#Supercomputer]], [[#Michael Creutz]], [[#Quenched approximation]], [[#Leonard Susskind]], [[#Special unitary group]]
- [Article](https://en.wikipedia.org/wiki/Lattice_gauge_theory)

### Lattice field theory
In physics, lattice field theory is the study of lattice models of quantum field theory. Unlike in continuum quantum field theory, lattice field theory is the study of models of quantum fields in the setting of discretized space or spacetime. Rather than a field present at any point in space (or spacetime), as is allowed in the continuum case, the lattice fields can only exist at each lattice point, or on the edges between them. Lattice models of field theory were introduced in the 1970s by Wilson, Kogut and Susskind, and others. Since then, they have served as an important framework for calculations that are difficult or impossible without it.

- Next to: [[#Numerical sign problem]], [[#Quenched approximation]], [[#Domain wall fermion]], [[#Leonard Susskind]], [[#Gluon field]], [[#Wilson fermion]], [[#Gluon field strength tensor]]
- [Article](https://en.wikipedia.org/wiki/Lattice_field_theory)

### Wilson loop
In quantum field theory, Wilson loops are gauge invariant operators arising from the parallel transport of gauge variables around closed loops. They encode all gauge information of the theory, allowing for the construction of loop representations which fully describe gauge theories in terms of these loops. In pure gauge theory they play the role of order operators for confinement, where they satisfy what is known as the area law. Originally formulated by Kenneth G. Wilson in 1974, they were used to construct links and plaquettes which are the fundamental parameters in lattice gauge theory.

- Next to: [[#Quenched approximation]], [[#Gluon field]], [[#Gluon field strength tensor]], [[#Polyakov loop]], [[#Wilson action]], [[#Kenneth G. Wilson]], [[#Staggered fermion]]
- [Article](https://en.wikipedia.org/wiki/Wilson_loop)

### Wilson action
In lattice field theory, the Wilson action is a discrete formulation of the Yang–Mills action, forming the foundation of lattice gauge theory. Rather than using Lie algebra valued gauge fields as the fundamental parameters of the theory, group valued link fields are used instead, which correspond to the smallest Wilson lines on the lattice. In modern simulations of pure gauge theory, the action is usually modified by introducing higher order operators through Symanzik improvement, significantly reducing discretization errors. The action was introduced by Kenneth Wilson in his seminal 1974 paper, launching the study of lattice field theory.

- Next to: [[#Gluon field strength tensor]], [[#Polyakov loop]], [[#Continuum limit]], [[#Wilson loop]], [[#Kenneth G. Wilson]]
- [Article](https://en.wikipedia.org/wiki/Wilson_action)

### Fermion doubling
In lattice field theory, fermion doubling occurs when naively putting fermionic fields on a lattice, resulting in more fermionic states than expected. For the naively discretized Dirac fermions in d Euclidean dimensions, each fermionic field results in 2d identical fermion species, referred to as different tastes of the fermion. The fermion doubling problem is intractably linked to chiral invariance by the Nielsen–Ninomiya theorem. Most strategies used to solve the problem require using modified fermions which reduce to the Dirac fermion only in the continuum limit.

- Next to: [[#Wick rotation]], [[#Domain wall fermion]], [[#Leonard Susskind]], [[#John Kogut]], [[#Wilson fermion]], [[#Nielsen–Ninomiya theorem]], [[#Ginsparg–Wilson equation]]
- [Article](https://en.wikipedia.org/wiki/Fermion_doubling)

### Wilson fermion
In lattice field theory, Wilson fermions are a fermion discretization that allows to avoid the fermion doubling problem proposed by Kenneth Wilson in 1974. They are widely used, for instance in lattice QCD calculations. An additional so-called Wilson term SW=−ad+1∑x,μi2a2(ψ¯xψx+μ̂+ψ¯x+μ̂ψx−2ψ¯xψx) is introduced supplementing the naively discretized Dirac action in d-dimensional Euclidean spacetime with lattice spacing a, Dirac fields ψx at every lattice point x, and the vectors μ̂ being unit vectors in the μ direction. The inverse free fermion propagator in momentum space now reads D(p)=m+ia∑μγμsin⁡(pμa)+1a∑μ(1−cos⁡(pμa)) where the last addend corresponds to the Wilson term again.

- Next to: [[#Nielsen–Ninomiya theorem]], [[#Ginsparg–Wilson equation]], [[#Kenneth G. Wilson]], [[#Fermion doubling]], [[#Lattice field theory]]
- [Article](https://en.wikipedia.org/wiki/Wilson_fermion)

### Staggered fermion
In lattice field theory, staggered fermions (also known as Kogut–Susskind fermions) are a fermion discretization that reduces the number of fermion doublers from sixteen to four. They are one of the fastest lattice fermions when it comes to simulations and they also possess some nice features such as a remnant chiral symmetry, making them very popular in lattice QCD calculations. Staggered fermions were first formulated by John Kogut and Leonard Susskind in 1975 and were later found to be equivalent to the discretized version of the Dirac–Kähler fermion.

- Next to: [[#Leonard Susskind]], [[#Universality class]], [[#John Kogut]], [[#Nielsen–Ninomiya theorem]], [[#Markov chain Monte Carlo]], [[#Continuum limit]], [[#Wilson loop]]
- [Article](https://en.wikipedia.org/wiki/Staggered_fermion)

### Domain wall fermion
In lattice field theory, domain wall (DW) fermions are a fermion discretization avoiding the fermion doubling problem. They are a realisation of Ginsparg–Wilson fermions in the infinite separation limit Ls→∞ where they become equivalent to overlap fermions. DW fermions have undergone numerous improvements since Kaplan's original formulation such as the reinterpretation by Shamir and the generalisation to Möbius DW fermions by Brower, Neff and Orginos. The original d-dimensional Euclidean spacetime is lifted into d+1 dimensions. The additional dimension of length Ls has open boundary conditions and the so-called domain walls form its boundaries.

- Next to: [[#Ginsparg–Wilson equation]], [[#Nielsen–Ninomiya theorem]], [[#Fermion doubling]], [[#Lattice field theory]]
- [Article](https://en.wikipedia.org/wiki/Domain_wall_fermion)

### Ginsparg–Wilson equation
In lattice field theory, the Ginsparg–Wilson equation generalizes chiral symmetry on the lattice in a way that approaches the continuum formulation in the continuum limit. The class of fermions whose Dirac operators satisfy this equation are known as Ginsparg–Wilson fermions, with notable examples being overlap, domain wall and fixed point fermions. They are a means to avoid the fermion doubling problem, widely used for instance in lattice QCD calculations. The equation was discovered by Paul Ginsparg and Kenneth Wilson in 1982, however it was quickly forgotten about since there were no known solutions.

- Next to: [[#Domain wall fermion]], [[#Wilson fermion]], [[#Nielsen–Ninomiya theorem]], [[#Kenneth G. Wilson]], [[#Fermion doubling]]
- [Article](https://en.wikipedia.org/wiki/Ginsparg%E2%80%93Wilson_equation)

### Nielsen–Ninomiya theorem
In lattice field theory, the Nielsen–Ninomiya theorem is a no-go theorem about placing chiral fermions on a lattice. In particular, under very general assumptions such as locality, hermiticity, and translational symmetry, any lattice formulation of chiral fermions necessarily leads to fermion doubling, where there are the same number of left-handed and right-handed fermions. It was first proved by Holger Bech Nielsen and Masao Ninomiya in 1981 using two methods, one that relied on homotopy theory and another that relied on differential topology. Another proof provided by Daniel Friedan uses differential geometry. The theorem was also generalized to any regularization scheme of chiral theories.

- Next to: [[#Domain wall fermion]], [[#Wilson fermion]], [[#Ginsparg–Wilson equation]], [[#Staggered fermion]], [[#Fermion doubling]]
- [Article](https://en.wikipedia.org/wiki/Nielsen%E2%80%93Ninomiya_theorem)

### Quenched approximation
In lattice field theory, the quenched approximation is an approximation often used in lattice gauge theory in which the quantum loops of fermions in Feynman diagrams are neglected. Equivalently, the corresponding one-loop determinants are set to one. This approximation is often forced upon the physicists because the calculation with the Grassmann numbers is computationally very difficult in lattice gauge theory. In particular, quenched QED is QED without dynamical electrons, and quenched QCD is QCD without dynamical quarks. Recent calculations typically avoid the quenched approximation.

- Next to: [[#Wilson loop]], [[#Lattice gauge theory]], [[#Lattice field theory]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Quenched_approximation)

### Hamiltonian Monte Carlo
The Hamiltonian Monte Carlo algorithm (originally known as hybrid Monte Carlo) is a Markov chain Monte Carlo method for obtaining a sequence of random samples whose distribution converges to a target probability distribution that is difficult to sample directly. This sequence can be used to estimate integrals of the target distribution, such as expected values and moments. Hamiltonian Monte Carlo corresponds to an instance of the Metropolis–Hastings algorithm, with a Hamiltonian dynamics evolution simulated using a time-reversible and volume-preserving numerical integrator (typically the leapfrog integrator) to propose a move to a new point in the state space.

- Next to: [[#Metropolis–Hastings algorithm]], [[#Markov chain Monte Carlo]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Hamiltonian_Monte_Carlo)

### Markov chain Monte Carlo
In statistics, Markov chain Monte Carlo (MCMC) is a class of algorithms used to draw samples from a probability distribution. Given a probability distribution, one can construct a Markov chain whose elements' distribution approximates it, i.e. the Markov chain's equilibrium distribution matches the target distribution. The more steps that are included, the more closely the distribution of the sample matches the actual desired distribution. Markov chain Monte Carlo methods are used to study probability distributions that are too complex or too high dimensional to study with analytic techniques alone. Various algorithms exist for constructing such Markov chains, including the Metropolis–Hastings algorithm.

- Next to: [[#Hamiltonian Monte Carlo]], [[#Ising model]], [[#Metropolis–Hastings algorithm]], [[#Autocorrelation]], [[#Staggered fermion]]
- [Article](https://en.wikipedia.org/wiki/Markov_chain_Monte_Carlo)

### Metropolis–Hastings algorithm
In statistics and statistical physics, the Metropolis–Hastings algorithm is a Markov chain Monte Carlo (MCMC) method for obtaining a sequence of random samples from a probability distribution from which direct sampling is difficult. New samples are added to the sequence in two steps: first a new sample is proposed based on the previous sample, then the proposed sample is either added to the sequence or rejected depending on the value of the probability distribution at that point. The resulting sequence can be used to approximate the distribution (e.g. to generate a histogram) or to compute an integral (e.g. an expected value).

- Next to: [[#Hamiltonian Monte Carlo]], [[#Autocorrelation]], [[#Ising model]], [[#Universality class]], [[#Markov chain Monte Carlo]]
- [Article](https://en.wikipedia.org/wiki/Metropolis%E2%80%93Hastings_algorithm)

### Autocorrelation
Autocorrelation, sometimes known as serial correlation in the discrete time case, measures the correlation of a signal with a delayed copy of itself. Essentially, it quantifies the similarity between observations of a random variable at different points in its domain (commonly, time, as in temporal correlation). The analysis of autocorrelation is a mathematical tool for identifying repeating patterns or hidden periodicities within a signal obscured by noise. Autocorrelation is widely used in signal processing, time domain and time series analysis to understand the behavior of data over time. Different fields of study define autocorrelation differently, and not all of these definitions are equivalent.

- Next to: [[#Jackknife resampling]], [[#Bootstrapping]], [[#Correlation function]], [[#Metropolis–Hastings algorithm]], [[#Markov chain Monte Carlo]]
- [Article](https://en.wikipedia.org/wiki/Autocorrelation)

### Jackknife resampling
In statistics, the jackknife (jackknife cross-validation) is a cross-validation technique and, therefore, a form of resampling. It is especially useful for bias and variance estimation. The jackknife pre-dates other common resampling methods such as the bootstrap. Given a sample of size n, a jackknife estimator can be built by aggregating the parameter estimates from each subsample of size (n−1) obtained by omitting one observation. The jackknife is a linear approximation of the bootstrap. The jackknife technique was developed by Maurice Quenouille (1924–1973) from 1949 and refined in 1956.

- Next to: [[#Bootstrapping]], [[#Autocorrelation]]
- [Article](https://en.wikipedia.org/wiki/Jackknife_resampling)

### Bootstrapping
Bootstrapping is a procedure for estimating the distribution of an estimator by resampling (often with replacement) one's data or a model which is estimated from the data. Bootstrapping assigns measures of accuracy (bias, variance, confidence intervals, prediction error, etc.) to sample estimates. This technique allows estimation of the sampling distribution of almost any statistic using random sampling methods. Bootstrapping estimates the properties of an estimand (such as its variance) by measuring those properties when sampling from an approximating distribution. One standard choice for an approximating distribution is the empirical distribution function of the observed data.

- Next to: [[#Jackknife resampling]], [[#Autocorrelation]]
- [Article](https://en.wikipedia.org/wiki/Bootstrapping_%28statistics%29)

### Numerical sign problem
In applied mathematics, the numerical sign problem is the problem of numerically evaluating the integral of a highly oscillatory function of a large number of variables. Numerical methods fail because of the near-cancellation of the positive and negative contributions to the integral. Each has to be integrated to very high precision in order for their difference to be obtained with useful accuracy. The sign problem is one of the major unsolved problems in the physics of many-particle systems. It often arises in calculations of the properties of a quantum mechanical system with large number of strongly interacting fermions, or in field theories involving a non-zero density of strongly interacting fermions.

- Next to: [[#Lattice field theory]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Numerical_sign_problem)

### Wick rotation
In physics, Wick rotation, named after Italian physicist Gian Carlo Wick, is a method of finding a solution to a mathematical problem in Minkowski space from a solution to a related problem in Euclidean space by means of a transformation that substitutes an imaginary-number variable for a real-number variable. Wick rotations are useful because of an analogy between two important but seemingly distinct fields of physics: statistical mechanics and quantum mechanics. In this analogy, inverse temperature plays a role in statistical mechanics formally akin to imaginary time in quantum mechanics: that is, it, where t is time and i is the imaginary unit (i2 = –1).

- Next to: [[#Theta vacuum]], [[#Correlation function]], [[#Fermion doubling]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Wick_rotation)

### Polyakov loop
In quantum field theory, the Polyakov loop is the thermal analogue of the Wilson loop, acting as an order parameter for confinement in pure gauge theories at nonzero temperatures. In particular, it is a Wilson loop that winds around the compactified Euclidean temporal direction of a thermal quantum field theory. It indicates confinement because its vacuum expectation value must vanish in the confined phase due to its non-invariance under center gauge transformations. This also follows from the fact that the expectation value is related to the free energy of individual quarks, which diverges in this phase. Introduced by Alexander M. Polyakov in 1975, they can also be used to study the potential between pairs of quarks at nonzero temperatures.

- Next to: [[#QCD vacuum]], [[#John Kogut]], [[#Wilson action]], [[#Continuum limit]], [[#Wilson loop]]
- [Article](https://en.wikipedia.org/wiki/Polyakov_loop)

### QCD vacuum
The QCD vacuum is the quantum vacuum state of quantum chromodynamics (QCD). It is an example of a non-perturbative vacuum state, characterized by non-vanishing condensates such as the gluon condensate and the quark condensate in the complete theory which includes quarks. The presence of these condensates characterizes the confined phase of quark matter.

- Next to: [[#Polyakov loop]], [[#Lattice gauge theory]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/QCD_vacuum)

### QCD matter
Quark matter or QCD matter (quantum chromodynamic matter) refers to any of a number of hypothetical phases of matter built from quarks and gluons, of which the prominent example is quark-gluon plasma. At different temperatures and densities quark matter takes different forms, including a hadron gas, nuclear matter, quark-gluon plasma, and regions of color superconductivity. Quarks are liberated into quark matter at extremely high temperatures and/or densities, and some of them are still only theoretical as they require conditions so extreme that they cannot be produced in any laboratory, especially not at equilibrium conditions.

- Next to: [[#Brookhaven National Laboratory]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/QCD_matter)

### Theta vacuum
In quantum field theory, the theta vacuum is the semi-classical vacuum state of non-abelian Yang–Mills theories specified by the vacuum angle θ that arises when the state is written as a superposition of an infinite set of topologically distinct vacuum states. The dynamical effects of the vacuum are captured in the Lagrangian formalism through the presence of a θ-term which in quantum chromodynamics leads to the fine tuning problem known as the strong CP problem. It was discovered in 1976 by Curtis Callan, Roger Dashen, and David Gross, and independently by Roman Jackiw and Claudio Rebbi.

- Next to: [[#Wick rotation]]
- [Article](https://en.wikipedia.org/wiki/Theta_vacuum)

### Conjugate gradient method
In mathematics, the conjugate gradient method is an algorithm for the numerical solution of particular systems of linear equations, namely those whose matrix is positive-semidefinite. The conjugate gradient method is often implemented as an iterative algorithm, applicable to sparse systems that are too large to be handled by a direct implementation or other direct methods such as the Cholesky decomposition. Large sparse systems often arise when numerically solving partial differential equations or optimization problems. The conjugate gradient method can also be used to solve unconstrained optimization problems such as energy minimization.

- Next to: [[#Sparse matrix]]
- [Article](https://en.wikipedia.org/wiki/Conjugate_gradient_method)

### Sparse matrix
In numerical analysis and scientific computing, a sparse matrix or sparse array is a matrix in which most of the elements are zero. There is no strict definition regarding the proportion of zero-value elements for a matrix to qualify as sparse but a common criterion is that the number of non-zero elements is roughly equal to the number of rows or columns. By contrast, if most of the elements are non-zero, the matrix is considered dense. The number of zero-valued elements divided by the total number of elements (e.g., m × n for an m × n matrix) is sometimes referred to as the sparsity of the matrix. Conceptually, sparsity corresponds to systems with few pairwise interactions.

- Next to: [[#Conjugate gradient method]], [[#Gell-Mann matrices]]
- [Article](https://en.wikipedia.org/wiki/Sparse_matrix)

### Graphics processing unit
A graphics processing unit (GPU) is a specialized electronic circuit designed for digital image processing and to accelerate computer graphics, being present either as a component on a discrete graphics card or embedded on motherboards, mobile phones, personal computers, workstations, and game consoles. GPUs are also increasingly being used for non-graphical tasks, and they have been used extensively for artificial intelligence (AI) processing and model training due to linear algebra acceleration, which is also used extensively in graphics processing.

- Next to: [[#Supercomputer]]
- [Article](https://en.wikipedia.org/wiki/Graphics_processing_unit)

### Ising model
The Ising model (or Lenz–Ising model), named after the physicists Ernst Ising and Wilhelm Lenz, is a mathematical model of ferromagnetism in statistical mechanics. The model consists of discrete variables that represent magnetic dipole moments of atomic "spins" that can be in one of two states (+1 or −1). The spins are arranged in a graph, usually a lattice (where the local structure repeats periodically in all directions), allowing each spin to interact with its neighbors. Neighboring spins that agree have a lower energy than those that disagree; the system tends to the lowest energy but heat disturbs this tendency, thus creating the possibility of different structural phases.

- Next to: [[#Correlation function]], [[#Metropolis–Hastings algorithm]], [[#Universality class]], [[#Markov chain Monte Carlo]], [[#Continuum limit]]
- [Article](https://en.wikipedia.org/wiki/Ising_model)

### Universality class
In statistical mechanics, an universality class is a set of mathematical models which share a scale-invariant limit under renormalization group flow. While the models within a class may differ at finite scales, their behaviour become increasingly similar as the limit scale is approached. In particular, asymptotic phenomena such as critical exponents are the same for all models in the class. Well-studied examples include the universality classes of the Ising model or the percolation theory at their respective phase transition points; these are both families of classes, one for each lattice dimension.

- Next to: [[#Correlation function]], [[#Ising model]], [[#Metropolis–Hastings algorithm]], [[#Continuum limit]], [[#Staggered fermion]]
- [Article](https://en.wikipedia.org/wiki/Universality_class)

### Continuum limit
In mathematical physics and mathematics, the continuum limit or scaling limit of a lattice model characterizes its behaviour in the limit as the lattice spacing goes to zero. It is often useful to use lattice models to approximate real-world processes, such as Brownian motion. Indeed, according to Donsker's theorem, the discrete random walk would, in the scaling limit, approach the true Brownian motion.

- Next to: [[#Ising model]], [[#Universality class]], [[#Polyakov loop]], [[#Wilson action]], [[#Staggered fermion]]
- [Article](https://en.wikipedia.org/wiki/Continuum_limit)

### Correlation function
A correlation function is a function that gives the statistical correlation between random variables, contingent on the spatial or temporal distance between those variables. If one considers the correlation function between random variables representing the same quantity measured at two different points, then this is often referred to as an autocorrelation function, which is made up of autocorrelations. Correlation functions of different random variables are sometimes called cross-correlation functions to emphasize that different variables are being considered and because they are made up of cross-correlations.

- Next to: [[#Wick rotation]], [[#Universality class]], [[#Autocorrelation]], [[#Ising model]]
- [Article](https://en.wikipedia.org/wiki/Correlation_function)

### Hadron spectroscopy
Hadron spectroscopy is the subfield of particle physics that studies the masses and decays of hadrons. Hadron spectroscopy is also an important part of the new nuclear physics. The properties of hadrons are described by a theory called quantum chromodynamics (QCD). QCD predicts that quarks and antiquarks bind into particles called mesons. Another type of hadron is called a baryon, that is made of three quarks. There is good experimental evidence for both mesons and baryons. Potentially QCD also has bound states of just gluons called glueballs. One of the goals of the field of hadronic spectroscopy is to find experimental evidence for exotic mesons, tetraquarks, molecules of hadrons, and glueballs.

- Next to: [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Hadron_spectroscopy)

### Kaon
In particle physics, a kaon, also called a K meson and denoted K, is any of a group of four mesons distinguished by a quantum number called strangeness. In the quark model they are understood to be bound states of a strange quark (or antiquark) and an up or down antiquark (or quark). Kaons have proved to be a copious source of information on the nature of fundamental interactions since their discovery by George Rochester and Clifford Butler at the Department of Physics and Astronomy, University of Manchester in cosmic rays in 1947.

- Next to: [[#Brookhaven National Laboratory]]
- [Article](https://en.wikipedia.org/wiki/Kaon)

### Gluon field
In theoretical particle physics, the gluon field is a four-vector field characterizing the propagation of gluons in the strong interaction between quarks. It plays the same role in quantum chromodynamics as the electromagnetic four-potential in quantum electrodynamics – the gluon field constructs the gluon field strength tensor. Throughout this article, Latin indices take values 1, 2,..., 8 for the eight gluon color charges, while Greek indices take values 0 for timelike components and 1, 2, 3 for spacelike components of four-dimensional vectors and tensors in spacetime. Throughout all equations, the summation convention is used on all color and tensor indices, unless explicitly stated otherwise.

- Next to: [[#Gell-Mann matrices]], [[#Special unitary group]], [[#Gluon field strength tensor]], [[#Wilson loop]], [[#Lattice field theory]]
- [Article](https://en.wikipedia.org/wiki/Gluon_field)

### Gluon field strength tensor
In theoretical particle physics, the gluon field strength tensor is a second-order tensor field characterizing the gluon interaction between quarks. The strong interaction is one of the fundamental interactions of nature, and the quantum field theory (QFT) to describe it is called quantum chromodynamics (QCD). Quarks interact with each other by the strong force due to their color charge, mediated by gluons. Gluons themselves possess color charge and can mutually interact. The gluon field strength tensor is a rank-2 tensor field on the spacetime with values in the adjoint bundle of the chromodynamical SU(3) gauge group (see vector bundle for necessary definitions).

- Next to: [[#Gell-Mann matrices]], [[#Special unitary group]], [[#Gluon field]], [[#Wilson action]], [[#Wilson loop]], [[#Lattice field theory]]
- [Article](https://en.wikipedia.org/wiki/Gluon_field_strength_tensor)

### Special unitary group
In mathematics, the special unitary group of degree n, denoted SU(n), is the Lie group of n × n unitary matrices with determinant 1. The matrices of the more general unitary group may have complex determinants with absolute value 1, rather than real 1 in the special case. The group operation is matrix multiplication. The special unitary group is a normal subgroup of the unitary group U(n), consisting of all n × n unitary matrices. As a compact classical group, U(n) is the group that preserves the standard inner product on ℂn. It is itself a subgroup of the general linear group, SU⁡(n)⊂U⁡(n)⊂GL⁡(n,ℂ).

- Next to: [[#Gell-Mann matrices]], [[#Gluon field]], [[#Gluon field strength tensor]], [[#Lattice gauge theory]]
- [Article](https://en.wikipedia.org/wiki/Special_unitary_group)

### Gell-Mann matrices
The Gell-Mann matrices, developed by Murray Gell-Mann, are a set of eight linearly independent 3×3 traceless Hermitian matrices used in the study of the strong interaction in particle physics. They span the Lie algebra of the SU(3) group in the defining representation, up to a prefactor of i.

- Next to: [[#Sparse matrix]], [[#Gluon field]], [[#Special unitary group]], [[#Gluon field strength tensor]]
- [Article](https://en.wikipedia.org/wiki/Gell-Mann_matrices)

## Tools

### Supercomputer
A supercomputer is a type of computer with a high level of performance as compared to a general-purpose computer. Supercomputers play an important role in the field of computational science, and are used for a wide range of computationally intensive tasks in various fields including quantum mechanics, weather forecasting, climate research, oil and gas exploration, molecular modeling (computing the structures and properties of chemical compounds, biological macromolecules, polymers, and crystals), and physical simulations (such as simulations of aerodynamics, of the early moments of the universe, and of nuclear weapons). They have been essential in the field of cryptanalysis.

- Next to: [[#Graphics processing unit]], [[#Lattice gauge theory]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Supercomputer)

## Places

### Brookhaven National Laboratory
Brookhaven National Laboratory (BNL) is a United States Department of Energy national laboratory located in Upton, New York, a hamlet of the Town of Brookhaven. It was formally established in 1947 at the site of Camp Upton, a former U.S. Army base on Long Island. Located approximately 60 miles east of New York City, it is managed by Stony Brook University and Battelle Memorial Institute. Research at BNL includes nuclear and high energy physics, energy science and technology, environmental and bioscience, nanoscience, and national security. The 5,300-acre campus contains several large research facilities, including the Relativistic Heavy Ion Collider and National Synchrotron Light Source II.

- Next to: [[#Kaon]], [[#QCD matter]], [[#Michael Creutz]]
- [Article](https://en.wikipedia.org/wiki/Brookhaven_National_Laboratory)

## People

### Michael Creutz
Michael John Creutz (born November 24, 1944) is an American theoretical physicist at Brookhaven National Laboratory specializing in lattice gauge theory and computational physics.

- Next to: [[#Brookhaven National Laboratory]], [[#Lattice gauge theory]], [[#Lattice QCD]]
- [Article](https://en.wikipedia.org/wiki/Michael_Creutz)

### Franz Wegner
Franz Joachim Wegner (born 15 June 1940) is emeritus professor for theoretical physics at the University of Heidelberg.

- Next to: [[#Lattice gauge theory]]
- [Article](https://en.wikipedia.org/wiki/Franz_Wegner)

### John Kogut
John Benjamin Kogut (6 March 1945) is an American theoretical physicist, specializing in high energy physics. Kogut was born in Brooklyn in 1945. Kogut received in 1971 his PhD from Stanford University under James Bjorken with thesis Quantum electrodynamics at infinite momentum: applications to high energy scattering. From 1971 to 1973 he was a visiting scholar at the Institute for Advanced Study and from 1971 to 1977 assistant professor of physics at Cornell University. For 27 years he was on the physics faculty of the Loomis Laboratory at the University of Illinois Urbana-Champaign, retiring in 2005 as professor emeritus.

- Next to: [[#Leonard Susskind]], [[#Polyakov loop]], [[#Kenneth G. Wilson]], [[#Staggered fermion]], [[#Fermion doubling]]
- [Article](https://en.wikipedia.org/wiki/John_Kogut)

### Leonard Susskind
Leonard Susskind (born June 16, 1940) is an American theoretical physicist, professor of theoretical physics at Stanford University and founding director of the Stanford Institute for Theoretical Physics. His research interests are string theory, quantum field theory, quantum statistical mechanics and quantum cosmology. He is a member of the US National Academy of Sciences, and the American Academy of Arts and Sciences, an associate member of the faculty of Canada's Perimeter Institute for Theoretical Physics, and a distinguished professor of the Korea Institute for Advanced Study. Susskind is widely regarded as one of the fathers of string theory.

- Next to: [[#John Kogut]], [[#Staggered fermion]], [[#Fermion doubling]], [[#Lattice gauge theory]], [[#Lattice field theory]]
- [Article](https://en.wikipedia.org/wiki/Leonard_Susskind)

### Kenneth G. Wilson
Kenneth Geddes "Ken" Wilson (June 8, 1936 – June 15, 2013) was an American theoretical physicist and a pioneer in using computers for studying particle physics. He was awarded the 1982 Nobel Prize in Physics for his work on phase transitions, which explains phenomena such as the melting of ice and the emergence of magnetism. This work is embodied in his fundamental development of the renormalization group.

- Next to: [[#John Kogut]], [[#Wilson fermion]], [[#Ginsparg–Wilson equation]], [[#Wilson action]], [[#Wilson loop]]
- [Article](https://en.wikipedia.org/wiki/Kenneth_G._Wilson)

<!-- vanta: above this line is rewritten, below it is yours -->
