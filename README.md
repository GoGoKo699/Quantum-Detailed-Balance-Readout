# Quantum Detailed Balance Readout

**How many shots does it take to test detailed balance when preparation and readout must use the same basis?** Each shot prepares one basis state, waits, then records a level in that same basis. The experiment can change basis between shots. The number of available delays changes the optimal shot count.

| Delay design | Optimal shots to detect defect $`\delta`$ |
| --- | --- |
| One deterministic delay | $`\Theta(\delta^{-3})`$ |
| Two optimized deterministic delays | $`\Theta(\delta^{-5/2})`$ |
| A fixed grid of at most $`2d^2-3`$ delays | $`\Theta(\delta^{-2})`$ |

The laws hold at fixed dimension $`d\geq3`$ and fixed generator norm bound as $`\delta`$ tends to zero. A qutrit needs no more than 15 delays for the last bound. The quadratic lower bound also allows adaptive choice of delays.

## Why changing the delay matters

A Hamiltonian makes no direct contribution to the transition derivative between orthogonal states. At any given delay, even collecting every same-basis probability leaves a Hamiltonian direction in the channel unobserved. The logarithm can turn this hidden direction into genuine asymmetry in the dissipator.

The [single-delay pair](science/alias.md) consists of two primitive qutrit generators, one balanced and one violating balance. Every accessible probability agrees exactly. The violation is proportional to the chosen delay. At two small delays, an [exact indistinguishability construction](science/arbitrary_delays.md) hides a violation proportional to the product of the delays. A separate bound on what a very short or very long shot can reveal makes the $`5/2`$ exponent uniform over all predetermined pairs, even when their ratio varies with the target defect. The dyadic pair $`t,2t`$ attains this law.

For a [fixed grid](science/delay_grid.md), a common polynomial for two candidate matrix logarithms makes recovery of the generator's visible part stable. The resulting quadratic shot count uses the same state preparation and readout. The [resource proof](science/sampling.md) also shows that total free-evolution time is of order $`\delta^{-2}`$ for all three designs. The separation concerns preparations, readouts and fixed per-shot costs.

## Read the science

| Question | Route |
| --- | --- |
| Which notion of balance and which experimental access are assumed? | [Model](science/model.md) |
| Which linear directions does a matched basis conceal? | [Observation quotient](science/observations.md) |
| How do two physical processes give identical data? | [One delay](science/alias.md) · [Arbitrary two-delay menu](science/arbitrary_delays.md) · [Dyadic estimator](science/two_delays.md) |
| How do measurement variance and ambiguity set the shot exponent? | [Sampling bounds](science/sampling.md) |
| Why is a longer fixed grid sufficient? | [Stable recovery](science/delay_grid.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |

The setting is time-homogeneous unital Lindblad evolution, with ideal matched-basis experiments, no ancilla and no controls during a shot. Balance is defined at the maximally mixed state, allowing arbitrary Hamiltonian evolution in the null. The two-delay result fixes the complete pair before sampling and permits adaptive choices from it. Randomized menu selection and efficient reconstruction in large dimension remain open.

## Learn the result

The [learning route](learning/README.md) connects Rivas and Huelga's *Open Quantum Systems* to a [worked qutrit example](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md). The [LLM reading guide](llms.txt) points to definitions, proofs and reproduction commands.

## Reproduce the checks

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The checks cover physicality and observation identities in the single-delay, dyadic and arbitrary-ratio constructions, setting ranks, and common-polynomial reconstruction on finite examples. See [Verification](verification/README.md) for the tested scope and expected output.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
