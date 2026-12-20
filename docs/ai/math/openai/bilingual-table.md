---
title: 中英对照表
sidebar_position: 12
tags: [AI数学, OpenAI, 手稿目录, 中英对照]
---

# 中英对照表

这张表把 `openai/math` 仓库的 **381 个结果族**与 **756 篇手稿**逐条排成中英两栏，用途有两个：按英文原名反查中文译名，或按族号定位一篇手稿。

数据都取自仓库自身的 `overview.pdf` 与 `CONTENTS.md`：英文栏是原文标题（手稿的英文标题链接到仓库里的 `preprints/` 目录），中文栏是[族目录](catalog-01-number-theory.md)里的译名。两侧按**族内顺序逐条对齐**，不靠标题字符串匹配。

三条使用提醒：

- **两份源文件的族名措辞偶有不同。** 族名的英文栏取自 `CONTENTS.md`、中文栏译自 `overview.pdf`。两份文件对同一族的描述并不逐字一致，例如 011 在 `CONTENTS.md` 里叫「$p-1$ 的素因子统计」、在 `overview.pdf` 里叫「Ford–Konyagin–Luca 素数前驱猜想」，说的是同一个族，族号对应不变。
- **部分中文是简写。** 族目录按族列手稿时对标题做过压缩，所以中文栏偶有比英文栏短的情形（如「四元数除子点」对应 *Quaternionic division points on curves in the Siegel threefold*）。需要完整译名时以英文栏为准。
- **中文栏一律是译文**，不构成官方译名；引用时回到英文原名与 `preprints/` 下的 `paper.pdf`。

| 表 | 条目数 | 列 |
| --- | --- | --- |
| [一、结果族](#一结果族) | 381 | 编号 / 英文名 / 中文名 / 学科 |
| [二、手稿](#二手稿) | 756 | 族号 / 英文标题 / 中文标题 |

## 一、结果族

381 行，按编号排列。编号是 `overview.pdf` 的编目顺序，不代表排名。

| 编号 | 英文名 | 中文名 | 学科 |
| --- | --- | --- | --- |
| 001 | Milne's rationality conjecture and algebraic specialization | Milne 有理性猜想 | 数论 |
| 002 | The full BSD formula from low Selmer corank | Selmer 秩为零与一时的完整 BSD 公式 | 数论 |
| 003 | The quasi-Riemann hypothesis | 拟黎曼猜想 | 数论 |
| 004 | Hilbert's tenth problem over ℚ | $\mathbb{Q}$ 上的 Hilbert 第十问题 | 数论 |
| 005 | Irrationality of Catalan's constant | Catalan 常数的无理性 | 数论 |
| 006 | Goldfeld's conjecture: densities and mean analytic rank | Goldfeld 猜想 | 数论 |
| 007 | Ordinary two-point correlations and the corrected Elliott conjecture | 两点 Chowla 与修正的二元 Elliott 猜想 | 数论 |
| 008 | The Deligne–Drinfeld conjecture | Deligne–Drinfeld 猜想 | 数论 |
| 009 | Function-field reconstruction from Milnor K-theory and Galois data | Bogomolov–Pop 与 Milnor $K$ 理论重构 | 数论 |
| 010 | Unrestricted pro-modularity at the prime two | 素数 2 处的 Fontaine–Mazur 模性与 2 进 pro-模性 | 数论 |
| 011 | Prime-factor statistics of $p-1$ | 关于素数前驱的 Ford–Konyagin–Luca 猜想 | 数论 |
| 012 | Independent largest prime factors of consecutive integers | 相邻整数最大素因子的独立性 | 数论 |
| 013 | Ostmann's inverse Goldbach conjecture | Ostmann 的逆 Goldbach 猜想 | 数论 |
| 014 | Restricted geometric Langlands, global Arthur enhancements, and generic Ramanujan | 限制几何 Langlands、一般 Ramanujan 与 Arthur 参数 | 数论 |
| 015 | Torus-packet equidistribution in prime, quartic, and sextic degrees | 素数、四次与六次环面包的等分布 | 数论 |
| 016 | Zilber–Pink in abelian varieties and the Siegel threefold | 阿贝尔簇与 Siegel 三次簇中的 Zilber–Pink | 数论 |
| 017 | The irrationality exponent of π is 2 | $\pi$ 的无理性指数为 2 | 数论 |
| 018 | The Margulis–Platonov conjecture over global fields | 全局域上的 Margulis–Platonov 猜想 | 数论 |
| 019 | The local p-adic section conjecture and global consequences | $p$ 进 section 猜想 | 数论 |
| 020 | Squarefree quartics and power-free polynomial values | 无平方四次多项式与无幂次多项式值 | 数论 |
| 021 | A quadratic bound for Jacobsthal's function | Jacobsthal 函数的二次界 | 数论 |
| 022 | The weak inhomogeneous Duffin–Schaeffer conjecture | 弱非齐次 Duffin–Schaeffer 猜想 | 数论 |
| 023 | Patterson's first moment for cubic Gauss sums | 三次 Gauss 和的 Patterson 一阶矩 | 数论 |
| 024 | An asymptotic formula for the number of totients | totient 个数的渐近公式 | 数论 |
| 025 | Short Egyptian fractions | Erdős 的短埃及分数猜想 | 数论 |
| 026 | Positive lower density of large prime gaps | 大素数间隙的正下密度 | 数论 |
| 027 | Potential integral density on curve character varieties | 曲线 character 簇上的整点密度 | 数论 |
| 028 | Uniformly bounded components of Gaussian-prime graphs | 高斯壕沟猜想 | 数论 |
| 029 | Primitive roots for every admissible integer base | Artin 原根猜想：每个底数的无穷性 | 数论 |
| 030 | Modularity of elliptic curves over imaginary quadratic fields | 虚二次域上的模性 | 数论 |
| 031 | Uchida's conjecture for open homomorphisms of Galois groups | 开伽罗瓦同态的 Uchida 猜想 | 数论 |
| 032 | The rational Hodge conjecture for CM abelian varieties | CM 阿贝尔簇的有理 Hodge 猜想 | 代数几何与复几何 |
| 033 | Iitaka subadditivity, variation, and logarithmic additivity | Campana 轨道流形 Iitaka 猜想与对数次可加性 | 代数几何与复几何 |
| 034 | Log abundance for compact Kähler spaces under logarithmic Iitaka subadditivity | 对数丰度与有效 Iitaka 纤维化 | 代数几何与复几何 |
| 035 | Log-canonical threefold abundance in numerical dimension one | 特征 $p>3$、数值维数一时的三维对数丰度 | 代数几何与复几何 |
| 036 | Numerical semiampleness and generalized minimal models | 数值半丰沛性与广义极小模型 | 代数几何与复几何 |
| 037 | The ordinary-double-point volume gap | 尖锐的通常二重点体积间隙 | 代数几何与复几何 |
| 038 | Fujita's freeness conjecture | Fujita 自由性猜想 | 代数几何与复几何 |
| 039 | Nagata's conjecture and maximal Seshadri constants | Nagata 猜想与极大 Seshadri 常数 | 代数几何与复几何 |
| 040 | Bloch's conjecture for complex surfaces | 复曲面的 Bloch 猜想 | 代数几何与复几何 |
| 041 | Hyperkähler SYZ and projective-space bases | 超 Kähler SYZ 与射影空间基 | 代数几何与复几何 |
| 042 | Oka classification for minimal compact complex surfaces: Kodaira dimension zero and class VII | K3 曲面与其他紧复曲面的 Oka 分类 | 代数几何与复几何 |
| 043 | P = W for fixed-determinant SLn moduli spaces | 固定行列式模空间上的 $P=W$ | 代数几何与复几何 |
| 044 | The equivariant cohomological Hikita conjecture | 箭图的等变上同调 Hikita 猜想 | 代数几何与复几何 |
| 046 | Shafarevich counterexamples in dimension two and with large fundamental group | Shafarevich 全纯凸性的反例 | 代数几何与复几何 |
| 047 | Zariski cancellation and affine fibrations over the complex numbers | 消去与仿射纤维化的复反例 | 代数几何与复几何 |
| 048 | A characteristic-zero counterexample to Lipman–Zariski | Lipman–Zariski 的特征零反例 | 代数几何与复几何 |
| 049 | A stable-coordinate counterexample in four variables | 四元情形下的稳定坐标反例 | 代数几何与复几何 |
| 050 | A counterexample to Griffiths' positivity conjecture | Griffiths 正性猜想的反例 | 代数几何与复几何 |
| 051 | Kobayashi's canonical-ampleness conjecture | 小林规范丰沛性猜想 | 代数几何与复几何 |
| 052 | Tangent splittings and product decompositions | 切丛分裂与万有覆盖 | 代数几何与复几何 |
| 053 | A counterexample to Pixton completeness in Chow | Pixton 原完备性猜想的反例 | 代数几何与复几何 |
| 054 | Irrational cubic fourfolds with Hodge-theoretic and categorical K3 associations | Kuznetsov 有理性猜想的反例 | 代数几何与复几何 |
| 055 | Gepner symmetry and large-volume stability on threefolds | Toda 的 Gepner 猜想与大体积稳定性 | 代数几何与复几何 |
| 056 | Termination of projective and Kähler fourfold minimal model programs | 四维极小模型纲领的终止性 | 代数几何与复几何 |
| 057 | Fundamental groups of special complex varieties and root orbifolds | Campana 阿贝尔性猜想与特殊簇 | 代数几何与复几何 |
| 058 | Semialgebraic universal covers and bounded domains | Kollár–Pardon 万有覆盖猜想 | 代数几何与复几何 |
| 059 | Counterexamples to Zariski's multiplicity conjecture | Zariski 重数猜想的反例 | 代数几何与复几何 |
| 060 | The Global Spherical Shell conjecture | 全局球壳猜想 | 代数几何与复几何 |
| 062 | Projective contact classification and the LeBrun–Salamon conjecture | LeBrun–Salamon 猜想与投射接触流形分类 | 代数几何与复几何 |
| 063 | The generalized Mukai conjecture | 广义 Mukai 猜想 | 代数几何与复几何 |
| 064 | Topological triviality of μ-constant surface singularities | 曲面奇点的 $\mu$ 常数问题 | 代数几何与复几何 |
| 065 | Virasoro constraints for complete intersections and projective-bundle towers | 完全交与投射丛的 Virasoro 约束 | 代数几何与复几何 |
| 066 | Bounded klt complements for Fano contractions | Fano 收缩的有界 klt 补 | 代数几何与复几何 |
| 067 | The Campana–Peternell conjecture in dimension six | 六维的 Campana–Peternell 猜想 | 代数几何与复几何 |
| 068 | Anticanonical nonvanishing in every dimension | 光滑半正性下的反规范非消没 | 代数几何与复几何 |
| 069 | Global quantum geometric Langlands at irrational level | 无理层次的量子几何 Langlands | 代数几何与复几何 |
| 071 | Koebe's circle-domain conjecture | Koebe 圆域猜想与圆域刚性 | 分析与算子代数 |
| 072 | Brennan's conjecture and the integral-means spectrum | Brennan 猜想与对 Kraetzer 预测的反例 | 分析与算子代数 |
| 073 | The Falconer distance conjecture | Falconer 距离猜想 | 分析与算子代数 |
| 074 | Kakeya in three and four dimensions | 三维与四维的 Kakeya 问题 | 分析与算子代数 |
| 075 | The $L\log L$ Fourier-convergence conjecture | $L\log L$ 傅里叶收敛猜想 | 分析与算子代数 |
| 076 | Real ultraflat Littlewood polynomials and unbounded binary merit factors | 超平坦实 Littlewood 多项式 | 分析与算子代数 |
| 077 | Fourier restriction for positively curved surfaces | 正曲率曲面的傅里叶限制 | 分析与算子代数 |
| 078 | The three-dimensional Bochner–Riesz conjecture | 三维 Bochner–Riesz 猜想 | 分析与算子代数 |
| 079 | Local smoothing for the Euclidean wave equation | 欧氏波方程的局部光滑 | 分析与算子代数 |
| 080 | The exact Sobolev endpoint for Schrödinger convergence | Carleson Schrödinger 收敛问题的 Sobolev 端点 | 分析与算子代数 |
| 081 | Riesz transforms and rectifiability in higher codimension | 高余维的 David–Semmes Riesz 变换问题 | 分析与算子代数 |
| 082 | Annular variation and dyadic absolute bounds for the triangular Hilbert transform | 三角 Hilbert 变换的极大与变差界 | 分析与算子代数 |
| 083 | Hilbert transforms along Lipschitz directions | Lipschitz 方向上 Hilbert 变换的 Stein 猜想 | 分析与算子代数 |
| 084 | The geometric case of the Erdős similarity conjecture | Erdős 相似猜想的几何情形 | 分析与算子代数 |
| 085 | Endpoint Sobolev regularity of centered disk averages | 平面中心极大函数的端点正则性 | 分析与算子代数 |
| 086 | An L3 bound for the trilinear Hilbert transform | 三线性 Hilbert 变换的 $L^3$ 界 | 分析与算子代数 |
| 087 | The Mahler conjectures, functional inequalities and polar-product symplectic width | Mahler 猜想与辛宽度 | 凸几何、微分几何与拓扑 |
| 088 | Sharp projection-body inequalities and a counterexample to simplex maximization | Petty 投影体积猜想与单纯形反例 | 凸几何、微分几何与拓扑 |
| 089 | Bounded-distortion L1 embeddings of planar and bounded-treewidth graphs | 平面图与有界树宽图的有界失真 $L_1$ 嵌入 | 凸几何、微分几何与拓扑 |
| 090 | Triangular-lattice optimality, long-range Riesz and Coulomb energies, and spherical logarithmic energy | 三角格的普适最优性 | 凸几何、微分几何与拓扑 |
| 091 | Logarithmic and Lp Brunn–Minkowski inequalities and the B-conjecture | 对数 Brunn–Minkowski 猜想 | 凸几何、微分几何与拓扑 |
| 092 | The optimal order of convex-body covering density | 凸体覆盖密度的最优阶 | 凸几何、微分几何与拓扑 |
| 093 | Dimension-free logarithmic Sobolev inequality for subgaussian log-concave measures | 次 Gaussian 对数凹测度的无维数对数 Sobolev 不等式 | 凸几何、微分几何与拓扑 |
| 094 | Subpolynomial dimension reduction in Lp | $L^p$ 中的次多项式维数归约 | 凸几何、微分几何与拓扑 |
| 095 | Hyperbolicity cones without semidefinite lifts | 无半定提升的双曲锥 | 凸几何、微分几何与拓扑 |
| 096 | The Gaussian propeller conjecture in every dimension | Gaussian 螺旋桨猜想 | 凸几何、微分几何与拓扑 |
| 097 | The Euclidean Steinitz–Bergström bound | 欧氏 Steinitz–Bergström 猜想 | 凸几何、微分几何与拓扑 |
| 098 | Compact counterexamples to bi-Lipschitz dimension reduction | Lang–Plaut 问题的否定答案 | 凸几何、微分几何与拓扑 |
| 099 | The sharp exponential scale of edit-distance distortion | 编辑距离嵌入 $\ell_1$ 的尖锐失真 | 凸几何、微分几何与拓扑 |
| 100 | Cylinder coverings below the half-area bound | Bang 圆柱覆盖界的反例 | 凸几何、微分几何与拓扑 |
| 101 | The sharp simplex conjecture for isotropic constants | 等向常数的尖锐单纯形猜想 | 凸几何、微分几何与拓扑 |
| 102 | The Unique Games Conjecture and optimal approximation thresholds | Unique Games 猜想与最优逼近阈值 | 计算与组合 |
| 103 | Exact derandomization of logarithmic space: $\mathsf L=\mathsf{RL}=\mathsf{BPL}$ | 对数空间的去随机化：$L=RL=BPL$ | 计算与组合 |
| 104 | Quasipolynomial algorithms for mean-payoff, stochastic and parity games | 平均收益、随机与奇偶对策的拟多项式算法 | 计算与组合 |
| 105 | Perfect completeness for 2-to-1 games | 具完美完备性的 2-to-1 Games 猜想 | 计算与组合 |
| 106 | Hardness of coloring three-colorable graphs | 三可着色图着色的困难性 | 计算与组合 |
| 107 | Matrix multiplication with exponent at most 9/4 | 指数至多 $9/4$ 的矩阵乘法 | 计算与组合 |
| 108 | A cubic permanent–determinant lower bound | 永久式的三次行列式下界 | 计算与组合 |
| 109 | Integer multiplication below $n\log n$ | 低于 $n\log n$ 的整数乘法 | 计算与组合 |
| 110 | Optimal-order randomized k-server on arbitrary metrics | 任意度量上最优阶的随机 $k$-server | 计算与组合 |
| 111 | One-sample matroid prophet inequalities against an almighty adversary | 对抗全知对手的单样本拟阵先知不等式 | 计算与组合 |
| 112 | Beyond the square-root exponent for depth-three circuits | 深度三电路超越平方根指数 | 计算与组合 |
| 113 | Approximate counting and entropy of perfect matchings | 近似计数与完美匹配熵猜想 | 计算与组合 |
| 114 | Approximate counting of common integer polymatroid bases | 公共整多拟阵基的近似计数 | 计算与组合 |
| 115 | Sampling and counting contingency tables with arbitrary margins | 任意边缘的列联表采样与计数 | 计算与组合 |
| 116 | Uniform black-box noncommutative identity testing across characteristics | 非交换公式的一致恒等测试 | 计算与组合 |
| 117 | Uniform sparsest cut: hardness and semidefinite gaps | Uniform Sparsest Cut：困难性与半定间隙 | 计算与组合 |
| 118 | Bin packing and unbounded configuration-LP gaps | 装箱的无界间隙与修正整数向上取整猜想 | 计算与组合 |
| 119 | The Courtade–Kumar and Hellinger conjectures | Courtade–Kumar 与 Hellinger 猜想 | 计算与组合 |
| 120 | Almost-linear-time exact matching and prescribed-degree factors in general graphs | 一般图中近线性时间的精确匹配 | 计算与组合 |
| 121 | Almost-linear approximation of edit distance | 编辑距离的近线性期望时间近似 | 计算与组合 |
| 122 | Quantitative trace-reconstruction bounds with a uniform decoder | 超多项式下界与由删除迹的拟多项式重建 | 计算与组合 |
| 124 | Polynomial-time scheduling on three identical machines | 三台同型机上的多项式时间调度 | 计算与组合 |
| 125 | The metric k-median approximation threshold and recovery | 度量 $k$-中位的逼近阈值 | 计算与组合 |
| 126 | Exponential semidefinite complexity of perfect matching | 完美匹配的指数半定复杂性 | 计算与组合 |
| 127 | Average sensitivity of polynomial threshold functions | 渐近 Gotsman–Linial 猜想 | 计算与组合 |
| 128 | A factor-two approximation for shortest common superstring | 最短公共超串的因子二近似 | 计算与组合 |
| 129 | Exponential state costs for two-way automata | 双向自动机的指数状态代价 | 计算与组合 |
| 130 | Exact Fourier transforms below $n\log n$ | 低于 $n\log n$ 的傅里叶变换 | 计算与组合 |
| 131 | Rapid mixing of graph switches for every degree sequence | 指定度图切换的多项式混合 | 计算与组合 |
| 132 | A superquadratic separation of sensitivity and block sensitivity | 二次敏感度猜想的反例 | 计算与组合 |
| 133 | The computational complexity of Weisfeiler–Leman refinement | Weisfeiler–Leman 细化的复杂性 | 计算与组合 |
| 134 | Generalized star height at most three | 至多三层的广义星高度 | 计算与组合 |
| 135 | Homogeneous depth-five lower bounds for iterated matrix multiplication | 矩阵乘积的尖锐深度五齐次复杂性 | 计算与组合 |
| 136 | A quasilinear PCP theorem for PPAD | 拟线性 PCP-for-PPAD 猜想 | 计算与组合 |
| 137 | One-tape time simulation in two-fifths-power space | 五分之二次幂空间的单带时间模拟 | 计算与组合 |
| 138 | Subset Sum in $O(2^{0.49n})$ time | $O(2^{0.49n})$ 时间的 Subset Sum | 计算与组合 |
| 139 | Subpolynomial query complexity for log-concave sampling | 对数凹采样的次多项式查询 | 计算与组合 |
| 140 | Memory–sample lower bounds for noiseless Gaussian regression | 无噪 Gaussian 回归的内存-样本下界 | 计算与组合 |
| 141 | Existential–universal real sentences in the counting hierarchy | 计数层级中的实数存在论与存在-全称句式 | 计算与组合 |
| 142 | Deterministic polynomial factorization over prime fields | 素域上的确定性多项式分解 | 计算与组合 |
| 143 | Hilbert's sixteenth problem: uniform bounds for limit cycles | Hilbert 第十六问题的极限环一致界 | 偏微分方程与动力系统 |
| 144 | Banach's simple Lebesgue-spectrum problem | Banach 简单 Lebesgue 谱问题 | 偏微分方程与动力系统 |
| 145 | Rokhlin's multiple-mixing problem | Rokhlin 多重混合问题 | 偏微分方程与动力系统 |
| 146 | Positive metric entropy for the standard map | 标准映射的 Sinai 正熵猜想 | 偏微分方程与动力系统 |
| 147 | The near-boundary Birkhoff conjecture | 近边界 Birkhoff 猜想 | 偏微分方程与动力系统 |
| 148 | The entropy-rate dimension formula for self-similar measures | 直线上自相似测度的维数公式 | 偏微分方程与动力系统 |
| 149 | Classwise permanence for weakly reversible mass-action systems | 弱可逆反应网络的持久性 | 偏微分方程与动力系统 |
| 150 | Weak mixing of triangular billiards with an irrational angle | 无理三角台球的弱混合 | 偏微分方程与动力系统 |
| 151 | A C1 counterexample to the entropy conjecture | Shub 熵猜想的 $C^1$ 反例 | 偏微分方程与动力系统 |
| 152 | Zero entropy does not guarantee a smooth positive-volume model | 零熵不保证光滑正体积模型 | 偏微分方程与动力系统 |
| 153 | Arithmetic classification and non-Pisot singularity for Bernoulli convolutions | Bernoulli 卷积的算术分类 | 偏微分方程与动力系统 |
| 154 | Pointwise multiple ergodic averages for mixing transformations | 混合变换的点态多重遍历平均 | 偏微分方程与动力系统 |
| 155 | A counterexample to periodic tiling in dimension three | 三维周期铺砌的反例 | 计算与组合 |
| 156 | Borsuk's conjecture fails in dimension nine | Borsuk 猜想在九维失效 | 计算与组合 |
| 157 | Graph coloring, clique minors, and Colin de Verdière invariants | Hadwiger 与 Colin de Verdière 猜想的反例 | 计算与组合 |
| 158 | The Euclidean plane cannot be colored with five colors | 欧氏平面不可五着色 | 计算与组合 |
| 159 | Erdős's reciprocal-sum conjecture and quasipolynomial Szemerédi bounds | Erdős 倒数和猜想与拟多项式 Szemerédi 界 | 计算与组合 |
| 160 | Superexponential van der Waerden numbers | 超指数的 van der Waerden 数 | 计算与组合 |
| 161 | Counterexamples to Sidorenko's conjecture and the forcing conjecture | Sidorenko 猜想与 forcing 猜想的反例 | 计算与组合 |
| 162 | Counterexamples to Ryser's covering conjecture | Ryser 覆盖与 Gyárfás 树覆盖猜想的反例 | 计算与组合 |
| 164 | Hindman's finite sums and products conjecture | Hindman 有限和与积猜想 | 计算与组合 |
| 165 | The Harary–Hill and Zarankiewicz crossing-number formulas | 完全图与完全二部图的精确交叉数 | 计算与组合 |
| 166 | The higher-dimensional Erdős distinct-distances conjecture | 高维 Erdős 不同距离猜想 | 计算与组合 |
| 167 | Planar distinct distances and unit-distance bounds | 钉点距离与平面单位距离的幂节省 | 计算与组合 |
| 168 | Combinatorial invariance of Kazhdan–Lusztig polynomials | Kazhdan–Lusztig 多项式的组合不变性 | 计算与组合 |
| 169 | Shareshian–Wachs elementary positivity | Shareshian–Wachs 的 $e$-正性猜想 | 计算与组合 |
| 170 | Sharp logarithmic exponents for off-diagonal Ramsey numbers | 非对角 Ramsey 数的尖锐对数指数 | 计算与组合 |
| 171 | The hypercube Ramsey conjecture | 超立方 Ramsey 猜想 | 计算与组合 |
| 172 | Classification of finite Euclidean Ramsey configurations | 有限欧氏 Ramsey 构型的分类 | 计算与组合 |
| 173 | Seymour's second-neighborhood conjecture | Seymour 第二邻域猜想 | 计算与组合 |
| 174 | Deterministic construction of strong thin spanning trees | 强细生成树的确定性构造 | 计算与组合 |
| 175 | Talagrand's expectation thresholds, discrete convexity, and graph decompositions | Talagrand 猜想与期望阈值处的图分解 | 计算与组合 |
| 176 | The second Kahn–Kalai conjecture with an edge-count bound | 第二 Kahn–Kalai 猜想 | 计算与组合 |
| 177 | Bounded-degree coboundary expanders | 每个维数的有界度余边界扩张子 | 计算与组合 |
| 178 | Deterministic nonbipartite Ramanujan graphs in every fixed degree | 每个固定度数的确定性非二部 Ramanujan 图 | 计算与组合 |
| 179 | The circulant Hadamard and Barker-sequence conjectures | 循环 Hadamard 猜想 | 计算与组合 |
| 180 | Barnette's Hamiltonian-cycle conjecture | Barnette 的哈密顿圈猜想 | 计算与组合 |
| 181 | The Erdős–Gallai cycle-decomposition conjecture | Erdős–Gallai 圈分解猜想 | 计算与组合 |
| 182 | Power savings for intersective polynomial differences and prime arguments | 无多项式差集的幂节省 | 计算与组合 |
| 183 | Power savings for planar halving lines and k-sets | 平面对分线与 $k$-集的幂节省 | 计算与组合 |
| 184 | Correspondence coloring with a fixed forbidden subgraph | 禁止子图图的着色与独立集 | 计算与组合 |
| 185 | Counterexamples to infinite matroid intersection and packing/covering | 无限拟阵交与 packing/covering 的反例 | 计算与组合 |
| 186 | Uniform influence and sharp thresholds for graph and hypergraph properties | Friedgut–Kalai 图与超图阈值猜想 | 计算与组合 |
| 187 | Snaky in 21 Maker moves | 21 步造出 Snaky | 计算与组合 |
| 188 | The sharp terminal leave in random triangle removal | 随机三角形移除中的尖锐常数 | 计算与组合 |
| 189 | Cycle–clique Ramsey numbers | 精确的圈-团 Ramsey 数 | 计算与组合 |
| 190 | Polynomial removal fails for ordered binary matrices | 有序二值矩阵的多项式移除失效 | 计算与组合 |
| 191 | A power improvement in the Heilbronn triangle lower bound | Heilbronn 三角形问题的幂改进 | 计算与组合 |
| 192 | Boolean functions violate the square-root degree bound by arbitrary factors | Gopalan–Servedio 猜想的反例 | 计算与组合 |
| 193 | Serre's intersection-multiplicity conjecture | Serre 交重数猜想 | 代数、逻辑与群论 |
| 194 | Lech's multiplicity conjecture | Lech 重数猜想 | 代数、逻辑与群论 |
| 195 | A counterexample to the small Cohen–Macaulay module conjecture | 小 Cohen–Macaulay 模猜想的反例 | 代数、逻辑与群论 |
| 196 | A counterexample to Kaplansky's zero-divisor conjecture | Kaplansky 零因子猜想的反例 | 代数、逻辑与群论 |
| 197 | A torsion-free group algebra that is not directly finite | 非 sofic 群与群环反例 | 代数、逻辑与群论 |
| 198 | A counterexample to finitistic-dimension finiteness | 小有限维数猜想的反例 | 代数、逻辑与群论 |
| 199 | Counterexamples to Auslander–Reiten, Tachikawa and related homological conjectures | Auslander–Reiten、Tachikawa 与 Nakayama 猜想的反例 | 代数、逻辑与群论 |
| 200 | Eisenbud–Green–Harris and lex-plus-powers | 特征零的 Eisenbud–Green–Harris 与 lex-plus-powers | 代数、逻辑与群论 |
| 201 | A counterexample to Kurosh's division-ring problem | Kurosh 除环问题的反例 | 代数、逻辑与群论 |
| 202 | The blockwise Alperin weight conjecture | 分块 Alperin 权猜想 | 代数、逻辑与群论 |
| 203 | Donovan's conjecture over fields and complete mixed-characteristic DVRs | 域上与离散赋值环上的 Donovan 猜想 | 代数、逻辑与群论 |
| 204 | Tensor saturation for even spin groups | 偶数 spin 群的张量饱和 | 代数、逻辑与群论 |
| 205 | Saxl's conjecture and universal tensor squares | Saxl 猜想与通用张量平方 | 代数、逻辑与群论 |
| 206 | Finite lattice representation and undecidability | 有限格表示：反例与不可判定性 | 代数、逻辑与群论 |
| 207 | The ℓ¹-Bass conjecture for all discrete groups | $\ell^1$-Bass 与复 Bass 迹猜想 | 代数、逻辑与群论 |
| 208 | Finite symmetric tensor categories and the Verlinde tower | 有限 Benson–Etingof–Ostrik 猜想 | 代数、逻辑与群论 |
| 209 | Integral counterexamples to Gersten's conjecture | Gersten 猜想的整反例 | 代数、逻辑与群论 |
| 210 | Foulkes' conjecture for sixth powers and quadratic stabilization | Foulkes 猜想的六次幂与二次稳定化 | 代数、逻辑与群论 |
| 211 | The geometric phase diagram, diffusion, and spectra of random planar maps | 随机平面映射的几何、扩散与谱 | 概率与数理物理 |
| 212 | Planar first-passage geometry and the absence of bigeodesics | 平面首次通过渗流中无大测地线与光滑极限形状 | 概率与数理物理 |
| 213 | Critical percolation on every quasi-transitive graph | 拟传递图上无无限临界团簇 | 概率与数理物理 |
| 214 | The Benjamini–Schramm nonuniqueness conjecture | Benjamini–Schramm 非唯一性猜想 | 概率与数理物理 |
| 215 | Canonical $O(3)$ continuum limit and exact $O(4)$ mass asymptotics | 平面 $O(n)$ 模型的有质量连续极限与精确质量渐近 | 概率与数理物理 |
| 216 | Critical and near-critical XY scaling and BKT universality | 平面 XY 模型的临界对数修正与 BKT 标度 | 概率与数理物理 |
| 217 | The low-temperature Sherrington–Kirkpatrick fluctuation law | 低温 Sherrington–Kirkpatrick 涨落律 | 概率与数理物理 |
| 218 | Conformal universality for weakly interacting and random-bond Ising models | 弱相互作用与无序 Ising 模型的共形普适性 | 概率与数理物理 |
| 219 | GOE bulk universality for regular graphs with weak Anderson disorder | 弱无序随机正则图的 GOE 普适性 | 概率与数理物理 |
| 220 | Directional zero–one laws beyond iid environments and iid ballisticity | 随机环境中的方向零一律与 ballisticity | 概率与数理物理 |
| 221 | The Mézard–Parisi formula for diluted spin glasses | 稀释自旋玻璃的 Mézard–Parisi 公式 | 概率与数理物理 |
| 222 | Perceptron free energies and microscopic jamming exponents | Perceptron 自由能与微观 jamming | 概率与数理物理 |
| 223 | Random-cluster interfaces: critical, disordered, thermal, and natural-time scaling | 方格随机簇界面的共形极限 | 概率与数理物理 |
| 224 | Critical and quenched near-critical universality for Poisson–Voronoi percolation | Voronoi 渗流的临界与近临界普适性 | 概率与数理物理 |
| 225 | Gaussian free field limits throughout the balanced six-vertex regime | 平衡六顶点模型的 Gaussian 自由场极限 | 概率与数理物理 |
| 226 | The double-dimer loop ensemble converges to CLE4 | 半平面中的双二聚体 $\mathrm{CLE}_4$ 猜想 | 概率与数理物理 |
| 227 | Critical SK autocorrelation processes and dynamics across the temperature transition | Sherrington–Kirkpatrick 模型的动力学相变 | 概率与数理物理 |
| 228 | Continuum phase transitions for radial pair potentials | 径向对势的连续相变 | 概率与数理物理 |
| 229 | Exact three- and four-state reconstruction thresholds and four-state tree capacity | 尖锐的三态与四态重构阈值 | 概率与数理物理 |
| 230 | Exact Hausdorff gauges for SLE | SLE 的精确 Hausdorff 测度 | 概率与数理物理 |
| 231 | The free uniform spanning forest is a factor of IID | 自由一致生成森林是 IID 的因子 | 概率与数理物理 |
| 232 | Gaussian fields and interfaces for triangular-lattice Lipschitz heights | Lipschitz 高度的 Gaussian 场与 SLE 界面 | 概率与数理物理 |
| 233 | The joint critical Ashkin–Teller current limit | 临界 Ashkin–Teller 的联合标度极限 | 概率与数理物理 |
| 234 | All-temperature pressure of orthogonally invariant Ising spin glasses | 正交不变 Ising 自旋玻璃的全温度压力 | 概率与数理物理 |
| 235 | Limiting random SAT thresholds, sharp variance and computability | 随机 SAT 阈值、尖锐方差与可计算性 | 概率与数理物理 |
| 236 | The exact factor-of-IID threshold for free Ising spins on trees | 树上自由 Ising 态的 factor-of-IID 阈值 | 概率与数理物理 |
| 237 | The three-quarter exponent for honeycomb self-avoiding walk | 蜂窝格行走的四分之三指数 | 概率与数理物理 |
| 238 | Optimal logarithmic mixing of the Thorp shuffle | Thorp shuffle 的最优对数混合 | 概率与数理物理 |
| 239 | Sharp singularity rates for symmetric random sign matrices | 对称符号矩阵的尖锐奇异性速率 | 概率与数理物理 |
| 240 | Shelah's eventual categoricity and the prescribed-threshold obstruction | Shelah 最终范畴性猜想 | 代数、逻辑与群论 |
| 241 | Rigidity of the Turing degrees | 图灵度的刚性 | 代数、逻辑与群论 |
| 242 | Single-fold Diophantine representations and undecidability under an at-most-one-solution promise | 单重丢番图表示 | 代数、逻辑与群论 |
| 243 | Separating choiceless counting from polynomial time and witnessed choice | 无选择计数不刻画多项式时间 | 代数、逻辑与群论 |
| 244 | The Partition Principle does not imply Choice | 划分原理不蕴含选择 | 代数、逻辑与群论 |
| 245 | Weak normalization implies strong normalization in pure type systems | $\beta$-Barendregt–Geuvers–Klop 猜想 | 代数、逻辑与群论 |
| 246 | Cannon's conjecture | Cannon 猜想 | 代数、逻辑与群论 |
| 247 | An infinite finitely presented residually finite 2-group and a finitely presented nil algebra | 无限有限表示剩余有限 2-群 | 代数、逻辑与群论 |
| 248 | Thompson's group F is nonamenable | Thompson 群 $F$ 非可均 | 代数、逻辑与群论 |
| 249 | A finitely generated Eilenberg–Ganea counterexample | Eilenberg–Ganea 的有限生成反例 | 代数、逻辑与群论 |
| 250 | Boone–Higman embeddings with higher finiteness | Boone–Higman 猜想与高阶有限性 | 代数、逻辑与群论 |
| 251 | Amenability, unitarizability, and strong Ulam stability | 可均性、可酉化与 Ulam 稳定性 | 代数、逻辑与群论 |
| 252 | A torsion-free hyperbolic group that is neither residually finite nor linear over any field | 非剩余有限的无挠双曲群 | 代数、逻辑与群论 |
| 253 | An infinite finitely presented simple amenable group | 无限有限表示单可均群 | 代数、逻辑与群论 |
| 254 | Classifying spaces and geometric obstructions for Artin groups | Artin 群的分类空间与几何障碍 | 代数、逻辑与群论 |
| 255 | Quasi-isometric recognition of virtually polycyclic groups | 虚拟多循环群的拟等距刚性 | 代数、逻辑与群论 |
| 256 | Nonsingular systems of equations over arbitrary groups | 群上方程的 Howie 猜想 | 代数、逻辑与群论 |
| 257 | A hyperbolic group without a geometric CAT(0) action | 无几何 CAT(0) 作用的双曲群 | 代数、逻辑与群论 |
| 258 | Gersten's conjecture and virtual compact specialness of one-relator groups | 单关系群的 Gersten 猜想 | 代数、逻辑与群论 |
| 259 | A group without fixed price | 无固定价格的群 | 代数、逻辑与群论 |
| 260 | Spacetime Penrose inequalities: enclosing area, charge, rotation, and anti-de Sitter extensions | 时空 Penrose 不等式与刚性 | 概率与数理物理 |
| 261 | Localization and delocalization in the Anderson model | Anderson 模型的局域化与离域化 | 概率与数理物理 |
| 262 | Sharp finite-matrix Lieb–Thirring inequalities and all equality cases | 尖锐的一维 Lieb–Thirring 不等式 | 概率与数理物理 |
| 263 | The ionization and generalized ionization conjectures | 电离与广义电离猜想 | 概率与数理物理 |
| 264 | Strong cosmic censorship near two-ended Kerr data | 双端 Kerr 数据附近的强宇宙监督 | 概率与数理物理 |
| 265 | Area laws and tensor networks for two-dimensional gapped systems | 二维有隙面积律 | 概率与数理物理 |
| 266 | Exactly three mutually unbiased bases in dimension six | 六维恰有三个互无偏基 | 概率与数理物理 |
| 267 | Positive-temperature Bose–Einstein condensation and exact quantum depletion | 正温 Bose–Einstein 凝聚与量子耗尽 | 概率与数理物理 |
| 268 | The spin-one Haldane gap | spin-one Haldane 间隙 | 概率与数理物理 |
| 269 | Uniform Laughlin gap and stability under bounded scalar disorder | Laughlin 间隙与其对标量无序的稳定性 | 概率与数理物理 |
| 270 | Threshold and positive-energy bound states of the BFSS matrix model | BFSS 模型的阈值与正能量束缚态 | 概率与数理物理 |
| 271 | Bloch's law, its lattice correction, and the spherical magnetization law | Bloch 定律与自发铁磁序 | 概率与数理物理 |
| 272 | Entanglement without distillable secret key | 无密钥纠缠与 PPT-平方猜想 | 概率与数理物理 |
| 273 | The entropy photon-number inequality | 熵光子数不等式 | 概率与数理物理 |
| 274 | Parity is not in QAC0 | QAC0 的 Moore 奇偶猜想 | 概率与数理物理 |
| 275 | QMA-hardness of continuum Coulomb energy | 连续 Coulomb 能量的 QMA-困难性 | 概率与数理物理 |
| 276 | Classical capacity of generalized amplitude damping | 广义振幅阻尼的经典容量 | 概率与数理物理 |
| 277 | Threshold repetition for entangled games | 纠缠对策的阈值重复 | 概率与数理物理 |
| 278 | Failure of Kohn–Sham ensemble representation | Kohn–Sham 系综表示的失败 | 概率与数理物理 |
| 279 | Exact quantum factoring over a fixed finite gate set | 固定有限门集上的精确量子分解 | 概率与数理物理 |
| 280 | Unitary vertex operator algebras and conformal nets | 强有理幺顶点算子代数的强局域性 | 概率与数理物理 |
| 281 | QAOA attains the SK optimum in the thermodynamic-first limit | QAOA 对 SK 模型的最优性 | 概率与数理物理 |
| 282 | From scale symmetry to local conformal symmetry in four-dimensional QFT | 四维量子场论中的标度到共形增强 | 概率与数理物理 |
| 283 | Polynomial-time unitary synthesis from a Boolean oracle | 由布尔神谕的多项式时间常数误差酉合成 | 概率与数理物理 |
| 284 | The optimal quartic separation between randomized and quantum queries | 随机-量子查询的最优指数 | 概率与数理物理 |
| 285 | Counterexamples to Baum–Connes and Kadison–Kaplansky | Baum–Connes 与 Kadison–Kaplansky 的反例 | 分析与算子代数 |
| 286 | Rigidity and arithmetic of lattice von Neumann algebras | 格 von Neumann 代数的算术刚性 | 分析与算子代数 |
| 287 | Isomorphism of the free group factors | 所有非阿贝尔自由群因子同构 | 分析与算子代数 |
| 288 | Kadison's similarity conjecture | Kadison 相似猜想 | 分析与算子代数 |
| 289 | Strong Kadison–Kastler stability and its spatial boundaries | 强 Kadison–Kastler 猜想 | 分析与算子代数 |
| 290 | Relative bicentralizers and modular spectral recovery | Connes 双中心化子猜想与相对双中心化子 | 分析与算子代数 |
| 291 | Cuntz comparison, nuclear dimension, and equivariant Jiang–Su stability | Toms–Winter 与等变 Jiang–Su 稳定性 | 分析与算子代数 |
| 292 | Kirchberg's $\mathcal O_2$ norm-ultrapower embedding problem | Kirchberg 范数超幂嵌入问题的反例 | 分析与算子代数 |
| 293 | Invariant projections, hyperinvariant subspaces, and transitive algebras | 超不变子空间问题的反例 | 分析与算子代数 |
| 294 | Kaplansky's quasitrace conjecture and failure of tensor-product stable finiteness | Kaplansky 拟迹猜想的反例 | 分析与算子代数 |
| 295 | The Kadison–Ringrose cohomology conjecture | Kadison–Ringrose 上同调猜想 | 分析与算子代数 |
| 296 | The generator problem for finite factors | 有限因子的生成元问题 | 分析与算子代数 |
| 297 | A ZFC counterexample to Naimark's problem | Naimark 问题的 ZFC 反例 | 分析与算子代数 |
| 298 | Two notions of free entropy differ even when both are finite | Voiculescu 自由熵等式猜想的反例 | 分析与算子代数 |
| 299 | The Kirchberg–Rørdam character criterion and infinite tensor-power Jiang–Su stability | Kirchberg–Rørdam 特征判据 | 分析与算子代数 |
| 300 | Approximation and quadratic strong-operator paving | Popa–Vaes 二次强算子铺砌猜想 | 分析与算子代数 |
| 301 | Trace cones and Razak–Jacelon stabilization | Razak–Jacelon 稳定化之后的迹锥分类 | 分析与算子代数 |
| 302 | Radius of comparison equals half the mean dimension | 极小整数作用的 Phillips–Toms 公式 | 分析与算子代数 |
| 303 | Weak pure infiniteness and Cuntz-algebra absorption | 从通常纯无限到强纯无限 | 分析与算子代数 |
| 304 | The Hilbert–Smith conjecture in every dimension | 每个维数的 Hilbert–Smith 猜想 | 凸几何、微分几何与拓扑 |
| 305 | Four-dimensional disk embedding and Wall's conjecture | 圆盘嵌入与 Wall 流形猜想的反例 | 凸几何、微分几何与拓扑 |
| 306 | The purely cosmetic surgery conjecture | $S^3$ 中纽结的纯装饰手术猜想 | 凸几何、微分几何与拓扑 |
| 307 | Failure of rational injectivity for maximal coarse assembly | 极大粗装配映射有理单射性的失败 | 凸几何、微分几何与拓扑 |
| 308 | Finite Smith–Toda complexes at every height | 素数可变时每个高度的 Smith–Toda 复形 | 凸几何、微分几何与拓扑 |
| 309 | The Kervaire invariant problem at the prime three | 素数三处的 Kervaire 不变量问题 | 凸几何、微分几何与拓扑 |
| 310 | Quillen's conjecture in rational homology | 有理同调中的 Quillen 猜想 | 凸几何、微分几何与拓扑 |
| 311 | The Hovey–Strickland and Chai conjectures | Chai 的不变量理想猜想 | 凸几何、微分几何与拓扑 |
| 312 | The Grothendieck homotopy hypothesis | Grothendieck 同伦假设 | 凸几何、微分几何与拓扑 |
| 313 | Finite generation for the $K(n)$-local sphere | $K(n)$-局部球的有限生成 | 凸几何、微分几何与拓扑 |
| 314 | Cyclic length and chromatic fixed-point loss | 有限 $p$-群的色度 Smith 不动点问题 | 凸几何、微分几何与拓扑 |
| 315 | The four-dimensional Singer conjecture | 四维 Singer 猜想 | 凸几何、微分几何与拓扑 |
| 316 | Curtis's conjecture | Curtis 猜想 | 凸几何、微分几何与拓扑 |
| 317 | Thomason model structures in all strict higher dimensions | 每个严格高维中的 Thomason 模型结构 | 凸几何、微分几何与拓扑 |
| 318 | Chromatic splitting: filtrations and counterexamples | 色度分裂：反例与滤链 | 凸几何、微分几何与拓扑 |
| 319 | Counterexamples to finite generation at chromatic height two | 高度二处 Hahn–Wilson 猜想的反例 | 凸几何、微分几何与拓扑 |
| 320 | Nonhomeomorphic closed aspherical four-manifolds | Borel 刚性的四维反例 | 凸几何、微分几何与拓扑 |
| 321 | A counterexample to Wall's finite D(2) problem | Wall 有限 D(2) 猜想的反例 | 凸几何、微分几何与拓扑 |
| 322 | Tingley's sphere-isometry problem | Tingley 球等距问题 | 分析与算子代数 |
| 323 | Independence of the separable quotient problem | 可分商问题的相对独立性 | 分析与算子代数 |
| 324 | Lipschitz equivalent Banach spaces need not be linearly isomorphic | 无双线性同构的 Lipschitz 等价 | 分析与算子代数 |
| 325 | The complete Crouzeix conjecture | 完全 Crouzeix 猜想 | 分析与算子代数 |
| 326 | The cotype–cotype conjecture under the approximation property | 逼近性质下的余型–余型猜想 | 分析与算子代数 |
| 327 | Markov type characterizes superreflexivity | Markov 型刻画超自反性 | 分析与算子代数 |
| 328 | Nonexpansive fixed points in reflexive Banach spaces | 自反 Banach 空间中非扩张映射的不动点 | 分析与算子代数 |
| 329 | A counterexample to metric-entropy duality | Pietsch 度量熵对偶猜想的反例 | 分析与算子代数 |
| 330 | A uniformly discrete counterexample to bounded approximation in Lipschitz-free spaces | Kalton Lipschitz 自由逼近问题的否定答案 | 分析与算子代数 |
| 331 | Reflexive midpoint convexity and diamond distortion | 无渐近一致凸重赋范的渐近中点一致凸性 | 分析与算子代数 |
| 332 | Metric Markov cotype of ℓ1 and Hilbert-space Lipschitz extension | $\ell_1$ 的度量 Markov 余型二 | 分析与算子代数 |
| 333 | Smooth isometric immersions of surfaces into ℝ4 | 曲面到 $\mathbb{R}^4$ 的光滑等距浸入 | 凸几何、微分几何与拓扑 |
| 334 | A smooth surface metric with no local isometric immersion in ℝ3 | 无 $\mathbb{R}^3$ 局部浸入的光滑曲面度量 | 凸几何、微分几何与拓扑 |
| 335 | Gromov's integral scalar-curvature bound for simplicial volume | Gromov 的积分标量曲率不等式 | 凸几何、微分几何与拓扑 |
| 336 | Spectral scalar curvature, Urysohn width, and macroscopic dimension | 谱标量曲率与余维二宽度 | 凸几何、微分几何与拓扑 |
| 337 | Sharp Cartan–Hadamard isoperimetry and rigidity | Cartan–Hadamard 等周与 CAT(0) 填充 | 凸几何、微分几何与拓扑 |
| 338 | Yau's uniformization conjecture | Yau 单值化猜想 | 凸几何、微分几何与拓扑 |
| 339 | Katok's entropy rigidity conjecture | Katok 熵刚性猜想 | 凸几何、微分几何与拓扑 |
| 340 | A counterexample to the nearby Lagrangian conjecture | 近 Lagrangian 猜想的反例 | 凸几何、微分几何与拓扑 |
| 341 | Donaldson's hypersymplectic deformation conjecture | Donaldson 超辛形变猜想 | 凸几何、微分几何与拓扑 |
| 342 | Donaldson's tamed-to-compatible conjecture | Donaldson 的驯服-相容猜想 | 凸几何、微分几何与拓扑 |
| 343 | Symplectic ball packing in higher dimensions | 高维辛球装填的尖锐判据 | 凸几何、微分几何与拓扑 |
| 344 | The metric Blaschke conjecture | 度量 Blaschke 猜想 | 凸几何、微分几何与拓扑 |
| 345 | Infinitely many closed geodesics on Riemannian spheres and closed three-manifolds | 球面与三维流形上的无穷多闭测地线 | 凸几何、微分几何与拓扑 |
| 346 | Sharp singular-set bounds for stationary integral varifolds | 稳定整变量体奇点集的尖锐界 | 凸几何、微分几何与拓扑 |
| 347 | Counterexamples to stable-Morse and strong Arnold fixed-point bounds | Arnold 不动点猜想强形式的反例 | 凸几何、微分几何与拓扑 |
| 348 | Nonnegative-curvature Einstein classification and an L2 topological gap | 非负曲率 Einstein 四维流形与拓扑间隙 | 凸几何、微分几何与拓扑 |
| 349 | The Solomon–Yau least-volume conjecture | Solomon–Yau 最小体积猜想 | 凸几何、微分几何与拓扑 |
| 350 | Yau's nodal bounds: surfaces and higher dimensions | Yau 节点猜想：曲面与反例 | 凸几何、微分几何与拓扑 |
| 351 | Scalar curvature and finite-time Ricci-flow singularities | 标量曲率检测四维 Ricci 流奇点 | 凸几何、微分几何与拓扑 |
| 352 | A finite-time singularity of Calabi flow | Calabi 流的有限时间奇点 | 凸几何、微分几何与拓扑 |
| 353 | Affine Bernstein rigidity through dimension nine and a smooth dimension-ten counterexample | 仿射 Bernstein 刚性的尖锐维数阈值 | 凸几何、微分几何与拓扑 |
| 354 | The isoperimetric profile of the cubic three-torus | 立方三维环面中的等周区域 | 凸几何、微分几何与拓扑 |
| 355 | Unique tangent flows at the first surface singularity | 首次曲面奇点处的切流唯一性 | 凸几何、微分几何与拓扑 |
| 356 | Gigli's characterization of Alexandrov curvature | Gigli 的 Alexandrov 曲率刻画 | 凸几何、微分几何与拓扑 |
| 357 | Bi-Lipschitz coordinates at every regular RCD point | 每个正则 RCD 点处的双 Lipschitz 坐标 | 凸几何、微分几何与拓扑 |
| 358 | A three-manifold without conjugate points or nonpositive curvature | 无共轭点但无非正曲率度量的三维流形 | 凸几何、微分几何与拓扑 |
| 359 | Negative Kähler curvature without bounded holomorphic coordinates | 负 Kähler 曲率但无有界全纯坐标 | 凸几何、微分几何与拓扑 |
| 360 | Weak MTW curvature gives convexity and regular optimal transport | Villani 凸性猜想与正则最优传输 | 凸几何、微分几何与拓扑 |
| 361 | Failure of integer-degree harmonic dimension comparison | 对 Yau 调和维数界的反例 | 凸几何、微分几何与拓扑 |
| 362 | Global smoothness for relativistic Vlasov–Maxwell | 相对论 Vlasov–Maxwell 方程的全局光滑性 | 偏微分方程与动力系统 |
| 363 | Nonuniqueness with local conservation for the hard-sphere Boltzmann equation | 具精确局部守恒的 Boltzmann 非唯一性 | 偏微分方程与动力系统 |
| 364 | Kinetic limits and fluctuations over the Boltzmann lifespan | Boltzmann 生存期内的动力学极限与涨落 | 偏微分方程与动力系统 |
| 365 | Joint metric and connection recovery from one boundary patch | 由单一边界片联合恢复度量与联络 | 偏微分方程与动力系统 |
| 366 | The planar Mumford–Shah regularity conjecture and local weak-L4 gradient bounds | 平面 Mumford–Shah 正则性猜想 | 偏微分方程与动力系统 |
| 367 | The critical dimension for the one-phase Bernoulli problem | 单相 Bernoulli 问题的临界维数 | 偏微分方程与动力系统 |
| 368 | The three-dimensional Ball–Evans approximation problem | 三维 Ball–Evans 逼近问题 | 偏微分方程与动力系统 |
| 369 | The hot spots conjecture for simply connected planar domains | 单连通平面域的 hot spots 猜想 | 偏微分方程与动力系统 |
| 370 | The Lane–Emden and Hénon–Lane–Emden conjectures | 次临界 Lane–Emden 与 Hénon–Lane–Emden 猜想 | 偏微分方程与动力系统 |
| 371 | Stable blowup for the defocusing Schrödinger equation | 散焦 Schrödinger 方程的稳定爆破 | 偏微分方程与动力系统 |
| 372 | Global uniqueness in smooth isotropic elasticity | 光滑各向同性弹性的全局唯一性 | 偏微分方程与动力系统 |
| 373 | Nonattainment of the three-marginal Coulomb Monge problem | 三边缘 Coulomb 输运中的非可达性 | 偏微分方程与动力系统 |
| 374 | Sharp one-third stability of Brenier maps | 最优传输映射的尖锐三分之一稳定性 | 偏微分方程与动力系统 |
| 375 | De Giorgi's conjecture in dimension eight | 八维的 De Giorgi 猜想 | 偏微分方程与动力系统 |
| 376 | Universal computation in forced Navier–Stokes flows | 受迫 Navier–Stokes 流中的通用计算 | 偏微分方程与动力系统 |
| 377 | Interior $C^{1,\alpha}$ regularity for infinity-harmonic functions | 无穷调和函数的内部 $C^{1,\alpha}$ 正则性 | 偏微分方程与动力系统 |
| 378 | Disproof of the Exponential Time Hypothesis | 指数时间假设被否证 | 计算与组合 |
| 379 | Euclidean tensor geometry and its applications to complexity and combinatorics | 张量的欧氏几何及其在复杂性与组合中的应用 | 计算与组合 |
| 380 | Strongly polynomial-time linear programming | 强多项式时间线性规划 | 计算与组合 |
| 381 | Exotic four-spheres and the smooth Poincaré conjecture | 异种四维球面与光滑 Poincaré 猜想 | 凸几何、微分几何与拓扑 |
| 382 | Arithmetic tensor geometry, periods and transcendence | 算术张量几何、周期与超越性 | 数论 |
| 383 | Diophantine problems | 丢番图问题 | 数论 |
| 384 | The extended Riemann hypothesis for Dedekind zeta functions | 戴德金 ζ 函数上的扩展黎曼猜想 | 数论 |
| 385 | Beal's conjecture and powerful progressions | 比尔猜想与强幂级数 | 数论 |
| 386 | The Birch and Swinnerton-Dyer rank conjecture and Tate–Shafarevich groups | Birch–Swinnerton-Dyer 秩猜想与 Tate–Shafarevich 群 | 数论 |

## 二、手稿

756 行，按族号分组，八个学科小节与[族目录](catalog-01-number-theory.md)的八页一一对应。英文标题指向仓库 `preprints/` 下该篇的目录。

### 1. 数论（36 族 / 78 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 001 | [Milne's rationality conjecture for abelian varieties](https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/paper.pdf) | 阿贝尔簇的 Milne 有理性猜想 |
| 002 | [Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf) | 低 Selmer 余秩下的精确 BSD 公式 |
| 002 | [The Selmer converse for elliptic curves at every prime](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf) | 每个素数处椭圆曲线的 Selmer 逆命题 |
| 002 | [The two-primary Birch–Swinnerton-Dyer formula in Selmer corank at most one](https://github.com/openai/math/blob/main/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/paper.pdf) | Selmer 余秩至多一时二主成分的 BSD 公式 |
| 003 | [The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re s &gt; 7/8](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf) | 拟黎曼猜想：$\operatorname{Re} s > 7/8$ 的无零点半平面 |
| 003 | [The Quasi-Riemann Hypothesis (alternate 11/12 proof)](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf) | 拟黎曼猜想的 11/12 另证 |
| 003 | [Uniform exclusion of Landau–Siegel zeros](https://github.com/openai/math/blob/main/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf) | Landau–Siegel 零点的统一排除 |
| 004 | [Hilbert's tenth problem over the rational numbers](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf) | $\mathbb{Q}$ 上的 Hilbert 第十问题 |
| 004 | [A pointwise 2-converse for elliptic curves with rational two-torsion](https://github.com/openai/math/blob/main/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/paper.pdf) | 带有理二挠的点式 2-逆命题 |
| 005 | [Catalan's constant is irrational](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf) | Catalan 常数是无理数 |
| 006 | [Goldfeld's analytic density conjecture and the 2-converse for elliptic curves](https://github.com/openai/math/blob/main/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/paper.pdf) | 解析密度与 2-逆命题 |
| 006 | [The mean analytic rank of quadratic twists of elliptic curves](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/paper.pdf) | 平均解析秩 |
| 007 | [Ordinary two-point correlations of multiplicative functions](https://github.com/openai/math/blob/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf) | 乘性函数的通常两点相关 |
| 008 | [The Deligne-Drinfeld conjecture](https://github.com/openai/math/blob/main/preprints/The-Deligne-Drinfeld-conjecture-September-23-2026/paper.pdf) | Deligne–Drinfeld 猜想 |
| 009 | [Reconstruction of Function Fields from Mod-ℓ Milnor K-Theory](https://github.com/openai/math/blob/main/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/mod-ell-bogomolov-pop.pdf) | 由模 $\ell$ Milnor $K$ 理论重构函数域 |
| 009 | [Reconstruction from Milnor K-theory modulo the characteristic](https://github.com/openai/math/blob/main/preprints/Reconstruction-from-Milnor-K-theory-modulo-the-characteristic-October-5-2026/paper.pdf) | 由模特征 Milnor $K$ 理论的重构 |
| 009 | [The Bogomolov-Pop reconstruction theorem](https://github.com/openai/math/blob/main/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/paper.pdf) | Bogomolov–Pop 重构定理 |
| 010 | [Unrestricted pro-modularity at the prime two](https://github.com/openai/math/blob/main/preprints/Unrestricted-pro-modularity-at-the-prime-two-October-6-2026/two-adic-promodularity.pdf) | 无限制 pro-模性 |
| 010 | [The Dimension of the Two-Adic Hecke Algebra at Odd Level](https://github.com/openai/math/blob/main/preprints/The-Dimension-of-the-Two-Adic-Hecke-Algebra-at-Odd-Level-October-5-2026/two-adic-hecke.pdf) | 2 进 Hecke 维数 |
| 010 | [Fontaine–Mazur modularity at the prime 2](https://github.com/openai/math/blob/main/preprints/Fontaine-Mazur-modularity-at-the-prime-2-October-6-2026/paper.pdf) | 素数 2 处的 Fontaine–Mazur 模性 |
| 011 | [Weighted dilation graphs, smooth shifted primes and totient fibers](https://github.com/openai/math/blob/main/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/paper.pdf) | 加权膨胀图、光滑平移素数与原像纤维 |
| 011 | [The Poisson-Dirichlet law for prime predecessors](https://github.com/openai/math/blob/main/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf) | 素数前驱的 Poisson–Dirichlet 律 |
| 011 | [Prime Predecessors with an Even Number of Prime Factors](https://github.com/openai/math/blob/main/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/paper.pdf) | 素因子个数为偶的素数前驱 |
| 012 | [The joint Dickman law for consecutive integers](https://github.com/openai/math/blob/main/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf) | 相邻整数的联合 Dickman 律 |
| 013 | [The additive indecomposability of the primes](https://github.com/openai/math/blob/main/preprints/the-additive-indecomposability-of-the-primes-September-24-2026/paper.pdf) | 素数的加法不可分解性 |
| 014 | [Global Arthur Enhancements of Cuspidal Excursion Parameters](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf) | 尖点偏移参数的全局 Arthur 提升 |
| 014 | [Rationality of the Canonical Unramified Arthur Filtration](https://github.com/openai/math/blob/main/preprints/Rationality-of-the-Canonical-Unramified-Arthur-Filtration-September-24-2026/paper.pdf) | 非分歧 Arthur 滤链 |
| 014 | [Ramanujan-Arthur Decompositions of Cuspidal Functions at Full Finite Level](https://github.com/openai/math/blob/main/preprints/Ramanujan-Arthur-Decompositions-of-Cuspidal-Functions-at-Full-Finite-Level-September-24-2026/paper.pdf) | 全有限水平的 Arthur 分解 |
| 014 | [Temperedness at ramified places for globally generic exceptional groups](https://github.com/openai/math/blob/main/preprints/Temperedness-at-ramified-places-for-globally-generic-exceptional-groups-October-5-2026/ramified-ramanujan.pdf) | 全局一般例外群在分歧位的缓和性 |
| 014 | [The Restricted Geometric Langlands Equivalence in Positive Characteristic](https://github.com/openai/math/blob/main/preprints/The-Restricted-Geometric-Langlands-Equivalence-in-Positive-Characteristic-September-24-2026/paper.pdf) | 限制几何 Langlands |
| 014 | [Constructible tame Hecke eigensheaves in positive characteristic](https://github.com/openai/math/blob/main/preprints/Constructible-tame-Hecke-eigensheaves-in-positive-characteristic-October-5-2026/constructible-tame-hecke-eigensheaves-positive-characteristic.pdf) | 正特征中可构造的驯服 Hecke 特征层 |
| 014 | [Tame Hecke Eigensheaves with Several Marked Points](https://github.com/openai/math/blob/main/preprints/Tame-Hecke-Eigensheaves-with-Several-Marked-Points-October-5-2026/Tame-Hecke-Eigensheaves-with-Several-Marked-Points.pdf) | 带若干标记点的驯服 Hecke 特征层 |
| 014 | [Frobenius Structures on Tame Hecke Eigensheaves](https://github.com/openai/math/blob/main/preprints/Frobenius-Structures-on-Tame-Hecke-Eigensheaves-October-5-2026/tame-hecke-frobenius.pdf) | 驯服 Hecke 特征层上的 Frobenius 结构 |
| 015 | [Equidistribution of Prime-Degree Torus Packets with Arbitrary Local Type](https://github.com/openai/math/blob/main/preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/paper.pdf) | 任意局部型的素数次数环面包的等分布 |
| 015 | [Equidistribution of primitive quartic torus packets for arbitrary orders](https://github.com/openai/math/blob/main/preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/quartic-torus-packets.pdf) | 任意阶本原四次环面包的等分布 |
| 015 | [Equidistribution of Primitive Sextic Torus Packets](https://github.com/openai/math/blob/main/preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/primitive-sextic-torus-packets.pdf) | 本原六次环面包的等分布 |
| 016 | [The abelian Zilber–Pink conjecture](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/paper.pdf) | 阿贝尔 Zilber–Pink |
| 016 | [The E×CM component of Zilber–Pink for curves in A2](https://github.com/openai/math/blob/main/preprints/The-E-times-CM-Component-of-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf) | $E\times$ CM 分量 |
| 016 | [Quaternionic division points on curves in the Siegel threefold](https://github.com/openai/math/blob/main/preprints/Quaternionic-Division-Points-on-Curves-in-the-Siegel-Threefold-September-24-2026/paper.pdf) | 四元数除子点 |
| 016 | [Elliptic squares and Zilber–Pink for curves in A2](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf) | 椭圆平方 |
| 017 | [The irrationality exponent of pi is 2](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf) | $\pi$ 的无理性指数为 2 |
| 018 | [The Margulis–Platonov conjecture over global function fields](https://github.com/openai/math/blob/main/preprints/The-Margulis-Platonov-conjecture-over-global-function-fields-October-5-2026/margulis-platonov-global-function-fields.pdf) | 全局函数域上的 Margulis–Platonov 猜想 |
| 018 | [The Margulis–Platonov conjecture over number fields](https://github.com/openai/math/blob/main/preprints/The-Margulis-Platonov-conjecture-over-number-fields-September-23-2026/paper.pdf) | 数域上的 Margulis–Platonov 猜想 |
| 019 | [Étale covers with a prescribed exterior sheet](https://github.com/openai/math/blob/main/preprints/Etale-covers-with-a-prescribed-exterior-sheet-September-24-2026/main.pdf) | 指定外部叶 |
| 019 | [The p-adic section conjecture](https://github.com/openai/math/blob/main/preprints/The-p-adic-section-conjecture-October-6-2026/main.pdf) | $p$ 进 section 猜想 |
| 020 | [Squarefree values of quartics and power-free values of polynomials](https://github.com/openai/math/blob/main/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf) | 四次多项式的无平方值与多项式的无幂次值 |
| 021 | [A quadratic bound for Jacobsthal's function](https://github.com/openai/math/blob/main/preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf) | Jacobsthal 函数的二次界 |
| 022 | [The Weak Inhomogeneous Duffin–Schaeffer Conjecture](https://github.com/openai/math/blob/main/preprints/The-weak-inhomogeneous-Duffin-Schaeffer-conjecture-September-25-2026/paper.pdf) | 弱非齐次 Duffin–Schaeffer 猜想 |
| 023 | [An unconditional first moment for cubic Gauss sums](https://github.com/openai/math/blob/main/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/paper.pdf) | 三次 Gauss 和的无条件一阶矩 |
| 024 | [An asymptotic formula for the number of totients](https://github.com/openai/math/blob/main/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf) | totient 个数的渐近公式 |
| 025 | [Short Egyptian fractions](https://github.com/openai/math/blob/main/preprints/Short-Egyptian-fractions-September-25-2026/Short-Egyptian-fractions-September-25-2026.pdf) | 短埃及分数 |
| 026 | [Positive lower density of large prime gaps](https://github.com/openai/math/blob/main/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/main.pdf) | 大素数间隙的正下密度 |
| 027 | [Integral points on character varieties of curves](https://github.com/openai/math/blob/main/preprints/Integral-points-on-character-varieties-of-curves-September-25-2026/paper.pdf) | 曲线 character 簇上的整点 |
| 028 | [Bounded-Step Walks on Gaussian Primes](https://github.com/openai/math/blob/main/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/paper.pdf) | 高斯素数上的有界步长行走 |
| 029 | [Primitive roots for every admissible integer base](https://github.com/openai/math/blob/main/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/primitive-roots-all-integer-bases.pdf) | 每个可容许整数底数的原根 |
| 029 | [Simultaneous primitive roots: a conditional lower bound for prime bases](https://github.com/openai/math/blob/main/preprints/Simultaneous-primitive-roots-a-conditional-lower-bound-for-prime-bases-October-4-2026/simultaneous-primitive-roots-conditional-lower-bound-prime-bases.pdf) | 同时原根：素数底数的条件性下界 |
| 030 | [Modularity of elliptic curves over imaginary quadratic fields](https://github.com/openai/math/blob/main/preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/paper.pdf) | 虚二次域上椭圆曲线的模性 |
| 031 | [Open Homomorphisms of Global Solvably Closed Galois Groups](https://github.com/openai/math/blob/main/preprints/Open-Homomorphisms-of-Global-Solvably-Closed-Galois-Groups-October-5-2026/open-homomorphisms-solvably-closed-galois-groups.pdf) | 全局可解闭伽罗瓦群的开同态 |
| 382 | [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) | 算术张量几何 |
| 382 | [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf) | 张量与 Hodge 滤链的阿代尔比较 |
| 382 | [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) | 单值与周期之间的代数关系 |
| 382 | [Schanuel's conjecture](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) | Schanuel 猜想 |
| 382 | [The Mumford–Tate conjecture for abelian varieties](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf) | 阿贝尔簇的 Mumford–Tate 猜想 |
| 382 | [Algebraic independence of odd zeta values](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) | 奇 ζ 值的代数无关性 |
| 382 | [The conjectures of Leopoldt and Gross–Kuz'min](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) | Leopoldt 与 Gross–Kuz'min 猜想 |
| 382 | [The p-adic Schanuel conjecture](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/paper.pdf) | $p$ 进 Schanuel 猜想 |
| 383 | [The abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | abc 猜想 |
| 383 | [Vojta's conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) | Vojta 猜想与强 Bombieri–Lang |
| 383 | [Effective Zilber–Pink for mixed Shimura varieties](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) | 混合志村簇的有效 Zilber–Pink |
| 384 | [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) | 戴德金 ζ 函数的扩展黎曼猜想 |
| 385 | [Beal’s conjecture and primes of order three](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf) | 比尔猜想与三阶素数 |
| 385 | [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf) | 同时阿代尔比较与算术张量几何 |
| 385 | [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf) | 射影直线上的绝对谱高度不等式 |
| 385 | [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf) | Erdős–Mollin–Walsh 猜想与强幂级数中的间隙 |
| 386 | [On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf) | $\mathbb{Q}$ 上椭圆曲线的 Birch–Swinnerton-Dyer 猜想 |
| 386 | [Finiteness of Tate–Shafarevich groups of abelian varieties over number fields](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf) | 数域上阿贝尔簇 Tate–Shafarevich 群的有限性 |
| 386 | [The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf) | $\mathbb{Q}$ 上椭圆曲线及其对称幂的黎曼假设 |
| 386 | [The Tate conjecture for divisors in positive characteristic](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf) | 正特征下除子的 Tate 猜想 |

### 2. 代数几何与复几何（36 族 / 86 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 032 | [The rational Hodge conjecture for CM abelian varieties](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf) | CM 阿贝尔簇的有理 Hodge 猜想 |
| 032 | [Algebraic Kuga–Satake correspondences and Hodge conjectures on a K3 quadratic locus](https://github.com/openai/math/blob/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf) | 代数 Kuga–Satake 对应与 K3 二次轨迹上的 Hodge 猜想 |
| 032 | [Weil classes and Hodge classes on abelian powers](https://github.com/openai/math/blob/main/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-October-6-2026/paper.pdf) | 阿贝尔幂上的 Weil 类与 Hodge 类 |
| 032 | [Abelian covers, Gale correspondences, and the Hodge conjecture for powers](https://github.com/openai/math/blob/main/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf) | 阿贝尔覆盖、Gale 对应与幂上的 Hodge 猜想 |
| 032 | [A Conditional Reduction for Algebraic Kuga–Satake Correspondences](https://github.com/openai/math/blob/main/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/paper.pdf) | 代数 Kuga–Satake 对应的条件性归约 |
| 033 | [Orbifold and logarithmic Iitaka subadditivity](https://github.com/openai/math/blob/main/preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/paper.pdf) | 轨道流形与对数次可加性 |
| 033 | [Logarithmic Kodaira dimension and whole-fiber variation](https://github.com/openai/math/blob/main/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/paper.pdf) | 整纤维变异 |
| 033 | [The reverse logarithmic Kodaira inequality and additivity](https://github.com/openai/math/blob/main/preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/paper.pdf) | 反向不等式与可加性 |
| 033 | [Projective Hodge lines and ordinary Iitaka subadditivity](https://github.com/openai/math/blob/main/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf) | 投射 Hodge 线 |
| 033 | [B-semiampleness for compact log-smooth Kähler fibrations](https://github.com/openai/math/blob/main/preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/paper.pdf) | Kähler b-半丰沛性 |
| 034 | [Log abundance for compact Kähler spaces under logarithmic Iitaka subadditivity](https://github.com/openai/math/blob/main/preprints/Log-abundance-for-compact-Kahler-spaces-under-logarithmic-Iitaka-subadditivity-October-6-2026/main.pdf) | 紧 Kähler 空间的对数丰度 |
| 034 | [Uniform indices for semi-log-canonical log Calabi–Yau pairs](https://github.com/openai/math/blob/main/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/uniform-slc-index.pdf) | 半对数规范对数 Calabi–Yau 对的统一指数 |
| 034 | [Conditional good minimal models for compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Conditional-good-minimal-models-for-compact-Kahler-fourfolds-October-6-2026/paper.pdf) | 条件性 Kähler 好极小模型 |
| 034 | [Log abundance in characteristic zero](https://github.com/openai/math/blob/main/preprints/Log-abundance-in-characteristic-zero-September-24-2026/paper.pdf) | 特征零的对数丰度 |
| 034 | [Minimal metrics and interior injectivity for nef adjoints](https://github.com/openai/math/blob/main/preprints/Minimal-metrics-and-interior-injectivity-for-nef-adjoints-September-27-2026/paper.pdf) | 极小度量与内部单射性 |
| 034 | [Fourfold nonvanishing by minimal metrics and moving jets](https://github.com/openai/math/blob/main/preprints/Fourfold-nonvanishing-by-minimal-metrics-and-moving-jets-September-27-2026/paper.pdf) | 四维非消没 |
| 034 | [Lifting sections from the reduced support of an adjoint](https://github.com/openai/math/blob/main/preprints/Lifting-sections-from-the-reduced-support-of-an-adjoint-September-27-2026/paper.pdf) | 从既约支集提升截面 |
| 034 | [Schnell fiber spaces and good canonical models](https://github.com/openai/math/blob/main/preprints/Schnell-fiber-spaces-and-good-canonical-models-September-24-2026/paper.pdf) | Schnell 纤维空间 |
| 034 | [Uniform log Iitaka fibrations and bounded moduli denominators](https://github.com/openai/math/blob/main/preprints/Uniform-log-Iitaka-fibrations-and-bounded-moduli-denominators-October-4-2026/uniform-log-iitaka.pdf) | 统一对数 Iitaka 纤维化 |
| 034 | [Uniform Pluricanonical Iitaka Fibrations](https://github.com/openai/math/blob/main/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026/paper.pdf) | 统一多重规范 Iitaka 纤维化 |
| 034 | [Relative denominators and effective systems for log Calabi-Yau fibrations](https://github.com/openai/math/blob/main/preprints/Relative-denominators-and-effective-systems-for-log-Calabi-Yau-fibrations-September-27-2026/paper.pdf) | 对数 Calabi–Yau 纤维化 |
| 034 | [Arithmetic Stein-degree bounds for log Calabi–Yau pairs](https://github.com/openai/math/blob/main/preprints/Arithmetic-Stein-degree-bounds-for-log-Calabi-Yau-pairs-September-25-2026/paper.pdf) | 算术 Stein 次数界 |
| 034 | [Uniform effective log Iitaka fibrations for fourfolds](https://github.com/openai/math/blob/main/preprints/Uniform-effective-log-Iitaka-fibrations-for-fourfolds-September-26-2026/paper.pdf) | 四维簇的对数 Iitaka 纤维化 |
| 034 | [Abundance after nonvanishing for compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Abundance-after-nonvanishing-for-compact-Kahler-fourfolds-September-27-2026/paper.pdf) | 非消没之后的紧 Kähler 四维簇 |
| 035 | [Log abundance in numerical dimension one for threefolds in positive characteristic](https://github.com/openai/math/blob/main/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/paper.pdf) | 正特征三维簇在数值维数一时的对数丰度 |
| 035 | [Abundance in numerical dimension one for terminal threefolds in positive characteristic](https://github.com/openai/math/blob/main/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/paper.pdf) | 正特征终端三维簇在数值维数一时的丰度 |
| 036 | [Numerical semiampleness of nef adjoint classes on compact Kähler manifolds](https://github.com/openai/math/blob/main/preprints/Numerical-semiampleness-of-nef-adjoint-classes-on-compact-Kahler-manifolds-October-6-2026/numerical-generalized-abundance.pdf) | 紧 Kähler 数值半丰沛性 |
| 036 | [Numerical Semiampleness of Nef Adjoint Divisors](https://github.com/openai/math/blob/main/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/paper.pdf) | 投射数值半丰沛性 |
| 036 | [Minimal models and Mori fibre spaces for generalized log canonical Q-pairs](https://github.com/openai/math/blob/main/preprints/Minimal-models-and-Mori-fibre-spaces-for-generalized-log-canonical-Q-pairs-September-24-2026/paper.pdf) | 广义对数规范 $\mathbb{Q}$-对 |
| 036 | [Minimal models in numerical dimension one](https://github.com/openai/math/blob/main/preprints/Minimal-models-in-numerical-dimension-one-September-24-2026/paper.pdf) | 数值维数一 |
| 037 | [The ordinary-double-point gap in every dimension](https://github.com/openai/math/blob/main/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/paper.pdf) | 每个维数的间隙 |
| 037 | [The normalized-volume gap in dimension four](https://github.com/openai/math/blob/main/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/paper.pdf) | 四维正规化体积间隙 |
| 038 | [Fujita's freeness conjecture](https://github.com/openai/math/blob/main/preprints/Fujitas-freeness-conjecture-September-23-2026/Fujitas-freeness-conjecture-September-23-2026.pdf) | Fujita 自由性猜想 |
| 039 | [Nagata's conjecture for plane curves](https://github.com/openai/math/blob/main/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf) | 平面曲线 Nagata 猜想 |
| 039 | [Maximal Seshadri constants on arbitrary polarized surfaces](https://github.com/openai/math/blob/main/preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/main.pdf) | 极大 Seshadri 常数 |
| 039 | [Maximal Multipoint Seshadri Constants in Higher Dimensions](https://github.com/openai/math/blob/main/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf) | 高维极大多点 Seshadri 常数 |
| 039 | [Maximal multipoint Seshadri constants in positive characteristic](https://github.com/openai/math/blob/main/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/seshadri-positive-characteristic.pdf) | 正特征极大多点 Seshadri 常数 |
| 040 | [Bloch's conjecture for surfaces with p\_g=0](https://github.com/openai/math/blob/main/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/paper.pdf) | $p_g=0$ 曲面的 Bloch 猜想 |
| 041 | [Projective-space bases of Lagrangian fibrations](https://github.com/openai/math/blob/main/preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf) | 射影空间基 |
| 041 | [The strong hyperkähler SYZ conjecture](https://github.com/openai/math/blob/main/preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/main.pdf) | 强超 Kähler SYZ |
| 042 | [Every complex K3 surface is Oka](https://github.com/openai/math/blob/main/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf) | 每个复 K3 曲面都是 Oka 的 |
| 043 | [P=W in composite rank for fixed determinant](https://github.com/openai/math/blob/main/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026.pdf) | 固定行列式合数秩的 P=W |
| 044 | [The equivariant cohomological Hikita conjecture for arbitrary quivers](https://github.com/openai/math/blob/main/preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf) | 任意箭图的等变上同调 Hikita 猜想 |
| 046 | [A projective fourfold with large fundamental group and non-Stein universal cover](https://github.com/openai/math/blob/main/preprints/A-projective-fourfold-with-large-fundamental-group-and-non-Stein-universal-cover-October-5-2026/large-fundamental-group-non-stein.pdf) | 基本群大、万有覆盖非 Stein 的投射四维簇 |
| 046 | [A surface counterexample to Shafarevich holomorphic convexity](https://github.com/openai/math/blob/main/preprints/A-surface-counterexample-to-Shafarevich-holomorphic-convexity-September-23-2026/paper.pdf) | Shafarevich 全纯凸性的曲面反例 |
| 047 | [An explicit failure of complex affine-space cancellation](https://github.com/openai/math/blob/main/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/paper.pdf) | 复仿射空间消去的一个显式失败 |
| 048 | [A singular normal affine surface with free tangent sheaf](https://github.com/openai/math/blob/main/preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf) | 切层自由的奇异正规仿射曲面 |
| 049 | [A stable coordinate that is not a coordinate in four variables](https://github.com/openai/math/blob/main/preprints/A-stable-coordinate-that-is-not-a-coordinate-in-four-variables-October-5-2026/stable-coordinate-four-variables.pdf) | 四元中非坐标的稳定坐标 |
| 049 | [An explicit noncoordinate polynomial with affine three-space zero fibre](https://github.com/openai/math/blob/main/preprints/An-explicit-noncoordinate-polynomial-with-affine-three-space-zero-fibre-September-24-2026/paper.pdf) | 零纤维为仿射三维空间的显式非坐标多项式 |
| 050 | [Ample rank-two bundles on the quadric surface without Griffiths-positive metrics](https://github.com/openai/math/blob/main/preprints/ample-rank-two-bundles-on-the-quadric-surface-without-griffiths-positive-metrics-September-24-2026/paper.pdf) | 二次曲面上无 Griffiths 正度量的丰沛二阶丛 |
| 051 | [Canonical ampleness of compact hyperbolic Kähler manifolds](https://github.com/openai/math/blob/main/preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/canonical-ampleness.pdf) | 紧双曲 Kähler 流形的规范丰沛性 |
| 052 | [Universal-cover splitting for compact Kähler manifolds](https://github.com/openai/math/blob/main/preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/paper.pdf) | Kähler 万有覆盖分裂 |
| 052 | [Integrability of split tangent bundles on rationally connected manifolds](https://github.com/openai/math/blob/main/preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/main.pdf) | 有理连通流形上的可积性 |
| 053 | [A high-arity counterexample to Pixton completeness in Chow](https://github.com/openai/math/blob/main/preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/paper.pdf) | Chow 中 Pixton 完备性的高元数反例 |
| 054 | [Irrational cubic fourfolds with geometric K3 categories](https://github.com/openai/math/blob/main/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf) | 具几何 K3 范畴的非有理三次四维簇 |
| 055 | [A Gepner stability condition on every smooth quintic threefold](https://github.com/openai/math/blob/main/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/paper.pdf) | 五次三维簇上的 Gepner 稳定性 |
| 055 | [Prescribed large-volume charges on threefolds with trivial canonical bundle](https://github.com/openai/math/blob/main/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/paper.pdf) | 指定的大体积中心荷 |
| 056 | [Termination of generalized log canonical flips on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Termination-of-generalized-log-canonical-flips-on-compact-Kahler-fourfolds-October-7-2026/termination-generalized-lc-kahler-fourfolds.pdf) | 紧 Kähler 四维簇上广义对数规范翻转的终止 |
| 056 | [Termination of generalized-canonical flips on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Termination-of-generalized-canonical-flips-on-compact-Kahler-fourfolds-October-6-2026/termination-generalized-terminal-flips-compact-kahler-fourfolds.pdf) | 紧 Kähler 四维簇上广义规范翻转的终止 |
| 056 | [Termination for projective log canonical fourfolds with rational boundary](https://github.com/openai/math/blob/main/preprints/Termination-for-projective-log-canonical-fourfolds-with-rational-boundary-September-24-2026/paper.pdf) | 对数规范四维终止 |
| 056 | [Finite ordinary minimal model programs on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Finite-ordinary-minimal-model-programs-on-compact-Kahler-fourfolds-October-6-2026/paper.pdf) | 紧 Kähler 四维流形上普通极小模型纲领的终止 |
| 056 | [Finite ordinary minimal model programs on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Finite-ordinary-minimal-model-programs-on-compact-Kahler-fourfolds-September-24-2026/paper.pdf) | 紧 Kähler 四维流形上的有限普通极小模型纲领 |
| 057 | [The abelianity conjecture for special compact Kähler manifolds](https://github.com/openai/math/blob/main/preprints/The-abelianity-conjecture-for-special-compact-Kahler-manifolds-September-23-2026/paper.pdf) | 特殊紧 Kähler 的阿贝尔性 |
| 057 | [Two-step monodromy of special quasi-projective varieties](https://github.com/openai/math/blob/main/preprints/Two-step-monodromy-of-special-quasi-projective-varieties-September-24-2026/paper.pdf) | 二步单值 |
| 057 | [A conditional abelianity theorem for special fourfold pairs with a half-weight divisor](https://github.com/openai/math/blob/main/preprints/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/main.pdf) | 带半权除子的特殊四维对的条件性阿贝尔性定理 |
| 058 | [Semialgebraic universal covers of normal projective varieties](https://github.com/openai/math/blob/main/preprints/Semialgebraic-universal-covers-of-normal-projective-varieties-September-24-2026/paper.pdf) | 半代数万有覆盖 |
| 058 | [Symmetry of semialgebraic bounded domains with compact quotient](https://github.com/openai/math/blob/main/preprints/Symmetry-of-semialgebraic-bounded-domains-with-compact-quotient-September-24-2026/paper.pdf) | 有界域对称性 |
| 059 | [Ambiently homeomorphic isolated hypersurfaces of multiplicities two and three](https://github.com/openai/math/blob/main/preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/paper.pdf) | 重数二与三 |
| 059 | [Ambiently homeomorphic isolated hypersurface germs in ℂ⁴ with multiplicities four and five](https://github.com/openai/math/blob/main/preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/paper.pdf) | 重数四与五 |
| 060 | [Global Spherical Shells on Minimal Surfaces of Class VII](https://github.com/openai/math/blob/main/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/paper.pdf) | VII 类极小曲面上的全局球壳 |
| 062 | [Contact Fano manifolds and the LeBrun–Salamon conjecture](https://github.com/openai/math/blob/main/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/paper.pdf) | 接触 Fano 流形与 LeBrun–Salamon 猜想 |
| 063 | [The generalized Mukai conjecture](https://github.com/openai/math/blob/main/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/article.pdf) | 广义 Mukai 猜想 |
| 064 | [Topological triviality of mu-constant families of surface singularities](https://github.com/openai/math/blob/main/preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/main.pdf) | 曲面奇点 $\mu$ 常数族的拓扑平凡性 |
| 065 | [Virasoro Constraints under Projectivization](https://github.com/openai/math/blob/main/preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/virasoro-constraints-under-projectivization.pdf) | 射影化下的 Virasoro 约束 |
| 065 | [Virasoro Constraints for Projective Complete Intersections](https://github.com/openai/math/blob/main/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/article.pdf) | 投射完全交的 Virasoro 约束 |
| 066 | [Bounded klt complements for Fano contractions](https://github.com/openai/math/blob/main/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf) | 有界 klt 补 |
| 066 | [Uniform Cartier sections for Fano type contractions](https://github.com/openai/math/blob/main/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf) | 统一 Cartier 截面 |
| 067 | [The Campana–Peternell conjecture in dimension six](https://github.com/openai/math/blob/main/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf) | 六维的 Campana–Peternell 猜想 |
| 068 | [Anticanonical nonvanishing from smooth semipositivity](https://github.com/openai/math/blob/main/preprints/Anticanonical-nonvanishing-from-smooth-semipositivity-September-26-2026/main.pdf) | 光滑半正性 |
| 068 | [Invariant anticanonical indices and conversion of twisted differentials](https://github.com/openai/math/blob/main/preprints/Invariant-anticanonical-indices-and-conversion-of-twisted-differentials-September-26-2026/main.pdf) | 不变指数与扭微分 |
| 068 | [Bounded anticanonical metrics on klt pairs and torus quotients](https://github.com/openai/math/blob/main/preprints/Bounded-anticanonical-metrics-on-klt-pairs-and-torus-quotients-September-26-2026/main.pdf) | klt 对上的有界度量 |
| 068 | [Cohomological transfer and equivariant anticanonical sections](https://github.com/openai/math/blob/main/preprints/Cohomological-transfer-and-equivariant-anticanonical-sections-September-26-2026/main.pdf) | 上同调传递 |
| 068 | [Metric descent and rank-preserving contractions](https://github.com/openai/math/blob/main/preprints/Metric-descent-and-rank-preserving-contractions-September-26-2026/main.pdf) | 保秩收缩 |
| 068 | [Integrable metrics and effectivity with controlled boundary](https://github.com/openai/math/blob/main/preprints/Integrable-metrics-and-effectivity-with-controlled-boundary-September-26-2026/main.pdf) | 带受控边界的有效性 |
| 068 | [Exact orders and invariant anticanonical linear systems](https://github.com/openai/math/blob/main/preprints/Exact-orders-and-invariant-anticanonical-linear-systems-September-26-2026/main.pdf) | 精确阶与不变线性系 |
| 069 | [Global quantum geometric Langlands at irrational level](https://github.com/openai/math/blob/main/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf) | 无理层次的全局量子几何 Langlands |

### 3. 分析与算子代数（46 族 / 77 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 071 | [Removable Boundaries and Rigidity of Circle Domains](https://github.com/openai/math/blob/main/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf) | 可去边界与刚性 |
| 071 | [Koebe's Circle-Domain Conjecture](https://github.com/openai/math/blob/main/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf) | Koebe 圆域猜想 |
| 072 | [Brennan's conjecture and sharp inverse-square integral means](https://github.com/openai/math/blob/main/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf) | Brennan 猜想 |
| 072 | [A strict inverse-first-power bound for univalent functions](https://github.com/openai/math/blob/main/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf) | 严格的逆一次幂界 |
| 073 | [The Falconer distance conjecture in all dimensions](https://github.com/openai/math/blob/main/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf) | 所有维数的 Falconer 距离猜想 |
| 074 | [The Kakeya maximal conjecture in three dimensions](https://github.com/openai/math/blob/main/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf) | 三维 Kakeya 极大猜想 |
| 074 | [Every four-dimensional Kakeya set has full Hausdorff dimension](https://github.com/openai/math/blob/main/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf) | 四维 Kakeya Hausdorff 维数 |
| 075 | [Almost-everywhere Fourier convergence in L log L](https://github.com/openai/math/blob/main/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf) | $L\log L$ 中的几乎处处傅里叶收敛 |
| 076 | [Ultraflat real Littlewood polynomials](https://github.com/openai/math/blob/main/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf) | 超平坦实 Littlewood 多项式 |
| 076 | [Nearly minimal maxima and positive minima of Littlewood polynomials](https://github.com/openai/math/blob/main/preprints/Nearly-minimal-maxima-and-positive-minima-of-Littlewood-polynomials-October-5-2026/littlewood-lower-envelope.pdf) | Littlewood 多项式的近极小极大值与正极小值 |
| 076 | [Asymptotically minimal maxima of real Littlewood polynomials](https://github.com/openai/math/blob/main/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf) | 实 Littlewood 多项式的渐近极小极大值 |
| 077 | [Elliptic capacity propagation and Fourier restriction to the sphere](https://github.com/openai/math/blob/main/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf) | 球面限制 |
| 077 | [Diagonal Fourier extension for positively curved surfaces in three dimensions](https://github.com/openai/math/blob/main/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf) | 对角傅里叶延拓 |
| 078 | [Bochner–Riesz multipliers in three dimensions](https://github.com/openai/math/blob/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf) | 三维 Bochner–Riesz 乘子 |
| 079 | [Local smoothing for the Euclidean wave equation](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf) | 欧氏波方程的局部光滑 |
| 079 | [Critical local smoothing for the three-dimensional wave equation](https://github.com/openai/math/blob/main/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf) | 三维波方程的临界局部光滑 |
| 080 | [Endpoint convergence for the planar Schrodinger equation](https://github.com/openai/math/blob/main/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf) | 平面端点收敛 |
| 080 | [Endpoint pointwise convergence for the Schrodinger equation in higher dimensions](https://github.com/openai/math/blob/main/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf) | 高维端点收敛 |
| 081 | [Riesz transforms and uniform rectifiability in higher codimension](https://github.com/openai/math/blob/main/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf) | 高余维的 Riesz 变换与一致可求长性 |
| 082 | [Annular variation of the triangular Hilbert transform at the symmetric point](https://github.com/openai/math/blob/main/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf) | 对称点处三角 Hilbert 变换的环形变差 |
| 082 | [An L³ bound for the dyadic triangular Hilbert form](https://github.com/openai/math/blob/main/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf) | 二进三角 Hilbert 形式的 $L^3$ 界 |
| 082 | [The maximal triangular Hilbert transform at the symmetric point](https://github.com/openai/math/blob/main/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf) | 对称点处的极大三角 Hilbert 变换 |
| 083 | [A uniform Hilbert transform estimate for Lipschitz directions](https://github.com/openai/math/blob/main/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf) | Lipschitz 方向的一致 Hilbert 变换估计 |
| 084 | [The geometric case of the Erdős similarity conjecture](https://github.com/openai/math/blob/main/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf) | Erdős 相似猜想的几何情形 |
| 084 | [The dyadic case of the Erdős similarity conjecture](https://github.com/openai/math/blob/main/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf) | Erdős 相似猜想的二进情形 |
| 085 | [An Endpoint Gradient Bound for the Centered Disk Maximal Operator](https://github.com/openai/math/blob/main/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf) | 中心圆盘极大算子的端点梯度界 |
| 086 | [An L3 bound for the trilinear Hilbert transform](https://github.com/openai/math/blob/main/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf) | 三线性 Hilbert 变换的 $L^3$ 界 |
| 285 | [A torsion-free counterexample to reduced Baum–Connes injectivity](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Counterexample-to-Reduced-Baum-Connes-Injectivity-September-23-2026/paper.pdf) | Baum–Connes 单射性 |
| 285 | [A torsion-free counterexample to the Kadison–Kaplansky projection conjecture](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Counterexample-to-the-Kadison-Kaplansky-Projection-Conjecture-September-23-2026/paper.pdf) | Kadison–Kaplansky 反例 |
| 285 | [An irrational-trace counterexample to reduced Baum–Connes](https://github.com/openai/math/blob/main/preprints/An-Irrational-Trace-Counterexample-to-Reduced-Baum-Connes-September-23-2026/paper.pdf) | 无理迹 Baum–Connes 反例 |
| 286 | [Arithmeticity of twisted finite correspondences for lattices over local fields](https://github.com/openai/math/blob/main/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/paper.pdf) | 扭有限对应 |
| 286 | [The arithmetic category and stable recovery of lattice factors](https://github.com/openai/math/blob/main/preprints/The-arithmetic-category-and-stable-recovery-of-lattice-factors-September-23-2026/paper.pdf) | 算术范畴与稳定恢复 |
| 287 | [An isomorphism of the free group factors](https://github.com/openai/math/blob/main/preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/An-isomorphism-of-the-free-group-factors-September-23-2026.pdf) | 自由群因子的一个同构 |
| 288 | [Kadison's similarity theorem through uniform derivation estimates](https://github.com/openai/math/blob/main/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf) | 经一致导子估计的 Kadison 相似定理 |
| 289 | [Universal strong Kadison–Kastler stability](https://github.com/openai/math/blob/main/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf) | 普适强 Kadison–Kastler 稳定性 |
| 289 | [Near Inclusions of von Neumann Algebras Without Small Spatial Embeddings](https://github.com/openai/math/blob/main/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf) | 无小空间嵌入的 von Neumann 代数近包含 |
| 289 | [Close Separable C\*-Algebras Without Spatial Conjugacy](https://github.com/openai/math/blob/main/preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/paper.pdf) | 无空间共轭的接近可分 $C^*$-代数 |
| 290 | [Expected amenable subalgebras preserving core commutants](https://github.com/openai/math/blob/main/preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026.pdf) | 核心-中心化子保持 |
| 290 | [Bounded recovery for modular spectral averages](https://github.com/openai/math/blob/main/preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/Bounded-recovery-for-modular-spectral-averages-September-23-2026.pdf) | 模谱平均 |
| 291 | [Equivariant Jiang–Su Stability for Amenable Actions in the Unital Stably Finite Case](https://github.com/openai/math/blob/main/preprints/Equivariant-Jiang-Su-Stability-for-Amenable-Actions-in-the-Unital-Stably-Finite-Case-October-5-2026/paper.pdf) | 幺稳定有限情形下可均作用的等变 Jiang–Su 稳定性 |
| 291 | [Cuntz comparison and Jiang–Su absorption](https://github.com/openai/math/blob/main/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf) | Cuntz 比较与吸收 |
| 291 | [Nuclear dimension and Jiang–Su stability without elementary subquotients](https://github.com/openai/math/blob/main/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf) | 核维数与 Jiang–Su 稳定性 |
| 291 | [Tracial projection methods and uniform property Gamma](https://github.com/openai/math/blob/main/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf) | 一致性质 $\Gamma$ |
| 292 | [An explicit obstruction to nuclear norm-ultrapower embeddings](https://github.com/openai/math/blob/main/preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/paper.pdf) | 核范数超幂嵌入的一个显式障碍 |
| 293 | [Invariant-projection counterexamples for every irrational rotation](https://github.com/openai/math/blob/main/preprints/Invariant-projection-counterexamples-for-every-irrational-rotation-September-27-2026/paper.pdf) | 每个无理旋转的不变投影反例 |
| 293 | [Backward intertwiners and a transitive commutant](https://github.com/openai/math/blob/main/preprints/Backward-intertwiners-and-a-transitive-commutant-September-27-2026/paper.pdf) | 后向 intertwiner 与传递中心化子 |
| 294 | [A counterexample to Kaplansky's quasitrace conjecture and failure of tensor-product stable finiteness](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf) | Kaplansky 拟迹猜想的反例与张量积稳定有限性的失败 |
| 295 | [Vanishing of higher bounded Hochschild cohomology](https://github.com/openai/math/blob/main/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf) | 高阶有界 Hochschild 上同调的非消没 |
| 296 | [Relative generation and the generator problem for finite factors](https://github.com/openai/math/blob/main/preprints/Relative-generation-and-the-generator-problem-for-finite-factors-September-23-2026/paper.pdf) | 相对生成与有限因子的生成元问题 |
| 297 | [A counterexample to Naimark's problem in ZFC](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf) | Naimark 问题在 ZFC 中的反例 |
| 298 | [A finite-entropy separation of microstates and nonmicrostates free entropy](https://github.com/openai/math/blob/main/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf) | 微态与非微态自由熵的有限熵分离 |
| 299 | [The Kirchberg–Rørdam character criterion](https://github.com/openai/math/blob/main/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf) | Kirchberg–Rørdam 特征判据 |
| 300 | [Approximation Paving over Arbitrary Maximal Abelian Subalgebras](https://github.com/openai/math/blob/main/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf) | 逼近铺砌 |
| 300 | [Quadratic Strong-Operator Paving over Arbitrary Maximal Abelian Subalgebras](https://github.com/openai/math/blob/main/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf) | 二次强算子铺砌 |
| 301 | [The trace cone classifies Razak–Jacelon stabilizations](https://github.com/openai/math/blob/main/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf) | 迹锥分类 Razak–Jacelon 稳定化 |
| 302 | [Filtered products and boundary-preserving compression in complex cobordism](https://github.com/openai/math/blob/main/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf) | 保边界配边压缩 |
| 302 | [Radius of comparison equals half the mean dimension](https://github.com/openai/math/blob/main/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf) | 半径等于平均维数的一半 |
| 303 | [Weak pure infiniteness and O-infinity absorption](https://github.com/openai/math/blob/main/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf) | 弱纯无限性与 $\mathcal{O}_\infty$ 吸收 |
| 322 | [A positive solution to Tingley's problem](https://github.com/openai/math/blob/main/preprints/A-positive-solution-to-Tingleys-problem-September-23-2026/paper.pdf) | Tingley 问题的肯定解 |
| 323 | [Relative independence of the separable quotient problem](https://github.com/openai/math/blob/main/preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/paper.pdf) | 可分商问题的相对独立性 |
| 324 | [Lipschitz Equivalent Separable Banach Spaces Need Not Be Linearly Isomorphic](https://github.com/openai/math/blob/main/preprints/Lipschitz-Equivalent-Separable-Banach-Spaces-Need-Not-Be-Linearly-Isomorphic-September-24-2026/paper.pdf) | 无双线性同构的 Lipschitz 等价 |
| 324 | [Bi-Lipschitz Absorption of c0 Without a Linear Copy of c0](https://github.com/openai/math/blob/main/preprints/Bi-Lipschitz-Absorption-of-c0-Without-a-Linear-Copy-of-c0-September-26-2026/paper.pdf) | 双 Lipschitz $c_0$ 吸收性 |
| 325 | [A direct proof of the complete Crouzeix inequality](https://github.com/openai/math/blob/main/preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/paper.pdf) | 直接证明 |
| 325 | [The complete Crouzeix theorem: optimal similarity and a common positive boundary representation](https://github.com/openai/math/blob/main/preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf) | 结构证明 |
| 326 | [The cotype–cotype conjecture under the approximation property](https://github.com/openai/math/blob/main/preprints/The-cotype-cotype-conjecture-under-the-approximation-property-September-23-2026/paper.pdf) | 逼近性质下的余型–余型猜想 |
| 327 | [Nontrivial Markov Type Forces Superreflexivity](https://github.com/openai/math/blob/main/preprints/Nontrivial-Markov-Type-Forces-Superreflexivity-September-23-2026/paper.pdf) | 非平凡 Markov 型强制超自反性 |
| 328 | [Fixed Points of Nonexpansive Maps in Reflexive Banach Spaces](https://github.com/openai/math/blob/main/preprints/Fixed-Points-of-Nonexpansive-Maps-in-Reflexive-Banach-Spaces-September-24-2026/paper.pdf) | 自反 Banach 空间中非扩张映射的不动点 |
| 329 | [Counterexamples to the duality conjecture for metric entropy](https://github.com/openai/math/blob/main/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf) | 度量熵对偶猜想的反例 |
| 330 | [A uniformly discrete counterexample to bounded approximation in Lipschitz-free spaces](https://github.com/openai/math/blob/main/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf) | Lipschitz 自由空间中有界逼近的一致离散反例 |
| 331 | [Asymptotic midpoint uniform convexity and unbounded diamond distortion in a reflexive tree space](https://github.com/openai/math/blob/main/preprints/Asymptotic-midpoint-uniform-convexity-and-unbounded-diamond-distortion-in-a-reflexive-tree-space-September-27-2026/manuscript.pdf) | 渐近中点一致凸性与无界菱形失真 |
| 331 | [Midpoint lenses in segment spaces](https://github.com/openai/math/blob/main/preprints/Midpoint-lenses-in-segment-spaces-September-27-2026/manuscript.pdf) | 中点透镜 |
| 331 | [Distortion of countably branching diamonds from midpoint and tree energies](https://github.com/openai/math/blob/main/preprints/Diamond-distortion-from-midpoint-and-tree-energies-September-27-2026/manuscript.pdf) | 中点与树能量 |
| 331 | [Exact asymptotic moduli in a Daugavet subspace of L1](https://github.com/openai/math/blob/main/preprints/Exact-asymptotic-moduli-in-a-Daugavet-subspace-of-L1-September-27-2026/manuscript.pdf) | Daugavet 子空间模 |
| 331 | [Midpoint convexity from bounded tree potentials and path costs](https://github.com/openai/math/blob/main/preprints/Midpoint-convexity-from-bounded-tree-potentials-and-path-costs-September-27-2026/manuscript.pdf) | 有界树位势 |
| 331 | [Independent products in real L1: asymptotic midpoint convexity without AUC renormings](https://github.com/openai/math/blob/main/preprints/Independent-products-in-real-L1-asymptotic-midpoint-convexity-without-AUC-renormings-September-27-2026/manuscript.pdf) | 实 $L_1$ 中的独立乘积 |
| 331 | [Midpoint convexity from two recursive potentials](https://github.com/openai/math/blob/main/preprints/Midpoint-convexity-from-two-recursive-potentials-September-27-2026/manuscript.pdf) | 两个递归位势 |
| 332 | [Metric Markov Cotype Two of ℓ1](https://github.com/openai/math/blob/main/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf) | $\ell_1$ 的度量 Markov 余型二 |

### 4. 偏微分方程与动力系统（28 族 / 48 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 143 | [Uniform bounds for planar polynomial limit cycles](https://github.com/openai/math/blob/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf) | 一致极限环界 |
| 143 | [Two limit cycles for quintic Liénard systems](https://github.com/openai/math/blob/main/preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/two-limit-cycles-for-quintic-lienard-systems-September-24-2026.pdf) | 五次 Liénard 极限环 |
| 144 | [A smooth three-torus diffeomorphism with simple Lebesgue spectrum](https://github.com/openai/math/blob/main/preprints/A-smooth-three-torus-diffeomorphism-with-simple-Lebesgue-spectrum-September-23-2026/paper.pdf) | 具简单 Lebesgue 谱的光滑三维环面微分同胚 |
| 145 | [Rokhlin's multiple-mixing problem for one transformation](https://github.com/openai/math/blob/main/preprints/Rokhlins-multiple-mixing-problem-for-one-transformation-September-23-2026/paper.pdf) | 单变换的 Rokhlin 多重混合问题 |
| 146 | [Positive Metric Entropy for the Standard Map at Large Parameters](https://github.com/openai/math/blob/main/preprints/Positive-Metric-Entropy-for-the-Standard-Map-at-Large-Parameters-September-23-2026/paper.pdf) | 标准映射在大参数下的正度量熵 |
| 147 | [Continuous Phase Foliations Create Analytic Caustic Collars](https://github.com/openai/math/blob/main/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/paper.pdf) | 解析焦散环带 |
| 147 | [Rigidity of Smooth Billiards with a Continuous Caustic Collar](https://github.com/openai/math/blob/main/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/paper.pdf) | 台球刚性 |
| 148 | [The entropy-rate dimension formula for self-similar measures on the line](https://github.com/openai/math/blob/main/preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/main.pdf) | 直线上自相似测度的熵率维数公式 |
| 149 | [Uniform Permanence in Weakly Reversible Mass-Action Systems](https://github.com/openai/math/blob/main/preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/permanence.pdf) | 弱可逆质量作用系统中的一致持久性 |
| 149 | [Boundedness and persistence of weakly reversible mass-action systems](https://github.com/openai/math/blob/main/preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/paper.pdf) | 弱可逆质量作用系统的有界性与持久性 |
| 150 | [Weak mixing of triangular billiards with an irrational angle](https://github.com/openai/math/blob/main/preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/weak-mixing-triangular-billiards.pdf) | 具无理角三角台球的弱混合 |
| 150 | [Ergodicity of triangular billiards with an irrational angle](https://github.com/openai/math/blob/main/preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026.pdf) | 具无理角三角台球的遍历性 |
| 151 | [A C^1 Counterexample to the Entropy Conjecture](https://github.com/openai/math/blob/main/preprints/A-C1-Counterexample-to-the-Entropy-Conjecture-September-25-2026/article.pdf) | 熵猜想的一个 $C^1$ 反例 |
| 152 | [A zero-entropy system without a smooth positive-volume model](https://github.com/openai/math/blob/main/preprints/A-finite-entropy-system-without-a-smooth-positive-volume-model-September-25-2026/paper.pdf) | 无光滑正体积模型的零熵系统 |
| 153 | [Arithmetic classification and non-Pisot singularity for Bernoulli convolutions](https://github.com/openai/math/blob/main/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/paper.pdf) | Bernoulli 卷积的算术分类与非 Pisot 奇异性 |
| 154 | [Pointwise Multiple Ergodic Averages for Mixing Transformations](https://github.com/openai/math/blob/main/preprints/Pointwise-Multiple-Ergodic-Averages-for-Mixing-Transformations-October-4-2026/multiple-ergodic-averages.pdf) | 混合变换的点态多重遍历平均 |
| 154 | [Pointwise convergence of fourfold ergodic averages for mixing transformations](https://github.com/openai/math/blob/main/preprints/Pointwise-convergence-of-fourfold-ergodic-averages-for-mixing-transformations-October-4-2026/fourfold-ergodic-averages.pdf) | 混合变换四重遍历平均的点态收敛 |
| 154 | [Triple ergodic averages with distinct integer slopes](https://github.com/openai/math/blob/main/preprints/Triple-ergodic-averages-with-distinct-integer-slopes-October-4-2026/triple-ergodic-distinct-slopes.pdf) | 不同整数斜率的三重遍历平均 |
| 154 | [Pointwise convergence of triple ergodic averages for mixing transformations](https://github.com/openai/math/blob/main/preprints/Pointwise-convergence-of-triple-ergodic-averages-for-mixing-transformations-October-4-2026/pointwise-triple-ergodic-averages-mixing-transformations.pdf) | 混合变换三重遍历平均的点态收敛 |
| 362 | [Global classical solutions of the three-dimensional relativistic Vlasov–Maxwell system](https://github.com/openai/math/blob/main/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf) | 三维相对论 Vlasov–Maxwell 系统的全局经典解 |
| 363 | [Nonuniqueness with local conservation for the hard-sphere Boltzmann equation](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf) | 硬球 Boltzmann 方程具局部守恒的非唯一性 |
| 363 | [Nonuniqueness for the periodic hard-sphere Boltzmann equation](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf) | 周期硬球 Boltzmann 方程的非唯一性 |
| 364 | [The Boltzmann–Grad limit for stable radial potentials on regular kinetic intervals](https://github.com/openai/math/blob/main/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf) | 稳定径向位势的 Boltzmann–Grad 极限 |
| 364 | [Hard-sphere fluctuations on the regular Boltzmann lifespan](https://github.com/openai/math/blob/main/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf) | 硬球涨落 |
| 365 | [Determination of a metric and a unitary connection from one boundary patch](https://github.com/openai/math/blob/main/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf) | 由单一边界片确定度量与酉联络 |
| 365 | [Smooth anisotropic uniqueness in the Calderón problem from one boundary patch](https://github.com/openai/math/blob/main/preprints/Smooth-Anisotropic-Uniqueness-in-the-Calderon-Problem-from-One-Boundary-Patch-September-24-2026/paper.pdf) | 光滑各向异性唯一性 |
| 365 | [Nonuniqueness for bounded measurable scalar conductivities in three dimensions](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf) | 可测标量非唯一性 |
| 366 | [Interior regularity of planar Mumford–Shah minimizers](https://github.com/openai/math/blob/main/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf) | 平面 Mumford–Shah 极小元的内部正则性 |
| 367 | [The critical dimension for one-phase Bernoulli minimizers](https://github.com/openai/math/blob/main/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf) | 单相 Bernoulli 极小元的临界维数 |
| 368 | [Strong diffeomorphic approximation in three dimensions for 1≤p≤2](https://github.com/openai/math/blob/main/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf) | 微分同胚逼近，$1\le p\le 2$ |
| 368 | [Strong diffeomorphic approximation in three dimensions for p&gt;2](https://github.com/openai/math/blob/main/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf) | 微分同胚逼近，$p>2$ |
| 369 | [Strict hot spots and absence of interior critical points on smooth simply connected planar domains](https://github.com/openai/math/blob/main/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf) | 光滑单连通平面域上的严格 hot spots 与内部临界点的缺失 |
| 370 | [The Subcritical Hénon–Lane–Emden Conjecture](https://github.com/openai/math/blob/main/preprints/The-Subcritical-Henon-Lane-Emden-Conjecture-September-24-2026/paper.pdf) | 次临界 Hénon–Lane–Emden 猜想 |
| 371 | [Stable self-similar blowup for a supercritical defocusing Schrödinger equation on the torus](https://github.com/openai/math/blob/main/preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/paper.pdf) | 环面上超临界散焦 Schrödinger 方程的稳定自相似爆破 |
| 372 | [Global Uniqueness for the Smooth Isotropic Elasticity Inverse Problem](https://github.com/openai/math/blob/main/preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/article.pdf) | 光滑各向同性弹性反问题的全局唯一性 |
| 373 | [A counterexample to the Monge ansatz for the three-marginal Coulomb cost](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/paper.pdf) | 三边缘 Coulomb 代价下 Monge 拟设的反例 |
| 374 | [Sharp One-Third Stability of Brenier Maps](https://github.com/openai/math/blob/main/preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf) | Brenier 映射的尖锐三分之一稳定性 |
| 375 | [A positive resolution of De Giorgi's conjecture in dimension eight](https://github.com/openai/math/blob/main/preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf) | 八维 De Giorgi 猜想的肯定解决 |
| 376 | [Finite Instructions and Solenoidal Shear Flows](https://github.com/openai/math/blob/main/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/manuscript.pdf) | 有限指令与剪切流 |
| 376 | [A Fixed Particle Test for Computation in a Forced Viscous Flow](https://github.com/openai/math/blob/main/preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026/manuscript.pdf) | 固定粒子检验 |
| 376 | [Universal Computation with Eventually Stationary Navier–Stokes Forcing](https://github.com/openai/math/blob/main/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf) | 最终静止的外力 |
| 376 | [Geometric Programs for Solenoidal Forcing](https://github.com/openai/math/blob/main/preprints/Geometric-Programs-for-Solenoidal-Forcing-September-27-2026/manuscript.pdf) | 螺线管外力的几何程序 |
| 376 | [Prefix Instructions and Incompressible Flows](https://github.com/openai/math/blob/main/preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/manuscript.pdf) | 前缀指令与不可压流 |
| 376 | [Computation under Rapidly Vanishing Navier–Stokes Forcing](https://github.com/openai/math/blob/main/preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf) | 快速消失的外力 |
| 376 | [Velocity-Field Detection of Computation in Forced Navier–Stokes Flows](https://github.com/openai/math/blob/main/preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/manuscript.pdf) | 速度场探测 |
| 376 | [Scalar Potentials and Slow Clocks for Forced Fluid Computation](https://github.com/openai/math/blob/main/preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/manuscript.pdf) | 标量位势与慢时钟 |
| 376 | [Incompressible Box Transport and Finite Computation](https://github.com/openai/math/blob/main/preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/manuscript.pdf) | 不可压盒输运 |
| 377 | [Uniform Interior C1,α Estimates for Infinity-Harmonic Functions](https://github.com/openai/math/blob/main/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf) | 无穷调和函数的一致内部 $C^{1,\alpha}$ 估计 |

### 5. 凸几何、微分几何与拓扑（63 族 / 111 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 087 | [The symmetric Mahler conjecture and its equality cases](https://github.com/openai/math/blob/main/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf) | 对称 Mahler 等号情形 |
| 087 | [The Mahler Conjecture for General Convex Bodies](https://github.com/openai/math/blob/main/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf) | 一般 Mahler 猜想 |
| 087 | [Symplectic Balls in Symmetric Polar Products](https://github.com/openai/math/blob/main/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf) | 极积中的辛球 |
| 088 | [Petty's projection-volume conjecture in dimensions at least four](https://github.com/openai/math/blob/main/preprints/Pettys-projection-volume-conjecture-in-dimensions-at-least-four-September-24-2026/paper.pdf) | Petty 投影体积猜想 |
| 088 | [A product counterexample to the simplex maximum for projection-body volume](https://github.com/openai/math/blob/main/preprints/A-product-counterexample-to-the-simplex-maximum-for-projection-body-volume-September-24-2026/paper.pdf) | 对单纯形极大值的乘积反例 |
| 089 | [Planar Graph Metrics Embed into L1 with Constant Distortion](https://github.com/openai/math/blob/main/preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf) | 平面图嵌入 |
| 089 | [L1 Embeddings of Graphs of Bounded Treewidth](https://github.com/openai/math/blob/main/preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/paper.pdf) | 有界树宽嵌入 |
| 090 | [An atomic certificate for triangular-lattice universal optimality](https://github.com/openai/math/blob/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf) | 原子证书 |
| 090 | [Universal optimality of the triangular lattice](https://github.com/openai/math/blob/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf) | 普适最优性 |
| 090 | [A sharp Fourier certificate for planar circle packing](https://github.com/openai/math/blob/main/preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.pdf) | 傅里叶圆堆证书 |
| 090 | [Triangular minimality for planar Coulomb renormalized energy](https://github.com/openai/math/blob/main/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf) | Coulomb 重整化能量 |
| 091 | [The logarithmic Brunn–Minkowski conjecture](https://github.com/openai/math/blob/main/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026/paper.pdf) | 对数 Brunn–Minkowski 猜想 |
| 092 | [A single-lattice covering bound of order n log n](https://github.com/openai/math/blob/main/preprints/A-single-lattice-covering-bound-of-order-n-log-n-September-23-2026/paper.pdf) | 单格覆盖界 |
| 092 | [Translative covering densities of order n log n](https://github.com/openai/math/blob/main/preprints/Translative-covering-densities-of-order-n-log-n-September-23-2026/paper.pdf) | 平移覆盖密度 |
| 093 | [A dimension-free logarithmic Sobolev inequality for subgaussian log-concave measures](https://github.com/openai/math/blob/main/preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/paper.pdf) | 次 Gaussian 对数 Sobolev 不等式 |
| 094 | [Subpolynomial dimension reduction in Lp](https://github.com/openai/math/blob/main/preprints/Subpolynomial-dimension-reduction-in-Lp-September-23-2026/paper.pdf) | $L^p$ 中的次多项式维数归约 |
| 095 | [Hyperbolicity Cones Without Semidefinite Lifts](https://github.com/openai/math/blob/main/preprints/Hyperbolicity-Cones-Without-Semidefinite-Lifts-October-5-2026/nonliftable-hyperbolicity.pdf) | 无半定提升的双曲锥 |
| 095 | [A nonspectrahedral hyperbolicity cone](https://github.com/openai/math/blob/main/preprints/A-Nonspectrahedral-Hyperbolicity-Cone-September-24-2026/nonspectrahedral-hyperbolicity-cone.pdf) | 一个非谱面体的双曲锥 |
| 095 | [An Exact Semidefinite Lift of a Nonspectrahedral Hyperbolicity Cone](https://github.com/openai/math/blob/main/preprints/An-Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone-October-5-2026/Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone.pdf) | 非谱面体双曲锥的精确半定提升 |
| 096 | [The Gaussian propeller bound in every dimension](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/main.pdf) | 每个维数的 Gaussian 螺旋桨界 |
| 097 | [The Euclidean Steinitz–Bergström theorem](https://github.com/openai/math/blob/main/preprints/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026.pdf) | 欧氏 Steinitz–Bergström 定理 |
| 098 | [A doubling Hilbert subset with no finite-dimensional bi-Lipschitz embedding](https://github.com/openai/math/blob/main/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf) | 无有限维双 Lipschitz 嵌入的双倍希尔伯特子集 |
| 099 | [Edit Distance in l1: Matching Bounds up to Constants in the Exponent](https://github.com/openai/math/blob/main/preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/paper.pdf) | 匹配的界 |
| 099 | [Finite-Circle Obstructions, Binary Codes, and Histogram Embeddings for Edit Distance](https://github.com/openai/math/blob/main/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf) | 有限圆 |
| 099 | [Tree Constructions for the l1 Distortion of Binary Edit Distance](https://github.com/openai/math/blob/main/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf) | 树构造 |
| 100 | [Finite angular cylinder covers below the half-area bound](https://github.com/openai/math/blob/main/preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/main.pdf) | 角圆柱覆盖 |
| 100 | [Finite cylinder approximation of ruled sets](https://github.com/openai/math/blob/main/preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf) | 直纹集逼近 |
| 100 | [Slope-field perturbations of the two-cylinder covering](https://github.com/openai/math/blob/main/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf) | 斜率场扰动 |
| 100 | [Finite triangular approximation of radial sweeps](https://github.com/openai/math/blob/main/preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/main.pdf) | 径向扫描逼近 |
| 101 | [A sharp entropy bound and the simplex inequality for isotropic constants](https://github.com/openai/math/blob/main/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf) | 尖锐熵界与等向常数的单纯形不等式 |
| 304 | [The Hilbert–Smith conjecture in every finite dimension](https://github.com/openai/math/blob/main/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf) | 每个有限维的 Hilbert–Smith 猜想 |
| 305 | [A boundary-only obstruction to four-dimensional disk embedding](https://github.com/openai/math/blob/main/preprints/A-boundary-only-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf) | 四维圆盘嵌入的纯边界障碍 |
| 305 | [A marked tensor obstruction to four-dimensional disk embedding](https://github.com/openai/math/blob/main/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf) | 带标记张量障碍 |
| 305 | [A PD4 group without an aspherical manifold model](https://github.com/openai/math/blob/main/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf) | 无非球流形模型的 PD4 群 |
| 306 | [Purely cosmetic surgery on knots in the three-sphere](https://github.com/openai/math/blob/main/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf) | 三维球中纽结的纯装饰手术 |
| 307 | [Failure of rational injectivity for maximal coarse assembly](https://github.com/openai/math/blob/main/preprints/Failure-of-rational-injectivity-for-maximal-coarse-assembly-October-5-2026/paper.pdf) | 极大粗装配有理单射性的失败 |
| 307 | [A counterexample to the coarse Novikov conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-coarse-Novikov-conjecture-September-23-2026/paper.pdf) | 粗 Novikov 猜想的反例 |
| 308 | [Finite Smith–Toda Complexes at Varying Primes](https://github.com/openai/math/blob/main/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf) | 变化的素数 |
| 308 | [A finite Smith–Toda complex V(4) at the prime 1009](https://github.com/openai/math/blob/main/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf) | 素数 1009 处的 $V(4)$ |
| 309 | [The Kervaire invariant problem at the prime three](https://github.com/openai/math/blob/main/preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/paper.pdf) | 素数三处的 Kervaire 不变量问题 |
| 310 | [Rational homology and Quillen's conjecture](https://github.com/openai/math/blob/main/preprints/Rational-homology-and-Quillens-conjecture-September-24-2026/paper.pdf) | 有理同调与 Quillen 猜想 |
| 311 | [Stabilizer orbits and thick tensor ideals of dualizable K(n)-local spectra](https://github.com/openai/math/blob/main/preprints/Stabilizer-Orbits-and-Thick-Tensor-Ideals-of-Dualizable-Kn-Local-Spectra-September-24-2026/paper.pdf) | 稳定子轨道与可对偶 $K(n)$-局部谱的厚张量理想 |
| 312 | [The Grothendieck homotopy hypothesis via elementary expansions](https://github.com/openai/math/blob/main/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/paper.pdf) | 经初等展开的 Grothendieck 同伦假设 |
| 313 | [Finite generation for the K(n)-local sphere](https://github.com/openai/math/blob/main/preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf) | $K(n)$-局部球的有限生成 |
| 314 | [Cyclic length and chromatic fixed-point loss](https://github.com/openai/math/blob/main/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf) | 循环长度与色度不动点损失 |
| 315 | [The Singer conjecture in dimension four](https://github.com/openai/math/blob/main/preprints/The-Singer-conjecture-in-dimension-four-September-25-2026/paper.pdf) | 四维的 Singer 猜想 |
| 316 | [The Stable Hurewicz Image of the Sphere at Two](https://github.com/openai/math/blob/main/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/paper.pdf) | 球面在二处的稳定 Hurewicz 像 |
| 317 | [Thomason Model Structures in Every Strict Higher Dimension](https://github.com/openai/math/blob/main/preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/paper.pdf) | 每个严格高维中的 Thomason 模型结构 |
| 318 | [Filtered chromatic splitting at generic primes](https://github.com/openai/math/blob/main/preprints/Filtered-chromatic-splitting-at-generic-primes-September-25-2026/paper.pdf) | 一般素数处的滤过分裂 |
| 318 | [The height-three chromatic overlap: an explicit filtration and its attachments](https://github.com/openai/math/blob/main/preprints/The-height-three-chromatic-overlap-an-explicit-filtration-and-its-attachments-September-27-2026/paper.pdf) | 高度三滤链与附着 |
| 318 | [A rational obstruction to strong chromatic splitting at height three](https://github.com/openai/math/blob/main/preprints/A-rational-obstruction-to-strong-chromatic-splitting-at-height-three-September-25-2026/paper.pdf) | 强分裂的有理障碍 |
| 318 | [Failure of finite assembly for a chromatic overlap at the prime three](https://github.com/openai/math/blob/main/preprints/Failure-of-finite-assembly-for-a-chromatic-overlap-at-the-prime-three-September-25-2026/paper.pdf) | 素数三处的有限装配失败 |
| 318 | [Counterexamples to weak chromatic splitting: sphere kernels and descent exponents](https://github.com/openai/math/blob/main/preprints/Counterexamples-to-weak-chromatic-splitting-sphere-kernels-and-descent-exponents-September-27-2026/paper.pdf) | 弱色度分裂反例 |
| 319 | [Counterexamples to the Hahn-Wilson conjecture at height two](https://github.com/openai/math/blob/main/preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/paper.pdf) | 高度二处 Hahn–Wilson 猜想的反例 |
| 320 | [Nonhomeomorphic closed aspherical four-manifolds with the same homotopy type](https://github.com/openai/math/blob/main/preprints/Nonhomeomorphic-closed-aspherical-four-manifolds-with-the-same-homotopy-type-October-4-2026/paper.pdf) | 同伦型相同却不同胚的闭非球四维流形 |
| 321 | [A Counterexample to Wall's D(2) Problem](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/wall-d2-counterexample.pdf) | Wall D(2) 问题的反例 |
| 333 | [Smooth isometric immersions of closed surfaces into Euclidean four-space](https://github.com/openai/math/blob/main/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf) | 闭曲面到欧氏四空间的光滑等距浸入 |
| 334 | [A Smooth Metric with No Local Isometric Immersion into Three-Space](https://github.com/openai/math/blob/main/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf) | 无到三维空间局部等距浸入的光滑度量 |
| 335 | [An integral scalar curvature bound for real simplicial volume](https://github.com/openai/math/blob/main/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf) | 实单纯体积的积分标量曲率界 |
| 335 | [Positive scalar curvature forces rational inessentiality](https://github.com/openai/math/blob/main/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf) | 正标量曲率强制有理非本质性 |
| 336 | [Spectral scalar curvature and uniform Urysohn width](https://github.com/openai/math/blob/main/preprints/Spectral-scalar-curvature-and-uniform-Urysohn-width-October-5-2026/main.pdf) | 谱标量曲率与一致 Urysohn 宽度 |
| 336 | [Spectral scalar curvature and Urysohn width in dimension three](https://github.com/openai/math/blob/main/preprints/Spectral-scalar-curvature-and-Urysohn-width-in-dimension-three-October-5-2026/spectral-urysohn-three-manifolds.pdf) | 三维的谱标量曲率与 Urysohn 宽度 |
| 336 | [Positive scalar curvature and uniform codimension-two width](https://github.com/openai/math/blob/main/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/paper.pdf) | 正标量曲率与一致余维二宽度 |
| 337 | [Generalized Cartan–Hadamard isoperimetry and Euclidean equality rigidity](https://github.com/openai/math/blob/main/preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf) | Cartan–Hadamard 等周与刚性 |
| 337 | [Sharp integral fillings in CAT(0) spaces](https://github.com/openai/math/blob/main/preprints/Sharp-integral-fillings-in-CAT(0) | CAT(0) 空间中的尖锐整填充 |
| 338 | [Uniformization of complete Kähler manifolds with positive bisectional curvature](https://github.com/openai/math/blob/main/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf) | 正双截曲率完备 Kähler 流形的单值化 |
| 339 | [Entropy equality and local symmetry in negative curvature](https://github.com/openai/math/blob/main/preprints/Entropy-equality-and-local-symmetry-in-negative-curvature-September-23-2026/paper.pdf) | 负曲率中的熵等号与局部对称性 |
| 340 | [A counterexample to the nearby Lagrangian conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-nearby-Lagrangian-conjecture-September-23-2026/paper.pdf) | 近 Lagrangian 猜想的一个反例 |
| 341 | [Deforming hypersymplectic four-manifolds to hyperkähler triples](https://github.com/openai/math/blob/main/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/paper.pdf) | 把超辛四维流形形变到超 Kähler 三元组 |
| 342 | [Taming implies compatibility on four-manifolds](https://github.com/openai/math/blob/main/preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf) | 四维流形上驯服蕴含相容 |
| 343 | [Symplectic Ball Packings in Higher Dimensions](https://github.com/openai/math/blob/main/preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/paper.pdf) | 高维辛球装填 |
| 344 | [The metric Blaschke theorem](https://github.com/openai/math/blob/main/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf) | 度量 Blaschke 定理 |
| 345 | [Infinitely many closed geodesic images on every Riemannian sphere](https://github.com/openai/math/blob/main/preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/paper.pdf) | 每个 Riemann 球面上无穷多闭测地线像 |
| 346 | [A Codimension-One Bound for the Singular Set of a Stationary Integral Varifold](https://github.com/openai/math/blob/main/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/varifold-singular-dimension.pdf) | 稳定整变量体奇点集的余维一界 |
| 346 | [Almost-everywhere regularity of stationary integral varifolds](https://github.com/openai/math/blob/main/preprints/Almost-everywhere-regularity-of-stationary-integral-varifolds-September-23-2026/paper.pdf) | 稳定整变量体的几乎处处正则性 |
| 347 | [Hamiltonian Fixed Points Below the Stable Morse Number in Dimension Twenty-Two](https://github.com/openai/math/blob/main/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-in-Dimension-Twenty-Two-October-5-2026/hamiltonian-fixed-points-below-stable-morse-number.pdf) | 二十二维中低于稳定 Morse 数的 Hamilton 不动点 |
| 347 | [Sharpness of the Cyclic Integral Floer Bound Below the Stable Morse Number](https://github.com/openai/math/blob/main/preprints/Sharpness-of-the-Cyclic-Integral-Floer-Bound-Below-the-Stable-Morse-Number-October-5-2026/sharp-cyclic-integral-floer-bound-below-stable-morse-number.pdf) | 循环积分 Floer 界在稳定 Morse 数之下的尖锐性 |
| 347 | [Hamiltonian Fixed Points Below the Stable Morse Number](https://github.com/openai/math/blob/main/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-October-5-2026/paper.pdf) | 低于稳定 Morse 数的 Hamilton 不动点 |
| 347 | [A nondegenerate counterexample to the Morse-number Arnold bound](https://github.com/openai/math/blob/main/preprints/A-nondegenerate-counterexample-to-the-Morse-number-Arnold-bound-September-23-2026/paper.pdf) | 非退化 Morse 数反例 |
| 347 | [Three fixed points on the symplectic quadric threefold](https://github.com/openai/math/blob/main/preprints/A-degenerate-counterexample-to-the-critical-number-Arnold-bound-September-23-2026/paper.pdf) | 辛二次三维簇上的三个不动点 |
| 348 | [Zero-Plane Rigidity for Einstein Four-Manifolds](https://github.com/openai/math/blob/main/preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/einstein-boundary.pdf) | Einstein 四维流形的零平面刚性 |
| 348 | [An L² Einstein Gap for Nonnegatively Curved Four-Manifolds](https://github.com/openai/math/blob/main/preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/einstein-gap.pdf) | 非负曲率四维流形的 $L^2$ Einstein 间隙 |
| 348 | [Positively curved Einstein four-manifolds](https://github.com/openai/math/blob/main/preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/paper.pdf) | 正曲率 Einstein 四维流形 |
| 349 | [The Solomon–Yau least-volume theorem](https://github.com/openai/math/blob/main/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf) | Solomon–Yau 最小体积定理 |
| 350 | [Sharp nodal length on smooth surfaces](https://github.com/openai/math/blob/main/preprints/Sharp-nodal-length-on-smooth-surfaces-September-23-2026/paper.pdf) | 尖锐曲面节点长度 |
| 350 | [Smooth counterexamples to Yau's nodal upper bound in dimensions three and four](https://github.com/openai/math/blob/main/preprints/Smooth-counterexamples-to-Yaus-nodal-upper-bound-in-dimensions-three-and-four-September-23-2026/paper.pdf) | 三维与四维的光滑上界反例 |
| 350 | [Power-law violations of Yau's nodal upper bound](https://github.com/openai/math/blob/main/preprints/Power-law-violations-of-Yaus-nodal-upper-bound-September-23-2026/paper.pdf) | 对 Yau 上界的幂律违反 |
| 351 | [A closed Ricci flow with bounded scalar curvature and finite-time curvature blowup](https://github.com/openai/math/blob/main/preprints/A-closed-Ricci-flow-with-bounded-scalar-curvature-and-finite-time-curvature-blowup-September-24-2026/paper.pdf) | 有限时间曲率爆破 |
| 351 | [Bounded scalar curvature and smooth extension of four-dimensional Ricci flow](https://github.com/openai/math/blob/main/preprints/Bounded-scalar-curvature-and-smooth-extension-of-four-dimensional-Ricci-flow-September-24-2026/paper.pdf) | 四维光滑延伸 |
| 351 | [Path selection and an elliptic inequality on degenerating Ricci-flat trees](https://github.com/openai/math/blob/main/preprints/Path-selection-and-an-elliptic-inequality-on-degenerating-Ricci-flat-trees-September-24-2026/paper.pdf) | Ricci 平坦树不等式 |
| 352 | [A finite-time singularity of Calabi flow on projective space](https://github.com/openai/math/blob/main/preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/paper.pdf) | 射影空间上 Calabi 流的有限时间奇点 |
| 353 | [A Smooth Nonquadratic Entire Affine Maximal Graph in Dimension Ten](https://github.com/openai/math/blob/main/preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/affine-maximal-dimension-ten.pdf) | 十维的光滑非二次整仿射极大图 |
| 353 | [The affine Bernstein theorem in dimensions three through nine](https://github.com/openai/math/blob/main/preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/main.pdf) | 三维至九维的仿射 Bernstein 定理 |
| 354 | [The Isoperimetric Conjecture for the Cubic Flat Three-Torus](https://github.com/openai/math/blob/main/preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/article.pdf) | 立方平坦三维环面的等周猜想 |
| 355 | [Uniqueness of tangent flows at the first singular time of embedded surface mean-curvature flow](https://github.com/openai/math/blob/main/preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf) | 嵌入曲面平均曲率流首次奇异时刻切流的唯一性 |
| 356 | [Gigli's distributional curvature characterization of Alexandrov spaces](https://github.com/openai/math/blob/main/preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/main.pdf) | 分布曲率刻画 |
| 356 | [Weak Hessian bounds along every geodesic in RCD spaces](https://github.com/openai/math/blob/main/preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/weak-hessian-geodesics.pdf) | 弱 Hessian 界 |
| 357 | [Bi-Lipschitz Coordinates at Regular Points of Noncollapsed RCD Spaces](https://github.com/openai/math/blob/main/preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/paper.pdf) | 非塌缩 RCD 空间正则点处的双 Lipschitz 坐标 |
| 358 | [A Three-Manifold Without Conjugate Points and Without a Nonpositively Curved Metric](https://github.com/openai/math/blob/main/preprints/A-Three-Manifold-Without-Conjugate-Points-and-Without-a-Nonpositively-Curved-Metric-September-24-2026/paper.pdf) | 无共轭点且无非正曲率度量的三维流形 |
| 359 | [A negatively pinched Kähler threefold without bounded holomorphic coordinates](https://github.com/openai/math/blob/main/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf) | 负拼挤 Kähler 三维流形 |
| 359 | [One-sided negative sectional curvature and the holomorphic Liouville property](https://github.com/openai/math/blob/main/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf) | 全纯 Liouville 性质 |
| 360 | [Global Support and Convex Injectivity Domains under Weak MTW](https://github.com/openai/math/blob/main/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf) | 支集与凸单射域 |
| 360 | [Uniform Bi-Holder Transport from Weak MTW](https://github.com/openai/math/blob/main/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf) | 一致双 Hölder 传输 |
| 361 | [A counterexample to integer-degree harmonic dimension comparison](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf) | 偶维反例 |
| 361 | [A Three-Dimensional Counterexample to Integer-Degree Harmonic Dimension Comparison](https://github.com/openai/math/blob/main/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf) | 三维反例 |
| 381 | [Exotic four-spheres detected by Khovanov homology](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) | Khovanov 同调检测的异种四维球面 |
| 381 | [Gluing, sweep operators and skein width in dimension four](https://github.com/openai/math/blob/main/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf) | 四维中的粘合、扫描算子与 skein 宽度 |
| 381 | [A smoothly knotted two-sphere with infinite cyclic knot group](https://github.com/openai/math/blob/main/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf) | 打结的二维球面 |
| 381 | [Polynomial monopole degrees and infinitely many exotic four-spheres](https://github.com/openai/math/blob/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf) | 单极子次数 |
| 381 | [The exact Yamabe invariant of an exotic four-sphere](https://github.com/openai/math/blob/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf) | 精确 Yamabe 不变量 |
| 381 | [The connected-sum monoid of smooth homotopy four-spheres](https://github.com/openai/math/blob/main/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf) | 连通和 |

### 6. 计算与组合（80 族 / 133 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 102 | [The Unique Games Theorem](https://github.com/openai/math/blob/main/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf) | Unique Games 定理 |
| 102 | [A Direct Proof of Optimal Max-Cut Hardness](https://github.com/openai/math/blob/main/preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/paper.pdf) | 最优 Max-Cut 困难性 |
| 102 | [The Factor-Two Hardness Threshold for Vertex Cover](https://github.com/openai/math/blob/main/preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/paper.pdf) | 因子二的 Vertex Cover 困难性 |
| 102 | [Constant-factor hardness of Min-UnCut](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/paper.pdf) | 常数因子 Min-Un Cut 困难性 |
| 102 | [Constant-factor hardness of directed feedback vertex set](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/paper.pdf) | 有向反馈点集困难性 |
| 103 | [Exact derandomization of logarithmic space: L = RL = BPL](https://github.com/openai/math/blob/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf) | 对数空间的精确去随机化 |
| 104 | [Turn-Based Stochastic Mean-Payoff Games in Deterministic Quasipolynomial Time](https://github.com/openai/math/blob/main/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf) | 回合制随机平均收益对策的确定性拟多项式时间 |
| 104 | [Mean-payoff parity games in quasipolynomial time](https://github.com/openai/math/blob/main/preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf) | 平均收益奇偶对策的拟多项式时间 |
| 104 | [Deterministic quasipolynomial-time mean-payoff games](https://github.com/openai/math/blob/main/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf) | 确定性拟多项式时间的 mean-payoff 博弈 |
| 104 | [Randomized quasipolynomial-time mean-payoff games](https://github.com/openai/math/blob/main/preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf) | 随机拟多项式时间的 mean-payoff 博弈 |
| 105 | [Perfect completeness for 2-to-1 games](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf) | 2-to-1 games 的完美完备性 |
| 106 | [Hardness of finding large independent sets in three-colorable graphs](https://github.com/openai/math/blob/main/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf) | 三可着色图中寻找大独立集的困难性 |
| 107 | [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf) | $\mathbb{C}$ 上指数至多 9/4 |
| 107 | [Complex Matrix Multiplication Below 2.258 and Rectangular Bounds](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf) | 早先的复与矩形界 |
| 107 | [Staggered extraction for exact matrix multiplication over every field](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf) | 每个域上的交错抽取 |
| 108 | [A cubic lower bound for border determinantal complexity of the permanent](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026.pdf) | 永久式边界行列式复杂性的三次下界 |
| 109 | [Integer multiplication below n log n](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/paper.pdf) | 低于 $n\log n$ 的整数乘法 |
| 110 | [Squared-logarithmic randomized k-server on arbitrary metrics](https://github.com/openai/math/blob/main/preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026.pdf) | 平方对数随机 $k$-server |
| 110 | [Uniform computation of the squared-logarithmic k-server bound](https://github.com/openai/math/blob/main/preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026.pdf) | 平方对数 $k$-server 界的一致计算 |
| 111 | [One Sample Suffices for Matroid Prophet Inequalities against an Almighty Adversary](https://github.com/openai/math/blob/main/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/final.pdf) | 对抗全知对手时一次样本足以给出拟阵先知不等式 |
| 112 | [Beyond the Square-Root Exponent for Depth-Three Boolean Circuits](https://github.com/openai/math/blob/main/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf) | 深度三布尔电路超越平方根指数 |
| 113 | [A Fully Polynomial Randomized Approximation Scheme for Perfect Matchings in General Graphs](https://github.com/openai/math/blob/main/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026/main.pdf) | 完美匹配 FPRAS |
| 113 | [Entropy and Face Dimension of the Perfect-Matching Polytope](https://github.com/openai/math/blob/main/preprints/Entropy-and-Face-Dimension-of-the-Perfect-Matching-Polytope-September-23-2026/main.pdf) | 熵与面维数 |
| 114 | [An FPRAS for Common Integer Polymatroid Bases with Binary Capacities](https://github.com/openai/math/blob/main/preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/polymatroid-fpras.pdf) | 二进制容量的公共整多拟阵基 FPRAS |
| 114 | [Approximate counting of common bases of two matroids](https://github.com/openai/math/blob/main/preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/main.pdf) | 两个拟阵公共基的近似计数 |
| 115 | [Exact Uniform Sampling of Contingency Tables with Arbitrary Margins](https://github.com/openai/math/blob/main/preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf) | 精确均匀采样 |
| 115 | [An FPRAS for Cell-Bounded Contingency Tables](https://github.com/openai/math/blob/main/preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/main.pdf) | 单元有界计数的 FPRAS |
| 116 | [Uniform Matrix Hitting Points in Every Positive Characteristic](https://github.com/openai/math/blob/main/preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/uniform-matrix-hitting-points-positive-characteristic.pdf) | 每个正特征中的一致矩阵击中点 |
| 116 | [One Rational Matrix Hitting Point for Noncommutative Formulas](https://github.com/openai/math/blob/main/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026.pdf) | 一个有理矩阵击中点 |
| 116 | [Polynomial Hitting Lists for Noncommutative Rational Formulas](https://github.com/openai/math/blob/main/preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026.pdf) | 有理公式的击中清单 |
| 117 | [Constant-factor hardness of uniform sparsest cut](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026.pdf) | 常数因子困难性 |
| 117 | [Near-square-root logarithmic integrality gaps for uniform sparsest cut](https://github.com/openai/math/blob/main/preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026.pdf) | 近平方根对数的整性间隙 |
| 118 | [Additive hardness and unbounded configuration gaps in bin packing](https://github.com/openai/math/blob/main/preprints/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026.pdf) | 装箱中的加法困难性与无界配置间隙 |
| 119 | [Sharp binary-information contraction on the discrete cube](https://github.com/openai/math/blob/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf) | 尖锐的二值信息收缩 |
| 119 | [Hellinger contraction with arbitrary Boolean output bias](https://github.com/openai/math/blob/main/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf) | 任意偏置的 Hellinger 收缩 |
| 120 | [Almost-Linear-Time Maximum-Cardinality Matching in General Graphs](https://github.com/openai/math/blob/main/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf) | 一般图中近线性时间的最大基数匹配 |
| 121 | [An Almost-Linear Approximation Scheme for Edit Distance](https://github.com/openai/math/blob/main/preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/paper.pdf) | 编辑距离的近线性近似方案 |
| 122 | [Uniform quasipolynomial-time trace reconstruction](https://github.com/openai/math/blob/main/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf) | 一致拟多项式时间迹重建 |
| 122 | [A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction](https://github.com/openai/math/blob/main/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf) | 最坏情形迹重建的最新锚点归纳与谱紧掩码 |
| 122 | [Quantitative lower bounds for trace reconstruction](https://github.com/openai/math/blob/main/preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf) | 迹重建的定量下界 |
| 124 | [A Polynomial-Time Algorithm for Three-Machine Unit-Job Scheduling](https://github.com/openai/math/blob/main/preprints/A-polynomial-time-algorithm-for-three-machine-unit-job-scheduling-September-24-2026/paper.pdf) | 三机单位作业调度的多项式时间算法 |
| 125 | [Single-exponential recovery and bounded-price strictness for metric k-median](https://github.com/openai/math/blob/main/preprints/Single-Exponential-Recovery-and-Bounded-Price-Strictness-for-Metric-k-Median-September-24-2026/paper.pdf) | 单指数恢复 |
| 125 | [The approximation threshold for metric k-median](https://github.com/openai/math/blob/main/preprints/The-Approximation-Threshold-for-Metric-k-Median-September-24-2026/main.pdf) | 逼近阈值 |
| 126 | [Exponential PSD rank of positively shifted matching matrices](https://github.com/openai/math/blob/main/preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/shifted-matching-psd.pdf) | 正平移匹配矩阵的指数 PSD 秩 |
| 127 | [Average sensitivity of polynomial threshold functions](https://github.com/openai/math/blob/main/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf) | 多项式阈值函数的平均敏感度 |
| 128 | [A Polynomial-Time 2-Approximation for Shortest Common Superstring](https://github.com/openai/math/blob/main/preprints/A-Polynomial-Time-2-Approximation-for-Shortest-Common-Superstring-September-24-2026/paper.pdf) | 最短公共超串的多项式时间 2-近似 |
| 129 | [An exponential state lower bound for two-way nondeterministic complementation](https://github.com/openai/math/blob/main/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/paper.pdf) | 非确定补的下界 |
| 129 | [An exponential two-way deterministic state lower bound for one-way liveness](https://github.com/openai/math/blob/main/preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/main.pdf) | 双向确定状态下界 |
| 130 | [An explicit power saving for the exact discrete Fourier transform](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/main.pdf) | 显式 DFT 幂节省 |
| 130 | [Finite tensor savings and exact Fourier circuits](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/main.pdf) | 张量节省与傅里叶电路 |
| 131 | [Polynomial mixing of the switch chain for every graphical degree sequence](https://github.com/openai/math/blob/main/preprints/Polynomial-Mixing-of-the-Switch-Chain-for-Every-Graphical-Degree-Sequence-September-25-2026/main.pdf) | 每个可图度序列的切换链多项式混合 |
| 132 | [A superquadratic separation between sensitivity and block sensitivity](https://github.com/openai/math/blob/main/preprints/A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/paper.pdf) | 敏感度与块敏感度的超二次分离 |
| 133 | [Parity lifts and bounded-treewidth witnesses for Weisfeiler–Leman equivalence](https://github.com/openai/math/blob/main/preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf) | 奇偶提升与有界树宽见证 |
| 133 | [The complexity of identifying a graph by Weisfeiler–Leman refinement](https://github.com/openai/math/blob/main/preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/paper.pdf) | 图识别复杂性 |
| 133 | [Unconditional time lower bounds for Weisfeiler–Leman equivalence](https://github.com/openai/math/blob/main/preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf) | 无条件时间下界 |
| 133 | [Variable-dimension Weisfeiler–Leman equivalence on general and subcubic graphs](https://github.com/openai/math/blob/main/preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/paper.pdf) | 变维数等价 |
| 134 | [Finite Monoid Computations and a Uniform Generalized Star-Height Bound](https://github.com/openai/math/blob/main/preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026.pdf) | 有限幺半群计算 |
| 134 | [Generalized Star Height at Most Four](https://github.com/openai/math/blob/main/preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/Generalized-Star-Height-at-Most-Four-September-25-2026.pdf) | 星高度至多四 |
| 134 | [Generalized Star Height at Most Three](https://github.com/openai/math/blob/main/preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/article.pdf) | 星高度至多三 |
| 135 | [Homogeneous depth-five lower bounds for iterated matrix multiplication](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026.pdf) | 迭代矩阵乘法的齐次深度五下界 |
| 136 | [The PCP-for-PPAD conjecture: a quasilinear reduction](https://github.com/openai/math/blob/main/preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/paper.pdf) | PCP-for-PPAD 猜想的拟线性归约 |
| 137 | [Simulating One-Tape Time in Two-Fifths-Power Space](https://github.com/openai/math/blob/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf) | 五分之二次幂空间的单带时间模拟 |
| 138 | [Subset Sum in Time O(20.49n)](https://github.com/openai/math/blob/main/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf) | $O(2^{0.49n})$ 时间的 Subset Sum |
| 138 | [A Low-Space Algorithm for Worst-Case Subset Sum](https://github.com/openai/math/blob/main/preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf) | 最坏情形 Subset Sum 的低空间算法 |
| 139 | [Subpolynomial query complexity for well-conditioned log-concave sampling](https://github.com/openai/math/blob/main/preprints/Subpolynomial-query-complexity-for-well-conditioned-log-concave-sampling-September-26-2026/article.pdf) | 良态对数凹采样的次多项式查询复杂性 |
| 140 | [Memory and precision in noiseless Gaussian regression](https://github.com/openai/math/blob/main/preprints/Memory-and-precision-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf) | 内存与精度 |
| 140 | [Posterior replicas and conditional information in Gaussian regression](https://github.com/openai/math/blob/main/preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/paper.pdf) | 后验副本 |
| 140 | [Localization costs and information growth for exact Gaussian observations](https://github.com/openai/math/blob/main/preprints/Localization-costs-and-information-growth-for-exact-Gaussian-observations-September-27-2026/paper.pdf) | 定位代价 |
| 140 | [Projection moments, positive cap domination, and Riesz estimates on the sphere](https://github.com/openai/math/blob/main/preprints/Projection-moments-positive-cap-domination-and-Riesz-estimates-on-the-sphere-September-27-2026/paper.pdf) | 投影矩与 Riesz 估计 |
| 140 | [Replacing Gaussian observations in memory-constrained inference](https://github.com/openai/math/blob/main/preprints/Replacing-Gaussian-observations-in-memory-constrained-inference-September-27-2026/paper.pdf) | 观测替换 |
| 140 | [Subsphere methods for memory-sample lower bounds in noiseless Gaussian regression](https://github.com/openai/math/blob/main/preprints/Subsphere-methods-for-memory-sample-lower-bounds-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf) | 子球面方法 |
| 141 | [Existential–universal real sentences in the counting hierarchy](https://github.com/openai/math/blob/main/preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf) | 计数层级中的存在-全称实句式 |
| 142 | [Deterministic Polynomial Factorization over Prime Fields](https://github.com/openai/math/blob/main/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf) | 素域上的确定性多项式分解 |
| 155 | [A translational tile with no fully periodic tiling in dimension three](https://github.com/openai/math/blob/main/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf) | 三维中无完全周期铺砌的平移铺砌块 |
| 156 | [A nine-dimensional counterexample to Borsuk's covering assertion](https://github.com/openai/math/blob/main/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf) | Borsuk 覆盖断言的九维反例 |
| 157 | [A counterexample to Hadwiger's conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf) | Hadwiger 反例 |
| 157 | [A counterexample to the Colin de Verdière chromatic conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-Colin-de-Verdiere-chromatic-conjecture-September-23-2026/paper.pdf) | Colin de Verdière 反例 |
| 157 | [A linear list-coloring bound in terms of the Hadwiger number](https://github.com/openai/math/blob/main/preprints/A-linear-list-coloring-bound-in-terms-of-the-Hadwiger-number-September-23-2026/paper.pdf) | 线性列表着色界 |
| 158 | [The Euclidean plane is not five-colorable](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf) | 欧氏平面不可五着色 |
| 159 | [Quasipolynomial Bounds for Arithmetic Progressions](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf) | 等差数列的拟多项式界 |
| 160 | [Quantitative Superexponential Bounds for van der Waerden Numbers](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf) | van der Waerden 数的定量超指数界 |
| 161 | [A counterexample to Sidorenko's conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf) | Sidorenko 猜想的反例 |
| 162 | [Balanced counterexamples to Ryser's conjecture at prime orders](https://github.com/openai/math/blob/main/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf) | 平衡素数阶反例 |
| 162 | [A counterexample to Ryser's covering conjecture](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf) | 原始反例 |
| 164 | [Monochromatic finite sums and products in the positive integers](https://github.com/openai/math/blob/main/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf) | 正整数中的单色有限和与积 |
| 165 | [The crossing number of complete graphs](https://github.com/openai/math/blob/main/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf) | 完全图的交叉数 |
| 165 | [The crossing number of complete bipartite graphs](https://github.com/openai/math/blob/main/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf) | 完全二部图的交叉数 |
| 166 | [The higher-dimensional Erdős distinct-distances conjecture](https://github.com/openai/math/blob/main/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf) | 高维 Erdős 不同距离猜想 |
| 167 | [The weak pinned planar distance theorem](https://github.com/openai/math/blob/main/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf) | 弱钉点平面距离 |
| 167 | [A power saving for planar unit distances](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf) | 平面单位距离的幂节省 |
| 168 | [Combinatorial invariance of Kazhdan–Lusztig polynomials](https://github.com/openai/math/blob/main/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf) | Kazhdan–Lusztig 多项式的组合不变性 |
| 169 | [Elementary positivity of chromatic quasisymmetric functions](https://github.com/openai/math/blob/main/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf) | 色拟对称函数的初等正性 |
| 170 | [The sharp logarithmic exponent of r(5,t)](https://github.com/openai/math/blob/main/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf) | $r(5,t)$ 的对数指数 |
| 170 | [Sharp logarithmic exponents for fixed off-diagonal Ramsey numbers](https://github.com/openai/math/blob/main/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf) | 固定的非对角 Ramsey 数 |
| 171 | [The hypercube Ramsey number has linear order](https://github.com/openai/math/blob/main/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf) | 超立方 Ramsey 数为线性阶 |
| 172 | [A classification of finite Euclidean Ramsey configurations](https://github.com/openai/math/blob/main/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf) | 有限欧氏 Ramsey 构型的分类 |
| 173 | [A proof of Seymour's second-neighborhood conjecture](https://github.com/openai/math/blob/main/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/paper.pdf) | Seymour 第二邻域猜想的证明 |
| 174 | [The strong thin tree conjecture](https://github.com/openai/math/blob/main/preprints/The-strong-thin-tree-conjecture-September-23-2026/paper.pdf) | 强细树猜想 |
| 174 | [A polynomial-time construction of strong thin trees](https://github.com/openai/math/blob/main/preprints/A-polynomial-time-construction-of-strong-thin-trees-September-23-2026/paper.pdf) | 多项式时间构造 |
| 175 | [Graph Decompositions at the Integral Expectation Threshold](https://github.com/openai/math/blob/main/preprints/Graph-Decompositions-at-the-Integral-Expectation-Threshold-October-5-2026/graph-threshold-decompositions.pdf) | 积分期望阈值处的图分解 |
| 175 | [Integral and fractional expectation thresholds are equivalent](https://github.com/openai/math/blob/main/preprints/Integral-and-fractional-expectation-thresholds-are-equivalent-September-23-2026/paper.pdf) | 期望阈值等价 |
| 175 | [Talagrand's discrete-convexity conjecture](https://github.com/openai/math/blob/main/preprints/Talagrands-discrete-convexity-conjecture-September-23-2026/paper.pdf) | 离散凸性 |
| 176 | [The second Kahn–Kalai conjecture](https://github.com/openai/math/blob/main/preprints/The-second-Kahn-Kalai-conjecture-September-24-2026/paper.pdf) | 第二 Kahn–Kalai 猜想 |
| 177 | [Bounded-degree coboundary expanders in every dimension](https://github.com/openai/math/blob/main/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf) | 每个维数的有界度余边界扩张子 |
| 178 | [Deterministic nonbipartite Ramanujan graphs in every fixed degree](https://github.com/openai/math/blob/main/preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/paper.pdf) | 每个固定度数的确定性非二部 Ramanujan 图 |
| 179 | [The circulant Hadamard conjecture](https://github.com/openai/math/blob/main/preprints/The-circulant-Hadamard-conjecture-September-23-2026/paper.pdf) | 循环 Hadamard 猜想 |
| 180 | [Paired states and Hamiltonian cycles in cubic bipartite planar graphs](https://github.com/openai/math/blob/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/paper.pdf) | 三次二部平面图中的成对状态与哈密顿圈 |
| 181 | [A linear cycle-and-edge decomposition of every graph](https://github.com/openai/math/blob/main/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026/main.pdf) | 每个图的线性圈与边分解 |
| 182 | [A power saving for intersective polynomial differences with an exponent depending only on the degree](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/power-saving-intersective-polynomial-differences.pdf) | 指数只依赖次数的交截多项式差幂节省 |
| 182 | [A Power Saving for Polynomial Differences at Prime Arguments](https://github.com/openai/math/blob/main/preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/prime-argument-polynomial-differences.pdf) | 素数变元处多项式差的幂节省 |
| 182 | [A power saving for square-difference-free sets](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf) | 无平方差集的幂节省 |
| 183 | [A power saving for planar halving lines](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-planar-halving-lines-September-25-2026/main.pdf) | 平面对分线的幂节省 |
| 184 | [Correspondence coloring graphs with a forbidden clique](https://github.com/openai/math/blob/main/preprints/Correspondence-Coloring-Graphs-with-a-Forbidden-Clique-October-5-2026/correspondence-coloring-forbidden-clique.pdf) | 带禁止团的图的 correspondence 着色 |
| 184 | [A logarithmic independence bound for clique-free graphs](https://github.com/openai/math/blob/main/preprints/A-Logarithmic-Independence-Bound-for-Clique-Free-Graphs-September-25-2026/paper.pdf) | 无团图的对数独立集界 |
| 185 | [A Counterexample to the Infinite Matroid Packing/Covering Conjecture](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-the-Infinite-Matroid-Packing-Covering-Conjecture-September-24-2026/paper.pdf) | 无限拟阵 packing/covering 猜想的反例 |
| 186 | [A uniform influence bound for hypergraph properties](https://github.com/openai/math/blob/main/preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/hypergraph-influences.pdf) | 超图属性的一致影响界 |
| 186 | [A Sharp Threshold Bound for Monotone Graph Properties](https://github.com/openai/math/blob/main/preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/paper.pdf) | 单调图属性的尖锐阈值界 |
| 187 | [Snaky in 21 Maker moves](https://github.com/openai/math/blob/main/preprints/Snaky-in-21-Maker-moves-September-25-2026/article.pdf) | 21 步造出 Snaky |
| 188 | [The sharp terminal leave in random triangle removal](https://github.com/openai/math/blob/main/preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026.pdf) | 随机三角形移除中的尖锐终点余边 |
| 189 | [Cycle--clique Ramsey numbers](https://github.com/openai/math/blob/main/preprints/Cycle-clique-Ramsey-numbers-September-25-2026/Cycle-clique-Ramsey-numbers-September-25-2026.pdf) | 圈-团 Ramsey 数 |
| 190 | [Polynomial removal fails for ordered binary matrices](https://github.com/openai/math/blob/main/preprints/Polynomial-removal-fails-for-ordered-binary-matrices-September-25-2026/paper.pdf) | 有序二值矩阵的多项式移除失效 |
| 191 | [A power improvement in the Heilbronn triangle lower bound](https://github.com/openai/math/blob/main/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf) | Heilbronn 三角形下界的幂改进 |
| 192 | [Unbounded Violations of the Square-Root Degree Bound](https://github.com/openai/math/blob/main/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026.pdf) | 平方根次数界的无界违反 |
| 378 | [The Exponential Time Hypothesis is False](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf) | 指数时间假设为假 |
| 379 | [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) | 张量渐近谱中的欧氏几何 |
| 379 | [Paths, trees and grids separate Valiant's hierarchy](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf) | 路径、树与网格分离 Valiant 层级 |
| 379 | [Circuit lower bounds for Hamiltonian cycle and the permanent](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf) | 哈密顿回路与永久式的电路下界 |
| 379 | [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf) | 有限傅里叶变换的对数指数 |
| 379 | [The logarithmic exponent of integer multiplication on tapes](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf) | 带上整数乘法的对数指数 |
| 379 | [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 矩阵乘法指数为九分之四 |
| 379 | [An exponential bound for sunflowers](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf) | 向日葵的指数界 |
| 380 | [Strongly polynomial linear programming](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) | 强多项式线性规划 |
| 380 | [Superpolynomial graph diameter of simple polytopes](https://github.com/openai/math/blob/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf) | 简单多胞体的超多项式图直径 |

### 7. 代数、逻辑与群论（38 族 / 59 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 193 | [Positivity of Serre's Intersection Multiplicity](https://github.com/openai/math/blob/main/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf) | Serre 交重数的正性 |
| 194 | [Lech's multiplicity conjecture](https://github.com/openai/math/blob/main/preprints/Lechs-multiplicity-conjecture-September-23-2026/paper.pdf) | Lech 重数猜想 |
| 195 | [A Complete Local Domain without a Small Cohen–Macaulay Module](https://github.com/openai/math/blob/main/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/paper.pdf) | 无小 Cohen–Macaulay 模的完备局部整环 |
| 196 | [A Torsion-Free Group Algebra with Zero Divisors](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf) | 含零因子的无挠群代数 |
| 197 | [A Torsion-Free Group Algebra That Is Not Directly Finite](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/direct-finiteness.pdf) | 无挠直接有限性反例 |
| 197 | [A Counterexample to Kaplansky's Direct-Finiteness Conjecture in Characteristic Two](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf) | 特征二 |
| 197 | [A Counterexample to the Group-Ring Determinant Conjecture](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf) | 群环行列式猜想的反例 |
| 197 | [A Counterexample to Kaplansky's Direct-Finiteness Conjecture in Odd Characteristic](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/paper.pdf) | 奇特征 |
| 198 | [An algebra of infinite little finitistic dimension](https://github.com/openai/math/blob/main/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/paper.pdf) | 无限小有限维数的代数 |
| 199 | [An explicit counterexample to the Auslander-Reiten conjecture](https://github.com/openai/math/blob/main/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/paper.pdf) | Auslander–Reiten 反例 |
| 199 | [A counterexample to Tachikawa's second conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf) | Tachikawa 第二猜想 |
| 200 | [The Artinian Lex-Plus-Powers Betti Theorem](https://github.com/openai/math/blob/main/preprints/The-Artinian-Lex-Plus-Powers-Betti-Theorem-September-23-2026/paper.pdf) | Artinian lex-plus-powers Betti 定理 |
| 200 | [Commuting Division-Coefficient Forms and the Artinian Eisenbud--Green--Harris Conjecture](https://github.com/openai/math/blob/main/preprints/Commuting-Division-Coefficient-Forms-and-the-Artinian-Eisenbud-Green-Harris-Conjecture-September-23-2026/paper.pdf) | 交换除系数形式 |
| 201 | [A Counterexample to Kurosh's Division-Ring Problem](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/paper.pdf) | Kurosh 除环问题的反例 |
| 202 | [The Blockwise Alperin Weight Conjecture](https://github.com/openai/math/blob/main/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf) | 分块 Alperin 权猜想 |
| 203 | [Donovan's Conjecture over Algebraically Closed Fields](https://github.com/openai/math/blob/main/preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/main.pdf) | 代数闭域上的 Donovan |
| 203 | [Integral Donovan Finiteness over Witt Vectors](https://github.com/openai/math/blob/main/preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/main.pdf) | Witt 向量上的整 Donovan |
| 204 | [Tensor saturation for even spin groups](https://github.com/openai/math/blob/main/preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026.pdf) | 偶数 spin 群的张量饱和 |
| 205 | [Universal Tensor Squares for Symmetric Groups](https://github.com/openai/math/blob/main/preprints/Universal-Tensor-Squares-for-Symmetric-Groups-September-24-2026/main.pdf) | 通用张量平方 |
| 205 | [A Cyclic Polytabloid Proof of Saxl's Conjecture](https://github.com/openai/math/blob/main/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf) | 循环多重表证明 |
| 206 | [Finite congruence lattices: characterization and undecidability](https://github.com/openai/math/blob/main/preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/paper.pdf) | 刻画与不可判定性 |
| 206 | [A negative solution to the finite lattice representation problem](https://github.com/openai/math/blob/main/preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/paper.pdf) | 有限格表示问题的否定解 |
| 207 | [The ℓ¹-Bass Conjecture for Discrete Groups](https://github.com/openai/math/blob/main/preprints/The-l1-Bass-Conjecture-for-Discrete-Groups-October-5-2026/l1-bass-conjecture.pdf) | 离散群的 $\ell^1$-Bass 猜想 |
| 207 | [The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture](https://github.com/openai/math/blob/main/preprints/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026.pdf) | Bass 迹猜想与特征零 Kaplansky 幂等猜想 |
| 208 | [Fiber functors for finite symmetric tensor categories in positive characteristic](https://github.com/openai/math/blob/main/preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/paper.pdf) | 正特征有限对称张量范畴的纤维函子 |
| 209 | [An integral counterexample to Gersten's conjecture](https://github.com/openai/math/blob/main/preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026.pdf) | 整 Gersten 反例 |
| 209 | [An integral degree-three Gersten counterexample](https://github.com/openai/math/blob/main/preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/paper.pdf) | 次数三的 Gersten 反例 |
| 210 | [Foulkes' conjecture for the sixth symmetric power](https://github.com/openai/math/blob/main/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf) | 六次对称幂 |
| 210 | [Quadratic stabilization of the canonical Foulkes--Howe map](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/paper.pdf) | 二次稳定化 |
| 240 | [A CH obstruction to a prescribed categoricity threshold](https://github.com/openai/math/blob/main/preprints/A-CH-Obstruction-to-a-Prescribed-Categoricity-Threshold-September-24-2026/paper.pdf) | CH 阈值障碍 |
| 240 | [Eventual categoricity for abstract elementary classes](https://github.com/openai/math/blob/main/preprints/Eventual-Categoricity-for-Abstract-Elementary-Classes-September-24-2026/paper.pdf) | 最终范畴性 |
| 241 | [Rigidity of the Turing degrees](https://github.com/openai/math/blob/main/preprints/Rigidity-of-the-Turing-degrees-September-24-2026/paper.pdf) | 图灵度的刚性 |
| 242 | [Single-fold Diophantine representations](https://github.com/openai/math/blob/main/preprints/Single-fold-Diophantine-representations-September-24-2026/paper.pdf) | 单重丢番图表示 |
| 243 | [Choiceless polynomial time with counting does not capture polynomial time](https://github.com/openai/math/blob/main/preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/paper.pdf) | 未能刻画多项式时间 |
| 243 | [Witnessed symmetric choice is strictly stronger than choiceless polynomial time with counting](https://github.com/openai/math/blob/main/preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/paper.pdf) | 有见证的对称选择 |
| 244 | [The Partition Principle does not imply Choice](https://github.com/openai/math/blob/main/preprints/The-Partition-Principle-does-not-imply-Choice-September-24-2026/partition-principle-without-choice.pdf) | 划分原理不蕴含选择 |
| 245 | [Weak and strong normalization in pure type systems](https://github.com/openai/math/blob/main/preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/paper.pdf) | 纯类型系统中的弱与强正规化 |
| 246 | [A Modulus Proof of Cannon's Conjecture](https://github.com/openai/math/blob/main/preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/paper.pdf) | Cannon 猜想的一个模证明 |
| 247 | [An infinite finitely presented residually finite 2-group](https://github.com/openai/math/blob/main/preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/residually-finite-torsion.pdf) | 无限有限表示剩余有限 2-群 |
| 247 | [An infinite finitely presented periodic group](https://github.com/openai/math/blob/main/preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf) | 无限有限表示周期群 |
| 248 | [Thompson's group F is nonamenable](https://github.com/openai/math/blob/main/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf) | Thompson 群 $F$ 非可均 |
| 249 | [A finitely generated counterexample to the Eilenberg–Ganea conjecture](https://github.com/openai/math/blob/main/preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/paper.pdf) | Eilenberg–Ganea 猜想的有限生成反例 |
| 250 | [Finite algebraic envelopes and the Boone–Higman conjecture](https://github.com/openai/math/blob/main/preprints/Finite-algebraic-envelopes-and-the-Boone-Higman-conjecture-September-23-2026/paper.pdf) | 有限代数包络 |
| 250 | [Simple F∞ overgroups of groups with decidable word problem](https://github.com/openai/math/blob/main/preprints/Simple-F-infinity-overgroups-of-groups-with-decidable-word-problem-September-23-2026/paper.pdf) | 单 $F_\infty$ 超群 |
| 250 | [A universal group of type F∞](https://github.com/openai/math/blob/main/preprints/A-universal-group-of-type-F-infinity-September-23-2026/paper.pdf) | 通用 $F_\infty$ 群 |
| 251 | [Unitarizability implies amenability for discrete groups](https://github.com/openai/math/blob/main/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf) | 可酉化蕴含可均性 |
| 251 | [Strong Ulam Stability Characterizes Amenability](https://github.com/openai/math/blob/main/preprints/Strong-Ulam-Stability-Characterizes-Amenability-October-5-2026/strong-ulam-stability.pdf) | 强 Ulam 稳定性刻画可均性 |
| 252 | [A torsion-free hyperbolic group that is not residually finite](https://github.com/openai/math/blob/main/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/paper.pdf) | 非剩余有限的无挠双曲群 |
| 253 | [An infinite finitely presented simple amenable group](https://github.com/openai/math/blob/main/preprints/An-Infinite-Finitely-Presented-Simple-Amenable-Group-September-23-2026/paper.pdf) | 无限有限表示单可均群 |
| 254 | [Harmonic heights and the Artin K(pi,1) conjecture](https://github.com/openai/math/blob/main/preprints/Harmonic-heights-and-the-Artin-K-pi-1-conjecture-September-23-2026/paper.pdf) | 调和高度与 Artin $K(\pi,1)$ 猜想 |
| 254 | [An Artin group with no geometric CAT(0) action](https://github.com/openai/math/blob/main/preprints/An-Artin-group-with-no-geometric-CAT-0-action-September-23-2026/paper.pdf) | 无几何 CAT(0) 作用 |
| 254 | [Parabolic intersections in Artin groups](https://github.com/openai/math/blob/main/preprints/Parabolic-intersections-in-Artin-groups-September-23-2026/paper.pdf) | 抛物交 |
| 255 | [Quasi-isometric recognition of virtually polycyclic groups](https://github.com/openai/math/blob/main/preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/paper.pdf) | 虚拟多循环群的拟等距识别 |
| 256 | [Nonsingular systems of equations over arbitrary groups](https://github.com/openai/math/blob/main/preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/nonsingular-systems-over-arbitrary-groups.pdf) | 任意群上的非奇异方程组 |
| 256 | [The Kervaire theorem for groups](https://github.com/openai/math/blob/main/preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/The-Kervaire-Theorem-for-Groups-September-24-2026.pdf) | 群的 Kervaire 定理 |
| 257 | [A hyperbolic group with no geometric CAT(0) action](https://github.com/openai/math/blob/main/preprints/A-hyperbolic-group-with-no-geometric-CAT0-action-September-25-2026/paper.pdf) | 无几何 CAT(0) 作用的双曲群 |
| 258 | [Baumslag-Solitar-free one-relator groups are hyperbolic](https://github.com/openai/math/blob/main/preprints/Baumslag-Solitar-free-one-relator-groups-are-hyperbolic-September-25-2026/paper.pdf) | 无 Baumslag–Solitar 的单关系群 |
| 258 | [Virtual compact specialness of hyperbolic one-relator groups](https://github.com/openai/math/blob/main/preprints/Virtual-compact-specialness-of-hyperbolic-one-relator-groups-September-25-2026/paper.pdf) | 虚拟紧特殊性 |
| 259 | [A group without fixed price](https://github.com/openai/math/blob/main/preprints/A-group-without-fixed-price-October-5-2026/unequal-costs-rank-100-amalgam.pdf) | 无固定价格的群 |

### 8. 概率与数理物理（54 族 / 164 篇）

| 族 | 英文标题 | 中文标题 |
| --- | --- | --- |
| 211 | [Random Walks on Critical FK–Ising Maps and Liouville Brownian Motion](https://github.com/openai/math/blob/main/preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/fk-ising-walk-limit.pdf) | 临界 FK–Ising 映射上的随机游走与 Liouville 布朗运动 |
| 211 | [Spectral convergence for critical FK–Ising planar maps](https://github.com/openai/math/blob/main/preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf) | 临界 FK–Ising 平面映射的谱收敛 |
| 211 | [A Linear Clock for Random Walk on Tree-Weighted Planar Maps](https://github.com/openai/math/blob/main/preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/linear-clock-random-walk-tree-weighted-planar-maps.pdf) | 树加权平面映射上随机游走的线性钟 |
| 211 | [Canonical conformal limits of subcritical FK planar maps](https://github.com/openai/math/blob/main/preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/main.pdf) | 亚临界共形极限 |
| 211 | [The critical Liouville quantum sphere and geometric limits of FK maps at q=4](https://github.com/openai/math/blob/main/preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/main.pdf) | $q=4$ 处的临界球 |
| 211 | [Metric-measure limits of subcritical FK and spanning-tree planar maps](https://github.com/openai/math/blob/main/preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/main.pdf) | FK 与生成树的度量-测度极限 |
| 211 | [Brownian continuum random tree limits of finite Fortuin–Kasteleyn maps above four](https://github.com/openai/math/blob/main/preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/main.pdf) | $q>4$ 的 Brownian CRT 极限 |
| 212 | [No bigeodesics in planar first-passage percolation](https://github.com/openai/math/blob/main/preprints/No-bigeodesics-in-planar-first-passage-percolation-September-24-2026/main.pdf) | 无大测地线 |
| 212 | [Strict convexity and differentiability of the planar exponential first-passage limit shape](https://github.com/openai/math/blob/main/preprints/Strict-convexity-and-differentiability-of-the-planar-exponential-first-passage-limit-shape-September-24-2026/main.pdf) | 严格凸性与可微性 |
| 213 | [Critical bond and site percolation on the cubic lattice](https://github.com/openai/math/blob/main/preprints/Critical-bond-and-site-percolation-on-the-cubic-lattice-September-24-2026/paper.pdf) | 立方格的键与点渗流 |
| 213 | [No percolation at criticality on quasi-transitive graphs](https://github.com/openai/math/blob/main/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/paper.pdf) | 临界处的拟传递图 |
| 214 | [Nonuniqueness of percolation on nonamenable quasi-transitive graphs](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf) | 非可均拟传递图上渗流的非唯一性 |
| 215 | [The canonical massive continuum limit of the two-dimensional O(3) model](https://github.com/openai/math/blob/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf) | $O(3)$ 有质量连续极限 |
| 215 | [An Isolated Particle Pole for the Two-Dimensional O(3) Spin Field](https://github.com/openai/math/blob/main/preprints/An-Isolated-Particle-Pole-for-the-Two-Dimensional-O3-Spin-Field-October-4-2026/o3-particle-pole.pdf) | $O(3)$ 孤立粒子极点 |
| 215 | [Exact mass asymptotics for the two-dimensional O(4) lattice model](https://github.com/openai/math/blob/main/preprints/Exact-mass-asymptotics-for-the-two-dimensional-O4-lattice-model-October-5-2026/exact-mass-o4.pdf) | 二维 $O(4)$ 格点模型的精确质量渐近 |
| 215 | [Sharp mass bounds for the two-dimensional O(4) model](https://github.com/openai/math/blob/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf) | $O(4)$ 质量界 |
| 215 | [Exponential decay in two-dimensional classical O(n) models](https://github.com/openai/math/blob/main/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf) | $O(n)$ 指数衰减 |
| 216 | [The critical logarithmic correction for the planar XY model](https://github.com/openai/math/blob/main/preprints/The-critical-logarithmic-correction-for-the-planar-XY-model-October-5-2026/paper.pdf) | 平面 XY 模型的临界对数修正 |
| 216 | [Critical Center Magnetization in the Planar XY Model](https://github.com/openai/math/blob/main/preprints/Critical-Center-Magnetization-in-the-Planar-XY-Model-October-5-2026/paper.pdf) | 平面 XY 模型的临界中心磁化 |
| 216 | [The Critical Spin Field of the Planar XY Model](https://github.com/openai/math/blob/main/preprints/The-Critical-Spin-Field-of-the-Planar-XY-Model-October-5-2026/paper.pdf) | 平面 XY 模型的临界自旋场 |
| 216 | [Essential Singularity of the Correlation Length in the Planar XY Model](https://github.com/openai/math/blob/main/preprints/Essential-Singularity-of-the-Correlation-Length-in-the-Planar-XY-Model-October-5-2026/paper.pdf) | 平面 XY 模型中关联长度的本质奇点 |
| 216 | [The critical correlation exponent of the planar XY model](https://github.com/openai/math/blob/main/preprints/The-critical-correlation-exponent-of-the-planar-XY-model-September-24-2026/paper.pdf) | 临界 XY 相关指数 |
| 216 | [BKT universality for height and planar spin fields](https://github.com/openai/math/blob/main/preprints/BKT-universality-for-height-and-planar-spin-fields-September-24-2026/paper.pdf) | 高度与自旋场的普适性 |
| 217 | [The low-temperature Sherrington–Kirkpatrick free-energy limiting law](https://github.com/openai/math/blob/main/preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026.pdf) | 自由能极限律 |
| 217 | [The low-temperature Sherrington–Kirkpatrick fluctuation scale](https://github.com/openai/math/blob/main/preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf) | 涨落尺度 |
| 218 | [Quenched SLE₃ limits for general weak random-bond Ising models](https://github.com/openai/math/blob/main/preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/general-weak-random-bond-ising.pdf) | 一般弱随机键 Ising 模型的淬火 SLE3 极限 |
| 218 | [Quenched SLE₃ Universality for the Weak Random-Bond Ising Model](https://github.com/openai/math/blob/main/preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf) | 弱随机键 Ising 模型的淬火 SLE3 普适性 |
| 218 | [Logarithmic Relative Fluctuations in the Weakly Disordered Planar Ising Model](https://github.com/openai/math/blob/main/preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/critical-relative-second-moment-weak-random-bond-ising.pdf) | 弱无序平面 Ising 模型的对数相对涨落 |
| 218 | [Conformal universality of bulk Ising correlations under weak interactions](https://github.com/openai/math/blob/main/preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/paper.pdf) | 体相关普适性 |
| 218 | [SLE3 universality for weak finite-range Ising interactions](https://github.com/openai/math/blob/main/preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/paper.pdf) | SLE3 普适性 |
| 218 | [Buffered comparison and stopping-band resolution in critical Ising](https://github.com/openai/math/blob/main/preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf) | 停带分解 |
| 219 | [Fixed-energy universality for weak Anderson disorder on random regular graphs](https://github.com/openai/math/blob/main/preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/fixed-energy-universality-weak-anderson-disorder-random-regular-graphs.pdf) | 随机正则图上弱 Anderson 无序的定能量普适性 |
| 219 | [GOE bulk universality for fixed-degree random regular graphs](https://github.com/openai/math/blob/main/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/paper.pdf) | 固定度数随机正则图的 GOE 体普适性 |
| 220 | [A directional zero–one law for finite-range-dependent random environments](https://github.com/openai/math/blob/main/preprints/A-directional-zero-one-law-for-finite-range-dependent-random-environments-October-5-2026/directional-zero-one-finite-range.pdf) | 有限程依赖随机环境的方向零一律 |
| 220 | [A directional zero–one law under strict ellipticity](https://github.com/openai/math/blob/main/preprints/A-directional-zero-one-law-under-strict-ellipticity-September-23-2026/paper.pdf) | 严格椭圆零一律 |
| 220 | [Directional transience implies ballisticity](https://github.com/openai/math/blob/main/preprints/Directional-transience-implies-ballisticity-September-23-2026/paper.pdf) | 方向瞬变蕴含 ballisticity |
| 221 | [The Mézard–Parisi formula for diluted spin glasses](https://github.com/openai/math/blob/main/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/paper.pdf) | 稀释自旋玻璃的 Mézard–Parisi 公式 |
| 222 | [The free energy of the Ising random perceptron](https://github.com/openai/math/blob/main/preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/The-free-energy-of-the-Ising-random-perceptron-September-24-2026.pdf) | Ising perceptron 自由能 |
| 222 | [Microscopic jamming in the negative spherical perceptron](https://github.com/openai/math/blob/main/preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026.pdf) | 负间隔球面 perceptron 的 jamming |
| 222 | [The spherical perceptron with bi-orthogonally invariant disorder](https://github.com/openai/math/blob/main/preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026.pdf) | 双正交不变无序 |
| 222 | [The free energy of the spherical random perceptron](https://github.com/openai/math/blob/main/preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/The-free-energy-of-the-spherical-random-perceptron-September-24-2026.pdf) | 球面 perceptron 自由能 |
| 223 | [Square-lattice FK interfaces and nested loops for 1 &lt;= q &lt; 4](https://github.com/openai/math/blob/main/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf) | FK 界面与嵌套回路，$1\le q<4$ |
| 223 | [Self-dual random-cluster interfaces below one](https://github.com/openai/math/blob/main/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf) | 自对偶界面，$q<1$ |
| 223 | [Quenched SLE Universality for Weakly Disordered FK–Ising Interfaces](https://github.com/openai/math/blob/main/preprints/Quenched-SLE-Universality-for-Weakly-Disordered-FK-Ising-Interfaces-October-5-2026/quenched-fk-ising.pdf) | 弱无序 FK–Ising 界面的淬火 SLE 普适性 |
| 223 | [Thermal FK–Ising interfaces and massive SLE](https://github.com/openai/math/blob/main/preprints/Thermal-FK-Ising-interfaces-and-massive-SLE-October-5-2026/paper.pdf) | 热 FK–Ising 界面与有质量 SLE |
| 223 | [Natural Occupation Measures for Critical Square-Lattice FK Interfaces](https://github.com/openai/math/blob/main/preprints/Natural-Occupation-Measures-for-Critical-Square-Lattice-FK-Interfaces-October-5-2026/natural-occupation-measures-critical-square-lattice-fk-interfaces.pdf) | 临界方格 FK 界面的自然占位测度 |
| 223 | [Conformal Limits of Critical Square-Lattice Random-Cluster Interfaces](https://github.com/openai/math/blob/main/preprints/Conformal-Limits-of-Critical-Square-Lattice-Random-Cluster-Interfaces-October-5-2026/paper.pdf) | 临界方格随机簇界面的共形极限 |
| 224 | [From critical crossings to quenched near-critical universality in Voronoi percolation](https://github.com/openai/math/blob/main/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/critical-crossings-quenched-near-critical-universality-voronoi-percolation.pdf) | 从临界穿越到 Voronoi 渗流的淬火近临界普适性 |
| 224 | [A Pivotal Amplitude for Voronoi Percolation from Cardy's Formula](https://github.com/openai/math/blob/main/preprints/A-Pivotal-Amplitude-for-Voronoi-Percolation-from-Cardys-Formula-October-5-2026/voronoi-pivotal-amplitude.pdf) | 由 Cardy 公式得到的 Voronoi 渗流枢轴幅度 |
| 224 | [Cardy's formula for critical Poisson–Voronoi percolation](https://github.com/openai/math/blob/main/preprints/Cardys-formula-for-critical-Poisson-Voronoi-percolation-September-23-2026/paper.pdf) | 临界 Poisson–Voronoi 渗流的 Cardy 公式 |
| 225 | [The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)](https://github.com/openai/math/blob/main/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf) | 方差乘子为 $1/\arcsin(c/2)$ 的平衡六顶点模型的 GFF 极限 |
| 226 | [The curve scaling limit of half-plane double dimers](https://github.com/openai/math/blob/main/preprints/The-curve-scaling-limit-of-half-plane-double-dimers-September-23-2026/paper.pdf) | 半平面双二聚体的曲线标度极限 |
| 227 | [Universality of critical quench autocorrelations in the Sherrington–Kirkpatrick model](https://github.com/openai/math/blob/main/preprints/Universality-of-critical-quench-autocorrelations-in-the-Sherrington-Kirkpatrick-model-October-5-2026/main.pdf) | SK 模型临界淬火自相关的普适性 |
| 227 | [Functional universality of critical SK autocorrelations](https://github.com/openai/math/blob/main/preprints/Functional-universality-of-critical-SK-autocorrelations-October-5-2026/critical-sk-autocorrelations.pdf) | 临界 SK 自相关的函数普适性 |
| 227 | [A spectral gap throughout the high-temperature Sherrington–Kirkpatrick phase](https://github.com/openai/math/blob/main/preprints/A-spectral-gap-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026/main.pdf) | 高温谱隙 |
| 227 | [Cutoff throughout the high-temperature Sherrington–Kirkpatrick phase](https://github.com/openai/math/blob/main/preprints/Cutoff-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026/paper.pdf) | 高温 cutoff |
| 227 | [Critical slowing down in the Sherrington–Kirkpatrick model](https://github.com/openai/math/blob/main/preprints/Critical-slowing-down-in-the-Sherrington-Kirkpatrick-model-September-24-2026/paper.pdf) | 临界慢化 |
| 227 | [Stretched-exponential barriers for typical SK initial states](https://github.com/openai/math/blob/main/preprints/Stretched-exponential-barriers-for-typical-SK-initial-states-September-24-2026/paper.pdf) | 典型起点的拉伸指数障碍 |
| 227 | [A typical-start upper bound for low-temperature SK Glauber dynamics](https://github.com/openai/math/blob/main/preprints/A-typical-start-upper-bound-for-low-temperature-SK-Glauber-dynamics-September-24-2026/paper.pdf) | 低温典型起点上界 |
| 227 | [Critical mixing in the Sherrington–Kirkpatrick model](https://github.com/openai/math/blob/main/preprints/Critical-mixing-in-the-Sherrington-Kirkpatrick-model-September-25-2026/paper.pdf) | 临界混合 |
| 228 | [A continuum temperature singularity for a radial pair potential](https://github.com/openai/math/blob/main/preprints/A-continuum-temperature-singularity-for-a-radial-pair-potential-September-24-2026/paper.pdf) | 温度奇点 |
| 228 | [A radial continuum phase transition with algebraic decay](https://github.com/openai/math/blob/main/preprints/A-radial-continuum-phase-transition-with-algebraic-decay-September-24-2026/paper.pdf) | 代数衰减相变 |
| 229 | [The Reconstruction Threshold for the Ferromagnetic Four-State Potts Model](https://github.com/openai/math/blob/main/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/four-state-potts.pdf) | 铁磁四态 Potts 模型的重构阈值 |
| 229 | [A Capacity Criterion for Four-State Potts Reconstruction on Trees](https://github.com/openai/math/blob/main/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/four-state-capacity.pdf) | 树上四态 Potts 重构的容量判据 |
| 229 | [The exact reconstruction threshold for the three-state symmetric channel](https://github.com/openai/math/blob/main/preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/paper.pdf) | 三态对称信道的精确重构阈值 |
| 230 | [An exact Hausdorff gauge for SLE](https://github.com/openai/math/blob/main/preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/An-exact-Hausdorff-gauge-for-SLE-September-25-2026.pdf) | 精确 Hausdorff 规范 |
| 230 | [An explicit exact Hausdorff gauge for SLE](https://github.com/openai/math/blob/main/preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026.pdf) | 显式精确 Hausdorff 规范 |
| 231 | [The free uniform spanning forest is a factor of IID](https://github.com/openai/math/blob/main/preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026.pdf) | 自由一致生成森林是 IID 的因子 |
| 232 | [Gaussian free-field limits of weighted integer Lipschitz heights](https://github.com/openai/math/blob/main/preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/paper.pdf) | 加权整值高度 |
| 232 | [The Gaussian free field limit of integer Lipschitz heights with two-arc boundary data](https://github.com/openai/math/blob/main/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/paper.pdf) | 双弧边界的整值高度 |
| 232 | [Uniform real Lipschitz surfaces on the triangular lattice](https://github.com/openai/math/blob/main/preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/paper.pdf) | 均匀实值 Lipschitz 曲面 |
| 233 | [The joint scaling limit of critical Ashkin-Teller currents](https://github.com/openai/math/blob/main/preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-October-6-2026/main.pdf) | 临界 Ashkin–Teller 流的联合标度极限 |
| 234 | [All-temperature pressure for orthogonally invariant Ising spin glasses](https://github.com/openai/math/blob/main/preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/paper.pdf) | 正交不变 Ising 自旋玻璃的全温度压力 |
| 235 | [A Limiting Satisfiability Threshold for Every Fixed Clause Size](https://github.com/openai/math/blob/main/preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/article.pdf) | 固定子句大小的极限阈值 |
| 235 | [Linear Variance of the Random 3-SAT Hitting Time](https://github.com/openai/math/blob/main/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/linear-variance-of-the-random-3-sat-hitting-time.pdf) | 随机 3-SAT 命中时间的线性方差 |
| 235 | [Variance of the Random k-SAT Hitting Time](https://github.com/openai/math/blob/main/preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/article.pdf) | 随机 $k$-SAT 命中时间方差 |
| 235 | [Computing the Random 3-SAT Threshold](https://github.com/openai/math/blob/main/preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/article.pdf) | 计算随机 3-SAT 阈值 |
| 236 | [The sharp factor-of-IID threshold for the free Ising model on regular trees](https://github.com/openai/math/blob/main/preprints/The-sharp-factor-of-IID-threshold-for-the-free-Ising-model-on-regular-trees-September-26-2026/article.pdf) | 正则树上自由 Ising 模型的尖锐 factor-of-IID 阈值 |
| 237 | [Radial transfer estimates and polygon length laws for honeycomb walks](https://github.com/openai/math/blob/main/preprints/Radial-transfer-estimates-and-polygon-length-laws-for-honeycomb-walks-September-26-2026/main.pdf) | 径向转移与多边形长度律 |
| 237 | [Critical honeycomb chords with prescribed boundary endpoints](https://github.com/openai/math/blob/main/preprints/Critical-honeycomb-chords-with-prescribed-boundary-endpoints-September-26-2026/main.pdf) | 指定边界端点的弦 |
| 237 | [Cylinder loop weights and planar nesting](https://github.com/openai/math/blob/main/preprints/Cylinder-loop-weights-and-planar-nesting-September-26-2026/main.pdf) | 柱面回路权与平面嵌套 |
| 237 | [Mass and covering exponents for fixed-length honeycomb walks](https://github.com/openai/math/blob/main/preprints/Mass-and-covering-exponents-for-fixed-length-honeycomb-walks-September-26-2026/main.pdf) | 固定长度行走的质量与覆盖指数 |
| 237 | [Signed cylinder propagation and marked polygons on the honeycomb lattice](https://github.com/openai/math/blob/main/preprints/Signed-cylinder-propagation-and-marked-polygons-on-the-honeycomb-lattice-September-26-2026/main.pdf) | 带符号柱面传播 |
| 237 | [Cylinder amplitudes and logarithmic bridge-length windows on the honeycomb lattice](https://github.com/openai/math/blob/main/preprints/Cylinder-amplitudes-and-logarithmic-bridge-length-windows-on-the-honeycomb-lattice-September-26-2026/main.pdf) | 对数桥长窗口 |
| 237 | [Marked polygon correlations and one-arc bounds](https://github.com/openai/math/blob/main/preprints/Marked-polygon-correlations-and-one-arc-bounds-September-26-2026/main.pdf) | 带标记多边形与单弧界 |
| 237 | [Disk transfer representations and confined bridge mass](https://github.com/openai/math/blob/main/preprints/Disk-transfer-representations-and-confined-bridge-mass-September-26-2026/main.pdf) | 圆盘转移与受限桥质量 |
| 237 | [Polynomial vacuum representations and bridge mass for honeycomb walks](https://github.com/openai/math/blob/main/preprints/Polynomial-vacuum-representations-and-bridge-mass-for-honeycomb-walks-September-26-2026/main.pdf) | 多项式真空表示 |
| 237 | [Renewal and changes of law for critical honeycomb walks](https://github.com/openai/math/blob/main/preprints/Renewal-and-changes-of-law-for-critical-honeycomb-walks-September-26-2026/main.pdf) | 更新与变律 |
| 237 | [Critical strip-crossing mass on the honeycomb lattice](https://github.com/openai/math/blob/main/preprints/Critical-strip-crossing-mass-on-the-honeycomb-lattice-September-26-2026/main.pdf) | 临界跨带质量 |
| 237 | [Uniform marked-polygon estimates and sharp finite bridge moments](https://github.com/openai/math/blob/main/preprints/Uniform-marked-polygon-estimates-and-sharp-finite-bridge-moments-September-26-2026/main.pdf) | 有限桥矩 |
| 237 | [Cap-selected amplitudes and triangle chords for honeycomb walks](https://github.com/openai/math/blob/main/preprints/Cap-selected-amplitudes-and-triangle-chords-for-honeycomb-walks-September-26-2026/main.pdf) | 帽选幅度与三角弦 |
| 238 | [Optimal-order mixing of the Thorp shuffle](https://github.com/openai/math/blob/main/preprints/Optimal-order-mixing-of-the-Thorp-shuffle-September-26-2026/paper.pdf) | Thorp shuffle 的最优阶混合 |
| 238 | [Random coordinate frames and partial permutation laws](https://github.com/openai/math/blob/main/preprints/Random-coordinate-frames-and-partial-permutation-laws-September-26-2026/main.pdf) | 随机坐标框架 |
| 238 | [From partial permutation information to Fourier bounds](https://github.com/openai/math/blob/main/preprints/From-partial-permutation-information-to-Fourier-bounds-September-26-2026/main.pdf) | 部分信息傅里叶界 |
| 238 | [Conditional information under deterministic coordinate sweeps](https://github.com/openai/math/blob/main/preprints/Conditional-information-under-deterministic-coordinate-sweeps-September-26-2026/main.pdf) | 确定扫描信息 |
| 238 | [Conditional permutations in a revealed switching environment](https://github.com/openai/math/blob/main/preprints/Conditional-permutations-in-a-revealed-switching-environment-September-26-2026/paper.pdf) | 揭示切换的排列 |
| 238 | [Routing densities and representation contraction for Thorp sweeps](https://github.com/openai/math/blob/main/preprints/Routing-densities-and-representation-contraction-for-Thorp-sweeps-September-26-2026/paper.pdf) | 路由与表示收缩 |
| 238 | [Row–column symmetry and contraction of coordinate sweeps](https://github.com/openai/math/blob/main/preprints/Row-column-symmetry-and-contraction-of-coordinate-sweeps-September-26-2026/paper.pdf) | 行列对称与扫描收缩 |
| 238 | [Random-subspace tests and trace smoothing for coordinate sweeps](https://github.com/openai/math/blob/main/preprints/Random-subspace-tests-and-trace-smoothing-for-coordinate-sweeps-September-26-2026/paper.pdf) | 随机子空间检验与迹平滑 |
| 238 | [Compatibility entropy and the spectrum of a Thorp sweep](https://github.com/openai/math/blob/main/preprints/Compatibility-entropy-and-the-spectrum-of-a-Thorp-sweep-September-26-2026/paper.pdf) | 相容熵与谱 |
| 238 | [Signed tensor densities and diagram budgets for the Thorp shuffle](https://github.com/openai/math/blob/main/preprints/Signed-tensor-densities-and-diagram-budgets-for-coordinate-sweeps-September-26-2026/paper.pdf) | 带符号张量密度与图预算 |
| 238 | [Conditional coordinate sweeps and analytic transfer](https://github.com/openai/math/blob/main/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026/main.pdf) | 条件扫描与解析转移 |
| 238 | [A strict four-row permanent inequality and permutation moments](https://github.com/openai/math/blob/main/preprints/A-strict-four-row-permanent-inequality-and-permutation-moments-September-26-2026/main.pdf) | 严格四行永久式不等式 |
| 239 | [The sharp exponential rate of singularity for symmetric Bernoulli matrices](https://github.com/openai/math/blob/main/preprints/The-sharp-exponential-rate-of-singularity-for-symmetric-Bernoulli-matrices-October-3-2026/symmetric-bernoulli-singularity.pdf) | 对称 Bernoulli 矩阵的尖锐指数奇异速率 |
| 239 | [The sharp singularity rate for biased symmetric sign matrices](https://github.com/openai/math/blob/main/preprints/The-sharp-singularity-rate-for-biased-symmetric-sign-matrices-October-4-2026/biased-symmetric-sign-singularity.pdf) | 偏置对称符号矩阵的尖锐奇异速率 |
| 260 | [The spacetime Penrose inequality with charge and original-data rigidity](https://github.com/openai/math/blob/main/preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/paper.pdf) | 三维带电不等式 |
| 260 | [A Charged Reduction of the Spacetime Penrose Inequality in Spatial Dimensions at Least Four](https://github.com/openai/math/blob/main/preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/paper.pdf) | 高维带电归约 |
| 260 | [Spacetime Penrose inequalities: enclosing area, charge, and rigidity](https://github.com/openai/math/blob/main/preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/paper.pdf) | 包围面积、电荷与刚性 |
| 260 | [The Kerr–Newman Penrose Inequality for Axisymmetric Electrovacuum Exteriors](https://github.com/openai/math/blob/main/preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/paper.pdf) | Kerr–Newman 不等式 |
| 260 | [Electromagnetic tails and the Kerr–Newman Penrose inequality](https://github.com/openai/math/blob/main/preprints/Electromagnetic-tails-and-the-Kerr-Newman-Penrose-inequality-October-5-2026/paper.pdf) | 电磁尾部与 Kerr–Newman Penrose 不等式 |
| 260 | [The nonmaximal anti-de Sitter Penrose Inequality and original-data rigidity](https://github.com/openai/math/blob/main/preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/paper.pdf) | 非极大反 de Sitter 不等式 |
| 260 | [The Penrose inequality for maximal asymptotically hyperbolic initial data](https://github.com/openai/math/blob/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf) | 极大渐近双曲不等式 |
| 260 | [A local Penrose inequality for conformal perturbations of Schwarzschild–anti-de Sitter data](https://github.com/openai/math/blob/main/preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/paper.pdf) | 局部 Schwarzschild–反 de Sitter 不等式 |
| 260 | [The spacetime Penrose inequality and enclosing area](https://github.com/openai/math/blob/main/preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf) | 时空 Penrose 不等式与包围面积 |
| 260 | [Conformal flow and the Riemannian Penrose inequality with minimizing frontiers](https://github.com/openai/math/blob/main/preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/paper.pdf) | 共形流与极小前沿的 Riemann 型 Penrose 不等式 |
| 260 | [Equality and rigidity in the spacetime Penrose inequality](https://github.com/openai/math/blob/main/preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf) | 时空 Penrose 不等式中的等号与刚性 |
| 260 | [Boundary graph deformations for the spacetime Penrose inequality](https://github.com/openai/math/blob/main/preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf) | 时空 Penrose 不等式的边界图变形 |
| 260 | [Area-controlled end replacement and the Bondi Penrose inequality in the CKS class](https://github.com/openai/math/blob/main/preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/paper.pdf) | CKS 类中 Bondi Penrose 不等式的面积控制端点替换 |
| 261 | [Absolutely Continuous Spectrum for Weak-Disorder Anderson Models in Dimensions at Least Three](https://github.com/openai/math/blob/main/preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/paper.pdf) | 绝对连续谱 |
| 261 | [Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder](https://github.com/openai/math/blob/main/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/paper.pdf) | 纯点谱 |
| 262 | [Equality cases in the sharp one-dimensional matrix Lieb–Thirring inequality](https://github.com/openai/math/blob/main/preprints/Equality-cases-in-the-sharp-one-dimensional-matrix-Lieb-Thirring-inequality-October-5-2026/sharp-one-dimensional-lieb-thirring-inequalities-matrix-potentials.pdf) | 尖锐一维矩阵 Lieb–Thirring 不等式的等号情形 |
| 262 | [Sharp one-dimensional Lieb–Thirring inequalities for matrix potentials](https://github.com/openai/math/blob/main/preprints/Sharp-one-dimensional-Lieb-Thirring-inequalities-for-matrix-potentials-October-5-2026/sharp-matrix-lieb-thirring.pdf) | 矩阵位势的尖锐一维 Lieb–Thirring 不等式 |
| 262 | [Sharp one-dimensional Lieb–Thirring constants](https://github.com/openai/math/blob/main/preprints/Sharp-One-Dimensional-Lieb-Thirring-Constants-September-23-2026/paper.pdf) | 尖锐一维 Lieb–Thirring 常数 |
| 263 | [Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms](https://github.com/openai/math/blob/main/preprints/Uniform-excess-charge-for-Coulomb-molecules-and-the-outer-radius-of-neutral-atoms-September-24-2026/paper.pdf) | 一致过剩电荷与外半径 |
| 263 | [Generalized ionization energies for full Coulomb atoms](https://github.com/openai/math/blob/main/preprints/Generalized-ionization-energies-for-full-Coulomb-atoms-September-24-2026/paper.pdf) | 广义电离能 |
| 263 | [Generalized outer-electron radii of neutral Coulomb atoms](https://github.com/openai/math/blob/main/preprints/Generalized-outer-electron-radii-of-neutral-Coulomb-atoms-September-24-2026/paper.pdf) | 广义外层电子半径 |
| 264 | [Generic Future Inextendibility with Square-Integrable Connection Near a Fixed Kerr Spacetime](https://github.com/openai/math/blob/main/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026/paper.pdf) | 未来不可延伸性与 $L^2$ 联络 |
| 264 | [Generic C1 Future Inextendibility Near Rotating Subextremal Kerr Spacetimes](https://github.com/openai/math/blob/main/preprints/Generic-C1-Future-Inextendibility-Near-Rotating-Subextremal-Kerr-Spacetimes-September-23-2026/paper.pdf) | $C^1$ 未来不可延伸性 |
| 264 | [Quantitative Near-Kerr Evolution and Generic C2 Future Inextendibility](https://github.com/openai/math/blob/main/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026/paper.pdf) | $C^2$ 未来不可延伸性 |
| 265 | [A two-dimensional area law from a global spectral gap](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf) | 二维面积律 |
| 265 | [Polynomial PEPS approximation of gapped square-grid ground states](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf) | 多项式 PEPS 逼近 |
| 266 | [The maximum number of mutually unbiased bases in dimension six](https://github.com/openai/math/blob/main/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf) | 六维中相互无偏基的最大数目 |
| 266 | [Exact Fourier certificates for complex Hadamard matrices of order six](https://github.com/openai/math/blob/main/preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026.pdf) | 精确傅里叶证书 |
| 267 | [Bose–Einstein condensation at positive temperature in the dilute hard-sphere gas](https://github.com/openai/math/blob/main/preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/positive-temperature-hard-spheres.pdf) | 稀薄硬球气体中的正温 BEC |
| 267 | [Quantum Depletion and Momentum Distribution in the Dilute Hard-Sphere Bose Gas](https://github.com/openai/math/blob/main/preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/Quantum-Depletion-in-the-Dilute-Hard-Sphere-Bose-Gas.pdf) | 稀薄硬球 Bose 气体中的量子耗尽与动量分布 |
| 267 | [Quantum Depletion for Fixed Bounded Repulsive Potentials](https://github.com/openai/math/blob/main/preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/fixed-repulsion-quantum-depletion.pdf) | 固定有界排斥位势的量子耗尽 |
| 267 | [A density-uniform condensate bound for dilute Bose gases](https://github.com/openai/math/blob/main/preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/paper.pdf) | 稀薄 Bose 气体的密度一致凝聚界 |
| 267 | [Ground-state condensation in the dilute hard-sphere gas](https://github.com/openai/math/blob/main/preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/paper.pdf) | 稀薄硬球气体的基态凝聚 |
| 268 | [The periodic spin-one Haldane gap](https://github.com/openai/math/blob/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf) | 周期 Haldane 间隙 |
| 268 | [A boundary-field gap for the spin-one Heisenberg chain](https://github.com/openai/math/blob/main/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026/paper.pdf) | 边界场间隙 |
| 269 | [Uniform Stability of the Spherical Laughlin Gap](https://github.com/openai/math/blob/main/preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/uniform-stability-spherical-laughlin-gap.pdf) | 球形 Laughlin 间隙的一致稳定性 |
| 269 | [A Fock-space inequality and the Laughlin spectral gap](https://github.com/openai/math/blob/main/preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026.pdf) | Fock 空间不等式与 Laughlin 谱隙 |
| 270 | [The unique threshold bound state of the SU(N) BFSS model](https://github.com/openai/math/blob/main/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf) | $\mathrm{SU}(N)$ BFSS 模型的唯一阈值束缚态 |
| 270 | [Positive eigenvalues of the relative SU(2) BFSS Hamiltonian](https://github.com/openai/math/blob/main/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf) | 相对 $\mathrm{SU}(2)$ BFSS Hamilton 量的正本征值 |
| 271 | [Bloch's Law for Finite-Range Heisenberg Ferromagnets in Three Dimensions](https://github.com/openai/math/blob/main/preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/bloch-law-heisenberg.pdf) | 三维有限程 Heisenberg 铁磁体的 Bloch 定律 |
| 271 | [The first lattice correction to Bloch's law](https://github.com/openai/math/blob/main/preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/first-lattice-correction-bloch-law.pdf) | Bloch 定律的第一格点修正 |
| 271 | [The spherical magnetization law for the three-dimensional quantum Heisenberg ferromagnet](https://github.com/openai/math/blob/main/preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/spherical-magnetization.pdf) | 三维量子 Heisenberg 铁磁体的球面磁化律 |
| 271 | [Spontaneous magnetization in the quantum Heisenberg ferromagnet](https://github.com/openai/math/blob/main/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf) | 量子 Heisenberg 铁磁体中的自发磁化 |
| 272 | [Entanglement with zero distillable secret key in local dimension ten](https://github.com/openai/math/blob/main/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/paper.pdf) | 局部维数十中零可蒸馏密钥的纠缠 |
| 273 | [The entropy photon-number inequality](https://github.com/openai/math/blob/main/preprints/The-entropy-photon-number-inequality-September-24-2026/paper.pdf) | 熵光子数不等式 |
| 274 | [Product-projection localization and the QAC0 parity lower bound](https://github.com/openai/math/blob/main/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf) | 积投影局域化 |
| 274 | [Regular trajectories, pruning and quantum parity](https://github.com/openai/math/blob/main/preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf) | 正则轨迹与剪枝 |
| 275 | [Continuum Coulomb hardness with binary nuclear charges](https://github.com/openai/math/blob/main/preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026.pdf) | 二进制核电荷 |
| 275 | [QMA-hardness of continuum Coulomb energy with unit nuclear charges](https://github.com/openai/math/blob/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf) | 单位核电荷 |
| 276 | [Classical capacity and entropy inequalities for generalized amplitude damping](https://github.com/openai/math/blob/main/preprints/Classical-capacity-and-entropy-inequalities-for-generalized-amplitude-damping-September-24-2026/paper.pdf) | 广义振幅阻尼的经典容量与熵不等式 |
| 277 | [Threshold parallel repetition for finite-dimensional entangled games](https://github.com/openai/math/blob/main/preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/paper.pdf) | 有限维纠缠对策的阈值并行重复 |
| 278 | [A Coulomb ground-state density without Kohn-Sham ensemble representation](https://github.com/openai/math/blob/main/preprints/A-Coulomb-Ground-State-Density-without-Kohn-Sham-Ensemble-Representation-September-25-2026/paper.pdf) | 无 Kohn–Sham 系综表示的 Coulomb 基态密度 |
| 279 | [Exact quantum factoring over a fixed finite gate set](https://github.com/openai/math/blob/main/preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf) | 固定有限门集上的精确量子分解 |
| 280 | [Strongly rational unitary vertex operator algebras and conformal nets](https://github.com/openai/math/blob/main/preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf) | 强有理幺顶点算子代数与共形网 |
| 281 | [QAOA attains the SK ground-state energy in the thermodynamic-first limit](https://github.com/openai/math/blob/main/preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026.pdf) | QAOA 在热力学优先极限下达到 SK 基态能量 |
| 281 | [Full support of the zero-temperature Sherrington-Kirkpatrick order parameter](https://github.com/openai/math/blob/main/preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/main.pdf) | 零温 SK 序参量的满支撑 |
| 282 | [Scale and conformal symmetry in four-dimensional operational quantum field theory](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf) | 四维操作量子场论中的标度与共形对称 |
| 283 | [Polynomial-Time Unitary Synthesis from a Boolean Oracle](https://github.com/openai/math/blob/main/preprints/Polynomial-Time-Unitary-Synthesis-from-a-Boolean-Oracle-October-5-2026/paper.pdf) | 由布尔神谕的多项式时间酉合成 |
| 284 | [A Nearly Quartic Separation Between Randomized and Quantum Query Complexity](https://github.com/openai/math/blob/main/preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/quartic-query-separation.pdf) | 随机与量子查询复杂性之间的近四次分离 |

