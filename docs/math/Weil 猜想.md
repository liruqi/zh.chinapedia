---
title: Weil 猜想
---

**Weil 猜想**（英语：Weil conjectures）是 André Weil 1949 年提出的一组极具影响力的猜想，[^1] 由此展开了一场持续数十年、最终成功证明它们的计划；其间许多顶尖研究者发展了现代[代数几何](https://en.wikipedia.org/wiki/Algebraic_geometry)与[数论](./数论.md)的框架。

这些猜想涉及由[有限域](https://en.wikipedia.org/wiki/Finite_field)上[代数簇](https://en.wikipedia.org/wiki/Algebraic_variety)点数导出的[生成函数](https://en.wikipedia.org/wiki/Generating_function)（即[局部ζ函数](./有限域上曲线的黎曼猜想.md)）。含 $q$ 个元素的有限域上的簇 $V$ 只有有限多个[有理点](https://en.wikipedia.org/wiki/Rational_point)（坐标在原域中），但在原域的任意[有限扩张](https://en.wikipedia.org/wiki/Field_extension)中也有点。生成函数的系数取自 $q^k$ 元扩域上的点数 $N_k$。

Weil 猜想：光滑簇的这类 *ζ 函数*是有理函数，满足某个[函数方程](https://en.wikipedia.org/wiki/Functional_equation)，并且零点位置受限制。后两条有意模仿[黎曼ζ函数](./黎曼ζ函数.md)——一种关于素数的生成函数，它满足函数方程，且其零点位置受[黎曼猜想](./黎曼猜想.md)限制。有理性由 Dwork（1960）证明，函数方程由 [Grothendieck（1965）](https://en.wikipedia.org/wiki/Weil_conjectures#CITEREFGrothendieck1965) 证明，黎曼猜想的类比由 Deligne（1974）证明。

## 背景与历史

Weil 猜想最早的先声出现在[高斯](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss)《[算术研究](https://en.wikipedia.org/wiki/Disquisitiones_Arithmeticae)》第 VII 节，[^2] 那里处理[单位根](https://en.wikipedia.org/wiki/Root_of_unity)与[高斯周期](https://en.wikipedia.org/wiki/Gaussian_period)。在该书第 358 条中，高斯从用于构造正多边形的、层层叠起的二次扩域周期，转向假定 $p$ 是模 $3$ 余 $1$ 的[素数](https://en.wikipedia.org/wiki/Prime_number)：此时 $p$ 次单位根的[分圆域](https://en.wikipedia.org/wiki/Cyclotomic_field)内含一个[循环三次域](https://en.wikipedia.org/wiki/Cyclic_cubic_field)，其整数有一组周期的[正规整基](https://en.wikipedia.org/wiki/Normal_integral_basis)（[Hilbert–Speiser 定理](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Speiser_theorem)的一例）。高斯构造三阶周期，对应乘法群 $(\mathbb{Z}/p\mathbb{Z})^\times$ 及其唯一的指数为三的子群；设 $\mathfrak R,\mathfrak R',\mathfrak R''$ 为其三个陪集，对这些陪集对应的周期（单位根之和）取 $\exp(2\pi i/p)$，则这些周期的乘法表可以算出来——乘积是周期的线性组合，他定出了系数。例如把 $(\mathfrak R\mathfrak R)$ 定义为 $\mathbb{Z}/p\mathbb{Z}$ 中既属于 $\mathfrak R$、加一之后仍属于 $\mathfrak R$ 的元素个数；他证明这个数及其相关量正是乘积的系数。

曲线这一特殊情形的 Weil 猜想由 [Emil Artin](https://en.wikipedia.org/wiki/Emil_Artin) 1924 年提出，[^3] 有限域上曲线的情形则由 Weil 证明，从而完成了由[椭圆曲线的 Hasse 定理](https://en.wikipedia.org/wiki/Hasse%27s_theorem_on_elliptic_curves)开启的工作。它们的重要性在数论内部一目了然：蕴涵[指数和](https://en.wikipedia.org/wiki/Exponential_sum)的上界，而这是[解析数论](./解析数论.md)的基本关切。

真正引人注目的是它提出的与[代数拓扑](https://en.wikipedia.org/wiki/Algebraic_topology)的联系：有限域本质上是*离散*的，而拓扑只谈*连续*，Weil 依若干例子给出的细致表述因而显得惊人有新意。它暗示有限域上的几何应纳入[Betti 数](https://en.wikipedia.org/wiki/Betti_number)、[Lefschetz 不动点定理](https://en.wikipedia.org/wiki/Lefschetz_fixed-point_theorem)等熟知的框架。

与拓扑的类比提示应当建立一种适用于代数几何的新的同调理论。这花了二十年（这是 [Grothendieck](https://en.wikipedia.org/wiki/Alexander_Grothendieck) 的工作与学派的核心目标），建立在 [Serre](https://en.wikipedia.org/wiki/Jean-Pierre_Serre) 最初的建议之上。猜想中的有理性部分最先由 Dwork（1960）用 [*p* 进](https://en.wikipedia.org/wiki/P-adic_number)方法证明。[Grothendieck（1965）](https://en.wikipedia.org/wiki/Weil_conjectures#CITEREFGrothendieck1965)及其合作者利用 [étale 上同调](https://en.wikipedia.org/wiki/%C3%89tale_cohomology)的性质——这是 Grothendieck 与 [Michael Artin](https://en.wikipedia.org/wiki/Michael_Artin) 为攻克 Weil 猜想而发展的新上同调理论——证明了有理性、函数方程以及与 Betti 数的联系。

四条猜想中，最难的是黎曼猜想的类比。受 [Serre](https://en.wikipedia.org/wiki/Jean-Pierre_Serre) 关于 [Kähler 流形](https://en.wikipedia.org/wiki/K%C3%A4hler_manifold)上类似猜想之证明的启发，Grothendieck 设想用他的[代数闭链标准猜想](https://en.wikipedia.org/wiki/Standard_conjectures_on_algebraic_cycles)来证明；然而这些标准猜想至今未决（除了 [hard Lefschetz 定理](https://en.wikipedia.org/wiki/Hard_Lefschetz_theorem)——它由 Deligne 在推广其 Weil 猜想工作的过程中证明），而黎曼猜想的类比最终由 Deligne（1974）用 étale 上同调、并以一个巧妙论证绕开标准猜想而证得。

Deligne（1980）的"第二篇"更找到并证明了一个推广：对层的推前（pushforward）的权（weight）给出界。这一推广在实际应用中比原猜想更常用。

## 猜想的陈述

设 $X$ 是含 $q$ 个元素的域 $F_q$ 上 $n$ 维[非奇异](https://en.wikipedia.org/wiki/Singular_point_of_an_algebraic_variety)[射影代数簇](https://en.wikipedia.org/wiki/Projective_variety)。$X$ 的 **ζ 函数** $\zeta(X,s)$ 定义为

$$
\zeta(X,s)=\exp\left(\sum_{m=1}^\infty\frac{N_m}{m}q^{-ms}\right),
$$

其中 $N_m$ 是 $X$ 在 $F_q$ 的 $m$ 次扩域 $F_{q^m}$ 上定义的点数。

**Weil 猜想**断言：

1. **（有理性）** $\zeta(X,s)$ 是 $T=q^{-s}$ 的*有理函数*。更精确地，可写成有限交错乘积

$$
\prod_{i=0}^{2n}P_i(q^{-s})^{(-1)^{i+1}}=\frac{P_1(T)\cdots P_{2n-1}(T)}{P_0(T)\cdots P_{2n}(T)},
$$

其中每个 $P_i(T)$ 是整系数多项式；并且 $P_0(T)=1-T$、$P_{2n}(T)=1-q^nT$，而在 $\mathbb{C}$ 上 $P_i(T)=\prod_j(1-\alpha_{ij}T)$（$1\le i\le2n-1$）。

2. **（函数方程与 Poincaré 对偶）**

$$
\zeta(X,n-s)=\pm q^{nE/2-Es}\zeta(X,s),
$$

等价地

$$
\zeta(X,q^{-n}T^{-1})=\pm q^{nE/2}T^E\zeta(X,T),
$$

其中 $E$ 是 $X$ 的[欧拉示性数](https://en.wikipedia.org/wiki/Euler_characteristic)。特别地，对每个 $i$，数 $\alpha_{2n-i,1},\alpha_{2n-i,2},\dots$ 与 $q^n/\alpha_{i,1},q^n/\alpha_{i,2},\dots$ 在某种次序下相等。

3. **（黎曼猜想）** 对所有 $1\le i\le2n-1$ 与所有 $j$，$|\alpha_{ij}|=q^{i/2}$。这意味着 $P_k(T)$ 的所有零点都落在复变量 $s$ 的"临界线" $\operatorname{Re}s=k/2$ 上。

4. **（Betti 数）** 若 $X$ 是嵌入复数域的数域上某非奇异射影簇 $Y$ 的（好的）"[模 $p$ 约化](https://en.wikipedia.org/wiki/Reduction_mod_p)"，则 $P_i$ 的次数等于 $Y$ 的复点空间（作为拓扑空间）的第 $i$ 个 [Betti 数](https://en.wikipedia.org/wiki/Betti_number)。

## 例子

### 射影直线

最简单的例子（除单点外）取 $X$ 为[射影直线](https://en.wikipedia.org/wiki/Projective_line)。它在 $q^m$ 元域上的点数是 $N_m=q^m+1$（"$+1$"来自[无穷远点](https://en.wikipedia.org/wiki/Point_at_infinity)），ζ 函数为

$$
\frac{1}{(1-q^{-s})(1-q^{1-s})}.
$$

可以直接验证 Weil 猜想的各条。例如对应的复簇是[黎曼球面](https://en.wikipedia.org/wiki/Riemann_sphere)，其前几个 Betti 数是 $1,0,1$。

### 射影空间

$n$ 维射影空间也不难：$N_m=1+q^m+q^{2m}+\cdots+q^{nm}$，ζ 函数为

$$
\frac{1}{(1-q^{-s})(1-q^{1-s})\cdots(1-q^{n-s})}.
$$

同样可以直接验证（[复射影空间](https://en.wikipedia.org/wiki/Complex_projective_space#Homology)给出相应的 Betti 数，它们几乎决定了答案）。

射影直线与射影空间的点数之所以容易算，是因为它们可写成有限多个仿射空间的无交并。对 Grassmann 流形、旗簇等具有同样"铺砌"性质的空间，Weil 猜想也容易证明。

### 椭圆曲线

这是 Weil 猜想最早的非平凡情形（由 Hasse 证明）。若 $E$ 是含 $q$ 个元素的有限域上的[椭圆曲线](./椭圆曲线.md)，则 $E$ 在 $q^m$ 元域上的点数是 $1-\alpha^m-\beta^m+q^m$，其中 $\alpha,\beta$ 为共轭复数、模长 $\sqrt q$。ζ 函数为

$$
\frac{(1-\alpha q^{-s})(1-\beta q^{-s})}{(1-q^{-s})(1-q^{1-s})}.
$$

Betti 数由[环面](https://en.wikipedia.org/wiki/Torus)给出：$1,2,1$，分子是二次多项式。

### 超椭圆曲线

取[超椭圆曲线](https://en.wikipedia.org/wiki/Hyperelliptic_curve)[^4]

$$
C:\ y^2+y=x^5,
$$

其亏格 $g=2$、维数 $n=1$。先在 $\mathbb{Q}$ 上把 $C$ 看作定义于有理数域，则它在所有素数 $q\ne5$ 处都有*好约化*；模 $q\ne5$ 约化后得到亏格 $2$ 的超椭圆曲线 $C/\mathbb{F}_q:y^2+h(x)y=f(x)$，其中 $h(x)=1$、$f(x)=x^5$。以 $q=41$ 为例，Weil 多项式 $P_i(T)$（$i=0,1,2$）与 $C/\mathbb{F}_{41}$ 的 ζ 函数为

$$
\zeta(C/\mathbb{F}_{41},s)=\frac{P_1(T)}{P_0(T)P_2(T)}
=\frac{1-9T+71T^2-9\cdot41T^3+41^2T^4}{(1-T)(1-41T)}.
$$

系数 $c_1=-9$、$c_2=71$ 可通过对 $y^2+y=x^5$ 在 $\mathbb{F}_{41}$ 与 $\mathbb{F}_{41^2}$ 上的解数加 $1$（补上无穷远点 $\infty$）得到：$N_1=33$、$N_2=1743$，于是[^5]

$$
c_1=N_1-1-q=33-1-41=-9,\qquad
c_2=\frac{N_2-1-q^2+c_1^2}{2}=\frac{1743-1-41^2+81}{2}=71.
$$

$P_1(T)$ 的零点是 $z_1=0.12305+0.09617\,i$ 与 $z_2=-0.01329+0.15560\,i$（实数与虚数部分截断到小数点后五位）以及它们的共轭 $\bar z_1,\bar z_2$。在分解 $P_1(T)=\prod_{j=1}^4(1-\alpha_{1,j}T)$ 中 $\alpha_{1,j}=1/z_j$，而按 Weil 猜想第三条，$|\alpha_{1,j}|=\sqrt{41}$（$j=1,2,3,4$）。

$C/\mathbb{Q}$ 对应的非奇异射影复流形的 Betti 数为 $B_0=1$、$B_1=2g=4$、$B_2=1$。[^6] 按猜想第四条，（拓扑地定义的）Betti 数与 Weil 多项式 $P_i(T)$ 的次数在一切素数 $q\ne5$ 处一致：$\deg P_i=B_i$。

### 阿贝尔曲面

阿贝尔曲面是二维[阿贝尔簇](https://en.wikipedia.org/wiki/Abelian_variety)——即同时具有群的结构的射影簇，且群运算与取逆都是代数映射。[椭圆曲线](./椭圆曲线.md)是一维阿贝尔簇。作为有限域上阿贝尔曲面的例子，取上面那条亏格 $2$ 曲线[^7]

$$
C/\mathbb{F}_{41}:\ y^2+y=x^5
$$

的[Jacobi 簇](https://en.wikipedia.org/wiki/Jacobian_variety) $X:=\operatorname{Jac}(C/\mathbb{F}_{41})$。$X$ 的维数等于 $C$ 的亏格，故 $n=2$。存在代数整数 $\alpha_1,\dots,\alpha_4$ 使[^8]

1. 多项式 $P(x)=\prod_{j=1}^4(x-\alpha_j)$ 的系数在 $\mathbb{Z}$ 中；
2. 对一切 $m\in\mathbb{N}$，$M_m:=|\operatorname{Jac}(C/\mathbb{F}_{41^m})|=\prod_{j=1}^4(1-\alpha_j^m)$；
3. $|\alpha_j|=\sqrt{41}$（$j=1,\dots,4$）。

$X$ 的 ζ 函数为

$$
\zeta(X,s)=\prod_{i=0}^{4}P_i(q^{-s})^{(-1)^{i+1}}=\frac{P_1(T)P_3(T)}{P_0(T)P_2(T)P_4(T)},
$$

其中 $q=41$、$T=q^{-s}$。Weil 多项式为[^9]

$$
P_i(T)=\prod_{1\le j_1<\cdots<j_i\le4}\left(1-\alpha_{j_1}\cdots\alpha_{j_i}T\right)\quad(i=0,\dots,4),
$$

而

$$
P_1(T)=\prod_{j=1}^4(1-\alpha_jT)=1-9T+71T^2-9\cdot41T^3+41^2T^4
$$

与曲线 $C$ 的相同。也就是说，$P_i(T)$ 的逆根是 $P_1(T)$ 的逆根中任取 $i$ 个所得之积；因此 $P_i$ 的系数都能表为 $c_1=-9$、$c_2=71$、$q=41$ 的多项式。算出即得

$$
\begin{aligned}
P_0(T)&=1-T,\\
P_1(T)&=1-9T+71T^2-9\cdot41T^3+41^2T^4,\\
P_2(T)&=(1-41T)^2\left(1+11T+3\cdot7\cdot41T^2+11\cdot41^2T^3+41^4T^4\right),\\
P_3(T)&=1-9\cdot41T+71\cdot41^2T^2-9\cdot41^4T^3+41^6T^4,\\
P_4(T)&=1-41^2T.
\end{aligned}
$$

由 $P_1$ 可算出 Jacobi 簇在 $\mathbb{F}_{41}$ 及其扩域 $\mathbb{F}_{41^2}$ 上的元素个数：[^10]

$$
M_1=P_1(1)=1-9+71-9\cdot41+41^2=1375=5^3\cdot11,
$$

$$
M_2=1+61T+3\cdot587T^2+61\cdot41^2T^3+41^4T^4\big|_{T=1}=2930125=5^3\cdot11\cdot2131.
$$

$P_i(T)$ 零点的倒数 $\alpha_{i,j}$ 确实具有预期的绝对值 $41^{i/2}$（黎曼猜想）；且映射 $\alpha_{i,j}\mapsto41^2/\alpha_{i,j}$ 把 $P_i$ 零点的倒数与 $P_{4-i}$ 零点的倒数对应起来。任何在素数 $41$ 处好约化到 $X$ 的非奇异复射影簇 $Y$ 的 Betti 数必定是 $B_0=B_4=1$、$B_1=B_3=4$、$B_2=6$——即各 $P_i$ 的次数。$X$ 的欧拉示性数为 $E=1-4+6-4+1=0$。

对 ζ 函数取对数，

$$
\sum_{m=1}^\infty\frac{M_m}{m}(41^{-s})^m=\log\frac{P_1(T)P_3(T)}{P_0(T)P_2(T)P_4(T)}
=1375T+\frac{2930125}{2}T^2+\frac{4755796375}{3}T^3+\cdots,
$$

由此可读出所有 $M_m$；例如 $M_3=4755796375=5^3\cdot11\cdot61\cdot56701$、$M_4=7984359145125=3^4\cdot5^3\cdot11\cdot2131\cdot33641$。又因 $m_1\mid m_2$ 时 $\operatorname{Jac}(C/\mathbb{F}_{41^{m_1}})$ 是 $\operatorname{Jac}(C/\mathbb{F}_{41^{m_2}})$ 的子群，故 $M_{m_1}\mid M_{m_2}$。

## Weil 上同调

Weil 提出，这些猜想可由有限域上簇存在合适的"**[Weil 上同调](https://en.wikipedia.org/wiki/Weil_cohomology_theory)**"推出，类似于复簇上通常的有理系数上同调。其想法是：若 $F$ 是有限域上的 [Frobenius 自同构](https://en.wikipedia.org/wiki/Frobenius_endomorphism)，则簇 $X$ 在 $q^m$ 元域上的点数等于 $F^m$（作用于 $X$ 在[代数闭包](https://en.wikipedia.org/wiki/Algebraic_closure)上的全部点）的不动点数。代数拓扑中，自同构的不动点数可由 [Lefschetz 不动点定理](https://en.wikipedia.org/wiki/Lefschetz_fixed-point_theorem)算出，它是[上同调群](https://en.wikipedia.org/wiki/Cohomology)上迹的交错和。所以若有类似的有限域簇上同调群，ζ 函数就可用它们表示。

第一个问题是：Weil 上同调理论的系数域不能是有理数。看特征 $p$ 有限域上[超奇异](https://en.wikipedia.org/wiki/Supersingular_elliptic_curve)[椭圆曲线](./椭圆曲线.md)的情形：其[自同态环](https://en.wikipedia.org/wiki/Endomorphism_ring)是有理数上[四元数代数](https://en.wikipedia.org/wiki/Quaternion_algebra)中的一个序，按复椭圆曲线的类比，它应作用于第一上同调群——系数域上二维[向量空间](https://en.wikipedia.org/wiki/Vector_space)。但有理数上的四元数代数无法作用于有理数上二维向量空间。同一论证也排除实数与 *p* 进数作系数域（四元数代数在这些域上仍是[除代数](https://en.wikipedia.org/wiki/Division_algebra)），却不能排除素数 $\ell\ne p$ 的 $\ell$ 进数域——在后者上除代数分裂为矩阵代数，可以作用于二维向量空间。Grothendieck 与 [Michael Artin](https://en.wikipedia.org/wiki/Michael_Artin) 遂对每个 $\ell\ne p$ 构造出合适的上同调理论，即 [$\ell$ 进上同调](https://en.wikipedia.org/wiki/%C3%89tale_cohomology)。

## Grothendieck 对四条中三条的证明

到 1964 年底，Grothendieck 与 Artin、[Jean-Louis Verdier](https://en.wikipedia.org/wiki/Jean-Louis_Verdier)（以及 Dwork 1960 年的先行工作）证明了 Weil 猜想中除最难的第三条（"黎曼猜想"）以外的全部内容。étale 上同调的一般定理使 Grothendieck 能证明 $\ell$ 进上同调的 Lefschetz 不动点公式的类比，把它施于 Frobenius 自同构 $F$ 便得到 ζ 函数的猜想形式

$$
\zeta(s)=\frac{P_1(T)\cdots P_{2n-1}(T)}{P_0(T)P_2(T)\cdots P_{2n}(T)},
$$

其中每个多项式 $P_i$ 是 $I-TF$ 在 $\ell$ 进上同调群 $H^i$ 上的行列式。ζ 函数的有理性由此立刻得到；函数方程来自 $\ell$ 进上同调的 Poincaré 对偶；与复 Betti 数的关系来自 $\ell$ 进上同调与复簇通常上同调之间的比较定理。

更一般地，Grothendieck 对层 $F_0$ 的 ζ 函数（"广义 [L 函数](./L函数.md)"）证明了类似公式

$$
Z(X_0,F_0,t)=\prod_{x\in|X_0|}\det\!\left(1-F_x^*t^{\deg(x)}\mid F_0\right)^{-1}
=\prod_i\det\!\left(1-F^*t\mid H^i_c(F)\right)^{(-1)^{i+1}},
$$

取[常层](https://en.wikipedia.org/wiki/Constant_sheaf)即得通常的 ζ 函数。

## Deligne 对黎曼猜想部分的第一个证明

Deligne 的第一个证明分以下步骤。

### 使用 Lefschetz 束

* Grothendieck 已把 ζ 函数表为 Frobenius 在 $\ell$ 进上同调群上迹的形式，因此含 $q$ 个元素的有限域上 $d$ 维簇 $V$ 的 Weil 猜想归结为：Frobenius 在 $H^i(V)$ 上的特征值 $\alpha$ 满足 $|\alpha|=q^{i/2}$（在 $\mathbb{Q}_\ell$ 的代数元素到复数的某个嵌入下）。
* 对 $V$ 作[爆破](https://en.wikipedia.org/wiki/Blowing_up)并扩张基域后，可假定 $V$ 有到射影直线 $\mathbf{P}^1$ 的态射，且只有有限多个奇异纤维、奇性很轻微（二次）。[Lefschetz 束](https://en.wikipedia.org/wiki/Lefschetz_pencil)的[单值化](https://en.wikipedia.org/wiki/Monodromy)理论最初由 Lefschetz 为复簇（与通常上同调）引入，经 Grothendieck 与 Deligne–Katz 推广到 $\ell$ 进上同调，它把 $V$ 的上同调与其纤维的上同调联系起来；这一联系依赖**消没圈**空间 $E_x$，即非奇异纤维 $V_x$ 的上同调 $H^{d-1}(V_x)$ 中由"在奇异纤维上消没"的类张成的子空间。
* [Leray 谱序列](https://en.wikipedia.org/wiki/Leray_spectral_sequence)把 $V$ 的中间上同调与纤维、底的上同调联系起来。难处理的部分大致是群 $H^1(\mathbf{P}^1,j_*E)=H^1_c(U,E)$，其中 $U$ 是射影直线上纤维非奇异的点集，$j$ 是 $U$ 到射影直线的嵌入，$E$ 是以消没圈空间 $E_x$ 为纤维的层。

### 关键估计

Deligne 证明的核心是说明 $U$ 上的层 $E$ 是纯的（pure），即求出 Frobenius 在其茎上特征值的绝对值。做法是研究 $E$ 的偶次幂 $E^k$ 的 ζ 函数，并应用 Grothendieck 的"ζ 函数为各上同调群上行列式的交错乘积"公式。考虑**偶**次幂这一关键想法受 Rankin 与 Hardy 1939 年工作的启发——他们用 $k=2$ 的类似想法给出 [Ramanujan tau 函数](https://en.wikipedia.org/wiki/Ramanujan_tau_function)的界；Langlands 1970 年指出，把 Rankin 的结果推广到更大的偶数 $k$ 将蕴涵 [Ramanujan 猜想](https://en.wikipedia.org/wiki/Ramanujan_conjecture)，而 Deligne 意识到在簇的 ζ 函数情形，Grothendieck 关于层的 ζ 函数的理论恰好提供了这一推广的类比。

$E^k$ 的 ζ 函数的极点用 Grothendieck 公式

$$
Z(U,E^k,T)=\frac{\det(1-F^*T\mid H^1_c(E^k))}{\det(1-F^*T\mid H^0_c(E^k))\det(1-F^*T\mid H^2_c(E^k))}
$$

并显式计算分母中的上同调群来求得。$H^0_c$ 项通常只是 $1$（$U$ 通常不紧），$H^2_c$ 可显式算出：由 Poincaré 对偶，$H^2_c(E^k)$ 对偶于 $H^0(E^k)$，后者是单值群的余不变空间，而单值群就是 $U$ 的几何基本群在 $E^k$ 某点纤维上的作用。$E$ 的纤维带有一个由[杯积](https://en.wikipedia.org/wiki/Cup_product)诱导的[双线性型](https://en.wikipedia.org/wiki/Bilinear_form)，$d$ 为偶数时它是反对称的，使 $E$ 成为辛空间。Kazhdan 与 Margulis 的论证表明，由 [Picard–Lefschetz 公式](https://en.wikipedia.org/wiki/Picard%E2%80%93Lefschetz_formula)给出的单值群在 $E$ 上的像在某个辛群中 Zariski 稠密，因而具有相同的不变量（这些不变量在经典不变量理论中已知）。在此计算中跟踪 Frobenius 的作用可得其特征值全为 $q^{k(d-1)/2+1}$，故 $Z(E^k,T)$ 只在 $T=1/q^{k(d-1)/2+1}$ 处有极点。

$E^k$ 的 ζ 函数的欧拉乘积为

$$
Z(E^k,T)=\prod_x\frac{1}{Z(E^k_x,T)}.
$$

若 $k$ 为**偶数**，右端各因子（视为 $T$ 的[幂级数](https://en.wikipedia.org/wiki/Power_series)）的系数**非负**：这由

$$
\frac{1}{\det(1-T^{\deg(x)}F_x\mid E^k)}=\exp\left(\sum_{n>0}\frac{T^n}{n}\operatorname{Trace}(F_x^n\mid E)^k\right)
$$

以及"$F$ 的幂的迹为有理数、其 $k$ 次幂在 $k$ 为偶数时非负"看出。Deligne 把迹的有理性归因于它们等于某些簇的点数，而点数总是（有理）整数。

$Z(E^k,T)$ 的幂级数在其唯一可能极点的绝对值 $1/q^{k(d-1)/2+1}$ 以内收敛。$k$ 偶时各欧拉因子的系数非负，故每个欧拉因子的系数被 $Z(E^k,T)$ 的系数乘一个常数所界，从而在同一区域收敛、在此区域内无极点。于是 $k$ 偶时多项式 $Z(E^k_x,T)$ 在该区域无零点——也就是说，Frobenius 在 $E^k$ 的茎上的特征值绝对值不超过 $q^{k(d-1)/2+1}$。

由此可定出任一特征值 $\alpha$ 的绝对值：对任意整数 $k$，$\alpha^k$ 是 Frobenius 在 $E^k$ 的某个茎上的特征值，$k$ 偶时被 $q^{1+k(d-1)/2}$ 所界，即

$$
|\alpha^k|\le q^{k(d-1)/2+1}.
$$

因这对任意大的偶数 $k$ 成立，得 $|\alpha|\le q^{(d-1)/2}$；再由 [Poincaré 对偶](https://en.wikipedia.org/wiki/Poincar%C3%A9_duality)得 $|\alpha|=q^{(d-1)/2}$。

### 完成证明

* 现在可以估计 Frobenius 在 $H^1_c(U,E)$ 上的特征值，它们是层 $E$ 的 ζ 函数的零点。该 ζ 函数可写成各茎的 ζ 函数的欧拉乘积，用上述茎上的估计可知乘积在 $|T|<q^{-d/2-1/2}$ 内收敛，故此区域内无零点。于是 Frobenius 在 $E$ 上的特征值绝对值至多为 $q^{d/2+1/2}$（实际上稍后可见恰为 $q^{d/2}$）。这一步与"用欧拉乘积证明黎曼ζ函数在 $\operatorname{Re}s>1$ 无零点"的经典论证十分相似。
* 结论是：偶维 $d$ 的簇在中间上同调群上的 Frobenius 特征值 $\alpha$ 满足 $|\alpha|\le q^{d/2+1/2}$。要得到黎曼猜想，需消去指数中的 $1/2$：把该估计施于 $V$ 的任意偶次幂 $V^k$，并用 [Künneth 公式](https://en.wikipedia.org/wiki/K%C3%BCnneth_formula)可知，任意维数 $d$ 的簇在中间上同调上的特征值满足 $|\alpha^k|\le q^{kd/2+1/2}$。这对任意大的偶数 $k$ 成立，故 $|\alpha|\le q^{d/2}$；再由 Poincaré 对偶得 $|\alpha|=q^{d/2}$。
* 这就证明了簇的中间上同调上的 Weil 猜想。中间维数以下的上同调情形由[弱 Lefschetz 定理](https://en.wikipedia.org/wiki/Weak_Lefschetz_theorem)推出，中间维数以上则由 Poincaré 对偶推出。

## Deligne 的第二个证明

Deligne（1980）找到并证明了一个推广：对层的推前的权给出界。实际应用中常用的正是这一推广（而非原猜想），例如用于 [hard Lefschetz 定理](https://en.wikipedia.org/wiki/Hard_Lefschetz_theorem)。第二个证明大部分是其第一个证明中诸想法的重排；主要的新想法是一个与 [Hadamard](https://en.wikipedia.org/wiki/Jacques_Hadamard) 和 [de la Vallée Poussin](https://en.wikipedia.org/wiki/Charles_Jean_de_la_Vall%C3%A9e_Poussin) 定理密切相关的论证，Deligne 用它说明各种 *L* 级数在实部为 $1$ 处无零点。

有限域上簇上的可构造层称为权为 $\beta$ 的**纯层**，若对一切点 $x$，$x$ 处 Frobenius 的特征值绝对值都是 $N(x)^{\beta/2}$；称为权 $\le\beta$ 的**混合层**，若它可写成权 $\le\beta$ 的纯层的反复扩张。

Deligne 定理断言：若 $f$ 是有限域上有限型概形的态射，则 $R^if_!$ 把权 $\le\beta$ 的混合层送到权 $\le\beta+i$ 的混合层。取 $f$ 为从光滑射影簇到点的态射、并考虑簇上的常层 $\mathbb{Q}_\ell$，即得原来的 Weil 猜想：这给出 Frobenius 特征值绝对值的上界，再由 Poincaré 对偶说明它同时是下界。

一般地 $R^if_!$ 并不把纯层送到纯层，但在适当的 Poincaré 对偶成立时（例如 $f$ 光滑且紧合，或改用[反常层](https://en.wikipedia.org/wiki/Perverse_sheaf)）则如此。

受 Witten 关于[莫尔斯理论](https://en.wikipedia.org/wiki/Morse_theory)的工作启发，Laumon（1987）借助 Deligne 的 [$\ell$ 进傅里叶变换](https://en.wikipedia.org/wiki/Fourier%E2%80%93Deligne_transform)给出另一证明，避开 Hadamard–de la Vallée Poussin 方法；它推广了[高斯和](https://en.wikipedia.org/wiki/Gaussian_sum)绝对值的经典计算。Kiehl–Weissauer（2001）以 Laumon 的证明为基础撰写 Deligne 定理的教科书式阐述；Katz（2001）用单值化的思路进一步简化；Kedlaya（2006）用[刚性上同调](https://en.wikipedia.org/wiki/Rigid_cohomology)代替 étale 上同调再给一证。

## 应用

* Deligne（1980）用他的第二个证明在有限域上证明了 [hard Lefschetz 定理](https://en.wikipedia.org/wiki/Hard_Lefschetz_theorem)。
* Deligne（1971）此前已证明 [Ramanujan–Petersson 猜想](https://en.wikipedia.org/wiki/Ramanujan%E2%80%93Petersson_conjecture)可由 Weil 猜想推出。
* Deligne（1974）第 8 节用 Weil 猜想证明[指数和](https://en.wikipedia.org/wiki/Exponential_sum)的估计（即 [Bombieri–Weil 界](https://encyclopediaofmath.org/wiki/b/b110720)）。
* Katz 与 Messing（1974）用 Deligne 对 Weil 猜想的证明，在有限域上证明了 [Künneth 型标准猜想](https://en.wikipedia.org/wiki/Standard_conjectures_on_algebraic_cycles)。

## 参见

* [有限域上曲线的黎曼猜想](./有限域上曲线的黎曼猜想.md)
* [椭圆曲线](./椭圆曲线.md)
* [朗兰兹纲领](./朗兰兹纲领.md)
* [L 函数](./L函数.md)
* [黎曼猜想](./黎曼猜想.md)
* [étale 上同调](https://en.wikipedia.org/wiki/%C3%89tale_cohomology)
* [Hard Lefschetz 定理](https://en.wikipedia.org/wiki/Hard_Lefschetz_theorem)

## 参考文献

* Weil, A. (1949). "Numbers of solutions of equations in finite fields". *Bulletin of the AMS* **55**(5), 497–508. doi:[10.1090/S0002-9904-1949-09219-4](https://doi.org/10.1090/S0002-9904-1949-09219-4).
* Dwork, B. (1960). "On the rationality of the zeta function of an algebraic variety". *American Journal of Mathematics* **82**(3), 631–648. doi:[10.2307/2372974](https://doi.org/10.2307/2372974).
* Grothendieck, A. (1965). "Formule de Lefschetz et rationalité des fonctions ζ". *Séminaire Bourbaki* **9**, 41–55.
* Deligne, P. (1974). "La conjecture de Weil. I". *Publications Mathématiques de l'IHÉS* **43**, 273–307. doi:[10.1007/BF02684373](https://doi.org/10.1007/BF02684373).
* Deligne, P. (1980). "La conjecture de Weil. II". *Publications Mathématiques de l'IHÉS* **52**, 137–252. doi:[10.1007/BF02684780](https://doi.org/10.1007/BF02684780).
* Freitag, E.; Kiehl, R. (1988). *Étale Cohomology and the Weil Conjecture*. Springer-Verlag **13**. ISBN 978-3-540-12175-6.
* Kiehl, R.; Weissauer, R. (2001). *Weil Conjectures, Perverse Sheaves and $\ell$-adic Fourier Transform*. Springer-Verlag **42**. ISBN 978-3-540-41457-5.
* Kahn, B. (2020). *Zeta and L-Functions of Varieties and Motives*. Cambridge University Press, 52–53. ISBN 978-1-108-70339-0.

[^1]: Weil, A. (1949). "Numbers of solutions of equations in finite fields". *Bulletin of the AMS* **55**(5), 497–508。
[^2]: Mazur, B. (1974). *Algebraic Geometry, Arcata 1974*。
[^3]: Artin, E. (1924). "Quadratische Körper im Gebiete der höheren Kongruenzen. II. Analytischer Teil". *Mathematische Zeitschrift* **19**(1), 207–246。
[^4]: LMFDB：亏格 $2$ 曲线 3125.a.3125.1。
[^5]: Koblitz, N. (2004). *Algebraic Aspects of Cryptography*. Springer, 146，第 6 章定理 5.1。
[^6]: Mumford, D. (1995). *Algebraic Geometry I: Complex Projective Varieties*. Springer, 131，第 7 章 §7B。
[^7]: LMFDB：$\mathbb{F}_{41}$ 上阿贝尔簇同源类 2.41.aj_ct。
[^8]: Milne, J. (1986). *Arithmetic Geometry*. Springer-Verlag, 103–150，第 V 章定理 19.1。
[^9]: Kahn, B. (2020). *Zeta and L-Functions of Varieties and Motives*. Cambridge University Press, 52–53。
[^10]: Koblitz (2004), 146；另见 LMFDB 相应条目。
