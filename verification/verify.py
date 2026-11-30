#!/usr/bin/env python3
"""Finite symplectic checks for destructive logical-Y readout."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations
from typing import Iterable


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def parity(bits: int) -> int:
    return bits.bit_count() % 2


def selected(bits: int) -> Iterable[int]:
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def mask(indices: Iterable[int]) -> int:
    result = 0
    for index in indices:
        result |= 1 << index
    return result


def echelon(vectors: Iterable[int]) -> dict[int, int]:
    """Return a binary row basis indexed by the leading-bit position."""
    rows: dict[int, int] = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in rows:
                rows[pivot] = vector
                break
            vector ^= rows[pivot]
    return rows


def kernel(equations: Iterable[int], width: int) -> tuple[int, ...]:
    rows = sorted(echelon(equations).items())
    pivots = {pivot for pivot, _ in rows}
    basis = []
    for free in range(width):
        if free in pivots:
            continue
        vector = 1 << free
        for pivot, row in rows:
            vector |= parity(vector & row) << pivot
        basis.append(vector)
    return tuple(basis)


@dataclass(frozen=True)
class Pauli:
    """The operator i**phase X**x Z**z, with binary support masks."""

    x: int = 0
    z: int = 0
    phase: int = 0

    def __mul__(self, other: Pauli) -> Pauli:
        phase = (self.phase + other.phase + 2 * parity(self.z & other.x)) % 4
        return Pauli(self.x ^ other.x, self.z ^ other.z, phase)

    def commutation(self, other: Pauli) -> int:
        return parity((self.x & other.z) ^ (self.z & other.x))

    def heisenberg_h(self, site: int) -> Pauli:
        bit = 1 << site
        swap = (self.x ^ self.z) & bit
        phase = (self.phase + 2 * bool(self.x & self.z & bit)) % 4
        return Pauli(self.x ^ swap, self.z ^ swap, phase)

    def heisenberg_cnot(self, control: int, target: int) -> Pauli:
        # In X-before-Z coordinates a CNOT maps each axis linearly, with no sign.
        x = self.x ^ (((self.x >> control) & 1) << target)
        z = self.z ^ (((self.z >> target) & 1) << control)
        return Pauli(x, z, self.phase)


def product(operators: Iterable[Pauli]) -> Pauli:
    result = Pauli()
    for operator in operators:
        result = result * operator
    return result


@dataclass(frozen=True)
class Patch:
    distance: int
    stabilizers: tuple[Pauli, ...]
    logical_x: Pauli
    logical_z: Pauli

    @property
    def width(self) -> int:
        return self.distance**2

    def site(self, row: int, column: int) -> int:
        return row * self.distance + column

    def x_row(self, row: int) -> Pauli:
        return Pauli(x=mask(self.site(row, col) for col in range(self.distance)))


def rotated_patch(distance: int) -> Patch:
    def support(*sites: tuple[int, int]) -> int:
        return mask(row * distance + col for row, col in sites)

    checks = []
    for row in range(distance - 1):
        for col in range(distance - 1):
            square = support((row, col), (row + 1, col), (row, col + 1), (row + 1, col + 1))
            axis = Pauli(x=square) if (row + col) % 2 == 0 else Pauli(z=square)
            checks.append(axis)

    for row in range(distance - 1):
        col = 0 if row % 2 else distance - 1
        checks.append(Pauli(x=support((row, col), (row + 1, col))))
    for col in range(distance - 1):
        row = 0 if col % 2 == 0 else distance - 1
        checks.append(Pauli(z=support((row, col), (row, col + 1))))

    logical_x = Pauli(x=support(*[(0, col) for col in range(distance)]))
    logical_z = Pauli(z=support(*[(row, 0) for row in range(distance)]))
    patch = Patch(distance, tuple(checks), logical_x, logical_z)
    require(len(echelon(check.x | (check.z << patch.width) for check in checks)) == patch.width - 1,
            "code must have exactly one logical qubit")
    require(all(not a.commutation(b) for a, b in combinations(checks, 2)), "checks must commute")
    require(logical_x.commutation(logical_z) == 1, "logical X and Z must anticommute")
    require(all(not check.commutation(logical) for check in checks for logical in (logical_x, logical_z)),
            "reference logical axes must commute with the checks")
    return patch


class Readout:
    def __init__(self) -> None:
        self.axes: list[Pauli] = []
        self.bell_blocks: dict[tuple[int, int], int] = {}
        self.singletons: dict[int, int] = {}
        self.occupied: set[int] = set()

    def add_single(self, site: int, x: bool, z: bool) -> int:
        require(site not in self.occupied, "readout gates must be disjoint")
        self.occupied.add(site)
        outcome = 1 << len(self.axes)
        self.axes.append(Pauli((1 << site) if x else 0, (1 << site) if z else 0, int(x and z)))
        self.singletons[site] = outcome
        return outcome

    def add_bell(self, first: int, second: int) -> tuple[int, int]:
        require(first != second and not self.occupied.intersection((first, second)),
                "readout gates must be disjoint")
        self.occupied.update((first, second))
        first_bit = 1 << len(self.axes)
        second_bit = first_bit << 1
        self.bell_blocks[first, second] = first_bit | second_bit
        for site in (first, second):
            axis = Pauli(z=1 << site).heisenberg_h(first)
            axis = axis.heisenberg_cnot(first, second).heisenberg_h(second)
            self.axes.append(axis)
        require(self.axes[-2:] == [Pauli(1 << first, 1 << second), Pauli(1 << second, 1 << first)],
                "the Bell Clifford has the wrong pullbacks")
        return first_bit, second_bit

    @property
    def one_location_flips(self) -> tuple[int, ...]:
        return tuple(1 << index for index in range(len(self.axes))) + tuple(self.bell_blocks.values())

    def pauli(self, record: int) -> Pauli:
        return product(self.axes[index] for index in selected(record))

    def flips_from(self, operator: Pauli) -> int:
        return mask(index for index, axis in enumerate(self.axes) if axis.commutation(operator))


@dataclass(frozen=True)
class Cosets:
    # Each equation includes the parity mask and the expected sign bit for each Y label.
    equations: tuple[tuple[int, int, int], ...]

    def accepts(self, outcome: int, logical_bit: int) -> bool:
        return all(parity(record & outcome) == (minus if logical_bit else plus)
                   for record, plus, minus in self.equations)

    def flips_label(self, error: int) -> bool:
        return all(parity(record & error) == (plus ^ minus) for record, plus, minus in self.equations)

    def example(self, logical_bit: int) -> int:
        # Carry constants in bit zero to keep the pivot on a variable.
        rows = echelon((row << 1) | (minus if logical_bit else plus)
                       for row, plus, minus in self.equations)
        require(0 not in rows, "inconsistent affine support")
        value = 0
        for pivot, row in sorted(rows.items()):
            value |= parity(row & (value | 1)) << pivot
        return value >> 1


def ideal_cosets(patch: Patch, readout: Readout) -> Cosets:
    axes = readout.axes
    require(all(not a.commutation(b) for a, b in combinations(axes, 2)), "readout axes must commute")
    require(len(echelon(a.x | (a.z << patch.width) for a in axes)) == len(axes),
            "readout axes must be independent")
    commute_with_checks = (
        mask(index for index, axis in enumerate(axes) if check.commutation(axis))
        for check in patch.stabilizers
    )
    compatible = kernel(commute_with_checks, len(axes))

    # The generators of either logical-Y eigenstate also specify the sign of
    # each compatible physical measurement product.
    logical_y = Pauli(patch.logical_x.x, patch.logical_z.z, 1)
    source = (*patch.stabilizers, logical_y)
    signed_basis = echelon(
        ((axis.x | (axis.z << patch.width)) << len(source)) | (1 << index)
        for index, axis in enumerate(source)
    )
    support = []
    for record in compatible:
        axis = readout.pauli(record)
        physical = (axis.x | (axis.z << patch.width)) << len(source)
        while physical >> len(source):
            pivot = physical.bit_length() - 1
            require(pivot in signed_basis, "readout exposes a logical axis other than Y")
            physical ^= signed_basis[pivot]
        representation = product(source[index] for index in selected(physical))
        require((axis.x, axis.z) == (representation.x, representation.z), "invalid Pauli decomposition")
        phase = (axis.phase - representation.phase) % 4
        require(phase % 2 == 0, "compatible measurement must have a real sign")
        label = (physical >> (len(source) - 1)) & 1
        support.append((record, phase // 2, (phase // 2) ^ label))
    require(any(plus != minus for _, plus, minus in support), "readout does not resolve logical Y")
    return Cosets(tuple(support))


def check_parities(patch: Patch, readout: Readout, reports: list[int], cosets: Cosets) -> None:
    require(sum(report.bit_count() for report in reports) == union_mask(reports).bit_count(),
            "parity reports must use disjoint raw bits")
    plus = cosets.example(0)
    minus = cosets.example(1)
    require(cosets.accepts(plus, 0) and cosets.accepts(minus, 1), "bad coset representatives")
    for report in reports:
        axis = readout.pauli(report)
        require(all(not check.commutation(axis) for check in patch.stabilizers),
                "a parity report changes the syndrome")
        require(axis.commutation(patch.logical_x) and axis.commutation(patch.logical_z),
                "a parity report does not measure logical Y")
        require(parity(report & (plus ^ minus)) == 1, "a parity report misses the logical label")


def union_mask(masks: Iterable[int]) -> int:
    union = 0
    for bits in masks:
        union |= bits
    return union


def corner_readout(patch: Patch, count: int) -> tuple[Readout, list[int]]:
    readout = Readout()
    reports = [0] * count
    for i in range(count):
        reports[i] |= readout.add_single(patch.site(i, i), True, True)
        for j in range(count, patch.distance):
            reports[i] |= readout.add_single(patch.site(i, j), True, False)
            reports[i] |= readout.add_single(patch.site(j, i), False, True)
    for i, j in combinations(range(count), 2):
        a, b = readout.add_bell(patch.site(i, j), patch.site(j, i))
        reports[i] |= a
        reports[j] |= b
    return readout, reports


def verify_corner(patch: Patch, count: int) -> None:
    readout, reports = corner_readout(patch, count)
    cosets = ideal_cosets(patch, readout)
    check_parities(patch, readout, reports, cosets)
    require(len(readout.bell_blocks) == count * (count - 1) // 2, "wrong entangler count")
    require(len(readout.axes) == count * (2 * patch.distance - count), "wrong raw bit count")

    # Disjoint reports give the terminal lower bound. A physical logical X row
    # gives an upper witness that passes every compatible raw parity check.
    terminal_error = readout.flips_from(patch.x_row(0))
    require(terminal_error.bit_count() == count and cosets.flips_label(terminal_error),
            "terminal upper witness does not reach the opposite raw coset")
    # At most two reports can change per location. Pair reports and flip both
    # bits of the corresponding Bell block, with one diagonal if count is odd.
    require(all(sum(parity(report & fault) for report in reports) <= 2
                for fault in readout.one_location_flips), "one location flips more than two parities")
    gate_error = 0
    for i in range(0, count - 1, 2):
        gate_error |= readout.bell_blocks[patch.site(i, i + 1), patch.site(i + 1, i)]
    if count % 2:
        site = patch.site(count - 1, count - 1)
        gate_error |= readout.singletons[site]
    require(gate_error.bit_count() == count and cosets.flips_label(gate_error),
            "gate upper witness does not reach the opposite raw coset")
    if count == patch.distance:
        require(len(cosets.equations) == count, "the full square has extra compatible parities")
    print(f"corner d={patch.distance}, r={count}: terminal distance {count}, "
          f"gate distance {(count + 1) // 2}, {len(cosets.equations) - 1} raw checks")


def verify_one_bell(patch: Patch) -> None:
    readout = Readout()
    a, b = patch.site(1, 2), patch.site(1, 0)
    reports = list(readout.add_bell(a, b))
    logical_x = (
        mask([patch.site(0, 0), patch.site(0, 1),
              *(patch.site(1, j) for j in range(2, patch.distance))]),
        mask([b, *(patch.site(2, j) for j in range(1, patch.distance))]),
    )
    logical_z = (
        patch.logical_z.z,
        mask([patch.site(0, 2), a, *(patch.site(i, 1) for i in range(2, patch.distance))]),
    )
    for index, (x, z) in enumerate(zip(logical_x, logical_z)):
        for site in selected((x | z) & ~mask((a, b))):
            bit = 1 << site
            reports[index] |= readout.add_single(site, bool(x & bit), bool(z & bit))
    readout.add_single(patch.site(1, 1), True, True)
    cosets = ideal_cosets(patch, readout)
    check_parities(patch, readout, reports, cosets)
    require(not any(map(cosets.flips_label, readout.one_location_flips)),
            "an undetectable single-location fault was found")
    fault = readout.flips_from(patch.logical_x)
    require(fault.bit_count() == 2 and cosets.flips_label(fault), "bad two-fault witness")
    print(f"range-two d={patch.distance}: one entangler, terminal and gate distances 2, "
          f"{len(cosets.equations) - 1} raw checks")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--distance", "-d", type=int, help="odd patch distance, at least 3")
    parser.add_argument("--reports", "-r", type=int, help="number of reports in the corner circuit")
    parser.add_argument("--one-bell", action="store_true", help="check only the range-two single-Bell circuit")
    args = parser.parse_args()
    if args.distance is not None and (args.distance < 3 or args.distance % 2 == 0):
        parser.error("--distance must be odd and at least 3")
    if args.reports is not None and (
        args.one_bell or args.distance is None or not 1 <= args.reports <= args.distance
    ):
        parser.error("--reports requires a distance with 1 <= reports <= distance and omits --one-bell")
    distances = [args.distance] if args.distance is not None else [3, 5, 7]
    for distance in distances:
        patch = rotated_patch(distance)
        if not args.one_bell:
            counts = [args.reports] if args.reports is not None else range(1, distance + 1)
            for count in counts:
                verify_corner(patch, count)
        if args.reports is None:
            verify_one_bell(patch)


if __name__ == "__main__":
    main()
