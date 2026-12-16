# Verification guide · 复验指南

[English](README.md) · [中文](README.zh-CN.md) · [Pinned Lean source archive](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/quantum-lean-v1.zip)

## Manuscripts

The two English manuscripts contain the theorem statements. Their mathematical text from the abstract onwards matches the checked version. The public headers provide attribution and an ORCID link. Chinese translations are reading aids. Compile in the papers directory with a recent TeX Live installation, twice per document to resolve links.

~~~sh
pdflatex -no-shell-escape p1-cubic.tex
pdflatex -no-shell-escape p2-rigidity.tex
xelatex -no-shell-escape p1-cubic-zh.tex
xelatex -no-shell-escape p2-rigidity-zh.tex
python -B p1-finite.py
~~~

The Chinese editions use SimSun, SimHei and KaiTi. The script is the finite.py cited in the first paper, distributed with a p1- prefix. Use Python 3.10 or later with assertions enabled. It checks integer bounds, including the two failure exponents −959 and −358. It does not search for a particular 768-qubit sample.

## Formal statements

Download and extract the [Lean package](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/quantum-lean-v1.zip). Follow its README with the pinned Lean 4.36.0 and Lake manifest. The archive SHA-256 is **01dd0dcba5307da6686420dc6157e4fe96c4e06875c590d0a80098037fa98ad2**.

| Paper | Entry file | Key results |
|---|---|---|
| Cubic phases | [Cubic.lean](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Cubic.lean) | C05_moment, C08_full, C08_homogeneous, C09_fixed_sample, C10_probability |
| Pure qubit conversions | [Rigidity.lean](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Rigidity.lean) | R01_yield_rate, R09_reversible, R09_strong, R10_rates, R11_linear, R12_window |

[Statement types](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/statements.tsv) · [Axiom checks](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/axioms.txt) · [Kernel replay](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/kernel-replay.txt) · [Paper checksums](papers/verified-v1.sha256)

## 中文说明

下载证明包后按包内 README 操作。论文末尾的声明名可用于定位源码，表中入口供反向核对数学前提。证明检查覆盖形式命题，不能替代对中文翻译、文献归属和研究意义的人工判断。两篇论文及译稿各 10 页。校验论文文件时在 papers 目录使用 verified-v1.sha256，注意以原始字节核对。
