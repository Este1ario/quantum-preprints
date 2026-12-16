# Earlier research collections

[Current preprints](README.md) · [中文归档](ARCHIVE.zh-CN.md)

## 16 December 2026

- [Stabilizer fidelity, magic-state conversion and approximate rank](papers/2026-12-16-stabilizer-methods/) · Three preprints with sources and reproducible checks, plus a strong-additivity supplement. The rank bound is conditional on the stated planar input.
- [Magic-state conversion, additivity and affine slices](papers/2026-12-16/) · Eight earlier manuscripts.

## 15 December 2026 archive

**15 December 2026 · Second preprint collection · [Release](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre.2) · [中文目录](ARCHIVE.zh-CN.md)**

This release contains **20 manuscripts (224 pages)**. Eleven PDFs were new. The [original nine PDFs](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre) are preserved byte for byte. The manuscripts were developed with OpenAI Codex. They have not undergone independent human peer review. This release makes no claim of complete Lean verification.

## New in this edition

| Manuscript | Scope | Pages |
|---|---|---:|
| [Eight copies suffice for universal exact CCZ concentration](papers/eight.pdf) | A four-pair Bell decoder and the copy threshold for a dimension-independent guarantee. | 8 |
| [The weak-magic rate of universal exact CCZ concentration](papers/weak.pdf) | The small-mismatch rate, its leading coefficient and a joint-fidelity converse. | 11 |
| [Sparse parity records for the stabilizer-rank critical law](papers/addresses.pdf) | Under hypothesis (F), the full-space bound loses one logarithmic factor. | 10 |
| [Stabilizer rank and fidelity near a Pauli direction](papers/curves.pdf) | Rank budgets, Dicke states and symmetric spectral subspaces. The scaled curves specify where positivity of Γ is required. | 11 |
| [量子谱空间的稳定子复杂度理论](papers/spectral.pdf) | A Chinese synthesis of spectral subspaces, graph models and different error criteria. | 29 |
| [Minimum stabilizer rank in weighted magic-state spectral subspaces](papers/exact.pdf) | Exact support with arbitrary real weights. Approximation requires separate arguments. | 6 |
| [Stabilizer compression of sparse excitations](papers/sparse.pdf) | Single-excitation registers, sparse Dicke bands and weak magic. | 10 |
| [Pauli compression and the information spectrum of product states](papers/blocks.pdf) | Random Pauli compression and information bounds for products of pure blocks. | 9 |
| [Local excess and rank-penalized tails on disordered Ising graphs](papers/disorder.pdf) | Inhomogeneous Ising graphs under a fixed-excess hypothesis. | 13 |
| [Spin multiplicities and rank-penalized magic-state tails](papers/sectors.pdf) | Removing spin multiplicities and analyzing coherent sums of sectors. | 6 |
| [Exponential accuracy at stabilizer energy thresholds](papers/leakage.pdf) | Spectral windows and the resource cost of exponentially small leakage. | 10 |

The eight-copy threshold concerns a fixed protocol family with a success guarantee uniform in the input dimension. The weak-magic rate uses growing blocks. For the full-space bound, [Sparse parity records](papers/addresses.pdf) improves the earlier conditional estimate in [The critical exponent](papers/improved.pdf) from three logarithmic factors to one. Removing the last factor remains open. In the [rank and fidelity paper](papers/curves.pdf), positivity of the sparse rank constant is a hypothesis where indicated.

## First collection

### Classical simulation and quantum gates

| Manuscript | What it studies | Pages |
|---|---|---:|
| [A dichotomy for Pauli expectations after one parallel layer](papers/layer.pdf) | The role of inverse Pauli conjugation, a seven-qubit example, and the complexity of fixed observables. | 15 |
| [第三层量子门的稳定子复杂度与 Choi 熵](papers/entropy.pdf) (Chinese) | Choi entropy, constructive decompositions for third-level gates and bounds on approximate rank. | 16 |

### Critical behavior and spectral tails

| Manuscript | What it studies | Pages |
|---|---|---:|
| [The critical exponent for rank-penalized magic-state spectral tails](papers/improved.pdf) | The revised logarithmic critical exponent and the gap in the uniform quadratic law. | 11 |
| [Gaussian windows for two rank-penalized quantum systems](papers/gaussian.pdf) | Finite-size critical probabilities for the Hadamard field and the periodic Ising chain. | 11 |
| [Spectral projections of a collective quantum spin](papers/collective.pdf) | A three-halves law and a crossover between Gaussian and Airy scaling. | 13 |
| [Cubic exponential moment bounds with a regularized rank penalty](papers/cubic.pdf) | An exponential moment estimate from a mean bound across copies. | 8 |
| [Exponential stabilizer rank at a spectral edge](papers/edge.pdf) | Rank constraints at the edge of magic and transverse-field Ising spectra. | 7 |

### Stabilizer reductions and geometric methods

| Manuscript | What it studies | Pages |
|---|---|---:|
| [Boundary-preserving stabilizer reductions and pivotal events in binary matroids](papers/boundary.pdf) | A classification of reductions that saturate the stabilizer boundary and their amplification slopes. | 7 |
| [低激发空间的相对体积与合并障碍](papers/volume.pdf) (Chinese) | Relative volumes, exceptional spectral directions and obstructions to merging stabilizer spans. | 13 |

## Scope and versions

The single-layer classification concerns exact evaluation and specified relative-error models. The discussion of conjugation concerns the general third-level claim in [Zhang and Zhang, Theorem 3](https://journals.aps.org/prxquantum/pdf/10.1103/PRXQuantum.6.010337#page=7). The usual T-depth-one case remains intact. The seven-qubit construction draws on [He, Robitaille and Tan](https://arxiv.org/abs/2510.04993).

Some rank lower bounds use an external exponential lower bound for magic-state powers. Each paper states its assumptions. The full uniform quadratic law remains open.

This edition contains PDFs only, with [SHA-256 checksums](SHA256SUMS). Numerical checks mentioned in the papers are separate from this release. The earlier [Pauli spectral tails preprint](https://github.com/Este1ario/pauli-spectral-tails/releases/tag/v1.0-pre) is maintained separately.
