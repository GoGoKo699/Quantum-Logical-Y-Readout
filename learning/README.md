# Learning map

The route starts with measured Paulis and ends with the hardware and noise limits of a constructive logical $`Y`$ readout. Milestones M01–M13 develop the prerequisites. M14–M30 follow the project from the planar obstruction through circuit design, exact distance, and practical scope. The [educational anchor and bridge](ANCHOR.md) gives the relevant sections of Gottesman's review.

## Background and preliminaries

### M01 · What does a Pauli measurement report?

Connect the two spectral projectors of a Pauli to a sign and then to a classical bit. This convention starts the route and makes the later parity equations meaningful. [Anchor §2.3](ANCHOR.md#three-layers-of-information)

### M02 · Why can two local conflicts give global commutation?

Track the sign incurred by exchanging two Pauli strings. From M01, extend the single-qubit $`X,Z`$ relation to the binary symplectic form, which counts local anticommutations modulo two. [Anchor §§2.3 and 3.1](ANCHOR.md)

### M03 · How does a joint readout give parities?

Use M01 and M02 to relate a product of commuting observables to the parity of their outcome bits. Explain why commutation determines joint measurability and the measurement circuit determines which bits actually appear. [Anchor §2.3](ANCHOR.md#three-layers-of-information)

### M04 · What does a stabilizer fix?

Use the commuting family in M03 to define the common positive eigenspace. Explain why a product of stabilizers has a predetermined sign on every encoded input, making stabilizer products potential parity checks on a record. [Anchor §2.3](ANCHOR.md)

### M05 · When do physical Paulis represent the same logical operation?

Combine M02 and M04 to distinguish a Pauli that preserves the code from a Pauli that acts as the identity within it. Explain how multiplying a representative by a stabilizer changes its physical support while retaining its logical action, with signs fixed. [Anchor §3.4](ANCHOR.md)

### M06 · Why use the CSS split?

Apply M02 and M05 to separate the binary conditions on the $`X`$ and $`Z`$ supports. Derive the two commutation tests from overlaps with opposite-type checks. [Anchor §3.1](ANCHOR.md)

### M07 · How do the boundaries shape the rotated patch?

Trace the interior plaquettes and boundary checks in M06 on an odd square patch. Follow where each type of string can end. These boundary conditions determine which paths represent logical operations. [Patch convention](../science/readout.md)

### M08 · Why are rows and columns useful representatives?

Use M05–M07 to identify equivalent horizontal $`X`$ and vertical $`Z`$ strings. Explain how a single crossing produces the logical anticommutation relation. [Patch convention](../science/readout.md)

### M09 · What makes a measurement destructive and logical?

Starting from M03 and M05, explain how a parity function on a physical readout reproduces the logical measurement. The encoded block is consumed and the classical label is retained. Conditioning works for an encoded input correlated with another system. [Readout model](../science/readout.md)

### M10 · What makes a raw record admissible?

Build on M03, M04 and M09 to express the record as a list of bits with every accessible stabilizer imposing a parity condition. Understand how Pauli expectations determine the ideal raw-record support for each logical eigenstate. [Readout model](../science/readout.md)

### M11 · Where does a readout distance come from?

Use the two supports in M10 to define their minimum Hamming separation. Explain why a vector that takes one support into the other is a witness, and why disjoint balls around opposite-label records permit unambiguous decoding. [Exact distances](../science/readout.md)

### M12 · Why might a gate fault count differently from a bit flip?

Extend M11 from Hamming weight to the minimal number of faulty locations that can generate a record difference. Follow CNOT's spreading rule to see why its two outputs can change together at unit cost. [Anchor §4.1](ANCHOR.md)

### M13 · What defines a fair comparison between readout circuits?

Put M07–M12 together. Fix the input code, the logical output, the available gates and geometry, the decoder's information, and the fault model. Reuse this comparison framework in the rest of the route. [Readout model](../science/readout.md) · [Anchor bridge](ANCHOR.md)

## Narrative and innovation

### M14 · How does a logical $`Y`$ string cross the patch?

Combine the row and column from M08 as $`i\overline{X}\overline{Z}`$. Account for the physical $`Y`$ at their intersection and the $`X`$ and $`Z`$ wings. This produces representatives suited to the available local bases in M13. [Logical reports](../science/readout.md)

### M15 · What does a fixed product basis make accessible?

Apply M03, M10 and M14 to products whose nontrivial factor at each site is that site's measured axis. Identify the difference between access to some logical $`Y`$ parity and protection by accessible stabilizer parities. [Product-measurement model](../science/locality.md)

### M16 · Why do corner paths carry the obstruction?

Translate the compatible products of M15 into the auxiliary Majorana matching picture. Identify how cycles encode checks and how the corner pairing specifies the logical Pauli. The pairing for $`Y`$ connects opposite corners in a planar disk. [Planar proof](../science/locality.md)

### M17 · How can one raw bit defeat every decoder?

Use M11 and M16 to locate a crossing in one qubit disk. Follow the corresponding bit flip through the reachable check and logical parities. A change that preserves all checks while reversing the logical label gives distance one, even with full raw records. [Product-layer converse](../science/locality.md)

### M18 · Which conflicts can a pair measurement resolve?

Return to M02 and M14 with two selected representatives. At the mirror pair, one requires $`X\otimes Z`$ and the other $`Z\otimes X`$. Explain why these products commute and provide separate joint readout bits. [Pair measurement](../science/readout.md)

### M19 · How can one entangler perform that readout?

Use M03 and M18 to pull two final $`Z`$ observables back through local Hadamards and a CNOT. Associate each output with its intended Pauli product and count one two-qubit gate. [Worked circuit](ANCHOR.md#one-pair-two-readout-bits)

### M20 · How does the corner construction scale?

Use M14 and M18–M19 to assign the matched pairs in the selected square. Determine the local bases on its diagonal and wings. Verify disjointness of all two-qubit gates and explain why the number of reports can be chosen between one and the patch width. [Corner construction](../science/readout.md)

### M21 · Where do the disjoint bit sets come from?

Track the bits of M20 into one report per logical representative. Every Bell block supplies one bit to each of two reports, while a singleton contributes to only one report. Count the bits per report and distinguish disjoint bit sets from statistical independence of noiseless records. [Logical reports](../science/readout.md)

### M22 · Why is the bit-flip distance exactly the number of reports?

Use M11 and M21 to separate opposite logical labels in every report. For attainment, follow a selected logical row Pauli through the physical measurements and count its raw bit changes. Both steps are needed even if the full record has extra observable checks. [Exact terminal distance](../science/readout.md)

### M23 · How do the corner checks set the distance for Bell faults?

Apply the fault metric of M12 to the reports of M21. The lower bound uses the two-bit effect of a paired location. For attainment, trace the constraints on compatible Pauli supports in the selected square and follow a matching of row indices to an admissible opposite-label record. [Exact location distance](../science/readout.md)

### M24 · When is the quadratic gate count optimal?

Use M05, M06 and M21 to link unavoidable physical overlap between logical $`Y`$ representatives to their separation into output bit sets. Identify why each disjoint two-qubit gate can account for only one pair of reports. [Disjoint-report lower bound](../science/readout.md)

### M25 · What does the converse say about general decoders?

Combine M10–M11 and M17 to reason about puncturing the bits returned by entangling blocks. Explain what can still be bounded when a decoder uses every compatible parity and the disjoint-report assumption of M24 is lifted. [General gate-count bound](../science/readout.md)

### M26 · How can a flat nearest-neighbor device implement the pairs?

Use the geometry of M20 to turn a desired pairing into a permutation of the selected square, followed by neighboring two-qubit measurements. Follow the row, column and row routing phases, and explain why destructive readout permits the final positions to be relabeled. [Nearest-neighbor routing](../science/routing.md)

### M27 · What changes when SWAPs can fail?

Trace M12 through the routed implementation of M26. Count how many later readout blocks one routed fault can affect. Connect any stronger bound to the explicit layout and workspace used to obtain it. [Routing faults](../science/routing.md)

### M28 · What happens to one long parity under independent noise?

Use the report length from M21. Multiply the mean signs of independent bit errors to derive the parity bias. Explain why increasing the number of reports alone can fail to preserve distinguishability when each report is long. [Independent terminal noise](../science/noise.md)

### M29 · Can observing the full record rescue the fixed-rate limit?

Return to the admissible records from M10 and the stochastic calculation in M28. Trace the information in the compatible raw checks that remains after producing the logical reports. Identify the exact readout family and error model to which the limitation applies. [Full-record analysis](../science/noise.md)

### M30 · What can a hardware designer conclude from the distances?

Compare the full fold with and without the staggered row layer. Trace a fold-gate fault to its row and cross-row reports. Use M23 and M29 to explain why the exact location distance and the fixed-rate decoder guarantee require different arguments. Derive the row lower bound, identify the anti-diagonal witness, and relate the dual path to the number of faulty locations. Account for the direct fold couplers and the extra row gates. [Report graph](../science/staggered-row-readout.md#the-report-graph) · [Circuit faults](../science/circuit-faults.md) · [Finite checks](../verification/README.md)

## Applying the final milestone to [logical y with weak detectors](../science/weak-logical-y.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Test the diagonal pattern on five rows. Trace the short logical errors to the corners before choosing a coarse scale. Compare your calculation with the [finite check](../verification/check_weak_logical_y.py).
