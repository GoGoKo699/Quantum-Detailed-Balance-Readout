# Two delays at a fixed ratio of two

A deterministic choice of the delays $`t,2t`$ gives a third minimax law. With dimension $`d\geq3`$ and generator norm bound fixed, the optimum shot count is $`\Theta(\delta^{-5/2})`$. The choice of $`t`$ may depend on the target defect $`\delta`$. Each shot may select either delay and any basis and input label using previous records. The pair of available delays is fixed before sampling. The [arbitrary-pair theorem](arbitrary_delays.md) proves that this dyadic choice attains the optimal shot exponent over all two-delay menus chosen deterministically.

## An exact physical alias

Write $`J_H(X)=-i[H,X]`$. Pick two active levels $`1,3`$, and use $`E_{ij}=|i\rangle\langle j|`$. Decompose the real traceless Hermitian operator space into orthogonal blocks.

- The active block has unit vectors $`X_{13}=(E_{13}+E_{31})/\sqrt{2}`$, $`Y_{13}=(-iE_{13}+iE_{31})/\sqrt{2}`$ and $`Z_{13}=(E_{11}-E_{33})/\sqrt{2}`$ in that order.
- For each spectator $`j\notin\{1,3\}`$, use the two real coordinate pairs $`(X_{1j},Y_{1j})`$, $`(X_{3j},Y_{3j})`$ defined in the same way. Identify each pair of real coordinates $`(p,q)`$ with $`p+iq`$.
- The remaining traceless block consists of $`zI_2\oplus B`$ in the active and spectator decomposition. These operators commute with every Hamiltonian acting on the active block and as a scalar on the spectator block.

Let $`k,v`$ be nonzero fixed reals and $`u,w,r,x,b,a`$ be real. Define $`T(k,a)`$ by fixing the identity, by $`N_q`$ on the active block, by the realification of $`N_c`$ on each spectator pair of coherences, and by $`(1+tb)I`$ on the remaining block. Here

```math
M_q=\begin{pmatrix}
u&k&v\\
-k&w&0\\
v&0&r
\end{pmatrix},\qquad
M_c=\begin{pmatrix}
x+ia&v/2\\
v/2&(u+w)/2+ik
\end{pmatrix}.
```

Set $`N_q=I+tM_q`$ and $`N_c=I+tM_c`$.

The Hamiltonian derivation $`J=J_{E_{33}}`$ has active matrix $`E_{12}-E_{21}`$, in block coordinates, and spectator matrix $`i\mathrm{diag}(0,1)`$. Thus $`T(k,a)-T(-k,a)=2tkJ`$. Let $`S`$ be the symmetric part of $`(T(k,a)-I)/t`$. Its sign-independent skew part $`A`$ is multiplication by $`ia`$ on each $`(X_{1j},Y_{1j})`$ pair, so $`\{A,J\}=0`$. Direct block multiplication gives the exact anticommutator

```math
\{S,J\}=(u+w)J+\frac{v}{2}J_{E_{13}+E_{31}}.
```

On the active block, the anticommutator has entries $`u+w`$ in position $`(1,2)`$ and $`-v`$ in position $`(2,3)`$ with complementary skew entries. On each spectator block its diagonal is $`(0,i(u+w))`$ and its off-diagonal entries are $`iv/2`$. It is zero on the remaining block. Consequently

```math
T(k,a)^2-T(-k,a)^2=4tkJ+2t^2k\{S,J\}.
```

Both map differences are Hamiltonian derivations. For any same-basis pair $`P,Q`$, including $`P=Q`$, such a difference contributes zero by $`\mathrm{Tr}[Q J_H(P)]=-i\mathrm{Tr}([P,Q]H)`$.

## Balance conditions on the logarithm

For small $`t`$ the principal logarithms of the blocks have convergent power series about the identity. Define the real discrepancies

```math
\begin{aligned}
F_{\mathrm{gap}}(t,a,x)
&=\mathrm{Im}\!\left[(\log N_c)_{22}-(\log N_c)_{11}\right]
 -(\mathrm{skew}\log N_q)_{12},\\
F_{\mathrm{mix}}(t,a,x)
&=\mathrm{Im}(\log N_c)_{12}
 +\tfrac12(\mathrm{skew}\log N_q)_{23}.
\end{aligned}
```

Their joint vanishing makes the skew part of $`\log T(k,a)`$ Hamiltonian. The matrix $`\log N_c`$ is complex symmetric, so its skew-Hermitian part is $`i\mathrm{Im}\log N_c`$. On the active block, conjugation by $`\mathrm{diag}(1,-1,1)`$ takes $`N_q`$ to $`N_q^\top`$ and does the same for its logarithm. This forces the active $`(1,3)`$ skew entry to vanish. A Hamiltonian with diagonal coefficients $`h_1,h_3`$ on active levels, the common diagonal coefficient $`h_s`$ on the spectators, and real matrix entry $`g`$ between active levels has entries $`h_3-h_1`$ and $`-2g`$ in positions $`(1,2)`$ and $`(2,3)`$ of its active derivation. The derivation acts on each spectator coherence pair by

```math
i\begin{pmatrix}h_1-h_s&g\\g&h_3-h_s\end{pmatrix}.
```

The two discrepancies impose the matching relations. On an arbitrary real skew operator, the functional defining $`F_{\mathrm{gap}}`$ reads the $`(Y_{3j},X_{3j})`$ entry, subtracts the $`(Y_{1j},X_{1j})`$ entry, and subtracts the $`(X_{13},Y_{13})`$ entry. On a Hamiltonian derivation these three entries depend only on the Hamiltonian diagonal and give $`(h_3-h_j)-(h_1-h_j)-(h_3-h_1)=0`$, including when the Hamiltonian couples active and spectator levels.

Set $`a=t^2A_0`$ with $`A_0`$ a real variable. In the expansion of $`\log(I+tM)`$, the linear term of $`F_{\mathrm{gap}}`$ is $`-ta`$. The linear term of $`F_{\mathrm{mix}}`$ is zero, and the order-$`t^2`$ coefficients of both discrepancies vanish at $`a=0`$. The cubic terms at $`a=0`$ follow from

```math
\begin{aligned}
\mathrm{Im}((M_c^3)_{22}-(M_c^3)_{11})
-(\mathrm{skew} M_q^3)_{12}
&=-\tfrac{k}{4}\big[(u-w)^2+3v^2\big],\\
\mathrm{Im}(M_c^3)_{12}
+\tfrac12(\mathrm{skew} M_q^3)_{23}
&=\tfrac{kv}{2}(x-r).
\end{aligned}
```

Hence both discrepancies divided by $`t^3`$ extend analytically to $`t=0`$, where the pair equals

```math
\left(-A_0-\tfrac{k}{12}\big[(u-w)^2+3v^2\big],\qquad
\tfrac{kv}{6}(x-r)\right).
```

The derivative with respect to $`(A_0,x)`$ is diagonal with nonzero entries $`-1,kv/6`$. The implicit function theorem gives analytic functions $`A_0(t),x(t)`$ making both discrepancies exactly zero for small $`t`$. Their initial values are $`x(0)=r`$ and $`A_0(0)=-k[(u-w)^2+3v^2]/12\ne0`$. Keep those functions fixed when replacing $`k`$ by $`-k`$. Then

```math
t^{-3}F_{\mathrm{gap}}^{(-k)}(t,t^2A_0(t),x(t))
=-2A_0(0)+O(t).
```

Since the gap functional vanishes on all Hamiltonian derivations, the generators $`L_\pm(t)=t^{-1}\log T(\pm k,t^2A_0(t))`$ have defects zero and at least $`c t^2`$, respectively. The alternating block constraints are linear in the skew logarithms and both discrepancies are of order at most $`t^3`$, so the alternative defect is also bounded above by a constant times $`t^2`$.

To ensure physical admissibility, take $`u=w=r=b=-\gamma`$ for $`\gamma>0`$ small enough to leave room under the generator norm bound. At $`t=0`$ the limiting generators are depolarization plus $`\pm kJ`$ and a self-adjoint perturbation proportional to $`v`$. Choose nonzero $`k`$ small enough for the norm bound and nonzero $`v`$ small enough for strict positivity of the compressed Choi matrices and strict negativity of the nontrivial spectral real parts. The depolarizing compressed Choi matrix has gap $`\gamma/d`$, $`J`$ contributes zero there, and the unperturbed traceless block has real part $`-\gamma I`$. Hermiticity preservation, trace annihilation and annihilation of the identity follow from the real traceless block representation and the separate fixed identity. All bounds persist by continuity for sufficiently small positive $`t`$. Thus both maps are primitive unital Lindblad generators, and their genuine semigroup observations at $`t`$ and $`2t`$ coincide exactly.

## Matching shot bounds

Let $`B_s=s^{-1}\Pi_{\mathfrak h^\perp}\mathrm{skew}(e^{sL}|_V)`$. The combination $`2B_t-B_{2t}`$ has uniform bias $`O(t^2)`$ by Taylor expansion, and its entries can be estimated from a fixed spanning family of same-basis transition differences. Each off-diagonal outcome variance is $`O(t)`$, giving estimation variance $`O(1/(mt))`$ with $`m`$ shots per direction per delay. Choose $`t=c_1\sqrt{\delta}`$ for sufficiently small fixed $`c_1>0`$ and take $`m=O(1/(t\delta^2))`$ to test at bounded error with $`O(\delta^{-5/2})`$ shots.

For the lower bound choose fixed $`t_0>0`$ for which the exact alias applies throughout $`(0,t_0]`$. For $`t\geq t_0`$, scale both generators at $`t_0`$ by $`t_0/t`$. This preserves both aliased observations at the new delays $`t,2t`$ and leaves alternative defect at least $`ct_0^3/t`$. The aliases cover every preset $`t`$ between $`\sqrt{\delta/c}`$ and $`ct_0^3/\delta`$ for small enough $`\delta`$.

For smaller $`t`$, the [fixed depolarizer testing pair](sampling.md#one-hard-pair-for-all-delays) gives per-shot relative entropy $`O(t\delta^2)=O(\delta^{5/2})`$ at either delay. For larger $`t`$, the same pair gives exponentially small relative entropy at both delays. The chain rule and Pinsker's inequality give the $`\Omega(\delta^{-5/2})`$ lower bound even with adaptive choices of delay from the pair, basis and input label. The upper construction uses $`\Theta(\delta^{-2})`$ total free-evolution time, which matches the lower bound from the same hard pair.
