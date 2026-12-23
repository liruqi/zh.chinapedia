---
title: 族目录一：数论
sidebar_position: 3
tags: [AI数学, OpenAI, 数论, 手稿目录]
---

# 族目录一：数论

共 36 族（编号 001–031、382–386）。编号沿用 `overview.pdf` 的编目顺序，不代表排名。每族先给中译结论，再列该族所辖手稿（中译名附英文原名，便于与仓库对读）。

## 001 · Milne 有理性猜想

证明 $\mathbb{Q}$ 上具有好归约的阿贝尔簇的 Milne 有理性猜想：特化的 [Hodge 类](https://en.wikipedia.org/wiki/Hodge_structure)与互补除子类的乘积作有理配对，且与所选上同调理论无关。结合结果 032，对每个剩余特征 $p$，每个特化 Hodge 类都由单一的具有有理系数的[代数闭链](https://en.wikipedia.org/wiki/Algebraic_cycle)在所有「与 $p$ 互素的」实现与晶体上同调中同时表示。

*手稿*：Milne's rationality conjecture for abelian varieties（阿贝尔簇的 Milne 有理性猜想）

## 002 · Selmer 秩为零与一时的完整 BSD 公式

对 $\mathbb{Q}$ 上每条[椭圆曲线](@site/docs/math/椭圆曲线.md)，只要某个素数 $q$ 处的完整 $q$-进 Selmer 群余秩为零或一，就证明完整的 [Birch–Swinnerton-Dyer](https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture) 首项公式，含 Tate–Shafarevich 群的有限性。与结果 006 合并，可对每条 $\mathbb{Q}$ 上椭圆曲线的二次扭族中密度为 1 的子集给出完整 BSD。

*手稿*：Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank（低 Selmer 余秩下的精确 BSD 公式）· The Selmer converse for elliptic curves at every prime（每个素数处椭圆曲线的 Selmer 逆命题）· The two-primary Birch–Swinnerton-Dyer formula in Selmer corank at most one（Selmer 余秩至多一时二主成分的 BSD 公式）

## 003 · 拟黎曼猜想

证明每个 Dirichlet $L$ 函数（含 $\zeta(s)$）在 $\operatorname{Re} s > 7/8$ 无零点，从而解决拟黎曼猜想；同一半平面上的无零点性对 $\mathbb{Q}(\sqrt{-3})$ 上每个有限阶 Hecke $L$ 函数也成立。配套一篇给出 $\operatorname{Re} s > 11/12$ 无零点半平面的另一种证明（该篇写作经人工润色）。

*手稿*：The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane $\operatorname{Re} s > 7/8$（拟黎曼猜想：$\operatorname{Re} s > 7/8$ 的无零点半平面）· The Quasi-Riemann Hypothesis (alternate 11/12 proof)（拟黎曼猜想的 11/12 另证）· Uniform exclusion of Landau–Siegel zeros（Landau–Siegel 零点的统一排除）

## 004 · $\mathbb{Q}$ 上的 Hilbert 第十问题

证明不存在算法判定一个任意多变量的整系数多项式是否有有理解，从而对 $\mathbb{Q}$ 上的 Hilbert 第十问题给出否定答案。

*手稿*：Hilbert's tenth over $\mathbb{Q}$（$\mathbb{Q}$ 上的 Hilbert 第十问题）· Pointwise 2-converse with rational two-torsion（带有理二挠的点式 2-逆命题）

## 005 · Catalan 常数的无理性

证明 Catalan 常数 $G=\sum_{j\ge 0}(-1)^j/(2j+1)^2$ 是无理数。

*手稿*：Catalan's constant is irrational（Catalan 常数是无理数）

## 006 · Goldfeld 猜想

对 $\mathbb{Q}$ 上每条椭圆曲线的二次扭族证明 Goldfeld 猜想：解析秩为零与为一的各占密度 $1/2$，平均解析秩趋于 $1/2$。两个陈述都按绝对值给带符号的无平方扭参数排序。

*手稿*：Analytic density and 2-converse（解析密度与 2-逆命题）· Mean analytic rank（平均解析秩）

## 007 · 两点 Chowla 与修正的二元 Elliott 猜想

证明通常形式的两点 Chowla 猜想：沿固定的非比例仿射形式，Liouville 相关和满足 $O(X/(\log X)^c)$ 的界，其中 $c>0$ 为绝对常数。更一般地，对模不超过一的复值[乘性函数](https://en.wikipedia.org/wiki/Multiplicative_function)，当一个因子对每个固定的 Dirichlet 特征乘以 $n^{it}$（$|t| \le X$）都一致地「非假装」时，证明二元修正 Elliott 猜想。

*手稿*：Ordinary two-point correlations of multiplicative functions（乘性函数的通常两点相关）

## 008 · Deligne–Drinfeld 猜想

证明带 Ihara 括号的有理 Grothendieck–Teichmüller 李代数在每个奇权重 $3,5,7,\dots$ 上各由一个元素自由生成，从而解决 Deligne–Drinfeld 猜想。

*手稿*：The Deligne–Drinfeld conjecture（Deligne–Drinfeld 猜想）

## 009 · Bogomolov–Pop 与 Milnor $K$ 理论重构

对代数闭常数域上超越次数至少为二的函数域，可由 $K_1^M/\ell$、$K_2^M/\ell$ 及二者之积重构该函数域：当 $\ell$ 与特征不同时恢复完备化与常数域，在等特征情形恢复原域及其指定基域。另证明离开特征时由阿贝尔-by-中心 pro-$\ell$ [伽罗瓦](@site/docs/math/伽罗瓦群.md)数据出发的 Bogomolov–Pop 重构定理。

*手稿*：Reconstruction of Function Fields from Mod-$\ell$ Milnor $K$-Theory（由模 $\ell$ Milnor $K$ 理论重构函数域）· Reconstruction from Milnor $K$-theory modulo the characteristic（由模特征 Milnor $K$ 理论的重构）· The Bogomolov–Pop reconstruction theorem（Bogomolov–Pop 重构定理）

## 010 · 素数 2 处的 Fontaine–Mazur 模性与 2 进 pro-模性

$G_{\mathbb{Q}}$ 的每个连续、奇、绝对不可约的二维 2 进表示，只要在有限多个素数之外非分歧，就在某个奇驯服水平的完备 Hecke 代数中出现。对在 2 处为 de Rham 且 Hodge–Tate 权重互异的上述不可约奇表示，另证到 Tate 扭为止的经典模性，从而在无剩余限制的条件下解决二元 Fontaine–Mazur 情形。

*手稿*：Unrestricted pro-modularity（无限制 pro-模性）· Two-adic Hecke dimension（2 进 Hecke 维数）· Fontaine–Mazur modularity at the prime 2（素数 2 处的 Fontaine–Mazur 模性）

## 011 · 关于素数前驱的 Ford–Konyagin–Luca 猜想

证明当素数 $p$ 在不超过 $x$ 的素数中均匀取值、$x \to \infty$ 时，$p-1$ 的素因子（计重数）的归一化有序对数联合收敛到 Poisson–Dirichlet 律 $\mathrm{PD}(1)$，从而解决 Ford–Konyagin–Luca 猜想。另证对每个 $\varepsilon>0$，有无穷多整数 $n$ 满足其 Euler 函数原像个数超过 $n^{1-\varepsilon}$。

*手稿*：Weighted dilation graphs, smooth shifted primes and totient fibers（加权膨胀图、光滑平移素数与原像纤维）· The Poisson–Dirichlet law for prime predecessors（素数前驱的 Poisson–Dirichlet 律）· Prime Predecessors with an Even Number of Prime Factors（素因子个数为偶的素数前驱）

## 012 · 相邻整数最大素因子的独立性

解决 Erdős–Pomerance 联合 Dickman 猜想：$n$ 与 $n+1$ 的最大素因子在对数尺度上按通常自然密度渐近独立。特别地，满足 $P^+(n)<P^+(n+1)$ 的整数集密度为 $1/2$。

*手稿*：The joint Dickman law for consecutive integers（相邻整数的联合 Dickman 律）

## 013 · Ostmann 的逆 Goldbach 猜想

证明素数的任何有限修正都不能写成 $A+B$，其中 $A,B\subseteq\mathbb{Z}_{\ge 0}$ 各含至少两个元素，从而解决关于加法不可分解性的 Ostmann 逆 Goldbach 猜想。

*手稿*：The additive indecomposability of the primes（素数的加法不可分解性）

## 014 · 限制几何 Langlands、一般 Ramanujan 与 Arthur 参数

在四条给定的李论特征假设下，对 $\mathbb{F}_q$ 上光滑投射连通曲线上的连通约化群证明限制几何 [Langlands](@site/docs/math/朗兰兹纲领.md) 等价。在任意特征 $p>0$ 的代数闭域上，若另有 $p$ 对该群「非常好」且 $p \nmid |W_G|$，同样结论成立。在全局函数域上，对分裂伴随绝对单的例外群的全局一般尖点表示，在每个位证明 Ramanujan，无特征或分歧深度限制；对带有一般非分歧分量的分裂伴随绝对单群的尖点表示，在每个非分歧位证明 Ramanujan。假定有限水平 Ramanujan–Arthur 分解，对分裂连通半单群在全有限水平构造尖点偏移参数的全局 Arthur 提升，并通过对整个 Weil 群（含惯性）的对角特殊化恢复给定参数。

*手稿*：Global Arthur Enhancements of Cuspidal Excursion Parameters（尖点偏移参数的全局 Arthur 提升）· Unramified Arthur filtration（非分歧 Arthur 滤链）· Arthur decompositions at full finite level（全有限水平的 Arthur 分解）· Temperedness at ramified places for globally generic exceptional groups（全局一般例外群在分歧位的缓和性）· Restricted geometric Langlands（限制几何 Langlands）· Constructible tame Hecke eigensheaves in positive characteristic（正特征中可构造的驯服 Hecke 特征层）· Tame Hecke Eigensheaves with Several Marked Points（带若干标记点的驯服 Hecke 特征层）· Frobenius Structures on Tame Hecke Eigensheaves（驯服 Hecke 特征层上的 Frobenius 结构）

## 015 · 素数、四次与六次环面包的等分布

对来自全实域的完整体积加权环面包，证明无质量逃逸的 Haar 等分布：固定素数次数至少为五时的任意格与指定局部型、本原四次域中的任意阶 Picard 包、本原六次域中的极大阶理想类包。此处「本原」指无真中间域；相应阶或域判别式趋于无穷。

*手稿*：Equidistribution of Prime-Degree Torus Packets with Arbitrary Local Type（任意局部型的素数次数环面包的等分布）· Equidistribution of primitive quartic torus packets for arbitrary orders（任意阶本原四次环面包的等分布）· Equidistribution of Primitive Sextic Torus Packets（本原六次环面包的等分布）

## 016 · 阿贝尔簇与 Siegel 三次簇中的 Zilber–Pink

证明 $\mathbb{Q}$ 上的阿贝尔 Zilber–Pink 猜想：每个不可约子簇相对其最小包含挠余集只有有限多个极大非典型子簇。另在 Siegel 三次簇 $\mathcal{A}_2$ 中证明完整曲线情形，并给出 $\mathbb{Q}$ 上无边界、无归约假设的 Hodge 一般曲线、$E\times$ CM 分量、四元数除子点与椭圆平方等相关结果。

*手稿*：Abelian Zilber–Pink（阿贝尔 Zilber–Pink）· $E\times$ CM component（$E\times$ CM 分量）· Quaternionic division points（四元数除子点）· Elliptic squares（椭圆平方）

## 017 · $\pi$ 的无理性指数为 2

证明 $\pi$ 的无理性指数恰为 2：对每个 $\varepsilon>0$ 与充分大的分母 $q$，每个有理数 $p/q$ 满足 $|\pi-p/q|\ge q^{-2-\varepsilon}$。由此也证明 Flint–Hills 级数 $\sum_{n\ge 1}1/(n^3\sin^2 n)$（角度以弧度计）收敛。

*手稿*：The irrationality exponent of pi is 2（$\pi$ 的无理性指数为 2）

## 018 · 全局域上的 Margulis–Platonov 猜想

在每个全局域上证明 Margulis–Platonov 猜想，含特征二的函数域。对 $k$ 上绝对几乎单且单连通的代数群 $G$，$G(k)$ 的每个非中心抽象正规子群都是其各向异性非阿基米德局部群之有限积中某个开正规子群的原像。

*手稿*：The Margulis–Platonov conjecture over global function fields（全局函数域上的 Margulis–Platonov 猜想）· The Margulis–Platonov conjecture over number fields（数域上的 Margulis–Platonov 猜想）

## 019 · $p$ 进 section 猜想

证明对 $\mathbb{Q}_p$ 的有限扩域上每条亏格至少为二的光滑、紧合、几何连通曲线，其有理点与其完整算术平展基本群的 section 共轭类一一对应。另对亏格至少为二的模曲线 $X_0(N)$ 与 $X_1(N)$ 证明 $\mathbb{Q}$ 上 Grothendieck 的 section 猜想。

*手稿*：Prescribed exterior sheet（指定外部叶）· p-adic section conjecture（$p$ 进 section 猜想）

## 020 · 无平方四次多项式与无幂次多项式值

对无固定素数平方除子的不可约整系数四次多项式，证明无平方值猜想：正整数处的无平方取值具有预测的正 Euler 积密度。更一般地，在必要的局部条件下，对四次至八次的不可约整系数多项式建立 $(d-2)$-无幂次密度；与 Browning 的高次定理合并，覆盖所有 $d\ge 4$。

*手稿*：Squarefree values of quartics and power-free values of polynomials（四次多项式的无平方值与多项式的无幂次值）

## 021 · Jacobsthal 函数的二次界

回答 Jacobsthal 的二次界问题：存在绝对常数 $C$，使每段 $Ck^2$ 个连续整数都含一个与任意给定的、至多有 $k$ 个不同素因子的正整数互素的整数。该界对素因子集合与区间位置一致成立，并去掉了经典结论中的对数损失。

*手稿*：A quadratic bound for Jacobsthal's function（Jacobsthal 函数的二次界）

## 022 · 弱非齐次 Duffin–Schaeffer 猜想

证明对每个实平移 $\gamma$ 与有限值函数 $\psi:\mathbb{N}\to[0,\infty)$，若 $\sum_q\varphi(q)\psi(q)/q$ 发散，则对几乎所有 $x$，不等式 $\|qx-\gamma\|<\psi(q)$ 对无穷多个 $q$ 成立。此处 $\varphi$ 为 Euler 函数，$\|\cdot\|$ 为到最近整数的距离。分子不受限制，$\gamma$ 无需单调性或 Diophantine 条件。

*手稿*：The Weak Inhomogeneous Duffin–Schaeffer Conjecture（弱非齐次 Duffin–Schaeffer 猜想）

## 023 · 三次 Gauss 和的 Patterson 一阶矩

无条件证明 Patterson 一阶矩渐近的主素数形式：范数不超过 $X$ 的主 Eisenstein 素数上的归一化三次 [Gauss 和](https://en.wikipedia.org/wiki/Gauss_sum)（含两个共轭）具有阶为 $X^{5/6}/\log X$ 的显式正主项，而每个固定的非零素角 Fourier 模的阶更小。

*手稿*：An unconditional first moment for cubic Gauss sums（三次 Gauss 和的无条件一阶矩）

## 024 · totient 个数的渐近公式

给出不超过 $x$ 的不同 Euler 函数取值个数 $V(x)$ 的渐近等价式，其正的有界主因子由收敛的算术逼近决定。特别地，对每个固定的 $c>0$ 有 $V(cx)/V(x)\to c$，回答 Erdős 与 Hall 的尺度问题。

*手稿*：An asymptotic formula for the number of totients（totient 个数的渐近公式）

## 025 · Erdős 的短埃及分数猜想

每个满足 $1\le a<b$ 的有理数 $a/b$ 都可写成 $O(\log\log b)$ 个互不相同的正单位分数之和；最坏情形所需的最少项数同阶，从而解决 Erdős 关于短[埃及分数](https://en.wikipedia.org/wiki/Egyptian_fraction)的猜想。

*手稿*：Short Egyptian fractions（短埃及分数）

## 026 · 大素数间隙的正下密度

对每个固定的 $C>0$，在每个充分大的素数初始段中，都有正比例的相邻素数间隙超过 $C\log p_n$；该比例可依赖于 $C$。于是使 $p_n/n$ 增大的下标具有正下密度，回答 Erdős 与 Prachar 的问题。

*手稿*：Positive lower density of large prime gaps（大素数间隙的正下密度）

## 027 · 曲线 character 簇上的整点密度

解决 Litt 整点密度问题的行列式为 1 的曲线情形：对每条光滑连通复代数曲线与每个秩，整点在某一个数域的完整整数环上的 $\mathrm{SL}_r$ character 簇的每个分量中 Zariski 稠密；允许指定拟幂幺边界共轭类，含非半单类。

*手稿*：Integral points on character varieties of curves（曲线 character 簇上的整点）

## 028 · 高斯壕沟猜想

证明高斯壕沟猜想：任何穿过互不相同的高斯素数的无限步行走，其步长不可能一致有界。更强的结论是：对每个距离界 $D$，把相距不超过 $D$ 的高斯素数连成的图，其有限连通分量的大小一致有界，界只依赖 $D$，且计入坐标轴上的素数。

*手稿*：Bounded-Step Walks on Gaussian Primes（高斯素数上的有界步长行走）

## 029 · Artin 原根猜想：每个底数的无穷性

对每个既非 $-1$ 也非平方数的整数 $a$，证明 Artin 原根猜想中的无穷性断言：在每个充分大的区间 $(x,2x)$ 中，至少有 $c_a x/(\log x)^2$ 个素数以 $a$ 为原根，其中 $c_a>0$。另给出素数底数下同时为原根的条件性下界。

*手稿*：Primitive roots for every admissible integer base（每个可容许整数底数的原根）· Simultaneous primitive roots: a conditional lower bound for prime bases（同时原根：素数底数的条件性下界）

## 030 · 虚二次域上的模性

证明虚二次域上椭圆曲线的模性猜想：每个虚二次域上的每条椭圆曲线都是模的，且在每个位处局部参数匹配。

*手稿*：Modularity of elliptic curves over imaginary quadratic fields（虚二次域上椭圆曲线的模性）

## 031 · 开伽罗瓦同态的 Uchida 猜想

证明 Uchida 猜想：数域的（可能无限的）可解闭伽罗瓦扩域的伽罗瓦群之间的每个连续开同态，都来自唯一一个反方向的等变域嵌入。无需对核作限制，也不需要额外的分圆相容性假设。

*手稿*：Open Homomorphisms of Global Solvably Closed Galois Groups（全局可解闭伽罗瓦群的开同态）

## 382 · 算术张量几何、周期与超越性

证明 $\mathbb{C}$ 上的 Schanuel 猜想及其对每个素数的 $p$ 进版本。特别地，$e$ 与 $\pi$ 代数无关；复情形还蕴含四指数猜想。实指数域的一阶理论可判定，回答 Tarski 的问题。数 $\pi,\zeta(3),\zeta(5),\dots$ 代数无关，Zagier 的维数公式对多重 ζ 值成立。Mumford–Tate 猜想对 $\mathbb{C}$ 的有限生成子域上的阿贝尔簇与 1-动机成立。Leopoldt 与 Gross–Kuz'min 猜想对每个数域与每个素数成立。

*手稿*：Arithmetic tensor geometry（算术张量几何）· Adelic comparison for tensors and Hodge filtrations（张量与 Hodge 滤链的阿代尔比较）· Monodromy and algebraic relations among periods（单值与周期之间的代数关系）· Schanuel's conjecture（Schanuel 猜想）· The Mumford–Tate conjecture for abelian varieties（阿贝尔簇的 Mumford–Tate 猜想）· Algebraic independence of odd zeta values（奇 ζ 值的代数无关性）· The conjectures of Leopoldt and Gross–Kuz'min（Leopoldt 与 Gross–Kuz'min 猜想）· The p-adic Schanuel conjecture（$p$ 进 Schanuel 猜想）。其中 *Arithmetic tensor geometry* 的**全文翻译**见 [atg/index.md](atg/index.md)。

## 383 · 丢番图问题

在每个数域上证明 [abc 猜想](https://en.wikipedia.org/wiki/Abc_conjecture)，并给出 Vojta 截断高度猜想的一个有效形式。对互素的正整数 $a+b=c$，不等式 $c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$ 中的最小常数 $K_\varepsilon$ 对有理的 $\varepsilon>0$ 可计算。这些论文还在特征零的有限生成域上证明 Lang 的几何猜想与强 Bombieri–Lang：在亏格至少为二的光滑投射曲线上，有理点的个数只由亏格与数域界定。第三篇对复混合志村簇证明有效的 Zilber–Pink。

*手稿*：The abc conjecture（abc 猜想）· Vojta's conjecture and strong Bombieri–Lang（Vojta 猜想与强 Bombieri–Lang）· Effective Zilber–Pink for mixed Shimura varieties（混合志村簇的有效 Zilber–Pink）

## 384 · 戴德金 ζ 函数上的扩展黎曼猜想

证明黎曼猜想并把它推广到每个数域：条带 $0<\operatorname{Re} s<1$ 中[戴德金 ζ 函数](@site/docs/math/戴德金ζ函数.md)的每个零点的实部都是 $1/2$。同样的结论对 Dirichlet $L$ 函数与任意数域上的有限阶 Hecke $L$ 函数成立。

*手稿*：The extended Riemann hypothesis for Dedekind zeta functions（戴德金 ζ 函数的扩展黎曼猜想）。**全文翻译**见 [erh/index.md](erh/index.md)。

## 385 · 比尔猜想与三阶素数

证明[比尔猜想](https://en.wikipedia.org/wiki/Beal_conjecture)：若正整数 $x,y,z$ 满足 $x^i+y^j=z^k$ 且 $i,j,k\ge3$，则 $x,y,z$ 有公共素因子；指数相等的情形给出费马大定理的新证明。证明同时解出正整数中的 Nagell–Ljunggren 方程与有理数上的带符号 Catalan 方程。核心是两项输入：射影直线上的绝对谱高度不等式，以及频率区间上测量的乘积公式；它们把局部阶的增益汇总成不依赖点与标记次数的显式高度界。

*手稿*：Beal’s conjecture and primes of order three（比尔猜想与三阶素数）· Simultaneous adelic comparison and arithmetic tensor geometry（同时阿代尔比较与算术张量几何）· Absolute spectral height inequalities on the projective line（射影直线上的绝对谱高度不等式）· The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions（Erdős–Mollin–Walsh 猜想与强幂级数中的间隙）。前三篇的**全文翻译**分别见 [beal/index.md](beal/index.md)、[sim/index.md](sim/index.md)、[abs/index.md](abs/index.md)。

## 386 · Birch–Swinnerton-Dyer 秩猜想与 Tate–Shafarevich 群

证明 $\mathbb{Q}$ 上每条椭圆曲线的 Birch–Swinnerton-Dyer 秩猜想：$E(\mathbb{Q})$ 的秩等于 $L(E,s)$ 在 $s=1$ 处的零点阶；证明数域上每个阿贝尔簇的 Tate–Shafarevich 群有限；并证明 $\mathbb{Q}$ 上每条椭圆曲线及其各阶对称幂的黎曼假设（完成 $L$-函数及其对称幂的零点实部位于临界线上）。在正特征有限生成域上证明除子的 Tate 猜想，由此对整体函数域上所有阿贝尔簇推出完整 Birch–Swinnerton-Dyer 公式与 Tate–Shafarevich 群的有限性。

*手稿*：On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$（$\mathbb{Q}$ 上椭圆曲线的 Birch–Swinnerton-Dyer 猜想）· Finiteness of Tate–Shafarevich groups of abelian varieties over number fields（数域上阿贝尔簇 Tate–Shafarevich 群的有限性）· The Riemann hypothesis for elliptic curves over $\mathbb{Q}$ and their symmetric powers（$\mathbb{Q}$ 上椭圆曲线及其对称幂的黎曼假设）· The Tate conjecture for divisors in positive characteristic（正特征下除子的 Tate 猜想）。其中 *The Tate conjecture for divisors in positive characteristic* 的**全文翻译**见 [tate/index.md](tate/index.md)；*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$* 的**分章译本**见 [bsd/index.md](bsd/index.md)（第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、16 章已出，其余章节续出）。
