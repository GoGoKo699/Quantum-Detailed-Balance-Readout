# Balanced evolution from matched-basis measurements

A device can prepare a selected level, let it evolve, and measure the population in the preparation basis. The basis can change between shots. A Hamiltonian can produce asymmetric finite-time transitions even though its derivative contribution between orthogonal states is zero. We ask how many shots distinguish dissipation that breaks detailed balance from finite-time effects of coherent motion.

## Generator and hypotheses

Fix $`d\geq3`$. The unknown Schrödinger-picture generator $`L`$ is time homogeneous, unital, and Lindblad. Its induced Hilbert–Schmidt norm on the traceless Hermitian space $`V`$ is at most a known $`\Lambda\gt0`$. Treat $`V`$ as a real inner-product space of dimension $`D=d^2-1`$. The identity sector is fixed. Adjoint refers to the Hilbert–Schmidt inner product.

Write $`\mathfrak h`$ for the space of Hamiltonian generators $`-i[H,\cdot]`$ on $`V`$, with $`H`$ traceless Hermitian. Write $`\mathcal P X`$ for the orthogonal projection of $`(X-X^\dagger)/2`$ onto the complement of $`\mathfrak h`$ within skew-adjoint endomorphisms. The defect $`\Gamma(L)=\|\mathcal P L\|_{\mathrm F}`$ uses the Frobenius norm of a real superoperator.

The null $`\Gamma(L)=0`$ is standard quantum detailed balance at $`I/d`$ up to a Hamiltonian. The adjoint $`L^\dagger`$ also generates unital trace-preserving completely positive evolution, so $`(L+L^\dagger)/2`$ is a physical self-adjoint Lindblad generator. The alternative is $`\Gamma(L)\geq\delta`$. See the conventions in [Related work](../references/RELATED_WORK.md).

## Accessible experiment

On each independent shot choose a complete orthonormal basis with projectors $`P_1,\ldots,P_d`$, prepare one $`P_i`$, and observe the label $`j`$ in that same basis after delay $`t`$.

```math
p_{j|i}(t)=\mathrm{Tr}\!\left[P_j e^{tL}(P_i)\right].
```

Readout includes stays and all transitions. Experiments use ideal state preparation, basis changes, timing, and readout. No ancillas or interventions are used during a shot. Basis and input choices may adapt to previous data.

A **one-delay** design fixes one deterministic delay before sampling. A **dyadic two-delay** design fixes the pair $`t,2t`$ before sampling. The scale may depend on the target defect, dimension and norm bound. The theorem uses a hard shot budget and worst-case error at most $`1/3`$. Classical computation and basis changes are unconstrained. Free-evolution time is the sum of all shot delays.

## Main results

| Available delays | Optimal shots at fixed dimension | Mechanism |
| --- | --- | --- |
| One preselected delay | $`\Theta(\delta^{-3})`$ | An exact ambiguity hides a defect proportional to the delay |
| The prescribed pair $`t,2t`$ | $`\Theta(\delta^{-5/2})`$ | A different exact ambiguity hides a defect quadratic in the delay |
| A fixed grid of at most $`2D-1`$ delays | $`\Theta(\delta^{-2})`$ | A common logarithm polynomial gives stable projected reconstruction |

The [measurement quotient](observations.md) identifies what basis transitions see. The [single-delay construction](alias.md) and [dyadic construction](two_delays.md) give exact indistinguishability between physical primitive generators. The [sampling proof](sampling.md) turns these into lower bounds. The [fixed-grid reconstruction](delay_grid.md) reaches the quadratic lower bound, which also allows adaptive choice of delays.

The laws hold as $`\delta`$ decreases at fixed dimension and norm bound. The dyadic theorem concerns the specified ratio. The grid uses 15 delays for a qutrit and estimates the defect by a minimum-distance fit. Its constants, fitting cost, and the minimum size of an unrestricted time menu are further questions.
