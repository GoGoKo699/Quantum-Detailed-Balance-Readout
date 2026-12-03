# A finite delay grid restores quadratic sampling

The single delay discards a derivation direction in the channel. A grid of powers restricts which changes are compatible with a common time-homogeneous generator. The first $`2D-1`$ powers suffice to bound the generator's visible part even for nonnormal generators or repeated eigenvalues.

## Stability lemma

Choose a fixed step $`h\gt0`$ with $`e^{h\Lambda}-1\leq1/4`$. It can be reduced to fit any fixed positive time window. For two allowed generators $`L,L'`$, set $`T=e^{hL}`$ and $`T'=e^{hL'}`$ on $`V`$. Let $`\mathcal M`$ denote the vector of [fixed matched-basis difference functionals](observations.md#a-finite-set-of-measurement-settings). There is a constant $`C_{d,\Lambda,h}`$, independent of the pair, such that

```math
\|\mathcal P(L-L')\|_{\mathrm F}
\leq C_{d,\Lambda,h}
\max_{1\leq j\leq 2D-1}
\|\mathcal M(T^j-T'^{\,j})\|.
```

The entries on the right are accessible probability differences at delays $`jh`$.

## A common polynomial for two logarithms

On the direct sum of two $`D`$-dimensional spaces, use

```math
B=(T-I)\oplus(T'-I),\qquad \|B\|\leq1/4.
```

Write $`p_B(z)=\det(zI-B)`$ and take $`|z|=1/2`$. By Cayley–Hamilton, the resolvent is the evaluation at $`B`$ of the polynomial in $`x`$

```math
\frac{p_B(z)-p_B(x)}{(z-x)p_B(z)}.
```

The numerator after division has degree at most $`2D-1`$. All roots of $`p_B`$ lie in $`|z|\leq1/4`$. Its coefficients are uniformly bounded in fixed dimension, and $`|p_B(z)|\geq(1/4)^{2D}`$ on the contour. Integrating the resolvent against $`\log(1+z)`$ gives $`\log(I+B)`$ as a polynomial in $`B`$ with uniformly bounded coefficients.

Expand the powers of $`T-I`$ and $`T'-I`$ in their respective blocks. One common list of bounded coefficients expresses $`hL`$ and $`hL'`$ in powers of $`T`$ and $`T'`$. The principal logarithm returns $`hL`$ because the bound puts its spectrum in the principal strip. The constant cancels upon subtraction. Applying $`\mathcal M`$ and using its bounded inverse on the visible quotient proves the lemma. The coefficients depend on the pair of candidate generators. The experiment uses the predetermined delays.

## From stability to a test

Estimate the finitely many entries of $`\mathcal M(e^{jhL})`$ at each grid time to error proportional to $`\delta`$. Independent counts give the required accuracy and constant joint confidence with $`O(\delta^{-2})`$ total shots because the settings and times are fixed. Fit a norm-bounded unital Lindblad generator minimizing the maximum discrepancy with these observations. The class is compact, and the true generator is feasible. The fit and the true generator therefore have close observations. The lemma bounds the error in their defects. Compare the fitted defect to $`\delta/2`$.

The [sampling converse](sampling.md) gives the matching lower bound even when delays adapt between shots. The proof certifies a finite, preselected menu and costs it in shots. The [arbitrary-pair converse](arbitrary_delays.md) excludes quadratic shot scaling with two deterministic delays. The minimum menu size giving quadratic scaling, the conditioning at large dimension, and the complexity of fitting remain open.
