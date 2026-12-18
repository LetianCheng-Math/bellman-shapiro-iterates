# The order of magnitude in the Bellman–Shapiro conjecture

**Letian Cheng** · Research draft · 18 December 2026

[Paper](bellman-shapiro.pdf) · [LaTeX source](bellman-shapiro.tex) · [Verification program](verify.py) · [Proof checks and sources](NOTES.md)

Let $d(n)$ count the positive divisors of $n$. Write $d_k$ for its $k$-fold composition and $\log_k$ for the $k$-fold natural logarithm. For example, $d_2(12)=d(6)=4$.

## Results

For every fixed integer $k\ge1$ and every fixed real $q$, the draft proves

$$
\frac{1}{x}\sum_{n\le x}d_k(n)^q \asymp_{k,q}
\begin{cases}
(\log_k x)^{2^q-1} & k\text{ odd},\\
(\log_k x)^q & k\text{ even}.
\end{cases}
$$

- **First moments.** The mean has order $\log_k x$ for every fixed $k$. Theorem 2 gives a limiting constant after averaging the absolute error in a specified iterated logarithmic variable. For $k=5,6$ this variable is $u=\log\log x$.
- **Reciprocals.** [Campbell's 2026 preprint, equation (50)](https://arxiv.org/pdf/2605.00695v2#page=20) predicts order $1/\log_k x$ for the reciprocal mean at every $k\ge2$. The odd cases $k\ge3$ have order $1/\sqrt{\log_k x}$, which disproves that extension. Theorem 9 proves the proposed asymptotic at $k=4$. The previously proved $k=2$ case stands.
- **Geometric means.** Equation (28) gives the multiplicative constant for the geometric mean of $d(d(n))$. The coefficient in the logarithmic limit asked about on page 13 of [Campbell's 2023 preprint](https://hal.science/hal-04276421v1) is $1$. The leading coefficient also follows from the 2026 reciprocal theorem and the classical second-iterate mean.

**Open point.** The Bellman–Shapiro conjecture asks for pointwise convergence of $\sum_{n\le x}d_k(n)/(x\log_k x)$ to a positive constant. This draft does not establish that convergence for $k\ge5$. Section 7 gives two sufficient estimates and distinguishes them from the results proved here.

## Proof and verification

For a squarefree argument, applying $d$ twice gives one plus the number of distinct prime factors. A short-interval sieve prescribes the number of small prime factors within a bounded error. Lemma 4 constructs finitely many input multipliers that absorb the error and carry a prescribed multiplier into the next two iterations.

Run the following commands with Python 3.10 or later and a standard LaTeX installation.

```sh
python verify.py
pdflatex -halt-on-error bellman-shapiro.tex
pdflatex -halt-on-error bellman-shapiro.tex
```

The program checks finite identities and encloses the constants in (29). The asymptotic arguments are mathematical proofs in the draft. They have not been formalized in Lean or independently refereed.

The [earlier stopping-time project](https://github.com/LetianCheng-Math/erdos-katai-divisor-iterations) studies how many iterations are required to reach 2. The present paper studies the values after a fixed number of iterations.
