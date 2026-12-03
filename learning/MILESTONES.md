# Learning milestones

The first 12 milestones connect states, maps, readout, and statistical testing to the definition of detailed balance. The final 18 explain how the observation restriction creates an ambiguity, how that ambiguity sets the one-delay shot cost, and what changing the delay recovers. Section numbers marked RH refer to the [public author PDF by Rivas and Huelga](https://arxiv.org/pdf/1104.5242). The [bridge](BRIDGE.md) provides a worked qutrit example.

## Background and preliminaries

### M01 · One experimental shot

**Question.** What is known before a shot, and what does its outcome report?

**Target.** Specify a complete orthonormal basis, the index of the prepared rank-one projector, the evolution delay, and the measured output index. Use the Born rule to write the probability of that outcome.

**Connection.** This is the operational unit from which transition matrices and shot counts are built. [Experiment](../science/model.md)

### M02 · The maximally mixed stationary state

**Question.** Why is the reference state known even when the generator is unknown?

**Target.** Explain why unitality fixes $`I/d`$ and trace preservation fixes total probability. Separate stationarity from uniqueness of the stationary state.

**Connection.** M01 supplies the state–map picture. The known stationary state fixes the inner product used to compare the two time directions. [RH §5.4 and project model](../science/model.md)

### M03 · The space of observable deviations

**Question.** Where does the number $`d^2-1`$ come from?

**Target.** Decompose a Hermitian matrix into its identity component and a traceless part. On the traceless part, use the real Hilbert–Schmidt inner product and distinguish the induced norm of a map from its Frobenius norm.

**Connection.** M02 identifies the distinguished identity direction. Removing it leaves the finite real space on which the time-grid dimension is counted. [RH §2.1 and project model](../science/model.md)

### M04 · Physical channel maps

**Question.** What must an evolution do to states, including states correlated with another system?

**Target.** State complete positivity and trace preservation. Explain how these differ from Hilbert–Schmidt self-adjointness, and why a physical generator need not itself be a channel.

**Connection.** M01–M03 set up the maps and their inner product. These physicality constraints will matter when changing a channel without changing its observed entries. [RH §§4.2–4.3 and generator construction](../science/alias.md)

### M05 · Repeating an evolution interval

**Question.** Why are measurements at $`h`$ and $`2h`$ related?

**Target.** Use time homogeneity to derive $`T_{s+t}=T_sT_t`$ and $`T_{jh}=T_h^j`$. Keep channel composition distinct from composition of measured population tables.

**Connection.** M04 supplies the channel. Taking powers before observing it can expose effects that are absent from the observed table at one time. [RH §§2.2–2.3 and delay grid](../science/delay_grid.md)

### M06 · The generator at time zero

**Question.** How is a differential law encoded in the channel family?

**Target.** Distinguish $`L`$, $`e^{tL}`$, and the leading difference quotient $`(e^{tL}-I)/t`$. Explain the physical role of the Hamiltonian and dissipative terms in the GKLS representation.

**Connection.** M04–M05 give the connection between physical channels and a homogeneous flow. The differential law is the object whose detailed balance will be tested. [RH §5.2, Theorem 5.1, and project model](../science/model.md)

### M07 · Hamiltonian rotations

**Question.** How does an energy difference enter the generator on a coherence?

**Target.** For diagonal $`H`$, calculate the action of $`-i[H,\cdot]`$ on $`|i\rangle\langle j|`$. Explain why three frequencies on a cycle sum to zero when they all come from one Hamiltonian.

**Connection.** M03 and M06 turn coherent motion into a skew map on traceless Hermitian operators. The cycle relation will identify a skew contribution that cannot be removed by changing $`H`$. [RH §3 and qutrit coherence blocks](../science/alias.md)

### M08 · Depolarization and dephasing

**Question.** What does each dissipator do to populations and coherences?

**Target.** Apply $`X\mapsto\mathrm{Tr}(X)I/d-X`$ and $`X\mapsto-[H,[H,X]]/2`$ to diagonal and off-diagonal matrix units. Identify the direction toward the mixed state and the dependence of dephasing on squared energy gaps.

**Connection.** M06–M07 supply the generator and its preferred basis. The two terms provide both strict positivity and different attenuation rates in the qutrit example. [RH §§5.2, 5.4 and example](BRIDGE.md#work-one-qutrit-through-the-full-experiment)

### M09 · Adjoints and skew parts

**Question.** What changes when input and output are interchanged in a linear observation?

**Target.** Use the Hilbert–Schmidt adjoint to move the generator to the other side of a trace pairing. Split a real linear map into its self-adjoint and skew parts, then place Hamiltonian derivations in the skew part.

**Connection.** M03 supplies the inner product and M07 gives a particular skew direction. This linear algebra will connect cross-transitions to time asymmetry. [Definition of the defect](../science/model.md)

### M10 · Rates and opposite transitions

**Question.** How do transition probabilities yield population transfer rates?

**Target.** Differentiate $`p_{i|j}(t)`$ at zero and identify which entries start at zero. Write a reversed transition difference as a pairing with the skew part of the channel or generator, according to whether a finite delay or a rate is used.

**Connection.** M01, M06, and M09 connect observable probabilities with the generator’s time asymmetry. The off-diagonal entries will be rare events at short delays. [RH §5.3, Theorem 5.2, and bridge](BRIDGE.md#translate-the-notation)

### M11 · Estimation and testing

**Question.** What distinguishes learning a probability from testing two possible models?

**Target.** Relate Bernoulli variance to the accuracy of a frequency estimate. Explain how a small relative entropy bounds the distinguishability of two complete shot records, and why conditional information can be summed across adaptive basis choices.

**Connection.** M10 identifies the raw Bernoulli observables. Upper bounds will estimate rates, while the lower bound will compare the shot distributions of specific generators. [Statistical arguments](../science/sampling.md)

### M12 · The hypothesis to test

**Question.** Which irreversibility is counted as a balance violation?

**Target.** At $`I/d`$, state detailed balance up to a Hamiltonian as the requirement that the skew part of $`L`$ lies in the Hamiltonian subspace. Interpret the defect as the norm of its orthogonal projection away from that subspace. Explain the gap promise between zero and at least $`\delta`$.

**Connection.** M02–M11 connect the physical model, linear algebra, observable data, and statistical experiment. The assembled task is to estimate a generator property while treating coherent rotation as unknown. [Model and hypotheses](../science/model.md)

## Narrative and innovation

### M13 · Hamiltonian invisibility at one time

**Question.** Why does an additive derivation disappear from every same-basis transition entry?

**Target.** Use cyclicity of the trace and the commutation of projectors in the chosen basis to prove $`\mathrm{Tr}[P_iJ_H(P_j)]=0`$. Include the return probability in the argument.

**Connection.** M07 and M10 give the calculation. Its linearity makes it applicable both to rate differences and to a difference between finite-delay channels. [Readout kernel](../science/observations.md)

### M14 · Completeness of the rate test

**Question.** Can a skew generator other than a derivation evade all rate comparisons?

**Target.** Explain how orthogonal rank-one projector pairs extend by spectral decomposition to self-adjoint pairs with zero product. Use the orthogonal-form result to identify the surviving skew kernel with commutator functionals.

**Connection.** M12–M13 give the candidate blind subspace. The converse makes ideal infinitesimal rate data sufficient for the detailed-balance test. [Readout kernel proof](../science/observations.md)

### M15 · Finite selection of basis settings

**Question.** Why does the experiment need only finitely many basis settings at fixed dimension?

**Target.** Select a spanning family of transition functionals from the continuum of bases and reason from finite-dimensional linear inversion. Distinguish basis settings from evolution delays.

**Connection.** M03 and M14 identify the observable quotient. A spanning family turns its abstract separation into an implementable set of probability estimates. [Measurement map](../science/observations.md)

### M16 · Construct the two qutrit channels

**Question.** How can the invisible direction be inserted at a chosen short delay?

**Target.** Start with the depolarizing-plus-dephasing generator and add $`\varepsilon tJ_H`$ to its channel at that delay. Check the same-basis entry equality exactly and identify a separate-basis observation that distinguishes the channels.

**Connection.** M08 and M13 apply the algebraic kernel to a concrete dynamical map. The [worked example](BRIDGE.md#work-one-qutrit-through-the-full-experiment) exposes the access restriction directly. [Channel construction](../science/alias.md)

### M17 · Validate the perturbed dynamics

**Question.** Why is the modified channel part of a physical homogeneous evolution?

**Target.** Take its short-time principal logarithm, divide by $`t`$, and identify the limit $`D+\varepsilon J_H`$. Explain how the strictly positive conditional Choi matrix of the reference dissipator keeps the logarithm in the Lindblad cone for small $`t`$.

**Connection.** M04, M06, and M16 separate an algebraic ambiguity from an admissible pair of Markovian models. [Physicality proof](../science/alias.md)

### M18 · Break the Hamiltonian cycle relation

**Question.** Where does the non-Hamiltonian skew part appear?

**Target.** Recover the coherence-block frequencies from the phases of their finite-time multipliers. Account for the three different attenuation factors in the leading discrepancy $`b_{13}-b_{12}-b_{23}`$.

**Connection.** M07–M08 and M17 supply the frequency constraint, decay rates, and logarithm. The channel correction is invisible, but its generator’s cycle frequency is testable through rate data. [Phase expansion](../science/alias.md)

### M19 · Convert the discrepancy into the promised defect

**Question.** Can a Hamiltonian in a different basis absorb the cycle discrepancy?

**Target.** Explain why nondiagonal Hamiltonians are orthogonal to the relevant coherence-block rotations. Project the three frequencies onto the plane satisfying cycle additivity and relate the residual norm to the detailed-balance defect.

**Connection.** M12 and M18 convert a scalar calculation into a norm separation from the whole Hamiltonian subspace. [Defect calculation](../science/alias.md)

### M20 · Understand the delay-dependent ambiguity

**Question.** How can exactly shared data block a $`\delta`$-separated test?

**Target.** For a given sufficiently short $`t`$, use the order-$`t`$ defect to construct two hypotheses with the same complete data if $`t`$ is large enough compared with $`\delta`$. Explain why taking arbitrarily many shots at that delay cannot tell these hypotheses apart.

**Connection.** M15–M19 establish a physical alias for each such delay. In a minimax design the two generators may depend on the preselected delay. [One-delay lower bound](../science/sampling.md)

### M21 · Bound the bias of finite-delay rate estimates

**Question.** How should one choose a delay when only one is available?

**Target.** Use the bounded generator norm to control the remainder after the first-order term of $`e^{tL}`$. Choose a delay proportional to $`\delta`$ so that dividing by $`t`$ leaves sufficiently small systematic bias.

**Connection.** M06, M14, and M20 localize the useful delay scale. The next step prices the measurement noise at that scale. [One-delay estimator](../science/sampling.md)

### M22 · Exploit rare basis jumps

**Question.** Why does dividing by a small delay cost only one factor of $`1/t`$ in the shot count?

**Target.** Use the $`O(t)`$ off-diagonal probability to derive variance $`O(1/(Nt))`$ for a rate estimated from $`N`$ shots. Combine $`t=\Theta(\delta)`$ with the fixed-dimensional linear inversion to obtain the cubic upper bound.

**Connection.** M10, M11, M15, and M21 combine the order of the signal with the order of its noise. [One-delay upper bound](../science/sampling.md)

### M23 · Bound adaptive tests at short delays

**Question.** Can adaptive basis choices evade the small-delay statistical cost?

**Target.** Compare an interior depolarizer with a small physical skew perturbation outside the Hamiltonian subspace. Use the nonzero null jump probabilities and a bound on the probability changes to bound each shot’s relative entropy by $`O(t\delta^2)`$.

**Connection.** M11 and M20–M22 yield the converse on the informative short-delay range. The relative entropy chain rule controls all basis choices made from past observations. [Statistical lower bound](../science/sampling.md)

### M24 · Close the one-delay alternatives

**Question.** Could a still longer waiting time recover the missing information?

**Target.** Recognize which range can reuse a scaled exact ambiguity and which range suffers exponential loss of distinguishability under the depolarizing comparison. Connect those ranges to the short-delay statistical bound.

**Connection.** M20 and M23 together explain why the optimal cubic exponent covers every deterministic single delay, including choices depending on the promised defect. [All-delay converse](../science/sampling.md)

### M25 · Take powers before reading out

**Question.** What additional constraints arise from a grid of delays?

**Target.** Treat the observations at $`jh`$ as linear measurements of powers of the one-step channel. Describe why even two channels with identical first-step readout might produce different observed powers.

**Connection.** M05 and M16 move the ambiguity question from a single linear projection to a collection of linked measurements. [Finite delay grid](../science/delay_grid.md)

### M26 · Use one polynomial for two competing models

**Question.** How can finitely many powers control the difference of two logarithms?

**Target.** Combine the two one-step matrices into a block matrix. Use the characteristic polynomial to express its resolvent and understand why the matrix logarithm then has a single bounded-coefficient polynomial representation on both blocks.

**Connection.** M03, M17, and M25 supply the dimension, branch, and observable powers. Coefficient bounds are uniform over the allowed generators at fixed dimension. [Polynomial proof](../science/delay_grid.md)

### M27 · Infer a stable defect from noisy data

**Question.** How does a comparison polynomial lead to a test when the true channel is unknown?

**Target.** Recognize that the proof uses the polynomial to bound the difference between compatible models. Explain how to fit a model to the observed grid by minimizing data discrepancy and use this bound to control the fitted defect.

**Connection.** M15, M25, and M26 turn the logarithm identity into stable inference with fixed per-shot variance. The proof counts experiments even if optimizing the fit is computationally costly. [Stable recovery](../science/delay_grid.md)

### M28 · Account for shots and free-evolution time

**Question.** Which resource actually changes when the delay grid is available?

**Target.** Combine the fixed-grid estimator and the uniform relative entropy bound to recover the quadratic shot law. Calculate total waiting time in the two attaining designs and distinguish it from the cost of preparing and reading out each shot.

**Connection.** M22–M24 and M27 support an experimental resource comparison rather than a comparison of derivatives alone. [Sampling and time budgets](../science/sampling.md)

### M29 · Optimize the two-delay design

**Question.** Why can the experiment achieve the optimal exponent with the pair $`t,2t`$ even when it could pick any two times?

**Target.** Derive the cancellation in $`2B_t-B_{2t}`$ and its $`\delta^{-5/2}`$ shot cost. In the converse, identify the scalar condition that makes the channel difference a derivation at a fractional delay. Explain why the hidden defect is proportional to the product of the two times and why a very short companion shot contributes little information.

**Connection.** M13, M19, M21–M23, and M25 link the exact ambiguity to the attaining choice $`t=\Theta(\sqrt\delta)`$. Compare the two-delay exponent with both endpoint designs. [Arbitrary-pair theorem](../science/arbitrary_delays.md) · [Dyadic estimator](../science/two_delays.md)

### M30 · Reconstruct the whole argument

**Question.** Why does changing the allowed delays change the best possible shot count?

**Target.** Connect the blind channel direction, the qutrit logarithm’s balance violation, finite-delay bias, rare jumps, and the shared-polynomial stability estimate. State which claims rely on exact same-basis access, a bounded time-homogeneous generator, and fixed dimension.

**Connection.** M12 and M16–M29 give the complete logic. Explain the shot exponents $`3,5/2,2`$ for one delay, two optimized deterministic delays, and a fixed grid within the same measurement setting. Use the [verification notes](../verification/README.md) to reproduce the finite examples and the [scientific model](../science/model.md) for the theorem’s scope.
