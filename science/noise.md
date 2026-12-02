# Independent report noise

Each raw report from the [row-and-column circuit](readout.md) independently flips with probability $`p`$. The two logical labels are equally likely. The Bell gates and encoded input are ideal in this model.

## Full corner

When $`r=d`$, the reported-bit square is the entire raw record. The compatible measured products are exactly the products of whole row parities, by the raw-support calculation in the [distance proof](readout.md#exact-bit-and-location-distances). Within a fixed label, the raw record is uniform subject to the $`d`$ prescribed row parities. Independent report flips preserve uniformity conditional on the noisy row parities. The latter contain all the information about the logical label.

Each row has $`d`$ reports. The expected product of its noise signs is $`\beta=(1-2p)^d`$. Thus the $`d`$ observed row parities are independent signs, each agreeing with the label with probability $`(1+\beta)/2`$. Majority vote is maximum likelihood for $`0\lt p\lt 1/2`$. Its exact probability of success is

```math
\Pr\!\left\{\mathrm{Binomial}\!\left(d,\frac{1+\beta}{2}\right) \gt  \frac d2\right\}.
```

The distance parameter $`d`$ is odd, so there is no tie. For $`n`$ independent signs with means $`\pm\beta`$, Hoeffding's inequality gives a majority error at most $`\exp(-n\beta^2/2)`$. When $`\beta\to 0`$, the relative entropy between the two joint laws is $`n\beta\log[(1+\beta)/(1-\beta)]=O(n\beta^2)`$. Pinsker's inequality then gives a decoding advantage tending to zero if $`n\beta^2\to 0`$.

At any fixed $`0\lt p\lt 1/2`$, the optimum probability of correct decoding tends to $`1/2`$ as $`d\to\infty`$. If $`p=c\log(d)/d`$ with fixed $`c\gt 0`$, it tends to one for $`c\lt 1/4`$ and to $`1/2`$ for $`c\gt 1/4`$. In the critical window

```math
p=\frac{\log d+s}{4d},\qquad s\in\mathbb{R}\text{ fixed},
```

the row bias satisfies $`\sqrt d\,\beta\to e^{-s/2}`$. The sum of the row signs, aligned with the true label and divided by $`\sqrt d`$, has mean tending to $`e^{-s/2}`$ and variance tending to one. The binomial central limit theorem gives an asymptotic optimum probability of success of $`\Phi(e^{-s/2})`$, where $`\Phi`$ is the standard normal cumulative distribution function.

## Partial corner

Suppose the decoder is also given all ideal reports in the two wings outside the leading $`r\times r`$ square. The wing distribution is independent of the logical label because every compatible product supported only on the wings has logical exponent zero. Given the ideal wing reports, the ideal inner square is uniform subject to its $`r`$ row parities. Each of these parities is set by the logical label times a known parity of the ideal wing reports. To see that there are no other constraints on the inner square, the [distance proof](readout.md#exact-bit-and-location-distances) shows that every compatible product restricts there to a union of full rows. The $`r`$ logical representatives realize all individual row constraints once the wings are fixed.

The decoder with the extra ideal information therefore sees $`r`$ independent parity observations with bias $`(1-2p)^r`$. At fixed $`0\lt p\lt 1/2`$, its optimum success tends to $`1/2`$ if $`r\to\infty`$. For bounded $`r`$, its success is bounded away from one because each parity can flip with nonzero probability. This upper bounds the full noisy-record decoder and precludes asymptotically reliable decoding for any choice of $`r`$ at fixed $`p`$ in this family.

The [staggered row circuit](staggered-row-readout.md) replaces some of the final product reports with Bell reports. Its additional cross-row constraints give a fixed-noise threshold with the same transpose fold, including under [local-stochastic circuit faults](circuit-faults.md).
