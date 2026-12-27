---
title: "Field guide - Differential geometry"
type: reference
scope: [extra-beyond]
tags: [field-guide, agent-written, extra/beyond, src/web]
made: 2026-12-28
---
# Field guide: Differential geometry

> [!extra-beyond] 🔵 Extra · beyond
> 50 short entries around [Differential geometry](https://en.wikipedia.org/wiki/Differential_geometry). The texts are the openings of Wikipedia articles, shortened, CC BY-SA 4.0. Nothing here was taught or checked against a course.

**Papers per year** with these words in title or abstract: 9 in 1950, 752 in 2025 (OpenAlex, 2026-12-28).

## In time

- **1777** Carl Friedrich Gauss, born
- **1826** Bernhard Riemann, born
- **1861** Riemann curvature tensor, discovered
- **1869** Élie Cartan, born
- **1873** Tullio Levi-Civita, born
- **1907** Hassler Whitney, born
- **1911** Shiing-Shen Chern, born
- **1931** John Milnor, born
- **1931** Lie derivative, discovered
- **1966** Grigori Perelman, born

## Ideas

### Differential geometry
Differential geometry is a mathematical discipline that studies the geometry of smooth shapes and smooth spaces, otherwise known as smooth manifolds. It uses the techniques of vector calculus, linear algebra and multilinear algebra. The field has its origins in the study of spherical geometry as far back as antiquity. It also relates to astronomy, the geodesy of the Earth, and later the study of hyperbolic geometry by Lobachevsky. The simplest examples of smooth spaces are the plane and space curves and surfaces in the three-dimensional Euclidean space, and the study of these shapes formed the basis for development of modern differential geometry during the 18th and 19th centuries.

- Next to: [[#Minimal surface]], [[#Theorema Egregium]], [[#Grigori Perelman]], [[#John Milnor]], [[#Tullio Levi-Civita]], [[#Holonomy]], [[#Shiing-Shen Chern]]
- [Article](https://en.wikipedia.org/wiki/Differential_geometry)

### Differentiable manifold
In mathematics, a differentiable manifold (also differential manifold) is a type of manifold that is locally similar enough to a vector space to allow one to apply calculus. Any manifold can be described by a collection of charts (atlas). One may then apply ideas from calculus while working within the individual charts, since each chart lies within a vector space to which the usual rules of calculus apply. If the charts are suitably compatible (namely, the transition from one chart to another is differentiable), then computations done in one chart are valid in any other differentiable chart. In formal terms, a differentiable manifold is a topological manifold with a globally defined differential structure.

- Next to: [[#Exotic sphere]], [[#Inverse function theorem]], [[#Hassler Whitney]], [[#Hairy ball theorem]], [[#Flow]], [[#John Milnor]], [[#Tullio Levi-Civita]]
- [Article](https://en.wikipedia.org/wiki/Differentiable_manifold)

### Tangent space
In mathematics, the tangent space of a manifold is a generalization of tangent lines to curves in two-dimensional space and tangent planes to surfaces in three-dimensional space in higher dimensions. In the context of physics, the tangent space to a manifold at a point can be viewed as the space of possible velocities for a particle moving on the manifold at that point.

- In these notes: [[Tangent Space]]
- Next to: [[#Inverse function theorem]], [[#Theorema Egregium]], [[#Flow]], [[#Holonomy]], [[#Sectional curvature]], [[#Frobenius theorem]], [[#Submanifold]]
- [Article](https://en.wikipedia.org/wiki/Tangent_space)

### Tangent bundle
A tangent bundle is the collection of all of the tangent spaces for all points on a manifold, structured in a way that it forms a new manifold itself. Formally, in differential geometry, the tangent bundle of a differentiable manifold M is a manifold TM which assembles all the tangent vectors in M. As a set, it is given by the disjoint union of the tangent spaces of M. That is, TM=⨆x∈MTxM=⋃x∈M{x}×TxM=⋃x∈M{(x,y)∣y∈TxM}={(x,y)∣x∈M,y∈TxM} where TxM denotes the tangent space to M at the point x. So, an element of TM can be thought of as a pair (x,v), where x is a point in M and v is a tangent vector to M at x. There is a natural projection π:TM↠M defined by π(x,v)=x. This projection maps each element of the tangent space TxM to the single point x.

- In these notes: [[Tangent Bundle]]
- Next to: [[#Hairy ball theorem]], [[#Flow]], [[#Chern class]], [[#Euler characteristic]], [[#Holonomy]], [[#Élie Cartan]], [[#Frobenius theorem]]
- [Article](https://en.wikipedia.org/wiki/Tangent_bundle)

### Vector field
In vector calculus and physics, a vector field is an assignment of a vector to each point in a space, most commonly Euclidean space ℝn. A vector field on a plane can be visualized as a collection of arrows with given magnitudes and directions, each attached to a point on the plane. Vector fields often have unit of measurement (for example, metres or kilometres per hour), forming a vector physical quantity. They may be used to model, for example, the speed and direction of a moving fluid throughout three dimensional space, such as the wind, or the strength and direction of some force, such as the magnetic or gravitational force, as it changes from one point to another point.

- In these notes: [[Vector Field]]
- Next to: [[#Hairy ball theorem]], [[#Flow]], [[#Grigori Perelman]], [[#Euler characteristic]], [[#Frobenius theorem]], [[#Submanifold]], [[#Symplectic manifold]]
- [Article](https://en.wikipedia.org/wiki/Vector_field)

### Flow
In mathematics, a flow formalizes the idea of the motion of particles in a fluid. Flows are ubiquitous in science, including engineering and physics. The notion of flow is basic to the study of ordinary differential equations. Informally, a flow may be viewed as a continuous motion of points over time. More formally, a flow is a group action of the real numbers on a set. The idea of a vector flow, that is, the flow determined by a vector field, occurs in the areas of differential topology, Riemannian geometry and Lie groups. Specific examples of vector flows include the geodesic flow, the Hamiltonian flow, the Ricci flow, the mean curvature flow, and Anosov flows.

- Next to: [[#Lie bracket of vector fields]], [[#Vector field]], [[#Lie derivative]], [[#Tangent space]], [[#Tangent bundle]], [[#Ricci flow]], [[#Lie group]], [[#Geodesic]]
- [Article](https://en.wikipedia.org/wiki/Flow_%28mathematics%29)

### Lie derivative
In differential geometry, the Lie derivative ( LEE), formulated by Władysław Ślebodziński and named after Sophus Lie, evaluates the change of a tensor field (including scalar functions, vector fields and one-forms), along the flow defined by another vector field. This change is coordinate invariant and therefore the Lie derivative is defined on any differentiable manifold. Functions, tensor fields and forms can be differentiated with respect to a vector field. If T is a tensor field and X is a vector field, then the Lie derivative of T with respect to X is denoted ℒXT. The differential operator T↦ℒXT is a derivation of the algebra of tensor fields of the underlying manifold.

- Next to: [[#Flow]], [[#Tullio Levi-Civita]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]], [[#Élie Cartan]], [[#Frobenius theorem]], [[#Submanifold]]
- [Article](https://en.wikipedia.org/wiki/Lie_derivative)

### Lie bracket of vector fields
In the mathematical field of differential topology, the Lie bracket of vector fields, also known as the Jacobi–Lie bracket or the commutator of vector fields, is an operator that assigns to any two vector fields X and Y on a smooth manifold M a third vector field denoted [X,Y]. Conceptually, the Lie bracket [X,Y] is the derivative of Y along the flow generated by X, and is sometimes denoted ℒXY ("Lie derivative of Y along X"). This generalizes to the Lie derivative of any tensor field along the flow generated by X. The Lie bracket is an R-bilinear operation and turns the set of all smooth vector fields on the manifold M into an (infinite-dimensional) Lie algebra.

- In these notes: [[Lie Bracket of Vector Fields]]
- Next to: [[#Flow]], [[#Frobenius theorem]], [[#Submanifold]], [[#Symplectic manifold]], [[#Principal bundle]], [[#Generalized Stokes theorem]], [[#De Rham cohomology]]
- [Article](https://en.wikipedia.org/wiki/Lie_bracket_of_vector_fields)

### Differential form
In mathematics, differential forms provide a unified approach to define integrands over curves, surfaces, volumes, and higher-dimensional manifolds. The modern notion of differential forms was pioneered by Élie Cartan. It has many applications, especially in geometry, topology and physics. For instance, the expression f(x)dx is an example of a 1-form, and can be integrated over an interval [a,b] contained in the domain of f: ∫abf(x)dx. Similarly, the expression f(x,y,z)dx∧dy+g(x,y,z)dz∧dx+h(x,y,z)dy∧dz is a 2-form that can be integrated over a surface S: ∫S(f(x,y,z)dx∧dy+g(x,y,z)dz∧dx+h(x,y,z)dy∧dz). The symbol ∧ denotes the exterior product, sometimes called the wedge product, of two differential forms.

- Next to: [[#Hodge theory]], [[#Tullio Levi-Civita]], [[#Shiing-Shen Chern]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]], [[#Élie Cartan]], [[#Frobenius theorem]]
- [Article](https://en.wikipedia.org/wiki/Differential_form)

### Exterior derivative
In mathematics, the exterior derivative extends the concept of the differential of a function to differential forms of higher degree. The exterior derivative was first described in its current form by Élie Cartan in 1899. The resulting calculus, known as exterior calculus, allows for a natural, metric-independent generalization of Stokes' theorem, Gauss's theorem, and Green's theorem from vector calculus. If a differential k-form is thought of as measuring the flux through an infinitesimal k-parallelotope at each point of the manifold, then its exterior derivative can be thought of as measuring the net flux through the boundary of a (k+1)-parallelotope at each point.

- Next to: [[#Inverse function theorem]], [[#Hodge theory]], [[#Chern class]], [[#Tullio Levi-Civita]], [[#Curvature]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]]
- [Article](https://en.wikipedia.org/wiki/Exterior_derivative)

### Generalized Stokes theorem
In vector calculus and differential geometry the generalized Stokes theorem (sometimes with apostrophe as Stokes' theorem or Stokes's theorem), also called the Stokes–Cartan theorem, is a statement about the integration of differential forms on manifolds, which both simplifies and generalizes several theorems from vector calculus. In particular, the fundamental theorem of calculus is the special case where the manifold is a line segment, Green’s theorem and Stokes' theorem are the cases of a surface in ℝ2 or ⁠ℝ3⁠, and the divergence theorem is the case of a volume in ⁠ℝ3⁠. Hence, the theorem is sometimes referred to as the fundamental theorem of multivariate calculus.

- Next to: [[#Inverse function theorem]], [[#Hassler Whitney]], [[#Curvature]], [[#Élie Cartan]], [[#Submanifold]], [[#Lie bracket of vector fields]], [[#Symplectic manifold]]
- [Article](https://en.wikipedia.org/wiki/Generalized_Stokes_theorem)

### Riemannian manifold
In differential geometry, a Riemann space (or Riemannian manifold) is a geometric space on which many geometric notions such as distance, angles, length, volume, and curvature are defined. Euclidean space, the n-sphere, hyperbolic space, and smooth surfaces, such as ellipsoids and paraboloids, are all examples of Riemannian manifolds. Formally, a Riemannian metric (or just a metric) on a smooth manifold is a smoothly varying choice of inner product for each tangent space of the manifold. A Riemannian manifold is a smooth manifold together with a Riemannian metric. The techniques of differential and integral calculus are used to pull geometric data out of the Riemannian metric.

- Next to: [[#Hodge theory]], [[#Theorema Egregium]], [[#Grigori Perelman]], [[#John Milnor]], [[#Tullio Levi-Civita]], [[#Euler characteristic]], [[#Holonomy]]
- [Article](https://en.wikipedia.org/wiki/Riemannian_manifold)

### Metric tensor
In the mathematical field of differential geometry, a metric tensor (or simply metric) is an additional structure on a manifold M (such as a surface) that allows defining distances and angles, just as the inner product on a Euclidean space allows defining distances and angles there. More precisely, a metric tensor at a point p of M is a bilinear form defined on the tangent space at p (that is, a bilinear function that maps pairs of tangent vectors to real numbers), and a metric field on M consists of a metric tensor at each point p of M that varies smoothly with p. A metric tensor, denoted g, is positive-definite if g(v,v)>0 for every nonzero vector v. A manifold equipped with a positive-definite metric tensor is known as a Riemannian manifold.

- Next to: [[#Tullio Levi-Civita]], [[#Gaussian curvature]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]], [[#Sectional curvature]], [[#Élie Cartan]]
- [Article](https://en.wikipedia.org/wiki/Metric_tensor)

### Levi-Civita connection
In Riemannian or pseudo-Riemannian geometry (in particular the Lorentzian geometry of general relativity), the Levi-Civita connection is the unique affine connection on the tangent bundle of a manifold that preserves the (pseudo-)Riemannian metric and is torsion-free. The fundamental theorem of Riemannian geometry states that there is a unique connection that satisfies these properties. The connection formalizes and generalizes the "rolling without slipping or twisting" method of transporting tangent planes of a smooth surface embedded in ℝ3 (or generally, any Riemannian manifold, by the Nash embedding theorems). The covariant derivative is defined given any affine connection.

- Next to: [[#Tullio Levi-Civita]], [[#Holonomy]], [[#Shiing-Shen Chern]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]], [[#Sectional curvature]]
- [Article](https://en.wikipedia.org/wiki/Levi-Civita_connection)

### Connection
In geometry, the notion of a connection makes precise the idea of transporting local geometric objects, such as tangent vectors or tensors in the tangent space, along a curve or family of curves in a parallel and consistent manner. There are various kinds of connections in modern geometry, depending on what sort of data one wants to transport. For instance, an affine connection, the most elementary type of connection, gives a means for parallel transport of tangent vectors on a manifold from one point to another along a curve.

- Next to: [[#Tullio Levi-Civita]], [[#Holonomy]], [[#Shiing-Shen Chern]], [[#Gaussian curvature]], [[#Curvature]], [[#Sectional curvature]], [[#Élie Cartan]]
- [Article](https://en.wikipedia.org/wiki/Connection_%28mathematics%29)

### Parallel transport
In differential geometry, parallel transport (or parallel translation) is a way of transporting geometrical data along smooth curves in a manifold. If the manifold is equipped with an affine connection (a covariant derivative or connection on the tangent bundle), then this connection allows one to transport vectors of the manifold along curves so that they stay parallel with respect to the connection. The parallel transport for a connection thus supplies a way of, in some sense, moving the local geometry of a manifold along a curve: that is, of connecting the geometries of nearby points.

- Next to: [[#Tullio Levi-Civita]], [[#Holonomy]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Curvature]], [[#Bernhard Riemann]], [[#Sectional curvature]]
- [Article](https://en.wikipedia.org/wiki/Parallel_transport)

### Holonomy
In differential geometry, the holonomy of a connection on a smooth manifold is the extent to which parallel transport around closed loops fails to preserve the geometrical data being transported. Holonomy is a general geometrical consequence of the curvature of the connection. For flat connections, the associated holonomy is a type of monodromy and is an inherently global notion. For curved connections, holonomy has nontrivial local and global features. Any kind of connection on a manifold gives rise, through its parallel transport maps, to some notion of holonomy. The most common forms of holonomy are for connections possessing some kind of symmetry.

- Next to: [[#Gaussian curvature]], [[#Curvature]], [[#Sectional curvature]], [[#Élie Cartan]], [[#Principal bundle]], [[#Tangent space]], [[#Tangent bundle]], [[#Connection]]
- [Article](https://en.wikipedia.org/wiki/Holonomy)

### Geodesic
In geometry, a geodesic is a curve representing in some sense the locally shortest path (arc) between two points in a surface, or more generally in a Riemannian manifold. The term also has meaning in any differentiable manifold with a connection. It is a generalization of the notion of a "straight line". The noun geodesic and the adjective geodetic come from geodesy, the science of measuring the size and shape of Earth, though many of the underlying principles can be applied to any ellipsoidal geometry. In the original sense, a geodesic was the shortest route between two points on the Earth's surface. For a spherical Earth, it is a segment of a great circle (see also great-circle distance).

- Next to: [[#Minimal surface]], [[#Flow]], [[#Tullio Levi-Civita]], [[#Euler characteristic]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]]
- [Article](https://en.wikipedia.org/wiki/Geodesic)

### Exponential map
In Riemannian geometry, an exponential map is a map from a subset of a tangent space TpM of a Riemannian manifold (or pseudo-Riemannian manifold) M to M itself. The (pseudo) Riemannian metric determines a canonical affine connection, and the exponential map of the (pseudo) Riemannian manifold is given by the exponential map of this connection.

- In these notes: [[Exponential Map]]
- Next to: [[#Inverse function theorem]], [[#Gaussian curvature]], [[#Poincaré conjecture]], [[#Sectional curvature]], [[#Frobenius theorem]], [[#Submanifold]], [[#Symplectic manifold]]
- [Article](https://en.wikipedia.org/wiki/Exponential_map_%28Riemannian_geometry%29)

### Curvature
In mathematics, curvature is any of several strongly related concepts in geometry that intuitively measure the amount by which a curve deviates from being a straight line or by which a surface deviates from being a plane. If a curve or surface is contained in a larger space, curvature can be defined extrinsically relative to the ambient space. Curvature of Riemannian manifolds of dimension at least two can be defined intrinsically without reference to a larger space. For curves, curvature describes how sharply the curve bends. The canonical examples are circles: smaller circles bend more sharply and hence have higher curvature. For a point on a general curve, the direction of the curve is described by its tangent line.

- Next to: [[#Minimal surface]], [[#Theorema Egregium]], [[#Grigori Perelman]], [[#Euler characteristic]], [[#Holonomy]], [[#Shiing-Shen Chern]], [[#Gaussian curvature]], [[#Carl Friedrich Gauss]]
- [Article](https://en.wikipedia.org/wiki/Curvature)

### Gaussian curvature
In differential geometry, the Gaussian curvature or Gauss curvature (symbol Κ, named after Carl Friedrich Gauss) of a smooth surface in three-dimensional space at a point is the product of the two principal curvatures, κ1 and κ2, at the given point: K=κ1κ2. For example, a sphere of radius r has Gaussian curvature ⁠1/r2⁠ everywhere, and a flat plane and a cylinder have Gaussian curvature zero everywhere. The Gaussian curvature can also be negative, as in the case of a hyperboloid or the inside of a torus.

- Next to: [[#Theorema Egregium]], [[#Grigori Perelman]], [[#Euler characteristic]], [[#Holonomy]], [[#Carl Friedrich Gauss]], [[#Curvature]], [[#Sectional curvature]], [[#Exponential map]]
- [Article](https://en.wikipedia.org/wiki/Gaussian_curvature)

### Theorema Egregium
Gauss's Theorema Egregium (Latin for "remarkable theorem") is a major result of differential geometry, proved by Carl Friedrich Gauss in 1827, that concerns the curvature of surfaces. The theorem says that Gaussian curvature can be determined entirely by measuring angles, distances and their rates of change on a surface, without reference to the particular manner in which the surface is embedded in the ambient 3-dimensional Euclidean space. In other words, the Gaussian curvature of a surface does not change if one bends the surface without stretching it. Thus the Gaussian curvature is an intrinsic invariant of a surface.

- Next to: [[#Gaussian curvature]], [[#Curvature]], [[#Carl Friedrich Gauss]], [[#Tangent space]], [[#Riemann curvature tensor]], [[#Differential geometry]], [[#Riemannian manifold]]
- [Article](https://en.wikipedia.org/wiki/Theorema_Egregium)

### Riemann curvature tensor
In the mathematical field of differential geometry, the Riemann curvature tensor or Riemann–Christoffel tensor (after Bernhard Riemann and Elwin Bruno Christoffel) is the most common way used to express the curvature of Riemannian manifolds. It assigns a tensor to each point of a Riemannian manifold (i.e., it is a tensor field). It is a local invariant of Riemannian metrics that measures the failure of the second covariant derivatives to commute. A Riemannian manifold has zero curvature if and only if it is flat, i.e. locally isometric to the Euclidean space. The curvature tensor can also be defined for any pseudo-Riemannian manifold, or indeed any manifold equipped with an affine connection.

- Next to: [[#Theorema Egregium]], [[#Tullio Levi-Civita]], [[#Holonomy]], [[#Gaussian curvature]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]]
- [Article](https://en.wikipedia.org/wiki/Riemann_curvature_tensor)

### Ricci curvature
In differential geometry, the Ricci curvature tensor, named after Gregorio Ricci-Curbastro, measures how a curved space locally differs from flat space by tracking how nearby geodesics spread apart or converge. Formally, it is a symmetric rank-two tensor obtained by taking a trace of the Riemann curvature tensor of a Riemannian or pseudo-Riemannian metric. In Riemannian geometry, the Ricci curvature in a given tangent direction may be interpreted as an average of the sectional curvatures of planes containing that direction. A further trace of the Ricci curvature yields the scalar curvature.

- Next to: [[#Grigori Perelman]], [[#Chern class]], [[#Tullio Levi-Civita]], [[#Holonomy]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]]
- [Article](https://en.wikipedia.org/wiki/Ricci_curvature)

### Sectional curvature
In Riemannian geometry, the sectional curvature is one of the ways to describe the curvature of Riemannian manifolds. The sectional curvature K(σp) depends on a two-dimensional linear subspace σp of the tangent space at a point p of the manifold. It can be defined geometrically as the Gaussian curvature of the surface which has the plane σp as a tangent plane at p, obtained from geodesics which start at p in the directions of σp (in other words, the image of σp under the exponential map at p). The sectional curvature is a real-valued function on the 2-Grassmannian bundle over the manifold. The sectional curvature determines the Riemann curvature tensor completely.

- Next to: [[#Grigori Perelman]], [[#John Milnor]], [[#Holonomy]], [[#Gaussian curvature]], [[#Poincaré conjecture]], [[#Élie Cartan]], [[#Exponential map]], [[#Tangent space]]
- [Article](https://en.wikipedia.org/wiki/Sectional_curvature)

### Gauss–Bonnet theorem
In differential geometry, the Gauss–Bonnet theorem (or Gauss–Bonnet formula) is a fundamental formula which links the curvature of a surface to its underlying topology. In the simplest application, the case of a triangle on a plane, the sum of its angles is 180 degrees. The Gauss–Bonnet theorem extends this to more complicated shapes and curved surfaces, connecting the local and global geometries. The theorem is named after Carl Friedrich Gauss, who developed a version but never published it, and Pierre Ossian Bonnet, who published a special case in 1848.

- Next to: [[#Euler characteristic]], [[#Shiing-Shen Chern]], [[#Gaussian curvature]], [[#Carl Friedrich Gauss]], [[#Poincaré conjecture]], [[#Frobenius theorem]], [[#Submanifold]]
- [Article](https://en.wikipedia.org/wiki/Gauss%E2%80%93Bonnet_theorem)

### Euler characteristic
In mathematics, and more specifically in algebraic topology and polyhedral combinatorics, the Euler characteristic (or Euler number, or Euler–Poincaré characteristic) is a topological invariant, a number that describes a topological space's shape or structure regardless of the way it is bent. It is commonly denoted by χ (Greek lower-case letter chi). The Euler characteristic was originally defined for polyhedra and used to prove various theorems about them, including the classification of the Platonic solids. It was stated for Platonic solids in 1537 in an unpublished manuscript by Francesco Maurolico.

- Next to: [[#Hairy ball theorem]], [[#Chern class]], [[#John Milnor]], [[#Gaussian curvature]], [[#Poincaré conjecture]], [[#Curvature]], [[#De Rham cohomology]], [[#Vector field]]
- [Article](https://en.wikipedia.org/wiki/Euler_characteristic)

### De Rham cohomology
In mathematics, de Rham cohomology (named after Georges de Rham) is a tool belonging both to algebraic topology and to differential topology, capable of expressing basic topological information about smooth manifolds in a form particularly adapted to computation and the concrete representation of cohomology classes. It is a cohomology theory based on the existence of differential forms with prescribed properties. On any smooth manifold, every exact form is closed, but the converse may fail to hold. Roughly speaking, this failure is related to the possible existence of "holes" in the manifold, and the de Rham cohomology groups comprise a set of topological invariants of smooth manifolds that precisely quantify this relationship.

- Next to: [[#Hodge theory]], [[#Chern class]], [[#Euler characteristic]], [[#Frobenius theorem]], [[#Submanifold]], [[#Lie bracket of vector fields]], [[#Symplectic manifold]]
- [Article](https://en.wikipedia.org/wiki/De_Rham_cohomology)

### Hodge theory
In mathematics, Hodge theory, named after W. V. D. Hodge, is a method for studying the cohomology groups of a smooth manifold M using partial differential equations. The key observation is that, given a Riemannian metric on M, every cohomology class has a canonical representative, a differential form that vanishes under the Laplacian operator of the metric. Such forms are called harmonic. The theory was developed by Hodge in the 1930s to study algebraic geometry, and it built on the work of Georges de Rham on de Rham cohomology. It has major applications in two settings—Riemannian manifolds and Kähler manifolds. Hodge's primary motivation, the study of complex projective varieties, is encompassed by the latter case.

- Next to: [[#Bernhard Riemann]], [[#Élie Cartan]], [[#De Rham cohomology]], [[#Differential form]], [[#Exterior derivative]], [[#Riemannian manifold]]
- [Article](https://en.wikipedia.org/wiki/Hodge_theory)

### Fiber bundle
In mathematics, and particularly topology, a fiber bundle (Commonwealth English: fibre bundle) is a space that is locally a product space, but globally may have a different topological structure. Specifically, the similarity between a space E and a product space B×F is defined using a continuous surjective map, π:E→B, that in small regions of E behaves just like a projection from corresponding regions of B×F to B. The map π, called the projection or submersion of the bundle, is regarded as part of the structure of the bundle. The space E is known as the total space of the fiber bundle, B as the base space, and F the fiber. In the trivial case, E is just B×F, and the map π is just the projection from the product space to the first factor.

- Next to: [[#Exotic sphere]], [[#Hairy ball theorem]], [[#Hassler Whitney]], [[#Chern class]], [[#Tullio Levi-Civita]], [[#Shiing-Shen Chern]], [[#Carl Friedrich Gauss]]
- [Article](https://en.wikipedia.org/wiki/Fiber_bundle)

### Principal bundle
In the mathematical area of topology, a principal bundle is a mathematical object that formalizes some of the essential features of the Cartesian product X×G of a topological space X with a group G, but without requiring a product structure. In the same way as with the Cartesian product, a principal bundle P is equipped with An action of G on P, analogous to (x,g)h=(x,gh) for a product space, where (x,g) is an element of P and h is the group element from G (the group action is conventionally a right action). A projection onto X. For a product space, this is just the projection onto the first factor, (x,g)↦x. Unless it is the product space X×G, a principal bundle lacks a preferred choice of identity cross-section; it has no preferred analog of x↦(x,e).

- Next to: [[#Holonomy]], [[#Shiing-Shen Chern]], [[#Curvature]], [[#Frobenius theorem]], [[#Submanifold]], [[#Lie bracket of vector fields]], [[#Symplectic manifold]]
- [Article](https://en.wikipedia.org/wiki/Principal_bundle)

### Chern class
In mathematics, in particular in algebraic topology, differential geometry and algebraic geometry, the Chern classes are characteristic classes associated with complex vector bundles. They have since become fundamental concepts in many branches of mathematics and physics, such as string theory, Chern–Simons theory, knot theory, and Gromov–Witten invariants. Chern classes were introduced by Shiing-Shen Chern (1946).

- Next to: [[#Hassler Whitney]], [[#Hairy ball theorem]], [[#John Milnor]], [[#Euler characteristic]], [[#Shiing-Shen Chern]], [[#Poincaré conjecture]], [[#Symplectic manifold]], [[#De Rham cohomology]]
- [Article](https://en.wikipedia.org/wiki/Chern_class)

### Symplectic manifold
In differential geometry, a symplectic manifold is a smooth manifold, M, equipped with a closed nondegenerate differential 2-form, ω, called the symplectic form. The study of symplectic manifolds is called symplectic geometry or symplectic topology. Symplectic manifolds arise naturally in abstract formulations of classical mechanics and analytical mechanics as the cotangent bundles of manifolds. For example, in the Hamiltonian formulation of classical mechanics, which provides one of the major motivations for the field, the set of all possible configurations of a system is modeled as a manifold, and this manifold's cotangent bundle describes the phase space of the system.

- Next to: [[#Chern class]], [[#Frobenius theorem]], [[#Submanifold]], [[#Lie bracket of vector fields]], [[#Generalized Stokes theorem]], [[#De Rham cohomology]], [[#Principal bundle]], [[#Vector field]]
- [Article](https://en.wikipedia.org/wiki/Symplectic_manifold)

### Lie group
In mathematics, a Lie group is a group that is also a differentiable manifold, such that group multiplication and taking inverses are both differentiable. A manifold is a space that locally resembles Euclidean space, whereas groups define the abstract concept of a binary operation along with the additional properties it must have to be thought of as a "transformation" in the abstract sense, for instance multiplication and the taking of inverses (to allow division), or equivalently, the concept of addition and subtraction. Combining these two ideas, one obtains a continuous group where multiplying points and their inverses is continuous. If the multiplication and taking of inverses are smooth (differentiable) as well, one obtains a Lie group.

- In these notes: [[Lie Group]]
- Next to: [[#Flow]], [[#John Milnor]], [[#Euler characteristic]], [[#Holonomy]], [[#Shiing-Shen Chern]], [[#Bernhard Riemann]], [[#Élie Cartan]]
- [Article](https://en.wikipedia.org/wiki/Lie_group)

### Submanifold
In mathematics, a submanifold of a manifold M is a subset S which itself has the structure of a manifold, and for which the inclusion map S→M satisfies certain properties. There are different types of submanifolds depending on exactly which properties are required. Different authors often have different definitions.

- Next to: [[#Frobenius theorem]], [[#Lie bracket of vector fields]], [[#Symplectic manifold]], [[#Generalized Stokes theorem]], [[#De Rham cohomology]], [[#Principal bundle]], [[#Vector field]], [[#Exponential map]]
- [Article](https://en.wikipedia.org/wiki/Submanifold)

### Frobenius theorem
In mathematics, Frobenius' theorem gives necessary and sufficient conditions for finding a maximal set of independent solutions of an overdetermined system of first-order homogeneous linear partial differential equations. In modern geometric terms, given a family of vector fields, the theorem gives necessary and sufficient integrability conditions for the existence of a foliation by maximal integral manifolds whose tangent bundles are spanned by the given vector fields. The theorem generalizes the existence theorem for ordinary differential equations, which guarantees that a single vector field always gives rise to integral curves;

- In these notes: [[Frobenius Theorem]]
- Next to: [[#Submanifold]], [[#Lie bracket of vector fields]], [[#Symplectic manifold]], [[#De Rham cohomology]], [[#Principal bundle]], [[#Exponential map]], [[#Vector field]], [[#Tangent space]]
- [Article](https://en.wikipedia.org/wiki/Frobenius_theorem_%28differential_topology%29)

### Inverse function theorem
In mathematical analysis, the inverse function theorem gives sufficient conditions for a function to have an inverse function. The essential idea is that if the best linear approximation to the function at a point is invertible, then with sufficient regularity assumptions, the function should also be invertible near that point. In its simplest form, the theorem states that if a real function f is differentiable in an open interval, with a continuous derivative, then in a neighborhood of any point where the derivative is not zero, f has an inverse function. The inverse function is also continuously differentiable, and the inverse function rule expresses its derivative as the multiplicative inverse of the derivative of f.

- In these notes: [[Inverse Function Theorem]]
- Next to: [[#Generalized Stokes theorem]], [[#Exponential map]], [[#Tangent space]], [[#Exterior derivative]], [[#Differentiable manifold]]
- [Article](https://en.wikipedia.org/wiki/Inverse_function_theorem)

### Minimal surface
In mathematics, a minimal surface is a surface that locally minimizes its area. This is equivalent to having zero mean curvature (see definitions below). The term "minimal surface" is used because these surfaces originally arose as surfaces that minimized total surface area subject to some constraint. Physical models of area-minimizing minimal surfaces can be made by dipping a wire frame into a soap solution, forming a soap film, which is a minimal surface whose boundary is the wire frame. However, the term is used for more general surfaces that may self-intersect or do not have constraints.

- Next to: [[#Shiing-Shen Chern]], [[#Poincaré conjecture]], [[#Curvature]], [[#Bernhard Riemann]], [[#Geodesic]], [[#Differential geometry]]
- [Article](https://en.wikipedia.org/wiki/Minimal_surface)

### Ricci flow
In differential geometry and geometric analysis, the Ricci flow ( REE-chee, Italian: [ˈrittʃi]), sometimes also referred to as Hamilton's Ricci flow, is a certain partial differential equation for a Riemannian metric. It is often said to be analogous to the diffusion of heat and the heat equation, due to formal similarities in the mathematical structure of the equation. However, it is nonlinear and exhibits many phenomena not present in the study of the heat equation. The Ricci flow, so named for the presence of the Ricci tensor in its definition, was introduced by Richard Hamilton, who used it through the 1980s to prove striking new results in Riemannian geometry.

- Next to: [[#Flow]], [[#Grigori Perelman]], [[#John Milnor]], [[#Euler characteristic]], [[#Poincaré conjecture]], [[#Élie Cartan]]
- [Article](https://en.wikipedia.org/wiki/Ricci_flow)

### Poincaré conjecture
In the mathematical field of geometric topology, the Poincaré conjecture (now a theorem) is a statement about the characterization of the 3-sphere (the hypersphere that bounds the 4-ball in four-dimensional space). Originally conjectured by Henri Poincaré in 1904, the theorem concerns spaces that locally look like ordinary three-dimensional Euclidean space but which are finite in extent. Poincaré hypothesized that if such a space has the additional property that each loop in the space can be continuously tightened to a point, then it is necessarily a 3-sphere. Attempts to resolve the conjecture drove much progress in the field of geometric topology during the 20th century. The eventual proof built upon Richard S.

- Next to: [[#Exotic sphere]], [[#Minimal surface]], [[#Grigori Perelman]], [[#Chern class]], [[#John Milnor]], [[#Euler characteristic]], [[#Bernhard Riemann]], [[#Sectional curvature]]
- [Article](https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture)

### Hairy ball theorem
The hairy ball theorem of algebraic topology (formally, the Sphere Vector Field Theory, sometimes called the hedgehog theorem) states that there is no non-vanishing continuous tangent vector field on even-dimensional n-spheres. For the ordinary sphere, or 2‑sphere, if f is a continuous function that assigns a vector in ℝ3 to every point p on a sphere such that f(p) is always tangent to the sphere at p, then there is at least one pole, a point where the field vanishes (a p such that f(p) = 0). The theorem was first proven by Henri Poincaré for the 2-sphere in 1885, and extended to higher even dimensions in 1912 by L. E. J. Brouwer.

- In these notes: [[Hairy Ball Theorem]]
- Next to: [[#Chern class]], [[#Euler characteristic]], [[#Vector field]], [[#Tangent bundle]], [[#Fiber bundle]], [[#Differentiable manifold]]
- [Article](https://en.wikipedia.org/wiki/Hairy_ball_theorem)

### Exotic sphere
In an area of mathematics called differential topology, an exotic sphere is a differentiable manifold M that is homeomorphic but not diffeomorphic to the standard Euclidean n-sphere. That is, M is a sphere from the point of view of all its topological properties, but carrying a smooth structure that is not the familiar one (hence the name "exotic"). The first exotic spheres were constructed by John Milnor (1956) in dimension n=7 as S3-bundles over S4. He showed that there are at least 7 differentiable structures on the 7-sphere.

- Next to: [[#Grigori Perelman]], [[#John Milnor]], [[#Poincaré conjecture]], [[#Fiber bundle]], [[#Differentiable manifold]]
- [Article](https://en.wikipedia.org/wiki/Exotic_sphere)

## People

### Carl Friedrich Gauss
Johann Carl Friedrich Gauss (German: Gauß; 30 April 1777 – 23 February 1855) was a German polymath active as a mathematician, astronomer, geodesist, and physicist, who contributed to many fields in mathematics and science. His mathematical contributions spanned the branches of number theory, algebra, analysis, geometry, statistics, and probability. Gauss was director of the Göttingen Observatory in Germany and professor of astronomy from 1807 until his death in 1855. From an early age, Gauss was known as a child prodigy in mathematics. While studying at the University of Göttingen, he propounded several mathematical theorems. As an independent scholar, he wrote the masterpieces Disquisitiones Arithmeticae and Theoria motus corporum coelestium.

- Next to: [[#Theorema Egregium]], [[#Gaussian curvature]], [[#Shiing-Shen Chern]], [[#Curvature]], [[#Bernhard Riemann]], [[#Lie derivative]], [[#Differential form]], [[#Gauss–Bonnet theorem]]
- [Article](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss)

### Bernhard Riemann
Georg Friedrich Bernhard Riemann (17 September 1826 – 20 July 1866) was a German mathematician who made profound contributions to analysis, number theory, and differential geometry. In the field of real analysis, he is mostly known for the first rigorous formulation of the integral, the Riemann integral, and his work on Fourier series. His contributions to complex analysis include most notably the introduction of Riemann surfaces, breaking new ground in a natural, geometric treatment of complex analysis. His 1859 paper on the prime-counting function, containing the original statement of the Riemann hypothesis, is regarded as a foundational paper of analytic number theory.

- Next to: [[#Hodge theory]], [[#Minimal surface]], [[#Shiing-Shen Chern]], [[#Poincaré conjecture]], [[#Carl Friedrich Gauss]], [[#Élie Cartan]], [[#Lie derivative]], [[#Differential form]]
- [Article](https://en.wikipedia.org/wiki/Bernhard_Riemann)

### Élie Cartan
Élie Joseph Cartan (French: [kaʁtɑ̃]; 9 April 1869 – 6 May 1951) was an influential French mathematician who did fundamental work in the theory of Lie groups, differential systems (coordinate-free geometric formulation of PDEs), and differential geometry. He also made significant contributions to general relativity and indirectly to quantum mechanics. He is widely regarded as one of the greatest mathematicians of the twentieth century. His son Henri Cartan was an influential mathematician working in algebraic topology.

- Next to: [[#Hodge theory]], [[#Holonomy]], [[#Shiing-Shen Chern]], [[#Bernhard Riemann]], [[#Sectional curvature]], [[#Generalized Stokes theorem]], [[#Lie derivative]], [[#Differential form]]
- [Article](https://en.wikipedia.org/wiki/%C3%89lie_Cartan)

### Tullio Levi-Civita
Tullio Levi-Civita, (English:; Italian: [ˈtulljo ˈlɛːvi ˈtʃiːvita]; 29 March 1873 – 29 December 1941) was an Italian mathematician, most famous for his work on absolute differential calculus (tensor calculus) and its applications to the theory of relativity, but who also made significant contributions in other areas. He was a pupil of Gregorio Ricci-Curbastro, the inventor of tensor calculus. His work included foundational papers in both pure and applied mathematics, celestial mechanics (notably on the three-body problem), analytic mechanics (the Levi-Civita separability conditions in the Hamilton–Jacobi equation) and hydrodynamics.

- Next to: [[#Lie derivative]], [[#Differential form]], [[#Connection]], [[#Metric tensor]], [[#Levi-Civita connection]], [[#Exterior derivative]], [[#Parallel transport]], [[#Geodesic]]
- [Article](https://en.wikipedia.org/wiki/Tullio_Levi-Civita)

### Shiing-Shen Chern
Shiing-Shen Chern (Chinese: 陳省身; pinyin: Chén Xǐngshēn; October 26, 1911 – December 3, 2004) was a Chinese-born American mathematician. He made fundamental contributions to differential geometry and topology. He has been called the "father of modern differential geometry" and is widely regarded as a leader in geometry and one of the greatest mathematicians of the twentieth century, winning numerous awards and recognition including the Wolf Prize and the inaugural Shaw Prize.

- Next to: [[#Hassler Whitney]], [[#Minimal surface]], [[#Chern class]], [[#John Milnor]], [[#Curvature]], [[#Carl Friedrich Gauss]], [[#Bernhard Riemann]], [[#Élie Cartan]]
- [Article](https://en.wikipedia.org/wiki/Shiing-Shen_Chern)

### Hassler Whitney
Hassler Whitney (March 23, 1907 – May 10, 1989) was an American mathematician. He was one of the founders of singularity theory, and did foundational work in manifolds, embeddings, immersions, characteristic classes and, geometric integration theory.

- Next to: [[#Chern class]], [[#John Milnor]], [[#Shiing-Shen Chern]], [[#Generalized Stokes theorem]], [[#Fiber bundle]], [[#Differentiable manifold]]
- [Article](https://en.wikipedia.org/wiki/Hassler_Whitney)

### John Milnor
John Willard Milnor (born February 20, 1931) is an American mathematician known for his work in differential topology, algebraic K-theory and low-dimensional holomorphic dynamical systems. Milnor is a distinguished professor at Stony Brook University and the only mathematician to have won the Fields Medal, the Wolf Prize, the Abel Prize and all three Steele prizes.

- Next to: [[#Exotic sphere]], [[#Hassler Whitney]], [[#Grigori Perelman]], [[#Chern class]], [[#Euler characteristic]], [[#Shiing-Shen Chern]], [[#Poincaré conjecture]], [[#Sectional curvature]]
- [Article](https://en.wikipedia.org/wiki/John_Milnor)

### Grigori Perelman
Grigori Yakovlevich Perelman is a Russian mathematician and geometer who is known for his contributions to the fields of geometric analysis, Riemannian geometry, and geometric topology. In 2005, Perelman resigned from his research post in Steklov Institute of Mathematics. In 2006, he said that he had quit professional mathematics because he was disappointed in the ethical standards in the field. He lives in seclusion in Saint Petersburg and has declined requests for interviews since 2006. In the 1990s, partly in collaboration with Yuri Burago, Mikhael Gromov, and Anton Petrunin, he made contributions to the study of Alexandrov spaces. In 1994, he proved the soul conjecture in Riemannian geometry, which had been an open problem for 20 years.

- Next to: [[#Exotic sphere]], [[#John Milnor]], [[#Gaussian curvature]], [[#Curvature]], [[#Poincaré conjecture]], [[#Sectional curvature]], [[#Vector field]], [[#Ricci flow]]
- [Article](https://en.wikipedia.org/wiki/Grigori_Perelman)

<!-- vanta: above this line is rewritten, below it is yours -->
