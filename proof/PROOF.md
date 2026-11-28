# Q3145: Finite-q Levin–Lubinsky asymptotics

## Exact source
D. V. Gorbachev, [*Sharp Bernstein–Nikolskii inequalities for polynomials and entire functions of exponential type*, arXiv:2609.32072v1](https://arxiv.org/pdf/2609.32072v1#page=36), Section 7 item 1, p. 36: “Prove a Levin–Lubinsky type result for q ≠ ∞.” The univariate trigonometric-to-entire interpretation is specified after (27), p. 15. The [2021 Russian journal original](https://www.mathnet.ru/links/c501e7fc17d96198844fb490862be2c6/cheb1120.pdf) (DOI 10.22405/2226-8383-2021-22-5-58-110) likewise separates finite q. The latest English author version located is the September 2026 arXiv v1.

Let \(\mathcal T_n\) consist of sums of \(e^{ikx}\) for integer \(-n\le k\le n\), and let \(\mathcal E_\sigma\) consist of entire functions of exponential type at most \(\sigma\). Let \(C_{p,q}\) be the supremum of \(\|f\|_q/\|f\|_p\) over nonzero \(L^p\) functions in each class, using unnormalized integrals over one full period for trigonometric polynomials and over the line for entire functions. For every \(0<p<q<\infty\), we prove
\[
\lim_{n\to\infty} n^{1/q-1/p} C_{p,q}(\mathcal T_n)=C_{p,q}(\mathcal E_1).
\]
The right side is finite by the classical \(p\)-to-supremum Nikolskii inequality followed by integrating \(|f|^q\le\|f\|_\infty^{q-p}|f|^p\).

## Setup
Write \(b=1/p-1/q>0\), \(L=2\pi n\), and \(I=[-1/2,1/2]\). For \(P\in\mathcal T_n\), \(F(t)=P(t/n)\) has period \(L\), type at most 1, and norm ratio on \(LI\) equal to \(n^{-b}\|P\|_q/\|P\|_p\). Dilation on the line gives \(C_{p,q}(\mathcal E_\sigma)=\sigma^b C_{p,q}(\mathcal E_1)\).

Choose a real nonnegative Schwartz function \(K\) of type at most 1 and integral 1. For example, square the inverse Fourier transform of a nonzero real even smooth function supported in \((-1/2,1/2)\) and normalize its integral; we use angular frequency. For \(A\ge1\) define
\[
W_A(z)=\int_I A K(A(z-u))\,du.
\]
The Fourier integral shows that \(W_A\) is entire of type at most \(A\). On the real line \(0\le W_A\le1\), and away from the two endpoints \(W_A(t)\to\mathbf1_I(t)\) by the approximate identity property. For each \(r>0\), let
\[
e_r(A)=\int_{\mathbb R}|W_A(t)^r-\mathbf1_I(t)|\,dt .
\]
Then \(e_r(A)\to0\) by dominated convergence: outside \([-1,1]\), Schwartz decay gives \(W_A(t)\le C_M A(1+A(|t|-1/2))^{-M}\le C'_M(1+|t|)^{-M}\) uniformly in \(A\ge1\) for arbitrarily large \(M\); inside it the error is at most one. This works even for \(r<1\).

## Upper estimate: simultaneous translation
For a nonzero scaled polynomial \(F\), put \(M_r=\int_{LI}|F(t)|^r\,dt>0\). Define for \(s\in[0,L]\)
\[
E_r(s)=M_r^{-1}\int_{\mathbb R}|F(t+s)|^r
                  |W_A(t/L)^r-\mathbf1_{LI}(t)|\,dt .
\]
Its average over \(s\) is exactly \(e_r(A)\): periodicity gives \(\int_0^L|F(t+s)|^r ds=M_r\) for each \(t\), so Tonelli and \(t=Lu\) give the assertion. In particular some \(s\) satisfies \(E_p(s)+E_q(s)\le e_p(A)+e_q(A)=:\varepsilon_A\). Here \(E_r\) is continuous by dominated convergence for bounded \(F\). Using the same \(s\) for both norms is essential.

The nonzero entire function \(G(t)=F(t+s)W_A(t/L)\) has type at most \(1+A/L\) and belongs to every positive \(L^r\) by the decay just proved. Periodicity says \(\int_{LI}|F(t+s)|^r dt=M_r\). Thus
\[
(1-\varepsilon_A) M_r\le\|G\|_r^r\le(1+\varepsilon_A)M_r,\qquad r=p,q.
\]
For fixed large \(A\) with \(\varepsilon_A<1\), this gives the uniform estimate
\[
M_q^{1/q}/M_p^{1/p}\le
\frac{(1+\varepsilon_A)^{1/p}}{(1-\varepsilon_A)^{1/q}}
(1+A/L)^b C_{p,q}(\mathcal E_1).
\]
Take the supremum in \(F\), then the upper limit as \(n\to\infty\) with \(A\) fixed, and finally \(A\to\infty\). This proves the missing direction and does not require interpolation or compactness of extremizing sequences.

## Reverse estimate (known; direct verification)
Fix \(0\ne f\in\mathcal E_1\cap L^p\). The classical \(p\)-to-supremum bound ensures that \(f\) is bounded on the line and in \(L^q\). Choose a Schwartz function \(\psi\) of type at most 1 with \(\psi(0)=1\), by inverse Fourier transform of a normalized smooth bump. For \(0<h<1/2\), \(g(t)=f((1-h)t)\psi(ht)\) has type at most 1, rapid real-axis decay, and belongs to \(L^1\cap L^2\). A change of variable and dominated convergence show \(\|g\|_r\to\|f\|_r\) as \(h\to0\) for \(r=p,q\). The \(L^2\) Paley–Wiener theorem gives support \([-1,1]\) for \(\widehat g\); its continuous \(L^1\) representative vanishes pointwise outside that interval.

Periodize \(g\) by \(F_n(t)=\sum_{j\in\mathbb Z}g(t+jL)\). The absolute locally uniform convergence gives a continuous periodic function with Fourier coefficients \(\widehat g(k/n)/L\). By Fourier uniqueness it is a scaled trigonometric polynomial, since only \(|k|\le n\) can occur. On \(LI\), \(|t+jL|\ge(|j|-1/2)L\) for \(j\ne0\), so the difference \(F_n-g\) is uniformly \(O_{h,f,M}(L^{-M})\) for each \(M>1\). Its \(L^r(LI)\) size tends to zero. For \(r<1\) use \(\big||a+b|^r-|a|^r\big|\le |b|^r\) instead of the norm triangle inequality. Thus \(\|F_n\|_{L^r(LI)}\to\|g\|_r\) for \(r=p,q\). The lower limit of sharp ratios is at least \(\|g\|_q/\|g\|_p\), and letting \(h\to0\) and taking the supremum over \(f\) ends the proof.

## Prior-art comparison (2026-11-28)
- [Levin–Lubinsky, *Asymptotic Behavior of Nikolskii Constants for Polynomials on the Unit Circle*, §1](https://lubinsky.math.gatech.edu/Research%20papers/LevLubSharpNikolskiiJanuary2015.pdf) uses reciprocal constants. The finite-\(q\) upper estimate for the minimum \(\|P\|_p/\|P\|_q\) is the lower estimate for the supremum used here; their endpoint limit does not supply the other direction.
- [Ganzburg, *Sharp Constants of Approximation Theory I*, Theorems 1.2–1.3 and Conjecture 1.6, p. 5](https://arxiv.org/pdf/1901.04400#page=5) proves the finite-\(q\) lower limit inequality in greater generality and the full limit at \(q=\infty\). The identity-operator, univariate instance of Conjecture 1.6 is the issue here. No result is claimed here for derivatives or multivariate spectral sets.
- Gorbachev’s September 2026 text after (27) still reports only the finite-\(q\) lower estimate. Standard interpolation from \(q=\infty\) gives \(C_{p,\infty}(\mathcal E_1)^{1-p/q}\), not the sharp finite-\(q\) constant. Periodization alone transfers in the reverse direction. The simultaneous translation average supplies the missing bound.
- Searched exact problem/author names, finite-\(q\) sharp constants, Ganzburg’s conjecture number, and cutoff/periodization variants. No earlier proof of the missing bound was located; priority and peer review are not certified.
