# Common Extremizers for All Even Moments of the Critical Three-Dimensional Ising Field

**Qianli Ma** · [ORCID 0009-0004-8256-0999](https://orcid.org/0009-0004-8256-0999)  
College of Computer Science and Technology, Zhejiang University · Wujie AI  
Preprint v1 · 25 December 2026 · 13 pages

[Paper](Extremizers.pdf) · [LaTeX](Extremizers.tex) · [Citation](CITATION.cff) · [BibTeX](reference.bib)

On the round three-sphere, one family of sources maximizes every even moment at fixed critical norm. Equality at any single order determines the whole family. For each fixed order the relative moment deficit controls the squared distance to this family. The quadratic power is sharp.

| Result | Location | Scope |
| --- | --- | --- |
| Common extremizers and equality | Theorem 1, Sections 2–5 | Zero-field scaling and conformal hypotheses |
| Gain under mirror sorting | Lemma 3 | Finite zero-field ferromagnets with the stated site reflection |
| Quadratic stability in the critical norm | Theorem 6, Lemma 7 | Each fixed order, with an order-dependent constant |
| Shape test at one mesh | Theorem 8 | Includes two-point and rotational errors |
| Sharp pressure bound | Theorem 9 | Additional density comparison, supremum approached at large strength |

The variance case is classical Hardy–Littlewood–Sobolev theory. Section 2 states the precise continuum assumptions. The paper gives no first mesh at which a chosen approximation tolerance is guaranteed.

## Reproducing the document

The single source includes all references. It requires no separate data, figures or bibliography run. Use pdfLaTeX twice in this directory.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Extremizers.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Extremizers.tex
~~~

[SHA256SUMS](SHA256SUMS) covers the original archived files. A rebuild may have different binary metadata.

## Use of AI-assisted tools

The author used models from OpenAI's GPT series and AI agents in this research. These systems contributed substantially to the development of proof strategies, the drafting of proofs, checks of the reflection, stability and scaling arguments, and the preparation and revision of the manuscript. The author designed the research workflow, coordinated the agents, and selected the approaches to pursue. The author takes full responsibility for the mathematical arguments, calculations, and text of this paper.
