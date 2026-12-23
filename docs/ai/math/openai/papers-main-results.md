---
title: 重点手稿导读
sidebar_position: 11
tags: [AI数学, OpenAI, 手稿导读, 黎曼猜想, abc猜想, 超越数, 复杂性理论, 拓扑]
---

# 重点手稿导读

族目录给出 381 个族的一句话结论。本页挑出十篇主结果，每篇给四样东西：**摘要中译**、**主定理的精确陈述**、**证明思路梗概**、**Lean 形式化覆盖到哪一步**。

选篇标准有两条：一是 2026 年 10 月以后新增批次里公众关注度最高的结果（[指数时间假设](@site/docs/math/指数时间假设.md)、矩阵乘法指数、强多项式[线性规划](https://en.wikipedia.org/wiki/Linear_programming)、Unique Games、光滑四维 Poincaré 猜想），二是 12 月 11 日批次的三族（382–384）——这一批把[黎曼猜想](@site/docs/math/黎曼猜想.md)、abc 猜想、Schanuel 猜想同时收口，是整座仓库里逻辑上最密集的部分。2026 年 12 月 14 日新增的族 385（比尔猜想与三阶素数）也已出三篇全文译本：[比尔猜想与三阶素数](beal/index.md)、[同时阿代尔比较与算术张量几何](sim/index.md)、[射影直线上的绝对谱高度不等式](abs/index.md)。2026 年 12 月 19 日新增的族 386 已出《正特征除子的 Tate 猜想》全文译本：[tate](tate/index.md)；《$\mathbb{Q}$ 上椭圆曲线的 Birch–Swinnerton-Dyer 猜想》已出第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16 章分章译本：[bsd](bsd/index.md)。

「Lean 形式化」一栏的依据是仓库 `lean/docs/{族号}.md` 与 `lean/formalization.yaml`。**注意 Comparator 的覆盖范围普遍窄于论文声明**：形式化通过只代表那一条被登记的陈述经过核验，不代表论文全篇都被机器检查过。

| 篇目 | 族 | 学科 | 一句话结论 |
| --- | --- | --- | --- |
| 戴德金 ζ 函数的扩展黎曼猜想 | 384 | 数论 | 每个数域的 ζ 函数零点实部都是 $1/2$ |
| abc 猜想 | 383 | 数论 | 给出显式的 $c\le K_\varepsilon \operatorname{rad}(abc)^{1+\varepsilon}$ |
| 算术张量几何 | 382 | 数论 | 共享指标要付凸包半周长的代价，两端误差都要计费 |
| Schanuel 猜想 | 382 | 数论 | 超越度不低于有理秩，$e$ 与 $\pi$ 代数无关 |
| 指数时间假设被否证 | 378 | 计算 | $k$-SAT 精确计数有亚指数时间算法 |
| 强多项式时间线性规划 | 380 | 计算 | 步数只由变量数与约束数界定，回答 Smale 第九问题 |
| 矩阵乘法指数为九分之四 | 379 | 计算 | 每个域上 $\omega=9/4$，上下界会合 |
| Unique Games 定理 | 102 | 计算 | 证明 Khot 的猜想，Max-Cut 的 Goemans–Williamson 比值最优 |
| 异种四维球面 | 381 | 拓扑 | 光滑四维 Poincaré 猜想为假 |
| 正特征除子的 Tate 猜想 | 386 | 数论 | 有限生成域上除子 Tate 猜想成立，整体函数域上完整 BSD 公式成立 |

## 一、戴德金 ζ 函数的扩展黎曼猜想

族 [384](catalog-01-number-theory.md)。手稿：*The extended Riemann hypothesis for Dedekind zeta functions*（戴德金 ζ 函数的扩展黎曼猜想），2026-12-11。**全文翻译见 [erh/](erh/index.md)**（22 页，含术语对照表）。

### 摘要

证明[戴德金 ζ 函数](@site/docs/math/戴德金ζ函数.md)的[扩展黎曼猜想](@site/docs/math/扩展黎曼猜想.md)。对每个数域 $K$，$\zeta_K(s)$ 在条带 $0<\operatorname{Re}s<1$ 内的每个零点的实部都是 $1/2$。

### 主定理

**定理 1.1**：对每个数域 $K$，$\zeta_K(s)$ 解析延拓后位于 $0<\operatorname{Re}s<1$ 的零点都满足 $\operatorname{Re}s=1/2$。

**推论 1.2**：同样的结论对[狄利克雷 L 函数](https://zh.wikipedia.org/wiki/狄利克雷_L_函数)与任意数域上每个有限阶 Hecke L 函数成立；有限维复 Galois 表示的 Artin L 函数在开条带内的零点与极点也都落在临界线上。两个陈述都允许去掉任意有限多个 Euler 因子。

推论 1.2 顺带把作者早先那篇[拟黎曼猜想](catalog-01-number-theory.md)（族 003）的 $\operatorname{Re}s>7/8$ 零自由区推进到整条临界线。

### 证明思路

**第一步：Stepanov 方法。** 在 $\mathbb{F}_Q$ 上的光滑投射曲线取有理点 $P_\infty$，其余有理点共 $N$ 个。若能找到非零有理函数 $f$，在每个有理点至少 $r$ 阶消失、极点总次数不超过 $D$，则 $N\le D/r$——因为 $f$ 的零点除子次数不超过极点次数。

**第二步：把曲线换成 $\mathbb{Z}$。** 对单个整数 $n\ne 0$，$\sum_{p\le M}\log p$ 扮演 $N$ 的角色、$\log\lvert n\rvert$ 扮演次数。若 $p^r\mid n$ 对所有 $p\le M$ 成立而 $\log\lvert n\rvert\le D$，就得到同型的界。为了让「所有素数同时」承载重数 $r$，关键一步是**用一个张量代替单个行列式**：用一个 Vandermonde 行列式一次性覆盖素数集合，再用张量积把不同素数的要求叠起来。

**第三步：Bombieri 式的高重数。** 要得到 $r$ 阶消失，用两个乘法映射——一个单射、一个核非零，二者在有理点处取值一致，就给出一个在所有这些点消失的非零函数。要高重数，就把单射的像整体安排成 $r$ 次幂。

**第四步：阿代尔比较。** 张量泛函的取值必须在所有位（无限位与有限位）上一致，才能在乘积公式下相消。这里用的正是[算术张量几何](catalog-01-number-theory.md)那套「半周长 $\times$ 指标位数」的代价函数（见本文第三篇）。同一个泛函还在有限位约化后给出几何意义。

**第五步：用额外数字夹逼。** 取 $A$ 位额外精度后，每个整数的 log 秩至少增加 $c_0A$。若 RH 失败，素数和的超额乘以重数 $m$ 会迫使这个增量随 $A\to\infty$ 趋于零，与下界矛盾。

### Lean 形式化

`lean/docs/384.md` 登记的覆盖范围：

- `OAI.NumberTheory.ERH.extended_riemann_hypothesis`、`OAI.NumberTheory.ExtendedRiemannHypothesis.riemannHypothesis`——数域上戴德金 ζ 函数的扩展 RH；
- 经典 RH 与原始 Dirichlet 特征的广义 RH；
- 有限阶 Hecke L 函数在条带内的全纯性与零点位置（`exists_heckeLFunction`）；
- Artin L 函数的零点与极点位置（`exists_artinLFunction`）。

Comparator 对应 `ExtendedRiemannHypothesis.lean`、`HeckeArtin.lean`。

## 二、abc 猜想

族 [383](catalog-01-number-theory.md)。手稿：*The abc conjecture*（abc 猜想），2026-12-11。

### 摘要

对互素的正整数 $a,b,c$ 且 $a+b=c$，给出 $c/\operatorname{rad}(abc)^{1+\varepsilon}$ 的显式上界。同族另两篇把同一套机器推到 Vojta 截断高度不等式（可推强 Bombieri–Lang）与混合志村簇上的有效 Zilber–Pink。

### 主定理

**定理 A（有效 abc）**：设 $\varepsilon>0$ 为实数，$N=1+\lceil 1/\varepsilon\rceil$。对一切互素的正整数 $a,b,c$ 满足 $a+b=c$，

$$c\le\max\bigl\{\operatorname{tow}_6(10^{15}N),\ \operatorname{rad}(abc)^{1+\varepsilon}\bigr\},$$

其中 $\operatorname{tow}_0(t)=t$、$\operatorname{tow}_{j+1}(t)=2^{\operatorname{tow}_j(t)}$ 是高度为 $j+1$ 的幂塔。于是取 $K_\varepsilon=\operatorname{tow}_6(10^{15}N)$ 即有 $c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$。对有理的 $\varepsilon>0$，最小的 $K_\varepsilon$ 可计算。

**定理 D（例外区间）**：以 $I_j=[2^{2^j},2^{2^{j+1}})$ 划分高度。若某三元组满足 $c\in I_j$ 且 $\log\operatorname{rad}(abc)\le(1-\eta)\log c$，称 $j$ 为例外。例外 $j$ 的个数不超过 $\exp(\exp(\exp(C/\eta)))$，$C$ 为可有效计算的绝对常数。

指数 $1+\varepsilon$ 已是最优形态：$1+(2^m-1)=2^m$ 时 $\operatorname{rad}(abc)\le 2c$，排除任何小于一的指数；连指数一配固定常数也不成立（$1+(3^m-1)=3^m$ 时 $c/\operatorname{rad}(abc)\ge 2^{j+1}/3$）。

### 证明思路

**反证取长列表。** 设某个 $\varepsilon>0$ 没有可用的乘子 $K_\varepsilon$，则 $H-(1+\varepsilon)R$ 无上界（$H=\log c$、$R=\log\operatorname{rad}(abc)$）。于是可以取任意指定长度的三元组列表，使其高度比 $H_{i+1}/H_i$ 要多大有多大。

**Witt 向量上的有限障碍。** 取 $p$ 典型 Witt 向量 $W_s$（长度 $s$，坐标称为 slot，第一个是 base）。对每个标号给一组矩阵，要求它们在每个标号处一致、并在指定目标标号处还原单位阵。用 Witt 环多项式的代换与平移控制次数与消失阶，再在 Witt 坐标里做同时消失的计数（用到 Demailly 的 jet 微分与 Cadorel 的 Hasse–Schmidt jet 估计的代数类比）。

**列表转整矩阵。** 三族「探针」（probe）分别承载三个坐标的 digit 分解，用 $h_\ell(t)$ 的泰勒系数作行，使三个矩阵乘积在指定的 jet 上一致；同时对三族探针给出秩、支集与局部范数的界。

**两套不相容的界。** 对几何张量泛函（第三篇那套）在同一组数据上导出两个互相冲突的估计，矛盾即得有限性结论。这一步是整篇的技术核心，也是「算术张量几何」被反复引用的原因。

**显式阈值。** 定理 A 的常数来自三点标记直线 $(0,1,\infty)$ 上的数值论证：从一个三元组出发构造两个整矩阵，其中一个的元素公共因子远大于另一个的元素规模；在每个素数处用高阶模幂近似它们的差，这些近似替代了列表里的其它三元组。

### Lean 形式化

`lean/docs/383.md` 覆盖了整数 abc 的有限性、一致不等式与质量超过 $1+\varepsilon$ 的有限性，显式阈值与最小乘子的可达性，以及对有理 $\varepsilon=p/q$ 用原始递归函数列出全部极大三元组并精确算出 $K_\varepsilon^q$。另有数域上的 abc、例外超曲面外的高维版本、四项情形可计算的最小例外闭集、Vojta 截断不等式（含变基域的相对形式）、强 Bombieri–Lang 与有效 Zilber–Pink 的「可计算地列出最优子簇」。

声明名为 `OAI.NumberTheory.ABC.abc`、`OAI.NumberTheory.ABC.Effective.explicit_abc_bound` 等，Comparator 见 `ClassicalABC.lean`、`EffectiveABC.lean`、`EffectiveVojta.lean`。

## 三、算术张量几何

族 [382](catalog-01-number-theory.md)。手稿：*Arithmetic tensor geometry*（算术张量几何），2026-12-11。这是 382 族里提供机器、其余各篇提供结论的那一篇。**全文翻译**见 [atg/index.md](atg/index.md)。

### 摘要

研究代数张量在一个数域的某个嵌入处能多精确地重现共享指标——当它在其它位有简单近似时。

把张量因子放在平面的点上。一个共享指标（wire）的代价是这些点凸包的半周长乘以该指标取值个数的以二为底的对数；当一条 wire 只连接两点时，半周长就是它们之间的距离。代价在张量积下相加。

设 $Y$ 是总代价为 $w$ 的共享指标之积，用「在每个点分别作用线性映射的 wire 积」之和去近似 $Y^{\otimes n}$，并且允许两种误差：一种在相对欧氏范数下趋于零，另一种的每个分量都被 $2^q$ 整除。若这样的二进张量只有 $o(q)$ 个二进制小数位，则某个 wire 积的代价至少是 $nw-o(n)$。因此在单位正三角形的三个顶点之间共享 $n$ 位，某个加项里至少需要 $3n/2-o(n)$ 位的 wire 容量。把这个界用于限制「无限位处的同时逼近」与「固定素数上方各处的逼近」的精度。

### 主定理

**定理 1.1**：存在复张量上的相容普通谱泛函 $H$（定义在平面的非空有限点集 $S$ 上），满足 $H(D_I(d))=\Delta(I)\log d$（$\varnothing\ne I\subseteq S$，$D_I(d)$ 是在 $I$ 上取 $d$ 个值的对角张量）。当 $\Delta(S)>0$ 时 $H$ 在 $S$ 上有形式 $\Delta(S)\log\varphi_S$，其中 $\varphi_S$ 在非零简单张量上取一、在零张量上取零，对张量限制单调、对张量积乘性、对「每个点各用独立块」的直和加性。

设 $P$ 为这类系统在整个平面上的逐点上确界。对 $S$ 的非空子集上的共享指标之积 $Y$，任一这样的 $H$ 都给出同一个值 $H(Y)=w(Y)$。若 $Y=Z+G+L$ 满足 $Z\in 2^{-b}\mathbb{Z}$、$G\in 2^q\mathbb{Z}$ 逐分量成立（$b\ge 0$、$q\ge 1$ 为整数），则当 $\alpha+\beta<1$ 时

$$(1-\alpha-\beta)\,P(Y)-P(Z)\ \le\ (\alpha+\beta)\operatorname{diam}(S)\log D_Y+\Delta(S)\log 3,$$

其中 $\alpha=\log\bigl(1+3\lVert L\rVert_F/\lVert Y\rVert_F\bigr)$、$\beta=b/(b+q)$，$D_Y$ 是 $Y$ 的元素总个数（含零）。

**推论 1.2（每份代价的下界）**：若 $Y^{\otimes n}=Z_n+G_n+L_n$ 且 $b_n/q_n\to 0$、$\lVert L_n\rVert_F/\lVert Y\rVert_F^n\to 0$，则 $\liminf_n P(Z_n)/n\ge w(Y)$。进一步，若 $Z_n$ 是 $2^{o(n)}$ 个 wire 积的张量限制之和，则其中最大的加权 wire 长度至少是 $nw(Y)-o(n)$。

### 证明思路

**几何化的代价。** 一个指标被 $k$ 个点共享，代价是这 $k$ 点凸包的「平均宽度」（半周长）；$\Delta(S)\log\varphi_S$ 正是这个量的对数形式。线性映射逐点作用不会让这些半周长之和增加，这就是泛函对张量限制单调的来源。

**两种误差分开计费。** 这是全篇最实用的一条：$b$ 限制分母的二进制位数、$q$ 限制模 $2^q$ 的同余位数，两项在 $(1-\alpha-\beta)$ 的系数里各占一份。$G$ 的范数可以任意大，而小的 $L$ 不必满足同余——两个误差的「方向」不同，代价也就不同。

**从平面到全空间。** 先在有限维欧氏空间证，再用紧性把系统拼到整个平面（定理 4.2 固定归一化），最后在定理 8.1 里对任意有限维分别给界。

**为什么需要「张量」而不是行列式。** 标量论证里，一个被 $2^q$ 整除的非零整数绝对值至少是 $2^q$，与共轭项之和的界冲突即得矛盾。张量版本允许部分共轭项很大，只要它们在整平面的上确界 $P$ 小——这正是定理 1.1 里两个误差同时出现的位置。

### Lean 形式化

`lean/docs/382.md` 明确写出：**Comparator 不覆盖论文的一般张量界**，也不覆盖 Hodge 滤链的阿代尔比较、周期关系的单值定理、阿贝尔簇的 Mumford–Tate 猜想、实指数域的可判定性。已形式化并被登记的是这篇所支撑的下游结论：复 Schanuel 猜想（`OAI.NumberTheory.Transcendence.schanuel`）、$p$ 进 Schanuel 界、$e$ 与 $\pi$ 的代数无关、四指数猜想、Leopoldt 秩公式与 Gross–Kuz'min、$\pi$ 与奇 ζ 值的联合代数无关、Hoffman 基与 Zagier 维数公式、曲线周期的无理性指数与逼近界、子空间定理。

换句话说：**这篇的几何机器目前只有自然语言论证，被它推出的数论结论才进了 Lean。**

## 四、Schanuel 猜想

族 [382](catalog-01-number-theory.md)。手稿：*Schanuel's conjecture*（Schanuel 猜想），2026-12-11。

### 摘要

证明 $\mathbb{C}$ 上的 Schanuel 猜想，以及它对每个素数 $p$ 的版本。特别地 $e$ 与 $\pi$ 代数无关；复情形还蕴含四指数猜想。

### 主定理

**定理 1.1**：对任意 $z=(z_1,\dots,z_m)\in\mathbb{C}^m$，

$$\operatorname{trdeg}_{\mathbb{Q}}\mathbb{Q}\bigl(z_1,\dots,z_m,e^{z_1},\dots,e^{z_m}\bigr)\ \ge\ \operatorname{rk}_{\mathbb{Q}}z .$$

**推论 1.2**：$e,\pi,\log\pi,e^{\pi},\pi^{e}$ 代数无关。证明只需对 $\mathrm{i}\pi,\log 2,\pi\log 2$ 用定理 1.1：取虚部消去 $\mathrm{i}\pi$，再把剩下两个的线性关系除以 $\log 2$，就得到 $1$ 与无理数 $\pi$ 的关系，矛盾。

**定理 1.5（微分形式）**：指数图像上的微分形式给出的超越度下界不低于有理秩；等价地，有理秩等于微分 $\mathrm{d}z-\mathrm{d}(\exp z)/\exp z$ 张成空间的维数。

### 证明思路

**写成周期。** 把 $z_j$ 写成沿路径的积分 $\int_1^{e^{z_j}}\mathrm{d}u/u$。这个积分只在路径的回路类上差一个 $\theta=2\pi\mathrm{i}$ 的整数倍，于是「标记路径」成为全部数据的载体。

**算术基本群的作用。** 设 $\Gamma$ 是算术基本群在积分回路与相对同调格上的像。对 $g\in\operatorname{Gal}(\overline{K}/K)$，作用是把回路的一个倍数加到标记路径上；这个倍数可以用 $u\mapsto u^N$ 的提升从端点读出（$N=2^j$，得到 $2^j$ 次根）。这样 Galois 作用就被读成了可计算的整数系数。

**取最短反例。** 假设超越度小于有理秩，并取有理独立的元组里最短的反例。加上 $\theta$ 不会减小亏量：若 $\theta$ 已在有理张成里，两个秩都不变；否则有理秩加一而超越度至多加一。

**jet 过滤与平均阶数。** 在代数群与其局部像的交上按消失阶取过滤。在适配的基下，共轭点处的比较给出「平均截断阶数不超过次数的常数倍，且与截断无关」的上界。若局部像不含群胚，取足够大的截断倍数会让平均阶数超过这个上界，矛盾。

**与原点的关系。** 最后一步在第 7 节：把子群的包含关系拉回原始点，用的正是算术张量几何的周期估计。

### Lean 形式化

`OAI.NumberTheory.Transcendence.schanuel` 与 `OAI.NumberTheory.Transcendence.Schanuel.finrank_span_discrepancy` 分别对应定理 1.1 与微分秩等式；`OAI.NumberTheory.Transcendence.PadicSchanuel.trdeg_ge_rationalRank` 是 $p$ 进版本。`lean/docs/382.md` 还登记了四指数（复、强复、$p$ 进三种形式）、$\log$ 的代数无关、$e+\pi$ 与 $e\pi$、$2^t$ 或 $3^t$ 的超越性、Leopoldt 秩公式、$p$ 单位局部范数的 $\log$ 张成和零超平面，以及 $\pi,\zeta(3),\zeta(5),\dots$ 的联合代数无关与 Hoffman 基。

## 五、指数时间假设被否证

族 [378](catalog-06-computation-combinatorics.md)。手稿：*The Exponential Time Hypothesis is False*（指数时间假设为假），2026-10-25 修订。

### 摘要

给出确定性算法，精确统计任意 $k$-CNF 的满足赋值个数。对每个固定 $k\ge 2$，在 $n$ 变量、$m$ 子句的公式上，算法用多项式空间、亚指数时间运行。由此否定[指数时间假设](@site/docs/math/指数时间假设.md)（ETH）——后者断言判定 $n$ 变量的 3-SAT 在最坏情况下需要 $2^{\Omega(n)}$ 时间。

### 主定理

**定理 1.1**：对每个固定 $k\ge 2$，存在确定性算法，输入 $n\ge 20$ 个声明变量、$m$ 个子句的 $k$-CNF $F$，在

$$(n+m)^{O_k(1)}\,2^{O_k\left(n\log\log n/\sqrt{\log n}\right)}$$

个比特操作内算出 $\#F$，占用 $(n+m)^{O_k(1)}$ 比特空间。对每个固定 $D>0$，在 $m\le Dn$ 的输入上运行时间为

$$(n+m)^{O_{k,D}(1)}\,2^{O_{k,D}\left(n/\sqrt{\log n}\right)}.$$

**推论**：ETH 为假；进一步，ENP 中某个语言在无穷多个输入长度上有超线性电路下界。$\#F>0$ 时标准自归约可逐个变量定出满足赋值；按两个条件计数选位还能得到精确均匀的随机满足赋值。附录 C 给出否证 ETH 的其它推论。

### 证明思路

**把计数变成解方程组。** 第 6 节把 $\#k$-SAT 归约为「若干个稀疏多项式方程组的公共零点计数」——每个子句给一个方程，变量取 $0/1$ 由 $x_i^2=x_i$ 强制。

**共享线性摘要。** 第 3 节用一个「共享线性摘要」把 $n$ 个变量的求和压缩：同一个线性泛函在多个变量上复用，靠的正是重复部分可以合并这一点。

**低次替换形式。** 第 4 节构造低次多项式来替换原来的式子，使次数下降而零点集不变。次数一降，第 5 节的方程组零点计数就可以用更少的枚举。

**有理插值。** 第 6.4 节的有理插值给出指数 $O_k(\rho(n))$，$\rho(n)=n(\log\log n)^2/\sqrt{\log n}=n/(\log n)^{1/2+o(1)}$。

**张量缩并改进指数。** 附录 D 用张量缩并把两个界一起证出来，把 $\rho$ 压到定理 1.1 里的 $n\log\log n/\sqrt{\log n}$。

### Lean 形式化

Lean 登记的声明是 `OAI.Algorithms.SubexponentialSAT.SqrtLogSpace.exact_count_and_sat`（Comparator `SubexponentialSAT.lean`）。**覆盖范围要看清**：Lean 证的是规范编码下 $k$-CNF 的精确计数在 $(L+1)^{O_k(1)}2^{O_k\left(n(\log\log n)^2/\sqrt{\log n}\right)}$ 时间内完成（$L$ 为编码比特长），且每步访问的纸带格数不超过 $(L+1)^{O_k(1)}$——即上面那个 $\rho(n)$ 档位。**定理 1.1 里更锐的 $n\log\log n/\sqrt{\log n}$ 与 $m\le Dn$ 的 $n/\sqrt{\log n}$ 两档，`lean/docs/378.md` 明确注明尚未形式化。**

即便如此，$\rho(n)=n/(\log n)^{1/2+o(1)}$ 已经足以否证 ETH：ETH 要求的是 $2^{\Omega(n)}$。

## 六、强多项式时间线性规划

族 [380](catalog-06-computation-combinatorics.md)。手稿：*Strongly polynomial linear programming*（强多项式线性规划），2026-11-24。同族另一篇推翻多项式 Hirsch 猜想。

### 摘要

给出确定性的强多项式时间[线性规划](https://en.wikipedia.org/wiki/Linear_programming)算法，回答 Smale 第九问题。对任意实系数，步数由变量数与约束数的多项式界定；对有理数据，每个中间数的比特长都是二进制输入长的多项式。方法同时给出凸二次规划的强多项式算法；对有限转向的完全信息 mean-payoff 博弈，确定性情形是强多项式时间，随机情形在二进制有理数据下是多项式比特时间。

### 主定理

**定理 1**：对任意实 $A,b,c$，存在确定性强多项式算法，对 $\max\{c^{\top}x:Ax\le b\}$ 返回下列三种证书之一。

1. **有限最优**：严格互补的原始–对偶对 $x,y$，满足 $s=b-Ax\ge 0$、$y\ge 0$、$A^{\top}y=c$、$s^{\top}y=0$、$s+y>0$（逐分量）。
2. **目标无界**：一个可行点 $x$ 与一条改善射线 $r$，满足 $Ar\le 0$ 且 $c^{\top}r>0$。
3. **不可行**：向量 $y\ge 0$ 满足 $A^{\top}y=0$、$b^{\top}y<0$，且 $\lvert\operatorname{supp}y\rvert\le 1+\operatorname{rank}A$。

计算模型是统一的顺序模型：标量运算只含加、减、乘、除以非零标量、比较与复制，常数只有 $0,1$；索引与显式比特串上的控制操作按比特计费。算法只通过这些标量运算接触输入。算术结论可以推广到任意有序域。

### 证明思路

论证的组织方式是按「价格」走：

- **从部分符号到精确证书**（第 2 节）。先判断哪一侧含见证，再回答价格查询，最后从极端标号学出全部需求。
- **定价法求线性规划**（第 3 节）。互反缩放与可见性给出几何直观，从近似标号走到精确见证，再组装成证书；第 3.4 节单独处理算术与比特长。
- **把几何校准到价格**（第 4 节）。用余子式做消元与回路，维护「线性类型」并在线压缩，再用共同提升把局部信息拼起来。
- **按需做对数压缩**（第 5 节）。先证独立对数的界，再延拓部分答案、抽取公共尺度、逐条应答请求，最后实现符号判定。
- **从极端价格学习**（第 6 节）。把求解写成市场：反馈、放大反馈、在少数槽位上下注、递归投资。这是整篇最像「算法」的部分，也是强多项式界（而非仅多项式界）的来源。

### Lean 形式化

Lean 覆盖的是**有理数据**版本：`OAI.Optimization.LinearProgramming.strongly_polynomial_feasibility` 与 `...strongly_polynomial_optimization`，Comparator `LinearProgramming.lean#L146-L170`。登记的内容是：固定有理 RAM 程序求解 $m\ge 1$ 个约束、$d\ge 1$ 个变量的 $Ax\le b$，指令数为 $m+d$ 的多项式，存储的有理数比特长为输入比特长的多项式；可行性返回可行点或至多 $r+1$ 个非零项的 Farkas 证书（$r=\operatorname{rank}A$），最优化返回不可行证书、相等的原始与对偶最优值，或一个可行点加一条每步单位目标增益的射线。

同族的 Hirsch 反例也已形式化（`Hirsch.lean`）：简单有理多胞形族的面数 $n$ 充分大时维度次多项式、棱直径最终超过 $n$ 的任意固定多项式；即使允许一步跨过维数不超过 $k(n)$ 的面（$k$ 任意正次多项式）仍然如此。

## 七、矩阵乘法指数为九分之四

族 [379](catalog-06-computation-combinatorics.md)。手稿：*The matrix multiplication exponent is nine fourths*（矩阵乘法指数为九分之四），2026-11-24。

### 摘要

证明方阵乘法的指数在每个域上都是 $9/4$。上界已知：对每个 $n\ge 2$，一个形式算术电路乘两个 $n\times n$ 矩阵至少需要 $n^{9/4}/2$ 个乘法或除法门。证明表明更小的指数会把张量网络压得足够紧，从而违反「检验若干独立列表中的各项是否互不相同」的下界。

### 主定理

**定理 1.1**：对每个域 $\mathbb{F}$，方阵乘法的指数 $\omega_{\mathbb{F}}=9/4$。

这里 $\omega_{\mathbb{F}}$ 是使两个 $n\times n$ 矩阵可在 $O_{\mathbb{F},s}(n^s)$ 个标量运算内相乘的实数 $s$ 的下确界，模型是形式算术电路：输入是独立变量，常数在 $\mathbb{F}$ 内，门可加、减、乘或除以非零有理函数，每个输出必须与乘积对应元素作为有理函数恒等。有限域上也用这个约定。

**定量形式**：对每个 $n\ge 2$，任何这样的电路至少需要 $\lceil n^{9/4}/2\rceil$ 个乘法或除法门，**即使线性运算是免费的**。上界侧对每个 $\varepsilon>0$ 给出 $O_{\mathbb{F},\varepsilon}(n^{9/4+\varepsilon})$ 的电路。

文中还给出加权的精确公式：把正权重 $a,b,c$ 按降序记为 $x\ge y\ge z>0$，

$$\omega(\mathbb{F};a,b,c)=x+y+\frac{\bigl[\max\bigl(0,(x+y)z-xy\bigr)\bigr]^2}{4xyz},$$

对偶指数（使 $\omega(\mathbb{F};1,1,t)=2$ 的 $t\in[0,1]$ 的上确界）为 $\alpha(\mathbb{F})=1/2$。

### 证明思路

**上界的来源。** $\omega\le 9/4$ 在 $\mathbb{C}$ 上由 OpenAI 自己给出，随后 Amanov–van den Berg–Zuiddam 推广到每个域（沿用 Lü 对任意特征的延拓）。

**为什么 $9/4$ 是天然的。** 输出有 $n^2$ 个元素，朴素算法要 $n^3$ 次运算；Strassen 的七积恒等式说明共享工作能省下一个幂次。$\omega=2$ 的猜想相当于说能省到几乎不花额外代价——本文证明只能省到 $9/4$，即指数比输出的指数高出恰好四分之一。

**下界的来源。** 张量 $\mathcal{T}_n=\sum_{i,j,k}e_{ij}\otimes e_{jk}\otimes e_{ki}$ 的秩控制乘法门数；把对应因子分组有 $\mathcal{T}_n^{\otimes j}\simeq\mathcal{T}_{n^j}$，所以一个固定矩阵尺寸上的改进可以复用到任意大尺寸。几何边界秩允许张量落在「用给定门数可算张量的 Zariski 闭包」里，渐近秩则是第 $j$ 次根的极限。**更小的 $\omega$ 会让张量网络压缩到违反「$k$ 个独立列表中各项互不相同」这一判定问题的下界**——组合下界反过来给出张量秩下界，这是本篇的核心桥。

**允许除法不改变结论。** 文中另证：允许除法后平方指数不变；任何矩阵乘法电路中乘法与除法门的总数至少是张量在 $\mathbb{F}$ 的代数闭包上秩的一半。

### Lean 形式化

`OAI.MatrixAllFields.MatrixMultiplication.AllFieldMain.omega_lt_source_constant` 对应「每个域上方阵指数为 $9/4$」的核心陈述；Comparator `MatrixExponent.lean#L106-L131` 给出平方、对偶与矩形三种指数的精确公式。**`lean/docs/379.md` 明确注明：每边长 $n$ 的 $\lceil n^{9/4}/2\rceil$ 门数下界尚未形式化。** 也就是说 Lean 目前拿到的是指数值，不是那条逐尺寸的定量下界。

这一族里被形式化的还有：$\mathrm{VF}\subsetneq\mathrm{VBP}\subsetneq\mathrm{VP}\subsetneq\mathrm{VNP}$ 在每个域上的严格包含、哈密顿回路与永久式的电路下界、有限阿贝尔群上傅里叶变换的 $\Omega(n\sqrt{\log n})$ 下界与 $O_\varepsilon(n(\log n)^{1/2+\varepsilon})$ 上界、带上整数乘法的 $n(\log n)^{1/2+o(1)}$ 上界与 Weak ETH 下的匹配下界、$r$-花瓣向日葵的 Erdős–Rado 界。

## 八、Unique Games 定理

族 [102](catalog-06-computation-combinatorics.md)。手稿：*The Unique Games Theorem*（Unique Games 定理），2026-09-23。

### 摘要

证明 Unique Games 猜想。对每个固定的 $\varepsilon,\delta\in(0,1/2)$，给出从 3SAT 到固定有限字母表上 Unique Games 的确定性多项式时间归约，完备性至少 $1-\varepsilon$，可靠性至多 $\delta$。

### 主定理

**定理 1.1（Unique Games 定理）**：对每个固定的 $\varepsilon,\delta\in(0,1/2)$，存在整数 $s\ge 1$ 与确定性多项式时间归约，把 3SAT 实例 $\varphi$ 归约为 $K=\mathbb{F}_2^s$ 上的显式无权 Unique Games 实例 $G_\varphi$，使得

$$\varphi\ \text{可满足}\Longrightarrow\operatorname{val}(G_\varphi)\ge 1-\varepsilon,\qquad \varphi\ \text{不可满足}\Longrightarrow\operatorname{val}(G_\varphi)\le\delta .$$

图是简单二部的，每条约束都是平移 $a(v_e)=a(u_e)+c_e$。字母表、运行时间多项式的次数与常数都只依赖 $\varepsilon,\delta$。

这条定理把 Khot 猜想在常用的边值形式上正面解决，两个误差在选字母表之前独立给定。它给出一大批既有的困难性归约所需的假设，于是 Max-Cut 超过 Goemans–Williamson 常数 $\alpha_{\mathrm{GW}}$、Vertex Cover 低于因子二、Min-UnCut 与有向反馈点集在任何固定常数因子内，全部 NP 困难。

### 证明思路

**真正的困难在哪。** 每条约束只允许一个回复时，还要保住接近一的完备性——这是整篇的技术瓶颈。历史上 PCP 与逼近困难性的链条（FGLSS、Arora–Safra 的证明复合、ALMSS 的常数查询 PCP、Bellare–Goldreich–Sudan 的长码与折叠）都在这一点上卡住。本文以 Håstad 的近可满足奇偶性间隙作为输入困难性。

**潜字母表 gadget**（第 3 节）。二次块、一般的特征空间、级联及其噪声、线性提升与秩损失、商与放大。字母表不是直接给的，而是从一组特征里「潜」出来的。

**外层问题与置换测试**（第 4 节）。加权奇偶方程与位置互异条件、元组/局部答案副本/齐次坐标、精确表键与折叠，最后是潜矩阵测试与完备性。

**矩阵提取与 Fourier 解码**（第 5 节）。核心是「逆短码定理」：从任意满足验证者的证明表出发，先用 Fourier 分析恢复出外层博弈的策略，再去谈附近的码字——这正是 Håstad 那条思路的推广。另有 advice 实验、两种矩阵扰动的比较、取出大量有用行纤维、转移选定切片、解码行 advice。

**干净坐标与可靠性间隙**（第 6 节）。经典投影博弈的重复、干净坐标上 advice 的消失、矩阵博弈的间隙。第 7 节去权重、去重复边，完成归约。

**Grassmann 扩张与完备性障碍**（第 1.3 节）解释了为什么必须绕开「直接构造」这条路。

### Lean 形式化

`OAI.UniqueGamesTheorem.theorem11`（Comparator `UniqueGamesTheorem.lean`）。Lean 版的陈述更具体：字母表是固定的 $\mathbb{F}_2^s$（只依赖误差），每条约束是平移，实例是非空无权简单二部图。

同族另外四条结论也都形式化并被登记：Max-Cut 超过 $\alpha_{\mathrm{GW}}$ 的间隙（含显式正整数缩放）、Vertex Cover 的因子二阈值（对每个整数 $m\ge 4$，可满足输入覆盖密度低于 $1/2+1/m$、不可满足高于 $1-1/m$，且**不把 $P\ne NP$ 作为假设写进陈述**）、Min-UnCut 的任意常数因子间隙、有向反馈点集的任意固定常数因子困难性。

## 九、异种四维球面

族 [381](catalog-05-geometry-topology.md)。手稿：*Exotic four-spheres detected by Khovanov homology*（Khovanov 同调检测出的异种四维球面），2026-12-04。族内另有五篇配套手稿（skein 宽度、打结二维球面、单极子次数、精确 Yamabe 不变量、连通和幺半群）。

### 摘要

否定光滑四维 Poincaré 猜想。构造同伦四维球面，其中「一个环面的反向平行副本对、取任意重数」在有理 skein lasagna 模中给出线性无关的类。每个柄分解都同时需要一维柄与三维柄。挖去一个坐标球的内部得到异种紧四维球，它不能光滑嵌入标准 $S^4$。这些柄与嵌入障碍在连通和任意同伦四维球面后依然成立。文中还把环带 Khovanov 理论里的一个张量范畴等同于 $\mathrm{PGL}_2$ 弧群的 graded 表示，并用这个描述证明各片上的「平方迹的幂」在粘合后仍保持独立。

### 主定理

**定理 1.1**：设 $X_i$ 是所构造序列中的任一个。

1. $X_i$ 中存在一个正规 framed 的定向环面，使得由 $j$ 对平行副本（每对含两个相反定向）构成的曲面，对每个 $j\ge 0$ 都在 $X_i$ 的普通有理 $\mathfrak{gl}_2$ skein lasagna 模中给出线性无关的类。
2. 对任意定向光滑同伦四维球面 $S$，$X_i\#S$ 同胚于 $S^4$ 但不微分同胚于它；$X_i\#S$ 的每个柄分解都同时含一个一维柄与一个三维柄。结论对 $X_i$ 本身同样成立。
3. 从 (2) 中任一球面挖去坐标球的内部，得到异种紧四维球，不能光滑嵌入标准 $S^4$。

第 (1) 条正面回答了 Manolescu 的问题「skein lasagna 模能否检测闭四维流面上的异种光滑结构」；第 (2) 条对 Kirby 问题 4.18 的两种提法都给出否定答案。

### 证明思路

**为什么用闭曲面。** 在同伦四维球里，每个定向曲面在整同调里都是零——同调看不见任何东西。但 Khovanov 同调的局部关系给出的类不是同调类，它能看见光滑结构。这些关系定义了 Morrison–Walker–Wedrich 的普通 $\mathfrak{gl}_2$ skein lasagna 模。

**标准球与构造球的差别。** 在标准 $S^4$ 上，整个构型总落在某个四维球内，在那里求值只剩空曲面的标量倍；在构造出的同伦球上，单个环面的平行副本已经张成无限维空间。

**构造。** 取两个纽结 $K_0,K_1$，各自通过「长纽结的两条平行股的外部乘以圆」进入，这样的片称为 knot bar。对任意纽结选择，得到的闭流形 $X(K_0,K_1)$ 都是同伦球（命题 2.3）——这族因此称为 knot-bar 球。取以 $(2,p)$ 环面纽结为伴随的卫星纽结 $K(p)$，再用满足所有有限素数排除条件的素数对定义 $X_i=X(K(p_{i1}),K(p_{i2}))$。

**检测。** 把环带 Khovanov 理论里的张量范畴与 $\mathrm{PGL}_2$ 弧群的 graded 表示等同；沿四洞页切割，把计算约化为两个映射环面，用扭曲线消解交叉给出真空映射余纤维的下界（定理 11.1）；再限制到更小的代数上与 $N$ 张量，度 $-1$ 没有类能杀掉 $N$ 的度零类，于是第二个单射成立（定理 13.1）。这就是定理 1.2（环面检测），定理 1.1 由它推出。

**持久性。** 柄与嵌入障碍在连通和下保持，靠的是给穿孔指定的复形：它在连通和上的上同调要么无限维、要么为零，两种情形都排除「没有一维柄的柄分解」（定理 F:6.9）。第 (3) 条留开了光滑 Schoenflies 问题。

### Lean 形式化

形式化的是**「光滑四维 Poincaré 猜想在四维为假」这一否定陈述**（`SmoothPoincare.lean#L35-L42`，`lean/docs/381.md`），覆盖该族六篇手稿。

要紧的一点：`lean/docs/381.md` 明确写出 **Lean 的证明与论文的论证不同**。Lean 走的是精确 Yamabe 不变量那篇的路子——用环面填充造出与标准四维球同胚的光滑流形，再用非阿贝尔单极子计数**直接**排除它与标准球的微分同胚，不去算 Yamabe 不变量。所以这里形式化核验的是结论，不是本页这一篇的 Khovanov 论证。

## 十、正特征除子的 Tate 猜想

族 [386](catalog-01-number-theory.md)。手稿：*The Tate conjecture for divisors in positive characteristic*（正特征下除子的 Tate 猜想），2026-12-19。**全文翻译见 [tate/index.md](tate/index.md)**（14 节，原稿 79 页）。族内另三篇为 *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$*、*Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*、*The Riemann hypothesis for elliptic curves over $\mathbb{Q}$ and their symmetric powers*。其中第一篇已出分章译本第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16 章：[bsd/index.md](bsd/index.md)。

### 摘要

证明正特征有限生成域上光滑射影簇的除子 Tate 猜想。在有限域上，结论对每个可逆素数整系数成立。由此对整体函数域上所有阿贝尔簇推出完整的 Birch–Swinnerton-Dyer 公式与 Tate–Shafarevich 群的有限性。

### 主定理

**主定理（除子 Tate 猜想）**：设 $Y$ 是特征 $p>0$ 的有限生成域 $K$ 上任意维数的光滑射影簇。对每个素数 $\ell\ne p$，循环映射
$$
c_1\colon\operatorname{Pic}(Y)\otimes_{\mathbb Z}\mathbb Q_\ell\longrightarrow H^2_{\text{ét}}(Y_{\bar K},\mathbb Q_\ell(1))^{\operatorname{Gal}(\bar K/K)}
$$
是满射。若 $K$ 有限，则把 $\mathbb Q_\ell$ 换成 $\mathbb Z_\ell$ 后仍为满射。

**定理 1.1（有限域上的曲面）**：对有限域 $k_0$ 上的光滑射影曲面 $S$ 与每个在 $k_0$ 中可逆的素数 $\ell$，循环映射把 $\operatorname{Pic}(S)\otimes\mathbb Z_\ell$ 满射到几何 Frobenius 不变元上，并且 $-\operatorname{ord}_{s=1}\zeta(S,s)=\rho_S$。

**定理 1.2（Birch–Swinnerton-Dyer）**：对整体函数域 $K$ 上的每个阿贝尔簇 $A$，群 $\text{Ш}(A/K)$ 有限（包括特征 $p$ 主成分），$\operatorname{ord}_{s=1}L(A,s)=\operatorname{rk}A(K)$，且首项系数满足 (1.1) 的完整公式。

### 证明思路

证明使用[算术张量几何](atg/index.md)的框架：从假想的非代数 Tate 类出发得到阶数任意大的 Brauer 类；非零 Brauer 类迫使某些截面空间消失，转化为上同调复形某个微分的秩下降；张量幂把秩下降放大成占据几乎全空间的核；由此构造通信代价过低的交换协议，与通信复杂性下界矛盾。实现这一路线需要 §2–§12 的矩阵秩检测、交处过渡矩阵、扭曲丛一致估计、Frobenius 图限制、半稳定模型与标架恢复，最后在 §13 把曲面公式接到 BSD 首项系数，在 §14 处理有限域上的整系数断言与一环情形。

### Lean 形式化

`lean/docs/386.md` 覆盖该族四篇的部分陈述：$\mathbb{Q}$ 上椭圆曲线的 BSD 秩猜想（`BSD.lean`）、数域上阿贝尔簇 Tate–Shafarevich 群有限性（`ShaAV.lean`）与每条素数处 $p$-主 Selmer 余秩等于 Mordell–Weil 秩、$\mathbb{Q}$ 上椭圆曲线的黎曼假设、整体函数域上完整 BSD 公式与 Tate–Shafarevich 群有限性（`FunctionFieldBSD.lean`）；对有限域上维数至多二的光滑射影概形，除子循环映射的像等于几何 Frobenius 不变元，同时覆盖有理系数与整系数（`TateDivisorsSurface.lean`）。**未进 Lean 的部分**：第三篇对高阶对称幂的黎曼假设扩张，以及第四篇把 Tate 猜想推广到任意维数与正特征有限生成域的超曲面情形。

## 读这十篇时要注意什么

- **常数是显式的但极大。** abc 的 $\operatorname{tow}_6(10^{15}N)$ 是六层幂塔，定理 D 的界是三重指数；指数时间假设那一篇的算法虽然亚指数，常数却不可实际运行。这些结果的价值在「存在性」，不在「可实用性」。
- **形式化覆盖 ≪ 论文声明。** 本页已逐篇注明差额：ERH、abc、Schanuel、Unique Games 的覆盖相对完整；算术张量几何的核心机器没有进 Lean；ETH 只进 Lean 了较弱的 $\rho$ 档；矩阵乘法只进 Lean 了指数值，没进逐尺寸的定量下界；四维球面进 Lean 的是另一条证明路线。
- **两处「同一台机器」。** 算术张量几何既是 Schanuel 与 ERH 的证明工具，又是 abc 显式阈值的来源；矩阵乘法的下界与 Unique Games 的困难性都用组合判定问题反过来约束代数对象。仓库里「一篇供机器、几篇给结论」的结构相当普遍，这也是结果族这个组织方式的由来。
- **回溯原文。** 引用时回到 `preprints/` 下对应目录的 `paper.pdf` 与该目录的 BibTeX 块，并查 `history.md` 里是否有修订或撤回归档。本页只是转述。
