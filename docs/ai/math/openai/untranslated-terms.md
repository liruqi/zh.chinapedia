---
title: 未译范围与站内待建词条
sidebar_position: 13
tags: [AI数学, OpenAI, 待建词条, 手稿目录]
---

# 未译范围与站内待建词条

本页说明两件事：这批手稿里**哪些内容没有译**，以及它们依赖的概念中**站内尚缺哪些词条**。

## 一、未译范围

| 对象 | 规模 | 处理方式 |
| --- | --- | --- |
| 381 个结果族的摘要 | 约 2.15 万英文词 | **全部译出**，见八页族目录，含每族所辖手稿标题的中译 |
| 756 篇手稿正文 | 每篇数十页，总计无法估量的量级 | **大部分未译**（族 382、384、385、386 的部分手稿已出全文译本）。族目录给出每族的结论中译；[重点手稿导读](papers-main-results.md)给出十篇主结果的摘要、主定理与证明思路 |
| `CONTENTS.md` 中每篇手稿的独立摘要 | 约 8 万英文词 | **未译**。这一层比族摘要细，逐篇列出每篇论文各自证明了什么，是查单篇时最直接的一层 |
| `reasoning_traces/` 的十篇推理摘要 | 10 篇 PDF | **未译**。覆盖族 007、017、087、102、159、197、221、271、287、362 |
| `lean/` 与 `lean/ComparatorChallenges/` | 5.5 万个文件条目 | **未译**。`lean/formalization.yaml` 给出形式化与论文的对应表，`ComparatorChallenges/` 下是逐个命题的挑战工程 |
| 参考文献 | 各篇数十至上百条 | **未译**，保留英文原样。引用应回到各 `preprints/` 目录的 BibTeX 块 |

族目录的翻译是**结论摘要**，不是全文；它回答「这个编号在讲什么」，不回答「怎么证的」。想要某一族的完整译文，需要指定族号，我按篇补译。

## 二、站内待建词条

`docs/math` 现有 299 条，重心在解析数论、代数数论与近期补入的计算复杂性、格密码。这批手稿的覆盖面远大于此，以下按学科列出**反复出现而站内尚无条目**的概念，括号内是站内现有的近义或上位条目。

### 数论

| 概念 | 说明 | 站内现状 |
| --- | --- | --- |
| Schanuel 猜想 | 族 382 的主结果，$e$ 与 $\pi$ 代数无关是其推论 | 无（有[超越数](https://en.wikipedia.org/wiki/Transcendental_number)的外链可用，但无条目） |
| abc 猜想 | 族 383 的主结果 | 无 |
| Vojta 猜想 | 高度不等式的算术版本，蕴含 abc 与 Bombieri–Lang | 无 |
| Bombieri–Lang 猜想 | 高维丢番图几何的核心猜想 | 无 |
| Zilber–Pink 猜想 | 非典型交集，族 016 与 383 都涉及 | 无 |
| Mumford–Tate 猜想 | 阿贝尔簇的伽罗瓦像，族 382 | 无（有[伽罗瓦表示](@site/docs/math/伽罗瓦表示.md)） |
| Leopoldt 猜想、Gross–Kuz'min 猜想 | $p$ 进 $L$ 函数与类群的算术，族 382 | 无（有[类域论](@site/docs/math/类域论.md)） |
| [Birch–Swinnerton-Dyer 猜想](https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture) | 族 002、006，椭圆曲线的秩与 $L$ 函数 | 无（有[椭圆曲线](@site/docs/math/椭圆曲线.md)、[雅可比簇](@site/docs/math/雅可比簇.md)） |
| Selmer 群、Tate–Shafarevich 群 | BSD 的算术侧对象 | 无 |
| 乘性函数、Liouville 函数 | 族 007 的 Chowla 与 Elliott 猜想 | 无 |
| Artin 原根猜想 | 族 029 | 无 |
| 埃及分数 | 族 025 的 Erdős 短埃及分数猜想 | 无 |
| Jacobsthal 函数 | 族 021，相邻整数间与给定整数互素的间隔 | 无 |
| Duffin–Schaeffer 猜想 | 族 022，Khintchine 型逼近的散度判据 | 无 |
| Poisson–Dirichlet 律 | 族 011，素数前驱的素因子分布 | 无 |
| 几何 Langlands | 族 014，与[朗兰兹纲领](@site/docs/math/朗兰兹纲领.md)相关但不同 | 部分（有纲领条目，无几何化版本） |
| 环面包（torus packet） | 族 015，类群的等分布 | 无 |

### 代数几何与复几何

| 概念 | 说明 | 站内现状 |
| --- | --- | --- |
| [Hodge 猜想](https://en.wikipedia.org/wiki/Hodge_conjecture) | 族 032，CM 阿贝尔簇情形已证 | 无（有[代数簇](@site/docs/math/代数簇.md)） |
| Iitaka 猜想、对数丰度 | 族 033–035，小平维数的次可加性与丰沛性 | 无 |
| klt、对数规范对、极小模型纲领 | 族 034–037、056、066，双有理几何的骨架 | 无 |
| Seshadri 常数 | 族 039，多点位的局部正性度量 | 无 |
| Bloch 猜想 | 族 040，零轮与 Albanese 映射 | 无 |
| 超 Kähler 流形、SYZ 猜想 | 族 041，全纯辛几何 | 无 |
| Oka 流形 | 族 042，全纯凸性的反面（全纯映射的灵活性） | 无 |
| $P=W$ 猜想 | 族 043，Higgs 模空间的上同调 | 无（有[模形式](@site/docs/math/模形式.md)、[自守形式](@site/docs/math/自守形式.md)） |
| Higgs 丛、Nakajima 箭图簇、Coulomb 分支 | 族 043、044 | 无 |
| Bridgeland 稳定性条件 | 族 055，导出范畴上的稳定性 | 无 |
| Virasoro 约束 | 族 065，Gromov–Witten 不变量的可积结构 | 无 |

### 分析与偏微分方程

| 概念 | 说明 | 站内现状 |
| --- | --- | --- |
| [Kakeya 猜想](https://en.wikipedia.org/wiki/Kakeya_set) | 族 074、079，管极大与 Hausdorff 维数 | 无 |
| Falconer 距离猜想 | 族 073，Hausdorff 维数与距离集 | 无 |
| Bochner–Riesz 乘子 | 族 078，球面求和的有界性 | 无 |
| Carleson 收敛问题 | 族 080，Schrödinger 群的逐点收敛 | 无 |
| Littlewood 多项式 | 族 076，超平坦构造 | 无 |
| Brennan 猜想 | 族 072，单叶函数的积分均值 | 无 |
| Crouzeix 猜想 | 族 325，数值域与算子多项式 | 无（有[有界算子](@site/docs/math/有界算子.md)） |
| Tingley 问题 | 族 322，单位球面的等距延拓 | 无 |
| De Giorgi 猜想 | 族 375，Allen–Cahn 方程的分类 | 无 |
| Mumford–Shah 泛函 | 族 366，图像分割的自由间断问题 | 无 |
| Lane–Emden 系统 | 族 370，半线性椭圆系统的存在性 | 无 |
| Bernoulli 自由边界问题 | 族 367，单相自由边界的正则性 | 无 |
| Vlasov–Maxwell 方程 | 族 362，等离子体的动理学-场耦合 | 无（有[纳维-斯托克斯方程](@site/docs/math/纳维-斯托克斯方程.md)可对照） |
| Boltzmann 方程 | 族 363、364，硬球气体的熵解与涨落 | 无 |
| 最优传输、Monge–Kantorovich 问题 | 族 373、374、360 | 无 |
| Ricci 流、Calabi 流、平均曲率流 | 族 351、352、355 | 无 |

### 理论计算机科学与组合

| 概念 | 说明 | 站内现状 |
| --- | --- | --- |
| Unique Games 猜想 | 族 102，近似困难性的统一来源 | 无（有 [P与NP问题](@site/docs/math/P与NP问题.md)） |
| PCP 定理、Label Cover | 族 102、105、136，近似困难性的技术底座 | 无 |
| [指数时间假设](@site/docs/math/指数时间假设.md) | 族 378 否证的对象 | 已建 |
| 电路复杂性、深度三下界 | 族 112、135 | 部分（有[算术电路复杂性](@site/docs/math/算术电路复杂性.md)，但该条讲代数电路） |
| FPRAS 与近似计数 | 族 113–115 | 无 |
| 拟阵、多拟阵 | 族 111、114、185 | 无 |
| 先知不等式 | 族 111，在线算法的定价框架 | 无 |
| $k$-server 问题 | 族 110，度量上的在线服务 | 无 |
| Subset Sum、编辑距离、迹重建 | 族 138、121、122 | 无 |
| Weisfeiler–Leman 算法 | 族 133，图同构的细化层级 | 无 |
| Borsuk 猜想 | 族 156，九维反例 | 无 |
| Hadwiger 猜想、Hadwiger–Nelson 问题 | 族 157、158，平面色数 | 无（有[图论](@site/docs/math/图论.md)） |
| Sidorenko 猜想 | 族 161，二部图的拟随机性 | 无 |
| Ramsey 数 | 族 170、171、189 | 无（有[图论](@site/docs/math/图论.md)） |
| Kazhdan–Lusztig 多项式 | 族 168，Bruhat 区间的组合不变量 | 无 |
| Ramanujan 图、扩张子 | 族 177、178 | 无 |
| Hadamard 矩阵 | 族 179，循环 Hadamard 猜想 | 无 |

### 代数、逻辑、群论

| 概念 | 说明 | 站内现状 |
| --- | --- | --- |
| Cohen–Macaulay 模 | 族 195，交换代数的有限性条件 | 无（有[交换环](@site/docs/math/交换环.md)、[模](@site/docs/math/模.md)） |
| Kaplansky 零因子猜想、幂等猜想 | 族 196、197、207，群环的性质 | 无 |
| sofic 群 | 族 197，可近似有限群的类 | 无 |
| 除环 | 族 201，Kurosh 问题 | 无（有[域](@site/docs/math/域.md)） |
| 同余格表示 | 族 206，有限格与代数 | 无 |
| 对称张量范畴、Verlinde 范畴 | 族 208，正特征的张量范畴 | 无 |
| Foulkes 猜想 | 族 210，对称幂的嵌入 | 无 |
| ZFC 与 ZF、连续统假设 | 族 240、243、244 | 无（建议以「集合论公理」建条） |
| 图灵度 | 族 241，相对可计算性的偏序 | 无 |
| 丢番图方程与 Matiyasevich 定理 | 族 004、242 | 无 |
| 纯类型系统、正规化 | 族 245 | 无 |
| 词语双曲群 | 族 246、252、257、258，几何群论的核心类 | 无（有[群](@site/docs/math/群.md)） |
| 可均群 | 族 248、251、253 | 无 |
| CAT(0) 空间 | 族 254、257，另有[非正曲率空间](@site/docs/math/非正曲率空间.md) | 已建（用名不同） |
| Burnside 问题 | 族 247，有界指数群 | 无 |
| Artin 群 | 族 254 | 无 |
| 拟等距、格 | 族 255 | 无 |

### 概率与数理物理

| 概念 | 说明 | 站内现状 |
| --- | --- | --- |
| SLE（随机 Loewner 演化） | 族 218、223、230，二维临界界面的统一框架 | 无 |
| Gaussian 自由场 | 族 225、232、233 | 无 |
| Bernoulli 渗流、临界团簇 | 族 213、214、224 | 无 |
| Liouville 量子引力 | 族 211，随机平面映射的连续极限 | 无 |
| 自旋玻璃、SK 模型 | 族 217、221、227、234、281 | 无（有[统计力学](https://en.wikipedia.org/wiki/Statistical_mechanics)外链） |
| Mézard–Parisi 公式 | 族 221，空腔法的变分表述 | 无 |
| Penrose 不等式 | 族 260，ADM 质量与视界面积 | 无（有[广义相对论](https://en.wikipedia.org/wiki/General_relativity)外链） |
| 强宇宙监督 | 族 264，Kerr 时空的可延伸性 | 无 |
| Haldane 间隙、Laughlin 间隙 | 族 268、269，量子自旋链与分数量子霍尔 | 无 |
| Bose–Einstein 凝聚 | 族 267 | 无（有[统计力学](https://en.wikipedia.org/wiki/Statistical_mechanics)外链） |
| 互无偏基 | 族 266，$N(6)=3$ | 无（有[量子比特](@site/docs/math/量子比特.md)、[量子电路](@site/docs/math/量子电路.md)） |
| 量子查询复杂性 | 族 284 | 部分（有[量子电路](@site/docs/math/量子电路.md)） |
| QMA | 族 275，量子 Merlin–Arthur | 无 |
