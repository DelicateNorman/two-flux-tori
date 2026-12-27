# Two quasisymmetric flux surfaces

**Question by Finn Rudolph**, [Open Problem 2, §4, p. 8](https://arxiv.org/pdf/2612.38852v1#page=8), December 2026. Physics Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions of 50% each including supervision and computing resources.

[20-page note](proof.pdf) · [Text with sources](proof.md) · [Differential identities](identities.py) · [Transfer bounds](transfer.py) · [Rotation test](rotation.py)

This is a literature problem. The supporting note gives restricted results for review. Section 2 poses the original existence question for an analytic scalar-pressure equilibrium, with a smooth flux label. Sections 4–6 give tests that do not assume a vacuum. Sections 7–17 address two selected tori for a perturbation about a toroidal **vacuum**, including an exclusion theorem for analytic branches and a compactness obstruction. No general nonexistence is claimed.

The reference tori in that result have meridional circles whose squared major radius minus squared minor radius is the same positive constant, with centers in the same midplane. The field extends through the filled outer solid torus. The two tori in the exact family need only converge in C¹, and the angles need not vary smoothly between them. Section 19 explains what the theorem does not cover.

## Checks

Tested with Python 3.12.3 and SymPy 1.14.0. Run with assertions enabled. The transfer script needs only the standard library.

~~~sh
python3 -m pip install sympy==1.14.0
python3 -I identities.py
python3 -I transfer.py
python3 -I rotation.py
python3 -I rotation.py sample.json
~~~

The first program checks the two angular shifts, conjugation, disk metric, strength identities and Cartesian frame derivatives. The determinant is −1/c⁶. Wrong channel assignment fails an operator identity. The second encloses 275 pairs of propagation factors with a rigorous rational tail bound. Its other test samples polynomial harmonics on two circles and compares 128 projections. This is a floating-point control only. Interchanging the two channels changes the maximum scaled error from below 4e-16 in our run to above 0.46.

**Rotation test.** The JSON file contains a list of triples [x, B, DB]. Use three-vectors and a 3 by 3 matrix with each row the Cartesian derivatives of one component. Integers and rational strings are accepted; floats are not. [sample.json](sample.json) uses the origin and three unit vectors for B=(1+x,2+2y,3−3z). The sample kernel has dimension zero. This is a demonstration of the symmetry test only, not a proposed equilibrium with nested flux surfaces. Other controls exercise the distinction between rotations, translations and screws. A surviving candidate does not certify symmetry, and an exclusion requires a proof that the input values and derivatives are correct.

## Provenance and scope

Section 20 lists the references. We checked the original preprint, the related definitions and statements in the [author's project](https://github.com/finn-rudolph/quasisymmetry-lean/tree/0cf8fd578b51f12e71214f2035cbcd991de359fc), subsequent work on toroidal shell rigidity, the vacuum perturbation equations and recent near-axis restrictions. We did not rebuild the Lean developments. We also checked for a later answer in preprint and publication indexes and citation records; this search is not exhaustive.

[Development excerpts](development.jsonl) give 20 technical draft inputs, 13 public model updates in Chinese and [16 sets of technical checks](trace.jsonl), with UTC timestamps. The entries are selected excerpts, not a complete session. Tools included OpenAI Codex (gpt-6.3-astra xhigh), Python, SymPy, Ruff, Pandoc, TeX Live, Poppler, ImageMagick and literature and repository tools.

To regenerate the PDF:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

Original text and data: CC BY 4.0. Code: Apache-2.0.
