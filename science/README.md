# Scientific account

The rotated surface code stores a logical qubit in Pauli checks. A terminal measurement should extract one specified logical observable, and its reliability depends on which physical Pauli products can be read together. The task starts with an ideal codespace input and ends with a classical logical $`Y`$ sign.

1. [Destructive logical Y readout](readout.md) defines the patch and both distance measures, then gives explicit circuits and exact fault witnesses on the full record.
2. [Locality limits](locality.md) derives the product-Pauli and nearest-neighbor one-layer obstructions from the four corners of the planar code.
3. [Nearest-neighbor circuits and fault counts](routing.md) tracks the depth, gates and workspace required to run the paired measurements on a flat square grid.
4. [Independent report noise](noise.md) gives the full-corner decoding law and the loss of information at fixed nonzero readout noise.
5. [Staggered row readout](staggered-row-readout.md) obtains a fixed report-noise threshold with one extra layer after the full transpose fold.
6. [Circuit faults](circuit-faults.md) gives the staggered circuit’s exact location distance and a fixed-rate guarantee for faulty gates, idles and measurements.

The [related-work account](../references/RELATED_WORK.md) identifies the pairing operation inherited from folded surface-code gates. The [finite checks](../verification/README.md) compute the raw-record constraints and distance witnesses for concrete patches.
