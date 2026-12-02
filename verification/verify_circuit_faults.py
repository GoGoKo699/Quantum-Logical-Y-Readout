#!/usr/bin/env python3
"""Verify Pauli propagation, exact location distance, and finite decoding."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import chain

from verify_fixed_fold import check_patch, readout_blocks, site


def circuit(d):
    """Build the time steps and map each final Z observable to a report bit."""
    sites = [(row, col) for row in range(d) for col in range(d)]
    bell_pairs = []
    horizontal = []
    for row in range(d):
        for left, right in readout_blocks(d, row):
            horizontal.append((row, right - 1))
            if right - left == 2:
                bell_pairs.append(((row, left), (row, left + 1)))
    report_sites = [*horizontal, *(left for left, _ in bell_pairs)]
    assert len(report_sites) == len(set(report_sites)) == d * d
    reports = {coord: 1 << bit for bit, coord in enumerate(report_sites)}
    layers = [
        [("CZ", (row, col), (col, row)) for row, col in sites if row < col]
        + [("S", coord) for coord in sites if coord[0] == coord[1]],
        [("H", coord) for coord in sites],
        [("CNOT", left, right) for left, right in bell_pairs],
        [("H", left) for left, _ in bell_pairs],
    ]
    for layer in layers:
        active = {coord for _, *coordinates in layer for coord in coordinates}
        layer.extend(("idle", coord) for coord in sites if coord not in active)
    return layers, reports, len(horizontal)


def propagate(x, z, later_gates):
    """Conjugate a Pauli through the circuit, ignoring its irrelevant phase."""
    for gate, a, *targets in later_gates:
        if gate == "H" and bool(x & a) != bool(z & a):
            x ^= a
            z ^= a
        elif gate == "S" and x & a:
            z ^= a
        elif gate == "CNOT":
            b = targets[0]
            if x & a:
                x ^= b
            if z & b:
                z ^= a
        elif gate == "CZ":
            b = targets[0]
            if x & a:
                z ^= b
            if x & b:
                z ^= a
    return x


def location_masks(d, layers, reports):
    """List raw report masks for the physical Paulis at each location."""
    compiled = [[(gate, *(site(d, *coord) for coord in coordinates))
                 for gate, *coordinates in layer] for layer in layers]
    report_wires = [(site(d, *coord), bit) for coord, bit in reports.items()]
    for step, layer in enumerate(compiled):
        later = [loc for loc in chain.from_iterable(compiled[step + 1:])
                 if loc[0] != "idle"]
        for gate, *wires in layer:
            masks = [0]
            for wire in wires:
                for pauli in [(wire, 0), (0, wire)]:
                    flips = propagate(*pauli, later)
                    raw = sum(bit for wire_mask, bit in report_wires if flips & wire_mask)
                    masks.extend(mask ^ raw for mask in masks[:])
            yield masks
    for bit in reports.values():
        yield [0, bit]


def check_distance(d, layers, reports, horizontal_count, masks, checks, label):
    """Certify the row lower bound and realize the anti-diagonal witness."""
    max_footprint = 0
    incidence = Counter()
    horizontal = (1 << horizontal_count) - 1
    for location in masks:
        footprint = 0
        for flip_mask in location:
            footprint |= flip_mask
        max_footprint = max(max_footprint, footprint.bit_count())
        assert (footprint & horizontal).bit_count() <= 2
        while footprint:
            bit = footprint & -footprint
            incidence[bit] += 1
            footprint ^= bit
    assert max_footprint <= 4 and max(incidence.values()) <= 7

    selected_sites = {(row, max(d - 2 - row, 0)) for row in range(d)}
    used = 0
    witness = 0
    # Z insertions at selected outputs of each transpose CZ become folded Xs.
    # In location_masks the two generators at each wire are ordered X, Z.
    for (gate, *coordinates), effects in zip(layers[0], masks):
        effect_index = sum(1 << (2 * i + 1) for i, coord in enumerate(coordinates)
                           if coord in selected_sites)
        if effect_index:
            assert gate == "CZ"
            witness ^= effects[effect_index]
            used += 1
    assert used == (d + 1) // 2
    expected = 0
    for row, col in selected_sites:
        end = next(right for left, right in readout_blocks(d, row) if left <= col < right)
        expected |= reports[row, end - 1]
    assert witness == expected and not witness & ~horizontal
    assert all((witness & check).bit_count() % 2 == 0 for check in checks)
    assert (witness & label).bit_count() % 2 == 1
    return used, max_footprint, max(incidence.values())


def exact_failure(masks, checks, label, noise):
    """Convolve independent physical faults in the exact logical/syndrome space."""
    checks = [label, *checks]
    weights = [0] * (1 << len(checks))
    weights[0] = 1
    denominator = 1
    for effects in masks:
        projected = Counter(sum(((mask & check).bit_count() % 2) << i
                                for i, check in enumerate(checks))
                            for mask in effects[1:])
        alternatives = len(effects) - 1
        counts = {mask: count * noise.numerator for mask, count in projected.items()}
        counts[0] = counts.get(0, 0) + alternatives * (noise.denominator - noise.numerator)
        self_weight = counts.pop(0)
        updated = [self_weight * weight for weight in weights]
        for mask, count in counts.items():
            updated = [value + count * weights[i ^ mask] for i, value in enumerate(updated)]
        weights = updated
        denominator *= alternatives * noise.denominator
    assert sum(weights) == denominator
    failure = sum(min(weights[i], weights[i + 1]) for i in range(0, len(weights), 2))
    return Fraction(failure, denominator)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sizes", type=int, nargs="*", default=[3, 5, 7, 9])
    parser.add_argument("--noise", type=Fraction,
                        help="compute exact MAP failure for independent fault probability p at d <= 7")
    args = parser.parse_args()
    if any(d < 3 or d % 2 == 0 for d in args.sizes):
        parser.error("patch sizes must be odd and at least three")
    if args.noise is not None and not 0 <= args.noise <= 1:
        parser.error("noise must be between zero and one")
    for d in args.sizes:
        _, _, _, checks, label = check_patch(d)
        layers, reports, horizontal_count = circuit(d)
        masks = list(location_masks(d, layers, reports))
        distance, footprint, incidence = check_distance(
            d, layers, reports, horizontal_count, masks, checks, label)
        print(f"d={d}: location distance {distance}, maximum fault footprint {footprint}, "
              f"maximum report incidence {incidence}", flush=True)
        if args.noise is not None and d <= 7:
            failure = exact_failure(masks, checks, label, args.noise)
            print(f"  exact MAP failure at p={args.noise}: {float(failure):.12g}", flush=True)


if __name__ == "__main__":
    main()
