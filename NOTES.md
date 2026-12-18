# Proof checks and sources

## Which conjectures are involved?

- Kátai [1969, equation (1.3)](https://publi.math.unideb.hu/paper/3100/download/10_5486_PMD_1969_16_1-4_02.pdf) and Erdős and Kátai [1969, page 313](https://www.renyi.hu/~p_erdos/1969-11.pdf#page=1) explicitly attribute the fixed-iterate mean conjecture to Bellman and Shapiro. They cite the [1948 paper](https://doi.org/10.2307/1969281). The wording used here follows the 1969 sources. The full 1948 text was unavailable for direct comparison.
- [Ivić, equation (2.6)](https://www.wi-academy.org/publishing/files/published/3zsx439318b46m.pdf#page=2) reviews the cases through four iterations. [Kátai and Subbarao](https://mathematica-pannonica.ttk.pte.hu/articles/mp15-1/mp15-1-127-140.pdf) discuss the distribution of the second iterate.
- [Campbell, arXiv:2605.00695v2, page 20](https://arxiv.org/pdf/2605.00695v2#page=20) distinguishes the ordinary mean conjecture (49) from the reciprocal conjecture (50). The latter is stated for every fixed integer at least two. The arithmetic mean statement in (49) involves a positive constant depending on the iterate.
- [Campbell, hal-04276421v1, pages 7 and 13](https://hal.science/hal-04276421/document#page=14) asks for the limit of the central expression in (20). The geometric mean lies between the harmonic and arithmetic means. Their known orders already force a logarithmic leading coefficient of 1. The product constant in (28) requires more information.

## Points to check in the draft

1. For the lower bound, a fixed short interval usually contains numbers with a range of possible counts of large prime factors. Lemma 3 gives a lower bound for a bounded block of counts. Lemma 4 chooses a power of two after the count is known. Each pair consisting of the input and that power of two has a unique output. When passing to the global sum the multiplicity is at most the size of the finite family. The constants may depend on the number of iterations.
2. In the two-step identity the common prime factors of the squarefree part and the multiplier must be removed. These are precisely the primes in $t$. The multiplier and squarefull divisor may still share primes. The transition in (20) uses the full exponents in their product.
3. Proposition 6 controls negative moments too. In the tails one may use $1\le d_k(n)\le d(n)$ for $k\ge1$. At the terminal step $k=0$ a bound on $v^q$ with negative $q$ only applies on the central blocks. The proof never invokes the uniform proposition for $k=0$.
4. [Matomäki, Radziwiłł and Tao, Theorem A.1](https://arxiv.org/pdf/1503.05121#page=20) supplies a short-interval mean-square estimate. Its application in (19) averages the location of the interval. The exceptional centres cannot simply be dropped at the next scale. Theorem 2 changes the averaging measure at every level.
5. In Theorem 9 the two-sided moment bounds give uniform integrability for both the reciprocal and logarithmic test functions. The fourth iterate needs the global local law for the first transition and only concentration on short intervals for the second.
6. The parity model at the end of Section 7 explains why weak convergence and a pointwise upper bound leave room for a change in the leading coefficient. It is a model distribution only.

## Finite checks

The Python program uses no downloaded data. It compares direct divisor counts with the two-step identity on 196,608 pairs, checks 155,200 choices of the multiplier and shift, and verifies the squarefull enumeration against direct factorization through 50,000. Its calculation of the constants uses all 21,044 squarefull integers through 100,000,000. The bound on the omitted mass follows from (20) being a probability transition. The additional bound for the logarithmic tail is proved after (29).

## Companion paper

The [second draft](exceptional-intervals.pdf) uses the first draft at [commit f8ab7a5](https://github.com/LetianCheng-Math/bellman-shapiro-iterates/tree/f8ab7a54f5178f76ffa12a70dbbe398bb356c78a). The equation and proposition numbers in reference [1] refer to that version.

1. **Sections 2 and 3.** The exceptional-set argument uses [Gafni and Tao, Tables 1 and 2](https://arxiv.org/pdf/2505.24017#page=8). It applies the zero estimates to the Dirichlet series for the squarefree counts. At a horizontal join the zero-free disk is justified by the block with the smaller rightmost real part. Decay in the centre variable is charged to the other block. The common exceptional set is obtained by diagonalizing over countably many smooth tests and positive integer dilations.
2. **Section 4.** The comparison of prescribed counts uses the product decomposition from [Matomäki and Teräväinen, Section 5.1](https://arxiv.org/pdf/1911.09076#page=13) and the estimates in [Matomäki, Pandey, Pliego, Teräväinen and Wang, Sections 7 and 9](https://arxiv.org/pdf/2610.09567#page=31). Their Möbius theorem by itself does not imply a local limit law for the number of distinct prime factors.
3. **Section 5.** Lemma 8 uses the large-value bounds in [Section 2 of the latter paper](https://arxiv.org/pdf/2610.09567#page=6). A global fourth moment controls the singled-out interval polynomial. The other two factors use a global count and a count in a frequency interval of length $X/H$. The distinction between these counts is needed for the exponent $7/12$.
4. **Section 6.** The two-length test and the frequency test are equivalences. Equidistribution modulo each fixed integer is a sufficient condition for the sixth iterate. Its parity case alone would give cancellation of the Möbius function on every square-root interval. No such cancellation is assumed in the unconditional results.

The exact rational checks in `check_exponents.py` cover all eleven ranges of the energy bound and the arithmetic of the frequency estimates. They do not verify the analytic estimates, the external inputs or the limiting arguments.

## Literature search

The December 2026 search covered the cited papers, OpenAlex titles and citation records, arXiv, HAL, and public GitHub code, repositories, issues and commit descriptions. Queries included Bellman, Shapiro, Kátai, the iterated divisor function, iterated logarithms, reciprocal means, and both Campbell identifiers. The search also checked the file lists of [MathNotSlop](https://github.com/alexlegeartis/MathNotSlop/tree/e2bbe437d3b7b46fea997ce0022f329753b8a96d), [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/efb850ac97d80e895b3fca0b049ac4c741463e55) and [kiwi-math-slopdrop](https://github.com/aadrianvv/kiwi-math-slopdrop/tree/571eec0e8145a80d891a1ed5501ad810d8a87c27).

A number of matches use “iterated divisor function” for Dirichlet convolution powers or for the sum of divisors. Neither definition coincides with the composition used here. No earlier proof of the all-iterate order estimates or disproof of (50) was identified. This is a limited search. Priority remains subject to further checks, particularly for recent work and unindexed manuscripts.
