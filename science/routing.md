# Nearest-neighbor circuits and fault counts

Let $`d`$ be the side length of the supplied rotated surface-code patch and $`r`$ the chosen corner width, with $`1\le r\le d`$. Only the corner's $`r^2`$ data qubits need to interact. For $`i\lt j\lt r`$, the measurement block on $`(i,j)`$ and $`(j,i)`$ reads $`X\otimes Z`$ and $`Z\otimes X`$. The $`r`$ diagonal qubits are measured in $`Y`$. Outside the corner, measure the $`r(d-r)`$ sites in the selected rows in $`X`$ and the $`r(d-r)`$ sites in the selected columns in $`Z`$. The qubits in the complementary square need no gate or readout. There are

```math
m = \frac{r(r-1)}{2}\quad\text{pair blocks},\qquad
2dr-r^2\quad\text{measured bits}.
```

## Physical measurement and direct connectivity

On a pair, apply $`H`$ to the second qubit, a CNOT from the first to the second, $`H`$ to the first, then measure both in $`Z`$. Pulling the first and second output $`Z`$ observables back through these gates gives $`X\otimes Z`$ and $`Z\otimes X`$, respectively. The same measurement is obtained by applying CZ and then measuring both qubits in $`X`$. Singletons use one-qubit basis changes and one-qubit measurements. If the device has edges for all transpose pairs, the entire circuit uses at most one entangling layer containing $`m`$ gates. The circuit depth is at most four layers including the one-qubit basis changes and terminal readout when a basis change for $`Y`$ uses two elementary gates.

## Routing on the dense square

Choose $`m`$ edges from the horizontal matching formed by pairing adjacent sites in each corner row. It has $`r\lfloor r/2\rfloor\ge m`$ edges. Assign one transpose pair to each chosen edge and assign the diagonal singletons to the remaining sites. This prescribes a permutation of the $`r^2`$ corner qubits. The remaining patch qubits stay in place.

Route the permutation in three stages. Construct a bipartite multigraph on source and destination rows, using one edge per qubit. Every row has degree $`r`$ on each side. Hall's theorem gives a perfect matching in every nonempty regular bipartite multigraph. Removing a matching reduces the degree by one, so the qubit edges split into $`r`$ matchings. Label these matchings by the $`r`$ columns. First, permute each source row so every qubit lies in its matching's column. Then permute each column so every qubit reaches its destination row. Finally, permute each row into its requested order. In each stage run odd-even transposition sorting in parallel along the rows or columns, comparing the destinations in that stage. The swap pattern is determined before the circuit runs. Sorting a length-$`r`$ path takes at most $`r`$ layers.

This gives at most $`3r`$ SWAP layers and $`3r^2\lfloor r/2\rfloor`$ SWAP gates. The terminal measurements then add at most four layers and $`m`$ CNOTs. This schedule uses the original $`d^2`$ data wires. Decomposition into three CNOTs per SWAP gives at most $`9r+4`$ layers and $`9r^2\lfloor r/2\rfloor+m`$ CNOTs. The decoder can label the results in the original coordinates by recording the permutation. The destructive circuit needs no return routing. For a source on routing by exchange matchings, see [Alon, Chung and Graham](https://doi.org/10.1137/S0895480192236628).

## Adversarial circuit faults

Count an arbitrary Pauli insertion on the support of one faulty location, including one- or two-qubit gates, idles and bit flips in measurements. An undetected logical change must pass both the repetition checks and any additional compatible stabilizer checks in the decoder. A pair block has two output bits and a singleton has one. Each raw bit occurs in just one of the $`r`$ decoded parities. In a pair block its two bits occur in the two parities labelled by the pair's coordinates $`i,j`$. A parity fault changes the ideal repetition word to its opposite without disagreement only if all $`r`$ parities change. For example, a fault immediately after a Bell CNOT can flip both bits by applying $`Z`$ to the first qubit and $`X`$ to the second. A fault in a single-qubit readout can flip its own bit.

On direct edges, each fault affects at most one measurement block and can thus change at most two parities. The [raw-record proof](readout.md#exact-bit-and-location-distances) gives the exact distance $`\lceil r/2\rceil`$ for the direct circuit. Pair the $`r`$ indices into disjoint pairs and put a fault in each corresponding Bell CNOT. For odd $`r`$, put one further fault in the unmatched diagonal readout. All parities change with $`\lceil r/2\rceil`$ faults. A decoder minimizing the number of affected blocks can correct any fault pattern with fewer than half the distance, since two candidate patterns of that size cannot differ by a logical ambiguity.

In the dense routed circuit, an ideal SWAP permutes a Pauli error's wire support. A SWAP fault, or a fault in one of its constituent CNOTs, can mark at most two travelling data qubits. Each enters only one terminal measurement block. Thus each fault changes at most four parities, giving distance at least $`\lceil r/4\rceil`$. The same terminal-gadget fault witness as on direct edges gives the full-record upper bound $`\lceil r/2\rceil`$.

## Routing that preserves the direct-edge distance

If the patch can be supplied in a layout with helper wires, prepare the corner inside a $`2r\times2r`$ routing square. Place the $`r^2`$ corner data qubits at the even-even sites and treat the other $`3r^2`$ sites as helpers. The wing and complementary qubits stay outside the routing square. This uses $`d^2+3r^2`$ occupied wires within a $`(d+r)\times(d+r)`$ footprint. This count assumes the encoded patch is already supplied in the spaced layout. Encoded preparation and any transfer from a dense input patch have their own costs. Helper outputs are discarded.

To implement a virtual horizontal SWAP, label its data sites $`(0,0)`$ and $`(0,2)`$ in local coordinates and use the following four layers.

1. Move the first data qubit from $`(0,0)`$ to $`(1,0)`$ and the second from $`(0,2)`$ to $`(0,1)`$ with two disjoint SWAPs.
2. Move the first qubit to $`(1,1)`$ and the second to $`(0,0)`$ with two disjoint SWAPs.
3. Move the first qubit to $`(1,2)`$ with one SWAP.
4. Move the first qubit to $`(0,2)`$ with one SWAP.

The vertical case exchanges the two coordinate roles. Each sorting layer uses one orientation, so these six-SWAP sequences occupy disjoint rectangles. For the terminal horizontal matching, move one qubit of each pair to the intervening helper site before the Bell circuit. Each physical SWAP then involves a data qubit and a helper. The scheduled SWAPs simply permute ideal data and helper trajectories. A fault in any SWAP or its decomposition can affect at most one data trajectory. A Pauli on a helper trajectory stays on a helper throughout the remaining SWAPs and does not enter the terminal readout.

The charged routing resources are at most $`12r`$ SWAP layers and $`18r^2\lfloor r/2\rfloor`$ SWAP gates, plus one layer of $`m`$ SWAPs to bring the final pairs together. Including these and the terminal Bell circuit gives depth at most $`12r+5`$ in SWAP, CNOT and one-qubit layers, including readout. With each SWAP decomposed into three CNOTs, depth is at most $`36r+7`$. Each fault affects at most one terminal block, so the full-record distance is again $`\lceil r/2\rceil`$.

## A measured bridge for the single Bell circuit

The [range-two circuit](readout.md#a-single-bell-gate-at-location-distance-two) measures the middle site of its pair in the local Y basis to obtain a check bit. On a device that can measure while keeping the physical wire usable, record this check bit first. SWAP the left data wire into the middle site, apply the Bell circuit between the middle and right sites, and discard the old middle-site trajectory. The projected middle-site state acts as the workspace of the SWAP. This uses the same data patch, one nearest-neighbor SWAP and one nearest-neighbor Bell CNOT.

A Pauli fault in the SWAP or its three-CNOT decomposition can reach the moved data and the discarded trajectory. Its only possible report changes are at the final Bell block, because the middle-site check bit was already recorded. A fault in the earlier measurement can corrupt only that check bit, since the measured trajectory is discarded after the exchange. Thus the exact location distance remains two under the same Pauli fault model. This schedule includes an intermediate measurement and multiple entangling layers.

## Scope under stochastic noise

An adversarial location count bounds the number of faults required for an undetected logical flip. The [independent report-noise analysis](noise.md) shows that the complete terminal record loses its logical signal at fixed nonzero bit-flip rate as the corner grows. Earlier syndrome information and noise acting during routing give different models.

## Relation to folded measurements

The two-qubit measurement uses the same CZ and local measurements as the off-diagonal part of a fold-transversal phase gate followed by $`X`$ readout. [Kobayashi and Zhu](https://doi.org/10.1103/PRXQuantum.5.020360) and [Sun and Cai](https://doi.org/10.1038/s41534-026-01344-6) implement folds with effective spatial adjacency. The [related-work account](../references/RELATED_WORK.md#folded-surface-code-measurements) also discusses Holmes's codespace-preserving circuit for the rotated patch. The ordinary transpose-pair readout studied here uses the selected logical row and column representatives directly.
