---
title: OpenAI 数学成果（2025.12–2026.12）
sidebar_position: 1
tags: [AI数学, OpenAI, Lean]
---

# OpenAI 数学成果（2025.12–2026.12）

近一年来，OpenAI 主要依托未公开的内部前沿推理模型及大规模并发智能体集群（agent swarms），在开放数学研究问题、理论计算机科学以及批量预印本生成方面密集发布成果。其多数公开手稿与形式化代码集中托管在 GitHub 仓库 [openai/math](https://github.com/openai/math) 中。

## 近一年成果总表

| 时间 | 成果 / 事件 | 核心结论与方法 | 核验状态 | 论文 / 代码链接 |
| --- | --- | --- | --- | --- |
| 2026-02 | **First Proof 研究级难题测试** | 针对 Mohammed Abouzaid、Martin Hairer、Daniel Spielman 等数学家提出的 10 道未公开前沿研究问题，内部模型给出自动证明尝试供专家评估 | 专家逐题评议，部分题给出正确或可行路径 | 挑战基准论文：[arXiv:2602.05192](https://arxiv.org/abs/2602.05192) |
| 2026-05-20 | **否证 Erdős 平面单位距离猜想** | 借助无限类域塔与 Golod–Shafarevich 定理等代数数论工具，构造出超越 $n^{1+o(1)}$ 的无穷族点集（达到 $n^{1+\delta}$），否证 1946 年提出的平面单位距离猜想 | 已获 Noga Alon、Thomas Bloom、W.T. Gowers、Will Sawin 等数学家复核确认 | 专家核验分析：[arXiv:2605.20695](https://arxiv.org/abs/2605.20695) |
| 2026-09-08 | **Navier–Stokes 有限时间奇点** | 约 10,000 个并发智能体运行约 88 小时，给出带光滑外力的三维不可压[纳维-斯托克斯方程](../../../math/纳维-斯托克斯方程.md)可形成有限时间奇点的论证及 Lean 4 形式化 | 存在与 Euler 方程工作相关的优先权争议；自然语言与 Lean 代码等价性受学术界审视 | 代码仓库：[openai/NavierStokesAndEuler](https://github.com/openai/NavierStokesAndEuler)；方法讨论：[arXiv:2610.08144](https://arxiv.org/abs/2610.08144) |
| 2026-10-06 | **“数学末日”（Mathocalypse）722 篇批量发布** | 在 GitHub 一次性释放 722 篇数学手稿，覆盖约 4,000 个开放问题中的 300–370 余项进展，涉及准黎曼猜想（西格尔零点）、Unique Games 猜想、Kakeya 猜想等，部分附 Lean 形式化 | 规模庞大，仅极少数分篇完成初步人工审阅，其余待社区逐步核验 | 总仓库：[github.com/openai/math](https://github.com/openai/math) |
| 2026-11-24 | **方阵乘法指数 $\omega = 9/4$** | 发布预印本 *The matrix multiplication exponent is nine fourths*，声称在任意域上证明方阵乘法渐近指数 $\omega = 9/4$（$2.25$），并给出对应算术电路下界与 Lean 形式化 | 预印本与 Lean 文件已公开，仍待同行深度审查 | 预印本与源码：[github.com/openai/math](https://github.com/openai/math) |
| 2026-12-12 | **12 篇重大猜想预印本集中发布** | 以“算术张量几何”等框架发布 12 篇手稿（落款 12 月 11 日），覆盖[扩展黎曼猜想](../../../math/扩展黎曼猜想.md)、abc 猜想、Schanuel 猜想、Vojta 猜想、Zilber–Pink 猜想、Mumford–Tate 猜想等 | OpenAI 标明属“原始研究数据”，仓库核心结论约 42% 已有 Lean 形式化；Andrew Sutherland 等人正对 Lean 部分开展自动化核验，自然语言全文尚待同行评审 | 预印本与 Lean 源码：[github.com/openai/math](https://github.com/openai/math) |
| 2026-12-15 | **族 385：比尔猜想与强幂级数（4 篇）** | 证明比尔猜想并提出三阶素数的显式高度界，同时解出 Nagell–Ljunggren 方程与有理数上的带符号 Catalan 方程；配套两篇给出同时阿代尔比较与射影直线上的绝对谱高度不等式 | 前三篇已出中文全文译本；第四篇《Erdős–Mollin–Walsh 猜想与强幂级数中的间隙》尚未翻译 | 全文：[比尔猜想](beal/index.md) · [同时比较](sim/index.md) · [高度不等式](abs/index.md)；源码：[github.com/openai/math](https://github.com/openai/math) |
| 2026-12-19 | **族 386：Birch–Swinnerton-Dyer 秩猜想与 Tate–Shafarevich 群（4 篇）** | 证明 $\mathbb{Q}$ 上每条椭圆曲线的 BSD 秩猜想、数域上阿贝尔簇 Tate–Shafarevich 群有限性、$\mathbb{Q}$ 上椭圆曲线及其对称幂的黎曼假设；正特征除子的 Tate 猜想推出整体函数域上完整 BSD 公式与 Tate–Shafarevich 群有限性 | 已出《正特征除子的 Tate 猜想》全文译本；《$\mathbb{Q}$ 上椭圆曲线的 Birch–Swinnerton-Dyer 猜想》已出第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16 章分章译本；另两篇待译 | 译本：[Tate 猜想](tate/index.md) · [BSD 分章译本](bsd/index.md)；源码：[github.com/openai/math](https://github.com/openai/math) |

## 2026 年 12 月 12 篇预印本分组结构

OpenAI 在 `openai/math` 仓库中将 12 月 12 日新增的手稿划分为三个结果族（Result Families）：

1. **Family 384（扩展黎曼猜想，1 篇）**：约 145 页手稿，声称证明任意数域上[戴德金 $\zeta$ 函数](../../../math/戴德金ζ函数.md)的[扩展黎曼猜想](../../../math/扩展黎曼猜想.md)（取有理数域即蕴含古典[黎曼猜想](../../../math/黎曼猜想.md)）。
2. **Family 383（丢番图问题，3 篇）**：包含数域上 **abc 猜想**的显式上界证明、有效截断版 **Vojta 猜想**（可推强 Bombieri–Lang 猜想），以及混合志村簇上的有效 **Zilber–Pink 猜想**。
3. **Family 382（超越数论，8 篇）**：基于“算术张量几何”框架，声称证明 **Schanuel 猜想**及其 $p$ 进版本、阿贝尔簇的 **Mumford–Tate 猜想**、**Leopoldt 与 Gross–Kuz'min 猜想**，以及奇 $\zeta$ 值的代数无关性等。

### 2026 年 12 月 14 日新增：Family 385（4 篇）

族 385（比尔猜想与强幂级数）含四篇手稿：证明比尔猜想的《比尔猜想与三阶素数》、提供同时比较框架的《同时阿代尔比较与算术张量几何》、给出射影直线上逼近界的《射影直线上的绝对谱高度不等式》，以及《The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions》。前三篇已出全文中文译本：[beal](beal/index.md)、[sim](sim/index.md)、[abs](abs/index.md)。

### 2026 年 12 月 19 日新增：Family 386（4 篇）

族 386（Birch–Swinnerton-Dyer 秩猜想与 Tate–Shafarevich 群）含四篇手稿：*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$*、*Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*、*The Riemann hypothesis for elliptic curves over $\mathbb{Q}$ and their symmetric powers*，以及 *The Tate conjecture for divisors in positive characteristic*。第四篇已出全文中文译本：[tate](tate/index.md)；第一篇《On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$》已出分章译本第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16 章：[bsd](bsd/index.md)（其余章节续出）。该族四篇互相引用：正特征除子 Tate 猜想在整体函数域上给出所有阿贝尔簇的完整 BSD 公式与 Tate–Shafarevich 群有限性；对称幂的黎曼假设、数域上 Tate–Shafarevich 群有限性与 BSD 秩猜想则共享算术张量几何的估计。

## 后续分篇规划

随学术界核验推进，高关注度单项可从本总览拆分为独立词条：

* `navier-stokes-singularity.md`
* `matrix-multiplication.md`
* `dec-2026-preprints.md`
