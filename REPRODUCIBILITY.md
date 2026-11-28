# Reproducibility

From the repository root, verify the package hashes and replay the exact discrete check.

    shasum -a 256 -c SHA256SUMS.txt
    python3 -IB verification/check_translation.py

Compare output with receipts/translation-check.txt. The finite cyclic diagnostic uses only Python’s standard library. The analytic result is established in the manuscript. [PDF build](paper/BUILD.md) · [Lean replay](formalization/README.md) · [Visual rebuild](figures/README.md)
