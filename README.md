# Stability of the Ising Phases at Every Noncritical Coupling

**[Qianli Ma](https://orcid.org/0009-0004-8256-0999)** · Zhejiang University and Wujie AI

Preprint v1 · 22 December 2026 · [DOI 10.5281/zenodo.25516299](https://doi.org/10.5281/zenodo.25516299)

[Read the paper (5 pages)](Ising_Phase_Stability_v1.pdf) · [LaTeX source](main.tex) · [BibTeX](citation.bib) · [中文简介](README.zh-CN.md)

## How stable are the two regimes?

This note addresses Problem 4.3 of Usuki for perturbations of the nearest-neighbor Ising model in dimensions $d \geq 2$. The coupling is fixed away from its critical value.

| Regime | Perturbation | Proposed conclusion |
| --- | --- | --- |
| Below the critical coupling | Small in the cardinality-weighted norm | Uniqueness of the Gibbs state by block updates (Section 2) |
| Above the critical coupling | Spin-flip symmetric and small in the first spatial moment norm | Two states with opposite nonzero magnetizations, conditional on Section 3.1 |

For the ordered phase, a change of inputs may reverse many spins. The estimate in equation (3.1) counts bonds across which the relative sign changes. The argument gives no uniform estimate as the coupling approaches criticality.

## Verification and disclosure

**The ordered-phase argument is conditional on the coding assumptions in Section 3.1.** The three-dimensional construction appears in Section 2, Proposition 3 of the [Wulff geometry preprint](https://doi.org/10.5281/zenodo.25515596). The proposed dimension extension cited in reference [5] remains unpublished. Author verification and independent external review are pending. See page 5 for the AI disclosure.

## Build and check the files

The source includes the bibliography. Run these commands from the repository root with Tectonic installed.

```sh
shasum -a 256 -c SHA256SUMS
tectonic main.tex
```

The checksums cover the committed files listed in [SHA256SUMS](SHA256SUMS). The build writes `main.pdf`. The archived PDF and the source in the [Zenodo record](https://zenodo.org/records/25516299) match this version.

## Citation and license

Ma, Q. (2026). *Stability of the Ising Phases at Every Noncritical Coupling* (v1) [Preprint]. Zenodo. [10.5281/zenodo.25516299](https://doi.org/10.5281/zenodo.25516299)

[CITATION.cff](CITATION.cff) · [CC BY 4.0](LICENSE.md)
