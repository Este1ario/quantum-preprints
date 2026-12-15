# Magic-state conversion, additivity and affine slices

**16 December 2026 · Research manuscripts**

This collection records eight English manuscripts for public scrutiny. All were developed with OpenAI Codex for mathematical research, drafting or computational checks. None has undergone independent human peer review or full Lean verification. The results are proposed proofs. No claim of priority is made. The [previous collection](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre.2) is unchanged.

## Reading guide

| Manuscript | Question and scope |
|---|---|
| [Strong additivity with a small pure factor](strong-additivity.md) · v1.0 | Does a pure state of at most four qubits contribute its own regularized relative entropy of magic when paired with an arbitrary finite-dimensional qubit state? Includes local error bounds and a classification of the minimum three-qubit stabilizer fidelity. |
| [Strong additivity with a two-qubit mixed factor](mixed-interpolation.md) · review draft | Extends the regularized result to all mixed factors of at most two qubits. Evaluates the equal-coefficient seven-Pauli family. |
| [A conjugation defect](conjugate-defect.md) · review draft | Proposes strict subadditivity after regularization for an explicit three-qubit mixed state paired with its conjugate, and for a positive-measure family of twelve-qubit pure states. The smallest failing pure-state dimension remains open. |
| [An exponential conversion bound](conversion-converse.md) · research note | Derives an operational obstruction using an untouched register. The conjugate-pair applications depend on the preceding draft. |
| [Affine slices of the binary cube](affine-slices.md) · v1.0 | Determines the maximum stabilizer fidelity of finite Dicke states and the sharp level-weight constant for quadratic Boolean phases. Distinguishes a counting counterexample from the validity of the earlier numerical upper bound. |
| [Two copies of the Hoggar state](hoggar-robustness.md) · research note | Computes standard and generalized robustness using a six-qubit witness and an explicit attaining decomposition. The broader question about ordinary stabilizer-preserving operations remains separate. |
| [Four T states per CCZ under parity checks](parity.pdf) · preliminary manuscript, PDF | Proves a rate separation in a specified full-decoding model. Its scope does not include arbitrary adaptive codes. |
| [Three exact CCZ states with postselection](postselected-ccz.md) · computer-assisted note | Establishes a finite lower bound without the parity-plan restriction. Includes a reproducible enumeration algorithm. The asymptotic optimum for unrestricted stabilizer operations remains open in this work. |

The conversion papers use the equatorial T state. The maximization discussion in Section 7 of the pure-factor paper follows the cited source's body-diagonal T convention. Each paper specifies its logarithm and fidelity conventions. For the Markdown papers the raw source preserves all formulas if a viewer does not render a particular LaTeX command.
