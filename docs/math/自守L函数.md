---
title: 自守L函数
---

**自守 L 函数**（英语：automorphic L-function）是一类以复变量 $s$ 为自变量的函数 $L(s,\pi,r)$，它把一个[整体域](https://en.wikipedia.org/wiki/Global_field) $F$ 上[约化群](https://en.wikipedia.org/wiki/Reductive_group) $G$ 的[自守表示](https://en.wikipedia.org/wiki/Automorphic_representation) $\pi$ 与 $G$ 的[朗兰兹对偶群](https://en.wikipedia.org/wiki/Langlands_dual_group) ${}^LG$ 的一个有限维复表示 $r$ 绑在一起。它推广了[狄利克雷特征](https://en.wikipedia.org/wiki/Dirichlet_character)的 [L 级数](./狄利克雷L函数.md)与[模形式](./模形式.md)的[梅林变换](./梅林变换.md)，由[朗兰兹](https://en.wikipedia.org/wiki/Robert_Langlands)引入。 [^1]

Borel、Arthur 与 Gelbart 都写过关于自守 L 函数的综述；它们的设计目标，是把"每个 L 函数都应满足的解析性质"写成一组**可陈述的公理**。

## 期望的性质

自守 L 函数被设计成具有以下性质（部分已证、部分仍是猜想）：

**欧拉乘积**。$L(s,\pi,r)$ 应是各局部 L 函数在 $F$ 的全部位 $v$ 上的乘积：

$$
L(s,\pi,r)=\prod_{v}L(s,\pi_v,r_v),
$$

其中 $\pi=\otimes_v\pi_v$ 是局部表示的张量积。

**解析延拓与函数方程**。它应可延拓为全复平面上的[亚纯函数](https://en.wikipedia.org/wiki/Meromorphic_function)，并满足

$$
L(s,\pi,r)=\epsilon(s,\pi,r)\,L(1-s,\pi,r^{\vee}),
$$

其中 $\epsilon(s,\pi,r)$ 是局部常数之积

$$
\epsilon(s,\pi,r)=\prod_v\epsilon(s,\pi_v,r_v,\psi_v),
$$

除有限多个 $v$ 外每个因子都为 $1$。$r^\vee$ 是 $r$ 的对偶表示。

这两条性质合起来，正是 Iwaniec–Kowalski 公理中"伽马因子 + 导子 + 根数 + 函数方程"的表示论版本（见 [L 函数](./L函数.md)）。

## 一般线性群

[Godement–Jacquet](https://en.wikipedia.org/wiki/Roger_Godement)（1972）对一般线性群 $GL_n$、取 $r$ 为标准表示，构造了**标准 L 函数**，并用[泰特论文](https://en.wikipedia.org/wiki/Tate%27s_thesis)方法的推广验证了解析延拓与函数方程。

朗兰兹纲领中无处不在的是 $GL_n$ 表示的 [Rankin–Selberg](https://en.wikipedia.org/wiki/Rankin%E2%80%93Selberg_method) 乘积；由此得到的 Rankin–Selberg L 函数满足一系列解析性质，其函数方程最早由 [Langlands–Shahidi 方法](https://en.wikipedia.org/wiki/Langlands%E2%80%93Shahidi_method)证明。

一般地，**[朗兰兹函子性](https://en.wikipedia.org/wiki/Langlands_functoriality)**猜想蕴含：连通约化群的自守 L 函数都等于若干 $GL_n$ 自守 L 函数的乘积。因此函子性一旦证明，自守 L 函数的解析性质就整体归约到一般线性群的情形——这也解释了为什么 $GL_n$ 是整个纲领的技术核心。

## 与其它 L 函数的关系

| 自守 L 函数 | 对应的经典对象 |
| --- | --- |
| $GL_1$、$r=$ 标准表示 | [狄利克雷 L 函数](./狄利克雷L函数.md)（$\mathbb{Q}$ 上）；Hecke L 函数（一般数域） |
| $GL_2$、全纯模形式 | 模形式的 L 函数，局部因子 $1-a_p p^{-s}+p^{1-2s}$ |
| $GL_2$、Maass 形式 | Maass 形式的 L 函数 |
| $GL_n$ 自守表示 | 标准 L 函数（Godement–Jacquet） |
| $GL_2\times GL_2$ | Rankin–Selberg L 函数 |

[大黎曼猜想](./大黎曼猜想.md)说的正是"所有自守 L 函数的非平凡零点都在临界线上"。这条猜想之所以被称为"大"，是因为它的对象涵盖了上述全部情形，而经典黎曼猜想只是 $GL_1/\mathbb{Q}$ 这一个特例。

## 参见

* [L函数](./L函数.md)
* [大黎曼猜想](./大黎曼猜想.md)
* [朗兰兹纲领](./朗兰兹纲领.md)
* [模形式](./模形式.md)
* [狄利克雷L函数](./狄利克雷L函数.md)
* [自守形式](https://en.wikipedia.org/wiki/Automorphic_form)

## 参考文献

* Borel, A. (1979). *Automorphic L-functions*. In *Automorphic Forms, Representations and L-functions*, Proc. Sympos. Pure Math. **33**, Part 2, 27–61. AMS. ISBN 978-0-8218-1437-6.
* Arthur, J.; Gelbart, S. (1991). *Lectures on automorphic L-functions*. In *L-functions and Arithmetic (Durham, 1989)*, LMS Lecture Note Series **153**, 1–59. Cambridge University Press.
* Godement, R.; Jacquet, H. (1972). *Zeta Functions of Simple Algebras*. Lecture Notes in Mathematics **260**. Springer. doi:[10.1007/BFb0070263](https://doi.org/10.1007/BFb0070263).
* Gelbart, S.; Shahidi, F. (1988). *Analytic Number Theory*. AMS. ISBN 978-0-8218-1523-6.

[^1]: 术语见 Borel (1979) 与 Arthur–Gelbart (1991) 的综述；朗兰兹的原始构想见其 1967 年信件与 1970 年收于 *Lectures in Modern Analysis and Applications* 的文章。
