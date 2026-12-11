# MFDE-Adaptive-Complexity

**Version 1.0.0 · preprint candidate for author review · not peer reviewed**

When does reusing the same hidden point make a weak observation informative? This repository studies two known laws for iid latent points, accessed through noisy binary answers. A motif is a legal finite set of queries. The expectation of its response product reveals its latent contraction multiplied by a power of the common signal.

[English paper](paper/MFDE_Paper.pdf) · [Supplement](supplementary/Supplementary_Material.pdf) · [Reproduction instructions](REPRODUCIBILITY.md) · [AI assistance](AI_DISCLOSURE.md)

| Theorem | Result and scope |
|---|---|
| I | For fixed worlds and bounded participation, if the shortest distinguishing motif has size m, the hard cost is of order abs(z)^(-2m) log(1/η). This holds even for adaptive policies. Independent copies attain this exponent. |
| II | With Δₖ the connected k-motif gap, S_d sums the gaps with weights 2(8d)^(k−1) abs(z)^k. Γ is the supremum of abs(z)^k Δₖ / √k. The cost lies between (3/64) log(1/η)/S_d² and 44 log(1/η)/Γ². |
| III | Fix the dimension, finite kernel labels and arities, legal family, participation and kernel bounds. At sufficiently small signal the cost has order log(1/η)/Γ² uniformly over the laws and kernel entries. A type-dependent finite cutoff suffices. |
| IV | Diamond blocks accumulate exponentially many distinguishing cycle coefficients. Across dimensions with a full catalogue, or across legal families in dimension two, the normalized Γ cost can tend to zero. |

Each ordered tuple consists of distinct sites and is used at most once. A site participates in at most D queries. The legal family is hereditary and permits arbitrary finite disjoint copies with identical kernels. The channel is (1 + sign · z · K)/2 given the latent points, with fresh noise, common known kernels, abs(K) ≤ B, common policy randomness, and an actual-query cap on every path. Write d for one plus an upper bound on intersection-graph degree. The error in each world is at most η, with 0 < η ≤ 1/4. For I use 0 < abs(z) ≤ 1/(32Bd), and for II use 1/(64Bd). III can require a smaller type-dependent radius. Vanishing signal or exact equivalence makes testing at this error impossible.

## Run the finite examples

From the extracted repository root, run:

    python -B verification/check.py

Python 3.11 or later suffices. The command checks the package fingerprints and compares computed finite outputs with the bundled values. Run it on the unmodified release before rebuilding PDFs. Rebuild instructions and the scope of the historical six-module Lean check are in [REPRODUCIBILITY.md](REPRODUCIBILITY.md). The principal theorems have ordinary proofs; the Lean status is **PARTIALLY FORMALIZED**.

The supplement treats the growth of participation for two specified kernels, a finite-budget adaptive advantage, effective identification for full finite catalogues, and a conditional transfer to geometric edge experiments. The full phase diagram, general growing-cap exponent separation, optimal cross-type information scale, relationship of quantitative generator length to distinguishing length, a concrete geometric application, complete formalization and priority remain open.

Author and license fields await approval. The citation file and release text are working metadata for the candidate.

## Final author review

See [AUTHORS.md](AUTHORS.md) for the proposed sole author and MFDE-specific contribution record. See [project contributions](../CONTRIBUTORS.md) for the separate ABYSS research streams.
Proposed CC BY 4.0 covers the paper, supplement and original research prose.
Proposed MIT covers original Python and Lean code within the rights holders' authority.
See [paper terms](LICENSE-PAPER) and [code terms](LICENSE-CODE).
Third-party material and dependencies retain their existing terms. Both grants await rights-holder approval.

The author-review PDFs were rebuilt from the included LaTeX for the proposed sole-authorship revision. Final attribution, manuscript and permissions await approval.
