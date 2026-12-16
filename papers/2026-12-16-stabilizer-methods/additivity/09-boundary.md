# 全码取等区中三比特无镜像态的逐态分类

[证明附录目录](README.md) · 2026-12-16 · AI 辅助研究预印本，未经同行评议或完整形式化验证。

记 $`A=\sqrt\rho`$，物理维数 $`D=8`$，$`m_0=1/\sqrt D`$，$`c=(\ln D-S(\rho))/2`$。称「有镜像」为存在 Clifford C 满足 $`C\bar\rho C^\dagger=\rho`$。沿用[第一篇](01-compression.md)的 h、g、B 和[第四篇](04-conjugation.md)的 M。关注闭区域

```math
                         h(A)\le m_0.                               \tag{1}
```

在三比特，所有真子码的归一压缩率至多 h，所以 (1) 等价于全码达到 M。这里包括全秩与奇异态，也包括与真子码并列取等的边界。

**定理。** 在 (1) 内，对无镜像的每个 $`\rho`$，下列条件等价。

```math
 \begin{aligned}
 &\rho\in\mathcal A,\\
 &d(\rho\otimes\bar\rho)=2d(\rho),\\
 &d(\rho)=c,\\
 &g(A)\le\sqrt8,\quad\text{即存在三位自由态 }\omega
                                      \text{ 使 } A\preceq\sqrt8\,\omega .
 \end{aligned}                                                       \tag{2}
```

满足时还有 $`R(\rho)=d(\rho)=c`$。否则 $`d(\rho)>c`$ 并与共轭有严格缺口。最后一项只需单份的半正定可行性检验。若 $`\rho`$ 满秩且无镜像，则在 (1) 内一律失败。

包括有镜像点时，仍有精确的共轭等号判据

```math
  d(\rho)=c
      \quad\Longleftrightarrow\quad
  \rho\text{ 有镜像，或 }g(A)\le\sqrt8.                             \tag{3}
```

有镜像且 $`g(A)>\sqrt8`$ 时，(3) 只决定共轭配对。等权七词端点说明这种情况下仍然可能对任意余态强加。

## 1　支配足够

若 $`A\preceq\sqrt D\,\omega`$，则

```math
       m_0=\operatorname{Tr}(A^2)/\sqrt D
                \le\operatorname{Tr}(A\omega)\le h(A)\le m_0.
```

正算符 $`\omega-A/\sqrt D`$ 因而支撑在 A 的核上。若 A 满秩，则 $`\operatorname{Tr}A=\sqrt D`$，只可能是全混态。一般地，在目标支撑上参考正好为 $`A/\sqrt D`$，故 $`R(\rho)\le c`$。由[第四篇式 (1) 及反界](04-conjugation.md)有 $`R(\rho)\ge d(\rho)\ge c`$，且 $`d(\rho\otimes\bar\rho)=2c`$。

三位的一次公式给 $`B(A)=\max\{h(A),g(A)/8\}=m_0`$。用[第一篇式 (3)](01-compression.md)的典型检验，在支撑外拒绝，得任意余态上的费用增量至少为 $`\operatorname{Tr}\rho\ln A-\ln m_0=c`$。这证明充分性，无须无镜像假设。

## 2　无镜像时的满 Bell 障碍在邻域里一致

以下固定无镜像的 A 并假设 (1)。A 不是标量。它与每个非恒等 Pauli 都不对易。否则在两个四维本征码上分块，每块归一 HS 范数均至多 $`m_0`$，两块平方的平均又为 $`m_0^2`$，迫使两块取等。由[两位界的严格性](../../2026-12-16/conjugate-defect.md) §7.1，非标量两位正算符的归一 HS 范数严格低于其 h。两块只可能都是 $`m_0 I`$，矛盾。同理，若在 Clifford 坐标下分为一位乘两位，各因子必须都在全码达到 M，因 M 乘法，仍只能都是标量。一位的非标量严格性由 Bloch 向量最大分量界直接得到。

对任意非零正算符 H，记

```math
 \gamma(H)=\sup_{N\ge1,\ U\ {\rm Clifford}}
       \left(\frac{\operatorname{Tr}
          (H^{\otimes N} U\bar H^{\otimes N}U^\dagger)}
          {\|H\|_{\rm HS}^{2N}}\right)^{1/N}.
```

则 $`\gamma(A)<1`$。若等于一，可取无界 N 上满 Bell 内积至少 $`e^{-o(N)}`$，有限 N 取等时直接重复。由 A 不与非平凡 Pauli 对易，[第四篇 §2.3](04-conjugation.md)的字符偏置小于一且正偏置张成，故[分层刚性](03-characters.md)适用。第四篇从式 (6) 到局部传送的证明只用这两条和不可分解性，已经不需真子码严格。这里两侧都是 N 个三位整块，每个未分拆输出恰好占满一个输入。除 $`o(N)`$ 个例外均须逐块镜像，矛盾。

这个严格损失在 A 的一个邻域内一致，以下给出无需交换 N 极限和邻域极限的证明。由于左右 Pauli 乘法的线性张成是整个矩阵空间的全部线性变换，$`P A Q`$ 张成整个矩阵空间，其中 P、Q 取 Pauli。具体地，用任一非零矩阵元配合两边矩阵单位可产生任意矩阵单位，再把左右矩阵单位展开。固定一组基，故当 $`\|H-A\|_{\rm HS}\le\delta`$ 时可写

```math
          H=A+\sum_{P,Q} z_{PQ} P A Q,\qquad
                          \sum|z_{PQ}|\le C_A\delta .
```

在定义的两侧分别展开。每一项移项后形如
$`\operatorname{Tr}(A^{\otimes N} U_1\bar A^{\otimes N}U_2^\dagger)`$，两酉均为 Clifford。以正平方根夹住两酉再用 HS Cauchy，其绝对值至多 $`\|A\|_{\rm HS}^{2N}\gamma(A)^N`$。所以

```math
       \gamma(H)\le (1+C_A\delta)^2
                 \frac{\|A\|_{\rm HS}^2}{\|H\|_{\rm HS}^2}\gamma(A).
                                                                    \tag{4}
```

对充分近的正算符，这一上界统一小于一。

## 3　把支配失败变为一阶压缩损失

假设 $`g(A)>\sqrt D`$。锥对偶给固定 $`B_0\succeq0`$，使 $`h(B_0)\le1,\ \operatorname{Tr}(AB_0)>\sqrt D`$。令

```math
 H_\delta=A+\delta B_0+\delta^2 I,\quad
 L_\delta=\|H_\delta\|_{\rm HS}/\sqrt D,\quad
 \tau_\delta=H_\delta^2/\operatorname{Tr}(H_\delta^2).
```

由

```math
 h(H_\delta)\le m_0+\delta+\delta^2,\qquad
 L_\delta=m_0+\delta\operatorname{Tr}(AB_0)/\sqrt D+O(\delta^2)
```

得 $`h(H_\delta)\le(1-\kappa\delta)L_\delta`$，某 $`\kappa>0`$ 对所有充分小的正 $`\delta`$ 有效。故 $`M(H_\delta)=L_\delta`$。特别地，所有真子码的损失至少为一阶。

我们断言还存在 $`a>0`$，使

```math
           \ln\frac{L_\delta}{h_\infty(H_\delta)}
                            \ge a\delta                            \tag{5}
```

对所有充分小的正 $`\delta`$ 成立。否则取 $`\delta_j\downarrow0`$ 使左侧为 $`o(\delta_j)`$。由超乘可取趋于无穷的偶数 $`n_j`$，在这些长度的稳定子得分至少为
$`L_{\delta_j}^{n_j}\exp[-o(\delta_j)n_j]`$。

用[第四篇 §2.1–2.2](04-conjugation.md)的删除证明，逐次删三位整块。当检查投影秩介于零和六之间，有固定零位或共同经典位时损失因子至多 $`1-\kappa\delta_j`$。否则为部分 Bell 展平，A 不可分，有限种展平的算子范数与 HS 范数之比在邻域内一致小于一。减小 $`\kappa`$ 即能同时覆盖。在任意删除次序中，中间降秩的次数至多 $`o(\delta_j)n_j/(\kappa\delta_j)=o(n_j)`$。因而仍可得到两侧各 $`N_j=n_j/2`$ 块的满 Bell 稳定子，损失 $`e^{-o(n_j)}`$。这会给 $`\gamma(H_{\delta_j})\to1`$，与 (4) 矛盾。这里没有使用对变化块的分层字符定理，分层只在固定的 A 上调用一次。

## 4　测试代价是二阶小量

用 $`H_\delta`$ 的谱测量，经典相对熵变分得

```math
 \begin{aligned}
 d(\rho)&\ge \operatorname{Tr}\rho\ln H_\delta-\ln h_\infty(H_\delta)\\
        &=c-\tfrac12D_{\rm U}(\rho\Vert\tau_\delta)
                      +\ln(L_\delta/h_\infty(H_\delta)).
 \end{aligned}
```

无需 A 与 $`B_0`$ 对易。事实上
$`D_{\rm U}(\rho\Vert\tau_\delta)=O(\delta^2(1+|\ln\delta|))`$。
取 $`A,\sqrt{\tau_\delta}`$ 的本征基，分别记特征值 x、y。按基变换矩阵的元素模平方加权，散度等于
$`x^2\ln(x^2/y^2)-x^2+y^2`$ 的双重和，后两项总计抵消。因 $`0\le x\le1,\ 1\ge y\ge c_0\delta^2`$，每项至多
$`C(1+|\ln\delta|)(x-y)^2`$。除以 $`y^2`$ 后，令 $`s=x/y`$，在 $`[0,2]`$ 上由可去奇点和紧性，在 $`s>2`$ 上由 $`(s-1)^2\ge s^2/4`$ 得此界。加权平方和为 $`\|A-\sqrt{\tau_\delta}\|_{\rm HS}^2=O(\delta^2)`$。

由 (5)，取足够小而固定的 $`\delta`$ 得 $`d(\rho)>c`$。这证明无镜像时支配的必要性。若有镜像，配对等于同态两份的正则化费用，两者均为 $`2c`$，得 (3)。

## 5　适用范围

本篇利用三位的两个特殊事实。真子码的归一 HS 范数至多 h，并且与 Pauli 对易的并列取等非标量态被两位严格性排除。若只知道 $`h(A)>m_0`$，本篇不能由 g 失败推出非加。若有镜像，满 Bell 可完全匹配，(4) 的严格损失也不再成立。
