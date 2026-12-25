# Conformal Curvature Corrections and a Common Free-Energy Constant in the Three-Dimensional Ising Model

**Qianli Ma** · [ORCID 0009-0004-8256-0999](https://orcid.org/0009-0004-8256-0999)  
College of Computer Science and Technology, Zhejiang University · Wujie AI  
Preprint v1 · 25 December 2026 · 18 pages

[Paper](Curvature.pdf) · [LaTeX](Curvature.tex) · [Citation](CITATION.cff) · [BibTeX](reference.bib)

For a strictly positive, four times continuously differentiable profile on the round three-sphere, the log transform of the spin field has a volume term, a conformal curvature term and a profile-independent constant. The coefficient of the curvature term is determined by a second spatial moment of a bulk covariance.

| Result | Location | Scope |
| --- | --- | --- |
| Large-source expansion | Theorem 1, Sections 4 and 6–9 | The three inputs in Section 3 |
| Pressure deficit and lattice gradient formula | Theorems 2 and 3 | Independent of continuum scaling |
| Two-radius evaluation | Corollary 7 | Continuum transform and boundary density constant |
| Inverse-radius remainder | Corollary 10 | Additional relative mixing bound |
| Inversion using three even moments | Proposition 11, Section 10 | Fixed flat test, with separate cutoff and boundary bounds |

The constant concerns a normalized logarithmic ratio. No identification with a torus constant or an entropic quantity is assumed. The three-moment result leaves open the first usable lattice mesh at growing order.

## Reproducing the document

The single source includes all references. It requires no separate data, figures or bibliography run. Use pdfLaTeX twice in this directory.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Curvature.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Curvature.tex
~~~

[SHA256SUMS](SHA256SUMS) covers the original archived files. A rebuild may have different binary metadata.

## Use of AI-assisted tools

The author used models from OpenAI's GPT series and AI agents. These systems contributed substantially to the development of proof strategies, the drafting of proofs, checks of the screening, conformal and moment arguments, and the preparation and revision of the manuscript. The author designed the research workflow, coordinated the agents, and selected the approaches to pursue. The author takes full responsibility for the mathematical arguments, calculations, and text of this paper.
