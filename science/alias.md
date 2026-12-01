# Exact single-delay ambiguity

Two channels that differ by a derivation yield identical matched-basis data. The construction below makes both channels Markovian and arranges that only one generator satisfies detailed balance, even where the full channel would determine its unique bounded principal logarithm.

## A primitive qutrit pair

Set $`H=\mathrm{diag}(-1,0,1)`$, $`J=-i[H,\cdot]`$, and choose positive $`\gamma,\alpha,\eta`$. Define

```math
S(X)=\gamma\left(\frac{\mathrm{Tr}(X)}{3}I-X\right)
-\frac{\alpha}{2}[H,[H,X]].
```

The self-adjoint generator $`S`$ gives isotropic depolarization and dephasing by the Hermitian operator $`H`$. For small $`t\gt0`$ use the principal logarithm to set

```math
T_t=e^{tS}+\eta tJ,\qquad L_t=\frac{1}{t}\log T_t.
```

On the observed probabilities the extra term vanishes. For every basis and every $`i,j`$,

```math
\mathrm{Tr}[P_j T_t(P_i)]
=\mathrm{Tr}[P_j e^{tS}(P_i)].
```

The identity includes stays and holds for arbitrarily many shots.

## Physicality

The logarithm preserves the real Hermitian subspace, annihilates identity, and is trace annihilating. It tends to $`S+\eta J`$ as $`t`$ decreases. Compress the unnormalized Choi matrix $`C(X)=\sum_{i,j}|i\rangle\langle j|\otimes X(|i\rangle\langle j|)`$ to the complement of $`|\Omega\rangle=\sum_i|i,i\rangle`$. Depolarization contributes $`\gamma I/3`$, dephasing contributes a positive semidefinite operator, and the Hamiltonian contributes zero. Strict positivity persists by continuity. Conditional complete positivity makes $`L_t`$ a Lindblad generator. The traceless sector retains uniformly negative eigenvalue real parts for small $`t`$, so both semigroups are primitive.

## The logarithm breaks additivity of the frequencies

Let $`\omega_{ij}=h_j-h_i`$ and $`g_{ij}=\gamma+\alpha\omega_{ij}^2/2`$. On $`|i\rangle\langle j|`$, the channel $`T_t`$ multiplies by $`e^{-tg_{ij}}+i\eta t\omega_{ij}`$. The skew frequency of $`L_t`$ is

```math
b_{ij}=\frac1t\arctan\!\left(\eta t\omega_{ij}e^{t g_{ij}}\right).
```

The adjacent gaps are one and the outer gap is two. A diagonal Hamiltonian gives additive frequencies, and offdiagonal Hamiltonians are orthogonal to the coherence-block rotations. Expanding at zero gives

```math
b_{13}-b_{12}-b_{23}=3\alpha\eta t+O(t^2).
```

Each real coherence block contains two entries of magnitude $`|b_{ij}|`$. The additive frequency plane has unit normal $`(-1,-1,1)/\sqrt3`$ in the order $`(12,23,13)`$. The defect is $`\sqrt{2/3}\,|b_{13}-b_{12}-b_{23}|`$. The two generators lie on opposite sides of the test at any sufficiently small threshold proportional to $`t`$.

In dimension $`d\geq3`$ use isotropic depolarization in dimension $`d`$ and append zeros to the spectrum of $`H`$. The limiting Choi gap is at least $`\gamma/d`$ and the three selected frequencies bound the defect from below. Rates can be chosen inside any positive prescribed norm bound. The [shot lower bound](sampling.md) uses these aliases and rescales a fixed pair to cover longer delays.
