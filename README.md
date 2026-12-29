# Time entanglement in a split Dicke pulse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Paper](proof.pdf) · [Text](proof.md) · [Research record](log.md) · [Selected technical excerpts](actions.jsonl)

An ideal Dicke pulse is split into two equal photon counts. We derive the spectral edge, a counting law near it and the entropy through its constant term. Does the difference between the top two probabilities have a positive finite limit after multiplication by the photon count? Our estimate leaves this spacing open.

## Checks

In this directory use Python 3.12 with SymPy 1.14.0 and python-flint 0.9.0. Run

~~~sh
sh run.sh
~~~

See [output](output.txt). The [finite checker](verify.py) uses only the Python standard library and takes an optional path to a [JSON certificate](bounds.json). For each of N = 2 and 4 the certificate contains endpoints as rational strings for the two leading eigenvalues and N times their difference. It checks ordering, strict inequalities from traces and gap bounds, then tests rejection on modifications of the supplied records. The mutations are designed for the bundled certificate.

[Forward method](independent.py) checks finite cycle integrations by a second recursion and evaluates the spectra used in the limiting argument in small dimensions. [Interval estimates](constants.py) bound the constants using Arb and integral tails. The numerical value printed for the proposed gap is conditional on the spacing conjecture. Section 12 of the paper explains the checks. The large-N proof is analytic.

## Paper

With Pandoc and TeX Live including newtx and Source Sans Pro, use the [layout](layout.tex) and run

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~
