---
title: 近似 search SVP 归约到 SIS、SIVP，量子归约到 LWE 与 GapSVP
sidebar_position: 6
tags: [AI数学, Anthropic, Claude, Lean, 格密码, LWE, SIS, 归约]
---

# 近似 search SVP 归约到 SIS、SIVP，量子归约到 LWE 与 GapSVP

> 原文：*Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP*
> 作者：Anthropic（Claude）· 2026 年 11 月
> 仓库：`anthropics/formal-math/lattices/papers/02-search-svp-to-sis-and-lwe.pdf`
> 与另三篇互为姊妹篇；本页为摘要与概览的全译，正文各节作提要

## 摘要

Ajtai 到短整数解问题（SIS）、Regev 到带误差学习问题（LWE）的最坏情形到平均情形归约，被推广到**低于平滑参数**的高斯宽度。秩 $n$ 与 $n-1$ 的 search 版最短向量问题与最近向量问题（SVP、CVP），在 $\tilde O(\beta\sqrt n)$ 因子内经典地归约到「$n$ 行、范数界 $\beta \le \mathrm{poly}(n)$、模 $q \ge \tilde O(\beta\sqrt n)$」的 SIS。$\tilde O(n/\alpha)$ 以内的 search SVP 量子地归约到维数 $n$、噪声率 $\alpha$、$\alpha q \ge 2^n$ 的 search 与判定 LWE——正是 Regev 定理的参数。这回答了 Lyubashevsky 与 Micciancio 就基于 SIS 的原语提出的问题，并在量子情形下回答了加密方面的问题；此前只知道对特殊格（如 $\lambda_2 \ge \mathrm{poly}(n)\lambda_1$ 者）的归约。基于 search CVP 的加密见姊妹篇《对偶攻击的逆命题，以及小噪声率下 SIVP 与 LWE 的量子等价》。

在秩 $n$ 中，$\tilde O(n^{3/2})\gamma^2$ 以内的 search SVP 经典地归约到秩 $n$、因子 $\gamma$ 内的最短独立向量问题（SIVP）；$\tilde O(n^{3/2})\gamma$ 以内的 search SVP 量子地归约到秩 $O_c(n)$、因子 $\gamma \le n^c$ 内的判定版 GapSVP。$O(n^g)$ 以内的 SIVP 与 $\tilde O(n^{3/2})g^2$ 以内的 search SVP 经典地归约到秩 $n$ 的随机整数格上 $g$ 以内的 Hermite-SVP。列数与样本数都是多项式的，成功概率与优势是反多项式的，量子归约把给定算法作为电路接收。

## 概览

若干从最坏情形格问题到 SIS、LWE 的归约，会在「由高斯样本模格所得的陪集」构成的实例上查询神谕，并迭代地减小这些样本的宽度。Ajtai 的迭代（在其高斯形式中）与 Regev 的迭代，都在宽度降到格的平滑参数时终止——因为在此之下，查询的分布不必与平均情形问题实例的分布统计接近。于是在秩 $n$ 的格中，它们找到 $n$ 个线性无关的向量，其范数由平滑参数界定，但未必能找到一个范数在**第一最小值的多项式因子内**的非零向量：对格 $L = \mathbb{Z}x + T\mathbb{Z}^{n-1}$（$x$ 短且正交于 $T\mathbb{Z}^{n-1}$，$T$ 很大），它们保证的范数界是 $T$ 的多项式倍。此前只对特殊格类（如 $\lambda_2 \ge \mathrm{poly}(n)\lambda_1$ 者，上述格在 $T \ge \mathrm{poly}(n)\|x\|$ 时属此类）用进一步论证得到「多项式因子内的 search SVP 归约到 SIS」。

本文把两个迭代都推进到平滑参数**之下**——神谕在此可以任意行为：Ajtai 的迭代在第一部分，以及对与输入格同秩的随机整数格的查询在第二部分；Regev 的迭代在第三部分。

### 文献中的问题

- Lyubashevsky 与 Micciancio 问：密码学能否建立在 search SVP 或 CVP 的最坏情形困难性之上。定理 A 对基于 SIS 的原语回答了该问题。加密方向的归约是量子的：定理 C 把 search SVP 归约到 LWE，逼近因子 $\tilde O(n/\alpha)$，条件 $\alpha q \ge 2^n$，即 Regev 定理的参数。借助定理 11.1 与从 SIS 到判定 LWE 的量子归约，Regev 的 LWE 加密体制（Regev 参数、对抗无量子 advice 的电路）的 IND-CPA 安全性可建立在 $\tilde O(n^{3/2})$ 以内 search CVP 的最坏情形量子困难性上。
- 近似 SVP 的 search-to-decision 归约在若干文献中被提出。推论 18.2 给出一个量子归约：对 $\gamma \le n^c$，损失 $\tilde O(n^{3/2})$ 因子，秩增大一个只依赖 $c$ 的因子。
- 从 $\mathrm{SVP}_{\mathrm{poly}(\gamma,n)}$ 到 $\mathrm{SIVP}_\gamma$ 的**保维数**归约见定理 B(b)。结合既有归约，它说明近似 search 问题 SVP、SIVP、SMP、SAP、CVP 通过经典归约互相归约，秩改变至多 1，逼近因子为 $\mathrm{poly}(n,\gamma)$（推论 17.5）。
- 同秩下从 $\mathrm{SVP}_\gamma$ 到 $\mathrm{SIVP}_\gamma$ 的确定性归约见文献的公开问题；定理 B(b) 与推论 18.2 的归约不保持逼近因子。若存在对所有 $n^c$ 到 $2^n$ 之间的二的幂 $\gamma$ 都适用、同秩、多项式时间的黑箱归约，则多项式因子内的 SVP 与 SIVP 可由量子算法在 $n^{O(\log n)}$ 乘输入比特长度多项式的时间内求解。

### 方法的非形式描述

三个部分中，归约都从欧几里得空间的**闭子群**中抽取高斯样本 $g$（即关于 Haar 测度密度正比于 $e^{-\pi\|g\|^2}$ 的随机点），并在「对格 $\Lambda$ 的平移不变的某函数在 $g$ 处的值」上查询神谕。设 $\Phi(g)$ 是给定 $g$ 时神谕成功的条件概率（查询与回答满足归约可检验的某固定条件），令

$$
G = 2\pi\,\mathbb{E}\big[\Phi(g)(gg^{\mathsf{T}} - \mathbb{E}\,gg^{\mathsf{T}})\big],
$$

这是归约自己能估计的矩阵。对每个神谕有两条事实：

- **正交性**（引理 5.5）。若 $w$ 落在 $\Lambda$ 的某个平滑参数低于 $1/\sqrt2$ 的子格的张成中，则 $Gw \approx 0$：在给定查询、神谕回答与该子格下的 $g$ 陪集的条件下，$g$ 在该陪集上是离散高斯，而其宽度超过该子格平滑参数的 $\sqrt2$ 倍，故 $g$ 在该子格张成上的分量的一、二阶矩接近同宽连续高斯者。
- **导数**（引理 5.7）。若 $g = M_t^{\mathsf{T}}y$，其中 $M_t$ 关于 $t$ 连续可微且可逆、$y$ 在固定子群中、且给定 $y$ 时神谕成功的条件概率不依赖 $t$，则 $\frac{d}{dt}\mathbb{E}\Phi(g)$ 是 $G$ 的线性函数。例如 $g = y/\sigma$ 时 $\operatorname{tr}G = \sigma\frac{d}{d\sigma}\mathbb{E}\Phi(g)$，即似然比方法的公式。

设 $M$（秩至多 $n$）是构造 $\Lambda$ 所用的格。若神谕成功概率 $\mathbb{E}\Phi(g)$ 在某宽度处比在大宽度处小得多，则某中间宽度处 $\operatorname{tr}G$ 至少等于两个概率之差除以宽度比的自然对数；于是 $G$ 的某列范数至少是这个下界的多项式分之一，且该列与 $N$（$M$ 在较小宽度的适当倍数处**光滑**的最大子格）**近乎正交**。这一论证在 Hardt–Woodruff 对线性 sketch 的攻击中有对应物。这里「在 $s$ 处光滑」是「平滑参数至多 $s$」的变体；在 $s$ 处光滑的子格之和仍在 $s$ 处光滑，最大的光滑子格构成一个滤链，它是 Stuhler 与 Grayson 典范滤链的类比。

随后沿这样的列把 $M$ 放大 2 倍：行列式加倍，而 $N$ 张成上的范数增加至多 $1 + O(n^{-2})$ 倍。于是把 $N$ 换成放大后的像，$\det(M/N)$ 每次放大都增长至少一个大于 1 的常数因子。每次放大后计算 $M$ 的 LLL 归约基，只要最后一个 Gram–Schmidt 向量的范数超过固定界就删去最后一个向量；这保持 $N \subseteq M$ 并给出 $\det(M/N)$ 的上界。故至多 $O(n^2)$ 次放大（定理 4.5）。若神谕成功概率在两个宽度处相差不大，则神谕的回答如已知归约那样给出短向量，其张成包含 $N$；或在第一、三部分中，另一个由二阶矩构成的矩阵有非零列近乎正交于 $N$，此时沿该列放大 $M$。第一、二部分中，若短向量的张成是 $\mathrm{span}\,M$ 的真子空间，则沿 $\mathrm{span}\,M$ 中与该子空间（从而与 $N$）正交的非零向量放大 $M$（算法 6.4）；第三部分中短向量的张成就是 $\mathrm{span}\,M$（命题 22.2）。每次放大后迭代重新开始，宽度由 $M$ 的归约基决定，且不降到某个固定数 $s$ 的倍数以下。对每个 $s$，上述放大与删除的陈述、从而 $O(n^2)$ 的界，都在把 $N$ 换成「输入格在 $s$ 处光滑的最大子格经迄今放大的像」后成立；该像在所有这些宽度处含于 $N$。只用到多项式多个 $s$（§1.3、推论 4.6）。

三部分的差别在神谕或电路、以及查询本身：

- **第一部分**。点 $g$ 是 $n\times m$ 矩阵，其列是除以宽度后的离散高斯样本，$gg^{\mathsf{T}}$ 是 $n\times n$ 矩阵积，神谕解 $\mathrm{SIS}_{n,m,q,\beta}$。除以宽度后，$\Lambda$ 由「列落在 $M$ 中的矩阵」组成；引理 5.5 用于「列落在 $N$ 中」的子格，并给出对 $N$ 张成中的 $w$ 有 $Gw \approx 0$。此时神谕的回答若给出短向量，其张成含 $N$，于是得到定理 A 的结论。
- **第二部分**。平移与缩放后，点是以单位矩阵某倍为中心的 Gaussian 矩阵，查询是 $M$ 的一个随机子格（或其对偶）在该矩阵各列所定坐标下的版本。这里 $\Lambda$ 依赖查询；在矩阵接近其中心的集合上，给定查询时点的各取值的条件概率近似正比于 $\Lambda$ 某陪集上离散高斯者（定理 14.4）。在用小宽度的归约（§17）中，只有当回答同时给出 $M$ 的随机子格的一个短非零向量与它的对偶的 $n$ 个短线性无关向量时，才称回答**有效**（算法 14.1）；二者构成一对原–对偶（定义 17.1）。
- **第三部分**。点是 $(z/\sigma, e/\chi)$，$z$ 是宽度 $\sigma$ 的离散高斯样本、$e$ 是宽度 $\chi$ 的高斯误差，由此构成 LWE 样本形如 $(A, As + e)$ 的实例；Regev 的经典步在这里被换成其量子步的推广形式。

### 主要定理

**定理 A**（从近似 search SVP、CVP 到 SIS 的归约）。存在绝对常数 $C$：设 $n \ge 2$、$m \ge 1$、$q \ge 2$ 为整数，$\beta \ge 1$ 且 $\beta^2 \in \mathbb{Z}$，$\delta \in (0,1]$ 为有理数，$q \ge C\beta\sqrt n\log n$，$\varepsilon = (\delta/(nm))^C$。则对任何成功概率至少 $\delta$ 的 $\mathrm{SIS}_{n,m,q,\beta}$ 神谕，存在两个经典概率算法，各自以至少 $1 - 2^{-n}$ 的概率成立：

- **(a)** 给定非奇异 $B \in \mathbb{Q}^{n\times n}$，第一个算法找到 $L = B\mathbb{Z}^n$ 的线性无关向量 $v_1,\dots,v_n$，使对 $L$ 的每个非零子格 $L'$ 都有 $L' \subseteq \mathrm{span}\{v_i : \|v_i\| \le C\beta n\,\eta_\varepsilon(L')\}$；并且这些向量在 $C\beta\sqrt{n\log(nm/\delta)}$ 因子内逼近 $L$ 的**最小值滤链**。
- **(b)** 给定非奇异 $B_0 \in \mathbb{Q}^{(n-1)\times(n-1)}$ 与 $t \in \mathbb{Q}^{n-1}$，第二个算法找到 $L_0 = B_0\mathbb{Z}^{n-1}$ 的向量 $v$，使 $\|v - t\| \le C\beta\sqrt{n\log(nm\beta/\delta)}\min_{x\in L_0}\|x - t\|$。

对每个神谕，第一个算法的时间是输入比特长度、$m$、$1/\delta$ 的多项式，第二个是输入比特长度、$m$、$1/\delta$、$\beta$ 的多项式。

**定理 B**（保维数归约）。存在绝对常数 $C$：设 $n \ge C$，$g > 0$、$\gamma \ge 1$、$\delta \in [2^{2-n}, 1]$ 为有理数。则存在三个经典概率算法，输入这些数、秩 $n$ 的格 $L$ 的基 $B \in \mathbb{Q}^{n\times n}$ 与一个神谕的访问权，运行时间为输入比特长度与 $1/\delta$ 的多项式，各自以至少 $1 - 2^{-n}$ 的概率成立：

- 秩 $n$ 中，$\tilde O(n^{3/2})\gamma^2$ 以内的 search SVP 归约到 $\gamma$ 以内的 SIVP；
- 秩 $n$ 中，$\tilde O(n^{3/2})\gamma$ 以内的 search SVP 归约到 $\gamma \le n^c$、秩 $O_c(n)$ 内的判定 GapSVP；
- $O(n^g)$ 以内的 SIVP 与 $\tilde O(n^{3/2})g^2$ 以内的 search SVP 归约到秩 $n$ 的随机整数格上 $g$ 以内的 Hermite-SVP。

**定理 C**（从近似 search SVP 到 LWE 的量子归约）。存在绝对常数 $C$ 与量子算法：设 $n, k \ge 2$、$m \ge 1$、$q \ge 2$ 为整数且 $n \le k$，$\alpha \in (0,1)$、$\delta \in (0,1]$ 为有理数，$\alpha q \ge 2^n$，$\varepsilon = (\delta/(nm\ln(2/\alpha)))^C$。给定 $k, m, q, \alpha, \delta$、作为电路的 $\mathrm{LWE}_{k,m,q,\alpha}$ 的 $\delta$-求解器或 $\delta$-区分器、其 advice 的拷贝、以及秩 $n$ 的格 $L \subset \mathbb{Q}^n$ 的基，算法以至少 $1 - 2^{-n}$ 的概率找到 $L$ 的线性无关向量 $v_1,\dots,v_n$，其范数满足 $\tilde O(n/\alpha)$ 的界——即 Regev 定理的逼近因子与噪声率条件。

## 各节内容提要

| 节 | 内容 |
| --- | --- |
| §1–§5 | 第一部分：平滑滤链的定义与性质、由近乎正交向量得平滑滤链、模格的高斯样本、正交性与导数两条引理。 |
| §6–§8 | 第一部分的算法，以及定理 A(a)、(b) 的证明。 |
| §9–§12 | 第二部分：随机整数格上的归约、有效回答与原–对偶对、Hermite-SVP。 |
| §13–§18 | 第二部分的算法与定理 B(b)、推论 18.2（search-to-decision）。 |
| §19–§22 | 第三部分：Regev 量子步的新形式（用高斯质量上界代替「对偶第一最小值很大」的承诺）、二阶矩、LWE 归约与定理 C。 |
| §3–§6、§13–§16、§19–§22 | 定理 A、B、C 的依赖关系（原文 §1 末给出完整对照）。 |

## 与站内词条的关联

- 格、Gram 矩阵与最短向量：[格子](../../../../math/格子.md)、[格拉姆矩阵](../../../../math/格拉姆矩阵.md)、[闵可夫斯基定理](../../../../math/闵可夫斯基定理.md)
- 数域与理想（第四部分姊妹篇的设定）：[代数数域](../../../../math/代数数域.md)、[理想](../../../../math/理想.md)、[代数数域的判别式](../../../../math/代数数域的判别式.md)

## 译注

1. 本文的核心创新是把 Ajtai 与 Regev 的迭代推到**平滑参数以下**——以往归约都在此处止步，因为在平滑参数之下查询分布不再统计接近平均情形实例。代价是神谕可以任意行为，因此归约必须从二阶矩（矩阵 $G$）中榨取信息。
2. 「smoothness at $s$」（在 $s$ 处光滑）与「smoothing filtration」（平滑滤链）是本文自创术语，后者是 Stuhler–Grayson 典范滤链的类比；姊妹篇《银河级拟多项式量子算法》第三部分正是计算典范滤链。
3. 定理 A(a) 中的「最小值滤链」指按逐次最小值给出的子格链，归约不仅找到短向量，还逼近这条链，这一点比通常的 SVP 归约更强。
4. 本页译摘要与概览；§1–§22 的技术证明与附录未逐段翻译。
