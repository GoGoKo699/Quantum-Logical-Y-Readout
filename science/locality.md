# Locality limits for destructive logical Y readout

Consider an odd-distance rotated surface-code patch in its codespace, with one encoded qubit. A fixed terminal circuit acts on the data, then measures one Pauli axis per output qubit. The terminal distance is the smallest number of returned bits whose flips take one logical-Y outcome support to the other. Here the decoder may use the complete raw record and all its deterministic checks.

Two bounds hold whenever this procedure measures logical $`Y`$ exactly:

- Fixed single-qubit Pauli measurements have terminal distance one.
- A single layer of disjoint nearest-neighbor two-qubit Clifford gates, with single-qubit Cliffords before or after it, has terminal distance at most two. In the location model with arbitrary Pauli faults at a two-qubit gate and flips at individual readouts, its fault-location distance is one.

Nearest neighbors are horizontal or vertical data neighbors in the square patch. A pair on a boundary is permitted. The result concerns a fixed terminal circuit with no additional registers or earlier syndrome record.

## Raw outcome supports

Write $`S`$ for the stabilizer group and $`Y_L`$ for a fixed Hermitian representative of logical $`Y`$. Pull each output Pauli back through the terminal circuit to get commuting independent Pauli operators $`P_1,\ldots,P_n`$. Their products $`P(u)=\prod_jP_j^{u_j}`$, indexed by $`u\in\mathbb F_2^n`$, form a group $`M`$ modulo signs. Report bits $`b`$ encode eigenvalues $`(-1)^{b_j}`$.

For the two logical-Y eigenstates, the Fourier coefficient at $`u`$ of the raw distribution is $`\langle P(u)\rangle`$. This vanishes unless $`P(u)`$ is, up to sign, in $`S`$ or $`Y_LS`$. In those two cases it is a known stabilizer sign, multiplied by the logical eigenvalue in the second case. Fourier inversion gives the uniform distribution on an affine binary space for each eigenvalue. If $`M`$ has no representative in $`Y_LS`$, the distributions coincide. Otherwise the two spaces are nonempty disjoint cosets of the same linear space, and toggling the eigenvalue reverses precisely the parity relations corresponding to $`M\cap Y_LS`$.

It is therefore enough to find a change to the raw bits that preserves every compatible stabilizer parity and reverses every compatible logical-Y parity. Such a change takes the entire outcome support of one eigenvalue to the other, independently of the choice of decoder.

## Majorana representation

We use the four-Majorana representation of the rotated patch in Bravyi, Englbrecht, König and Peard, *Correcting coherent errors with surface codes*, Sec. III, Figs. 2–6 and Lemmas 1–2. The representation uses modes algebraically and the circuit acts only on the physical data qubits. [Primary source](https://arxiv.org/pdf/1710.02270)

Each data qubit is the even-parity code of four modes. Its local parity stabilizer multiplies a Majorana monomial by the product of those four modes, toggling their membership in the monomial's support. Each Pauli axis can be represented by either of two complementary mode pairs. The three axes give the three perfect matchings of four modes.

The patch has a distinct matching of **link** pairs between sites. There is at least one link for each horizontally or vertically adjacent pair of data sites. These links can be drawn without crossings, with four unmatched corner modes $`c_1,c_2,c_3,c_4`$ in cyclic order. A stabilizer product has a lift supported on a union of link pairs, obtained by multiplying the face-boundary lifts of Lemma 1. By Lemma 2, logical $`X`$ and $`Z`$ have lifts on link pairs together with corner pairs $`\{c_1,c_2\}`$ and $`\{c_2,c_3\}`$, respectively. Multiplying them gives a lift of logical $`Y`$ on link pairs together with $`\{c_1,c_3\}`$. Multiplying by stabilizers changes only the link-pair selection. At each site the two lifts of any physical Pauli differ in support either by all four modes or by none. We use this local parity freedom below. Pauli and Majorana signs are fixed when defining the ideal parity checks, while the change in the signs is independent of those choices.

## Measurement pairs

The measured group factors over the sites and the disjoint gate pairs. At a singleton measured in a Pauli axis, put in the two complementary mode pairs representing that axis. Call these **measurement edges**, to distinguish them from the code's link edges. An odd selection of the singleton's two measurement edges represents the measured Pauli and an even selection represents the identity, up to phase and local parity.

A two-site measured group of rank two is either product or Bell type. If it has a weight-one element, a commuting independent generator has either the same Pauli at that site or identity there. Multiplying by the weight-one element when needed gives a weight-one element on the other site. Use the resulting two singleton matchings. A change in one of their eigenvalues changes at most the two actual output bits of that gate pair, since its chosen raw generators are related to the singleton generators by an invertible binary change of basis.

In the Bell case all three nonidentity elements have weight two. Their axes specify a bijection between the three Pauli axes of one site and those of the other. Choose a bijection $`\pi`$ of their four modes that realizes this axis correspondence on the three complementary-pair partitions. The map from the permutations of four modes to the permutations of those three partitions is onto. Its kernel consists of the identity and the three double transpositions, and acts transitively on the four modes. Thus one specified mode can be sent to any specified mode on the other site while retaining the desired correspondence. Because the sites are neighbors, choose these two modes to be the endpoints of a code link.

Connect each of the four modes on the first site to its partner under $`\pi`$ to form four measurement edges. The product of the two bilinears on any two of these edges represents the corresponding Bell Pauli product. Even subsets of the four edges give all group elements. Selecting the complementary subset gives the same physical operator up to the product of the two local parities and a fixed sign. Accordingly, changing the signs of any even number of the four edge bilinears defines a parity change on the measured Bell group. It preserves the equivalence between each subset and its complement.

## Components and the crossing witness

Superimpose the code links with all measurement edges. Every noncorner mode has one edge of each kind and each corner mode has one measurement edge. Parallel edges are permitted. The components are alternating cycles and two paths whose endpoints are the four corners.

Consider a compatible stabilizer or logical-Y Pauli from the raw parity constraints. Its lift obtained from the measured group is supported on complete measurement edges. Its lift obtained from the code is supported on complete links, with no corners for a stabilizer and corners $`\{c_1,c_3\}`$ for logical $`Y`$. The two supports are related by local parity toggles. At a singleton, the toggle complements both measurement edges, so the code lift remains supported on complete measurement edges. At a Bell pair, use the aligned link between the sites. In the measured lift the two endpoints have equal membership because they form a measurement edge. In the code lift they have equal membership because they form a code link. Consequently the toggles for the two sites agree. Complementing both sites preserves the complete measurement edges. The code lift therefore selects entire components of the superimposed graph. A compatible stabilizer selects only cycles. A compatible logical-Y representative selects the path from $`c_1`$ to $`c_3`$, possibly with some cycles. Its existence implies that the second path connects $`c_2`$ to $`c_4`$.

Use the planar embedding of the code links and surround each singleton and each nearest-neighbor Bell pair by a small disk. For a pair, join the two site neighborhoods along its aligned code link. Since the gate pairs are a matching in the planar data graph, the disks can be disjoint. Draw measurement edges inside their own disks. The four corners remain on the exterior in their original cyclic order. Curves connecting alternating corner endpoints in a disk must meet. The two corner paths therefore have a geometric crossing within one site or pair disk. If a crossing involves a code link, that link reaches a mode in the disk and its path uses a measurement edge there as well. Thus at the crossing disk we can choose one measurement edge on each path. The chosen edges are distinct, because the graph components do not share modes.

If the disk is a singleton, change the signs of its two measurement edges. This is a flip of its one Pauli eigenvalue. If it is a Bell pair, change the signs of the two chosen edge bilinears. This defines a parity change on its two raw Bell outputs as described above. In both cases any compatible stabilizer parity uses neither path and is preserved. Any compatible logical-Y parity uses one path and is reversed. The crossing disk therefore gives the required raw outcome change. In the purely product case it costs one terminal bit. With a gate layer it costs at most two terminal bits in a single gate pair, or one terminal bit at an unpaired site. An arbitrary Pauli fault immediately after the gate can flip either or both of its output Pauli signs, implementing the entire change at one location.

The two ideal outcome supports are disjoint, so an outcome change between them always costs at least one bit or location. This proves the claimed exact distances of one for the product terminal model and for the nearest-neighbor fault-location model, as well as the terminal upper bound of two for the latter circuit family.

## A nearest-neighbor example of terminal distance two

Consider the distance-three patch, with coordinates starting at $`(0,0)`$. Use X plaquettes with even upper-left coordinate sum, X boundary pairs at $`\{(0,2),(1,2)\}`$ and $`\{(1,0),(2,0)\}`$, and Z boundary pairs at $`\{(0,0),(0,1)\}`$ and $`\{(2,1),(2,2)\}`$. The remaining two interior plaquettes are Z checks. Logical X is the top row and logical Z the left column.

| Raw bits | Measured Pauli generators |
|---|---|
| 1, 2 | $`X_{2,1}Z_{2,2}`$, $`Z_{2,1}X_{2,2}`$ |
| 3, 4 | $`Z_{1,1}Z_{1,2}`$, $`Y_{1,1}Y_{1,2}`$ |
| 5, 6 | $`Z_{1,0}Y_{2,0}`$, $`Y_{1,0}Z_{2,0}`$ |
| 7, 8, 9 | $`Z_{0,0}`$, $`X_{0,1}`$, $`Z_{0,2}`$ |

Each of the first three rows is a Bell measurement on a nearest-neighbor pair. Up to known signs, the products on bit sets $`\{1,2,3,4\}`$, $`\{5,6\}`$ and $`\{3,7,9\}`$ are stabilizers. The product on $`\{4,5,9\}`$ is logical Y up to a stabilizer. Every single flip except bit 8 violates at least one listed stabilizer parity. Flipping bit 8 leaves the displayed logical parity unchanged. No single flip can take one outcome support to the other. The general bound gives terminal distance two, with three simultaneous nearest-neighbor entanglers.
