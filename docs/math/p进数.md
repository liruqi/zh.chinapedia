---
title: p 进数
---

在[数论](./数论.md)中，给定[素数](./素数.md) $p$，**$p$ 进数**（英语：$p$-adic number）构成[有理数](./有理数.md)的一种扩张，它与[实数](./实数.md)不同，但有一些类似的性质；$p$ 进数可写成类似于（可能无穷的）[十进制](https://en.wikipedia.org/wiki/Decimal_representation)的形式，只是数位以素数 $p$ 而非十为基，且向左延伸而非向右。

例如，把有理数 $\frac{1}{5}$ 的[三进制](https://en.wikipedia.org/wiki/Ternary_numeral_system)展开与 $3$ 进展开作比较：

$$
\begin{aligned}
\tfrac15&=0.\overline{0121}\ (\text{三进制}) &&=0\cdot 3^0+0\cdot 3^{-1}+1\cdot 3^{-2}+2\cdot 3^{-3}+\cdots\\
\tfrac15&=\overline{1210}2\ \ (3\text{ 进}) &&=\cdots+2\cdot 3^3+1\cdot 3^2+0\cdot 3^1+2\cdot 3^0 .
\end{aligned}
$$

形式上，给定素数 $p$，$p$ 进数可定义为一个[级数](https://en.wikipedia.org/wiki/Series_%28mathematics%29)

$$
s=\sum_{i=k}^{\infty}a_ip^i=a_kp^k+a_{k+1}p^{k+1}+a_{k+2}p^{k+2}+\cdots,
$$

其中 $k$ 是[整数](https://en.wikipedia.org/wiki/Integer)（可为负），每个 $a_i$ 是满足 $0\le a_i<p$ 的整数。**$p$ 进整数**是 $k\ge 0$ 的 $p$ 进数。

一般地，表示 $p$ 进数的级数在通常意义下并不[收敛](https://en.wikipedia.org/wiki/Convergent_series)，但对 [$p$ 进绝对值](https://en.wikipedia.org/wiki/P-adic_absolute_value) $|s|_p=p^{-k}$ 收敛，这里 $k$ 是使 $a_i\ne 0$ 的最小整数 $i$（若所有 $a_i$ 都为零，则为零 $p$ 进数，其 $p$ 进绝对值为 $0$）。

每个有理数都可唯一地表示为上述级数之和（相对于 $p$ 进绝对值）。于是可以把有理数看作特殊的 $p$ 进数；也可以等价地把 $p$ 进数定义为有理数对 $p$ 进绝对值的[完备化](https://en.wikipedia.org/wiki/Completion_%28metric_space%29)，正如实数是实数轴上有理数对通常绝对值的完备化。

$p$ 进数最早由 [Kurt Hensel](https://en.wikipedia.org/wiki/Kurt_Hensel) 于 1897 年描述；不过事后看来，[Ernst Kummer](https://en.wikipedia.org/wiki/Ernst_Kummer) 早期的一些工作可解释为隐含地使用了 $p$ 进数。

对每个素数 $p$，$p$ 进数构成一个[域](./域（数学）.md)。$p$ 进数的定义可推广到 $p$ 不是素数的情形。然而当 $p$ 是素数 $q$ 的[幂](https://en.wikipedia.org/wiki/Prime_power)时，这些推广的 $p$ 进数可与 $q$ 进数等同；否则推广的 $p$ 进数不构成域。因此文献中很少遇到这类推广。

## 动机

粗略地说，模正整数 $n$ 的[模算术](https://en.wikipedia.org/wiki/Modular_arithmetic)是用每个整数被 $n$ [除](https://en.wikipedia.org/wiki/Euclidean_division)的余数（称为其*模 $n$ 的剩余*）来"逼近"它。模算术的主要性质是：对整数作一串运算所得结果模 $n$ 的剩余，等于对模 $n$ 的剩余作同一串运算的结果。

研究[丢番图方程](https://en.wikipedia.org/wiki/Diophantine_equations)时，把方程模素数 $p$ 约化往往有用，因为这通常能提供关于方程本身的更多信息。遗憾的是这样做会丢失一些信息，因为约化映射 $\mathbb{Z}\twoheadrightarrow\mathbb{Z}/p\mathbb{Z}$ 不是[单射](https://en.wikipedia.org/wiki/Injective)。

保留更多信息的一种办法是使用更大的模，例如更高的素数幂 $p^2,p^3,\dots$。但缺点是 $\mathbb{Z}/p^e\mathbb{Z}$ 不是域，因而丢失了 $\mathbb{Z}/p\mathbb{Z}$ 的许多代数性质。

[Kurt Hensel](https://en.wikipedia.org/wiki/Kurt_Hensel) 发现了一种方法：取定素模 $p$，用 [Hensel 引理](https://en.wikipedia.org/wiki/Hensel%27s_lemma)把模 $p$ 的解逐次提升到模 $p^2$、$p^3$……。这个过程产生一个无限的剩余序列，而 $p$ 进数就定义为这种序列的"极限"。

本质上，$p$ 进数允许"一次性地对一切 $e$ 取模 $p^e$"。$p$ 进数区别于普通模算术的一个显著特征是：$p$ 进数之集 $\mathbb{Q}_p$ 构成一个[域](./域（数学）.md)，使除以 $p$ 成为可能（与模 $p^e$ 运算不同）。此外映射 $\mathbb{Z}\hookrightarrow\mathbb{Z}_p$ 是[单射](https://en.wikipedia.org/wiki/Injective_function)，所以约化到 $p$ 进数时信息损失不大。

## 直观描述

理解 $p$ 进数有多种途径。

### 作为 $p$ 进制展开

理解 $p$ 进整数的一种方式是用"$p$ 进制"。例如每个整数都可在 $p$ 进制下写出：

$$
50_{10}=1212_3=1\cdot 3^3+2\cdot 3^2+1\cdot 3^1+2\cdot 3^0 .
$$

粗略地说，**$p$ 进整数**可视为 $p$ 进制下的整数，但数位*向左无限延伸*：

$$
\ldots 121012102_3=\cdots+2\cdot 3^3+1\cdot 3^2+0\cdot 3^1+2\cdot 3^0 .
$$

$p$ 进整数的加法与乘法可按与 $p$ 进制整数相仿的方式进行。把两个 $p$ 进整数相加（例如 $\ldots 012102_3+\ldots 101211_3$）时，其数位相加，[进位](https://en.wikipedia.org/wiki/Carry_%28arithmetic%29)从右向左传播：

$$
\begin{array}{cccccccc}
  &        &   &_1 &_1 &   &_1 &   \\
  & \cdots & 0 & 1 & 2 & 1 & 0 & 2 \,{}_3 \\
+ & \cdots & 1 & 0 & 1 & 2 & 1 & 1 \,{}_3 \\\hline
  & \cdots & 1 & 2 & 1 & 0 & 2 & 0 \,{}_3
\end{array}
$$

$p$ 进整数的乘法类似地由[长乘法](https://en.wikipedia.org/wiki/Multiplication_algorithm)给出。既然 $p$ 进整数上可作加法与乘法，它们构成一个[环](https://en.wikipedia.org/wiki/Ring_%28mathematics%29)，记作 $\mathbb{Z}_p$ 或 $\mathbf{Z}_p$。

注意有些有理数也可以是 $p$ 进整数，即使它们在实数意义下不是整数。例如 $\frac{1}{5}$ 是 $3$ 进整数，其 $3$ 进展开为 $\frac{1}{5}=\overline{1210}2_3$。但另一些有理数（例如 $\frac{1}{p}$）不能写成 $p$ 进整数。因此 $p$ 进整数被进一步推广为 $p$ 进数：

**$p$ 进数**可视为"小数点后只有有限位"的 $p$ 进整数。一个 $3$ 进数的例子是

$$
\ldots 121012.102_3=\cdots+1\cdot 3^1+2\cdot 3^0+1\cdot 3^{-1}+0\cdot 3^{-2}+2\cdot 3^{-3}.
$$

等价地，每个 $p$ 进数都形如 $\frac{x}{p^k}$，其中 $x$ 是 $p$ 进整数。

对任何非零 $p$ 进数 $x$，其[乘法逆元](https://en.wikipedia.org/wiki/Multiplicative_inverse) $\frac{1}{x}$ 也是 $p$ 进数，可用[长除法](https://en.wikipedia.org/wiki/Long_division)的变体算出。正因如此，$p$ 进数构成一个[域](./域（数学）.md)，记作 $\mathbb{Q}_p$ 或 $\mathbf{Q}_p$。

### 作为模 $p^k$ 的剩余序列

定义 $p$ 进整数的另一方式是把其表示为对每个整数 $e$ 的剩余 $x_e \bmod p^e$ 组成的序列，其中 $x_i$ 表示模 $p^i$ 某个剩余类的整数代表：

$$
x=(x_1 \bmod p,\ x_2 \bmod p^2,\ x_3 \bmod p^3,\ \ldots),
$$

并满足相容关系 $x_i\equiv x_j\pmod{p^i}$（$i<j$）。在此记号下，$p$ 进整数的加法与乘法按分量定义：

$$
x+y=(x_1+y_1 \bmod p,\ x_2+y_2 \bmod p^2,\ x_3+y_3 \bmod p^3,\ \ldots),
$$

$$
x\cdot y=(x_1\cdot y_1 \bmod p,\ x_2\cdot y_2 \bmod p^2,\ x_3\cdot y_3 \bmod p^3,\ \ldots).
$$

这与 $p$ 进制定义等价，因为 $p$ 进制展开的后 $k$ 位唯一确定其模 $p^k$ 的值，反之亦然。

这一形式也能解释为何某些有理数虽是 $p$ 进整数却不是整数。例如 $\frac{1}{5}$ 是 $3$ 进整数，因为其 $3$ 进展开由 $5$ 模 $3,3^2,3^3,\dots$ 的[乘法逆元](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse)构成：

$$
\begin{aligned}
\frac15&=\left(\tfrac15 \bmod 3,\ \tfrac15 \bmod 3^2,\ \tfrac15 \bmod 3^3,\ \tfrac15 \bmod 3^4,\ \ldots\right)\\
&=(2 \bmod 3,\ 2 \bmod 3^2,\ 11 \bmod 3^3,\ 65 \bmod 3^4,\ \ldots).
\end{aligned}
$$

## 定义

$p$ 进数有若干等价定义。下面给出的两种较为初等。

### 作为 $p$ 进制的形式级数

**$p$ 进整数**常定义为如下形式的[形式幂级数](https://en.wikipedia.org/wiki/Formal_power_series)：

$$
r=\sum_{i=0}^{\infty}a_ip^i=a_0+a_1p+a_2p^2+a_3p^3+\cdots,
$$

其中每个 $a_i\in\{0,1,\dots,p-1\}$ 表示一个"$p$ 进制数位"。

**$p$ 进单位**是首位非零（即 $a_0\ne 0$）的 $p$ 进整数。全体 $p$ 进整数通常记作 $\mathbb{Z}_p$。

**$p$ 进数**则定义为如下形式的[形式洛朗级数](https://en.wikipedia.org/wiki/Formal_Laurent_series)：

$$
r=\sum_{i=v}^{\infty}a_ip^i=a_vp^v+a_{v+1}p^{v+1}+a_{v+2}p^{v+2}+a_{v+3}p^{v+3}+\cdots,
$$

其中 $v$ 是（可为负的）整数，每个 $a_i\in\{0,1,\dots,p-1\}$。等价地，$p$ 进数是形如 $\frac{x}{p^k}$ 的任何数，其中 $x$ 是 $p$ 进整数。

使 $r$ 中数位 $a_v$ 首次非零的下标 $v$ 称为 $r$ 的 [$p$ 进赋值](https://en.wikipedia.org/wiki/P-adic_valuation)，记作 $v_p(r)$。若 $r=0$，这样的下标不存在，故约定 $v_p(0)=\infty$。

在此定义下，$p$ 进数的加、减、乘、除与 $p$ 进制数的运算相似，只是"进位"或"借位"从左向右而非从右向左移动。例如在 $\mathbb{Q}_3$ 中：

$$
\begin{array}{lllllllllll}
  &           & & _1        & &           & & _1        & & _1 \\
  & 2\cdot3^0 &+& 0\cdot3^1 &+& 1\cdot3^2 &+& 2\cdot3^3 &+& 1\cdot3^4 &+ \cdots \\
+ & 1\cdot3^0 &+& 1\cdot3^1 &+& 2\cdot3^2 &+& 1\cdot3^3 &+& 0\cdot3^4 &+ \cdots \\\hline
  & 0\cdot3^0 &+& 2\cdot3^1 &+& 0\cdot3^2 &+& 1\cdot3^3 &+& 2\cdot3^4 &+ \cdots
\end{array}
$$

$p$ 进数的除法也可"形式地"通过[形式幂级数的除法](https://en.wikipedia.org/wiki/Formal_power_series#Division)完成，只需留心"进位"。

有了这些运算，$p$ 进数之集构成一个[域](./域（数学）.md)，记作 $\mathbb{Q}_p$。

### 作为等价类

$p$ 进数也可定义为等价类，方式类似于把实数定义为[柯西序列](https://en.wikipedia.org/wiki/Cauchy_sequences)的等价类。其基础是下述引理：

> 每个非零有理数 $r$ 都可写成 $r=p^v\frac{m}{n}$，其中 $v,m,n$ 为整数，且 $m,n$ 都不被 $p$ 整除。

指数 $v$ 由 $r$ 唯一确定，称为 $r$ 的 **$p$ 进赋值**，记作 $v_p(r)$。该引理的证明直接来自[算术基本定理](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic)。

**$p$ 进级数**是如下形式的[形式洛朗级数](https://en.wikipedia.org/wiki/Formal_Laurent_series)：

$$
\sum_{i=v}^{\infty}r_ip^i,
$$

其中 $v$ 是（可为负的）整数，$r_i$ 是零或具有非负赋值的有理数（即 $r_i$ 的分母不被 $p$ 整除）。

每个有理数都可看作只有一个非零项的 $p$ 进级数，即其形如 $p^k\frac{m}{n}$（$m,n$ 皆与 $p$ [互质](./互质.md)）的分解。

两个 $p$ 进级数 $\sum_{i=v}^\infty r_ip^i$ 与 $\sum_{i=w}^\infty s_ip^i$ 称为*等价*，若存在整数 $N$，使对每个整数 $n>N$，有理数

$$
\sum_{i=v}^{n}r_ip^i-\sum_{i=w}^{n}s_ip^i
$$

为零或具有大于 $n$ 的 $p$ 进赋值。

$p$ 进级数 $\sum_{i=v}^\infty a_ip^i$ 称为*标准化的*，若所有 $a_i$ 都是满足 $0\le a_i<p$ 的整数且 $a_v>0$，或所有 $a_i$ 都为零；后者称为*零级数*。

每个 $p$ 进级数恰等价于一个标准化级数。该标准化级数可通过一串（保持等价的）变换得到，详见下文"$p$ 进级数的标准化"。

换言之，$p$ 进级数的等价是一个[等价关系](https://en.wikipedia.org/wiki/Equivalence_relation)，每个[等价类](https://en.wikipedia.org/wiki/Equivalence_class)恰含一个标准化 $p$ 进级数。

级数的通常运算（加、减、乘、除）与 $p$ 进级数的等价相容。即若以 $\sim$ 表示等价，$S,T,U$ 为非零 $p$ 进级数且 $S\sim T$，则

$$
S\pm U\sim T\pm U,\qquad SU\sim TU,\qquad 1/S\sim 1/T .
$$

于是**$p$ 进数**定义为 $p$ 进级数的*等价类*。

标准化的唯一性使任何 $p$ 进数都可由相应的标准化 $p$ 进级数唯一表示。级数等价与运算的相容性几乎立即给出 $p$ 进数的基本性质：

* $p$ 进数的*加法*、*乘法*与[乘法逆元](https://en.wikipedia.org/wiki/Multiplicative_inverse)按[形式幂级数](https://en.wikipedia.org/wiki/Formal_power_series)的方式定义，再对结果作标准化。
* 有了这些运算，$p$ 进数构成一个[域](./域（数学）.md)，它是有理数的[扩域](https://en.wikipedia.org/wiki/Extension_field)。
* 非零 $p$ 进数 $x$ 的*赋值*（常记 $v_p(x)$）是相应标准化级数首个非零项中 $p$ 的指数；零的赋值为 $v_p(0)=+\infty$。
* 非零 $p$ 进数 $x$ 的 *$p$ 进绝对值*为 $|x|_p=p^{-v(x)}$；零 $p$ 进数有 $|0|_p=0$。

#### $p$ 进级数的标准化

从级数 $\sum_{i=v}^\infty r_ip^i$ 出发，我们希望得到一个等价级数，使其首个系数 $r_v$ 的 $p$ 进赋值为零。为此考虑首个非零的 $r_i$。若其 $p$ 进赋值为零，则只需把 $v$ 改成 $i$，即从 $i$ 开始求和。否则 $r_i$ 的 $p$ 进赋值为 $j>0$，且 $r_i=p^js_i$，其中 $s_i$ 的赋值为零；于是把 $r_i$ 改为 $0$、把 $r_{i+j}$ 改为 $r_{i+j}+s_i$ 便得到一个等价级数。迭代此过程，最终（可能经无穷多步）得到一个等价级数，它或为零级数，或满足首个系数 $r_v$ 的赋值为零。

此后，若级数尚未标准化，考虑首个非零且不在区间 $[0,p-1]$ 内的整数 $r_i$。由 [Bézout 引理](https://en.wikipedia.org/wiki/B%C3%A9zout%27s_lemma)把它写成 $r_i=a_i+ps_i$，其中 $a_i\in[0,p-1]$、$s_i$ 具有非负赋值。于是把 $r_i$ 换成 $a_i$、把 $s_i$ 加到 $r_{i+1}$ 上，得到等价级数。迭代此过程（可能无穷多次）最终给出所需的标准化 $p$ 进级数。

### 其它等价定义

其它等价定义分别使用[离散赋值环](https://en.wikipedia.org/wiki/Discrete_valuation_ring)的[完备化](https://en.wikipedia.org/wiki/Completion_of_a_ring)（见下文"$p$ 进整数"）、[度量空间的完备化](https://en.wikipedia.org/wiki/Completion_of_a_metric_space)（见"拓扑性质"）或[反向极限](https://en.wikipedia.org/wiki/Inverse_limit)（见"模性质"）。

$p$ 进数可定义为*标准化的 $p$ 进级数*。由于常用其它等价定义，人们常说标准化的 $p$ 进级数*表示*一个 $p$ 进数，而不说它*就是* $p$ 进数。

也可说任何 $p$ 进级数都表示一个 $p$ 进数，因为每个 $p$ 进级数都等价于唯一的标准化 $p$ 进级数。这对定义 $p$ 进数的运算（加、减、乘、除）很有用：运算结果等于对级数作相应运算后再标准化。由于级数运算与等价相容，这良定义了 $p$ 进数上的运算。

有了这些运算，$p$ 进数构成一个[域](./域（数学）.md)，称为 **$p$ 进数域**，记作 $\mathbb{Q}_p$ 或 $\mathbf{Q}_p$。存在唯一的有理数到 $p$ 进数的[域同态](https://en.wikipedia.org/wiki/Field_homomorphism)，把有理数映到其 $p$ 进展开；该同态的[像](https://en.wikipedia.org/wiki/Image_%28mathematics%29)通常与有理数域等同。于是可把 $p$ 进数看作有理数的[扩域](https://en.wikipedia.org/wiki/Extension_field)，把有理数看作 $p$ 进数的[子域](https://en.wikipedia.org/wiki/Subfield_%28mathematics%29)。

非零 $p$ 进数 $x$ 的*赋值*（常记 $v_p(x)$）是表示 $x$ 的任何 $p$ 进级数首个非零项中 $p$ 的指数。约定 $v_p(0)=\infty$。该赋值是[离散赋值](https://en.wikipedia.org/wiki/Discrete_valuation)；它在有理数上的限制就是 $\mathbb{Q}$ 的 $p$ 进赋值，即把有理数分解为 $\frac{n}{d}p^v$（$n,d$ 皆与 $p$ [互质](./互质.md)）时的指数 $v$。

## 记号

$p$ 进展开的书写惯例有若干种。以上各节用的是 $p$ 的[幂](https://en.wikipedia.org/wiki/Exponentiation)自右向左递增的记号。在这种右到左记号下，$\frac{1}{5}$ 的 $3$ 进展开写作

$$
\frac15=\dots 121012102_3 .
$$

在此记号下作算术时，数位向*左*[进位](https://en.wikipedia.org/wiki/Carry_%28arithmetic%29)。也可把 $p$ 进展开写成 $p$ 的幂自左向右递增、数位向右进位的形式。在这种左到右记号下，$\frac{1}{5}$ 的 $3$ 进展开为

$$
\frac15=2.01210121\dots{}_3\quad\text{或}\quad \frac{1}{15}=20.1210121\dots{}_3 .
$$

$p$ 进展开也可用[其它数位集](https://en.wikipedia.org/wiki/Signed-digit_representation)代替 $\{0,1,\dots,p-1\}$。例如 $\frac{1}{5}$ 的 $3$ 进展开可用[平衡三进制](https://en.wikipedia.org/wiki/Balanced_ternary)数位 $\{1,0,\bar 1\}$（其中 $\bar 1$ 表示负一）写作

$$
\frac15=\dots\underline{1}11\underline{11}11\underline{11}11\underline{1}_{\text{3}} .
$$

事实上，任何 $p$ 个模 $p$ 互不相同的[剩余类](https://en.wikipedia.org/wiki/Residue_class)中的整数都可用作 $p$ 进数位；数论中有时用 [Teichmüller 代表元](https://en.wikipedia.org/wiki/Witt_vector#Motivation)作数位。

**引号记号**是 [Eric Hehner](https://en.wikipedia.org/wiki/Eric_Hehner) 与 [Nigel Horspool](https://en.wikipedia.org/wiki/Nigel_Horspool) 于 1979 年为在计算机上实现这类数的（精确）算术而提出的有理数 $p$ 进展开展示的变体。它可作为表示具有无限循环数位的有理数的一种紧凑方式：引号（'）用来分隔循环部分与非循环部分。

$$
\frac15=1210\,'2_3
$$

## 有理数的 $p$ 进展开

正[有理数](./有理数.md) $r$ 的[十进制展开](https://en.wikipedia.org/wiki/Decimal_expansion)是把它表示为[级数](https://en.wikipedia.org/wiki/Series_%28mathematics%29)

$$
r=\sum_{i=k}^{\infty}a_i10^{-i},
$$

其中 $k$ 为整数，每个 $a_i$ 是满足 $0\le a_i<10$ 的[整数](https://en.wikipedia.org/wiki/Integer)。该展开可由分子对分母的[长除法](https://en.wikipedia.org/wiki/Long_division)算出，其依据是下述定理：若 $r=\frac{n}{d}$ 满足 $0\le r<1$，则存在整数 $a$（$0\le a<10$）与 $r'$（$0\le r'<1$）使 $10r=a+r'$。反复把该结果用于余数 $r'$（它在迭代中扮演原有理数 $r$ 的角色）即得十进制展开。

有理数的 $p$ *进展开*可类似计算，只是除法步不同。设有非负赋值的有理数 $r=\frac{n}{d}$（即 $d$ 不被 $p$ 整除），除法步是把 $r$ 写成

$$
r=a+p\,r',
$$

其中 $a$ 是满足 $0\le a<p$ 的整数，$r'$ 具有非负赋值。

整数 $a$ 可作为[模乘法逆元](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse)算出：$a=nd^{-1}\bmod p$。因此把 $r$ 写成这种形式总是可能的，且表示唯一。

有理数的 $p$ 进展开最终是[周期的](https://en.wikipedia.org/wiki/Periodic_function)。[反之](https://en.wikipedia.org/wiki/Converse_%28logic%29)，级数 $\sum_{i=k}^\infty a_ip^i$（$0\le a_i<p$）对 $p$ 进绝对值收敛到有理数[当且仅当](https://en.wikipedia.org/wiki/If_and_only_if)它最终周期；此时该级数就是那个有理数的 $p$ 进展开。其[证明](https://en.wikipedia.org/wiki/Mathematical_proof)类似于[循环小数](https://en.wikipedia.org/wiki/Repeating_decimal)的相应结论。

### 例子

计算 $\frac{1}{3}$ 的 $5$ 进展开。先写 $\frac13=2+5\cdot\frac{-1}{3}$，故第一步取 $a=2$：

$$
\frac13=2+5^1\cdot\left(\frac{-1}{3}\right).
$$

下一步把"余数" $\frac{-1}{3}$ 写成 $\frac{-1}{3}=3+5\cdot\frac{-2}{3}$，故取 $a=3$：

$$
\frac13=2+3\cdot 5^1+5^2\cdot\left(\frac{-2}{3}\right).
$$

再把"余数" $\frac{-2}{3}$ 写成 $\frac{-2}{3}=1+5\cdot\frac{-1}{3}$，故取 $a=1$：

$$
\frac13=2+3\cdot 5^1+1\cdot 5^2+5^3\cdot\left(\frac{-1}{3}\right).
$$

注意又得到"余数" $\frac{-1}{3}$，说明从此开始数位只能循环：

$$
\frac13=2+3\cdot 5^1+1\cdot 5^2+3\cdot 5^3+1\cdot 5^4+3\cdot 5^5+1\cdot 5^6+\cdots
$$

用标准的 $5$ 进记号写作

$$
\frac13=\dots 1313132_5,
$$

[省略号](https://en.wikipedia.org/wiki/Ellipsis)在左侧。

## $p$ 进整数

**$p$ 进整数**就是赋值为非负的 $p$ 进数。

$p$ 进整数可表示为对每个整数 $e$ 的剩余 $x_e \bmod p^e$ 组成的序列

$$
x=(x_1 \bmod p,\ x_2 \bmod p^2,\ x_3 \bmod p^3,\ \ldots),
$$

并满足相容关系 $x_i\equiv x_j\pmod{p^i}$（$i<j$）。

每个[整数](https://en.wikipedia.org/wiki/Integer)都是 $p$ 进整数（包括零，因为 $0<\infty$）。形如 $\frac{n}{d}p^k$（$d$ 与 $p$ [互质](./互质.md)、$k\ge 0$）的有理数也是 $p$ 进整数（因为 $d$ 对每个 $e$ 都有模 $p^e$ 的逆）。

$p$ 进整数构成一个[交换环](https://en.wikipedia.org/wiki/Commutative_ring)，记作 $\mathbb{Z}_p$ 或 $\mathbf{Z}_p$，具有下列性质：

* 它是[整环](https://en.wikipedia.org/wiki/Integral_domain)，因为它是域的子环，也因为两个非零 $p$ 进级数之积的级数表示的首项是二者首项之积。
* $\mathbb{Z}_p$ 的[单位](https://en.wikipedia.org/wiki/Unit_%28ring_theory%29)（可逆元）是赋值为零的 $p$ 进数。
* 它是[主理想整环](https://en.wikipedia.org/wiki/Principal_ideal_domain)，每个[理想](https://en.wikipedia.org/wiki/Ideal_%28ring_theory%29)由 $p$ 的某个幂生成。
* 它是 [Krull 维数](https://en.wikipedia.org/wiki/Krull_dimension)为 $1$ 的[局部环](https://en.wikipedia.org/wiki/Local_ring)，其唯一的[素理想](https://en.wikipedia.org/wiki/Prime_ideal)是零理想与由 $p$ 生成的理想（唯一的[极大理想](https://en.wikipedia.org/wiki/Maximal_ideal)）。
* 它是[离散赋值环](https://en.wikipedia.org/wiki/Discrete_valuation_ring)，这可从前述性质推出。
* 它是局部环 $\mathbb{Z}_{(p)}=\bigl\{\frac{n}{d}\bigm| n,d\in\mathbb{Z},\,d\notin p\mathbb{Z}\bigr\}$ 的[完备化](https://en.wikipedia.org/wiki/Completion_of_a_ring)，而 $\mathbb{Z}_{(p)}$ 是 $\mathbb{Z}$ 在素理想 $p\mathbb{Z}$ 处的[局部化](https://en.wikipedia.org/wiki/Localization_%28commutative_algebra%29)。

最后一条性质给出了与上述等价的 $p$ 进数定义：$p$ 进数域是整数在由 $p$ 生成的素理想处局部化的完备化的[分式域](https://en.wikipedia.org/wiki/Field_of_fractions)。

## 拓扑性质

$p$ 进赋值使我们可在 $p$ 进数上定义[绝对值](https://en.wikipedia.org/wiki/Absolute_value_%28algebra%29)：非零 $p$ 进数 $x$ 的 $p$ 进绝对值为

$$
|x|_p=p^{-v_p(x)},
$$

其中 $v_p(x)$ 是 $x$ 的 $p$ 进赋值。零的 $p$ 进绝对值为 $|0|_p=0$。该绝对值满足[强三角不等式](https://en.wikipedia.org/wiki/Strong_triangle_inequality)，因为对一切 $x,y$：

* $|x|_p=0$ 当且仅当 $x=0$；
* $|x|_p\cdot|y|_p=|xy|_p$；
* $|x+y|_p\le\max\{|x|_p,|y|_p\}\le|x|_p+|y|_p$。

此外，若 $|x|_p\ne|y|_p$，则 $|x+y|_p=\max\bigl(|x|_p,|y|_p\bigr)$。

这使 $p$ 进数成为[度量空间](https://en.wikipedia.org/wiki/Metric_space)，甚至是[超度量空间](https://en.wikipedia.org/wiki/Ultrametric_space)，其 $p$ 进距离定义为

$$
d_p(x,y)=|x-y|_p .
$$

作为度量空间，$p$ 进数构成赋以 $p$ 进绝对值的有理数的[完备化](https://en.wikipedia.org/wiki/Completion_%28metric_space%29)，这给出了定义 $p$ 进数的又一途径。

由于度量来自[离散赋值](https://en.wikipedia.org/wiki/Discrete_valuation)，每个[开球](https://en.wikipedia.org/wiki/Open_ball)同时也是[闭球](https://en.wikipedia.org/wiki/Closed_ball)。更精确地，开球 $B_r(x)=\{y\mid d_p(x,y)<r\}$ 等于闭球 $B_{p^{-v}}[x]=\{y\mid d_p(x,y)\le p^{-v}\}$，其中 $v$ 是使 $p^{-v}<r$ 的最小整数；类似地 $B_r[x]=B_{p^{-w}}(x)$，其中 $w$ 是使 $p^{-w}>r$ 的最大整数。

这意味着 $p$ 进数 $\mathbb{Q}_p$ 构成[局部紧空间](https://en.wikipedia.org/wiki/Locally_compact_space)（[局部紧域](https://en.wikipedia.org/wiki/Locally_compact_field)），而 $p$ 进整数 $\mathbb{Z}_p$——即球 $B_1[0]=B_p(0)$——构成[紧空间](https://en.wikipedia.org/wiki/Compact_space)。

$2$ 进整数空间 $\mathbb{Z}_2$ [同胚](https://en.wikipedia.org/wiki/Homeomorphic)于 [Cantor 集](https://en.wikipedia.org/wiki/Cantor_set) $\mathcal{C}$。这可从连续一一映射 $\psi:\mathbb{Z}_2\to\mathcal{C}$ 看出：

$$
\psi:\ a_0+a_12+a_22^2+a_32^3+\cdots\ \longmapsto\ \frac{2a_0}{3}+\frac{2a_1}{3^2}+\frac{2a_2}{3^3}+\frac{2a_3}{3^4}+\cdots
$$

而且对任何 $p$，$\mathbb{Z}_p$ 都同胚于 $\mathbb{Z}_2$，从而也同胚于 Cantor 集。

$p$ 进整数群的 [Pontryagin 对偶](https://en.wikipedia.org/wiki/Pontryagin_dual)是 [Prüfer $p$ 群](https://en.wikipedia.org/wiki/Pr%C3%BCfer_group) $\mathbb{Z}(p^\infty)$，而 Prüfer $p$ 群的对偶是 $p$ 进整数群。

## 模性质

[商环](https://en.wikipedia.org/wiki/Quotient_ring) $\mathbb{Z}_p/p^n\mathbb{Z}_p$ 可与[模](https://en.wikipedia.org/wiki/Modular_arithmetic) $p^n$ 的整数[环](https://en.wikipedia.org/wiki/Ring_%28mathematics%29) $\mathbb{Z}/p^n\mathbb{Z}$ 等同。这可由下述观察说明：每个 $p$ 进整数（用其标准化 $p$ 进级数表示）都与其[部分和](https://en.wikipedia.org/wiki/Partial_sum) $\sum_{i=0}^{n-1}a_ip^i$ 模 $p^n$ 同余，而该部分和是 $[0,p^n-1]$ 中的整数。直接验证可知这定义了从 $\mathbb{Z}_p/p^n\mathbb{Z}_p$ 到 $\mathbb{Z}/p^n\mathbb{Z}$ 的[环同构](https://en.wikipedia.org/wiki/Ring_isomorphism)。

环 $\mathbb{Z}_p/p^n\mathbb{Z}_p$ 的[反向极限](https://en.wikipedia.org/wiki/Inverse_limit)定义为由序列 $a_0,a_1,\ldots$ 构成的环，其中 $a_i\in\mathbb{Z}/p^i\mathbb{Z}$ 且对每个 $i$ 有 $a_i\equiv a_{i+1}\pmod{p^i}$。

把标准化 $p$ 进级数映到其部分和序列的映射，是从 $\mathbb{Z}_p$ 到诸 $\mathbb{Z}_p/p^n\mathbb{Z}_p$ 反向极限的环同构。这给出定义 $p$ 进整数的另一途径（在同构意义下）。

这种 $p$ 进整数的定义对实际计算特别有用，因为它允许通过逐次逼近来构造 $p$ 进整数。

例如，为计算某整数的 $p$ 进（乘法）逆，可从模 $p$ 的逆出发用[牛顿法](https://en.wikipedia.org/wiki/Newton%27s_method)：每一步牛顿迭代由模 $p^n$ 的逆算出模 $p^{n^2}$ 的逆。

同一方法可用于计算模 $p$ 为[二次剩余](./二次剩余.md)的整数的 $p$ 进[平方根](https://en.wikipedia.org/wiki/Square_root)。这似乎是已知最快的判定大整数是否为平方数的方法：只需检验给定整数是否为在 $\mathbb{Z}_p/p^n\mathbb{Z}_p$ 中求得之值的平方。用牛顿法求平方根要求 $p^n$ 大于给定整数的两倍，这很快就能满足。

[Hensel 提升](https://en.wikipedia.org/wiki/Hensel_lifting)是类似的方法，可把整系数多项式模 $p$ 的分解"提升"为模 $p^n$（$n$ 很大）的分解，常用于[多项式分解](https://en.wikipedia.org/wiki/Polynomial_factorization)算法。

## 基数

$\mathbb{Z}_p$ 与 $\mathbb{Q}_p$ 都[不可数](https://en.wikipedia.org/wiki/Uncountable_set)，且具有[连续统的基数](https://en.wikipedia.org/wiki/Cardinality_of_the_continuum)。对 $\mathbb{Z}_p$，这来自 $p$ 进表示，它给出 $\mathbb{Z}_p$ 到[幂集](https://en.wikipedia.org/wiki/Power_set) $\{0,\ldots,p-1\}^{\mathbb{N}}$ 的一个[双射](https://en.wikipedia.org/wiki/Bijection)。对 $\mathbb{Q}_p$，这来自它可表示为[可数无穷](https://en.wikipedia.org/wiki/Countably_infinite)多个 $\mathbb{Z}_p$ 拷贝的[并](https://en.wikipedia.org/wiki/Union_%28set_theory%29)：

$$
\mathbb{Q}_p=\bigcup_{i=0}^{\infty}\frac{1}{p^i}\mathbb{Z}_p .
$$

## 代数闭包

域 $\mathbb{Q}_p$ 包含 $\mathbb{Q}$，[特征](https://en.wikipedia.org/wiki/Characteristic_%28algebra%29)为 $0$。

由于 $0$ 可写成平方和，$\mathbb{Q}_p$ 不能成为[有序域](https://en.wikipedia.org/wiki/Ordered_field#Orderability_of_fields)。

[实数](./实数.md)域 $\mathbb{R}$ 只有一个真[代数扩张](https://en.wikipedia.org/wiki/Algebraic_extension)：[复数](./复数（数学）.md) $\mathbb{C}$。也就是说，这个[二次扩张](https://en.wikipedia.org/wiki/Quadratic_extension)已经是[代数闭](https://en.wikipedia.org/wiki/Algebraically_closed_field)的。相比之下，$\mathbb{Q}_p$ 的[代数闭包](https://en.wikipedia.org/wiki/Algebraic_closure) $\overline{\mathbb{Q}_p}$ 具有无穷次数，即 $\mathbb{Q}_p$ 有无穷多个互不等价的代数扩张。与实数情形另一处不同：虽然 $p$ 进赋值到 $\overline{\mathbb{Q}_p}$ 的延拓唯一，但后者（在度量意义下）并不完备。

它的（度量）完备化记作 $\mathbb{C}_p$ 或 $\Omega_p$，有时类比复数而称为**复 $p$ 进数**。域 $\mathbb{C}_p$ 是代数闭的。但与 $\mathbb{C}$ 不同，该域不是[局部紧](https://en.wikipedia.org/wiki/Locally_compact)的。

域 $\mathbb{C}_p$ 与 $\mathbb{C}$ 同构，故可把 $\mathbb{C}_p$ 看作赋以奇特度量的 $\mathbb{C}$。这种域同构的存在性证明依赖于[选择公理](https://en.wikipedia.org/wiki/Axiom_of_choice)，且不给出该同构的显式例子（即它不是[构造性](https://en.wikipedia.org/wiki/Constructive_proof)的）。

若 $K$ 是 $\mathbb{Q}_p$ 的任何有限 [Galois 扩张](https://en.wikipedia.org/wiki/Galois_extension)，则[伽罗瓦群](https://en.wikipedia.org/wiki/Galois_group) $\operatorname{Gal}(K/\mathbb{Q}_p)$ 是[可解群](https://en.wikipedia.org/wiki/Solvable_group)。于是[绝对伽罗瓦群](https://en.wikipedia.org/wiki/Absolute_Galois_group) $\operatorname{Gal}\bigl(\overline{\mathbb{Q}_p}/\mathbb{Q}_p\bigr)$ 是[预可解](https://en.wikipedia.org/wiki/Prosolvable)的。

## 乘法群

单位群 $\mathbb{Z}_p^\times$ 含于乘法群 $\mathbb{Q}_p^\times=\mathbb{Q}_p-\{0\}$ 中，二者有相同的[挠子群](https://en.wikipedia.org/wiki/Torsion_subgroup)（有限阶元素构成的子群）。Hensel 引理蕴涵 $\mathbb{Z}_p^\times$ 的挠子群满射到 $\mathbb{F}_p^\times$，其核在 $p>2$ 时为 $\{1\}$、在 $p=2$ 时为 $\{\pm 1\}$。特别地，$\mathbb{Q}_p^\times$ 的挠子群在 $p>2$ 时为 $p-1$ 阶循环群，在 $p=2$ 时等于 $\{\pm 1\}$。因此对 $n>2$，域 $\mathbb{Q}_p$ 含第 $n$ 个[分圆域](./分圆域.md)当且仅当 $n\mid p-1$。

给定[自然数](./自然数.md) $k$，记 $\mathbb{Q}_p^{\times k}$ 为 $\mathbb{Q}_p^\times$ 中元素的 $k$ 次幂构成的群，则指数 $(\mathbb{Q}_p^\times:\mathbb{Q}_p^{\times k})$ 有限。

## 局部–整体原理

[Helmut Hasse](https://en.wikipedia.org/wiki/Helmut_Hasse) 的[局部–整体原理](https://en.wikipedia.org/wiki/Hasse_principle)对某方程成立，指该方程在有理数上可解[当且仅当](https://en.wikipedia.org/wiki/If_and_only_if)它在实数上以及在每个素数 $p$ 的 $p$ 进数上都可解。例如该原理对[二次型](https://en.wikipedia.org/wiki/Quadratic_form)给出的方程成立，但对多变量的高次多项式不成立。

## 应用

$p$ 进数出现在数学的若干领域以及物理学中。

### 分析

与分别研究实数和复数上函数的经典[实分析](https://en.wikipedia.org/wiki/Real_analysis)和[复分析](./复分析.md)类似，**$p$ 进分析**研究 $p$ 进数上的函数。$p$ 进数上复值数值函数的理论属于[局部紧群](https://en.wikipedia.org/wiki/Locally_compact_group)理论（[抽象调和分析](https://en.wikipedia.org/wiki/Abstract_harmonic_analysis)）的一部分。$p$ 进分析通常取的含义是：感兴趣空间上 $p$ 进值函数的理论。

$p$ 进分析的应用主要在数论中，在[丢番图几何](https://en.wikipedia.org/wiki/Diophantine_geometry)与[丢番图逼近](https://en.wikipedia.org/wiki/Diophantine_approximation)中有重要地位。某些应用还需要发展 $p$ 进[泛函分析](https://en.wikipedia.org/wiki/Functional_analysis)与[谱理论](https://en.wikipedia.org/wiki/Spectral_theory)。在许多方面 $p$ 进分析不如[经典分析](https://en.wikipedia.org/wiki/Classical_analysis)精细，因为[超度量不等式](https://en.wikipedia.org/wiki/Ultrametric_inequality)意味着例如 $p$ 进数[无穷级数](https://en.wikipedia.org/wiki/Infinite_series)的收敛判定要简单得多。$p$ 进域上的[拓扑向量空间](https://en.wikipedia.org/wiki/Topological_vector_space)表现出独特特征；例如与[凸性](https://en.wikipedia.org/wiki/Convex_set)及 [Hahn–Banach 定理](https://en.wikipedia.org/wiki/Hahn%E2%80%93Banach_theorem)相关的方面都有所不同。

$p$ 进分析的两个重要概念是 [Mahler 定理](https://en.wikipedia.org/wiki/Mahler%27s_theorem)（用多项式刻画每个连续 $p$ 进函数）与 [Volkenborn 积分](https://en.wikipedia.org/wiki/Volkenborn_integral)（为 $p$ 进函数提供一种[积分](https://en.wikipedia.org/wiki/Integral)方法）。

### Hodge 理论

**$p$ 进 Hodge 理论**提供了对特征 $0$ 且剩余特征为 $p$ 的[局部域](https://en.wikipedia.org/wiki/Local_field)（如 $\mathbb{Q}_p$）的 [$p$ 进 Galois 表示](https://en.wikipedia.org/wiki/Galois_representation)进行分类与研究的方法。该理论肇始于 [Jean-Pierre Serre](https://en.wikipedia.org/wiki/Jean-Pierre_Serre) 与 [John Tate](https://en.wikipedia.org/wiki/John_Tate_%28mathematician%29) 对[阿贝尔簇](https://en.wikipedia.org/wiki/Abelian_variety)的 [Tate 模](https://en.wikipedia.org/wiki/Tate_module)以及 [Hodge–Tate 表示](https://en.wikipedia.org/wiki/Hodge%E2%80%93Tate_representation)概念的研究。Hodge–Tate 表示与 $p$ 进[上同调](https://en.wikipedia.org/wiki/Cohomology)理论的某些分解相关（类比于 [Hodge 分解](https://en.wikipedia.org/wiki/Hodge_decomposition)），"$p$ 进 Hodge 理论"之名由此而来。后续发展受到由[簇](https://en.wikipedia.org/wiki/Algebraic_variety)的[étale 上同调](https://en.wikipedia.org/wiki/%C3%89tale_cohomology)产生的 $p$ 进 Galois 表示之性质的启发。[Jean-Marc Fontaine](https://en.wikipedia.org/wiki/Jean-Marc_Fontaine) 引入了该领域的许多基本概念。

### Teichmüller 理论

**$p$ 进 Teichmüller 理论**描述 $p$ 进曲线及其[模空间](https://en.wikipedia.org/wiki/Moduli_spaces)的"单值化"，推广了描述[黎曼面](https://en.wikipedia.org/wiki/Riemann_surfaces)及其模空间[单值化](https://en.wikipedia.org/wiki/Uniformization_theorem)的通常 [Teichmüller 理论](https://en.wikipedia.org/wiki/Teichm%C3%BCller_theory)。它由 [Shinichi Mochizuki](https://en.wikipedia.org/wiki/Shinichi_Mochizuki) 引入并发展。

### 量子物理

**$p$ 进量子力学**是[量子物理](https://en.wikipedia.org/wiki/Quantum_physics)中把实数替换为 $p$ 进数的一系列相关工作。历史上，这一研究受到下述发现的启发：开 [玻色弦](https://en.wikipedia.org/wiki/Bosonic_string)的 [Veneziano 振幅](https://en.wikipedia.org/wiki/Veneziano_amplitude)（用实数上的积分计算）可推广到 $p$ 进数。这一观察开启了 **$p$ 进弦论**的研究。

## 推广与相关概念

实数与 $p$ 进数都是有理数的完备化；也可以类似地完备化其它域，例如一般的[代数数域](./代数数域.md)。下面加以描述。

设 $D$ 是[戴德金整环](https://en.wikipedia.org/wiki/Dedekind_domain)，$E$ 是其[分式域](https://en.wikipedia.org/wiki/Field_of_fractions)。取 $D$ 的一个非零[素理想](https://en.wikipedia.org/wiki/Prime_ideal) $P$。若 $x$ 是 $E$ 的非零元，则 $xD$ 是[分式理想](https://en.wikipedia.org/wiki/Fractional_ideal)，可唯一分解为 $D$ 的非零素理想的正负幂之积。因此把该分解中 $P$ 的指数记作 $\operatorname{ord}_P(x)$，就得到一个良定义的离散赋值；对任何大于 $1$ 的数 $c$，可令

$$
|x|_P=c^{-\operatorname{ord}_P(x)} .
$$

关于该绝对值 $|\cdot|_P$ 完备化得到域 $E_P$，即 $p$ 进数域在这一情境下的恰当推广。选择 $c$ 不影响完备化（不同选择给出相同的柯西序列概念，从而相同的完备化）。当[剩余域](https://en.wikipedia.org/wiki/Residue_field) $D/P$ 有限时，取 $c$ 为 $D/P$ 的大小较为方便。

例如当 $E$ 是[数域](https://en.wikipedia.org/wiki/Number_field)、$D$ 是其[整数环](https://en.wikipedia.org/wiki/Ring_of_integers)时，[Ostrowski 定理](https://en.wikipedia.org/wiki/Ostrowski%27s_theorem)说 $E$ 上每个非平凡的[非阿基米德绝对值](https://en.wikipedia.org/wiki/Absolute_value_%28algebra%29)都形如某个 $|\cdot|_P$。$E$ 上其余的非平凡绝对值来自 $E$ 到实数或复数的不同嵌入（事实上，非阿基米德绝对值可看作 $E$ 到域 $\mathbb{C}_p'$ 的不同嵌入，从而把数域的全部非平凡绝对值置于同一框架之下）。

当 $E$ 是数域（或更一般地[整体域](https://en.wikipedia.org/wiki/Global_field)）时，常需同时跟踪上述所有完备化，它们被看作编码"局部"信息。这通过[阿代尔环](https://en.wikipedia.org/wiki/Adele_ring)与[伊代尔群](https://en.wikipedia.org/wiki/Idele_group)来实现。

$p$ 进整数可推广为 [$p$ 进螺线管](https://en.wikipedia.org/wiki/Solenoid_%28mathematics%29#p-adic_solenoids) $\mathbb{T}_p$。存在从 $\mathbb{T}_p$ 到[圆群](https://en.wikipedia.org/wiki/Circle_group)的映射，其纤维是 $p$ 进整数 $\mathbb{Z}_p$；这类似于存在从 $\mathbb{R}$ 到圆的映射，其纤维是 $\mathbb{Z}$。

$p$ 进整数还可推广为[有限整环](https://en.wikipedia.org/wiki/Profinite_integers) $\widehat{\mathbb{Z}}$，它可理解为[环的直积](https://en.wikipedia.org/wiki/Direct_product_of_rings)

$$
\widehat{\mathbb{Z}}=\prod_p\mathbb{Z}_p .
$$

$p$ 进整数只推广了模素数幂 $p^k$ 的情形，而有限整环推广了模*所有*自然数 $n$ 的情形。[中国剩余定理](https://en.wikipedia.org/wiki/Chinese_remainder_theorem)同样给出合数基下 $\mathbb{Z}_n$ 的结构：对任何至少有两个不同素因子的 $n$，$n$ 进整数环 $\mathbb{Z}_n$ 同构于 $\prod_{p\mid n}\mathbb{Z}_p$。

## 参见

* [非阿基米德](https://en.wikipedia.org/wiki/Non-Archimedean_%28disambiguation%29)
* [$p$ 进闭域](https://en.wikipedia.org/wiki/P-adically_closed_field)
* [$1+2+4+8+\cdots$](https://en.wikipedia.org/wiki/1_%2B_2_%2B_4_%2B_8_%2B_%E2%8B%AF)
* [$k$ 进记号](https://en.wikipedia.org/wiki/Bijective_numeration)
* [C-极小理论](https://en.wikipedia.org/wiki/C-minimal_theory)
* [补码](https://en.wikipedia.org/wiki/Two%27s_complement)

## 参考文献

* Hensel, Kurt (1897). "Über eine neue Begründung der Theorie der algebraischen Zahlen". *Jahresbericht der Deutschen Mathematiker-Vereinigung* **6**(3), 83–88.
* Gouvêa, Fernando Q. (1997). *p-adic Numbers: An Introduction*. Springer. ISBN 3-540-62911-4.
* Koblitz, Neal (1984). *p-adic Numbers, p-adic Analysis, and Zeta-Functions*. Springer **58**. ISBN 0-387-96017-1.
* Koblitz, Neal (1980). *p-adic analysis: a short course on recent work*. Cambridge University Press **46**. ISBN 0-521-28060-5.
* Robert, Alain M. (2000). *A Course in p-adic Analysis*. Springer. ISBN 0-387-98669-3.
* Cassels, J. W. S. (1986). *Local Fields*. Cambridge University Press **3**. ISBN 0-521-31525-5.
* Koç, Ç. K. (2002). "A Tutorial on $p$-adic Arithmetic".
* Hehner, Eric C. R.; Horspool, R. Nigel (1979). "A new representation of the rational numbers for fast easy arithmetic". *SIAM Journal on Computing* **8**(2), 124–134. doi:[10.1137/0208011](https://doi.org/10.1137/0208011).
* Armacost, D. L.; Armacost, W. L. (1972). "On p-thetic groups". *Pacific Journal of Mathematics* **41**(2), 295–301. doi:[10.2140/pjm.1972.41.295](https://doi.org/10.2140/pjm.1972.41.295).
* Chen, Evan. *An Infinitely Large Napkin*.

## 延伸阅读

* Bachman, George (1964). *Introduction to p-adic Numbers and Valuation Theory*. Academic Press. ISBN 0-12-070268-1.
* Borevich, Z. I.; Shafarevich, I. R. (1986). *Number Theory*. Academic Press **20**. ISBN 978-0-12-117851-2.
* Mahler, Kurt (1981). *p-adic numbers and their functions*. Cambridge University Press **76**. ISBN 0-521-23102-7.
* Steen, Lynn Arthur (1978). *Counterexamples in Topology*. Dover. ISBN 0-486-68735-X.

## 外部链接

* Weisstein, Eric W. [p-adic Number](https://mathworld.wolfram.com/p-adicNumber.html), MathWorld.
* [*p*-adic number](http://www.encyclopediaofmath.org/index.php/P-adic_number)，Springer 在线数学百科全书。
