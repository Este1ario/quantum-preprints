# 量子信息与稳定子复杂度

**Dongjun Fang** · 北京理工大学 · [ORCID](https://orcid.org/0009-0009-1430-4201) · [English](README.md)

## 已完成 Lean 4 形式化的预印本

2026 年 12 月 17 日 · 第 1 版 · [证明仓库](https://github.com/Este1ario/quantum-lean) · [下载源码包](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/quantum-lean-v1.zip) · [复验指南](VERIFY.md)

### 1. Clifford 魔态的稳定子保真度不具有乘性

[英文论文](papers/p1-cubic.pdf) · [中文译稿](papers/p1-cubic-zh.pdf) · [英文源码](papers/p1-cubic.tex) · [中文源码](papers/p1-cubic-zh.tex) · [有限算术复算](papers/p1-finite.py) · [Lean 定理](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Cubic.lean)

把两个相同的魔态放在一起，最优稳定子保真度能否比单份保真度的平方高出指数倍？本文用随机三次相位态给出肯定答案，并在同一高概率事件上求得所有偶次张量幂的精确值。独立的有限计数证明了 768 个量子比特时反例已经存在，未指定具体样本。

### 2. 纯单比特魔态渐近可逆转换的刚性

[英文论文](papers/p2-rigidity.pdf) · [中文译稿](papers/p2-rigidity-zh.pdf) · [英文源码](papers/p2-rigidity.tex) · [中文源码](papers/p2-rigidity-zh.tex) · [Lean 定理](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/Rigidity.lean)

在文中的稳定子操作或完全保持稳定子的信道模型下，两个固定的纯单比特非稳定子态能够渐近无损互转，当且仅当它们属于同一单比特 Clifford 轨道。异轨时，两个方向在接近单位速率时的联合分数都指数衰减。本文未求出全部异轨最优速率。

**审查范围**　两篇均为预印本，尚未经独立同行评议。形式化范围见 [Lean 声明索引](https://github.com/Este1ario/quantum-lean/blob/47cc30ab2cd3f12cfeef0b7cc5d0de7247ae88a6/statements.tsv)。中文稿供对照阅读，以英文稿为准。研究、证明构造、形式化与写作深度使用了 OpenAI Codex，另有 AI 辅助核对论文与形式化声明。

---

## 早期研究归档

[完整中文目录](ARCHIVE.zh-CN.md) · [English archive](ARCHIVE.md)

| 合集 | 内容 |
|---|---|
| [12 月 16 日 · 稳定子方法](papers/2026-12-16-stabilizer-methods/README.zh-CN.md) | 三篇早期预印本与数学补充材料 |
| [12 月 16 日 · 资源转换与加性](papers/2026-12-16/) | 八份研究手稿 |
| [12 月 15 日 · 第二批合集](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre.2) | 二十篇手稿，含首批内容 |

历史文件和原链接均保留。各稿的前提、条件性结论和验证状态以当时的说明为准。上方两篇的形式化结果不覆盖整个归档。
