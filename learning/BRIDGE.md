# From Markovian generators to detailed-balance readout

The source is Ángel Rivas and Susana F. Huelga, *Open Quantum Systems. An Introduction*, arXiv:1104.5242v2, February 9, 2012. Section numbers below follow the publicly available author PDF. [Read the source](https://arxiv.org/pdf/1104.5242)

## Translate the notation

| Read in Rivas and Huelga | Use it here |
|---|---|
| §§2.2–2.3 describe operator exponentials, generators, and the semigroup law. | Write $`T_t=\exp(tL)`$ for the channel after a delay $`t`$. The same $`L`$ acts on every shot and $`T_{jh}=T_h^j`$. |
| §§4.2–4.4 describe completely positive trace-preserving dynamical maps and linear inverses. | Each $`T_t`$ is a channel. Its short-time principal logarithm recovers $`tL`$ when the whole channel is supplied. The experiment only supplies selected entries of the channel. |
| §5.2, especially Theorem 5.1, gives the Hamiltonian plus dissipative generator representation. | A Hamiltonian $`H`$ gives the derivation $`J_H(X)=-i[H,X]`$. The qutrit example uses a strictly positive dissipative background so a small generator perturbation remains physical. |
| §5.3 defines the transition-rate matrix for a resolution of the identity as $`A_{ij}=\mathrm{Tr}[P_i L(P_j)]`$. | For rank-one basis projectors, $`A_{ij}`$ is the derivative at zero of the measured probability $`p_{i\mid j}(t)=\mathrm{Tr}[P_iT_t(P_j)]`$. |
| §5.4 studies fixed states of homogeneous Markovian dynamics. | Unitality makes $`I/d`$ stationary. The adjoint at this state is the Hilbert–Schmidt adjoint, and detailed balance up to a Hamiltonian means the skew part of $`L`$ is a derivation. |

The generator conditions in the source establish which $`L`$ produce physical evolutions. The project uses them to study what measurements of those evolutions can establish. Transition-rate positivity and the symmetry of opposite transition rates are different properties. [Read the project model](../science/model.md)

## Work one qutrit through the full experiment

Take $`H=\mathrm{diag}(-1,0,1)`$. Set both the depolarizing and dephasing rate parameters to one. The balanced generator is

```math
D(X)=\mathrm{Tr}(X)I/3-X-\tfrac12[H,[H,X]].
```

Choose $`t=0.1`$ in these units. In the eigenbasis of $`H`$, preparing $`P_1=|1\rangle\langle1|`$ and measuring after the wait gives

```math
p_{1|1}(t)=\tfrac{1+2e^{-t}}3,\qquad
p_{2|1}(t)=p_{3|1}(t)=\tfrac{1-e^{-t}}3.
```

The double commutator vanishes on populations in this basis. The depolarizing term drives the initial pure population toward $`I/3`$, which gives the three probabilities above.

Now fix this same delay and use the channel

```math
\widehat T_t=e^{tD}+\tfrac{t}{4}J_H,\qquad J_H=-i[H,\,\cdot\,].
```

For any basis and any projectors $`P_i,P_j`$ in it, $`P_iP_j=P_jP_i`$. Cyclicity of the trace gives $`\mathrm{Tr}[P_iJ_H(P_j)]=0`$. Thus the prior probabilities stay exactly the same after this channel change, including the probability of returning to the prepared state. The same calculation covers bases containing coherent superpositions of the eigenstates of $`H`$.

The short-time logarithm $`\widehat L=t^{-1}\log\widehat T_t`$ makes a different prediction about the generator. Its angular frequencies on the coherence pairs $`12,23,13`$ are $`b_{12},b_{23},b_{13}`$, where

```math
b_{ij}=t^{-1}\arctan\!\left(\tfrac{t}{4}\omega_{ij}e^{t(1+\omega_{ij}^2/2)}\right),
\qquad \omega_{ij}=H_{jj}-H_{ii}.
```

A diagonal Hamiltonian would give $`b_{13}=b_{12}+b_{23}`$. Here $`\omega_{12}=\omega_{23}=1`$, $`\omega_{13}=2`$, and $`b_{13}-b_{12}-b_{23}\simeq0.09315`$. The additive correction to the channel has become a nonadditive frequency in the logarithm because the three coherences decay at different rates. The [exact argument](../science/alias.md) proves the defect for all sufficiently short positive delays and shows that a nondiagonal Hamiltonian cannot remove it. The [numerical checks](../verification/README.md) cover this chosen example and its complete-positivity condition.

The observation restriction is visible directly. Prepare $`(|1\rangle+|2\rangle)/\sqrt2`$ and measure the projector onto $`(|1\rangle+i|2\rangle)/\sqrt2`$. These two vectors are neither identical nor orthogonal. Their probability changes by an absolute amount $`t/8`$ in the example. Thus the two channels are distinct at this delay. The fixed-delay experiment excludes this choice of measurement after that preparation.

## Follow the mechanism to the sampling law

The generator’s same-basis rate differences discard every Hamiltonian derivation and retain all other skew directions. The corresponding finite-delay readout describes a linear quotient of $`T_t`$. A function of the whole channel, such as its logarithm, can depend on the discarded directions even when you only want that function’s own quotient. This accounts for the exact ambiguity in the qutrit example. [Which directions the experiment sees](../science/observations.md)

To resolve a defect of size $`\delta`$ from a single preselected delay, tune the delay to order $`\delta`$ so that the generator estimate from first-order rates has bias of order $`\delta`$. Basis jumps occur with probability of order at most $`t`$ on this scale. Dividing the difference of sample frequencies by $`t`$ gives estimation variance of order at most $`1/(Nt)`$ with $`N`$ repetitions. The resulting shot cost is order $`\delta^{-3}`$. The converse combines the exact ambiguity at larger short delays with a statistical lower bound at small delays. [Sharp sampling laws](../science/sampling.md)

The pair of delays $`t,2t`$ lets you cancel the leading bias. If $`B_s`$ is the projected skew part of the channel divided by delay $`s`$, then $`2B_t-B_{2t}`$ has bias of order at most $`t^2`$. Choosing $`t`$ of order $`\sqrt\delta`$ gives shot cost of order $`\delta^{-5/2}`$. For arbitrary small delays $`u,T`$, a second family shows that the data can conceal a defect proportional to $`uT`$. If one delay is very short, even an exactly hidden long delay need only be accompanied by a small probability discrepancy at the short one. These comparisons make the dyadic exponent optimal over the entire deterministic two-delay design. [Arbitrary-pair theorem](../science/arbitrary_delays.md) · [Dyadic estimator](../science/two_delays.md)

With several fixed delays $`h,2h,\ldots`$, a pairwise polynomial identity for matrix logarithms shows that uniformly close observed probabilities imply uniformly close balance defects. Because the grid stays fixed as $`\delta`$ shrinks, bounded-variance frequency estimates suffice at order $`\delta^{-2}`$ shots. The [delay-grid proof](../science/delay_grid.md) explains why the same polynomial can compare two compatible channels even though either channel’s full matrix is unavailable.

All three designs have quadratic total free-evolution time at fixed dimension. The difference in shot count matters when preparation and readout carry a cost per repetition. The [milestone map](MILESTONES.md) traces these conclusions from the underlying channels to their statistical cost.
