# Manuscript build

Run from this directory with TeX Live.

    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

The enclosed two-page A4 PDF was built with a cached Tectonic bundle and BibTeX. Both pages were rendered and checked. The PDF workflow rebuilds the manuscript from the two source files on a clean runner.
