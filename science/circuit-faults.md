# Circuit faults in the staggered readout

The [staggered readout](staggered-row-readout.md) measures logical $`Y`$ on an ideal odd rotated patch of width $`d\ge 3`$. Here the two entangling layers, single-qubit gates, idles and final measurements can all fail. The ordinary transpose pairs are direct couplers in this circuit. The second layer uses nearest-neighbor row pairs. The circuit uses no ancillary qubits and one terminal measurement round.

The exact fault-location distance is $`(d+1)/2`$. At sufficiently small fixed local-stochastic fault rates the nearest-gradient decoder returns the wrong logical sign with probability exponentially small in $`d`$. The proof accounts for correlations between reports produced by one fault.

## Model and propagation

The five charged time steps are transpose CZ gates and diagonal $`S^\dagger`$ gates, a Hadamard on each site, CNOTs on the selected row pairs, Hadamards on the left sites of those pairs, and final single-site $`Z`$ measurements. The CNOT control is the left site. Sites without a gate in a unitary step have an idle location. A faulty unitary or idle location can insert any Pauli on its outputs. A faulty measurement flips its report. Fault choices are independent of the encoded input. In the local-stochastic model, the probability that every location in any specified set of $`k`$ locations is faulty is at most $`p^k`$. The choice of Pauli and the faults at different locations may be correlated.

Every fault has an additive binary effect on the terminal record. On a folded Bell block, an $`X`$ on either site toggles the horizontal $`ZZ`$ report $`B`$, and a $`Z`$ on either site toggles the cross-row $`XX`$ report $`R`$. A singleton has only its horizontal $`Z`$ report. A faulty transpose gate can affect the blocks containing its two output sites. A later fault affects at most one block. Thus one fault toggles at most four reports, including at most two horizontal reports. In the backward direction, a Bell report can have two affecting locations in each of the first two steps and one in each of the last three, so each report is affected by at most seven physical locations.

## Exact location distance

The distance counts the minimum number of faulty physical locations needed to turn an ideal record for one logical sign into an ideal record for the other sign. The difference of two such records is an edge gradient on the [report graph](staggered-row-readout.md#the-report-graph) with opposite boundary values. Its restriction to every row has odd parity, requiring at least one horizontal report in each of the $`d`$ rows. Since a fault reaches at most two horizontal reports, at least $`(d+1)/2`$ locations are needed.

To attain the bound, set the vertex potential at the boundary coordinate $`x`$ of row $`r`$ to one exactly when

```math
x > f(r),\qquad f(r)=\max\{d-2-r,0\}.
```

Its gradient selects the horizontal block containing site $`(r,f(r))`$ in each row. In the gap between rows $`c`$ and $`c+1`$, with $`c\lt d-2`$, the only possible cut with unequal potentials is $`x=d-2-c`$. A vertical report at that cut would require $`x-1\equiv c+1\pmod 4`$, or $`2c\equiv d-4\pmod 4`$. Odd $`d`$ makes this impossible. The last two rows have the same threshold. The gradient therefore changes only the selected horizontal reports.

The chosen sites in rows zero through $`d-2`$ form the disjoint off-diagonal transpose pairs on $`r+c=d-2`$. One fault on each pair supplies a folded $`X`$ at both sites, obtained from the corresponding $`Z`$ insertions after CZ and before the Hadamards. The remaining site $`(d-1,0)`$ requires one further fault, with a Pauli on just that output. The resulting report mask is the opposite-label gradient above. For $`d=5`$, the selected sites are $`(0,3),(1,2),(2,1),(3,0),(4,0)`$ and the three faults act on transpose pairs indexed by $`(0,3),(1,2),(0,4)`$.

This distance also determines the low-noise order at fixed $`d`$ for independent faults with probability $`p`$ at every location and fixed positive conditional probabilities for every nonidentity Pauli. A minimum-location decoder always succeeds on fewer than half the distance in faults. Conversely, split the attaining mask between two sets of locations of sizes $`\lfloor(d+1)/4\rfloor`$ and $`\lceil(d+1)/4\rceil`$. Applying the two partial masks to opposite logical signs gives identical conditional raw-record laws because each ideal law is uniform on its gradient coset. The rarer of these fault patterns has probability proportional to $`p^{\lceil(d+1)/4\rceil}`$ as $`p`$ tends to zero. Thus the optimal equal-prior failure probability has order $`p^{\lceil(d+1)/4\rceil}`$, with constants depending on the width and the conditional Pauli laws.

## Fixed local-stochastic fault rate

Suppose a nearest valid gradient for the observed report has the wrong logical sign. The [dual path argument](staggered-row-readout.md#independent-report-flips) gives a simple top-to-bottom path of length $`\ell\ge d`$, along which at least half of the observed reports are in error. This implication uses only nearest-gradient decoding and the ideal report graph.

For any fixed such path let $`k_a`$ count the path edges a fault at location $`a`$ could toggle. Write $`I_a=1`$ when the location is faulty. The required number of flipped path edges implies $`\sum_a k_a I_a\ge\ell/2`$, even when multiple faults cancel on an edge. The propagation bounds fix $`k_a\le4`$ and $`\sum_a k_a\le7\ell`$. For a real $`z\gt1`$, expanding the product and applying the joint-set fault bound gives

```math
\begin{aligned}
\mathbb E z^{\sum_a k_a I_a}
&\le \prod_a \bigl(1+p(z^{k_a}-1)\bigr)\\
&\le \exp\!\left(\frac{7\ell p}{4}(z^4-1)\right).
\end{aligned}
```

The second inequality uses convexity in $`k_a`$ on $`[0,4]`$. For $`0\lt p\lt1/14`$, Markov's inequality with $`z=(14p)^{-1/4}`$ bounds the path event by $`(14ep)^{\ell/8}`$. The report graph has at most $`d\cdot 10^{\ell-1}`$ such simple paths. For either logical eigenvalue, the decoder failure probability therefore obeys

```math
\Pr(\mathrm{wrong})
\le d\sum_{\ell\ge d}\bigl[10(14ep)^{1/8}\bigr]^\ell .
```

It decays exponentially in $`d`$ whenever $`p\lt(14e\cdot 10^8)^{-1}`$. This explicit sufficient rate follows from the maximum footprint and the path count. The [finite examples](../verification/README.md#circuit-location-faults) use individual fault probabilities and compute the likelihood of every syndrome at small widths.

The same probability bound controls half-diamond error against the ideal classical logical measurement. In the ideal codespace, each report effect belongs to the span of identity and logical $`Y`$ by the compatible-product calculation. The input-independent Pauli faults flip bits of this record. After decoding, the resulting instrument with only a classical output is the ideal logical measurement followed by a binary classical channel. On an arbitrary reference-entangled input the reference states conditioned on the two ideal signs have traces summing to one, so the half-diamond error is at most the larger crossover probability. A logical eigenstate attaining the larger probability gives equality.

### A polynomial-time decoder

The bounded faces of the report graph generate its cycles after adding the two prescribed zero sides. Form the planar dual with the exterior divided into a top and bottom vertex. The observed parity around each bounded face specifies a defect at its dual vertex. A correction set of report edges has exactly these odd degrees at the interior dual vertices. Its degrees at the exterior vertices remain free, since both right-boundary values are admissible. Prescribed side edges carry no faults and are omitted from the dual correction graph.

Connect the exterior vertices by one zero-weight bookkeeping edge. Prescribe even degree at the top and the degree at the bottom required to make the prescribed odd-degree count even. The zero-weight edge makes either pair of physical exterior parities feasible. A minimum-weight dual edge set with the prescribed parities follows from shortest paths and minimum-weight perfect matching on the odd-degree vertices. Remove the bookkeeping edge, apply the correction, then integrate the now consistent edge labels from the left boundary to read the right-boundary bit. Unit weights for report edges minimize Hamming distance. This decoder performs a polynomial number of classical operations in the number of reports. It uses no estimate of the physical fault rate and no additional quantum measurements.

## Same couplers, different report checks

At any fixed nonzero independent readout rate the [ordinary fold alone](noise.md#full-corner) has optimal success tending to one half. This rate model is already allowed by the circuit fault model above. Adding independent Pauli gate faults on the plain fold only convolves the classical record with another input-independent bit mask, so it cannot improve the optimal decision. Both arrangements use the same transpose layer and final measurement timing. The staggered arrangement pays for $`(d-1)^2/4`$ additional local entanglers in one layer to expose the cross-row checks.

The guarantee covers the supplied ideal patch and the direct couplers in the five-step schedule. A flat device that has to route the fold incurs different physical locations and propagation. The [architecture comparison](../references/RELATED_WORK.md#folded-surface-code-measurements) gives the native coupler requirements of a shifted folded phase gate and the role of syndrome rounds in its circuit-noise analysis.
