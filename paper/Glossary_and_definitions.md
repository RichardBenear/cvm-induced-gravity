### Gravity, clocks, and the vacuum

**Action.** A quantity built by integrating a system’s Lagrangian over time, or its Lagrangian density over spacetime. The classical equations follow by asking which histories make the action stationary. The paper’s main calculation is static and uses an energy that is minimized over allowed lapse profiles.

**Metric, \(g\).** The field that tells you how to calculate physical lengths, angles, and elapsed times from coordinate differences. In general relativity the metric is dynamical. In the CVM calculations, the lattice and the geometric variables used to probe the vacuum response are specified as part of the model.

**Lapse, \(N_x\); lapse perturbation, \(\delta N_x\).** The local rate of proper time relative to coordinate time. For an observer at rest in the coordinates, with zero shift, \(d\tau=N_x\,dt\). In the model \(N_x=1\) is the uniform reference clock rate, and \(\delta N_x=N_x-1\) measures a departure from it. Near the Newtonian limit, \(\delta N\simeq\Phi/c^2\), where \(\Phi\) is the Newtonian potential.

**Einstein–Hilbert action.** The curvature term in general relativity’s gravitational action. In units with \(c=\hbar=1\),
\[
S_{\rm EH}=\frac{1}{16\pi G}\int d^4x\,\sqrt{-g}\,R.
\]
Here \(R\) measures spacetime curvature and \(\sqrt{-g}\,d^4x\) is the invariant spacetime volume element. Varying the metric gives Einstein’s field equations when the matter action and appropriate boundary treatment are included. The CVM paper’s static test concerns a lapse stiffness. Its tensor extension separately compares selected coefficients with those obtained from the Einstein–Hilbert action. [Sakharov’s original paper](https://ayuba.fr/pdf/sakharov_qvf.pdf)

**Newton’s constant, \(G\); cosmological constant, \(\Lambda\).** \(G\) sets the strength of Newtonian gravity and appears inversely in the Einstein–Hilbert action. The cosmological constant contributes a term proportional to spacetime volume, obtained by replacing \(R\) with \(R-2\Lambda\) in that action. In the paper’s static normalization, \(G=1/(4\pi K)\) when the sources are expressed in mass units. The strength in Skyrme-knot units also depends on the declared conversion between the two sectors.

**Sakharov induced gravity.** The proposal that quantum matter can generate geometric terms in an effective action. If the vacuum energy depends on the background geometry, changing that geometry costs energy. The central CVM test asks whether this kind of response, computed in a specific lattice model, predicts a force between separately calibrated sources. [Sakharov’s original paper](https://ayuba.fr/pdf/sakharov_qvf.pdf)

**Effective action; integrating out.** An effective action describes selected variables after the effects of other degrees of freedom have been accounted for. Here the matter field is treated quantum mechanically at each prescribed geometry, leaving an energy or response expressed in terms of the geometry. In the static calculation this involves computing the matter vacuum energy for the chosen lapse.

**Vacuum; zero-point energy.** The vacuum is the ground state of the matter field in the specified background. Its energy can depend on the background even when no particles or defects have been added. The paper uses the *change* in that energy under a change of lapse or metric.

### Lattice geometry and matter fields

**Counted-Vacuum Model (CVM).** The paper’s lattice construction. Matter terms receive weights based on local clock rates and on how their ingredients occupy or cross lattice cells. The vacuum response is computed from those weighted matter terms and used to forecast static interactions.

**Cubic lattice; site, link, plaquette, cube.** A regular three-dimensional grid with spacing \(a\). Its elementary cells are the site or vertex (0-dimensional), link or edge (1-dimensional), plaquette or square face (2-dimensional), and cube (3-dimensional). The paper uses \(a=1\) for the planar calculation and \(h\) for the spacing in the knot discretization.

**Cochain; differential form.** A differential form is a field one can integrate over oriented geometric objects of the appropriate dimension. For example, a 1-form can be integrated along a path and a 2-form over a surface. A \(k\)-cochain is the lattice analogue. It assigns a value to each oriented \(k\)-cell, so reversing the orientation reverses the sign.

**Exterior derivative, \(\mathrm d\); adjoint, \(\mathrm d^\dagger\).** The exterior derivative raises form degree by one and packages operations related to the gradient and curl. On the lattice it is built from which oriented cells bound which larger cells. Its adjoint lowers degree and depends on the inner product. Since \(\mathrm d^2=0\), the operator \(\mathrm d+\mathrm d^\dagger\) squares to the corresponding Laplacian, \(\mathrm d\mathrm d^\dagger+\mathrm d^\dagger\mathrm d\).

**Hodge star; Hodge weights.** The Hodge star uses the metric and orientation to pair \(k\)-forms with forms of complementary degree. On a lattice, Hodge weights encode metric information in the inner product or couplings between cells. This is how geometry can enter a form-based calculation even when the cell connectivity stays fixed.

**Dirac–Kähler fermion.** A fermionic field assembled from forms of several degrees, represented here by cochains on cells of several dimensions. The kinetic operator is built using \(\mathrm d+\mathrm d^\dagger\). This packages fermionic degrees of freedom geometrically. How those degrees of freedom couple to curvature matters when comparing this construction with ordinary spinors. [Becher and Joos, *The Dirac–Kähler Equation and Fermions on the Lattice*](https://bib-pubdb1.desy.de/record/397140/)

**Dirac–Kähler vacuum; Dirac sea.** In the static calculation, assemble the one-particle Dirac–Kähler Hamiltonian \(H[N]\) at the chosen lapse and sum its occupied negative-energy eigenvalues. This filled-negative-energy prescription is the sea. The *empty-sea response* means calculating its response with no test defects or knots present, while retaining the quantum matter that makes up the vacuum.

**Spinor; Clifford algebra.** A spinor transforms under rotations differently from an ordinary vector. A spin-\(\tfrac12\) spinor changes sign under a \(2\pi\) rotation and returns to its original value under a \(4\pi\) rotation. Gamma matrices act on spinors and obey the Clifford anticommutation relation \(\{\gamma^a,\gamma^b\}=2\eta^{ab}\). The paper’s spinor tensor calculation uses a separate matter construction from the static Dirac–Kähler sea.

**Spin connection.** A rule for comparing spinors in neighboring local frames. If the frames are rotated relative to one another, the connection supplies the corresponding transformation on spinors. It lets the derivative of a spinor include the effect of geometry.

**Counting rule U; cell-rate rules G and A.** Rule U prescribes the lapse power \(N^{1+\ell+d(p-1)}\) for the matter terms discussed in the paper. Here \(\ell\) counts crossed links, \(d\) is the number of spatial dimensions, and \(p\) is the number of densities sharing a cell. Rules G and A answer a different question: how to assign one lapse to a cell whose vertices have different lapses. G uses the geometric mean and A the arithmetic mean. The letter G in “rule G” is unrelated to Newton’s constant.

**Covariant coupling; minimal coupling.** A covariant coupling is written so that it transforms consistently with the relevant geometric symmetry. Minimal coupling usually means introducing geometry through the metric, volume element, or covariant derivative required by the flat-space expressions. Additional explicit curvature interactions, such as \(\xi R\phi^2\), are possible choices. The paper tests particular lapse weights and curvature couplings.

**Wilson regulator; staggered discretization.** Two approaches to lattice fermions. A naive derivative can yield extra low-energy fermion modes called *doublers*. A Wilson term lifts these modes with an added lattice term. Staggered formulations distribute fermionic components over different lattice sites. The paper discusses a Wilson comparison for stiffness and uses a staggered Hamiltonian for the entanglement check.

### Static response, charges, and test bodies

**Local normal ordering.** The paper’s prescription for subtracting, at each site, the vacuum energy density of a uniform lattice running at that site’s lapse. It chooses a local reference energy before extracting the response to spatial variation. The prescription is a modeling choice.

**Tadpole; uniform lapse term.** In an expansion about \(N=1\), a tadpole is a term linear in \(\delta N\), which can shift the preferred background. A uniform quadratic term assigns an energy cost or gain to \((\delta N)^2\) even without spatial gradients. A *gradient stiffness* is the separate coefficient governing the cost of spatial variation.

**Linear response; Hessian, \(A_{xy}\).** Linear response describes the leading change caused by a small disturbance. The Hessian is the matrix of second derivatives of the energy. Here its empty-vacuum value gives the quadratic energy \(\tfrac12\delta N^{\mathsf T}A\delta N\). Adding a linear source term \(q^{\mathsf T}\delta N\) and minimizing gives \(\delta N=-A^{-1}q\) on the allowed modes.

**Response kernel, \(\Pi(k)\); lapse stiffness, \(K\).** In a uniform lattice, Fourier waves diagonalize the response. \(\Pi(k)\) is the response per lattice site to a lapse ripple of wavevector \(k\). At long wavelengths \(\Pi(k)\simeq K\widehat{k}^{\,2}\), so \(K\) measures the energy cost of gentle spatial variation. The planar test probes the resulting force amplitude much more strongly than it distinguishes the detailed shape of \(\Pi(k)\).

**Lattice Laplacian; \(\widehat{k}^{\,2}\).** The discrete analogue of the operator \(\nabla^2\). On the unit cubic lattice, the eigenvalue of its negative on a Fourier mode is \(\widehat{k}^{\,2}=4\sum_i\sin^2(k_i/2)\). This approaches \(\sum_i k_i^2\) at small \(k\). The sine form matters when wavelengths approach the lattice spacing.

**Poisson equation; Green function.** A Poisson equation relates a static potential to its source. In the paper’s long-wavelength limit it has the form \(K\nabla^2\delta N=q\). A Green function is the response to an elementary source. Adding translated and weighted copies gives the field of an extended source. The planar forecast uses a periodic Green function, while the knot forecast uses a free-space construction.

**Periodic boundary conditions; zero mode; fixed mean lapse.** A periodic box wraps one side onto the other. Its Green function incorporates that global condition and differs from the isolated-source Green function in infinite space. The \(k=0\) Fourier mode is spatially constant. Fixing the average lapse at 1 excludes that mode when solving for \(\delta N\). For periodic Poisson, projecting out the mean source is equivalent to including a uniform compensating background.

**Planar mass defect, \(\delta\).** A change \(\delta\) in the fermion mass on one lattice plane. It is an imposed extended source. Because the setup is uniform across each plane, the lapse varies only in the direction normal to it. The planar \(q_x\) is a charge integrated across an entire plane. In this geometry \(d\) denotes separation in planes.

**Skyrme knot; Skyrmion; winding number, \(B\).** A Skyrmion is a localized, self-bound configuration of a field. The field tends to a common value far away, so the configuration can wrap its space of possible field values an integer number of times. That integer is \(B\). A \(B=1\) configuration wraps once. The paper calls these configurations knots and uses them as extended test bodies whose internal stresses can be varied. Their topology resides in the field configuration. [Skyrme, *A Unified Field Theory of Mesons and Baryons*](https://doi.org/10.1016/0029-5582(62)90775-7)

**Active charge, \(Q_a\); passive charge, \(Q_p\).** Active charge measures how strongly a body sources a lapse perturbation. It is obtained by summing or integrating the appropriate energy derivative with respect to lapse. Passive charge measures how strongly that body responds to an imposed lapse gradient and is inferred from its force. In a weak uniform gradient, the operational form is \(F_i\simeq-Q_p\,\partial_iN\). These are lapse couplings, expressed as mass-like charges, rather than electric charges.

**Active-only and active–passive forecasts, \(F_{aa}\) and \(F_{\rm pred}\).** \(F_{aa}\) uses the active charge on both sides of the force calculation. For the identical knots tested in GC123, the paper’s corrected forecast is \(F_{\rm pred}=(Q_p/Q_a)F_{aa}\). This distinction matters because the isolated knot’s measured \(Q_p\) and \(Q_a\) differ at the lattice spacings tested.

**Stress–energy tensor, \(T^{\mu\nu}\); stress trace.** \(T^{00}\) is energy density in a local inertial frame, and the spatial components describe momentum flux and stress. The sum \(\sum_i T^{ii}\) is the spatial stress trace. The combination \(\rho+3p\) is shorthand for energy density plus this trace when \(p\) is the mean diagonal stress. This explains why changing a knot’s internal stresses can affect its lapse charge.

**Inertial mass; Laue relation.** Inertial mass measures how much momentum a body acquires per unit small velocity. For a stressed static configuration, the paper compares the momentum response along \(x\) with \(E+\int T^{xx}\,d^3x\), in units \(c=1\). The stress term matters when interpreting the boosts of squeezed or stretched configurations.

**Lapse relaxation; lapse-mediated pull.** Relaxation means finding the lapse profile that minimizes the specified static energy subject to its constraints. For knots, the pull is measured as the initial momentum rate with the lapse field on minus the corresponding rate with it off. The subtraction isolates the effect attributed to the lapse from the baseline interaction of the two Skyrme fields.

**Self-field; overlap; monopole.** A body’s self-field is the lapse perturbation caused by its own charge. Overlap measures how much the spatial charge profiles of two bodies occupy the same region. The monopole approximation treats a compact source through its total charge at distances large compared with its size. Extended structure and overlap can matter at shorter separations.

**Coupling conversion, \(\kappa_0\) and \(\varepsilon\).** The vacuum calculation and the Skyrme calculation use different numerical units. The paper fixes \(\kappa_0\) before the pair tests and uses a corresponding factor \(\varepsilon\) to link the two calculations. Agreement with the absolute forecast tests the combined normalization at that declared coupling.

### Tensor response and regulators

**Linearized general relativity; tensor perturbation.** Linearized GR expands Einstein’s equations about a chosen background and keeps the leading equations for small metric disturbances. A tensor perturbation here is a shear-like disturbance of the spatial metric. In the extension the paper writes \(g=\exp(h)\), where \(h\) is a perturbation matrix. This \(h\) is distinct from the spacing used in the Skyrme calculations.

**Transverse-traceless (TT); plus and cross polarizations.** *Transverse* means a disturbance lies in the plane perpendicular to its wavevector. *Traceless* means the sum of its diagonal strains vanishes. There are two independent TT shear patterns for a wave in three spatial dimensions. The plus pattern stretches one transverse axis while compressing the other. The cross pattern has its axes rotated by \(45^\circ\).

**Two-derivative coefficients; dispersion relation.** Leading temporal and spatial gradient terms have coefficients multiplying frequency squared and wavevector squared. A dispersion relation gives \(\omega\) as a function of \(\mathbf{k}\) for a propagating mode. If a massless mode has temporal coefficient \(Z_t\) and spatial coefficient \(Z_s\), its long-wavelength speed along that direction would satisfy \(v^2=Z_s/Z_t\) under the corresponding Lorentzian interpretation.

**Light cone; luminal speed; anisotropy; birefringence.** The light cone separates events that can be connected by light signals from events that lie outside that causal reach. Luminal speed equals the reference light speed. Anisotropy means the inferred speed changes with direction. Birefringence means different polarizations travel at different speeds along the same direction. The paper reports speed ratios inferred from selected channels of a subtracted Euclidean response.

**One-\(G\) ratio, \(2K_+/K_N\).** A comparison between the coefficient \(K_+\) for the plus polarization and the lapse coefficient \(K_N\). In the paper’s conventions, linearized GR gives \(2K_+/K_N=1/4\). Agreement checks a relative normalization of selected terms in the quadratic response.

**Euclidean response; analytic continuation.** A Euclidean calculation uses imaginary time, typically related to real time by a Wick rotation. This often makes the vacuum calculation easier. Analytic continuation uses a function computed or fitted at Euclidean frequency to infer its behavior at real frequency. Claims about propagating waves depend on the poles and residues of that continued response.

**Zero-momentum subtraction; uniform tensor term.** The subtraction replaces the raw response \(\Pi(q)\) with \(\Pi(q)-\Pi(0)\) to isolate its leading variation with wavevector. The uniform term is the piece removed by this operation. In the tensor extension it can dominate the gradient term at small \(q\), so the derivative coefficients and the raw response answer different questions. The paper interprets the surviving raw term as a lattice tensor mass term.

**Gauge identity; gauge-identity residual.** A gauge symmetry changes the mathematical description while preserving the physical state. Its identities impose relations among response coefficients. A residual measures how closely the calculated coefficients satisfy one such relation in a given channel. The reported residuals refer to the channels tested.

**Pauli–Villars spectrum.** A set of auxiliary regulator contributions specified by their masses and signed weights. They are chosen so high-momentum pieces cancel when summed with the target field’s contribution. In the CVM tensor extension, changing that spectrum changes the response being compared with GR. [Pauli and Villars, *On the Invariant Regularization in Relativistic Quantum Theory*](https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.21.434)

**Supertrace, \(\mathrm{STr}\); balanced spectrum.** In this paper, a supertrace is a signed, weighted sum over the fields in a spectrum. Schematically, \(\mathrm{STr}\,f(M)=\sum_i w_i f(M_i)\), with multiplicities and signs included in \(w_i\). Conditions such as \(\mathrm{STr}\,1=\mathrm{STr}\,M^2=\mathrm{STr}\,M^4=0\) impose cancellations. The paper also compares designs constrained by a log-weighted fourth moment or by a sixth moment.

**Grassmann field; spin–statistics; negative norm.** Grassmann variables anticommute and are used to represent fermions. The spin–statistics connection in ordinary relativistic quantum theory ties half-integer spin to fermionic statistics and integer spin to bosonic statistics, under its usual assumptions. A negative-norm state has a negative inner product with itself, obstructing an ordinary probability interpretation. Formal regulator contributions can carry such signs, which is one reason their physical interpretation requires care.

**Weyl curvature; Weyl coefficient.** The Weyl tensor is the trace-free part of spacetime curvature and contains tidal curvature information. The paper compares coefficients associated with Weyl curvature to distinguish the geometric response of form-based fermions from that of spinors. Here *Weyl coefficient* refers to curvature response. It is distinct from a *Weyl spinor*, which is a spinor of definite chirality.

**Pole, residue, and ghost.** A pole of a propagator is a singularity associated with a possible excitation. Its residue measures the strength and sign of the excitation’s contribution near that pole. A ghost in this context is an excitation with the wrong kinetic or residue sign. The paper checks one polarization at zero spatial momentum in a specified frequency window.

**Pair threshold, \(2\mu\).** The energy at which two excitations of lightest mass \(\mu\) can first be produced at zero total spatial momentum, in the paper’s units. The analytic response can change character across this threshold. The paper’s continuation check is restricted to the range below it.

### Benchmarks, numerical tests, and appendix terms

**Ultraviolet cutoff; infrared limit; continuum limit.** The ultraviolet concerns large momenta and short distances. A lattice spacing imposes a high-momentum scale of order \(1/a\). The infrared concerns small momenta and long distances. Taking a low-momentum limit at fixed spacing is a different operation from taking a continuum limit, where spacing goes to zero with physical scales held fixed.

**Brillouin zone; axial and face-diagonal modes.** The first Brillouin zone is the set of distinct wavevectors on a periodic lattice, since shifts by reciprocal-lattice vectors give equivalent phases. An axial mode points along a grid axis, such as \((1,0,0)\). A face-diagonal mode points along a square face diagonal, such as \((1,1,0)\). These directions coincide in an isotropic continuum response at matched wavevector magnitude. A cubic grid can distinguish them.

**Finite difference; stencil; Hellmann–Feynman derivative.** A finite difference estimates a derivative using neighboring numerical values. A stencil specifies those neighbors and their weights. The Hellmann–Feynman method gives the derivative of an eigenvalue from the expectation value of the derivative of the Hamiltonian. Summing over occupied states gives the corresponding sea-energy derivative used in charge calibration.

**Prospective forecast; frozen criterion; post hoc explanation.** A prospective forecast is recorded before the comparison run. A frozen criterion states the agreement required in advance. A post hoc explanation is developed after seeing a discrepancy. In this paper, the passive-charge explanation of GC95 was post hoc. GC96 tested a force ratio prospectively, and GC123 tested an absolute pull prospectively.

**Reconstruction; simulation rerun.** A reconstruction recalculates reported quantities from archived records, for example deriving a force ratio from stored momentum rates. A rerun solves the underlying model again to create new records. The paper’s bundled reconstruction script performs the former.

**Equivalence principle; Eötvös parameter.** The weak equivalence principle concerns whether freely falling test bodies in the same imposed field have the same acceleration regardless of their composition. An Eötvös parameter quantifies differential acceleration, commonly as \(2(a_1-a_2)/(a_1+a_2)\) along the direction of fall, up to sign convention. The contact benchmark tests how chosen interaction weights affect universality of free fall.

**Contact interaction; Maxwell and Klein–Gordon benchmarks.** A contact interaction couples degrees of freedom at the same point or across a small set of neighboring lattice cells. In the paper’s separate counting-rule checks, Maxwell fields describe electromagnetic waves and a Klein–Gordon field describes a relativistic spin-zero field. The lapse weights that reproduce the tested Maxwell behavior give different results when applied in the same way to the second-order scalar equation.

**Entanglement entropy; entropy per area, \(S/A\).** Divide the vacuum into two regions and discard the information in one by tracing it out. The entropy \(S=-\mathrm{Tr}(\rho_{\rm red}\ln\rho_{\rm red})\) of the remaining reduced state measures its entanglement with the discarded region when the full state is pure. The appendix divides this entropy by the area \(A\) of the dividing surface and compares it with \(1/(4G)\) in natural units. It uses a staggered regulator for the entropy calculation. [Srednicki, *Entropy and Area*](https://arxiv.org/abs/hep-th/9303048)

**Natural units.** The paper often takes \(\hbar=c=1\). Time then has the same units as length, and mass the same units as energy. Setting \(a=1\) additionally measures lengths in units of the lattice spacing. It is useful to check which units are in use when comparing the planar and knot sections.

### Symbols that change meaning

| Symbol | Meaning in context |
|---|---|
| \(A\) | Vacuum Hessian in the static equations, area in \(S/A\), or arithmetic averaging in “rule A.” |
| \(a,\ h\) | \(a\) is the reference lattice spacing, set to 1 for planar tests. \(h\) is the knot spacing in the static results and a tensor perturbation matrix in \(g=\exp(h)\). |
| \(d,\ \mathrm d\) | \(d\) is separation in pair tests or spatial dimension in rule U. \(\mathrm d\) is the exterior derivative. |
| \(G,\ G_{xy}\) | \(G\) is Newton’s constant or a label for geometric averaging. \(G_{xy}\) is the Green matrix for the planar response. |
| \(k\) | Cell dimension in “\(k\)-cell,” or Fourier mode label or wavevector in the response equations. |
| \(K,\ K_N,\ K_+,\ K_\times\) | Static lapse stiffness \(K\) and the lapse or shear coefficients used in the separate tensor comparison. |
| \(q_x,\ Q_a,\ Q_p,\ q\) | \(q_x\) is a local or plane-integrated source, depending on geometry. Capital \(Q_a,Q_p\) are body charges. In the tensor section \(q\) denotes a wavevector. |
| \(\delta,\ \delta N,\ \delta t\) | A defect’s mass shift, a departure from the reference lapse, and the time step used in estimating a momentum rate, respectively. |