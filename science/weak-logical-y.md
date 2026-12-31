# Logical Y with weak detectors

At detector bias η tending to zero with Lη diverging, the optimal depth for success 3/4 has order 1/η. Four single flips defeat the direct diagonal pattern.

## Reading a corner with unreliable reports

On the odd rotated patch take logical X along row zero and logical Z down column zero. Their product multiplied by i is Y at the upper left corner, X on the remaining top row and Z on the remaining left column. This fixes the sign convention and identifies the parity that matters for the terminal measurement.

### The five-row test

Measure X above the diagonal, Y on it and Z below it. A single logical report error must flip the corner parity. On a five-by-five patch the X square starting at (0,2) checks the top sites in columns two and three. The right half check covers column four. The Z square starting at (3,0) checks the left sites in rows three and four. This leaves just (0,0), (0,1), (1,0) and (2,0).

All four candidates really work. Logical Z on column zero toggles only the corner report. Multiplying by the first top Z check moves that flip one step right. The product of logical Z on columns zero and one with the first top Z check preserves the logical sign and toggles only (1,1). Combining it with logical X on row one leaves just (1,0) toggled. The left X check there moves this flip down one site.

### Designing for a fixed success probability

The single-flip obstruction persists on larger odd patches. What matters for weak detectors is that the vulnerable locations remain localized. Group nearby X checks in an upper wedge and nearby Z checks in a lower wedge. The boundary parities of each group can be collected within tiles, then repeated on clean positions recovered from disjoint interior stabilizers.

With tile side proportional to 1/η, each sign receives order 1/η² independent reports. A minimum-length correction can spoil an arm only via a path to its free boundary. At length h there are just order h possible starting edges near the corner. This allows a uniform error bound with one destructive measurement layer. It assumes ideal nearest-neighbor gates on a supplied patch, without transpose couplers, auxiliary qubits or intermediate measurements.

## Proof and checks

The [full derivation in Toric-Logical-Readout](https://github.com/GoGoKo699/Toric-Logical-Readout/blob/3a0d793d9363531fb0241cbc0247258a74fea073/science/weak-logical-y.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/tree/6eef96442e80a417e9190179c7d2303d6c28d9e4/science) supplies the starting model here.

Run `python3 verification/check_weak_logical_y.py` from the repository root to [check the finite example](../verification/check_weak_logical_y.py). See the [guided application](../learning/README.md) and [overview](../README.md).
