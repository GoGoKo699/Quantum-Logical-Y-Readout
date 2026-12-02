# Related work

## Folded surface-code measurements

Jonathan E. Moussa’s [Transversal Clifford gates on folded surface codes](https://doi.org/10.1103/PhysRevA.94.042316) develops constant-depth logical Clifford circuits using a fold of the code. On a paired block the CZ gate maps local $`X`$ measurements to $`X\otimes Z`$ and $`Z\otimes X`$ pullbacks. That is also the measured pair algebra of the circuit here.

Adam Holmes’s [Quantum Logic Codes](https://arxiv.org/abs/2606.13521v1), Sec. IV.1, constructs a single-layer codespace-preserving logical phase gate for the odd rotated surface code. Reading the transverse Pauli after this gate produces a logical $`Y`$ measurement. The full set of transverse logical strings gives disjoint output parity representatives. A partial readout can retain the couplers used by two retained parities and measure a single Pauli product locally on couplers used by only one. The corner circuit here uses ordinary transpose pairs and admits exact raw-record distances, an explicit range cost, and a raw-record independent-noise analysis.

Mark Webber, Simanraj Sadana, Matthew A. Lane, Lucy Jade Robson and Anthony O’Rourke’s [High-Accuracy Propagation-Assisted Local Decoding for Fast Transversal Clifford Circuits](https://arxiv.org/abs/2610.26784v1), Sec. 6, analyzes decoding across a rotated-code phase gate with syndrome history and circuit noise. Our terminal model starts from the codespace and gives the decoder one measurement record.

Holmes’s [Theorem 1 and Construction 1](https://arxiv.org/pdf/2606.13521) use pairs $`\{(c,r),(r,c+1)\}`$ with $`0\le r\le c\le d-2`$ and bound the depth-one phase gadget’s circuit fault distance between $`\lceil d/2\rceil`$ and $`d-1`$. On a device supplying ordinary transpose couplers and horizontal or vertical grid edges, the $`(d-1)(d-2)/2`$ shifted pairs with $`c>r`$ require compilation. Their endpoints have Manhattan separation $`2(c-r)+1`$ and are distinct from ordinary transpose pairs. The [staggered circuit](../science/circuit-faults.md) uses the ordinary couplers directly, adds one layer of local row gates, and measures a logical sign destructively.

Marc Serra-Peralta, Mackenzie H. Shaw and Barbara M. Terhal’s [Decoding across Transversal Clifford Gates in the Surface Code](https://doi.org/10.1103/sk5y-25b1) treats circuit-level correlations across sequences of transversal gates with syndrome extraction on the unrotated code. The [terminal threshold argument](../science/circuit-faults.md#fixed-local-stochastic-fault-rate) uses the path-counting method of [Dennis, Kitaev, Landahl and Preskill](https://arxiv.org/abs/quant-ph/0110143) with explicit propagation from physical locations to the terminal report graph. It uses no syndrome history.

## In-place logical Y

Craig Gidney’s [Inplace Access to the Surface Code Y Basis](https://doi.org/10.22331/q-2024-04-08-1310) attains distance-preserving $`Y`$ access by fusing diagonal twist defects in $`\lfloor d/2\rfloor+2`$ rounds inside the patch bounding box. It tests stochastic circuit noise with a spacetime syndrome. The terminal circuits here pay for spatial couplers or SWAPs and rely on a single final record.

## Coherent parity on a folded row

[Quantum-Parity-Ancilla-Tradeoff](https://github.com/GoGoKo699/Quantum-Parity-Ancilla-Tradeoff) starts after the same ordinary transpose fold. It measures the parity of an arbitrary row and returns the data, preserving coherence within each parity sector. In [terminal logical Y readout](../science/staggered-row-readout.md#resources-and-comparison), the extra Bell sign supplies cross-row checks for decoding the classical logical sign.

The extra XX measurement changes the quantum output even if its sign is discarded. If a Bell block returned its data, the even-parity input |00⟩ would become an equal mixture of |00⟩ and |11⟩. A coherent ZZ parity measurement fixes |00⟩. [Coherent row instrument and counterexample](https://github.com/GoGoKo699/Quantum-Parity-Ancilla-Tradeoff/blob/cc4d5ebe1994c5ecb2d14879fee096b13603ee6e/science/coherent-row-depth.md#relation-to-terminal-logical-y-readout)

## Planar code representation

Sergey Bravyi, Matthias Englbrecht, Robert König and Nolan Peard’s [Correcting coherent errors with surface codes](https://doi.org/10.1038/s41534-018-0106-y), Sec. III, gives the four-Majorana representation, link matching, and corner logical operators used in the [locality proof](../science/locality.md). Here the crossing of two corner paths supplies an ambiguity in the terminal raw record.

The [learning bridge](../learning/ANCHOR.md) uses Daniel Gottesman’s introductory treatment of stabilizers and fault tolerance. It gives the foundations for the parity-check view of the raw record.
