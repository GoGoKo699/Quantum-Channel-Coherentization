#!/usr/bin/env python3
"""Deterministic finite checks for the precision and time arguments."""

from math import ceil, comb, floor, log, pi, sqrt

import numpy as np
from scipy.linalg import expm, sqrtm


TOLERANCE = 5e-11


def density(vector):
    return np.outer(vector, vector.conj())


def trace_norm(matrix):
    return float(np.linalg.svd(matrix, compute_uv=False).sum())


def hermitian_lift(matrix):
    zero = np.zeros_like(matrix)
    return np.block([[zero, matrix], [matrix.conj().T, zero]])


def dephasing_liouville(dimension, probability):
    signs = np.ones(dimension)
    signs[1] = -1
    return (1 - probability) * np.eye(dimension**2) + probability * np.kron(
        np.diag(signs), np.diag(signs)
    )


def binomial_probabilities(trials, probability):
    return np.array([
        comb(trials, count) * probability**count * (1 - probability)**(trials - count)
        for count in range(trials + 1)
    ])


def exact_block(matrix):
    values, vectors = np.linalg.eigh(matrix)
    root = (vectors * np.sqrt(1 - values**2)) @ vectors.conj().T
    return np.block([[matrix, root], [root, -matrix]])


def check_dephasing_and_information():
    checks = 0
    for dimension in (2, 3):
        data = np.eye(dimension**2)[:, 1]
        initial = np.kron([1, 0], data)
        for error, time in ((0.005, 0.2), (0.025, 1.0), (0.025, -3.0)):
            steps = floor(1 / (4 * error))
            separation = pi / (4 * steps * abs(time))
            assert 0 < separation <= 0.25
            outputs = []
            for rate in (0.5, 0.5 + separation):
                lift = hermitian_lift(dephasing_liouville(dimension, rate))
                output = np.linalg.matrix_power(expm(-1j * time * lift), steps) @ initial
                outputs.append(output)
            assert abs(np.vdot(*outputs)) < TOLERANCE
            checks += 1

    for trials in (1, 5, 32, 128):
        for separation in (0.01, 0.08, 0.25):
            left = binomial_probabilities(trials, 0.5)
            right = binomial_probabilities(trials, 0.5 + separation)
            entropy = np.dot(left, np.log(left / right))
            assert abs(entropy + trials * log(1 - 4 * separation**2) / 2) < TOLERANCE
            assert np.abs(left - right).sum() <= 4 / sqrt(3) * sqrt(trials) * separation
            checks += 1
    return checks


def random_unitary(dimension, rng):
    entries = rng.normal(size=(dimension, dimension))
    entries = entries + 1j * rng.normal(size=entries.shape)
    q, r = np.linalg.qr(entries)
    phases = np.diag(r)
    return q * phases / abs(phases)


def check_block_completions(rng):
    checks = 0
    for dimension in (2, 3):
        size = 2 * dimension**2
        identity = np.eye(size)
        zero = np.zeros_like(identity)
        for separation in (0.01, 0.1, 0.25):
            completions = []
            for rate in (0.5, 0.5 + separation):
                matrix = hermitian_lift(dephasing_liouville(dimension, rate)) / pi
                left = np.block([[identity, zero], [zero, random_unitary(size, rng)]])
                right = np.block([[identity, zero], [zero, random_unitary(size, rng)]])
                completion = left @ exact_block(matrix) @ right
                assert np.linalg.norm(completion[:size, :size] - matrix) < TOLERANCE
                assert np.linalg.norm(completion.conj().T @ completion - np.eye(2 * size)) < TOLERANCE
                completions.append(completion)
            relative = completions[0].conj().T @ completions[1]
            values, vectors = np.linalg.eig(relative)
            first, second = np.unravel_index(
                abs(values[:, None] - values).argmax(), (2 * size, 2 * size)
            )
            angle = abs(np.angle(values[second] / values[first]))
            assert angle >= 2 * separation / pi - TOLERANCE
            steps = ceil(pi / (2 * angle))
            assert steps <= pi**2 / (4 * separation) + 1
            initial = (vectors[:, first] + vectors[:, second]) / sqrt(2)
            output = np.linalg.matrix_power(relative, steps) @ initial
            assert trace_norm(density(initial) - density(output)) >= sqrt(2) - TOLERANCE
            checks += 1
    return checks


def check_calibration(rng):
    # In dimension four, computational vectors and four-phase flat vectors
    # give a finite version of the same projective second moment as Haar.
    dimension = 4
    vectors = [*np.eye(dimension, dtype=complex)]
    for first in range(4):
        for second in range(4):
            for third in range(4):
                vectors.append(np.array([1, 1j**first, 1j**second, 1j**third]) / 2)
    weights = np.array([1 / 20] * dimension + [1 / 80] * (len(vectors) - dimension))
    projectors = [density(vector) for vector in vectors]
    swap = np.eye(dimension**2).reshape(
        dimension, dimension, dimension, dimension
    ).transpose(1, 0, 2, 3).reshape(dimension**2, dimension**2)
    moment = sum(weight * np.kron(proj, proj) for weight, proj in zip(weights, projectors))
    assert np.linalg.norm(moment - (np.eye(dimension**2) + swap) / 20) < TOLERANCE

    random_gate = random_unitary(2, rng)
    entangled = np.eye(2).ravel() / sqrt(2)
    rotated = (random_gate @ np.eye(2)).ravel() / sqrt(2)
    choi = (density(entangled) + 2 * density(rotated)) / 3
    probabilities = np.array([
        weight * dimension * np.trace(proj @ choi).real
        for weight, proj in zip(weights, projectors)
    ])
    assert abs(probabilities.sum() - 1) < TOLERANCE
    estimates = [5 * proj - np.eye(dimension) for proj in projectors]
    mean_estimate = sum(weight * estimate for weight, estimate in zip(probabilities, estimates))
    assert np.linalg.norm(mean_estimate - choi) < TOLERANCE
    assert max(np.linalg.norm(estimate, "fro")**2 for estimate in estimates) <= 19 + TOLERANCE

    # Exact binomial averaging for a dephasing-channel calibration. Use only
    # the known two-dimensional lift sector to isolate its precision behavior.
    def sector_completion(probability):
        matrix = (1 - 2 * probability) * np.array([[0, 1], [1, 0]]) / pi
        return exact_block(matrix)

    rate = 0.37
    initial = np.eye(4)[:, 0]
    target = density(sector_completion(rate) @ initial)
    scaled_errors = []
    for copies in (16, 32, 64, 128, 256):
        average = sum(
            probability * density(sector_completion(count / copies) @ initial)
            for count, probability in enumerate(binomial_probabilities(copies, rate))
        )
        scaled_errors.append(copies * trace_norm(average - target))
    assert max(scaled_errors) / min(scaled_errors) < 1.1
    return 9


def check_program_bound(rng):
    checks = 0
    for dimension in (2, 3, 5):
        gates = [random_unitary(dimension, rng) for _ in range(2)]
        actions = [np.kron(gate, gate.conj()) for gate in gates]
        for separation in (0.01, 0.08, 0.25):
            rho = np.array([[0.5, 0.1j], [-0.1j, 0.5]])
            sigma = np.array([[0.5 + separation, 0.15], [0.15, 0.5 - separation]])
            root = sqrtm(rho).astype(complex)
            amplitude = np.sqrt(np.maximum(np.linalg.eigvalsh(root @ sigma @ root), 0)).sum()
            program_bound = 2 * sqrt(2 - 2 * amplitude)
            first = sum(rho[j, j].real * action for j, action in enumerate(actions))
            second = sum(sigma[j, j].real * action for j, action in enumerate(actions))
            assert np.linalg.norm(first - second, 2) <= program_bound + TOLERANCE
            checks += 1

    dimension = 8
    separation = 0.1
    reset_difference = sqrt(dimension) * sqrt(2) * separation
    overlap = (sqrt(0.5 * (0.5 + separation)) + sqrt(0.5 * (0.5 - separation)))
    assert reset_difference > 2 * sqrt(2 - 2 * overlap)
    return checks + 1


def main():
    rng = np.random.default_rng(20261201)
    results = {
        "dephasing phases and product information": check_dephasing_and_information(),
        "complete-unitary witnesses": check_block_completions(rng),
        "calibration diagnostics": check_calibration(rng),
        "program sensitivity and nonunital control": check_program_bound(rng),
    }
    for label, count in results.items():
        print(f"{label}: {count} passed")


if __name__ == "__main__":
    main()
