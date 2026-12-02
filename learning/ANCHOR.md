# From stabilizer measurements to logical readout

The educational anchor is Daniel Gottesman's *An Introduction to Quantum Error Correction and Fault-Tolerant Quantum Computation*, [arXiv:0904.2557v1](https://arxiv.org/abs/0904.2557v1), submitted April 16, 2009. The [PDF](https://arxiv.org/pdf/0904.2557) is sufficient for the reading route below. Page numbers refer to the printed page numbers.

| Read | What to bring to this project |
| --- | --- |
| §2.3, pp. 8–10 | Parity measurements, Pauli anticommutation and the stabilizer eigenspace |
| §3.1, pp. 10–12, through Eq. (56) | Separate CSS checks, binary Pauli labels and the symplectic test for commutation |
| §3.4, pp. 15–16 | Identify logical Pauli operators modulo stabilizers |
| §4.1, pp. 17–18 | What a circuit location counts and how CNOT spreads Pauli errors |
| §4.4, pp. 23–24 | How measurement errors can change a reported parity even when the preceding quantum operation implements the intended observable |
| §5.1, pp. 33–35 | How a complete circuit analysis relates terminal measurements to earlier correction gadgets |

## Three layers of information

Start with Gottesman's distinction between a Pauli operator and its measured eigenvalue. Encode a measured sign as $`(-1)^b`$. The product of signs from commuting measurements then corresponds to addition of bits modulo two. A Clifford before readout changes the Pauli associated with each terminal bit. It preserves this rule for products of the pulled-back Paulis.

Next, restrict those physical operators to the encoded qubit. A product in the stabilizer yields a fixed parity. A product representing logical $`Y`$ yields a parity equal to the desired outcome, up to a predetermined sign. The [scientific account](../science/readout.md) works from those products to the possible raw records. Different physical representatives of the same logical Pauli can yield separate reports about a single logical outcome.

Finally, choose a unit of fault cost. A readout-bit error changes one measured sign. A faulty entangler can change both signs associated with its two outputs. The protocol in the anchor can include incoming faults and earlier error correction. The main model here starts with an input supported in the codespace and analyzes the destructive readout circuit itself. [Readout model](../science/readout.md) · [Costed routing](../science/routing.md)

## One pair, two readout bits

Suppose two logical representatives require $`X`$ on one physical qubit and $`Z`$ on its partner, with the bases reversed for the second representative. The two products $`X\otimes Z`$ and $`Z\otimes X`$ commute because there are two local anticommutations. Apply $`H`$ to the second qubit, a CNOT from the first to the second, and $`H`$ to the first. The two terminal $`Z`$ observables pull back through this circuit to the two required products. Each product now supplies its own readout bit. [Pair measurement](../science/readout.md)

For example, on a distance-five patch, select three rows and their three matching columns from one corner. Three pairs of off-diagonal sites need the two-qubit circuit. Each selected row and column gives one logical report from seven terminal bits, with no bit shared across reports. At least three bit flips are needed to change all three logical reports. The proof also finds two opposite-label ideal records at exactly that distance and accounts for a two-output CNOT fault. [Exact distances](../science/readout.md) · [Finite checks](../verification/README.md)

## Where the project extends the anchor

Gottesman's Pauli and parity tools apply on any stabilizer code. Here the rotated patch supplies the row and column representatives, its planar boundary supplies the product-measurement obstruction, and the two-qubit pairing gives a different readout algebra. The geometry also determines which pairs are available directly and what a local implementation must route. The stochastic analysis then asks whether the distinguishability of the entire record grows at a fixed independent error rate. [Planar obstruction](../science/locality.md) · [Routing](../science/routing.md) · [Independent readout noise](../science/noise.md)

Follow the [30-milestone map](README.md) for a route through these steps.

## From separate rows to a decoding graph

Use Gottesman §4.4 to distinguish which eigenvalues the circuit measures from which signs the classical controller sees. In the [staggered circuit](../science/staggered-row-readout.md), each Bell block gives two independent Pauli coordinates. One carries a row parity increment, and the other gives a cross-row relation between prefix parities. Check the stabilizer identity first, then explain how a logical error requires a path of misleading reports across the patch. A single transpose fault can toggle reports in two Bell blocks. Use the graph to distinguish the minimum number of faulty locations that can change the logical bit from the probability of a decoder failure when the affected reports are correlated. [Circuit propagation and decoding](../science/circuit-faults.md)

Related work in [Quantum-Parity-Ancilla-Tradeoff](https://github.com/GoGoKo699/Quantum-Parity-Ancilla-Tradeoff) shows how to measure a row parity while preserving the state inside its eigenspace.
