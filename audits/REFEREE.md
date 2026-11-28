# Q3145 independent referee review

**Verdict.** The proof establishes the univariate trigonometric-to-entire Levin–Lubinsky limit for every \(0<p<q<\infty\), including \(0<p<q<1\). It answers Gorbachev’s §7(1) in the univariate identity-operator setting specified after (27), and implies the original unit-circle conjecture of Levin and Lubinsky. Confidence in mathematical correctness and source fit is high. Confidence that no earlier proof exists is moderate. The literature search found the missing inequality repeatedly identified as open and found no exact collision within the checked sources.

**Reviewed artifact.** The ZIP at catalog-Q3145-finite-q-Levin-Lubinsky.zip has SHA-256 c491a28a9d0ce6eed9eef621d53b4d1230ad886dc582a52e3fdda5e2bb21ce90. Archive integrity and all three internal SHA-256 manifest entries match. The proof entry has SHA-256 ed3b76f2264db33a4543c746ddf50628e3b268d0f4cd65065f74dd94ad971da7.

## Checked diagram

~~~text
    original circle             enlarged circle (period L=2πn)
    P on [-π,π]        t=nx    F(t)=P(t/n)
                         │
                         ▼
              copies of the same p- and q-mass
     ... | [-3L/2,-L/2] | [-L/2,L/2] | [L/2,3L/2] | ...
                             center box LI
                  translate F by one common s ∈ [0,L]
        W_A(t/L) = smooth entire window concentrated on LI
                         │ multiply
                         ▼
              G(t)=F(t+s)W_A(t/L) on the real line
              bandwidth ≤ 1+A/L, both masses preserved
                         │ sharp entire inequality + dilation
                         ▼
                   normalized periodic limsup ≤ C_E
~~~

The box labels come from \(I=[-1/2,1/2]\) and \(LI+jL\), \(j\in\mathbb Z\). The whole real line is covered up to interval endpoints. The window is the convolution of the indicator of \(I\) with \(A K(A\cdot)\), then rescaled by \(L\). Integrating the mass of \(F(t+s)\) over one complete cycle in \(s\) gives the same \(M_r\) at every \(t\). This confirms that the central box and all window leakage can be handled in one translation average for each \(r\), with a common translation obtained by summing the two errors.

## Mathematical audit

1. Set \(b=1/p-1/q>0\). Unnormalized Lebesgue integration gives \(M_r=n\|P\|_r^r\) under \(t=nx\), hence \(M_q^{1/q}/M_p^{1/p}=n^{-b}\|P\|_q/\|P\|_p\). Dilation is a bijection \(\mathcal E_1\cap L^p \to\mathcal E_\sigma\cap L^p\), \(f\mapsto f(\sigma\,\cdot)\), so the sharp constant scales by \(\sigma^b\). Boundedness on the line for every \(p>0\) follows from the entire Nikolskii estimate at \(q=\infty\), and then \(L^p\) implies \(L^q\) by multiplying the integrand \(|f|^p\) by \(\|f\|_\infty^{q-p}\). Positivity follows from admissible nonzero Schwartz functions of the given type. The necessary all-\(p\) boundedness estimate is explicit in Ganzburg’s formula (1.16), credited to Nessel–Wilmes. [Ganzburg I, pp. 4–5](https://arxiv.org/pdf/1901.04400#page=4).

2. The inverse transform of a real, even \(C_c^\infty((-1/2,1/2))\) bump is real on \(\mathbb R\). Its entire square has type at most 1, is a nonnegative real-axis Schwartz function, and has positive finite integral. The resulting normalized \(K\) yields \(0\le W_A\le 1\) on \(\mathbb R\) and \(W_A\) of type at most \(A\). For \(|t|>1\), \(W_A(t)\le C_M A^{1-M}(|t|-1/2)^{-M}\), uniformly dominated for \(A\ge1\) and \(M\ge1\). Taking \(Mr>1\) supplies an integrable majorant for \(W_A^r\) for arbitrarily small \(r>0\). Away from the two endpoints the approximate identity converges pointwise to the indicator. This checks the full error \(e_r(A)=\int_{\mathbb R}|W_A^r-\mathbf1_I|\to0\), including the tails.

3. With \(E_r(s)\) as defined in the proof, Tonelli first gives
   \[
   \frac1L\int_0^L E_r(s)\,ds
    =\frac1L\int_\mathbb R|W_A(t/L)^r-\mathbf1_{LI}(t)|\,dt=e_r(A).
   \]
   The cancellation of \(M_r\) occurs because the integrand \(|F(t+s)|^r\) is periodic in \(s\). Each \(M_r>0\), including for a constant polynomial. \(E_p+E_q\) is continuous on a compact interval and a minimum lies below its average. Thus the same shift preserves both integrals to relative error at most \(e_p+e_q\), regardless of whether their mass concentrates in separate parts of the period. Recovering powers \(1/p\) and \(1/q\) requires only monotonicity. The cutoff product has the claimed type and lies in both spaces. The resulting bound is uniform in the input polynomial. Taking \(n\to\infty\) for fixed \(A\), then \(A\to\infty\), gives the sharp inequality in the missing direction.

4. For the reverse direction, fix \(f\), and set \(g_h(t)=f((1-h)t)\psi(ht)\). Type adds to at most 1, and along the real line boundedness of \(f\) and rapid decay of \(\psi\) give rapid decay of \(g_h\) for each \(h>0\). Substitution \(u=(1-h)t\) gives convergence of each \(r\)-power integral by the integrable majorant \(\|\psi\|_\infty^r|f(u)|^r\), with the Jacobian tending to 1. The \(L^2\) Paley–Wiener theorem then applies to \(g_h\), even if \(f\) was originally only known to be in \(L^p\). Its \(L^1\) Fourier transform is continuous, and thus vanishes everywhere off \([-1,1]\). With the convention \(\widehat g(\xi)=\int g(t)e^{-it\xi}dt\), the periodization has \(k\)th coefficient \(\widehat g(k/n)/L\). Folding the integral is legitimate by absolute convergence. Fourier uniqueness gives the claimed trigonometric polynomial including possible boundary modes. On \(LI\) the sum of translated tails is \(O(L^{-M})\) for any \(M>1\), so the \(r\)-power error integral is \(O(L^{1-Mr})\) with \(M>1/r\). For \(0<r<1\) the subadditivity estimate \(\big||a+b|^r-|a|^r\big|\le|b|^r\) converts this to convergence of the integrals. For \(r\ge1\) the norm triangle inequality applies. The norm ratio then converges because \(g_h\ne0\) by analyticity. Letting \(h\downarrow0\) and taking the supremum completes the reverse bound. [Ganzburg I, Lemma 2.1(c) and Remark 2.2](https://arxiv.org/pdf/1901.04400#page=6).

5. The theorem covers the nontrivial finite-q Nikolskii range. For \(q=p\) both identity-operator ratios are 1. For finite \(q<p\), \(L^p\) membership on the line need not imply \(L^q\) membership, and the circle-to-line statement with a finite sharp limit is outside the Nikolskii problem. The \(q=\infty\) endpoint is established in prior work. The univariate result also holds for the real-valued classes separately by taking a real-even \(\psi\) and using that the upper-bound window is real on the line. Equality of real and complex sharp constants is a different question. [Gorbachev, pp. 9–10 and 15](https://arxiv.org/pdf/2609.32072v1#page=10), [Ganzburg I, Remark 1.7](https://arxiv.org/pdf/1901.04400#page=5).

## Primary literature and exact comparison

- Gorbachev’s September 2026 author version says after (27) that the finite-q analogue in this trigonometric-to-entire setting only has the lower estimate, then poses the question in §7(1). The packet supplies its upper estimate for the identity operator. The surrounding survey treats other geometries and differential operators as well. The verified result is the exact univariate identity-operator analogue of (27). [Gorbachev, discussion after (27), p. 15](https://arxiv.org/pdf/2609.32072v1#page=15), [Gorbachev, §7(1), p. 36](https://arxiv.org/pdf/2609.32072v1#page=36).
- Levin–Lubinsky Theorem 1 gives the reciprocal inequality for finite \(q\), and (1.5) explicitly asks for equality. Their \(\Lambda_{N,p,q}\) uses normalized arc measure and analytic polynomial degree \(\le N-1\). For \(N=2n+1\), multiplying a Laurent polynomial by \(e^{inx}\) preserves its modulus and gives analytic degree at most \(2n\), so \(\Lambda_{2n+1,p,q}=(2\pi)^{-b}/C_{p,q}(\mathcal T_n)\). Multiplying by \((2n+1)^b\) gives limit \(\pi^{-b}/C_{p,q}(\mathcal E_1)=1/C_{p,q}(\mathcal E_\pi)\), the constant in (1.5). The even \(N\) subsequence follows by squeezing \(\Lambda_{N,p,q}\) between the adjacent odd-index constants, using domain inclusion and \((N\pm1)^b/N^b\to1\). This also checks the potentially misleading degree and \(2\pi\)-normalization factors. [Levin–Lubinsky, §§1 and 3](https://lubinsky.math.gatech.edu/Research%20papers/LevLubSharpNikolskiiJanuary2015.pdf).
- Ganzburg–Tikhonov (2017) uses precisely this unnormalized formulation, with derivative order \(s\) allowed. It proves the finite-q lower estimate and the \(q=\infty\) equality. Ganzburg I Theorem 1.2 and Theorem 1.3 do the corresponding work for centrally symmetric convex spectral bodies \(V\) and homogeneous constant-coefficient differential operators \(D_N\). Our exact case of Conjecture 1.6 is \(m=1\), \(V=[-1,1]\), \(N=0\), and \(D_0=I\). Ganzburg’s real parameter \(a\) is equivalent to \(n=\lfloor a\rfloor\) here, because the polynomial space is unchanged and \((a/n)^{-b}\to1\). Part IV, Example 7.2 and the discussion after Example 7.4, still identify the strict finite-q upper bound as missing. [Ganzburg–Tikhonov](https://link.springer.com/article/10.1007/s00365-016-9363-1), [Ganzburg I, p. 5](https://arxiv.org/pdf/1901.04400#page=5), [Ganzburg IV, pp. 36, 39–40](https://arxiv.org/pdf/2002.10512#page=36).
- Nearby localization and asymptotic results have different targets. Gorbachev–Martyanov’s 2019 interrelation theorem treats a supremum norm in the numerator. Gorbachev’s July 2026 Fejér-kernel localization theorem compares best weighted approximation errors for fixed input functions. Those are useful precedents for cutoff methods. The finite-q upper bound above instead needs a window that preserves both norm integrals of each periodic input uniformly, which is supplied by the common-shift estimate. [Gorbachev–Martyanov, abstract and full paper](https://www.mathnet.ru/php/archive.phtml?jrnid=cheb&option_lang=eng&paperid=804&wshow=paper), [Gorbachev, July 2026, Theorem 1](https://arxiv.org/pdf/2607.02669#page=2).

Search included English and Russian variants of the finite-q and Levin–Lubinsky wording, the exact Ganzburg conjecture number, and localization/window/periodization terms. No primary source checked contains the full strict finite-q equality for the same periodic and entire spaces. Priority remains open to new literature evidence. The substantive new inequality in this packet is the periodic limsup bound. The lower bound, endpoint, and general fact of cutoff localization have established precedents.
