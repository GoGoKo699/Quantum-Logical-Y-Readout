# Destructive logical Y readout

## Patch and fault model

Use the rotated planar surface code on a $`d\times d`$ grid with odd side length at least three and data qubits $`q_{ij}`$ indexed from zero. An interior plaquette with top-left coordinate $`(i,j)`$ has an $`X`$ check for $`i+j`$ even and a $`Z`$ check for $`i+j`$ odd. The weight-two $`X`$ checks lie on the left for odd starting row and on the right for even starting row. The weight-two $`Z`$ checks lie on the top for even starting column and on the bottom for odd starting column. This convention makes each complete row an $`X_L`$ representative and each complete column a $`Z_L`$ representative. We use $`Y_L=iX_LZ_L`$.

The input is supported on the ideal codespace. Readout consists of fixed on-site Pauli measurements and fixed Bell-basis measurements on disjoint pairs of sites. One Bell measurement uses a single entangling gate with local basis rotations and returns two bits. Every other measured site returns one bit. The patch is consumed by the readout, and unmeasured sites can be discarded.

For a bit-flip fault, charge each flipped report separately. For a circuit-location fault, allow a Pauli fault at any one-qubit location or at a two-qubit entangling location, or a flipped report at a measurement location. In a direct Bell block, a single Pauli fault at its entangling gate can realize any subset of its two report flips. There is no propagation between blocks. The circuit-location distance therefore counts differing blocks, one per Bell pair and one per measured singleton. This circuit-location model starts with an ideal encoded input and covers faults during this destructive readout. The preparation and error-correction history are outside the model.

Let $`C_+`$ and $`C_-`$ be the full supports of ideal raw records for the two logical $`Y_L`$ eigenstates. Define the bit distance as the minimum Hamming distance between these supports. Define the location distance as the minimum number of blocks in which two such records differ. With distance $`D`$, fewer than $`D`$ faults cannot cause an undetected logical flip. The decoder can correct up to $`\lfloor(D-1)/2\rfloor`$ faults of the specified type.

### Raw-record criterion

Write $`M(b)`$ for the product of the measured Pauli generators selected by a binary vector $`b`$. For a fixed logical eigenstate, the probability of a record equals the binary Fourier transform of $`\langle M(b)\rangle`$. A product that anticommutes with a stabilizer has zero expectation. Products acting as stabilizers give shared deterministic parity checks, and products acting as $`Y_L`$ give deterministic parities with opposite signs on the two eigenstates. Products acting as $`X_L`$ or $`Z_L`$ have zero expectation on either eigenstate. The remaining Fourier coefficients are characters of the group of deterministic parity checks. Thus each record support is a uniform affine space defined by those parity checks. A report-flip vector connects the two supports exactly when it preserves the shared checks and flips the logical parities.

## A one-layer circuit with tunable distance

Choose $`1\le r\le d`$. For each $`i\in\{0,\ldots,r-1\}`$, use the logical parity representative $`L_i=iX(\mathrm{row}\ i)Z(\mathrm{column}\ i)`$, where $`X(A)`$ and $`Z(A)`$ denote Pauli products on a set $`A`$. Measure the following observables.

| Sites | Measurement |
| --- | --- |
| $`q_{ii}`$ | $`Y_{ii}`$ |
| $`(q_{ij},q_{ji})`$ for $`i\lt j\lt r`$ | $`X_{ij}Z_{ji}`$ and $`Z_{ij}X_{ji}`$ |
| $`q_{ij}`$ with $`i\lt r\le j`$ | $`X_{ij}`$ |
| $`q_{ji}`$ with $`i\lt r\le j`$ | $`Z_{ji}`$ |

The pair observables commute. For sites $`a=q_{ij}`$, $`b=q_{ji}`$, apply $`H_b`$, then CNOT from $`a`$ to $`b`$, then $`H_a`$, and measure both sites in $`Z`$. The two bits report $`X_aZ_b`$ and $`Z_aX_b`$, respectively. The first contributes to $`L_i`$ and the second to $`L_j`$.

Multiply the reports belonging to each $`L_i`$. Each resulting parity is an ideal logical $`Y_L`$ outcome, and the parities use disjoint sets of reports. The circuit needs $`\binom r2`$ entanglers, one entangling layer with the specified couplers, no extra qubits, and $`2rd-r^2`$ reported bits. The longest coupler has Manhattan length $`2(r-1)`$ for $`r\ge 2`$ in this layout.

### Exact bit and location distances

Any difference between opposite-label ideal records flips all $`r`$ parities. A report flip affects at most one of these parities, and a location fault affects at most two. This gives the lower bounds $`r`$ and $`\lceil r/2\rceil`$.

To verify the matching upper bounds against the full raw record, let $`u`$ be the binary grid of the $`X`$ support of a product of measured generators and let $`w`$ be the transpose of its $`Z`$ support. Both are zero below row $`r-1`$. Inside the leading $`r\times r`$ square, $`u=w=t`$, where each coordinate of $`t`$ selects the report for $`X_{ij}Z_{ji}`$ or $`Y_{ii}`$. On the two wings of the measured region, their entries can be chosen independently.

For this product to commute with all code checks, $`u`$ must satisfy each $`Z`$ check and $`w`$ each transposed $`X`$ check. Transposition preserves the checkerboard parity of each interior plaquette. The two sets of interior constraints therefore cover all plaquettes inside the leading square and give

```math
t_{ij}+t_{i+1,j}+t_{i,j+1}+t_{i+1,j+1}=0\pmod 2.
```

In addition, the top $`Z`$ boundary checks and the transposed left $`X`$ boundary checks impose $`t_{0j}=t_{0,j+1}`$ for every adjacent pair inside the square. It follows that $`t_{ij}=a_i`$ is constant along each square row. The logical $`X`$ component of the measured Pauli product is $`\sum_i a_i`$, as obtained by comparing $`u`$ with the column-zero $`Z_L`$ representative. Every measured generator commutes with the $`L_i`$, so compatible products act on the code as either identity or logical $`Y_L`$. Consequently, any error vector supported inside the square with exactly one flipped report in each row preserves all stabilizer parities and flips the logical label.

Flipping the $`r`$ diagonal reports is one such vector. Pair the rows arbitrarily and flip both reports in the Bell block for each row pair, adding one diagonal report if $`r`$ is odd. This is another such vector and costs $`\lceil r/2\rceil`$ locations. Hence

```math
D_{\mathrm{bit}}=r,\qquad D_{\mathrm{location}}=\left\lceil\frac r2\right\rceil.
```

### Scope of the gate bounds

The gate count is optimal for a depth-one architecture that provides $`r`$ logical $`Y`$ parity representatives on pairwise disjoint sets of reported bits. The argument applies to any one-logical-qubit CSS code. Every physical $`Y_L`$ representative has an $`X`$ component in the nontrivial logical-$`X`$ class and a $`Z`$ component in the nontrivial logical-$`Z`$ class. Taking the $`X`$ component of one representative and the $`Z`$ component of another gives odd overlap. Their physical supports must therefore intersect. When the reports are disjoint, an intersection can occur only in a two-qubit entangling block where the two representatives use different reported bits. Each such block witnesses at most one pair of representatives. There are $`\binom r2`$ pairs.

A weaker bound allows arbitrary raw-record decoding. If a fixed disjoint-block circuit uses $`m`$ entangling blocks, omit all $`2m`$ of their reports. The surviving outcomes come from product-Pauli measurements. If they give access to logical $`Y`$, the [planar product-basis obstruction](locality.md) supplies opposite-label raw records at distance one. The obstruction also holds when some sites are omitted, because one may complete the product basis, apply the obstruction, and project onto the retained sites. If the surviving outcomes lack access to logical $`Y`$, their two ideal distributions coincide by the raw-record criterion. Lifting a pair of these surviving records to the original supports adds at most $`m`$ locations or $`2m`$ bits. Thus

```math
D_{\mathrm{location}}\le m+1,\qquad D_{\mathrm{bit}}\le 2m+1.
```

The quadratic gate lower bound uses the disjoint-representative condition. The linear bounds apply to decoded distances without that condition.

## A single Bell gate at location distance two

On any odd patch with $`d\ge 3`$, a different choice of strings reaches location distance two using one Bell gate of Manhattan length two. Pair $`a=q_{1,0}`$ and $`b=q_{1,2}`$ and measure $`B_A=Z_a X_b`$ and $`B_B=X_a Z_b`$.

Use the following $`X`$ and $`Z`$ supports for the logical parities $`A`$ and $`B`$.

| Support | Sites |
| --- | --- |
| $`A_X`$ | $`\{(0,0),(0,1)\}\cup\{(1,j):2\le j\lt d\}`$ |
| $`A_Z`$ | $`\{(i,0):0\le i\lt d\}`$ |
| $`B_X`$ | $`\{(1,0)\}\cup\{(2,j):1\le j\lt d\}`$ |
| $`B_Z`$ | $`\{(0,2),(1,2)\}\cup\{(i,1):2\le i\lt d\}`$ |

The diagonal steps of $`A_X`$ and $`B_X`$ pass through the $`Z`$ plaquettes at $`(0,1)`$ and $`(1,0)`$, respectively. The diagonal step of $`B_Z`$ passes through the $`X`$ plaquette at $`(1,1)`$. Each string meets every check of the opposite type an even number of times. The strings connect the same boundary types as the corresponding straight strings and represent $`X_L`$ and $`Z_L`$. The two logical $`Y`$ representatives use $`B_A`$ and $`B_B`$, respectively, and their remaining factors are on disjoint sites. Measure those factors as single-site Paulis, including $`Y`$ at $`q_{0,0}`$ and $`q_{2,1}`$. Also measure $`Y`$ on $`q_{1,1}`$.

The product of the top-left $`X`$ plaquette, the top $`Z`$ boundary check on columns zero and one, and the $`Z`$ plaquette at $`(0,1)`$ gives a compatible stabilizer

```math
S=-Y_{00}X_{01}Z_{02}B_B Y_{11}.
```

A single fault outside the Bell block flips at most one logical parity. A single fault in the Bell block can flip both parities only by flipping both Bell reports, which changes the syndrome of $`S`$. Reject if the two logical parities disagree or the stabilizer check fails. One fault cannot produce an accepted record with the wrong logical label. The physical logical $`X(A_X)`$ flips exactly $`Y_{00}`$ and $`B_B`$, which connect opposite ideal supports across two locations and two bits. This proves $`D_{\mathrm{bit}}=D_{\mathrm{location}}=2`$ and attains the general location bound at $`m=1`$.

Manhattan length two is minimal for location distance two with one entangler in this terminal model. At length one the [nearest-neighbor obstruction](locality.md) gives location distance one.

The [measured bridge layout](routing.md#a-measured-bridge-for-the-single-bell-circuit) implements this range-two pair with nearest-neighbor gates. The [independent report-noise analysis](noise.md) gives the optimal decoding behavior for the row-and-column circuit under a stochastic fault model.
