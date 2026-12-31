# Quantum Logical Y Readout

**How do the number and reach of two-qubit gates change the reliability of a final logical $`Y`$ measurement?** The input is an ideal encoded qubit in an odd rotated surface-code patch. A fixed Clifford circuit and one final round of Pauli measurements return the logical $`Y`$ sign.

Whenever fixed single-qubit Pauli measurements give an exact logical Y readout, one flipped output bit can turn a valid record for one logical result into a valid record for the other. Even a layer of disjoint nearest-neighbor Clifford gates leaves a one-location ambiguity when a gate fault can affect both its outputs. The [planar proof](science/locality.md) holds for any decoder of the full record. A single Bell gate spanning two grid edges attains distance two, which is the minimum reach for this one-gate guarantee.

| Terminal circuit | Two-qubit gates | Terminal bit distance | Fault-location distance |
| --- | ---: | ---: | ---: |
| Fixed product-Pauli measurement | 0 | 1 | 1 |
| One layer of disjoint nearest-neighbor Clifford gates | One per selected pair | At most 2 | 1 |
| [One Bell pair at Manhattan distance 2](science/readout.md#a-single-bell-gate-at-location-distance-two) | 1 | 2 | 2 |
| [Corner circuit with $`r`$ reports](science/readout.md#a-one-layer-circuit-with-tunable-distance) | $`r(r-1)/2`$ | $`r`$ | $`\lceil r/2\rceil`$ |
| [Staggered row circuit](science/circuit-faults.md) | $`d(d-1)/2+(d-1)^2/4`$ | $`d`$ | $`(d+1)/2`$ |

The distances count the fewest faults that connect opposite-label ideal records. In the location model, a faulty two-qubit gate may apply a Pauli to both outputs, and a faulty measurement flips one returned bit.

The corner circuit takes $`r`$ rows and columns from the corner of a $`d\times d`$ patch, with $`1\le r\le d`$. Measure $`X\otimes Z`$ and $`Z\otimes X`$ on each transposed pair, $`Y`$ on the diagonal and $`X`$ or $`Z`$ on the remaining string segments. The resulting $`r`$ logical parities use disjoint sets of bits. Direct pair couplers give one entangling layer, zero ancillas and $`r(2d-r)`$ returned bits. The [SWAP schedules](science/routing.md) give the costs on a square grid.

The gate count is optimal for $`r`$ disjoint logical parity reports in one layer. The optimum over all decoders is open. [For this corner circuit](science/noise.md), increasing $`r`$ at a fixed nonzero independent bit-flip rate makes the best possible decision approach a coin flip, even with the full record.

## [Logical Y with weak detectors](science/weak-logical-y.md)

At detector bias η tending to zero with Lη diverging, the optimal depth for success 3/4 has order 1/η. Four single flips defeat the direct diagonal pattern. The [joint analysis](science/weak-logical-y.md) connects this model with [Toric-Logical-Readout](https://github.com/GoGoKo699/Toric-Logical-Readout).

## A threshold from one extra row layer

An added layer of staggered nearest-neighbor Bell blocks links the full transpose fold’s row parities. A planar decoder uses these links to make logical errors exponentially rare at sufficiently small fixed error rates. The [circuit-fault analysis](science/circuit-faults.md) covers correlated Pauli faults at the gate and idle locations and flips at final readout. The exact fault-location distance is $`(d+1)/2`$. With ideal gates, the [report-only threshold proof](science/staggered-row-readout.md) gives an explicit sufficient rate of 0.2%. Both results use an ideal encoded input, direct transpose couplers, zero ancillas, and one final measurement round.

Related work in [Quantum-Parity-Ancilla-Tradeoff](https://github.com/GoGoKo699/Quantum-Parity-Ancilla-Tradeoff) gives the exact depth for measuring a folded row and returning the data with its within-sector coherence preserved. The [instrument comparison](references/RELATED_WORK.md#coherent-parity-on-a-folded-row) explains what the extra Bell report reveals.

## Read the science

- [Scientific account](science/README.md)
- [Patch, circuits, and exact distances](science/readout.md)
- [Why locality limits a single layer](science/locality.md)
- [Routing and fault propagation](science/routing.md)
- [Independent readout noise and optimal decoding](science/noise.md)
- [Exact staggered circuit distance and fault threshold](science/circuit-faults.md)
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib)

## Learn and reproduce

The [30-milestone route](learning/README.md) begins with Pauli checks and ends with circuit faults and their consequences for the decoder and hardware. The [Gottesman bridge](learning/ANCHOR.md) connects stabilizer and fault-tolerance foundations to the exact readout task.

Run the finite checks with Python 3:

```bash
python3 verification/verify.py
python3 verification/verify_fixed_fold.py
python3 verification/verify_circuit_faults.py
```

The [verification notes](verification/README.md) describe the signed raw-record calculation and fault witnesses. The analytical proofs cover the full parameter range.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
