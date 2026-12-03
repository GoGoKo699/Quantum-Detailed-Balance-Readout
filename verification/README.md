# Verification

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The script uses a fixed random seed and runs five checks.

| Check | Evidence produced |
| --- | --- |
| Single-delay qutrit alias | Conditional Choi eigenvalues, unitality and trace preservation, principal-log reconstruction, the skew quotient from direct orthogonal projection, and the probability mismatch across random bases. The same pair becomes distinguishable at twice the first delay. |
| Commensurate two-delay qutrit alias | Numerical solution of the two balance constraints, conditional Choi positivity, a vanishing null defect and a positive alternative defect. The differences at $`t`$ and $`2t`$ lie in the Hamiltonian derivation space, and a visible difference appears at $`3t`$. |
| Arbitrary two-delay qutrit alias | Stable divided-series solution at 18 time/ratio pairs, including nearly coincident and strongly separated delays. Checks include the conditional Choi gap, the balanced logarithm, the leading alternative defect, both full observation quotients, and sampled probabilities from 20 complex bases. |
| Observation map | Modular ranks from finite rational basis families for dimensions two, three and four. The ranks give characteristic-zero lower bounds because all denominators are invertible modulo 65537. Independent Hamiltonian derivations supply the upper bounds. |
| Common logarithm | One coefficient vector recovers both bounded generators for three qutrit pairs, including the alias and a directed population cycle. Applying that vector to the measured probability differences recovers the observed generator difference and checks the corresponding quotient bound. |

The modular rank calculations use exact integer arithmetic. The matrix exponential,
logarithm and contour quadrature are floating-point checks. See the
[scientific account](../science/README.md) for the all-basis identities and the
uniform statistical bounds.
