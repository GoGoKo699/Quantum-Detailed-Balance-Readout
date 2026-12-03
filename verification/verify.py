"""Finite checks for same-basis detailed-balance readout."""

from itertools import combinations
from math import comb

import numpy as np
from scipy.linalg import expm, logm, null_space
from scipy.optimize import brentq, root


ATOL = 1e-10
PRIME = 65537
MODULAR_I = 256


def vectorize(matrix):
    return np.asarray(matrix).reshape(-1, order="F")


def superoperator(action, dimension):
    columns = []
    for column in range(dimension):
        for row in range(dimension):
            matrix_unit = np.zeros((dimension, dimension), dtype=complex)
            matrix_unit[row, column] = 1
            columns.append(vectorize(action(matrix_unit)))
    return np.column_stack(columns)


def hamiltonian_action(hamiltonian, dimension):
    return superoperator(
        lambda matrix: -1j * (hamiltonian @ matrix - matrix @ hamiltonian),
        dimension,
    )


def conditionally_positive_choi(generator, dimension):
    blocks = [
        [
            generator[:, row + dimension * column].reshape(
                (dimension, dimension), order="F"
            )
            for column in range(dimension)
        ]
        for row in range(dimension)
    ]
    choi = np.block(blocks)
    complement = null_space(vectorize(np.eye(dimension))[None, :])
    return complement.conj().T @ choi @ complement


def traceless_hermitian_basis(dimension):
    identity = np.eye(dimension)
    elements = []
    for index in range(1, dimension):
        diagonal = identity[:index].sum(axis=0) - index * identity[index]
        elements.append(np.diag(diagonal) / np.sqrt(index * (index + 1)))
    for row, column in combinations(range(dimension), 2):
        matrix_unit = np.outer(identity[row], identity[column])
        elements.append((matrix_unit + matrix_unit.T) / np.sqrt(2))
        elements.append(1j * (matrix_unit - matrix_unit.T) / np.sqrt(2))
    return np.column_stack([vectorize(element) for element in elements])


def skew_quotient(operator, hamiltonian_columns):
    skew = (operator - operator.T) / 2
    return derivation_residual(skew, hamiltonian_columns)


def derivation_residual(operator, hamiltonian_columns):
    coefficients = hamiltonian_columns.T @ operator.ravel()
    return operator - (hamiltonian_columns @ coefficients).reshape(operator.shape)


def derivation_basis(operators, dimension):
    derivations = []
    for direction in operators.T:
        hamiltonian = direction.reshape((dimension, dimension), order="F")
        action = hamiltonian_action(hamiltonian, dimension)
        derivations.append((operators.conj().T @ action @ operators).real.ravel())
    columns, _ = np.linalg.qr(np.column_stack(derivations))
    return columns


def basis_projectors(dimension, rng):
    gaussian = rng.normal(size=(dimension, dimension))
    gaussian = gaussian + 1j * rng.normal(size=gaussian.shape)
    basis, _ = np.linalg.qr(gaussian)
    return np.column_stack([vectorize(np.outer(v, v.conj())) for v in basis.T])


def qutrit_alias(dissipator, coherent, delay, epsilon):
    null_channel = expm(delay * dissipator)
    alternate_channel = null_channel + epsilon * delay * coherent
    alternate_generator = logm(alternate_channel) / delay
    return null_channel, alternate_channel, alternate_generator


def verify_alias(rng):
    dimension = 3
    operators = traceless_hermitian_basis(dimension)
    identity = vectorize(np.eye(dimension))
    hamiltonian = np.diag([-1, 0, 1])
    coherent = hamiltonian_action(hamiltonian, dimension)
    depolarizer = np.outer(identity, identity) / dimension - np.eye(dimension**2)
    # L(X) = Tr(X) I/3 - X - [H, [H, X]] / 2.
    dissipator = depolarizer + coherent @ coherent / 2
    hamiltonian_columns = derivation_basis(operators, dimension)
    epsilon = 0.25
    print("Exact single-delay alias in the qutrit model")
    for delay in (0.001, 0.003, 0.01, 0.03, 0.1):
        null, alternate, generator = qutrit_alias(
            dissipator, coherent, delay, epsilon
        )
        conditional = conditionally_positive_choi(generator, dimension)
        assert np.linalg.norm(conditional - conditional.conj().T) < ATOL
        minimum_conditional_eigenvalue = np.linalg.eigvalsh(conditional).min()
        assert minimum_conditional_eigenvalue > 0.3
        assert np.linalg.norm(generator @ identity) < ATOL
        assert np.linalg.norm(identity @ generator) < ATOL
        assert np.linalg.norm(expm(delay * generator) - alternate) < ATOL
        restricted = operators.conj().T @ generator @ operators
        assert np.linalg.norm(restricted.imag) < ATOL
        assert np.max(np.linalg.eigvals(restricted).real) < -0.9

        frequencies = np.imag(np.diag(generator))
        defect_cycle = frequencies[2] - frequencies[1] - frequencies[5]
        defect = np.linalg.norm(skew_quotient(restricted.real, hamiltonian_columns))
        assert abs(defect - np.sqrt(2 / 3) * abs(defect_cycle)) < ATOL
        assert abs(defect_cycle) > 0.7 * delay
        max_alias_residual = 0.0
        max_second_delay_signal = 0.0
        for _ in range(30):
            projectors = basis_projectors(dimension, rng)
            same_delay = projectors.conj().T @ (alternate - null) @ projectors
            later_delay = projectors.conj().T @ (
                alternate @ alternate - null @ null
            ) @ projectors
            max_alias_residual = max(max_alias_residual, np.max(np.abs(same_delay)))
            max_second_delay_signal = max(
                max_second_delay_signal, np.max(np.abs(later_delay))
            )
        assert max_alias_residual < ATOL
        assert max_second_delay_signal > 0.01 * delay**2
        print(
            f"  t={delay:.3f}  Choi gap {minimum_conditional_eigenvalue:.8f}"
            f"  quotient defect/t {defect / delay:.8f}"
            f"  same-delay residual {max_alias_residual:.2e}"
            f"  two-delay signal {max_second_delay_signal:.2e}"
        )
    return operators, hamiltonian_columns, dissipator, coherent


def coherence_basis():
    identity = np.eye(3)
    pairs = []
    for row, column in ((0, 2), (0, 1), (2, 1)):
        unit = np.outer(identity[row], identity[column])
        x = (unit + unit.T) / np.sqrt(2)
        y = -1j * (unit - unit.T) / np.sqrt(2)
        pairs.append((x, y))
    z = np.diag([1.0, 0.0, -1.0]) / np.sqrt(2)
    q = np.diag([1.0, -2.0, 1.0]) / np.sqrt(6)
    elements = (*pairs[0], z, q, *pairs[1], *pairs[2])
    return np.column_stack([vectorize(element) for element in elements])


def realification(matrix):
    quarter_turn = np.array([[0, -1], [1, 0]])
    return np.kron(matrix.real, np.eye(2)) + np.kron(matrix.imag, quarter_turn)


def log_near_identity(offset):
    # All tested offsets have operator norm below 1/4.
    value = offset.copy()
    power = offset.copy()
    for exponent in range(2, 25):
        power = -power @ offset
        value += power / exponent
    return value


def two_delay_blocks(delay, k, v, scaled_a, x):
    u = w = r = -1.0
    a = delay**2 * scaled_a
    qutrit_subblock = delay * np.array([[u, k, v], [-k, w, 0], [v, 0, r]])
    coherence_subblock = delay * np.array(
        [[x + 1j * a, v / 2], [v / 2, (u + w) / 2 + 1j * k]]
    )
    return qutrit_subblock, coherence_subblock


def verify_two_delay_alias():
    operators = coherence_basis()
    derivations = derivation_basis(operators, dimension=3)
    k = v = 0.2
    leading_scaled_a = -k * v**2 / 4
    identity = vectorize(np.eye(3))
    assert np.linalg.norm(operators.conj().T @ operators - np.eye(8)) < ATOL
    assert np.linalg.norm(identity @ operators) < ATOL
    print("Exact commensurate two-delay alias in the qutrit model")
    for delay in (0.005, 0.01, 0.025, 0.05, 0.1):
        def null_constraints(parameters):
            offsets = two_delay_blocks(delay, k, v, *parameters)
            qubit_log, complex_log = (log_near_identity(offset) for offset in offsets)
            skew = (qubit_log - qubit_log.T) / 2
            gap = np.imag(complex_log[1, 1] - complex_log[0, 0]) - skew[0, 1]
            mix = np.imag(complex_log[0, 1]) + skew[1, 2] / 2
            return np.array([gap, mix]) / delay**3

        candidate = root(null_constraints, [leading_scaled_a, -1.0])
        assert np.linalg.norm(null_constraints(candidate.x)) < 1e-8
        assert np.linalg.norm(candidate.x - [leading_scaled_a, -1.0]) < 0.1
        channels = []
        defects = []
        gaps = []
        for signed_k in (k, -k):
            qutrit_subblock, coherence_subblock = two_delay_blocks(
                delay, signed_k, v, *candidate.x
            )
            channel = (1 - delay) * np.eye(8)
            channel[:3, :3] = np.eye(3) + qutrit_subblock
            channel[4:, 4:] = np.eye(4) + realification(coherence_subblock)
            assert np.linalg.norm(channel - np.eye(8), ord=2) < 0.25
            generator = logm(channel) / delay
            generator_full = operators @ generator @ operators.conj().T
            conditional = conditionally_positive_choi(generator_full, 3)
            assert np.linalg.norm(conditional - conditional.conj().T) < ATOL
            gap = np.linalg.eigvalsh(conditional).min()
            assert gap > 0.08
            assert np.max(np.linalg.eigvals(generator).real) < -0.5
            assert np.linalg.norm(expm(delay * generator) - channel) < ATOL
            defects.append(np.linalg.norm(skew_quotient(generator, derivations)))
            gaps.append(gap)
            channels.append(channel)
        assert defects[0] < ATOL
        assert defects[1] > 0.002 * delay**2
        residuals = []
        for j in (1, 2, 3):
            difference = np.linalg.matrix_power(channels[0], j) - np.linalg.matrix_power(
                channels[1], j
            )
            residuals.append(
                np.linalg.norm(derivation_residual(difference, derivations))
            )
        assert max(residuals[:2]) < ATOL
        assert residuals[2] > 0.001 * delay**3
        print(
            f"  t={delay:.3f}  min Choi gap {min(gaps):.8f}"
            f"  null defect {defects[0]:.2e}"
            f"  alternate defect/t² {defects[1] / delay**2:.8f}"
            f"  first two residuals {max(residuals[:2]):.2e}"
            f"  third residual {residuals[2]:.2e}"
        )


def ratio_series(delay, ratio, spectator_rate, center, k, omega):
    """Evaluate the divided scalar equation and its divided ratio increment."""
    spectator = complex(spectator_rate, k)
    active = complex(center, omega)
    coefficient = 0.5
    ratio_increment = 0.0
    delay_power = 1.0
    equation = 0.0
    increment = 0.0
    for degree in range(2, 25):
        moments = (spectator**degree).imag / k - (active**degree).imag / omega
        equation += coefficient * delay_power * moments
        increment += ratio_increment * delay_power * moments
        ratio_increment = (coefficient - degree * ratio_increment) / (degree + 1)
        coefficient *= (ratio - degree) / (degree + 1)
        delay_power *= delay
    return equation, increment


def ratio_channel(delay, signed_k, splitting, center, spectator_rate, common_phase):
    active = np.array(
        [[center + splitting, signed_k], [-signed_k, center - splitting]]
    )
    coherences = np.diag(
        [center + 1j * common_phase, spectator_rate + 1j * signed_k]
    )
    offset = center * np.eye(8)
    offset[:2, :2] = active
    offset[4:, 4:] = realification(coherences)
    return np.eye(8) + delay * offset


def verify_arbitrary_delay_alias(rng):
    operators = coherence_basis()
    derivations = derivation_basis(operators, dimension=3)
    projectors = [
        operators.conj().T @ basis_projectors(3, rng) for _ in range(20)
    ]
    center, splitting, k = -1.0, 0.04, 0.09
    omega = np.sqrt(k**2 - splitting**2)
    delays = (0.01, 0.03, 0.08)
    ratios = (1e-8, 0.01, 0.25, 0.5, 0.7, 0.9999)
    min_choi_gap = float("inf")
    max_null_defect = 0.0
    max_residual = 0.0
    max_probability_gap = 0.0
    for delay in delays:
        for ratio in ratios:
            def divided_equation(spectator_rate):
                return ratio_series(delay, ratio, spectator_rate, center, k, omega)[0]

            spectator_rate = brentq(divided_equation, center - 0.05, center + 0.05)
            _, increment = ratio_series(
                delay, ratio, spectator_rate, center, k, omega
            )
            # At the root, the logarithm discrepancy is k t² times the
            # difference of the divided equations at r and zero.
            frequency_discrepancy = k * delay**2 * ratio * increment
            scaled_defect = abs(2 * increment / (delay * splitting**2))
            assert abs(scaled_defect - 1 / 3) < 1.4 * delay
            common_phase = (1 + delay * center) * np.tan(frequency_discrepancy) / delay
            generators = []
            defects = []
            for signed_k in (k, -k):
                channel = ratio_channel(
                    delay, signed_k, splitting, center, spectator_rate, common_phase
                )
                generator = logm(channel) / delay
                generator_full = operators @ generator @ operators.conj().T
                conditional = conditionally_positive_choi(generator_full, 3)
                assert np.linalg.norm(conditional - conditional.conj().T) < ATOL
                assert np.max(np.linalg.eigvals(generator).real) < -0.5
                assert np.linalg.norm(expm(delay * generator) - channel) < ATOL
                min_choi_gap = min(min_choi_gap, np.linalg.eigvalsh(conditional).min())
                defects.append(np.linalg.norm(skew_quotient(generator, derivations)))
                generators.append(generator)
            max_null_defect = max(max_null_defect, defects[0])
            expected = np.sqrt(2 / 3) * 2 * abs(frequency_discrepancy) / delay
            assert abs(defects[1] - expected) < ATOL
            for observed_delay in (ratio * delay, delay):
                left, right = (expm(observed_delay * gen) for gen in generators)
                difference = left - right
                max_residual = max(
                    max_residual,
                    np.linalg.norm(derivation_residual(difference, derivations)),
                )
                probability_gap = max(
                    np.max(np.abs(p.conj().T @ difference @ p)) for p in projectors
                )
                max_probability_gap = max(max_probability_gap, probability_gap)
    assert min_choi_gap > 0.2
    assert max(max_null_defect, max_residual, max_probability_gap) < ATOL
    print(f"Exact qutrit alias at {len(delays) * len(ratios)} delay pairs")
    print(
        f"  min Choi gap {min_choi_gap:.8f}  max null defect {max_null_defect:.2e}"
        f"  max observation quotient residual {max_residual:.2e}"
        f"  max sampled probability gap {max_probability_gap:.2e}"
    )


def rational_projector_coordinates(dimension, rng):
    """Sample rational unitaries and reduce projector functionals modulo PRIME."""
    unitary = np.eye(dimension, dtype=np.int64)
    conjugate = unitary.copy()
    rotations = tuple(combinations(range(dimension), 2))
    inv_five = pow(5, -1, PRIME)
    cosine = 3 * inv_five % PRIME
    sine = 4 * inv_five % PRIME
    phases = (1, -1, MODULAR_I, -MODULAR_I)
    conjugate_phases = (1, -1, -MODULAR_I, MODULAR_I)
    for _ in range(12):
        rows = list(rotations[rng.integers(len(rotations))])
        phase = rng.integers(len(phases))
        entry = sine * phases[phase] % PRIME
        conj_entry = sine * conjugate_phases[phase] % PRIME
        rotation = np.array([[cosine, -conj_entry], [entry, cosine]])
        conjugate_rotation = np.array([[cosine, -entry], [conj_entry, cosine]])
        unitary[rows] = (rotation @ unitary[rows]) % PRIME
        conjugate[rows] = (conjugate_rotation @ conjugate[rows]) % PRIME

    coordinates = []
    inv_i = pow(MODULAR_I, -1, PRIME)
    for column in range(dimension):
        projector = np.outer(unitary[:, column], conjugate[:, column]) % PRIME
        diagonal = np.diag(projector)
        functionals = list(diagonal[:-1] - diagonal[-1])
        for row, other in rotations:
            functionals.extend(
                [
                    projector[row, other] + projector[other, row],
                    ((projector[row, other] - projector[other, row]) * inv_i)
                    % PRIME,
                ]
            )
        coordinates.append(functionals)
    return np.array(coordinates, dtype=np.int64) % PRIME


def rank_modulo_prime(matrix):
    reduced = np.asarray(matrix, dtype=np.int64).copy() % PRIME
    rank = 0
    for column in range(reduced.shape[1]):
        candidates = np.flatnonzero(reduced[rank:, column])
        if len(candidates) == 0:
            continue
        pivot = rank + candidates[0]
        reduced[[rank, pivot]] = reduced[[pivot, rank]]
        inverse = pow(int(reduced[rank, column]), -1, PRIME)
        reduced[rank] = reduced[rank] * inverse % PRIME
        remaining = reduced[rank + 1 :, column, None]
        reduced[rank + 1 :] = (
            reduced[rank + 1 :] - remaining * reduced[rank]
        ) % PRIME
        rank += 1
    return rank


def verify_observation_ranks(rng):
    assert MODULAR_I**2 % PRIME == PRIME - 1
    print("Observation ranks from rational bases")
    for dimension in (2, 3, 4):
        size = dimension**2 - 1
        skew_indices = np.triu_indices(size, 1)
        full_rows = []
        skew_rows = []
        for _ in range(60):
            coordinates = rational_projector_coordinates(dimension, rng)
            for output in coordinates:
                for supplied in coordinates:
                    full_rows.append(np.outer(output, supplied).ravel())
            for supplied, output in combinations(coordinates, 2):
                pairing = np.outer(output, supplied)
                skew_rows.append((pairing - pairing.T)[skew_indices])
        full_rank = rank_modulo_prime(full_rows)
        skew_rank = rank_modulo_prime(skew_rows)
        assert full_rank == size**2 - size
        assert skew_rank == size * (size - 1) // 2 - size
        print(f"  d={dimension}  full rank {full_rank}  skew rank {skew_rank}")


def common_log_polynomial(left, right, contour_samples=128):
    """Log coefficients in shifted powers of either channel, from one contour."""
    dimension = left.shape[0]
    identity = np.eye(dimension)
    eigenvalues = np.concatenate(
        [np.linalg.eigvals(left - identity), np.linalg.eigvals(right - identity)]
    )
    monic = np.poly(eigenvalues)
    coefficients = np.zeros(2 * dimension, dtype=complex)
    circle = 0.5 * np.exp(2j * np.pi * np.arange(contour_samples) / contour_samples)
    for point in circle:
        # (p(z)-p(x))/(z-x) has Horner partial sums as its x coefficients.
        numerator = np.cumsum(monic[:-1] * point ** -np.arange(2 * dimension))
        numerator *= point ** np.arange(2 * dimension)
        denominator = np.prod(point - eigenvalues)
        coefficients += point * np.log1p(point) * numerator[::-1] / denominator
    coefficients /= contour_samples
    assert np.linalg.norm(coefficients.imag) < ATOL
    return coefficients.real


def ordinary_power_coefficients(shifted):
    return np.array(
        [
            sum(
                shifted[k] * comb(k, j) * (-1) ** (k - j)
                for k in range(j, len(shifted))
            )
            for j in range(len(shifted))
        ]
    )


def apply_polynomial(coefficients, operator):
    identity = np.eye(operator.shape[0])
    result = np.zeros_like(operator)
    for coefficient in coefficients[::-1]:
        result = operator @ result + coefficient * identity
    return result


def verify_fixed_grid(operators, derivations, dissipator, coherent, rng):
    dimension = 3
    size = dimension**2 - 1
    delay = 0.03
    observables = [
        (operators.conj().T @ basis_projectors(dimension, rng)).real
        for _ in range(30)
    ]

    def readout(operator):
        return np.concatenate(
            [(basis.T @ operator @ basis).ravel() for basis in observables]
        )

    def real_traceless(operator):
        restricted = operators.conj().T @ operator @ operators
        assert np.linalg.norm(restricted.imag) < ATOL
        return restricted.real

    _, _, alias = qutrit_alias(dissipator, coherent, delay, epsilon=0.25)
    sample = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    sample /= 2 * np.linalg.norm(sample)
    rotation = hamiltonian_action(sample + sample.conj().T, dimension)
    shift = np.roll(np.eye(dimension), 1, axis=0)
    directed_cycle = superoperator(
        lambda matrix: shift @ matrix @ shift.T - matrix, dimension
    )
    generators = [
        (dissipator, alias),
        (dissipator + rotation, dissipator + rotation @ rotation / 3),
        (dissipator + rotation, dissipator + rotation + directed_cycle / 5),
    ]
    left_inverse_norm = observation_inverse_norm(observables, size)

    print(f"Common logarithm on a fixed grid of {2 * size - 1} positive delays")
    for index, (left, right) in enumerate(generators, start=1):
        left = real_traceless(left)
        right = real_traceless(right)
        left_step = expm(delay * left)
        right_step = expm(delay * right)
        identity = np.eye(size)
        assert np.linalg.norm(left_step - identity, ord=2) <= 0.25
        assert np.linalg.norm(right_step - identity, ord=2) <= 0.25
        shifted = common_log_polynomial(left_step, right_step)
        error = max(
            np.linalg.norm(
                apply_polynomial(shifted, left_step - identity) - delay * left
            ),
            np.linalg.norm(
                apply_polynomial(shifted, right_step - identity) - delay * right
            ),
        )
        assert error < ATOL

        ordinary = ordinary_power_coefficients(shifted)
        observed_differences = np.stack(
            [
                readout(expm(j * delay * left) - expm(j * delay * right))
                for j in range(1, len(ordinary))
            ]
        )
        rate_difference = readout(delay * (left - right))
        reconstructed = ordinary[1:] @ observed_differences
        observed_residual = np.linalg.norm(reconstructed - rate_difference)
        assert observed_residual < ATOL
        worst_observation_gap = np.max(np.abs(observed_differences))
        quotient_gap = np.linalg.norm(skew_quotient(left - right, derivations))
        maximum_rate_bound = (
            left_inverse_norm
            * np.linalg.norm(ordinary[1:], ord=1)
            * np.sqrt(observed_differences.shape[1])
            * worst_observation_gap
            / delay
        )
        assert quotient_gap <= maximum_rate_bound + ATOL
        print(
            f"  pair {index}  log residual {error:.2e}"
            f"  observed rate residual {observed_residual:.2e}"
            f"  max observed gap {worst_observation_gap:.2e}"
            f"  quotient gap {quotient_gap:.2e}"
        )


def observation_inverse_norm(observables, size):
    rows = np.stack(
        [
            np.outer(output, supplied).ravel()
            for basis in observables
            for output in basis.T
            for supplied in basis.T
        ]
    )
    singular_values = np.linalg.svd(rows, compute_uv=False)
    rank = np.count_nonzero(singular_values > ATOL)
    assert rank == size**2 - size
    return 1 / singular_values[rank - 1]


def main():
    rng = np.random.default_rng(7171)
    operators, derivations, dissipator, coherent = verify_alias(rng)
    verify_two_delay_alias()
    verify_observation_ranks(rng)
    verify_fixed_grid(operators, derivations, dissipator, coherent, rng)
    verify_arbitrary_delay_alias(rng)
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
