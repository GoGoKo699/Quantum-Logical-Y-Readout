#!/usr/bin/env python3
"""Run finite checks of the full-record locality bounds for logical Y readout."""

from itertools import permutations, product
from random import Random

from verify import Pauli, Patch, echelon, mask, require, rotated_patch


SiteAxes = tuple[Pauli, Pauli, Pauli]


def site_axes(site: int) -> SiteAxes:
    bit = 1 << site
    return Pauli(x=bit), Pauli(x=bit, z=bit, phase=1), Pauli(z=bit)


def check_readout(patch: Patch, axes: tuple[Pauli, ...], allowed_flips: tuple[int, ...]) -> bool:
    """Return whether the record resolves Y and check for a permitted logical flip."""
    def syndrome(operator: Pauli) -> int:
        return mask(index for index, axis in enumerate(axes) if operator.commutation(axis))

    logical_y = Pauli(patch.logical_x.x, patch.logical_z.z, 1)
    # Compatible Y and stabilizer products are the kernel of these rows. A raw
    # bit change has the desired action exactly when its difference from the
    # syndrome of logical X annihilates that kernel.
    rows = echelon(syndrome(operator) for operator in (*patch.stabilizers, logical_y))
    basis = sorted(rows.items(), reverse=True)

    def reduce(vector: int) -> int:
        for pivot, row in basis:
            if vector & (1 << pivot):
                vector ^= row
        return vector

    target = reduce(syndrome(patch.logical_x))
    if target == 0:
        return False
    require(any(reduce(flip) == target for flip in allowed_flips),
            f"no allowed logical flip at distance {patch.distance} for {axes}")
    return True


def check_product_bases() -> None:
    patch = rotated_patch(3)
    axes = tuple(site_axes(site) for site in range(patch.width))
    bit_flips = tuple(1 << site for site in range(patch.width))
    exact = sum(check_readout(patch, pattern, bit_flips) for pattern in product(*axes))
    require(exact == 4801, "unexpected exact-Y count in exhaustive product-basis check")
    print(f"d=3 product bases: {3**patch.width:,} patterns, {exact:,} exact Y; all at terminal distance one")


def check_pair_layers(distance: int, trials: int, rng: Random) -> None:
    patch = rotated_patch(distance)
    axes_at = tuple(site_axes(site) for site in range(patch.width))
    nearest_neighbors = []
    for row in range(distance):
        for col in range(distance):
            site = patch.site(row, col)
            if row + 1 < distance:
                nearest_neighbors.append((site, patch.site(row + 1, col)))
            if col + 1 < distance:
                nearest_neighbors.append((site, patch.site(row, col + 1)))

    correspondences = tuple(permutations(range(3)))
    exact = 0
    for _ in range(trials):
        rng.shuffle(nearest_neighbors)
        occupied = set()
        reports = []
        one_location_flips = []
        for first, second in nearest_neighbors:
            if first in occupied or second in occupied or rng.random() < 0.4:
                continue
            occupied.update((first, second))
            if rng.random() < 0.25:
                first_axis = rng.choice(axes_at[first])
                second_axis = rng.choice(axes_at[second])
            else:
                correspondence = rng.choice(correspondences)
                first_axis = axes_at[first][0] * axes_at[second][correspondence[0]]
                second_axis = axes_at[first][2] * axes_at[second][correspondence[2]]

            start = len(reports)
            reports.extend(rng.sample((first_axis, second_axis, first_axis * second_axis), 2))
            one_location_flips.extend((1 << start, 2 << start, 3 << start))

        for site in range(patch.width):
            if site not in occupied:
                one_location_flips.append(1 << len(reports))
                reports.append(rng.choice(axes_at[site]))

        exact += check_readout(patch, tuple(reports), tuple(one_location_flips))

    require(exact > 0, f"no exact-Y instances sampled at distance {distance}")
    print(f"d={distance} nearest-neighbor layers: {trials:,} samples, {exact:,} exact Y; all at fault-location distance one")


def main() -> None:
    check_product_bases()
    rng = Random(6833)
    for distance, trials in ((3, 9000), (5, 4000), (7, 500)):
        check_pair_layers(distance, trials, rng)


if __name__ == "__main__":
    main()
