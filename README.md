# Quantum information and stabilizer complexity

**Dongjun Fang** · Beijing Institute of Technology · [ORCID](https://orcid.org/0009-0009-1430-4201) · [中文主页](README.zh-CN.md)

## Preprints with Lean 4 proofs

17 December 2026 · Version 1 · [Proof repository](https://github.com/Este1ario/quantum-lean) · [Lean archive for papers 1–2](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/quantum-lean-v1.zip) · [Verification guide](VERIFY.md)

### 1. Stabilizer fidelity is not multiplicative on Clifford magic states

[Paper](papers/p1-cubic.pdf) · [中文译稿](papers/p1-cubic-zh.pdf) · [TeX](papers/p1-cubic.tex) · [中文 TeX](papers/p1-cubic-zh.tex) · [Finite check](papers/p1-finite.py) · [Lean theorems](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Cubic.lean)

Can two identical copies have a much larger stabilizer fidelity than the product of their individual fidelities? For random cubic phase states the answer is yes. The paper determines the exact fidelity of every even tensor power on a common high-probability event. A separate counting argument proves existence at 768 qubits without identifying a specific sample.

### 2. Rigidity of asymptotically reversible pure qubit magic conversions

[Paper](papers/p2-rigidity.pdf) · [中文译稿](papers/p2-rigidity-zh.pdf) · [TeX](papers/p2-rigidity.tex) · [中文 TeX](papers/p2-rigidity-zh.tex) · [Lean theorems](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Rigidity.lean)

Two fixed pure nonstabilizer qubits are asymptotically interconvertible without loss exactly when they share a one-qubit Clifford orbit. For distinct orbits, the joint score decays exponentially near unit rate in both directions. The result covers stabilizer operations and completely stabilizer-preserving channels under the stated assumptions. Optimal subunit rates remain open.

### 3. The two-qubit boundary for strong superadditivity of the regularized relative entropy of magic

[Paper](papers/p3-entropy.pdf) · [中文译稿](papers/p3-entropy-zh.pdf) · [TeX](papers/p3-entropy.tex) · [中文 TeX](papers/p3-entropy-zh.tex) · [Lean project](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-entropy-lean.zip) · [Formal statements](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-statements.tsv)

How many qubits does it take for strong superadditivity to fail? For the regularized relative entropy of magic, the joint value is at least the sum of the marginal values whenever one side has at most two qubits. The bound also holds in larger systems when one marginal is supported on the span of two stabilizer vectors. Three qubits per side suffice for a strict violation, even for a product of a full-rank state and its complex conjugate.

**Scope.** These manuscripts are preprints awaiting independent peer review. The statement indices for [papers 1–2](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/statements.tsv) and [paper 3](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-statements.tsv) specify the claims checked in Lean. The English texts are authoritative. OpenAI Codex assisted extensively with research, proof development, formalization and writing. Additional AI-assisted reviews compared the papers with the formal statements.

---

## Research archive

[Browse all earlier collections](ARCHIVE.md) · [中文归档](ARCHIVE.zh-CN.md)

| Collection | Contents |
|---|---|
| [16 Dec · Stabilizer methods](papers/2026-12-16-stabilizer-methods/) | Three preprints and a mathematical supplement |
| [16 Dec · Conversion and additivity](papers/2026-12-16/) | Eight earlier research manuscripts |
| [15 Dec · Second collection](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre.2) | Twenty manuscripts, including the first collection |

These historical versions retain their own assumptions and verification notes. The Lean checks for the three featured papers do not extend to the archive.
