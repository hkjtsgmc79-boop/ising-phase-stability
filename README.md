# Correlation Length and Fisher Zeros from Two Periodic Volumes of the Three-Dimensional Ising Model

**Qianli Ma** · Preprint v1 · 25 December 2026  
College of Computer Science and Technology, Zhejiang University · Wujie AI  
[ORCID 0009-0004-8256-0999](https://orcid.org/0009-0004-8256-0999)

[Paper](TwoVolumes.pdf) · [Source](TwoVolumes.tex) · [References](REFERENCES.md) · [Citation](CITATION.cff)

For periodic cubes at zero field, the difference of log partition functions at sides n and 2n gives an explicit interval for the infinite-volume inverse spin correlation length. A fixed level gives algebraic approximations and a finite bracket for the critical coupling. The zero counts distinguish individual boxes, pairs of boxes and multiplicity. A polynomial example tests the implications for the analyticity of the limiting pressure.

The spin correlation in this result is the raw free-state pair. The bound on the number of zeros in each sufficiently large cube is linear with multiplicity in a fixed neighborhood. A volume-order bound for these cubes requires the stated extra hypothesis.

## Build and check

The source contains the bibliography and has no external figures or data files. Run these commands in this directory with a standard TeX Live installation and Python 3. Verify the checksums before recompiling. PDF bytes may vary with TeX version, fonts and build time.

~~~sh
sha256sum -c SHA256SUMS
python3 check_constants.py
pdflatex -halt-on-error TwoVolumes.tex
pdflatex -halt-on-error TwoVolumes.tex
~~~

The Python script checks selected scalar estimates using exact rational arithmetic. The mathematical proofs are in the paper. No spin enumeration is needed.

## Suggested citation

Qianli Ma (2026). *Correlation Length and Fisher Zeros from Two Periodic Volumes of the Three-Dimensional Ising Model*. Preprint, v1. [Archive](https://github.com/hkjtsgmc79-boop/ising-phase-stability/tree/archive/two-scale-fisher-v1).
