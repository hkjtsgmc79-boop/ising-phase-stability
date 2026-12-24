# Spectral entropy and the shape of critical Ising tori in three dimensions

**Qianli Ma** · [ORCID 0009-0004-8256-0999](https://orcid.org/0009-0004-8256-0999)  
College of Computer Science and Technology, Zhejiang University · Wujie AI  
Preprint v1 · 24 December 2026 · 22 pages

[Read the paper](Ising_Spectral_Entropy.pdf) · [LaTeX source](Ising_Spectral_Entropy.tex) · [Citation](CITATION.cff)

For a periodic Ising cube we compare the excess of the log partition function over the bulk term with the thermal entropy of the normalized transfer matrix. Bounded cubic excess implies that these quantities converge together to the same limit. A two-sheet argument gives a positive lower bound at and above the critical coupling without any scaling assumption.

For the three-dimensional nearest-neighbour model at criticality we assume explicit lattice estimates, noisy screening and infinite-volume field convergence from T. C. Huang's preprint (Hexagon 2612.02399v2). Finite probability tables on two slabs recover the periodic cylinder spectrum with multiplicities in each spin-reversal sector. This identifies the limiting excess on rectangular tori. Varying one length gives a relative entropy. Two supporting lines prove strict minimality of the cube up to scale. For sufficiently large cubic volumes the same comparison holds on the integer lattice with a quadratic gap in logarithmic coordinates. We also prove an averaged form under weaker hypotheses.

## Reading guide

| Question | Location | Hypotheses |
| --- | --- | --- |
| When do the excess and thermal entropy converge together? | Theorem 1, Section 2 | Bounded cubic excess |
| What controls the pressure error? | Theorem 2, Section 4 | Lattice bounds (L) |
| How are parity and multiplicities recovered? | Sections 5–8 | (L), (S) and a limiting bulk law. Full convergence uses (U). |
| Which rectangular shape minimizes the excess? | Theorem 3, Section 9 | Full inputs. Proposition 12 gives a weaker sufficient condition for the integer result. |
| What survives without a unique bulk limit? | Theorem 13, Section 10 | Two-sided estimate (1.5) |
| Is there a lower bound without scaling? | Proposition 14, Appendix A | Finite coupling at or above criticality |

Section 3 lists the exact assumptions adopted from [Huang, version 2](https://hexagonmath.org/2612.02399v2). Section 11 explains the scope. The disclosure follows it. The log partition function and total physical free energy have opposite signs. The comparisons concern rectangular periods, with no shear.

## Build

Run pdfLaTeX three times in this directory. The source includes its bibliography and requires no external figures or data.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Ising_Spectral_Entropy.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Ising_Spectral_Entropy.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Ising_Spectral_Entropy.tex
```

[SHA256SUMS](SHA256SUMS) covers the original files in this snapshot. A rebuild may differ in binary metadata.

## Citation

Qianli Ma (2026). *Spectral entropy and the shape of critical Ising tori in three dimensions*. Preprint, v1. [BibTeX](reference.bib)

## Use of AI-assisted tools

The author used multiple models from OpenAI's GPT series and AI agents on platforms including Wujie AI and Chengyuan AI. These systems contributed substantially to the development of proof strategies, the drafting of proofs, checks of the replica and scaling arguments, and the preparation and revision of the manuscript. The author designed the research workflow, coordinated the agents, and selected the approaches to pursue. The author takes full responsibility for the mathematical arguments, calculations, and text of this paper.
