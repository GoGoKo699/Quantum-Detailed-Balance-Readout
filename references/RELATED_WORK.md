# Related work and proof dependencies

## Defining detailed balance

[Alicki](https://doi.org/10.1016/0034-4877(76)90046-X) studies detailed balance for quantum dynamical semigroups and derives Onsager relations. [Fagnola and Umanità](https://arxiv.org/abs/0908.0967) define standard quantum detailed balance by allowing a derivation between the generator and its KMS dual. Their Definition 4 gives the convention used here. At the maximally mixed state the KMS dual becomes the Hilbert–Schmidt adjoint.

[Duvenhage, Oerder, and van den Heuvel](https://doi.org/10.22331/q-2025-05-15-1743) use pure states of two copies, including entangled states, to represent elementary transitions. Their characterization concerns balance with a reversing operation. In this experiment each trial uses one system and the input and measurement basis are tied. The invisible derivation at a snapshot and its effect on the generator therefore need a separate analysis.

[Vu, Vo, and Saito](https://doi.org/10.1103/PhysRevResearch.6.013273) relate time asymmetry of stationary cross-correlations to dissipation and coherence. Those inequalities quantify observable time asymmetry. The present construction makes all accessible transition probabilities agree exactly at the designated delays.

## Mathematical tools

[Goldstein's orthogonal-form theorem](https://doi.org/10.4064/sm-80-1-1-15) gives the commutator representation behind the [observation kernel](../science/observations.md). The conditional positivity criterion for the primitive examples appears in the finite-dimensional generator treatment of [Rivas and Huelga](https://arxiv.org/abs/1104.5242), the educational anchor. The [grid proof](../science/delay_grid.md) applies Cayley–Hamilton and the contour formula for the logarithm to two channels at once. This makes the coefficients common and uniformly bounded.

## Learning from snapshots

[Cubitt, Eisert, and Wolf](https://arxiv.org/abs/1005.0005) study the complexity of extracting Markovian dynamics from tomographically specified snapshots and the quantum embedding problem. Here the channels are distinct and each has a bounded primitive generator on the principal branch. The same-basis observations coincide.

[Arad et al.](https://arxiv.org/abs/2606.20535) learn local Lindbladians from finite-time Pauli-transfer data with product preparations and Pauli readouts. Preparation and measurement axes can be chosen independently. Their scale analysis includes the number of qubits and a local strength bound. The present fixed-dimension result quantifies how the matched-basis restriction changes the optimal shot count as the delay design changes.

The contribution is an exact physical obstruction at one and at any two sufficiently small delays, a sharp minimax shot penalty for one or two deterministic delays, and a fixed grid that reaches the quadratic shot law with the same measurement access. The optimized two-delay comparison also covers a ratio that degenerates with the target defect and a menu containing one very long delay.
