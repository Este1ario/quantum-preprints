# 等谱七词旋转族的精确分界

[证明附录目录](README.md) · 2026-12-16 · AI 辅助研究预印本，未经同行评议或完整形式化验证。

取[等权七词稿](02-seven-pauli.md)中的 $`\Gamma_1,\ldots,\Gamma_7`$，令

```math
 Z_0=\frac1{\sqrt7}\sum_{j=1}^7\Gamma_j,\qquad
 U_\phi=e^{i\phi\Gamma_1/2},\qquad
 Z_\phi=U_\phi Z_0 U_\phi^\dagger,\qquad
 \rho_{t,\phi}=(I+tZ_\phi)/8,\qquad 0<t\le1.
```

固定 t 后谱不随 $`\phi`$ 变化，各点都保留后六词的偶置换 Clifford 对称。定义

```math
  u=\frac{t}{1+\sqrt{1-t^2}},\qquad
  w(\phi)=\frac{|\cos\phi|+|\sin\phi|}{\sqrt7}.
```


**逐态分类。** 在以下闭的全码取等区内，包含等号，

```math
             w(\phi)\le\frac{u}{1+\sqrt{1+u^2}},                   \tag{1}
```

有

```math
       \boxed{\quad\rho_{t,\phi}\in\mathcal A
                   \quad\Longleftrightarrow\quad
                        \phi\in(\pi/2)\mathbb Z.\quad}             \tag{2}
```

该区域上共轭联合费用总为

```math
       d(\rho_{t,\phi}\otimes\bar\rho_{t,\phi})
         =\ln8-S(\rho_{t,\phi})
         =\tfrac{1+t}{2}\ln(1+t)+\tfrac{1-t}{2}\ln(1-t).
```

单独费用等于此值一半也恰在 (2) 所列角度实现。在其余角度严格较大。区域外没有宣称 (2)，例如 t 足够小时各角度都是自由态。对每个非轴临界点，下文的严格失败还延伸到它的某个邻域，故 (1) 不是整个参数平面的相边界。

## 1　确定检验区域

写 $`\Delta_j=i\Gamma_1\Gamma_j,\ 2\le j\le7`$。由反对易关系有

```math
 Z_\phi=\frac1{\sqrt7}
  \left(\Gamma_1+\sum_{j=2}^7(\cos\phi\,\Gamma_j+
                                      \sin\phi\,\Delta_j)\right).
```

$`\Gamma_1`$ 与其余十二个字都反对易。其余 $`\Gamma`$ 在组内两两反对易，$`\Delta`$ 组亦然，跨组 $`\Gamma_j,\Delta_k`$ 恰在 $`j\ne k`$ 时对易。故任一纯稳定子至多在两组中各选一项，或只取 $`\Gamma_1`$。两条可对易且标签独立的字可任意指定本征值，再把检查补满。因此 $`h(I+u Z_\phi)=1+u w(\phi)`$。归一 HS 范数为 $`\sqrt{1+u^2}`$。因 $`\sqrt{\rho_{t,\phi}}`$ 正比于 $`I+uZ_\phi`$，(1) 恰为[三位无镜像判据](09-boundary.md)的区域。此处使用平方根参数 u，直接用 t 会误判混态。

## 2　逐点排除与实现

轴上 $`U_\phi`$ 是 Clifford，等权族已对任意余系统强加，故充分性成立，甚至无须 (1)。

在 (1) 内且非轴时，$`|\cos\phi|,|\sin\phi|`$ 都介于零和一之间，且不相等。相等会使 $`w=\sqrt{2/7}>\sqrt2-1`$，超过 (1) 右侧上限。于是三种绝对系数全都不同。若有镜像，Pauli 基唯一性迫使

```math
 C\bar\Gamma_1 C^\dagger=\Gamma_1,\qquad
 C\bar\Gamma_j C^\dagger=\Gamma_{\pi(j)}
```

且同样必须把 $`\bar\Delta_j`$ 送到正号 $`\Delta`$ 字。可是
$`C\bar\Delta_j C^\dagger=-i\Gamma_1\Gamma_{\pi(j)}=-\Delta_{\pi(j)}`$，矛盾。这个符号来自共轭作用于 i，与系数为正或负无关。

若 (1) 严格，第四篇已给严格缺口。若 (1) 取等且 $`t<1`$，第九篇的满秩结论仍给严格缺口。剩余情形 $`t=1`$ 且 $`w(\phi)=\sqrt2-1`$。设 $`H=I+Z_\phi`$，以 $`K=I+Z_{\phi'}`$ 为正对偶测试，令 $`\phi'`$ 沿最近的轴方向移动一小步。直接计算

```math
 \frac{\operatorname{Tr}(HK)}8
    =1+\frac{1+6\cos(\phi'-\phi)}7,\qquad
       h(K)=1+w(\phi').
```

在原点 $`\phi'=\phi`$ 时，左侧为 $`2=\sqrt2\,h(K)`$。移动后左侧只降二阶，$`h(K)`$ 降一阶，因为 $`|\sin\phi|\ne|\cos\phi|`$ 且不在轴上。故
$`g(H)\ge \operatorname{Tr}(HK)/h(K)>8\sqrt2`$。
除以 $`\|H\|_{\rm HS}=\sqrt{16}`$ 即得 $`g(\sqrt\rho)>\sqrt8`$，第九篇适用。这完成奇异边界，不需要从满秩取极限来猜严格性。

第九篇的严格反例证明给定一个正定测试 $`H_\delta`$，满足
$`\operatorname{Tr}\rho\ln H_\delta-\ln h_\infty(H_\delta)>c(\rho)`$。
固定它后左右两边都连续，故在邻域内仍有 $`d(\rho)>c(\rho)`$，由一般共轭上界即失败。这里无须假设 d 自身的连续性。

## 3　非空性和锐性检验

例如取 $`u=24/25,\ t=1200/1201,\ \phi=\arctan(1/20)`$，则 $`w=21/\sqrt{2807}`$，右侧为 $`24/(25+\sqrt{1201})`$。用 $`\sqrt{2807}>52.9,\ \sqrt{1201}<35`$ 即见严格成立。故这一满秩态与其共轭有正则化缺口，而同谱原点 $`\rho_{t,0}`$ 对所有余态强加。两个态有同一个后六词偶置换群。给出一个保持群并不足以判断群内的某个点。

在 $`t=1`$ 的首个象限内，非轴临界点满足 $`\sin(2\phi)=7(\sqrt2-1)^2-1`$，右边严格介于零与一。故上述奇异临界例确实存在。若离轴任意近但不为零，只要原轴点满足严格的 (1)，仍得严格失败。在该轴点附近，d 是固定副本数、固定正定自由参考所得连续代价的下确界，故上半连续。用轴点值及相同的下界 c 夹逼可知缺口趋零。
