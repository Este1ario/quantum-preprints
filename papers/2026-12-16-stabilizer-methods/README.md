# Stabilizer fidelity, magic-state conversion and approximate rank

**16 December 2026** · [中文导读](README.zh-CN.md) · [Earlier manuscripts](../2026-12-16/) · [Verification](VERIFY.md)

This collection contains three English preprints and a Chinese mathematical supplement. OpenAI Codex contributed to the research, proofs, code and writing. The manuscripts present proposed proofs for public scrutiny. They have not undergone independent human peer review or full formal verification. We make no claim of priority.

## Results and scope

| Preprint | Main result | Open question |
|---|---|---|
| [Stabilizer alignment through five qubits](alignment/alignment.pdf) · [TeX](alignment/alignment.tex) | Every five-qubit pure state has squared stabilizer fidelity **greater than 0.177**. Joint moments for two columns of a stabilizer basis and an exact polynomial certificate give the bound. This implies multiplicativity of stabilizer fidelity and extent with an arbitrary pure factor. | Where does alignment first fail? The six-qubit case remains open here. |
| [An exponential converse for adaptive T-to-CCZ state conversion](conversion/conversion.pdf) · [TeX](conversion/conversion.tex) | With known T inputs, no magic assistance and vanishing joint error, **1/4 ≤ R < 0.257055987** under adaptive stabilizer operations. The score decays exponentially above the converse threshold. The upper bound for success maps in the stabilizer Choi cone is 0.257119629. | Does any reliable protocol exceed one CCZ per four T states? |
| [An anticommuting Pauli encoding for approximate stabilizer rank](rank/encoding.pdf) · [TeX](rank/encoding.tex) | **Conditional on the stated planar spectral and correlation inputs**, the squared overlap of an n-qubit unit vector of stabilizer rank r with the T power is at most r times 2 raised to the power −0.0052n. | The sharp Bravyi–Gosset exponent is about 0.22845. The ceiling of 0.037 in Section 6 applies only to the specified estimation scheme. |

The [strong-additivity supplement](additivity/) develops a criterion for the first failure of strong additivity with a pure factor, a classification for invariant families of three-qubit states and a pointwise test in a specified three-qubit region. Together with the first preprint and the [earlier entropy arguments](../2026-12-16/strong-additivity.md), the proposed bounds place the first failing pure factor between **6 and 12 qubits**, inclusive. The statements concern the regularized relative entropy of magic. The entropy arguments have additional dependencies listed in the supplement.

For conversion and rank the T state is the equatorial state with relative phase π/4. The conversion score includes the probability of success. The three preprints can be read independently. Only the rank preprint uses the planar hypothesis. The [verification guide](VERIFY.md) distinguishes exact mathematical certificates from finite diagnostic checks.
