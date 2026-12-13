---
title: anthropics/formal-math 仓库与论文总览
sidebar_position: 1
tags: [AI数学, Anthropic, Claude, Lean, 计算复杂性, 格密码]
---

# anthropics/formal-math 仓库与论文总览

[anthropics/formal-math](https://github.com/anthropics/formal-math) 是 Anthropic 公开的 **Lean 4 机器核验形式化仓库**。每个子目录都是一个独立的 Lake 工程，自带工具链锁定版本、README 与构建说明，并遵循 [Palomar](https://palomar-registry.org/) 提交模板：工程根目录下放 `Challenge.lean`（陈述待证命题）、`Solution.lean`（给出证明）、`comparator.json` 与 `formalization.yaml`。CI 通过 `lake build` 加 Palomar 的验收检查（独立 `nanoda` 内核 + `landrun` 沙箱）判定工程是否通过，要求在被信任的陈述文件之外**零 `sorry`**。

## 六个工程

| 工程 | 命题 | Lean / Mathlib |
| --- | --- | --- |
| `zeta23/` | [黎曼 ζ 函数](../../../../math/黎曼ζ函数.md)至少三分之二的零点单重且落在临界线上（Alpöge–Furman，arXiv:2608.13637） | v4.33.0-rc2 / v4.33.0-rc2 |
| `3sum-apsp/` | 字 RAM 上的程序用 $O(n^{1.9992})$ 步解 3SUM，用 $O(n^{2.99942})$ 步解 (min,+)-乘积与 APSP（Alman–Vassilevska Williams，arXiv:2610.06783） | v4.33.1 / v4.33.1 |
| `eth/` | 一台确定性图灵机用 $2^{O(\min\{k^2n\log\log n/\sqrt{\log n},\,km/\sqrt{\log m}\})}$ 步数完每个 $k$-CNF 的满足赋值，从而**否证指数时间假设 ETH**（Claude 撰写，论文见本目录） | v4.33.1 / v4.33.1 |
| `vp-vnp/` | 任意域上哈密顿回路多项式、以及特征不等于 2 时永驻式所需门数超过 $m^{c(\log m)^{1/3}}$，故 **$VP \ne VNP$**（Claude 撰写，论文见本目录） | v4.33.1 / `0df444a` |
| `lattices/` | 四篇格问题与格密码论文的主定理，含整数格与模格上的银河级拟多项式量子算法（Claude 撰写，四篇论文见本目录） | v4.34.1 / `d13f23b7` |
| `isp-hilbert-spaces/` | $\ell^2$ 上存在有界算子，其闭不变子空间只有 $\{0\}$ 与 $\ell^2$，故可分复[希尔伯特空间](../../../../math/泛函分析.md)上的**不变子空间问题答案为否**（Claude 撰写，论文见本目录） | v4.34.1 / v4.34.1 |

## 两类工作

仓库里的工作性质并不相同，读论文前值得分清：

1. **对人类已发表论文的形式化**：`zeta23/` 与 `3sum-apsp/` 只包含 Lean 代码，不附人类可读论文。它们的原文在 arXiv 上（例如上表的 arXiv 编号），仓库做的是把别人的证明逐条搬进 Lean 并交付机器核验。
2. **Claude 撰写的原始论文**：`eth/`、`vp-vnp/`、`isp-hilbert-spaces/`、`lattices/` 四个目录里直接附带 `paper.pdf`（`lattices/` 为 `papers/` 下的四篇 PDF），作者署名 Claude / Anthropic，正文以自然语言写出，同时给出 Lean 形式化。**本目录翻译的就是这七篇**（`isp` 另有 `paper.tex` 源码，译文以这份源码为准）。

## 本目录的七篇译本

| 词条 | 原文 | 领域 | 结论 |
| --- | --- | --- | --- |
| [$\ell^2$ 上不变子空间问题的反例](./isp-hilbert-spaces.md) | *A counterexample to the invariant subspace problem on $\ell^2$* | 泛函分析 | $\ell^2$ 上存在无真闭不变子空间的有界算子 |
| [3-SAT 的 $2^{o(n)}$ 时间算法](./eth.md) | *A $2^{o(n)}$ time algorithm for 3-SAT* | 计算复杂性 | 否证 ETH 与 SETH，进而推翻 #ETH |
| [任意域上 $VP \ne VNP$](./vp-vnp.md) | *$VP \ne VNP$ over every field* | 代数复杂性 | 永驻式与哈密顿回路多项式的超多项式下界 |
| [整数格与模格上的银河级拟多项式量子算法](./lattices-01-quantum-algorithms.md) | *Galactic quasi-polynomial quantum algorithms for integral and module lattices* | 格密码 / 量子算法 | 离散高斯采样、正交分解、模格上的 SVP/SIVP/CVP |
| [近似 search SVP 归约到 SIS、SIVP，量子归约到 LWE 与 GapSVP](./lattices-02-search-svp-sis-lwe.md) | *Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP* | 格密码 | 把归约推进到平滑参数以下 |
| [对偶攻击的逆命题，以及小噪声率下 SIVP 与 LWE 的量子等价](./lattices-03-dual-attack-converse.md) | *A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates* | 格密码 | 区分器 $\Rightarrow$ 短对偶向量 |
| [由 $\tilde O(n)$ 内 GapSVP 出发的公钥加密（经典归约）](./lattices-04-pke-from-gapsvp.md) | *Public-key encryption from GapSVP within $\tilde O(n)$, classically* | 格密码 | 经典归约到维数 $kn$ 的判定 LWE |

## 翻译体例

- **正文全译**：摘要、引言、全部定理与引理的陈述、证明思路、推论、算法伪代码、Lean 形式化说明，逐段译出，保留原有编号（定理 1、引理 2、命题 3 等），便于与原文对读。
- **附录作提要**：原文的附录多为例行技术估计（常数追踪、逐项验算、长表格、Lean 代码清单），动辄数十页。译本给出每节讲什么、用了什么工具、结论是什么，并标注「略译」，不逐式重排。
- **公式保留原记号**：$\log$ 一律指 $\log_2$（原文约定），$[P]$ 表示命题 $P$ 为真时取 1、否则取 0 的示性量。人名首次出现给中文译名与原文拼写。
- **参考文献**保留英文原样，不译标题。
- 原文与译文中所有 Lean 定理名（如 `IspMinimal.exists_no_invariant_subspace`）照抄，它们是核验时的锚点。

## 未被翻译、站内也尚无词条的数学概念

七篇论文大量使用本站尚未收录的概念（SAT 与电路复杂性、格密码、量子算法、张量谱点、催化理论等）。完整清单与建议优先级见[未被翻译的数学词条](./untranslated-terms.md)。

## 相关词条

- [Anthropic 数学成果总览](../overview.md)
- [阿尔波格对黎曼猜想的证明](../../../../math/阿尔波格对黎曼猜想的证明.md)
- [格](../../../../math/格子.md)、[格拉姆矩阵](../../../../math/格拉姆矩阵.md)、[闵可夫斯基定理](../../../../math/闵可夫斯基定理.md)
- [泛函分析](../../../../math/泛函分析.md)、[谱理论](../../../../math/谱理论.md)
