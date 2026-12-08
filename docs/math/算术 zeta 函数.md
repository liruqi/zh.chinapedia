---
title: 算术 zeta 函数
---

在[数学](./数学.md)中，**算术 zeta 函数**（英语：arithmetic zeta function）是与[整数](https://en.wikipedia.org/wiki/Integer)上有限型[概形](https://en.wikipedia.org/wiki/Scheme_%28mathematics%29)相联系的 [zeta 函数](https://en.wikipedia.org/wiki/Zeta_function)。算术 zeta 函数把[黎曼 ζ 函数](./黎曼ζ函数.md)与[戴德金 ζ 函数](./戴德金ζ函数.md)推广到更高维情形，是[数论](./数论.md)中最基本的对象之一。

## 定义

算术 zeta 函数 $\zeta_X(s)$ 由类似于[黎曼 ζ 函数](./黎曼ζ函数.md)的[欧拉乘积](https://en.wikipedia.org/wiki/Euler_product)定义：

$$\zeta_X(s)=\prod_x\frac{1}{1-N(x)^{-s}},$$

其中乘积跑遍概形 $X$ 的全部[闭点](https://en.wikipedia.org/wiki/Closed_point) $x$——等价地，跑遍[剩余域](https://en.wikipedia.org/wiki/Residue_field)为有限域的全部点；该域的基数记作 $N(x)$。

## 例子与性质

### 有限域上的簇

若 $X$ 是含 $q$ 个元素的[有限域](https://en.wikipedia.org/wiki/Finite_field)的谱，则

$$\zeta_X(s)=\frac{1}{1-q^{-s}}.$$

对有限域上的簇 $X$，由[格罗滕迪克迹公式](https://en.wikipedia.org/wiki/Grothendieck_trace_formula)可知

$$\zeta_X(s)=Z(X,q^{-s}),$$

其中 $Z(X,t)$ 是有理函数（即多项式之商）。

给定有限域上的两个簇 $X$ 与 $Y$，$X\times Y$ 的 zeta 函数由

$$Z(X,t)\star Z(Y,t)=Z(X\times Y,t)$$

给出，其中 $\star$ 表示整数[维特向量](https://en.wikipedia.org/wiki/Witt_vector)环 $W(\mathbf{Z})$ 中的乘法。

### 整数环

若 $X$ 是整数环的[谱](https://en.wikipedia.org/wiki/Spectrum_of_a_ring)，则 $\zeta_X(s)$ 就是黎曼 ζ 函数。更一般地，若 $X$ 是[代数数域](./代数数域.md)整数环的谱，则 $\zeta_X(s)$ 是[戴德金 ζ 函数](./戴德金ζ函数.md)。

### 不交并的 zeta 函数

概形 $X$ 上[仿射空间](https://en.wikipedia.org/wiki/Affine_space)与[射影空间](https://en.wikipedia.org/wiki/Projective_space)的 zeta 函数由

$$\zeta_{\mathbf{A}^n(X)}(s)=\zeta_X(s-n),\qquad \zeta_{\mathbf{P}^n(X)}(s)=\prod_{i=0}^n\zeta_X(s-i)$$

给出。后一式可由前一式推出，只需用到一个事实：对任何 $X$，若它分别是闭子概形 $V$ 与开子概形 $U$ 的不交并，则

$$\zeta_X(s)=\zeta_U(s)\zeta_V(s).$$

更一般地，对无限不交并也有类似公式。特别地，这表明 $X$ 的 zeta 函数是 $X$ 模各素数 $p$ 的约化之 zeta 函数之积：

$$\zeta_X(s)=\prod_p\zeta_{X_p}(s).$$

这种跑遍各素数的表达式有时就称为[欧拉乘积](https://en.wikipedia.org/wiki/Euler_product)，每个因子称为**欧拉因子**。在许多有趣的情形中，一般纤维 $X_{\mathbf{Q}}$ 是[光滑](https://en.wikipedia.org/wiki/Smooth_variety)的；此时只有有限多个 $X_p$ 奇异（[坏约化](https://en.wikipedia.org/wiki/Bad_reduction)）。对几乎所有素数（即当 $X$ 具有好约化时），已知该欧拉因子与 $X_{\mathbf{Q}}$ 的[哈塞–韦伊 zeta 函数](https://en.wikipedia.org/wiki/Hasse%E2%80%93Weil_zeta_function)相应因子一致，故这两个函数密切相关。

## 主要猜想

关于（整数上有限型的）正则、不可约、等维概形 $X$ 的 zeta 函数之行为，有许多猜想。其中许多（但并非全部）是 Euler–Riemann–Dedekind zeta 函数一维情形的已知定理的推广。

该概形不必在 $\mathbf{Z}$ 上[平坦](https://en.wikipedia.org/wiki/Flat_morphism)；此种情形下它是某个 $\mathbf{F}_p$ 上的有限型概形，下文称**特征 $p$ 情形**。在后一情形，这些猜想中的许多（最显著的例外是[伯奇–斯温纳顿-戴尔猜想](https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture)，即关于特殊值的研究）都已知成立。对在 $\mathbf{Z}$ 上平坦且维数 $\ge2$ 的概形，所知甚少。

### 亚纯延拓与函数方程

哈塞与韦伊猜想：$\zeta_X(s)$ 可[亚纯延拓](https://en.wikipedia.org/wiki/Meromorphic_continuation)到[复平面](./复平面.md)，并满足关于 $s\to n-s$ 的函数方程，其中 $n$ 是 $X$ 的绝对维数。

这一猜想对 $n=1$、对 $\mathbf{Z}$ 上平坦概形 $n>1$ 的某些极特殊情形、以及正特征情形的所有 $n$ 都已证明。由[韦伊猜想](https://en.wikipedia.org/wiki/Weil_conjectures)（更确切地说，其黎曼猜想部分）可得：zeta 函数可亚纯延拓到 $\operatorname{Re}(s)>n-\tfrac12$ 的范围。

### 广义黎曼猜想

按[广义黎曼猜想](./广义黎曼猜想.md)，$\zeta_X(s)$ 在临界带 $0\le\operatorname{Re}(s)\le n$ 内的零点被猜想位于竖直线 $\operatorname{Re}(s)=1/2,3/2,\dots$ 上，而 $\zeta_X(s)$ 在该临界带内的极点位于竖直线 $\operatorname{Re}(s)=0,1,2,\dots$ 上。

对正特征情形的所有 $n$，这已由[阿廷](https://en.wikipedia.org/wiki/Emil_Artin)、[哈塞](https://en.wikipedia.org/wiki/Helmut_Hasse)、[韦伊](https://en.wikipedia.org/wiki/Andr%C3%A9_Weil)、[格罗滕迪克](https://en.wikipedia.org/wiki/Alexander_Grothendieck)与[德利涅](https://en.wikipedia.org/wiki/Pierre_Deligne)证明；对任何在 $\mathbf{Z}$ 上平坦的概形则尚未证明。[黎曼猜想](./黎曼猜想.md)是本猜想的特例。

### 极点阶数

在解析延拓成立的前提下，$\zeta_X(s)$ 在临界带内整数点处的零点或极点阶数以及留数，被猜想可由 $X$ 的重要算术不变量表达。塞尔（Serre）基于上述初等性质与[诺特规范化](https://en.wikipedia.org/wiki/Noether_normalization)的一个论证表明：$\zeta_X(s)$ 在 $s=n$ 处有极点，其阶数等于 $X$ 中维数最大的[不可约分支](https://en.wikipedia.org/wiki/Irreducible_component)的个数。其次，塔特猜想

$$\operatorname{ord}_{s=n-1}\zeta_X(s)=\operatorname{rk}\mathcal{O}_X^\times(X)-\operatorname{rk}\operatorname{Pic}(X),$$

即极点阶数可由可逆[正则函数](https://en.wikipedia.org/wiki/Regular_function)群的秩与[皮卡群](https://en.wikipedia.org/wiki/Picard_group)的秩表达。伯奇–斯温纳顿-戴尔猜想是本猜想的特例；事实上，塔特的这一猜想等价于伯奇–斯温纳顿-戴尔猜想的一个推广。

更一般地，苏莱（Soulé）猜想

$$\operatorname{ord}_{s=n-m}\zeta_X(s)=-\sum_i(-1)^i\operatorname{rk}K_i(X)^{(m)},$$

右端表示 $X$ 的[代数 $K$ 理论](https://en.wikipedia.org/wiki/Algebraic_K-theory)的亚当斯特征空间。在[巴斯猜想](https://en.wikipedia.org/wiki/Bass_conjecture)下这些秩有限。

这些猜想在 $n=1$（即数环与有限域上[曲线](https://en.wikipedia.org/wiki/Algebraic_curve)的情形）已知成立。至于 $n>1$，伯奇–斯温纳顿-戴尔猜想的若干特例已被证明，但即使在正特征情形，该猜想仍未解决。

## 方法与理论

Kronecker 维数为 $n$ 的正则、连通、等维算术概形，其算术 zeta 函数可分解为适当定义的若干 $L$ 因子与一个辅助因子之积；于是关于 $L$ 函数的结果蕴含关于算术 zeta 函数的相应结果。然而，关于特征零、维数 $2$ 及更高的算术概形的 $L$ 因子，已证结果仍然极少。

费先科（Ivan Fesenko）开创了一种直接研究算术 zeta 函数（而不经由其 $L$ 因子）的理论。它是[塔特论文](./塔特论文.md)的高维推广：使用高维[阿代尔](https://en.wikipedia.org/wiki/Adele_ring)群、高维 ζ 积分，以及来自高维[类域论](https://en.wikipedia.org/wiki/Class_field_theory)的对象。在该理论中，整体域上椭圆曲线的真正则模型的亚纯延拓与函数方程，与某个边界函数的**均值周期性**相联系。在他与铃木（M. Suzuki）、里科塔（G. Ricotta）的合作工作中，提出了数论中一个新的对应：算术 zeta 函数与实轴上不超过指数增长的光滑函数空间中的均值周期函数之间的对应。这一对应与[朗兰兹对应](https://en.wikipedia.org/wiki/Langlands_correspondence)相关。费先科理论的另两个应用，是关于整体域上椭圆曲线真模型的 zeta 函数极点，以及中心点处的特殊值。

## 参考文献

- Bruhat, François (1963). *Lectures on some aspects of p-adic analysis*. Tata Institute of Fundamental Research.
- Fesenko, Ivan (2008). *Adelic approach to the zeta function of arithmetic schemes in dimension two*. Moscow Mathematical Journal **8**(2), 273–317.
- Fesenko, Ivan (2010). *Analysis on arithmetic schemes. II*. Journal of K-theory **5**(3), 437–557.
- Fesenko, Ivan; Ricotta, Guillaume; Suzuki, Masatoshi (2008). *Mean-periodicity and zeta functions*. arXiv:0803.2821.
- Ramachandran, Niranjan (2015). *Zeta functions, Grothendieck groups, and the Witt ring*. Bulletin des Sciences Mathématiques **139**(6), 599–627.
- Serre, Jean-Pierre (1969–1970). *Facteurs locaux des fonctions zêta des variétés algébriques (définitions et conjectures)*. Séminaire Delange-Pisot-Poitou **19**.
- Soulé, Christophe (1984). *Proceedings of the International Congress of Mathematicians (Warsaw, 1983)*. PWN, 437–445.
