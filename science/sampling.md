# Minimax sampling costs

Fix the dimension $`d\geq 3`$, the generator norm bound $`\Lambda>0`$, and the target error probability $`1/3`$. The null consists of the unital generators with zero detailed-balance defect. The alternative consists of the generators with defect at least $`\delta`$. We measure the defect on the real traceless Hermitian space $`V`$, using

```math
\mathrm{skew} L=\frac{L-L^\dagger}{2},
\qquad
\Gamma(L)=\|\mathcal P L\|_{\mathrm F},
\qquad
\mathfrak h=\{-i[H,\cdot]\vert_V:H=H^\dagger\}.
```

Here $`\mathcal P`$ takes the skew part and projects orthogonally onto the complement of the Hamiltonian derivations within the skew operators on $`V`$. All statements concern $`\delta\downarrow 0`$ with $`d,\Lambda`$ fixed. Constants may depend on them. The norm bound can be taken in the induced Hilbert–Schmidt operator norm, since equivalent norms in this dimension change only the constants.

| Allowed delays | Optimum number of shots |
| --- | ---: |
| One delay chosen deterministically before data collection, which may depend on $`\delta`$ | $`\Theta(\delta^{-3})`$ |
| Two dyadic delays $`t,2t`$, with $`t`$ chosen deterministically | $`\Theta(\delta^{-5/2})`$ |
| Optimized fixed finite menu of delays | $`\Theta(\delta^{-2})`$ |
| Arbitrary delays chosen predictably from previous records and private randomness | $`\Theta(\delta^{-2})`$ |

The lower bounds allow adaptive choices of complex orthonormal bases and prepared basis labels. The first row concerns one **deterministically selected** delay. Drawing a single global delay from a continuous distribution before an unknown instance is observed leads to a different minimax problem.

## One delay attains the cubic shot law

For two distinct members $`P,Q`$ of a common rank-one projective basis, put

```math
p_L(t;P,Q)=\mathrm{Tr}\!\left[Q e^{tL}(P)\right],
\qquad
a_L(t;P,Q)=\tfrac12\big[p_L(t;P,Q)-p_L(t;Q,P)\big].
```

Reversing the preparation and outcome labels in the same basis gives the antisymmetric matrix element of $`e^{tL}`$. The linear functional on the channel matrix defined by this difference vanishes on Hamiltonian derivations. The [observation kernel](observations.md) yields a finite spanning family of pairs and a fixed linear map from its antisymmetric entries to $`\mathcal P(e^{tL}|_V)`$. This follows by selecting a basis of the dual quotient from the family of pair functionals. The identity component of each projector cancels in the difference because the channel is unital and trace preserving.

Uniformly over admissible generators, for $`0\lt t\leq t_0`$,

```math
\left\|
t^{-1}\mathcal P(e^{tL}|_V)
-\mathcal P L
\right\|_F
\leq C t.
```

Indeed, the identity has zero skew part, and the operator-norm exponential remainder is $`O(t^2\Lambda^2)`$, hence also $`O(t^2)`$ in Frobenius norm at fixed dimension.

Every off-diagonal probability $`p_L(t;P,Q)`$ in the spanning family is $`O(t)`$. Use orthogonality to subtract $`\mathrm{Tr}(QP)=0`$, and bound $`e^{tL}-I`$ in induced norm. The indicator of observing $`Q`$ on shots starting in $`P`$ therefore has variance $`O(t)`$. The same bound applies to the reversed experiment. With $`m`$ independent shots per direction, the variance of the difference divided by $`t`$ is $`O(1/(mt))`$.

Choose $`t=c\delta`$ so that $`Ct\leq\delta/4`$. By Chebyshev's inequality and a union bound over the fixed finite number of directions, $`m=O(1/(t\delta^2))`$ suffices to estimate the projected skew part divided by $`t`$ within Frobenius error $`\delta/4`$ with probability at least $`2/3`$. The bias and sampling tolerances can both be chosen strictly below $`\delta/4`$, and then thresholding the estimated norm at $`\delta/2`$ distinguishes the hypotheses. This gives $`O(\delta^{-3})`$ shots. The small variance is essential here because a generic bounded-variance estimate for the same divided differences would give a weaker bound.

## One hard pair for all delays

Let $`\mathcal{D}_\gamma(X)=\gamma(\mathrm{Tr}(X)I/d-X)`$, with a fixed $`\gamma>0`$ chosen strictly within the norm bound. There exists a real skew operator $`A`$ on $`V`$ with Frobenius norm one perpendicular to $`\mathfrak h`$. The skew space has dimension $`D(D-1)/2>D`$, where $`D=d^2-1=\dim\mathfrak h`$. Extend $`A`$ by zero on the identity and complex-linearly to matrices. This extension preserves Hermiticity and is trace-annihilating.

Define one parameter-dependent pair by

```math
L_0=\mathcal{D}_\gamma,qquad L_1=\mathcal{D}_\gamma+\delta A.
```

The conditional Choi matrix of $`\mathcal{D}_\gamma`$ is $`(\gamma/d)I`$ on the subspace perpendicular to the normalized maximally entangled vector, using the unnormalized Choi matrix. The perturbation is bounded there, so $`L_1`$ remains a unital Lindblad generator for every sufficiently small $`\delta>0`$. The norm bound remains satisfied. On $`V`$, its real parts of eigenvalues are all $`-\gamma`$, so the maximally mixed state is unique and the pair is primitive. Their defects are $`0`$ and $`\delta`$.

On $`V`$, the difference of channels at delay $`t`$ is

```math
e^{tL_1}-e^{tL_0}=e^{-\gamma t}(e^{t\delta A}-I).
```

Since $`e^{t\delta A}`$ is orthogonal, its difference from the identity is bounded by $`\min\{2,t\delta\}`$ in operator norm. The second bound follows by integrating $`\delta A e^{s\delta A}`$ from $`0`$ to $`t`$, using $`\|A\|_{2\to 2}\leq 1`$. Thus for **every** allowed shot action and every outcome $`j`$,

```math
|p_j-q_j|\leq e^{-\gamma t}\min\{2,t\delta\}.
```

This follows by pairing the channel difference against the traceless parts of the prepared and measured projectors, each of Hilbert–Schmidt norm at most one. Here $`p_j`$ and $`q_j`$ denote the alternative and null outcome probabilities for the same action. Under the null, the stay outcome has probability $`e^{-\gamma t}+(1-e^{-\gamma t})/d`$, and every jump outcome has probability $`(1-e^{-\gamma t})/d`$. For $`t>0`$, the relative entropy, using natural logarithms, obeys

```math
D(p\Vert q)\leq\sum_j\frac{(p_j-q_j)^2}{q_j}
\leq d^2\frac{e^{-2\gamma t}\min\{4,t^2\delta^2\}}{1-e^{-\gamma t}}.
```

The first inequality is $`\log x\leq x-1`$ with the probabilities summed over outcomes. At $`t=0`$ the two laws coincide. For $`0\lt t\leq 1`$, the denominator is bounded below by $`(1-e^{-\gamma})t`$, so the bound is $`C t\delta^2`$. On $`t\geq 1`$, it is at most a constant times $`t^2\delta^2e^{-2\gamma t}`$. In particular,

```math
D(p\Vert q)\leq C\delta^2\min\{t,1\}\qquad(t\geq 0).
```

For an adaptive test with at most $`N`$ charged shots, include its private random seed in the transcript and condition each shot on the preceding history. The action rule is the same under either generator at a given history. The chain rule therefore bounds total transcript relative entropy by $`CN\delta^2`$, padding any stopped transcript by a fixed symbol. A test with both errors at most $`1/3`$ has total variation distance at least $`1/3`$ between its transcript laws. By Pinsker's inequality it needs transcript relative entropy at least $`2/9`$. Consequently $`N=\Omega(\delta^{-2})`$, even when the delay varies arbitrarily from shot to shot.

The same calculation bounds transcript relative entropy by $`C\delta^2\mathbb{E}_1[\sum_i t_i]`$, with expectation under $`L_1`$. Thus any such test also needs worst-case expected total free-evolution time $`\Omega(\delta^{-2})`$. The small-delay design uses $`O(\delta^{-3})`$ shots of duration $`O(\delta)`$. The grid design uses $`O(\delta^{-2})`$ shots of bounded duration. Both therefore attain this evolution-time order. This accounts for the different shot exponents when each shot carries a fixed preparation/readout cost.

## Every deterministic single delay needs cubic shot complexity

The [exact alias](alias.md) supplies fixed constants $`a,t_0\gt0`$ and, for each $`0\lt t\leq t_0`$, a null and an alternative with identical complete data at that delay and alternative defect at least $`at`$. Both satisfy the norm bound. At an arbitrary $`t\geq t_0`$, take the pair for $`t_0`$ and multiply both generators by $`t_0/t`$. This preserves physical admissibility and the norm bound. Their observed channels at the new delay equal the original observed channels at $`t_0`$, and their alternative defect is at least $`a t_0^2/t`$.

For sufficiently small $`\delta`$, these two aliases together cover

```math
\frac{\delta}{a}\leq t\leq\frac{a t_0^2}{\delta}.
```

At any delay in this interval, the two transcript laws coincide, regardless of the shot count or adaptive selection of bases and labels. Outside the interval use the fixed depolarizer pair above. At small delays $`0\leq t\lt\delta/a`$ its per-shot divergence is $`O(t\delta^2)=O(\delta^3)`$. At long delays $`t\gt a t_0^2/\delta`$, the same divergence estimate with the numerator bounded by $`4e^{-2\gamma t}`$ is $`O(e^{-2\gamma a t_0^2/\delta})=o(\delta^3)`$. With either comparison, an informative deterministic single delay needs $`\Omega(\delta^{-3})`$ shots by the same transcript argument. Taken together, the comparisons cover every choice of the deterministic delay as a function of $`d,\Lambda,\delta`$.

## Two dyadic delays give an intermediate exponent

The [dyadic alias and sampling theorem](two_delays.md) treats the constrained menu $`t,2t`$. Richardson cancellation reduces the quotient-estimation bias to $`O(t^2)`$ while preserving the $`O(1/(mt))`$ variance for $`m`$ shots per measured direction. Taking $`t`$ of order $`\sqrt{\delta}`$ gives the $`O(\delta^{-5/2})`$ upper bound. The exact two-delay alias has defect of order $`t^2`$. It combines with the depolarizer comparison here to give a matching lower bound, including long dyadic delays. The optimum over general pairs of distinct delays remains open.

## A fixed delay grid attains the quadratic shot law

The [finite-delay stability theorem](delay_grid.md) gives a grid of at most $`2(d^2-1)-1`$ positive delays depending only on $`d,\Lambda`$, and a constant $`K`$ such that differences between admissible balance defects are bounded by $`K`$ times the difference of their grid observations on a fixed finite spanning family. Estimate the required probabilities at every grid point to uniform additive accuracy $`c\delta`$. There are finitely many of them and each sample is bounded, so $`O(\delta^{-2})`$ independent shots suffice.

Fit an admissible generator of minimum distance to the estimated observation vector. A minimizer exists by continuity and compactness of the norm-bounded unital Lindblad cone intersected with the chosen closed ball. On the event of sampling accuracy, its grid data differ from the true data by at most twice the sampling tolerance. The stability estimate then places the fitted defect within $`2Kc\delta`$ of the true defect. Choose $`c`$ to make this strictly below $`\delta/2`$, and threshold at $`\delta/2`$. The claim charges shots and supplies no dimension-uniform constant or bound on the cost of classical fitting.
