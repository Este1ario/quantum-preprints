# 固定块压缩与任意余系统的乘积界

[证明附录目录](README.md) · 2026-12-16 · AI 辅助研究预印本，未经同行评议或完整形式化验证。

设 $`\mathcal F_m`$ 为 m 比特纯稳定子投影的凸包。本文和后续各篇用自然对数。记

```math
 R(\rho)=\min_{\omega\in\mathcal F_m}D_{\rm U}(\rho\Vert\omega),\quad
 d(\rho)=\lim_n R(\rho^{\otimes n})/n,\qquad
 \mathcal A=\{\rho:\ d(\rho\otimes\sigma)=d(\rho)+d(\sigma)
                    \text{ 对每个有限比特态 }\sigma\}.
```

所有极限先固定整态，任意跨块、跨副本的稳定子混合参考均可用。本文先解一个正算符问题。它将检验余系统的步骤消去，给出后文的强加性充分条件。

## 1　固定首因子所需的有限几何

对正半定算符 G，定义

```math
 h(G)=\max_{s\ {\rm stab}}\langle s|G|s\rangle,\qquad
 g(G)=\min\{t\ge0:G\preceq t\omega,\ \omega\in\mathcal F\}.
```

两者均取一次齐次。归一态的 g 等于一加广义鲁棒性。锥对偶给
$`g(G)=\max_{B\succeq0,\ h(B)\le1}\operatorname{Tr}(GB)`$。
确实，原问题是用非负权重的纯稳定子投影之和支配 G，并最小化权重和。严格可行性来自全基投影的足够大倍数和对偶侧的小正标量。g 张量次乘，令 $`g_\infty(G)=\lim_n g(G^{\otimes n})^{1/n}=\inf_n g(G^{\otimes n})^{1/n}`$。此量没有平滑，也没有减掉普通熵。

对 m 位正算符 A，考虑

```math
 B(A)=\sup_{H\succeq0,\ H\ne0}\frac{h(A\otimes H)}{h(H)} .
```

余算符 H 可以任意大。设 V 是 j 个逻辑比特的稳定子码编码，即补零后作 Clifford，允许 $`0\le j\le m`$。不同的逻辑 Clifford 坐标不影响 g。我们证明

```math
 \boxed{ B(A)=\max_V 2^{-j}g(V^\dagger A V),\qquad
 \lim_n B(A^{\otimes n})^{1/n}
     =\max_V 2^{-j}g_\infty(V^\dagger A V). }                         \tag{1}
```

右端都只取**单个 m 位块**上的码。第二式里的重复继承同一编码。只把第一式代入 n 份，原本会出现所有横跨 n 份的码，不能按定义直接互换最大值与正则化。

**一次比较。** 跨侧纯稳定子按双侧正规形写成 $`(V\otimes W)|\Phi_{2^j}\rangle`$。在 H 侧留下的次归一正算符是
$`2^{-j}W(V^\dagger A V)^{\mathsf T}W^\dagger`$。转置和编码保持自由性，故任意 H 的得分至多为右边第一项的最大值乘 $`h(H)`$。规定 W 为恒等，取对偶最优 H 即达。特别地 $`B(A\otimes A')\le B(A)B(A')`$，先后剥去两个因子即可。跨系统的任意正算符测试与保留任意维余态的自由主导是同一个对偶问题。

## 2　稳定子列上的两种选择

**引理。** 有任意多的等长 m 位块以及一个余部，整体为纯稳定子。对固定正整数 L，只要块数超过仅依赖 m、L 的常数，就可以挑出 L 个块，满足以下之一。

1. 它们的联合边缘恰为全混态。
2. 存在同一个非恒等 Hermitian Pauli 字 W，在这 L 个块上分别读 W，各读数必定相同。允许某个值的概率为零。

**证明。** 记整体无符号稳定子空间为 $`S=S^\perp`$，正交按辛形式取。把第 i 块上的局部 Pauli 标签 v 映入 $`S^*`$，即取函数 $`s\mapsto[v,s_i]`$。在每个有非零核向量的块上选一个带号局部稳定子。有足够多这类块时由鸽巢原理可取 L 个相同的带号字。除去少于 $`2(4^m-1)L`$ 个这类块后，可只看映射单射的块。

其像为 $`2m`$ 维子空间。贪心取像的和为直和的极大块集。若有 L 个，合并映射单射，说明没有非平凡稳定子支撑在这些块中，给第一种选择。否则总和维数至多 $`2m(L-1)`$，余下每个像与此和有非零交。选一条非零交向量并记其原标签。交向量与原标签只有有限种组合。取足够多同一组合的块，则任意两块上相同 W 的乘积与 S 正交，因而在 S 中，实际符号可能为正或负。以其中一块为基准，将读数相同和相反分开，再取大的一类即可。比如在排除局部核后，另有 $`(L-1)+2L(4^m-1)2^{2m(L-1)}`$ 块便已足够。□

这里使用的是整条纯稳定子上的约束。不能从逐块边缘全混直接断言联合全混。第二种选择正是防止这种误用的分支。

## 3　证明正则化公式

式 (1) 的下界直接用 $`V^{\otimes n}`$。上界对物理位数 m 归纳，零位是标量。记所求右端为 a，非零 A 时 $`a\ge h(A)>0`$。取任意 $`a'>a`$，先取充分大的固定 L。

给定任意余算符 H，选取实现 $`h(A^{\otimes n}\otimes H)`$ 的纯稳定子。对引理选中的 L 个块，把余下正算符整体记为 $`H'=A^{\otimes(n-L)}\otimes H`$，只置换物理块。

**联合全混。** 整个切口包含 $`mL`$ 对 Bell。一次比较中 V 可取恒等，代价至多 $`2^{-mL}g(A^{\otimes L})`$。因单块全码也在最大值中，L 足够大时这不超过 $`(a')^L`$。

**共同读数。** 把稳定子向量分成 W 读数全正和全负两部分 $`v_+,v_-`$。每个非零部分经归一及逐块解码仍为稳定子。由 $`A^{\otimes L}\otimes H'`$ 的正性，两部分之和的得分不超过两项单独得分之和的两倍。令 $`V_\pm`$ 是 W 两个本征码固定的编码，$`A_\pm=V_\pm^\dagger A V_\pm`$。于是得分至多

```math
     2\sum_{\pm}\|v_\pm\|^2 B(A_\pm^{\otimes L}) h(H')
         \le 2\max_{\pm} B(A_\pm^{\otimes L}) h(H').
```

两侧小码的进一步编码与 $`V_\pm`$ 复合仍为 A 的单块编码。归纳假设故给 $`\lim_L B(A_\pm^{\otimes L})^{1/L}\le a`$。零压缩直接忽略。m 固定，W 只有有限种，可以统一取 L 连同因子 2 一起吸收在 $`(a')^L`$ 内。这里付费的是两个共同读数，若误计为 $`2^L`$ 个则结论不成立。

两种情况都得到 $`B(A^{\otimes n})\le(a')^L B(A^{\otimes(n-L)})`$，只要 n 足够大。每步对新上确界重新选稳定子即可，不需维持同一条记录。固定 L 后最终余数有界，取 n 次根再让 $`a'\downarrow a`$。这证明 (1)。

**三位特例。** 对 $`m=3`$，

```math
 \lim_n B(A^{\otimes n})^{1/n}=\max\{h(A),g_\infty(A)/8\}.             \tag{2}
```

确实，j 至多二时正算符满足
$`\|G\|_{\rm HS}\le2^{j/2}h(G)`$。
由锥对偶和 Hilbert–Schmidt Cauchy 可得 $`g(G)\le2^j h(G)`$。因此真子码各项都至多 $`h(A)`$，秩一最优码取等。这里的两位界为 Yi Yu 的已知结果，证明来源见末尾。

## 4　从正算符到带任意余系统的熵界

记 $`b(A)`$ 为 (1) 的右端。固定态 $`\rho`$ 及正定 A。对任意有限态 $`\sigma`$ 有

```math
 d(\rho\otimes\sigma)-d(\sigma)
     \ge \operatorname{Tr}\rho\ln A-\ln b(A).                       \tag{3}
```

以 $`T_n`$ 测第一侧 $`\sum_i(\ln A)_i`$ 是否至少为 $`n(\operatorname{Tr}\rho\ln A-\delta)`$。通过率 $`p_n\to1`$ 由独立测量得出。对任意自由参考，成功余算符受一个自由态乘 $`B(T_n)`$ 支配，失败余算符受原自由边缘支配。前者由 g 对偶或逐列 Bell 收缩，后者由偏迹得出。因

```math
 T_n\preceq e^{-n(\operatorname{Tr}\rho\ln A-\delta)}A^{\otimes n},
```

故 $`\limsup_n n^{-1}\ln B(T_n)\le\ln b(A)-\operatorname{Tr}\rho\ln A+\delta`$。测量后保留成功标志及余态，实际余态两支均为 $`\sigma^{\otimes n}`$。由数据处理和算子对数单调性，

```math
 R((\rho\otimes\sigma)^{\otimes n})
 \ge R(\sigma^{\otimes n})-p_n\ln B(T_n)-h_{\rm nat}(p_n).
```

除 n，送 $`\delta\downarrow0`$ 即得。投影 A 且目标支撑在其中时直接用 $`T_n=A^{\otimes n}`$，得右端 $`-\ln b(A)`$。因此只要这种测试给足 $`d(\rho)`$，次可加性便证明 $`\rho\in\mathcal A`$。这一判据单独只给充分性。

**已有输入。** Bell 正规形见[小纯因子稿 §3](../../2026-12-16/strong-additivity.md)。两位正算符界见 [Yu 定理 3](https://zenodo.org/records/24703201/files/Yu_2026_stabilizer_alignment_two_qubits.pdf#page=3)及[混合插值稿 §2](../../2026-12-16/mixed-interpolation.md)。保留余态的单次熵论证承接[小纯因子稿式 (19)](../../2026-12-16/strong-additivity.md)，此处测试可为投影而不要求秩一。
