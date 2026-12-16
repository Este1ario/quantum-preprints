# Verification guide

[English index](README.md) · [中文目录](README.zh-CN.md)

The three papers total 18 pages. Work from this directory with standard Python 3.11 or later and assertions enabled. No network access or third-party packages are needed for the checks below. The PDF sources use pdfLaTeX and standard mathematical packages. Run pdfLaTeX twice on each source from its own directory to resolve references. File hashes are in [SHA256SUMS](SHA256SUMS).

## Five-qubit fidelity

~~~text
python -B alignment/cap5_strong.py
python -B alignment/replay5.py
python -B alignment/cap5.py
~~~

The first program proves the polynomial sign and expectation inequalities for the bound 177/1000. The two Bernstein subdivisions use 365 and 199 leaves. The second program uses separately recorded orbit counts, rational interpolation and a different subdivision order, with 149 and 103 leaves. The third program checks a smaller certificate for 1131371/6400000, already above the five-qubit threshold. All three calculations use exact comparisons. The reduction to these inequalities and the underlying moment theorem are mathematical inputs.

## Adaptive conversion

~~~text
python -B conversion/tree_cert.py
python -B conversion/tree_check.py
~~~

The first program encloses the rate constants by rationals. The upper endpoints are 0.2570559867809564 for adaptive operations and 0.2571196281620087 for the success Choi cone. The second checks 48,960 axis and record combinations in 72 small protocols. The general query argument is in the paper.

## Approximate stabilizer rank

~~~text
python -B rank/check_first.py
python -B rank/bound_method.py
~~~

The first program verifies numerical slack for the exponent 0.0052 and runs finite Pauli tests. The second covers the continuous parameter domain in the last proposition by 8,131 rational boxes. Neither program verifies the external planar hypotheses. See [the pinned arithmetic tensor geometry source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) and [Lu and Ding, External Input 2.1](https://hexagonmath.org/pdf/2612.01599v1#page=3).
