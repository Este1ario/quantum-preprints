# 任意三比特 Clifford 子群的不变态族

[证明附录目录](README.md) · 2026-12-16 · AI 辅助研究预印本，未经同行评议或完整形式化验证。

本篇把[第五篇定理 1](05-commutative.md)推广到不要求交换的固定点代数。整族问题有一个有限维充要判据，不牵涉任何余态、正则化或副本数。单个态的对称群也可拿来做整族检验，整族否定不必然否定这个点。

记 G 为任意三比特 Clifford 子群（忽略整体相位），

```math
  \mathcal C=\{X:UXU^\dagger=X,\ U\in G\},\qquad
  \mathcal S(\mathcal C)=\{\rho\in\mathcal C:\rho\succeq0,\ \operatorname{Tr}\rho=1\}.
```

$`\mathcal C`$ 是复矩阵星代数。以 $`\mathcal T`$ 表示 G 平均。沿用[第一篇](01-compression.md)的 h、d 和 $`\mathcal A`$。

**定理。** $`\mathcal S(\mathcal C)\subseteq\mathcal A`$ 当且仅当至少满足下列一项。

* 对每个 $`A\succeq0,\ A\in\mathcal C`$，有 $`h(A)\ge\|A\|_{\rm HS}/\sqrt8`$。
* 存在统一的 Clifford C，对 $`\mathcal C`$ 中每个 Hermitian A 有 $`C\bar A C^\dagger=A`$。

第一项是实半代数可判定问题。例如在 $`h(A)\le1`$ 下检验是否存在 $`\operatorname{Tr} A^2>8`$，写成有限线性不等式、半正定主子式和一个严格二次不等式即可。第二项只需对实线性基检查有限个 Clifford。第一项还等价于族内所有正算符对任意余正算符的单份 h 乘法。第二项可以在第一项失败时成立，此时用到正则化。

## 1　必要性和统一镜像的含义

若第一项失败，反向严格不等式在 $`\mathcal C`$ 的 Hermitian 部分含有正定开集。确实先加小正标量再取邻域即可。对三位 A，所有真子码归一压缩均至多为 $`h(A)`$，据[第一篇 §3](01-compression.md)所用的两位界。故开集上全码严格取等。若第二项也失败，按 C 分别取 $`C\bar A C^\dagger=A`$ 的解，这些真线性子空间的有限并不能覆盖开集。对其余的 A 取
$`\rho=A^2/\operatorname{Tr} A^2`$。
由[第四篇定理 1](04-conjugation.md)，有 $`d(\rho\otimes\bar\rho)<2d(\rho)`$。这还给出在族的相对内部非空开集上的失败。

若第二项成立，对任意 Hermitian $`A,B\in\mathcal C`$，$`i[A,B]`$ 仍是其中的 Hermitian 元素。反线性映射对它既应保持又应变号，故 $`[A,B]=0`$。因此 $`\mathcal C`$ 交换，取其极小投影 $`P_i`$，则 $`\mathcal T`$ 是 HS 正交投影

```math
               \mathcal T(X)=\sum_i P_i
                    \frac{\operatorname{Tr}(P_i X)}{\operatorname{rank}P_i}.
```

第二项正好给同一个 C 保持全部扇区。[第五篇 §2–3](05-commutative.md)的类型支配证明适用，得充分性。这一步未把反线性映射直接作用于复解析插值曲线。

## 2　正算符乘法只需在首侧固定点上检验

设第一项成立，$`A\succeq0`$ 在 $`\mathcal C`$，H 是任意有限比特上的正算符。则

```math
                         h(A\otimes H)=h(A)h(H).                   \tag{1}
```

检验任意跨侧稳定子列。若逻辑 Bell 位数至多二，按双侧正规形和两位界，两侧各自的归一 HS 范数都至多原 h。若有三对 Bell，在 A 一侧是全码。将逻辑 Clifford 与转置吸收进另一侧的三位正压缩 B，得分为 $`\operatorname{Tr}(AB)/8`$，$`h(B)\le h(H)`$。此时

```math
 \frac{\operatorname{Tr}(AB)}8
 =\frac{\operatorname{Tr}(A\mathcal T(B))}8
 \le\frac{\|A\|_{\rm HS}\|\mathcal T(B)\|_{\rm HS}}8
 \le h(A)h(\mathcal T(B))\le h(A)h(H).
```

对 $`\mathcal T(B)`$ 使用的是族内的界，因为它已经在 $`\mathcal C`$ 内。积列给等号。反过来，若 (1) 对族内 A 和任意 H 成立，取 $`H=\bar A`$ 和满 Bell 列就得到第一项。

## 3　合适的解析曲线可以逐点取在固定点里

选纯化矩阵 $`X=\sqrt\rho`$，此处辅助列数取八。对有限矩阵 Z 用 Hilbert–Schmidt 范数及

```math
   D_c(Z)=\sqrt{h(ZZ^\dagger)},\qquad
   a_c(Z)=\inf_{Z=\sum_s s v_s^\dagger}\sum_s\|v_s\| .
```

后二者对偶。以下
$`J_\theta=[\|\cdot\|_{\rm HS},D_c]_\theta`$，
$`I_\theta=[\|\cdot\|_{\rm HS},a_c]_\theta`$
取复插值，$`0<\theta<1`$。

**关键等式。** 对任意有限矩形矩阵 Y，物理行数为二的幂，列数自由，

```math
              J_\theta(X\otimes Y)=J_\theta(X)J_\theta(Y).          \tag{2}
```

取在 $`\theta`$ 点为 X 的近优解析函数 f。用 $`z\mapsto\mathcal T(f(z))`$ 替代。左乘 Clifford 与右乘酉均保持 HS 及 $`D_c`$，平均在两条边界都收缩。它是复线性的，保持解析，且在 $`\theta`$ 处仍为 X。右边界上每个值 Z 都有 $`ZZ^\dagger\in\mathcal C`$，即使 Z 本身不是正算符。将这条曲线与 Y 的近优解析函数作张量积，左边界用 HS 乘法，右边界用 (1)。得 (2) 的不大于方向。反向对普遍矩阵成立。由原子分解，$`a_c`$ 张量次乘，故 $`I_\theta`$ 张量次乘，再取两侧的范数泛函，用有限维复插值对偶即可。

**传到正则化费用。** 为避免误用单块的插值导数，列出所引用的极限步骤。对任一固定单位纯化 Z 定义

```math
       j_Z(\theta)=\lim_{n\to\infty}-\tfrac2n\ln J_\theta(Z^{\otimes n}).
```

[混合插值稿 §§3–4，式 (5)–(6)](../../2026-12-16/mixed-interpolation.md)给

```math
          S(ZZ^\dagger)+d(ZZ^\dagger)
                 =\lim_{\theta\downarrow0}j_Z(\theta)/\theta .      \tag{3}
```

具体地，先固定 $`\theta`$，整块 $`J_\theta`$ 与以
$`\|W\|_{\rm HS}^{1-\theta}a_c(W)^\theta`$ 作分母的对偶上确界相差至多线性于 n 的因子。后者的负二倍对数率是纯化重叠指数 $`E_Z(R)`$ 的 $`\inf_{R\ge0}(E_Z(R)+\theta R)`$。拼接给凸性，谱截断与低次滤波把首个零点定为 $`S+d`$。凹函数 $`j_Z`$ 在零点取零，故上述极限给阈值。这里用到的原稿一般部分先于两位假设，逐块乘法只在下一步使用。

对整个 $`(X\otimes Y)^{\otimes n}`$，以 (2) 剥离 n 个相同 X，余矩阵可以包含所有剩余因子，得到 $`j_{X\otimes Y}=j_X+j_Y`$。取 (3) 后普通熵消去。Y 可取任意有限态的纯化，结论成立。

## 4　检验

* 若 G 只由某个非平凡 Pauli 生成，则固定点可以是两个四维块各自任意矩阵。第一项成立，因两码压缩率的平方平均为全码率平方。故所有与一个非恒等 Pauli 对易的三位态均在 $`\mathcal A`$。
* [等权七词](02-seven-pauli.md)的偶置换群给第二项，端点已否定第一项。这检验了定理两个充分方向不能互相替代。
* 平凡群的固定点是全部矩阵。第一项由等权端点否定，第二项由非交换性否定。取[原稿七词不等权例](../../2026-12-16/conjugate-defect.md)即有具体反例。平凡群检验失败仍与三位所有纯态在 $`\mathcal A`$ 相容。

高维时中间逻辑码不再自动得到小维压缩界。固定点内能否对任意余正算符实现 (1) 仍给充分条件，本文的必要性使用了三位的特殊性质。
