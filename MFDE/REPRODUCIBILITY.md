# Reproduce the preprint

## Integrity and exact examples

In the unmodified MFDE directory run `python -B verification/check.py` with Python 3.11+ and no optimization flags. It checks coverage and SHA-256 for every delivered file except the manifest itself. It then runs both programs in experiments/ and compares their JSON to verification/. No network, data files outside the repository, randomness or third-party Python libraries are required. The MFDE manifest applies to this release package; any earlier archive-level fingerprints refer only to the earlier versions.

- release_checks.py enumerates conditional likelihoods for a reversed pair and a two-diamond chain. It compares exact Parseval energy with a sum derived from even-degree masks, computes trace differences by walk propagation, and checks path/cycle inequalities on a grid of rational laws. At signal 1/16 the 512-sign chain gives energy 1/68719476736.
- finite_checks.py counts shortest cycles in three rings, checks cover walks, implements Bellman recursion and fixed plans, and checks degree preservation in finite chain replacements. Expected B6 numerators at budgets 5/6/7 are 547/552, 2028/2052 and 7579/7703 (adaptive/nonadaptive).
- The integration review also replayed the Astra finite suite and the two prior MFDE suites and compared all values with the handover. Their historical sources and logs are preserved for the author; the public examples above run independently.

## Typesetting

Install TeX Live with pdfLaTeX, AMS classes, geometry, TikZ and BibTeX. Use a working copy to avoid modifying the release package. From paper/ run:

    pdflatex -halt-on-error main.tex
    bibtex main
    pdflatex -halt-on-error main.tex
    pdflatex -halt-on-error main.tex

From supplementary/ repeat with supplementary.tex and the BibTeX job name supplementary. The supplement reads ../paper/references.bib. These commands produce main.pdf and supplementary.pdf; the delivered copies have descriptive names. TeX versions, embedded dates and font maps can change binary output.

## Lean scope and replay

Status: **PARTIALLY FORMALIZED**. Historical compiler: Lean 4.37.0-rc2; Mathlib commit 0c200c9b54fe785fbaeea52be8f47c60245788bc. The six source fingerprints and historical declaration counts are in verification/lean_scope.json. The integration review verified fingerprints and read the historical outputs. The two included modules were subsequently reported checked directly in the local Codex environment. The final release preparation did not rerun Lean.

| Module | Coverage |
|---|---|
| KL | Finite Bernoulli KL, chain rules, decision and cost inequalities |
| Polymer | Finite compatible families and deletion identity |
| Disk | Complex inverse-product norm under a ratio hypothesis |
| Information | Finite decision-tree testing given a predictive-gap bound |
| IntersectionDegree | Root degree at most r(D−1) for finite query incidence |
| BinaryControl | B6 integer numerators and comparisons with 1/4 |

The two last modules are included in lean/. The historical upstream four remain in private provenance review. On a machine with the pinned Lean toolchain and Mathlib accessible, run these commands in lean/:

    lake update
    lake exe cache get
    lake env lean IntersectionDegree.lean
    lake env lean BinaryControl.lean

These are replay instructions, not a claim of a fresh build. Counts of checked declarations do not measure coverage of the main theorems. The observation-model bridge, analytic induction, quantitative ideal bound and diamond complexity argument remain outside the end-to-end formalization.
