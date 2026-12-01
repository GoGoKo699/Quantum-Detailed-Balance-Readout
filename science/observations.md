# The information in a same-basis transition

For orthogonal rank-one projectors $`P,Q`$, the directed rate difference is

```math
\left.\frac{d}{dt}\bigl(p_{Q|P}(t)-p_{P|Q}(t)\bigr)\right|_{t=0}
=2\,\mathrm{Tr}\!\left[Q\,\mathcal P L(P)\right].
```

The symmetric generator contributes equally to both rates. A Hamiltonian generator $`J_H=-i[H,\cdot]`$ contributes zero to either because $`PQ=QP=0`$. It also contributes zero to a stay probability, for which $`P=Q`$. The kernel of the complete same-basis measurement consists of Hamiltonian derivations.

## Why the kernel contains only derivations

For a Hermiticity-preserving complex-linear map $`X`$, consider the complex-bilinear form $`B(A,C)=\mathrm{Tr}[CX(A)]`$. If all orthogonal rank-one evaluations vanish, spectral decomposition gives the same vanishing for self-adjoint pairs $`A,C`$ with $`AC=0`$. Goldstein's [orthogonal-form theorem](https://doi.org/10.4064/sm-80-1-1-15) represents $`B`$ as a linear functional of the Jordan product plus a linear functional of the commutator. Stays force the Jordan functional to vanish on rank-one projectors, which span the matrix algebra. The remaining commutator functional gives an inner derivation. Hermiticity preservation makes its implementer anti-Hermitian up to a scalar.

For directed differences alone, apply the argument to the skew part. That form is already alternating, so stays vanish automatically and the Jordan functional is absent. The measurement is injective on the complement of $`\mathfrak h`$ within the skew-adjoint endomorphisms of $`V`$. This quotient has dimension $`D(D-1)/2-D`$, which is 20 for a qutrit and zero for a qubit.

## A finite set of measurement settings

All ordered orthogonal pairs supply functionals that span the dual of the quotient. Select a finite spanning collection and fix a bounded left inverse. Complete each pair to an orthonormal basis to implement the experiment. The [sampling proof](sampling.md) uses this collection and its fixed condition number. A [finite rank check](../verification/README.md) gives examples in dimensions two through four.

The kernel also applies to differences of channels at one delay. Every measured probability at that delay stays unchanged if the channel changes by a derivation, provided both maps remain physical. Taking a logarithm need not preserve an additive derivation. The [qutrit construction](alias.md) turns that fact into exact ambiguity.
