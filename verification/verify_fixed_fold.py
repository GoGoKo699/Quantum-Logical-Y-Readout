#!/usr/bin/env python3
"""Verify signed Pauli constraints and bounded faces for the period-four readout.

Mask bits list the horizontal reports in row and block order first, followed by
the extra XX reports in row and block order. Python 3.10 or newer is required.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import pairwise


def multiply(left, right):
    """Represent a Pauli as i**phase X**x Z**z using binary masks."""
    x_left, z_left, phase_left = left
    x_right, z_right, phase_right = right
    phase = phase_left + phase_right + 2 * (z_left & x_right).bit_count()
    return x_left ^ x_right, z_left ^ z_right, phase % 4


def product(paulis):
    result = (0, 0, 0)
    for pauli in paulis:
        result = multiply(result, pauli)
    return result


def site(d, row, col):
    return 1 << (row * d + col)


def patch_stabilizers(d):
    for row in range(d - 1):
        for col in range(d - 1):
            support = sum(site(d, row + dr, col + dc)
                          for dr in (0, 1) for dc in (0, 1))
            if (row + col) % 2 == 0:
                yield support, 0, 0
            else:
                yield 0, support, 0
    for edge in range(d - 1):
        x_col = d - 1 if edge % 2 == 0 else 0
        z_row = 0 if edge % 2 == 0 else d - 1
        yield site(d, edge, x_col) | site(d, edge + 1, x_col), 0, 0
        yield 0, site(d, z_row, edge) | site(d, z_row, edge + 1), 0


def pivots(paulis, n):
    basis = {}
    for pauli in paulis:
        residue = reduce_pauli(pauli, basis, n)
        x, z, _ = residue
        mask = x | (z << n)
        if mask:
            basis[mask.bit_length() - 1] = residue
    return basis


def reduce_pauli(pauli, basis, n):
    x, z, _ = pauli
    mask = x | (z << n)
    while mask:
        index = mask.bit_length() - 1
        if index not in basis:
            break
        pauli = multiply(pauli, basis[index])
        x, z, _ = pauli
        mask = x | (z << n)
    return pauli


def unsigned_rank(paulis, n):
    return len(pivots(paulis, n))


def pullback_z(d, row, col):
    # The transpose CZ layer followed by H has Z output pullback X Z.
    # On a diagonal site apply S† then H, so the Z pullback is Y.
    return site(d, row, col), site(d, col, row), int(row == col)


def readout_blocks(d, row):
    starts = set()
    if row < d - 1:
        starts = set(range((row - 1) % 4, d - 1, 4))
    col = 0
    while col < d:
        end = col + (2 if col in starts else 1)
        yield col, end
        col = end


def check_patch(d):
    n = d * d
    stabilizers = list(patch_stabilizers(d))
    basis = pivots(stabilizers, n)
    assert len(basis) == n - 1
    x_logical = sum(site(d, 0, col) for col in range(d))
    z_logical = sum(site(d, row, 0) for row in range(d))
    y_logical = (x_logical, z_logical, 1)
    blocks = [list(readout_blocks(d, row)) for row in range(d)]
    horizontal = [{(start, end): product(pullback_z(d, row, col)
                                         for col in range(start, end))
                   for start, end in row_blocks}
                  for row, row_blocks in enumerate(blocks)]
    measured = [pauli for row in horizontal for pauli in row.values()]
    bits = {}
    row_masks = []
    for row, row_blocks in enumerate(blocks):
        row_mask = 0
        for block in row_blocks:
            bits[row, block] = len(bits)
            row_mask |= 1 << bits[row, block]
        row_masks.append(row_mask)
    check_masks = [row_masks[0] ^ row_mask for row_mask in row_masks[1:]]
    fixed_signs = Counter()
    for row in horizontal:
        row_value = product(row.values())
        sign = reduce_pauli(multiply(row_value, y_logical), basis, n)
        assert sign == (0, 0, 0)
    rungs = [[] for _ in range(d - 1)]
    for row, row_blocks in enumerate(blocks):
        for start, end in row_blocks:
            if end - start == 1:
                continue
            # Folded X pulls back to on-site Z, including on the diagonal.
            report = (0, site(d, row, start) | site(d, row, start + 1), 0)
            check_mask = 1 << len(measured)
            measured.append(report)
            cut = row + 1
            rungs[start].append(cut)
            paulis = [report]
            for crossed_row in (start, start + 1):
                for left, right in horizontal[crossed_row]:
                    assert not left < cut < right
                    if left >= cut:
                        paulis.append(horizontal[crossed_row][left, right])
                        check_mask |= 1 << bits[crossed_row, (left, right)]
            check = reduce_pauli(product(paulis), basis, n)
            assert check[:2] == (0, 0) and check[2] in (0, 2)
            fixed_signs[check[2]] += 1
            check_masks.append(check_mask)
    assert len(measured) == n and unsigned_rank(measured, n) == n
    assert fixed_signs[0] == ((d - 1) // 2) ** 2
    assert not fixed_signs[2], "A claimed positive rung sign did not verify"
    measured_stabilizer_rank = 2 * n - 1 - unsigned_rank(measured + stabilizers, n)
    assert measured_stabilizer_rank == d - 1 + sum(fixed_signs.values())
    assert (n - measured_stabilizer_rank - 1
            == sum(len(row) - 1 for row in blocks))
    dual_degree = 0
    for row, cuts in enumerate(rungs):
        cuts.sort()
        for left, right in pairwise([0, *cuts, d]):
            face_length = 2
            for boundary_row in (row, row + 1):
                face_length += sum(left <= start and end <= right
                                   for start, end in blocks[boundary_row])
            dual_degree = max(dual_degree, face_length)
            assert right - left <= 4
            assert face_length <= 10
    return measured_stabilizer_rank, fixed_signs[2], dual_degree, check_masks, row_masks[0]


def exact_success(n, checks, label, noise):
    """Use the BSC syndrome law to compute exact equal-prior MAP success."""
    weights = [0] * (1 << (len(checks) + 1))
    weights[0] = 1
    no_flip = noise.denominator - noise.numerator
    for bit in range(n):
        column = sum(((mask >> bit) & 1) << i
                     for i, mask in enumerate([label, *checks]))
        weights = [no_flip * weights[i] + noise.numerator * weights[i ^ column]
                   for i in range(len(weights))]
    return Fraction(sum(max(weights[i], weights[i + 1])
                        for i in range(0, len(weights), 2)),
                    noise.denominator ** n)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sizes", type=int, nargs="*", default=[3, 5, 7, 9, 13, 21, 31])
    parser.add_argument("--noise", type=Fraction,
                        help="compute exact MAP success at p for sizes up to 7")
    parser.add_argument("--check-masks", action="store_true",
                        help="print the check and logical masks as hexadecimal integers")
    args = parser.parse_args()
    if args.noise is not None and not 0 <= args.noise < Fraction(1, 2):
        parser.error("noise must be between zero and one half")
    for d in args.sizes:
        if d < 3 or d % 2 == 0:
            parser.error("patch sizes must be odd and at least three")
        rank, negative, dual_degree, checks, label = check_patch(d)
        print(f"d={d}: check rank {rank}, sign reversals {negative}, "
              f"maximum internal dual degree {dual_degree}")
        if args.check_masks:
            print("  checks:", " ".join(map(hex, checks)))
            print("  logical:", hex(label))
        if args.noise is not None and d <= 7:
            success = exact_success(d * d, checks, label, args.noise)
            print(f"  exact MAP success at p={args.noise}: {float(success):.12f}")


if __name__ == "__main__":
    main()
