# Learn quantum detailed-balance readout

This project asks what you can learn about irreversible dynamics by preparing one state of an orthonormal basis, waiting, and measuring in that same basis. The experiment can use different bases on different shots. The quantum system evolves freely between preparation and measurement.

Start with a qutrit. In any one basis, you can compare the chance of going from state 1 to state 2 with the reverse chance. An unknown Hamiltonian does not affect this difference at first order in the waiting time. At a finite waiting time, even the complete table of probabilities in every basis can conceal a detailed-balance violation. The project follows that mechanism from an exact qutrit example to an optimal shot-count comparison.

## Read one source alongside the project

The educational anchor is Ángel Rivas and Susana F. Huelga, *Open Quantum Systems. An Introduction*, the authors’ February 9, 2012 version of arXiv:1104.5242. Use §§2.2–2.3 for homogeneous evolution, §§4.2–4.4 for dynamical maps, and §§5.2–5.4 for generators, transition rates, and steady states. [Public author PDF](https://arxiv.org/pdf/1104.5242)

The [bridge](BRIDGE.md) translates the source’s conventions, works through the qutrit experiment, and shows how to connect the rate calculation to the finite-delay ambiguity and its statistical cost. The [30 milestones](MILESTONES.md) give the complete conceptual route in dependency order.

| If you want to understand | Read |
|---|---|
| What one shot observes and what detailed balance means | [Model](../science/model.md) |
| How the qutrit generators can differ under identical data | [Exact ambiguity](../science/alias.md) |
| Why one delay needs cubic shot scaling | [Sampling laws](../science/sampling.md) |
| Why two optimized delays give a $`5/2`$ exponent | [Arbitrary-pair theorem](../science/arbitrary_delays.md) · [Dyadic estimator](../science/two_delays.md) |
| Why a fixed grid restores quadratic scaling | [Finite delay grid](../science/delay_grid.md) |
| How to reproduce the finite checks | [Verification](../verification/README.md) |
