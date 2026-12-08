---
title: L函数
---

**L 函数**（英语：L-function）是[复平面](https://en.wikipedia.org/wiki/Complex_plane)上的一类[亚纯函数](https://en.wikipedia.org/wiki/Meromorphic_function)，与 [ζ 函数](./黎曼ζ函数.md)共享一组基本性质，因而是 ζ 的推广。它在[解析数论](https://en.wikipedia.org/wiki/Analytic_number_theory)与相关领域中是最核心的研究对象之一：涉及 L 函数的两大猜想——[黎曼猜想](./黎曼猜想.md)及其[推广](./广义黎曼猜想.md)——都属数学中最著名的问题。 [^1]

"L 函数"与"ζ 函数"两个词常被混用，因为二者的构造同源；但并非所有 ζ 函数都是 L 函数——例如[素数 ζ 函数](https://en.wikipedia.org/wiki/Prime_zeta_function)就不能延拓到整个复平面，因此不算。

通常先在某个半平面上收敛、再经[解析延拓](https://en.wikipedia.org/wiki/Analytic_continuation)成为 L 函数的[狄利克雷级数](https://en.wikipedia.org/wiki/Dirichlet_series)，称为 **L 级数**。

## 定义：Iwaniec–Kowalski 的公理

目前没有公认的、唯一的 L 函数定义。影响最大的是 Iwaniec 与 Kowalski 在《解析数论》（2004）中给出的一组公理：先给一个"算术对象" $f$ 配上若干部件，再要求这些部件满足九条条件。

**部件**：

* **L 级数** $\sum_{n\ge1}\lambda(f,n)n^{-s}$，其中 $\lambda(f,1)=1$；
* **欧拉乘积** $\prod_{p}\prod_{i=1}^{d}\left(1-\alpha_i(f,p)p^{-s}\right)^{-1}$，整数 $d$ 称为 L 函数的**次数**（degree），$\alpha_i(f,p)$ 称为 $p$ 处的**局部根**；
* **gamma 因子** $\gamma(f,s)=\pi^{-ds/2}\prod_{j=1}^{d}\Gamma\left(\frac{s+\kappa_j}{2}\right)$，$\kappa_j$ 称为**无穷远处的局部参数**；
* **导子**（conductor）$q(f)\in\mathbb{N}$，不整除 $q(f)$ 的素数称为**非分歧的**；
* **完全 L 函数** $\Lambda(f,s)=q(f)^{s/2}\gamma(f,s)L(f,s)$；
* **根数**（root number）$\epsilon(f)\in\mathbb{C}$；
* **对偶对象** $\bar f$，满足 $\lambda(\bar f,n)=\overline{\lambda(f,n)}$、$\gamma(\bar f,s)=\gamma(f,s)$、$q(\bar f)=q(f)$。

**条件**（摘要）：

| # | 条件 |
| --- | --- |
| 1 | 对一切 $p$、$i$，$\lvert\alpha_i(f,p)\rvert<p$ |
| 2 | 非分歧素数处 $\alpha_i(f,p)\ne0$ |
| 3 | $\kappa_j$ 为实数或成共轭对出现，且 $\operatorname{Re}\kappa_j>-1$ |
| 4 | L 级数与欧拉乘积在 $\operatorname{Re}s>1$ 绝对收敛 |
| 5 | 二者在 $\operatorname{Re}s>1$ 与 $L(f,s)$ 相等 |
| 6 | $L(f,s)$ 可延拓为 $\mathbb{C}$ 上的亚纯函数，阶为 $1$，极点只能在 $s=0,1$ |
| 7 | $\lvert\epsilon(f)\rvert=1$ |
| 8 | 对偶对象的系数、gamma 因子、导子如上相符 |
| 9 | 函数方程 $\Lambda(f,s)=\epsilon(f)\Lambda(\bar f,1-s)$ |

这组公理是**抽象且不完全**的：它没有说清"算术对象 $f$"到底是什么、以及如何把 L 函数指派给它。但这恰恰是它的用处——它把"一个函数算不算 L 函数"变成一个可逐条检验的清单。

## 定义：Selberg 类

[塞尔伯格](https://en.wikipedia.org/wiki/Atle_Selberg)在 1989 年给出了一个不依赖外部对象的定义：取全体狄利克雷级数的一个子集，要求其中元素满足绝对收敛、解析延拓、函数方程、拉马努金猜想与欧拉乘积。这个子集今天称为 [Selberg 类](https://en.wikipedia.org/wiki/Selberg_class)。

Selberg 类的动机是**大黎曼猜想**（Grand Riemann Hypothesis）：类中所有元素的解析延拓都没有实部大于 $1/2$ 的零点。取类中最简单的元素（$\mathbb{Q}$ 上的 ζ），这条猜想就退化为经典的黎曼猜想。

这也解释了为什么 L 函数至今没有"好"的定义：人们希望定义能保证大黎曼猜想成立，可连最简单的黎曼猜想都没证出来——这本身就说明对 ζ 的理解还不够，遑论推广。

## 主要例子

| L 函数 | 算术对象 | 次数 $d$ | 备注 |
| --- | --- | --- | --- |
| [黎曼ζ函数](./黎曼ζ函数.md) | $\mathbb{Q}$ | $1$ | 原型，$\alpha(p)=1$ |
| [狄利克雷 L 函数](./狄利克雷L函数.md) | 狄利克雷特征 | $1$ | 1837，算术级数素数定理 |
| [戴德金ζ函数](./戴德金ζ函数.md) | 数域 $K$ | $[K:\mathbb{Q}]$ | 戴德金 1871 |
| Hecke L 函数 | Hecke 特征 | $[K:\mathbb{Q}]$ | 赫克 1917，含函数方程 |
| [Artin L 函数](https://en.wikipedia.org/wiki/Artin_L-function) | Galois 表示 | $\deg\rho$ | 阿廷 1923 |
| 椭圆曲线 L 函数 | 椭圆曲线 $E/\mathbb{Q}$ | $2$ | BSD 猜想的对象 |
| 自守 L 函数 | 自守表示 | 变化 | Langlands 纲领的统一框架 |

对 $\mathbb{Q}$ 上的 ζ，局部根全为 $1$、导子为 $1$、$\kappa=0$，函数方程就是熟知的 $\Lambda(s)=\Lambda(1-s)$。对模形式 $f$，欧拉乘积的局部因子是二次的

$$
\left(1-a_p p^{-s}+p^{1-2s}\right)^{-1},
$$

其中 $a_p$ 是 Hecke 特征值，$|a_p|\le2p^{1/2}$ 正是拉马努金猜想（Deligne 1974 证明）。

## 猜想

三条猜想构成 L 函数理论的骨架：

1. **[广义/大黎曼猜想](./广义黎曼猜想.md)**：所有 L 函数的非平凡零点都在 $\operatorname{Re}s=\tfrac12$ 上；
2. **拉马努金–Petersson 猜想**：局部根满足 $\lvert\alpha_i(f,p)\rvert\le1$（对适当归一化）；
3. **[Birch–Swinnerton-Dyer 猜想](https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture)**：椭圆曲线 L 函数在 $s=1$ 的零点阶等于该曲线的 Mordell–Weil 秩。

[朗兰兹纲领](https://en.wikipedia.org/wiki/Langlands_program)的野心是把这些 L 函数全部实现为自守表示的 L 函数，从而"一次证明"它们的解析性质。已经做到的部分（模形式 ↔ 椭圆曲线，由 Wiles 等人证明的模性定理）正是费马大定理证明的关键一步。

## 与显式公式

每个 L 函数都有自己的[显式公式](./显式公式.md)：把 $-\frac{L'}{L}$ 的狄利克雷级数用[佩龙公式](https://en.wikipedia.org/wiki/Perron%27s_formula)反演、移位穿过极点与零点，就得到"零点求和 = 素数幂求和"的恒等式。因此 L 函数的零点位置直接翻译成对应算术对象的计数误差，这也是"L 函数为什么重要"的最直接回答。

## 参见

* [黎曼ζ函数](./黎曼ζ函数.md)
* [狄利克雷 L 函数](./狄利克雷L函数.md)
* [戴德金ζ函数](./戴德金ζ函数.md)
* [广义黎曼猜想](./广义黎曼猜想.md)
* [显式公式](./显式公式.md)
* [塞尔伯格类](https://en.wikipedia.org/wiki/Selberg_class)

## 参考文献

* Iwaniec, H.; Kowalski, E. (2004). *Analytic Number Theory*. AMS Colloquium Publications **53**, Ch. 5. ISBN 978-0-8218-3633-0.
* Selberg, A. (1992). *Old and new problems in elementary number theory*. In *Proceedings of the Amalfi Conference on Analytic Number Theory*.
* Deligne, P. (1974). *La conjecture de Weil I*. *Publications Mathématiques de l'IHÉS* **43**, 273–307. doi:[10.1007/BF02684373](https://doi.org/10.1007/BF02684373).
* Gelbart, S.; Miller, S. D. (2004). *Riemann's zeta function and beyond*. *Bulletin of the AMS* **41**(1), 59–112. doi:[10.1090/S0273-0979-03-00990-6](https://doi.org/10.1090/S0273-0979-03-00990-6).

[^1]: 条目结构参照 Iwaniec–Kowalski 的公理化处理与 Selberg 类的历史；"ζ 函数与 L 函数混用"的现象见 Gelbart–Miller 的综述。
