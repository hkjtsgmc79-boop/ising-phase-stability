# Bounding the Free Energy of the Three-Dimensional Ising Model at All Temperatures

**Qianli Ma** · Preprint v1 · 25 December 2026  
College of Computer Science and Technology, Zhejiang University · Wujie AI  
[ORCID 0009-0004-8256-0999](https://orcid.org/0009-0004-8256-0999)

[Paper](FiniteVolume.pdf) · [Source](FiniteVolume.tex) · [References](REFERENCES.md) · [Citation](CITATION.cff)

Four finite boxes give a uniform error bound for the pressure of the nearest-neighbor Ising ferromagnet at every temperature and real field. The same bound applies to the lower approximation from a single pinned probability. A separate finite test at zero field propagates the two-phase correction on periodic cubes to all subsequent doublings.

The uniform bound and finite implication do not require critical scaling theory. Section 6 uses two separately stated hypotheses for a sharper rate. The estimates concern accuracy as a function of spatial extent. No complexity guarantee is made.

## Build and check

The source contains the bibliography and has no external figures or data files. Run these commands in this directory with a standard TeX Live installation and Python 3. Verify the checksums before recompiling. PDF bytes may vary with TeX version, fonts and build time.

~~~sh
sha256sum -c SHA256SUMS
python3 check_constants.py
pdflatex -halt-on-error FiniteVolume.tex
pdflatex -halt-on-error FiniteVolume.tex
~~~

The Python script checks selected scalar estimates using exact rational arithmetic. The mathematical proofs are in the paper. No spin enumeration is needed.

## Suggested citation

Qianli Ma (2026). *Bounding the Free Energy of the Three-Dimensional Ising Model at All Temperatures*. Preprint, v1. [Archive](https://github.com/hkjtsgmc79-boop/ising-phase-stability/tree/archive/finite-volume-free-energy-v1).
