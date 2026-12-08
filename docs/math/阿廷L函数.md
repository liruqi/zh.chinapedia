---
title: 阿廷L函数
---

**阿廷 L 函数**（英语：Artin L-function）是[数域](https://en.wikipedia.org/wiki/Number_field)的有限扩张上定义的一类[狄利克雷级数](https://en.wikipedia.org/wiki/Dirichlet_series)，编码了[Galois 群](https://en.wikipedia.org/wiki/Galois_group)的[线性表示](https://en.wikipedia.org/wiki/Group_representation)、[素理想](https://en.wikipedia.org/wiki/Prime_ideal)的分歧情况以及理想的范数分布。它由[阿廷](https://en.wikipedia.org/wiki/Emil_Artin)于 1923 年结合[类域论](https://en.wikipedia.org/wiki/Class_field_theory)研究引入，是[戴德金ζ函数](./戴德金ζ函数.md)与[狄利克雷 L 函数](./狄利克雷L函数.md)的推广。 [^1]

阿廷 L 函数的若干预期性质极难证明——这正是"非阿贝尔类域论"与[朗兰兹纲领](./朗兰兹纲领.md)的出发点。

## 定义

设 $L/K$ 是数域的有限扩张，$V$ 是有限维复向量空间，$\rho$ 是 $\operatorname{Gal}(L/K)$ 在 $V$ 上的表示。对 $\mathcal{O}_K$ 中的非零素理想 $\mathfrak{p}$，记 $I_{\mathfrak{p}}$ 为惯性群，$V^{I_{\mathfrak{p}}}$ 为被 $\rho(I_{\mathfrak{p}})$ 逐点固定的子空间，$\mathbf{Frob}_{\mathfrak{p}}$ 为 Frobenius 元。则

$$
L(s,\rho,L/K)=\prod_{\mathfrak{p}\subseteq\mathcal{O}_K}\frac{1}
{\det\left[\operatorname{Id}-N(\mathfrak{p})^{-s}\rho(\mathbf{Frob}_{\mathfrak{p}})\big|_{V^{I_{\mathfrak{p}}}}\right]}.
$$

乘积遍历全部素理想，每个因子的行列式取在限制映射 $V^{I_{\mathfrak{p}}}\to V^{I_{\mathfrak{p}}}$ 上。阿廷证明该乘积在 $\operatorname{Re}s>1$ 收敛；其余部分由[解析延拓](./解析延拓.md)定义。

几点说明：

* 除有限多个素理想外，扩张是非分歧的，此时 $I_{\mathfrak{p}}$ 平凡、$V^{I_{\mathfrak{p}}}=V$；用"取不变量"正是为了处理分歧素理想。
* Frobenius 元不唯一：非分歧时各选择互为共轭，故因子值相同；分歧时 Frobenius 元可差一个 $I_{\mathfrak{p}}$ 中的元素，但限制到 $V^{I_{\mathfrak{p}}}$ 后唯一。
* 也可以改用"余不变量"（被 $I_{\mathfrak{p}}$ 固定的最大商空间）定义，得到的函数相同。

## 基本性质

**加性**：对表示的直和，

$$
L(s,\rho_1\oplus\rho_2,L/K)=L(s,\rho_1,L/K)\cdot L(s,\rho_2,L/K).
$$

**诱导性**：设 $K\subseteq L\subseteq M$，$H=\operatorname{Gal}(M/L)\le G=\operatorname{Gal}(M/K)$，$\rho$ 为 $H$ 的表示，则

$$
L(s,\rho,M/L)=L(s,\operatorname{Ind}_H^G\rho,M/K).
$$

这条性质是 阿廷 L 函数能"从下往上"搬运结论的关键：数域扩张塔中的 L 函数可以通过诱导表示相互转换。

**特例**：取 $\rho$ 为平凡表示，则 $L(s,\mathbf{1},L/K)=\zeta_K(s)$；取 $K=\mathbb{Q}$、$L$ 为分圆域、$\rho$ 为一维特征，则得到[狄利克雷 L 函数](./狄利克雷L函数.md)。对 Galois 扩张 $L/K$，$\zeta_L$ 按 $\operatorname{Gal}(L/K)$ 的不可约表示分解：

$$
\zeta_L(s)=\prod_{\rho\ \text{不可约}}L(s,\rho,L/K)^{\deg\rho}.
$$

## 阿廷猜想

**阿廷猜想**（又称 阿廷全纯猜想）：对非平凡不可约表示 $\rho$，$L(s,\rho,L/K)$ 是[整函数](./整函数.md)。

"非平凡"是必要的：平凡表示给出戴德金 ζ 函数，它在 $s=1$ 有单极点。"不可约"则排除了从平凡表示诱导而来的情形，使陈述更简洁；它是"非平凡原始 Hecke 特征的 Hecke L 函数是整函数"这一定理的天然推广。

困难的根源在于：亚纯延拓是用 [Brauer 诱导定理](https://en.wikipedia.org/wiki/Brauer%27s_theorem_on_induced_characters)把 阿廷 L 函数写成 Hecke L 函数的整数次幂之积得到的，负幂次带来的极点必须由正幂次函数的零点抵消。要直接证明，需要对 Hecke L 函数零点的位置与重数有极精细的了解——这对 L 函数一般极难。

把 Brauer 定理改进为"只用正整数系数"一般做不到：所有特征都可由一维特征以正整系数诱导的群称为[单项群](https://en.wikipedia.org/wiki/Monomial_group)，Taketa（1930）证明单项群必可解，但反之不然（$SL(2,3)$ 可解，却有一个不能如此表示的二维复特征）。

已知情形：

* 一维表示：由 Hecke L 函数的整性直接得到；更一般地，阿廷证明了对一切由一维表示诱导的表示成立。
* 二维表示按像群分类为循环、二面体、四面体、八面体、二十面体五种。循环与二面体情形由赫克的工作得到；**四面体**情形由朗兰兹用 [GL(2) 基变换](https://en.wikipedia.org/wiki/Base_change_lifting)证明（1980）；**八面体**情形由 Tunnell（1981）推广朗兰兹的工作得到；奇不可约二维情形由 [Serre 模性猜想](https://en.wikipedia.org/wiki/Serre%27s_modularity_conjecture)的证明（Khare–Wintenberger，2008）得到。**二十面体**情形仍未解决。

阿廷猜想与 Galois 扩张下戴德金 ζ 函数的分解合起来，蕴含[戴德金猜想](./戴德金ζ函数.md)：对任意有限扩张 $L/K$，$\zeta_L/\zeta_K$ 是整函数。

## 朗兰兹互反律

朗兰兹提出：对有限扩张 $L/K$ 与 $\operatorname{Gal}(L/K)$ 的不可约表示 $\rho$，应存在 $GL_n(\mathbb{A}_K)$ 的自守尖表示 $\pi$（$\mathbb{A}_K$ 为[阿代尔环](https://en.wikipedia.org/wiki/Adele_ring)），使

$$
L(s,\rho,L/K)=L(s,\pi).
$$

这是[阿廷互反律](https://en.wikipedia.org/wiki/Artin_reciprocity)向非阿贝尔扩张的推广，也是"非阿贝尔类域论"与[希尔伯特第九问题](https://en.wikipedia.org/wiki/Hilbert%27s_ninth_problem)的最佳方案。它只在极特殊情形被证明，大体仍是猜想。朗兰兹指出：这条互反律加上"尖自守表示的 L 函数是整函数"，就蕴含 阿廷猜想——这正是[朗兰兹纲领](./朗兰兹纲领.md)的主要动机之一。

## 黎曼猜想与 Stark 猜想

由函数方程，阿廷 L 函数的非平凡零点关于临界线 $\operatorname{Re}s=\tfrac12$ 对称。"阿廷 L 函数的黎曼猜想"断言它们都落在临界线上；它是[黎曼猜想](./黎曼猜想.md)对狄利克雷 L 函数、Hecke L 函数、戴德金 ζ 函数各版本的统一推广。

在 阿廷猜想成立的前提下，它与 Hecke L 函数、戴德金 ζ 函数的黎曼猜想等价；在朗兰兹互反律成立的前提下，它可由[大黎曼猜想](./大黎曼猜想.md)推出。

[Stark 猜想](https://en.wikipedia.org/wiki/Stark_conjectures)则把[类数公式](https://en.wikipedia.org/wiki/Class_number_formula)与函数方程结合起来，用 阿廷 L 函数在 $s=0$ 处零点的阶与首项系数刻画数域的单位、类数等不变量，是类数公式向一般 Galois 扩张的推广。

## 参见

* [L函数](./L函数.md)
* [自守L函数](./自守L函数.md)
* [戴德金ζ函数](./戴德金ζ函数.md)
* [狄利克雷L函数](./狄利克雷L函数.md)
* [朗兰兹纲领](./朗兰兹纲领.md)
* [大黎曼猜想](./大黎曼猜想.md)

## 参考文献

* Artin, E. (1923). *Über eine neue Art von L-Reihen*. *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* **3**, 89–108. doi:[10.1007/BF02954618](https://doi.org/10.1007/BF02954618).
* Langlands, R. P. (1970). *Problems in the theory of automorphic forms*. In *Lectures in Modern Analysis and Applications III*, Lecture Notes in Mathematics **170**, 18–61. Springer. doi:[10.1007/BFb0079065](https://doi.org/10.1007/BFb0079065).
* Langlands, R. P. (1980). *Base Change for GL(2)*. Annals of Mathematics Studies **96**. Princeton University Press.
* Tunnell, J. (1981). *Artin's conjecture for representations of octahedral type*. *Bulletin of the AMS* **5**(2), 173–175. doi:[10.1090/S0273-0979-1981-14936-3](https://doi.org/10.1090/S0273-0979-1981-14936-3).
* Martinet, J. (1977). *Character theory and Artin L-functions*. In *Algebraic Number Fields*, Academic Press, 1–87.

[^1]: 定义与性质整理自 Martinet (1977) 与 Artin (1923)；猜想部分见 Langlands (1970)。
