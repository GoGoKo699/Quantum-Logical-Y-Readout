# Verify the readout circuits

Run the verifier with Python 3.10 or later. It uses the standard library.

```sh
python3 verification/verify.py
python3 verification/verify.py --distance 17 --reports 16
python3 verification/verify.py --distance 17 --one-bell
```

The default run checks every corner-circuit report count for patch distances 3, 5, and 7. It also checks the range-two single-Bell circuit on each patch. With only `--distance`, it checks both families and all corner-circuit report counts at that patch distance.

For each circuit, the verifier builds the rotated patch checks and conjugates terminal measurements through the Bell circuit. Binary elimination finds every measured Pauli product that commutes with the patch checks. Signed Pauli multiplication then expresses each compatible product as a stabilizer or a stabilizer times logical $`\bar{Y}`$. This gives the exact affine support of the ideal raw records for each logical eigenvalue.

For the corner circuit, disjoint measured parities certify the distance lower bounds. The verifier checks terminal and gate fault masks attaining those bounds against the complete compatible check system. For the single-Bell circuit, it checks every possible single-location flip pattern and exhibits an undetectable error at two locations. The calculation uses binary linear algebra and explicit witnesses, so it does not enumerate all raw records or all multigate fault patterns.

These are finite checks of the [readout construction](../science/readout.md). The separate [locality proof](../science/locality.md) addresses all fixed product-Pauli patterns, and the [routing analysis](../science/routing.md) covers the locality and fault cost of moving data on a planar device.

## Finite locality checks

Run `python3 -B verification/check_locality.py` to exhaust all 19,683 fixed product-Pauli patterns at patch distance three and sample seeded nearest-neighbor Clifford layers at patch distances three, five and seven. The checker identifies exact logical Y measurements by binary linear algebra and tests for an undetected flip within a single location.

## Staggered row circuit

Run `python3 verification/verify_fixed_fold.py` from the repository root. The verifier checks the signed row and cross-row relations against the original stabilizer generators, the rank of compatible checks, and the graph face sizes. The optional `--check-masks` prints the finite check matrices. The optional `--noise 1/10` evaluates exact maximum-likelihood success on supported small instances in the period-four family. The [graph argument](../science/staggered-row-readout.md) establishes the threshold for unbounded width.
