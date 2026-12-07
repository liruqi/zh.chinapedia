---
title: 狄利克雷L函数
---

**狄利克雷 L 级数**（英语：Dirichlet L-series）是形如

$$
L(s,\chi)=\sum_{n\ge1}\frac{\chi(n)}{n^s}
$$

的函数，其中 $\chi$ 是一个[狄利克雷特征](https://en.wikipedia.org/wiki/Dirichlet_character)，$s$ 是实部大于 $1$ 的复变量。它是[狄利克雷级数](https://en.wikipedia.org/wiki/Dirichlet_series)的特例；由[解析延拓](https://en.wikipedia.org/wiki/Analytic_continuation)延拓到整个复平面后成为[亚纯函数](https://en.wikipedia.org/wiki/Meromorphic_function)，此时称为**狄利克雷 L 函数**（Dirichlet L-function）。 [^1]

这类函数由[狄利克雷](https://en.wikipedia.org/wiki/Peter_Gustav_Lejeune_Dirichlet)于 1837 年引入，用来证明[算术级数中的素数定理](https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions)。证明的关键一步是 $L(1,\chi)\ne0$；此外，若 $\chi$ 是主特征，相应的 L 函数在 $s=1$ 有[单极点](https://en.wikipedia.org/wiki/Simple_pole)，否则 L 函数是[整函数](https://en.wikipedia.org/wiki/Entire_function)。

## 欧拉乘积

因为狄利克雷特征完全可乘，L 函数在绝对收敛半平面内有[欧拉乘积](https://en.wikipedia.org/wiki/Euler_product)：

$$
L(s,\chi)=\prod_p\left(1-\chi(p)p^{-s}\right)^{-1},\qquad \operatorname{Re}s>1,
$$

乘积遍历全部[素数](https://en.wikipedia.org/wiki/Prime_number)。

## 原特征

关于 L 函数的结论，在特征**原**（primitive）的假设下表述最简洁；非原特征的情形只是多出有限个因子。设 $\chi$ 是模 $q$ 的特征，$\chi^\star$ 是诱导它的原特征，则

$$
\chi(n)=
\begin{cases}
\chi^\star(n), & \gcd(n,q)=1,\\
0, & \text{否则}.
\end{cases}
$$

由欧拉乘积可得

$$
L(s,\chi)=L(s,\chi^\star)\prod_{p\mid q}\left(1-\frac{\chi^\star(p)}{p^s}\right),
$$

由解析延拓，此式对所有复 $s$ 成立（尽管欧拉乘积只在 $\operatorname{Re}s>1$ 有效）。它说明非原特征的 L 函数等于原特征的 L 函数乘上有限个局部因子。

特例：模 $q$ 的主特征 $\chi_0$ 的 L 函数可由[黎曼ζ函数](./黎曼ζ函数.md)表示：

$$
L(s,\chi_0)=\zeta(s)\prod_{p\mid q}(1-p^{-s}).
$$

## 函数方程

狄利克雷 L 函数满足[函数方程](https://en.wikipedia.org/wiki/Functional_equation)，把 $L(s,\chi)$ 与 $L(1-s,\overline\chi)$ 联系起来，这也是解析延拓的途径。

设 $\chi$ 是模 $q>1$ 的原特征，取 $\delta\in\{0,1\}$ 使 $\chi(-1)=(-1)^\delta$。则

$$
L(s,\chi)=W(\chi)\,2^s\pi^{s-1}q^{1/2-s}\sin\left(\frac{\pi}{2}(s+\delta)\right)\Gamma(1-s)L(1-s,\overline\chi),
$$

其中 $\Gamma$ 为 [gamma 函数](https://en.wikipedia.org/wiki/Gamma_function)，

$$
W(\chi)=\frac{\tau(\chi)}{i^\delta\sqrt q},\qquad
\tau(\chi)=\sum_{a=1}^{q}\chi(a)e^{2\pi ia/q}
$$

是[高斯和](https://en.wikipedia.org/wiki/Gauss_sum)。由 $|\tau(\chi)|=\sqrt q$ 得 $|W(\chi)|=1$。

等价的对称写法是引入

$$
\Lambda(s,\chi)=q^{s/2}\pi^{-(s+\delta)/2}\Gamma\left(\frac{s+\delta}{2}\right)L(s,\chi),
$$

则

$$
\Lambda(s,\chi)=W(\chi)\,\Lambda(1-s,\overline\chi).
$$

这说明 $L(s,\chi)$ 与 $\Lambda(s,\chi)$ 都是 $s$ 的[整函数](https://en.wikipedia.org/wiki/Entire_function)（仍设 $\chi$ 为模 $q>1$ 的原特征）。若 $q=1$，则 $L(s,\chi)=\zeta(s)$ 在 $s=1$ 有极点。 [^2]

## 零点

设 $\chi$ 为模 $q>1$ 的原特征。$\operatorname{Re}s>1$ 时无零点；$\operatorname{Re}s<0$ 时的零点称为**平凡零点**：

* 若 $\chi(-1)=1$，负半轴上的零点只有 $-2,-4,-6,\dots$ 处的单零点（若 $\chi$ 非主，$s=0$ 处还有一个零点）。它们对应 $\Gamma(s/2)$ 的极点。
* 若 $\chi(-1)=-1$，负半轴上的零点只有 $-1,-3,-5,\dots$ 处的单零点，对应 $\Gamma((s+1)/2)$ 的极点。

其余零点落在临界带 $0\le\operatorname{Re}s\le1$ 内，称**非平凡零点**。由函数方程，若 $L(\rho,\chi)=0$ 则 $L(1-\overline\rho,\chi)=0$，故非平凡零点关于临界线 $\operatorname{Re}s=1/2$ 对称；$\chi$ 为实特征时还关于实轴对称，复特征则不然。[广义黎曼猜想](./广义黎曼猜想.md)断言全部非平凡零点都落在 $\operatorname{Re}s=\tfrac12$ 上。

除去可能存在的[西格尔零点](./西格尔零点.md)，各狄利克雷 L 函数都有与黎曼 ζ 函数类似的无零点区域。例如对模 $q$ 的非实特征、非实零点 $\beta+i\gamma$，有

$$
\beta<1-\frac{c}{\log\bigl(q(2+|\gamma|)\bigr)}.
$$

[^3] 2026 年 10 月 6 日，OpenAI 发布了一份由 AI 生成、并附 Lean 形式化验证的预印本，声称所有狄利克雷 L 函数在 $\operatorname{Re}s>7/8$ 内无零点；此后独立研究者又改进了这一界。这一结论包含了西格尔零点不存在，而后者另有单独的九页预印本，已被独立研究者缩短与改写。 [^4]

## 与 Hurwitz ζ 函数的关系

狄利克雷 L 函数可以写成有理点处 [Hurwitz ζ 函数](https://en.wikipedia.org/wiki/Hurwitz_zeta_function)的线性组合。固定 $k\ge1$，对模 $k$ 的特征 $\chi$，

$$
L(s,\chi)=\sum_{n\ge1}\frac{\chi(n)}{n^s}=\frac{1}{k^s}\sum_{r=1}^{k}\chi(r)\,\zeta\left(s,\frac{r}{k}\right).
$$

因此有理参数 $a$ 的 Hurwitz ζ 函数的解析性质与狄利克雷 L 函数密切相关。

## 与素数分布的关系

狄利克雷 1837 年的定理是：若 $\gcd(a,q)=1$，则算术级数 $a,a+q,a+2q,\dots$ 中有无穷多素数。证明分两步：

1. $\chi$ 非主时 $L(1,\chi)\ne0$——这一步排除了"某个同余类里素数只有有限个"的情形；
2. 把 $\sum_{p\equiv a}\frac{1}{p^s}$ 用各特征的 $L(s,\chi)$ 的对数线性组合表示，令 $s\to1^+$ 即知该和发散。

后来德拉瓦莱普桑把这一步加强为[算术级数中的素数定理](https://en.wikipedia.org/wiki/Prime_number_theorem#Prime_number_theorem_for_arithmetic_progressions)：

$$
π(x;q,a)\sim\frac{1}{\varphi(q)}\frac{x}{\log x}.
$$

比"均分"更细的偏差问题（[素数竞赛](https://en.wikipedia.org/wiki/Prime_number_race)）也由 L 函数零点的分布控制，其定量理论在[广义黎曼猜想](./广义黎曼猜想.md)下有精确描述。

## 参见

* [黎曼ζ函数](./黎曼ζ函数.md)
* [广义黎曼猜想](./广义黎曼猜想.md)
* [西格尔零点](./西格尔零点.md)
* [戴德金ζ函数](./戴德金ζ函数.md)
* [狄利克雷特征](https://en.wikipedia.org/wiki/Dirichlet_character)
* [狄利克雷级数](https://en.wikipedia.org/wiki/Dirichlet_series)

## 参考文献

* Dirichlet, P. G. L. (1837). *Beweis eines Satzes über die arithmetische Progression*. *Abhandlungen der Königlichen Preußischen Akademie der Wissenschaften zu Berlin*, 108–110.
* Davenport, H. (2000). *Multiplicative Number Theory* (3rd ed., rev. H. L. Montgomery). Springer. ISBN 978-0-387-95097-6.
* Iwaniec, H.; Kowalski, E. (2004). *Analytic Number Theory*. AMS Colloquium Publications **53**. ISBN 978-0-8218-3633-0.
* Montgomery, H. L.; Vaughan, R. C. (2007). *Multiplicative Number Theory I: Classical Theory*. Cambridge University Press. doi:[10.1017/CBO9780511618314](https://doi.org/10.1017/CBO9780511618314).

[^1]: 原始文献见 Dirichlet (1837)；系统处理见 Davenport, *Multiplicative Number Theory*, 第 4–9 章。
[^2]: $\Lambda$ 的整性来自 $\Gamma$ 因子的极点与可能的平凡零点相消；$q=1$ 时 $L=\zeta$ 的极点不可消。
[^3]: 这是 [Page 定理](https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions)的标准形式：无零点区域的常数 $c$ 与 $q$ 无关，但可能有一个实零点（西格尔零点）例外。
[^4]: 与[西格尔零点](./西格尔零点.md)条目所记的同一批文稿；相关讨论见 Banks、Kerr、Green、Tao 的简化稿。
