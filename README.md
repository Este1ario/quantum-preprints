# Quantum information and stabilizer complexity

**15 December 2026 · Preprints · [Download this edition](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre) · [中文目录](README.zh-CN.md)**

This collection contains nine manuscripts on classical simulation, stabilizer rank and quantum spectral tails. The PDFs preserve the results and hypotheses of the 15 December drafts. They were developed with OpenAI Codex and have not undergone independent human peer review. No completed Lean verification is claimed.

## Classical simulation and quantum gates

| Manuscript | What it studies | Pages |
|---|---|---:|
| [A dichotomy for Pauli expectations after one parallel layer](papers/layer.pdf) | The role of inverse Pauli conjugation, a seven-qubit example, and the complexity of fixed observables. | 15 |
| [第三层量子门的稳定子复杂度与 Choi 熵](papers/entropy.pdf) (Chinese) | Choi entropy, constructive decompositions for third-level gates and bounds on approximate rank. | 16 |

## Critical behavior and spectral tails

| Manuscript | What it studies | Pages |
|---|---|---:|
| [The critical exponent for rank-penalized magic-state spectral tails](papers/improved.pdf) | The revised logarithmic critical exponent and the gap in the uniform quadratic law. | 11 |
| [Gaussian windows for two rank-penalized quantum systems](papers/gaussian.pdf) | Finite-size critical probabilities for the Hadamard field and the periodic Ising chain. | 11 |
| [Spectral projections of a collective quantum spin](papers/collective.pdf) | A three-halves law and a crossover between Gaussian and Airy scaling. | 13 |
| [Cubic exponential moment bounds with a regularized rank penalty](papers/cubic.pdf) | An exponential moment estimate from a mean bound across copies. | 8 |
| [Exponential stabilizer rank at a spectral edge](papers/edge.pdf) | Rank constraints at the edge of magic and transverse-field Ising spectra. | 7 |

## Stabilizer reductions and geometric methods

| Manuscript | What it studies | Pages |
|---|---|---:|
| [Boundary-preserving stabilizer reductions and pivotal events in binary matroids](papers/boundary.pdf) | A classification of reductions that saturate the stabilizer boundary and their amplification slopes. | 7 |
| [低激发空间的相对体积与合并障碍](papers/volume.pdf) (Chinese) | Relative volumes, exceptional spectral directions and obstructions to merging stabilizer spans. | 13 |

## Scope and versions

The single-layer classification concerns exact evaluation and specified relative-error models. The discussion of conjugation concerns the general third-level claim in [Zhang and Zhang, Theorem 3](https://journals.aps.org/prxquantum/pdf/10.1103/PRXQuantum.6.010337#page=7). The usual T-depth-one case remains intact. The seven-qubit construction draws on [He, Robitaille and Tan](https://arxiv.org/abs/2510.04993).

Some rank lower bounds use an external exponential lower bound for magic-state powers. Each paper states its assumptions. The revised critical-exponent result retains a factor of three powers of a logarithm in its lower bound. The uniform quadratic law remains open.

This edition contains PDFs only, with [SHA-256 checksums](SHA256SUMS). Numerical checks mentioned in the papers are separate from this release. The earlier [Pauli spectral tails preprint](https://github.com/Este1ario/pauli-spectral-tails/releases/tag/v1.0-pre) is maintained separately.
