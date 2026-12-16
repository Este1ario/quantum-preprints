# 早期研究归档

[返回当前预印本](README.zh-CN.md) · [English archive](ARCHIVE.md)

## 2026 年 12 月 16 日

- [稳定子保真度、魔态转换与近似稳定子秩](papers/2026-12-16-stabilizer-methods/README.zh-CN.md) · 三篇英文预印本、源码、复算程序及强加性证明附录。近似秩结论依赖文中列出的平面几何假设。
- [魔态转换、可加性与仿射切片](papers/2026-12-16/) · 同日早期八份稿件。

## 2026 年 12 月 15 日归档

**2026 年 12 月 15 日 · 第二批预印本 · [本次发布](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre.2) · [English](ARCHIVE.md)**

合集共 **20 篇、224 页**。本次新增 11 篇、123 页。[第一批九篇](https://github.com/Este1ario/quantum-preprints/releases/tag/2026-12-15-pre)的 PDF 均保持不变。研究使用 OpenAI Codex 辅助，尚未经独立的人类同行评审。本版不声明整篇论文已通过 Lean 形式化验证。

## 本次新增

| 专题 | 手稿 | 页数 |
|---|---|---:|
| 魔态浓缩 | [任意位数纯态的八份精确 CCZ 浓缩](papers/eight.pdf) | 8 |
| 弱魔态 | [弱魔态的通用精确 CCZ 浓缩率](papers/weak.pdf) | 11 |
| 全空间谱尾 | [稀疏奇偶校验与稳定子秩临界律](papers/addresses.pdf) | 10 |
| 秩与保真度 | [泡利方向附近的稳定子秩与保真度](papers/curves.pdf) | 11 |
| 统一理论 | [量子谱空间的稳定子复杂度理论](papers/spectral.pdf) | 29 |
| 精确支撑 | [加权魔态谱子空间中的最小稳定子秩](papers/exact.pdf) | 6 |
| 稀疏激发 | [稀疏激发的稳定子压缩](papers/sparse.pdf) | 10 |
| 信息谱 | [泡利压缩与乘积态的信息谱](papers/blocks.pdf) | 9 |
| 无序系统 | [无序伊辛图上的局域超额与秩惩罚谱尾](papers/disorder.pdf) | 13 |
| 自旋扇区 | [总自旋重数与秩惩罚魔态谱尾](papers/sectors.pdf) | 6 |
| 指数精度 | [稳定子能量阈值处的指数精度](papers/leakage.pdf) | 10 |

八份门槛要求成功率保证对输入位数一致。弱态渐近产率允许块长增长。[稀疏奇偶校验](papers/addresses.pdf)在假设 (F) 下将[早期临界指数稿](papers/improved.pdf)的三次对数损失缩至一次，最后一个对数尚未消去。[秩与保真度曲线](papers/curves.pdf)中需要稀疏常数 Γ 为正的结论保留此前提。完整谱空间与限制在同一稳定子基中的输入是不同条件。

## 第一批手稿

| 专题 | 手稿 | 页数 |
|---|---|---:|
| 经典模拟 | [单层并行量子门后的泡利期望计算分类](papers/layer.pdf) | 15 |
| 量子门 | [第三层量子门的稳定子复杂度与 Choi 熵](papers/entropy.pdf) | 16 |
| 魔态 | [稳定子秩惩罚下魔态谱尾的临界指数，修订版](papers/improved.pdf) | 11 |
| 临界窗口 | [两种量子系统的高斯窗口](papers/gaussian.pdf) | 11 |
| 集体自旋 | [集体量子自旋的谱投影、3/2 次幂律与 Airy 过渡](papers/collective.pdf) | 13 |
| 指数矩 | [正则化秩惩罚下的三次指数矩界](papers/cubic.pdf) | 8 |
| 谱端点 | [谱边缘的指数稳定子秩](papers/edge.pdf) | 7 |
| 魔态蒸馏 | [保持自由边界的稳定子归约与二元拟阵的枢轴事件](papers/boundary.pdf) | 7 |
| 张量几何 | [低激发空间的相对体积与合并障碍](papers/volume.pdf) | 13 |

## 阅读说明

单层分类研究精确求值和特定的相对误差模型。对既有文献的讨论限于一般第三层门的共轭方向，普通 T 深度一的结论不受影响。几何布局下的最坏时间下界使用稀疏指数时间假设。

部分秩下界以魔态张量幂的指数下界为外部输入。临界指数修订版在相应前提下确定了对数意义的指数 2，统一二次律仍未解决。

本版只发布 PDF 和[文件校验值](SHA256SUMS)。论文提到的数值程序未随本版公开。[此前的通用谱尾论文](https://github.com/Este1ario/pauli-spectral-tails/releases/tag/v1.0-pre)单独维护。
