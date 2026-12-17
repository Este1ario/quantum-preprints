# Verification guide · 复验指南

[English](README.md) · [中文](README.zh-CN.md) · [Lean source for papers 1–2](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/quantum-lean-v1.zip)

## Manuscripts

The three English manuscripts contain the theorem statements. The third paper is the I4 text with a public header and updated instructions for the public proof archive. The public headers provide attribution and an ORCID link. Chinese translations are reading aids. Compile in the papers directory with a recent TeX Live installation, twice per document to resolve links.

~~~sh
pdflatex -no-shell-escape p1-cubic.tex
pdflatex -no-shell-escape p2-rigidity.tex
xelatex -no-shell-escape p1-cubic-zh.tex
xelatex -no-shell-escape p2-rigidity-zh.tex
pdflatex -no-shell-escape p3-entropy.tex
xelatex -no-shell-escape p3-entropy-zh.tex
python -B p1-finite.py
~~~

The Chinese editions use SimSun, SimHei and KaiTi. The script is the finite.py cited in the first paper, distributed with a p1- prefix. Use Python 3.10 or later with assertions enabled. It checks integer bounds, including the two failure exponents −959 and −358. It does not search for a particular 768-qubit sample.

## Formal statements for papers 1–2

Download and extract the [Lean package](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/quantum-lean-v1.zip). Follow its README with the pinned Lean 4.36.0 and Lake manifest. The archive SHA-256 is **01dd0dcba5307da6686420dc6157e4fe96c4e06875c590d0a80098037fa98ad2**.

| Paper | Entry file | Key results |
|---|---|---|
| Cubic phases | [Cubic.lean](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Cubic.lean) | C05_moment, C08_full, C08_homogeneous, C09_fixed_sample, C10_probability |
| Pure qubit conversions | [Rigidity.lean](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Rigidity.lean) | R01_yield_rate, R09_reversible, R09_strong, R10_rates, R11_linear, R12_window |

[Statement types](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/statements.tsv) · [Axiom checks](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/axioms.txt) · [Kernel replay](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/kernel-replay.txt) · [Paper checksums](papers/verified-v1.sha256)

## Paper 3 · The two-qubit boundary

[Lean archive](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-entropy-lean.zip) · [Statement index](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-statements.tsv) · [Kernel log](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-replay.txt) · [Manuscript checksums](papers/p3-entropy.sha256)

Extract the archive and follow the README in p3-entropy. The I4 clean build used Lean 4.36.0 and the locked mathlib revision. The full project includes dependencies shared with the earlier work. It covered 1,126 modules, with 18,105 distinct names inspected for axioms and 18,104 logical entries replayed. The index identifies 203 audit entries and 40 additional theorems. The ordered-ring formula is covered. General quantifier elimination is external mathematical background.

Archive SHA-256 `b3e078e0294acd101fca10841ad40eacab5919a9c59c312d98c8f513702f49f0`

## 中文说明

前两篇使用原证明包，第三篇请下载[单独的证明包](https://github.com/Este1ario/quantum-lean/blob/57dca13eaddf597b61552bdd189e92a3aa69efd8/p3-entropy-lean.zip)，解压后按包内 README 操作。论文附录列出的声明名可用于定位源码。第三篇英文稿 38 页，中文译稿 34 页，以英文稿为准。进入 papers 目录后，分别用 verified-v1.sha256 和 p3-entropy.sha256 核对原始文件。机器验证覆盖具体形式命题，翻译、文献归属和研究意义仍需人工判断。
