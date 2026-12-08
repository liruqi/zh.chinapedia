---
title: 大O符号
---

**大 O 符号**（英语：Big O notation）是描述函数**近似规模**的数学记号，由德国数学家[巴赫曼](https://en.wikipedia.org/wiki/Paul_Gustav_Heinrich_Bachmann)（1894）与[兰道](https://en.wikipedia.org/wiki/Edmund_Landau)（1909）提出并推广，因此这一族记号统称 **Bachmann–Landau 记号**。字母 O 取自德语的 *Ordnung*（阶），指"近似阶"。

三处用法值得区分：

* **计算机科学**：用 $O$ 按输入规模的增长速度给算法分类（时间、空间复杂度）；
* **[解析数论](https://en.wikipedia.org/wiki/Analytic_number_theory)**：用 $O$ 表示算术函数增长的界，例如[素数定理](./素数定理.md)的余项 $\pi(x)=\operatorname{Li}(x)+O\!\left(xe^{-a\sqrt{\log x}}\right)$；
* **数学分析**：用 $O$ 表示截断幂级数时的误差量级。

大 O 只给**上界**。与之配套的还有 $o$、$\sim$、$\Omega$、$\Theta$、$\omega$、$\ll$、$\gg$、$\asymp$ 等记号，分别描述不同类型的增长关系。 [^1]

## 定义

设 $f$ 是定义域 $D$ 上的实值或复值函数（待估计者），$g$ 是 $D$ 上的非负实值函数（比较者）。记

$$
f(x)=O\bigl(g(x)\bigr),
$$

意思是：存在正实数 $M$，使

$$
|f(x)|\le M\,g(x)\qquad\text{对一切 }x\in D.
$$

若 $g$ 在 $D$ 上处处为正，等价的说法是比值 $f(x)/g(x)$ 有界。常数 $M$ 称为**隐含常数**，通常不写出——大 O 只保证"存在某个有限的 $M$"，不管它具体是多少。正是这一点让许多解析不等式得以简洁表述。

在正实数或正整数上，还有另一种更常见（尤其在计算机科学中）的用法：

$$
f(x)=O\bigl(g(x)\bigr)\quad\text{当 }x\to\infty,
$$

意思是存在 $x_0$ 与 $M$，使 $|f(x)|\le Mg(x)$ 对所有 $x\ge x_0$ 成立。两种定义在"最终"行为上一致，区别只在于是否允许忽略有限多个点。本站在数论语境下一律采用"$x\to\infty$ 时最终成立"的读法。

## 常见阶

| 记号 | 含义 | 直觉 |
| --- | --- | --- |
| $f=O(g)$ | $\lvert f\rvert\le Mg$（最终） | $f$ 增长不快于 $g$ |
| $f=o(g)$ | $f/g\to0$ | $f$ 比 $g$ 低一阶 |
| $f=\Omega(g)$ | $\lvert f\rvert\ge Mg$（最终） | $f$ 增长不慢于 $g$ |
| $f=\Theta(g)$ | 同时 $O(g)$ 与 $\Omega(g)$ | $f$ 与 $g$ 同阶 |
| $f\sim g$ | $f/g\to1$ | 相对误差趋于零 |
| $f\ll g$ | 同 $f=O(g)$（维诺格拉多夫记号） | 更省笔画 |
| $f\asymp g$ | 同时 $\ll$ 与 $\gg$ | 双边同阶 |

$\Omega$ 有两种互不兼容的用法：数论传统（Hardy–Littlewood）中 $\Omega$ 表示"无穷多次不小于"，计算机科学传统（Knuth）中表示"下界"。读文献时须先看清上下文。

## 运算规则

| 规则 | 表述 |
| --- | --- |
| 乘积 | $O(f)\,O(g)=O(fg)$ |
| 求和 | $O(f)+O(g)=O(\max(f,g))$（$f,g$ 同号时） |
| 常数倍 | $c\,O(f)=O(f)$ |
| 传递 | $f=O(g)$、$g=O(h)$ ⇒ $f=O(h)$ |
| 幂次支配 | 对 $a<b$，$x^a=O(x^b)$（$x\to\infty$） |
| 幂支配对数 | 对任意 $\varepsilon>0$，$(\log x)^k=O(x^{\varepsilon})$ |
| 指数支配幂 | 对任意 $k$，$x^k=O(e^{\varepsilon x})$ |

这些规则的实用价值在于：**大 O 运算可以像代数一样做，但等号不是对称的**。$f=O(g)$ 应读作"$f$ 属于 $O(g)$ 这个函数类"，而不是"$f$ 等于 $O(g)$"。因此 $O(x)=O(x^2)$ 成立，反之不成立。

## 在解析数论中的用法

大 O 在数论中的标准场景是"主项 + 余项"：

$$
\pi(x)=\operatorname{Li}(x)+O\!\left(xe^{-a\sqrt{\log x}}\right),
$$

余项的大小就是[无零点区域](./黎曼猜想.md)宽度的直接翻译。又如[切比雪夫函数](./切比雪夫函数.md)的振荡结论

$$
\psi(x)-x=\Omega_\pm\!\left(\sqrt x\log\log\log x\right),
$$

这里的 $\Omega_\pm$ 表示"无穷多次大于 $+\sqrt x\log\log\log x$ 的常数倍、也无穷多次小于其负常数倍"——正是为了写这一结论，哈代与李特尔伍德才引入了这个记号。

需要警惕的是：大 O 的隐含常数可能极大。$\pi(x)=\operatorname{Li}(x)+O(xe^{-a\sqrt{\log x}})$ 中的 $a$ 若小到 $10^{-6}$，这个界在可计算范围内就毫无用处。因此数论文献里常区分"渐近型结果"与"显式界"：后者会把常数写出来，例如

$$
|\psi(x)-x|<\frac{\sqrt x(\log x)^2}{8\pi}\qquad(x\ge73.2).
$$

## 参见

* [兰道判据](./兰道判据.md)
* [素数定理](./素数定理.md)
* [切比雪夫函数](./切比雪夫函数.md)
* [渐近分析](https://en.wikipedia.org/wiki/Asymptotic_analysis)
* [大 Θ 记号的复杂度分析](https://en.wikipedia.org/wiki/Big_O_notation#Related_asymptotic_notations)

## 参考文献

* Bachmann, P. (1894). *Die Analytische Zahlentheorie*. Teubner.
* Landau, E. (1909). *Handbuch der Lehre von der Verteilung der Primzahlen*. Teubner.
* Knuth, D. E. (1976). *Big Omicron and big Omega and big Theta*. *ACM SIGACT News* **8**(2), 18–24. doi:[10.1145/1008328.1008329](https://doi.org/10.1145/1008328.1008329).
* Hardy, G. H.; Littlewood, J. E. (1914). *Some problems of Diophantine approximation*. *Acta Mathematica* **37**, 193–238.

[^1]: Bachmann 1894 年引入 $O$，Landau 1909 年推广；$o$ 与 $\sim$ 由 Landau 与 Hardy–Littlewood 系统使用。$\ll$ 为维诺格拉多夫记号，与 $O$ 等价。
