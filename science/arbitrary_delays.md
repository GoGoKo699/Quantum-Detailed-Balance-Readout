# Optimizing two deterministic delays

Fix the [unital matched-basis experiment](model.md), the dimension $`d\geq3`$ and the generator norm bound. The optimal worst-case number of shots using two deterministic delays is $`\Theta(\delta^{-5/2})`$. The delays can depend on $`\delta`$ with arbitrary relative spacing. Within the chosen pair, the delay, basis and prepared level may depend on earlier outcomes. A dyadic pair attains the bound and uses $`O(\delta^{-2})`$ total free-evolution time, matching the [waiting-time lower bound](sampling.md#one-hard-pair-for-all-delays).

The converse uses an exact ambiguity at both delays when both carry enough short-time signal. At widely separated delays, it suffices to hide the informative delay exactly and bound the information at the other.

## A physical pair with identical observations

Use a base delay $`t`$ and a ratio $`0\lt r\lt1`$, so that the available delays are $`rt,t`$. In the [dyadic block conventions](two_delays.md#an-exact-physical-alias), choose signed $`k`$, constants $`s=-\gamma\lt0`$ and $`0\lt\Delta\lt k`$, and set $`\omega=\sqrt{k^2-\Delta^2}`$. Construct channels $`T_+,T_-`$ at the base delay by taking the following real or complex blocks on the traceless space:

- On the active $`(X_{13},Y_{13})`$ coordinates, use the real matrix below with $`k`$ or $`-k`$.
- On each pair of spectator coherences from level 3, use complex multiplication by $`1+t(b\pm ik)`$.
- On each pair of spectator coherences from level 1, use complex multiplication by $`1+t(s+ia)`$.
- On the remaining traceless coordinates, use $`(1+t s)I`$.

```math
N_{\pm}=
I+t\begin{pmatrix}s+\Delta&\pm k\\\mp k&s-\Delta\end{pmatrix}.
```

The maps fix identity and their difference is $`2tkJ_{E_{33}}`$ at the base delay. The two active matrices have eigenvalues $`1+t(s\pm i\omega)`$. By the two-eigenvalue formula for a matrix function, the coefficient of the active skew block in $`N_+^{\,r}`$ is $`k/\omega`$ times the imaginary part of the scalar power with $`+i\omega`$. The spectator-3 difference at the shorter delay is also imaginary. Equality of these two coefficients makes $`T_+^{\,r}-T_-^{\,r}`$ a multiple of the same derivation. This gives the scalar condition
```math
\operatorname{Im}\left[(1+t(b+ik))^r\right]/k
=
\operatorname{Im}\left[(1+t(s+i\omega))^r\right]/\omega.
```

All powers and logarithms here use the principal branch near identity. The difference of the two sides has an analytic factor $`r(r-1)t^2`$. The first two powers of $`t`$ cancel for all $`r`$, and the difference vanishes at $`r=0`$ and $`r=1`$ for all small $`t`$. Dividing by that factor gives
```math
b-s+\frac{r-2}{6}\left[3(b^2-s^2)-\Delta^2\right]t+O(t^2).
```

At $`t=0`$ this expression has its root at $`b=s`$ with derivative one. The implicit function theorem gives a unique nearby solution with a common small-time radius on the compact interval $`0\leq r\leq1`$. Its first correction is $`b=s+(r-2)\Delta^2t/6+O(t^2)`$.

## A defect uniform in the ratio

The difference between the level-3 and active logarithm frequencies at positive $`k`$ is
```math
D(r,t)=
\operatorname{Im}\log(1+t(b+ik))
-\frac{k}{\omega}\operatorname{Im}\log(1+t(s+i\omega)).
```

The quadratic term is $`-k(b-s)t^2`$. The cubic coefficient, evaluated at $`b=s`$, is $`-k\Delta^2/3`$. Inserting the expansion of $`b`$ gives the coefficient $`-kr\Delta^2/6`$. At $`r=0`$ the divided scalar condition is exactly equality of the two normalized logarithm frequencies, so $`D(0,t)=0`$ identically. Analyticity therefore gives the uniform remainder
```math
D(r,t)=-\frac{kr\Delta^2 t^3}{6}+O(rt^4).
```

Choose $`a=(1+ts)\tan(D(r,t))/t`$. The imaginary part of the level-1 spectator logarithm is then $`D(r,t)`$. In the positive sign generator $`L_+=t^{-1}\log T_+`$, the level-3 minus level-1 frequency equals the active frequency, as a diagonal Hamiltonian requires. The negative sign reverses the active and level-3 frequencies and preserves the level-1 frequency. The violation of additivity is $`-2D(r,t)/t`$. Its magnitude determines the projected skew defect for a qutrit,
$`\Gamma(L_-)=\sqrt{2/3}\,2|D(r,t)|/t`$,
by the [three-frequency projection](alias.md#the-logarithm-breaks-additivity-of-the-frequencies). In higher dimension the same qutrit frequency functional gives a lower bound, while subtracting a diagonal Hamiltonian that fits the active and level-1 frequencies leaves only the repeated level-3 discrepancy. Thus the defect has order $`rt^2`$ in every fixed dimension, uniformly over the ratio.

Both logarithms preserve Hermiticity and annihilate identity and trace. At $`t=0`$ the generators tend to depolarization of rate $`\gamma`$, the Hamiltonian derivation $`\pm kJ_{E_{33}}`$ and the symmetric active perturbation with diagonal entries $`\Delta,-\Delta`$. Depolarization contributes conditional Choi gap $`\gamma/d`$ and the derivation contributes zero. Choose the three constants small enough for the generator norm bound, with the symmetric perturbation small enough for strict conditional positivity. Compactness of the ratio interval and continuity preserve both margins for all sufficiently small $`t`$. The spectral real parts on the traceless space stay strictly negative, giving primitive Lindblad semigroups. Since both channel differences are Hamiltonian derivations, the [observation kernel](observations.md) gives identical probabilities in every basis at both delays.

## A single-delay pair with controlled leakage

The [single-delay construction](alias.md) can hide a prescribed delay $`T`$ while controlling the information in an additional much shorter shot. For fixed positive depolarization and anisotropy, its alternative generator minus its null generator is $`\eta J+O(\eta T)`$ for $`0\lt T\leq t_0`$ and sufficiently small $`|\eta|`$. The expansion is uniform because the joint analytic logarithm difference vanishes at $`\eta=0`$ and the first coefficient in time is $`\eta J`$. Its alternative defect is bounded above and below by positive constants times $`|\eta|T`$. Indeed, the leading nonadditive frequency is $`3\alpha\eta T`$, with remainder $`O(|\eta|T^2)`$ at fixed small $`|\eta|`$. There is a fixed physicality and norm margin on this compact small-parameter region.

Take $`\eta`$ a suitable constant multiple of $`\delta/T`$, when it fits within that region. At a shorter delay $`u\leq T`$, the channel difference is
```math
u\eta J+O(u|\eta|T+u^2|\eta|).
```

The estimate follows by subtracting the two exponential series using the bound $`O(|\eta|)`$ on the generator difference. The displayed derivation contributes zero to same-basis probabilities. The remaining probability differences are $`O(u\delta)`$. The null generator has an independent depolarizing component that commutes with its unital dephasing term, giving a lower bound proportional to $`u`$ on every outcome probability for small $`u`$. Consequently the per-shot relative entropy at the shorter delay is $`O(u\delta^2)`$.

For $`t_0\leq T\leq c_0/\delta`$, apply the single-delay construction at the fixed time $`t_0`$, with $`\eta`$ a suitable constant multiple of $`\delta T`$. Rescale both generators by $`t_0/T`$. Choose $`c_0`$ small so the amplitude stays admissible. The rescaling preserves equality at $`T`$ and gives a generator difference of order at most $`\delta`$ with an alternative defect at least $`\delta`$. Add a fixed common rate of depolarization within the norm margin. It is scalar on the traceless space, preserving both defects and equality at $`T`$, and guarantees the uniform lower bound on short-delay probabilities. The shorter-delay divergence remains $`O(u\delta^2)`$. The same addition can also be used for the unscaled short-time pair. At a long delay $`v`$ the shared depolarization bounds every outcome probability difference by $`O(e^{-\gamma'v})`$ for a fixed $`\gamma'\gt0`$, with a null probability floor bounded away from zero for large $`v`$.

## Converse across the two timescales

Order the preselected delays as $`0\lt u\lt T`$. Choose fixed constants $`K`$ and $`A`$ sufficiently large, and take $`\delta`$ sufficiently small. The [depolarizer testing pair](sampling.md#one-hard-pair-for-all-delays) supplies divergence $`O(v\delta^2)`$ for a short delay $`v`$ and exponentially small divergence for a sufficiently long delay.

If $`u\leq K\sqrt{\delta}`$, use the testing pair when $`T\leq K\sqrt{\delta}`$. For $`K\sqrt{\delta}\lt T\leq c_0/\delta`$, the single-delay construction with controlled leakage hides $`T`$ and gives $`O(u\delta^2)`$ divergence at $`u`$. For $`T\gt c_0/\delta`$ return to the testing pair, whose divergence at $`T`$ is exponentially small. In each case the divergence at either delay is $`O(\delta^{5/2})`$.

If $`u\gt K\sqrt{\delta}`$ and $`T\leq t_0`$, the exact ratio construction with $`r=u/T`$ has defect at least $`c uT\geq cK^2\delta`$, which suffices for large enough $`K`$. For $`t_0\leq T\leq A\log(1/\delta)`$, scale the exact ratio construction at time $`t_0`$ by $`t_0/T`$. Both observed delays remain matched. The defect is bounded below by a constant times $`u/T^2`$, which exceeds $`\delta`$ uniformly for sufficiently small $`\delta`$.

If $`T\gt A\log(1/\delta)`$ and $`u\gt K\sqrt{\delta}`$, there are two possibilities. When $`u`$ exceeds the same logarithmic cutoff, the testing pair has small divergence at both delays. Otherwise apply the single-delay construction at $`u`$ and add the fixed common depolarization. The construction can tune its defect to exceed $`\delta`$ throughout this range of $`u`$. It hides the shorter delay exactly. The divergence at $`T`$ is $`O(e^{-2\gamma'T})`$, which is $`O(\delta^{5/2})`$ for sufficiently large $`A`$.

Repeated delays reduce to the one-delay test. A delay of zero always returns the prepared label and hence contributes zero divergence. In all designs the pair, once chosen, fixes the hard generators. The relative-entropy chain rule bounds the transcript divergence by the hard shot budget times $`O(\delta^{5/2})`$ even under adaptive choices within the menu. Pinsker's inequality gives $`\Omega(\delta^{-5/2})`$ shots at bounded error. The [dyadic estimator](two_delays.md#matching-shot-bounds) gives the matching upper bound. This resolves the deterministic two-delay design. The minimum finite menu size giving quadratic shot scaling and the minimax law for a randomized menu remain open.
