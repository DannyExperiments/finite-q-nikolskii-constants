# Claims and evidence

| Claim | Evidence | Scope |
| --- | --- | --- |
| The finite-q sharp-constant limit holds | [Analytic proof](proof/PROOF.md), [referee report](audits/REFEREE.md) | \(0<p<q<\infty\), univariate, unweighted |
| Same shift controls both errors | [Upper estimate](proof/PROOF.md#upper-estimate-simultaneous-translation) | Continuous translation, all positive finite exponents |
| Finite version of common-shift selection | [Lean file](formalization/Simultaneous.lean), [axioms](receipts/lean-axioms.txt) | Equal-weight finite samples with natural-number errors |
| Finite cyclic diagnostic | [Script](verification/check_translation.py), [output](receipts/translation-check.txt) | 256 four-point positive inputs |
| Prior literature overlap | [Primary literature comparison](audits/REFEREE.md#primary-literature-and-exact-comparison) | Previously established lower estimate and endpoint |
