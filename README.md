# Simplicity of the lowest positive even radial level and uniqueness of the scaling equation of state in the three-dimensional Ising model

**Qianli Ma** · [ORCID 0009-0004-8256-0999](https://orcid.org/0009-0004-8256-0999)  
College of Computer Science and Technology, Zhejiang University  
Wujie AI  

Preprint v1 · 24 December 2026 · [Paper](Ising_Uniqueness.pdf) · [LaTeX](Ising_Uniqueness.tex)

## Abstract

We study two possible sources of nonuniqueness in critical scaling for the nearest-neighbour Ising ferromagnet on the cubic lattice. Assuming specified results of Huang and Goel, we prove that the first positive spin-even eigenspace of radial dilations is one-dimensional. The main step uses two independent fields. Inserting any bounded nonnegative continuous function of overlap smears in a separating annulus preserves a cone of antisymmetric states. Degeneracy would imply a factorization for every separated spin list. The first spherical harmonic of a collision with a spin contradicts this factorization. On the lattice, ferromagnetic inequalities orient the resulting line. We prove convergence along the full sequence of the two-variable pressure difference in intrinsic thermal and magnetic units. A critical covariance sum fixes the quadratic background, including the logarithmic case. We retain possible slowly varying factors. Our conclusions are conditional on the cited preprint inputs.

## Reading the results

Sections 2–4 prove the spectral statement given the specified critical-field hypotheses. Sections 5–8 add the critical lattice estimates and give the locally uniform two-variable limit. Section 9 uses a positive-field mixing estimate to prove analyticity across the magnetic axis. Section 10 treats the quadratic convention and resonance. The paper makes no claim that all other relevant even primaries are excluded.

## Build

Use a standard TeX Live installation with pdfLaTeX. All references are inline. Run the following from this directory.

```sh
pdflatex -interaction=nonstopmode -halt-on-error Ising_Uniqueness.tex
pdflatex -interaction=nonstopmode -halt-on-error Ising_Uniqueness.tex
pdflatex -interaction=nonstopmode -halt-on-error Ising_Uniqueness.tex
```

The source needs no external figures, data, BibTeX run or shell escape. The supplied PDF was compiled with TeX Live 2025. The checksums identify the supplied files before a rebuild. PDF timestamps and TeX distributions can change the binary output.

## Citation and disclosure

See [reference.bib](reference.bib). This manuscript uses specified preprints as mathematical inputs. No human peer review is claimed.

### Use of AI-assisted tools

The author used multiple models from OpenAI's GPT series and AI agents on platforms including Wujie AI and Chengyuan AI. These systems contributed substantially to the development of proof strategies, the drafting of proofs, checks of the replica and scaling arguments, and the preparation and revision of the manuscript. The author designed the research workflow, coordinated the agents, and selected the approaches to pursue. The author takes full responsibility for the mathematical arguments, calculations, and text of this paper.
