# 三比特 Clifford 平均所留交换代数的强加性分类

[证明附录目录](README.md) · 2026-12-16 · AI 辅助研究预印本，未经同行评议或完整形式化验证。

固定 m 位 Clifford 子群，其平均为

```math
 \mathcal T(X)=\sum_{i=1}^s\frac{\operatorname{Tr}(P_iX)}{r_i}P_i,
 \qquad P_iP_j=\delta_{ij}P_i,\quad\sum_iP_i=I,\quad
 r_i=\operatorname{Tr}P_i>0.
```

这要求固定点代数交换。只要求某组投影在平均下不动还不够。下文也适用于此形式的任何保自由平均。写

```math
 \rho_x=\sum_i x_iP_i/r_i,\quad u_i=r_i/2^m,\quad
 I(x)=d(\rho_x),\quad J(x)=D_{\rm KL}(x\Vert u)-I(x).
```

x 为概率向量。对数取自然底。[第一篇](01-compression.md)定义 h、g、b、d 与 $`\mathcal A`$。本篇从两种尺度给出判据。第一条仅涉及有限维几何，第二条只用首因子的标量类型概率。

## 1　结论

**定理 1（整族判据）。** 设 $`m=3`$。整族 $`\{\rho_x\}`$ 都在 $`\mathcal A`$ 当且仅当以下两项至少一项成立。

1. 对每一组 $`a_i\ge0`$，

```math
        h\Big(\sum_i a_iP_i\Big)\ge \sqrt{\sum_i u_i a_i^2}.         \tag{1}
```

2. 存在同一个 Clifford C，使每个 $`C\bar P_i C^\dagger=P_i`$。

若两项都不成立，取严格反向 (1) 的开集，除去有限个真线性子空间。在余下的正系数上令 $`x_i=u_i a_i^2/\sum_j u_j a_j^2`$，则每个 $`\rho_x`$ 都与其共轭出现严格正则化缺口。该整族判据的否定不等于该族每个点都失效。检验第一项可对多面体 $`a_i\ge0,\ \sum_i a_i\langle s|P_i|s\rangle\le1`$ 的顶点求 $`\sum_i u_i a_i^2`$ 最大值，s 遍历三位稳定子。多面体由全混参考给出的 $`\sum_i u_i a_i\le1`$ 所界。第二项是有限 Clifford 枚举。

**定理 2（单点判据）。** 仍设 $`m=3`$。令 F 为 x 所在最小单纯形面，只保留 $`x_i>0`$ 的坐标。若 I 在 x 处沿 F 可微，令 L 是该面上经过 $`(x,I(x))`$ 的切仿射函数，零维时取常数。则

```math
        \boxed{\quad \rho_x\in\mathcal A
                \quad\Longleftrightarrow\quad
                  L(y)\le J(y)\quad\text{对所有 }y\in F.\quad}      \tag{2}
```

右侧只需要同一首因子的重复测量几何，§2 将自行给出 I 和 J 的表达式。若 (2) 违反，取违反点 y，某个有限批次的 $`\rho_x`$ 与少量 $`\bar\rho_y`$ 的费用严格小于拆算。再由次可加性，单个 $`\rho_x`$ 与某个有限余态也失败。一般不能指定这个余态恰为一个 $`\bar\rho_y`$。

不可微处，有**一个共同**支撑仿射函数 L 满足 (2) 右侧仍然充分。必要条件是对每个 y 各自有一个这样的支撑函数在 y 点满足该不等式。未互换这两个量词。I 为有限凸函数，故每个面相对内部除零测集外可直接使用定理 2。

## 2　首因子内的类型计算

这一节不限制位数。对总数 n 的计数向量 k，记 $`T_k`$ 为 n 次扇区测量得到该计数的投影，$`q_n(k)=h(T_k)`$。在一切自由参考中，这是该计数的最大概率。全混态保证其正性。我们证明一致公式

```math
       -\frac1n\ln q_n(k)= I(k/n)+o(1).                             \tag{3}
```


首先，拼接给 $`q_{n+n'}(k+k')\ge q_n(k)q_{n'}(k')`$。对每个有理频率 z，沿其最简分母的倍数取极限，得到函数 $`I_0(z)`$。用两个频率共同分母拼接，得有理凸性。若删去 t 个读数，保留计数 $`k'\le k,\ |k'|=n-t`$，则

```math
  u_{\min}^t q_{n-t}(k')\le q_n(k)\le\binom nt q_{n-t}(k').
```

下界补全混态，上界对保留位置作并界，取边缘仍自由。对同总数的两计数，取逐项较小者作 $`k'`$，便有统一连续模
$`h_{\rm bin}(t/n)+(t/n)\ln(1/u_{\min})`$，其中 $`t=\frac12\|k-l\|_1`$，$`h_{\rm bin}`$ 为二元熵。故 $`I_0`$ 连续延拓到闭单纯形，且凸。任意 $`k_n/n\to z`$ 时，先取靠近 z 的固定有理频率，再用其分母的最大可用倍数并补有界个读数，上述两界和连续模给收敛到 $`I_0(z)`$。紧性使误差一致。

在每个 k 选一份最优参考，逐块施加 $`\mathcal T`$，再均匀置换。把各 k 的参考等权混合，所得 $`\omega_n`$ 在每个 $`T_k`$ 内均为全混，其计数概率介于 $`q_n(k)/\binom{n+s-1}{s-1}`$ 与 $`q_n(k)`$ 之间。目标 $`\rho_x^{\otimes n}`$ 条件态相同且计数集中在 x。相对熵上界用此参考，下界对任意参考测量计数，用其各项概率至多 $`q_n(k)`$。计数熵至多 $`O(\ln n)`$，两边均收敛到 $`I_0(x)`$，故 $`I=I_0`$。

对 $`A=\sum_i a_iP_i`$，令 F 为允许 $`a_i>0`$ 的支撑面，其余系数为零。写 $`L_a(y)=\sum_i y_i\ln a_i`$ 于 F。则

```math
 \begin{aligned}
 \ln h_\infty(A)&=\max_{y\in F}\{L_a(y)-I(y)\},\\
 \ln\big(g_\infty(A)/2^m\big)&=\max_{y\in F}\{L_a(y)-J(y)\}.
 \end{aligned}                                                      \tag{4}
```

第一式把各类型中最大的一项与所有项之和夹逼。第二式考察 $`(A/2^m)^{\otimes n}`$ 在 k 上的质量，它是
$`\binom n{k_1,\ldots,k_s}\prod_i (u_i a_i)^{k_i}`$，对数除 n 为 $`L_a(y)-D_{\rm KL}(y\Vert u)+O(\ln n/n)`$。任何自由支配都须逐项支配此质量，反向取 $`\omega_n`$ 至多多付类型数倍。结合 (3) 得式。零系数直接去掉不可能的类型，绝不把 u 在面内重归一化。

## 3　共同支撑函数为何足够

若 $`m=3`$，[单块公式 (2)](01-compression.md)给

```math
                  b(A)=\max\{h_\infty(A),g_\infty(A)/8\}.          \tag{5}
```

这里可把原来的 h 换为 $`h_\infty`$，因 $`h\le h_\infty\le b`$。若 L 是 I 在 x 所在最小面内的支撑仿射函数且 $`L\le J`$，写 $`L(y)=\sum_i y_i\ln a_i`$，面外取 $`a_i=0`$。式 (4) 给 $`b(A)=1`$。对 $`\rho_x`$，$`\operatorname{Tr}\rho_x\ln A=L(x)=I(x)`$，在支撑上读对数即可。[第一篇式 (3)](01-compression.md)中的典型检验在此支撑内做，在外部直接拒绝，便得任意余态的强加性。

若 (1) 成立，则 $`h_\infty(A)\ge\sqrt{\sum_i u_i a_i^2}`$。若同一 C 实现全部镜像，则两份 Bell 同样给此下界。由 (4) 第一式、闭凸对偶及
$`\sup_{\lambda}\{\langle y,\lambda\rangle-\tfrac12\ln\sum_i u_i e^{2\lambda_i}\}=\tfrac12D_{\rm KL}(y\Vert u)`$，得

```math
                      I(y)\le \tfrac12 D_{\rm KL}(y\Vert u)
                           \quad\text{即}\quad I(y)\le J(y).
```

所以每点在自己最小面内的任何支撑函数都可用。反之若 (1) 失败，存在严格开集且可取所有系数正。在三位，真子码的归一 HS 压缩率至多 h，故全码严格取等。若不存在统一 C，每个 C 满足 $`C\bar A C^\dagger=A`$ 的系数只构成真线性子空间。由[共轭判据定理 1](04-conjugation.md)对 $`\rho=A^2/\operatorname{Tr} A^2`$ 的结论得到严格缺口。定理 1 得证。

## 4　只拿少量同族共轭作必要性检验

设 $`\rho_x\in\mathcal A`$，固定 $`y\in F`$。取小正有理 p，使 $`z=(x-py)/(1-p)`$ 仍在 F。对 p 分母的倍数 n，考虑 n 份首态和 pn 份 $`\bar\rho_y`$。用
$`\rho_x=(1-p)\rho_z+p\rho_y`$ 逐份展开首态。按出现的 $`\rho_y`$ 个数与 pn 匹配，能配的都与共轭配对。费用可用单份 R 的凸性和次可加性在各分支分别上界。未匹配的数目期望 $`O(\sqrt n)`$，每份费用有固定上界。对线性大小的三种批次用各自正则化极限，对有界批次留常数误差。具体地，对任一固定态 $`\eta`$ 和 $`\epsilon>0`$，有 $`R(\eta^{\otimes k})\le k(d(\eta)+\epsilon)+C_{\eta,\epsilon}`$ 对所有 k 成立。故按 n 取极限后由强加性和[一般配对上界](04-conjugation.md)有

```math
     I(x)+pI(y)\le (1-p)I(z)+p\,d(\rho_y\otimes\bar\rho_y)
               \le (1-p)I(z)+pD_{\rm KL}(y\Vert u).
```

若 I 沿面可微，令 $`p\downarrow0`$ 给
$`I(x)+\nabla I(x)\cdot(y-x)\le J(y)`$，恰为 (2)。不可微时右方向导数是支撑斜率在方向 $`x-y`$ 的最大值，故得到 §1 所说的逐点必要条件。这一步适用于任意位数，三位限制只出现在充分性的 (5)。

## 5　例子与限制

等权七词的偶置换平均满足开头的交换条件，奇置换校正共轭后同时固定两扇区，定理 1 涵盖[第二篇](02-seven-pauli.md)的全余态结论。该例 (1) 失败，说明整族判据的两种机制确有区别。一般不等权七词未必有这样的平均，即便某个反幺正保持它也不自动满足本文前提。

如果固定点代数不交换，计数后的条件态可能保留量子自由度，则 §2 的共同参考支配论证失效。四位及以上的中间逻辑码亦未被 (5) 控制。不能删去其中任一限制。
