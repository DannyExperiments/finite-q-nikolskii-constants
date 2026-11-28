# Finite-q Levin–Lubinsky asymptotics for sharp Nikolskii constants

[![Repository verification](https://github.com/DannyExperiments/finite-q-nikolskii-constants/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/finite-q-nikolskii-constants/actions/workflows/verify.yml)
[![Partial Lean check · finite common shift](https://github.com/DannyExperiments/finite-q-nikolskii-constants/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/finite-q-nikolskii-constants/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/finite-q-nikolskii-constants/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/finite-q-nikolskii-constants/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24638403-blue)](https://doi.org/10.5281/zenodo.24638403)

For every \(0<p<q<\infty\), the sharp \(L^p\)-to-\(L^q\) constant for univariate trigonometric polynomials of degree at most \(n\), divided by \(n^{1/p-1/q}\), tends to the sharp constant for entire functions of exponential type at most one. This includes \(p,q<1\).

[Proof](proof/PROOF.md) · [PDF manuscript](paper/main.pdf) · [Independent referee review](audits/REFEREE.md) · [Worked visual example](figures/README.md)

![An animation of one period sliding through the entire window and the error in each of two norm integrals.](figures/guide.gif)

A smooth entire window introduces a small bandwidth cost. Averaging the two relative errors over a full period gives one translation that preserves both norm integrals to the required precision. This is the missing upper bound in Gorbachev’s univariate finite-\(q\) question and Levin–Lubinsky’s unit-circle conjecture. [Gorbachev, §7(1)](https://arxiv.org/pdf/2609.32072v1#page=36) · [Levin–Lubinsky, (1.5)](https://doi.org/10.1007/s40315-015-0113-3)

Internal mathematical review completed. The [partial Lean check](formalization/README.md) verifies the finite common-shift selection principle. The continuous averaging and analytic limit are proved in the manuscript. Workflow links refer to the intended repository, and the DOI is reserved for a future deposit. [AI contributions](AI_DISCLOSURE.md)
