---
title: openai/math 仓库总览
sidebar_position: 2
tags: [AI数学, OpenAI, Lean, 手稿目录]
---

# openai/math 仓库总览

[openai/math](https://github.com/openai/math) 是 OpenAI 公开的**数学手稿集合**：由未具名的内部模型产出的论文原稿，以及配套的证明工件。仓库 README 的自我定位很明确——这些手稿更接近**未经打磨的原始研究数据**，而不是成熟的学术论文；关于优先权、贡献归属与并行工作的判定，OpenAI 表示完全交由数学界。

仓库当前收录 **756 篇手稿，分为 381 个结果族（result family）**，覆盖 17 个数学学科。约 **42%** 的主结果（300 / 719）配有 Lean 4 形式化。

## 结果族是什么意思

一个结果族把互相关联的论文归在一起：通常有一篇主结果（principal result），再附以配套论证、推论或替代证明。例如族 383「丢番图问题」包含三篇——数域上 abc 猜想的显式上界、Vojta 截断高度不等式的有效形式（可推强 Bombieri–Lang）、混合志村簇上的有效 Zilber–Pink 结果。

因此 756 篇不等于 756 个独立结论：平均每族约 2 篇，主结论以「族」为单位计数更准确。本目录的[族目录](catalog-01-number-theory.md)即以族为条目，逐族给出结论中译与该族所辖论文的标题。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| `overview.pdf` | 42 页族总览，按 17 个学科分组，逐族一段摘要并附 PDF 链接。本目录的族目录译自这份文件 |
| `CONTENTS.md` | 手稿地图（manuscript map），669 KB。逐族列出全部手稿，**每篇另附独立摘要**，是最细的一层索引 |
| `preprints/` | 每篇手稿一个目录，内含 `paper.pdf`、LaTeX 源码、该篇的 BibTeX 与构建说明 |
| `lean/` | Lean 4 库。`lean/README.md` 与 `lean/formalization.yaml` 描述已有形式化、对应论文与核验配置；`lean/ComparatorChallenges/` 存放 Comparator 挑战工程 |
| `reasoning_traces/` | 10 篇推理摘要（模型思考过程的删节版），覆盖族 007、017、087、102、159、197、221、271、287、362 |
| `history.md` | 发布史。撤回、修订与新增都记在此，旧版本保持可访问 |

## 发布史

| 日期 | 新增 | 内容 |
| --- | --- | --- |
| 2026-10-06 | 约 722 篇 | 一次性释出主体部分，即外界所称的「数学末日」（Mathocalypse）批次 |
| 2026-10-26 | 2 篇 | 欧氏波方程的局部光滑（可推 Kakeya 极大与维数猜想、Stein 球面限制估计）；[指数时间假设](@site/docs/math/指数时间假设.md)为假 |
| 2026-11-23 | 1 篇 | $VP$ 与 $VNP$ 不相等 |
| 2026-11-24 | 9 篇 | 族 379 张量的欧氏几何及其在复杂性与组合中的应用（7 篇）；族 380 强多项式时间[线性规划](https://en.wikipedia.org/wiki/Linear_programming)（2 篇） |
| 2026-12-04 | 6 篇 | 族 381 异种四维球面与光滑 Poincaré 猜想（6 篇） |
| 2026-12-11 | 12 篇 | 族 382 算术张量几何、周期与超越性（8 篇）；族 383 丢番图问题（3 篇）；族 384 戴德金 ζ 函数上的扩展黎曼猜想（1 篇） |
| 2026-12-15 | 4 篇 | 族 385 比尔猜想与强幂级数（4 篇）：比尔猜想与三阶素数、同时阿代尔比较与算术张量几何、射影直线上的绝对谱高度不等式、Erdős–Mollin–Walsh 猜想与强幂级数中的间隙 |
| 2026-12-19 | 4 篇 | 族 386 Birch–Swinnerton-Dyer 秩猜想与 Tate–Shafarevich 群（4 篇）：$\mathbb{Q}$ 上椭圆曲线的 BSD 秩猜想、数域上阿贝尔簇 Tate–Shafarevich 群有限性、$\mathbb{Q}$ 上椭圆曲线及其对称幂的黎曼假设、正特征除子的 Tate 猜想 |

2026-10-07 有过一次撤回：*Algebraicity of Weil classes on split abelian eightfolds* 中的符号错误使一条稳定化迹消去论证失效，三篇依赖它的手稿一并撤回（Weil 类的代数性、K3 曲面的 Kuga–Satake 对应、K3 曲面之积的有理 Hodge 猜想）。同批修订了 14 篇手稿。撤回的手稿仍可查阅，`paper.pdf` 前附有说明缺口的通告。

## 产出方式

绝大多数结果来自同一套流程：用一个未公开的内部模型，平均每条结果消耗约 3 小时 ChatGPT Pro 的思考算力；整个评估期间共向模型提出约 4000 个问题，再把输出归并为结果族与手稿，按显著性门槛筛选，得到现在的规模。

README 明确点出两处例外：[黎曼猜想](@site/docs/math/黎曼猜想.md)的零自由区，以及 CM 阿贝尔簇上的 Hodge 猜想；另外 $\operatorname{Re} s > 11/12$ 那篇零自由区的写作经过人工润色以便阅读。

## 学科分布与本目录的组织

族目录共八页，与 `overview.pdf` 的学科分组对应，编号沿用 `overview.pdf` 的目录序号（序号是编目顺序，不代表排名或重要性）：

| 学科 | 族数 | 页面 |
| --- | --- | --- |
| 数论 | 35 | [族目录一：数论](catalog-01-number-theory.md) |
| 代数几何与复几何 | 36 | [族目录二：代数几何与复几何](catalog-02-algebraic-geometry.md) |
| 实复分析与调和分析、泛函分析、算子代数 | 46 | [族目录三：分析与算子代数](catalog-03-analysis.md) |
| 偏微分方程、动力系统与遍历论 | 28 | [族目录四：偏微分方程与动力系统](catalog-04-pde-dynamics.md) |
| 凸几何与度量几何、微分几何、拓扑 | 63 | [族目录五：凸几何、微分几何与拓扑](catalog-05-geometry-topology.md) |
| 理论计算机科学、组合数学 | 80 | [族目录六：计算与组合](catalog-06-computation-combinatorics.md) |
| 代数、数理逻辑、群论 | 38 | [族目录七：代数、逻辑与群论](catalog-07-algebra-logic-groups.md) |
| 概率与统计力学、数理物理 | 54 | [族目录八：概率与数理物理](catalog-08-probability-physics.md) |

最受关注的几条主结果另有[重点手稿导读](papers-main-results.md)，给出比族摘要更细的定理陈述与证明思路。全仓库的逐条中英对照——381 族与 756 篇手稿的英文原名对中文译名——另见[中英对照表](bilingual-table.md)。

## 译文体例与范围

**已译**：

- 381 个族的结论摘要全部译出，含该族所辖论文标题的中译。这是全仓库唯一完整的结构化索引，读族目录即可知道每个编号在讲什么。
- 重点手稿的深度导读：摘要全译、主定理精确陈述、证明思路梗概、Lean 形式化情况。

**未译**：756 篇手稿的正文（族 382、384、385、386 的部分全文译本见 [atg](atg/index.md)、[erh](erh/index.md)、[beal](beal/index.md)、[sim](sim/index.md)、[abs](abs/index.md)、[tate](tate/index.md)、[bsd](bsd/index.md)（第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16 章））与 `CONTENTS.md` 中每篇的独立摘要、`reasoning_traces/` 的十篇推理摘要、`lean/` 的代码与 Comparator 配置。逐篇列明的范围见[未译范围与站内待建词条](untranslated-terms.md)。

译文保留原文的族编号与手稿标题，便于与 `overview.pdf`、`CONTENTS.md` 对读。数学名词按国内通行译法，首次出现时附英文原词。参考文献与外文人名不作转写。

## 阅读提醒

仓库自身声明这些结果处于**不同核验阶段**，并非全部配有 Lean 形式化，未形式化的部分可能存在错误。截至 2026-12-12，社区核验的覆盖面仍然很窄：主体批次基本只有作者方自查，12 月批次中 Lean 部分正在被自动化工具检查，自然语言全文尚待同行评审。

因此本目录的译文只是**转述**，不构成对结论正确性的背书。引用具体结果时，应回到对应 `preprints/` 目录的 `paper.pdf` 与该目录的 BibTeX 块，并注意 `history.md` 中是否有该篇的修订或撤回归档。
