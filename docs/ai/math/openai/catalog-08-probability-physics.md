---
title: 族目录八：概率、统计力学与数理物理
sidebar_position: 10
tags: [AI数学, OpenAI, 概率论, 统计力学, 数理物理, 量子信息, 手稿目录]
---

# 族目录八：概率、统计力学与数理物理

共 54 族：概率与统计力学 29 族（211–239）、数理物理 25 族（260–284）。概率一侧几乎覆盖了二维临界现象的整条主线（随机簇与 SLE、Liouville 量子引力、XY 与六顶点模型、双二聚体），以及平均场自旋玻璃（SK、Mézard–Parisi、perceptron）。数理物理一侧从 Penrose 不等式、强宇宙监督、Haldane gap、Laughlin gap，到量子查询复杂性与量子分解的下界。

## 概率与统计力学

### 211 · 随机平面映射的几何、扩散与谱

临界 Fortuin–Kasteleyn 平面映射在 $0<q\le 4$ 时收敛到 Liouville 量子引力球，在 $q>4$ 时收敛到 Brownian 连续随机树，从而建立「面到树」的几何相变。对 FK–Ising 与生成树加权的映射，平稳随机游走收敛到极限球面上的 Liouville 布朗运动。FK–Ising 的谱结果还用所述的布朗/LQG 输入给出特征值与热迹的收敛。

*手稿*：Random Walks on Critical FK–Ising Maps and Liouville Brownian Motion（临界 FK–Ising 映射上的随机游走与 Liouville 布朗运动）· Spectral convergence for critical FK–Ising planar maps（临界 FK–Ising 平面映射的谱收敛）· A Linear Clock for Random Walk on Tree-Weighted Planar Maps（树加权平面映射上随机游走的线性钟）· Subcritical conformal limits（亚临界共形极限）· Critical sphere at $q=4$（$q=4$ 处的临界球）· FK and spanning-tree metric-measure limits（FK 与生成树的度量-测度极限）· Brownian CRT limits for $q>4$（$q>4$ 的 Brownian CRT 极限）

### 212 · 平面首次通过渗流中无大测地线与光滑极限形状

证明当四个权重的最小值有二阶矩时，iid 非负非原子边权的平面首次通过渗流没有双无限测地线。对指数权重，极限形状严格凸且边界为 $C^1$；对每个形状与速率参数为正的 Gamma 律也可微。

*手稿*：No bigeodesics（无大测地线）· Strict convexity and differentiability（严格凸性与可微性）

### 213 · 拟传递图上无无限临界团簇

对每个 $p_c<1$ 的无限连通局部有限拟传递图，解决键渗流的 Benjamini–Schramm 临界性猜想：在临界概率处几乎必然没有无限团簇。该族还对 $\mathbb{Z}^3$ 上的最近邻键与点渗流建立了同样结论。

*手稿*：Cubic-lattice bond and site percolation（立方格的键与点渗流）· Quasi-transitive graphs at criticality（临界处的拟传递图）

### 214 · Benjamini–Schramm 非唯一性猜想

对每个无限连通局部有限非可均拟传递图，证明 Bernoulli 键渗流满足 $p_c<p_u$，从而解决 Benjamini–Schramm 非唯一性猜想：存在一段非空的概率区间，其中有无穷多个无限团簇。一个更强的算子界还建立了临界三角形条件。

*手稿*：Nonuniqueness of percolation on nonamenable quasi-transitive graphs（非可均拟传递图上渗流的非唯一性）

### 215 · 平面 $O(n)$ 模型的有质量连续极限与精确质量渐近

构造二维最近邻 $O(3)$ 模型的典范连续极限：一个非 Gaussian 的局部相对论理论，具有唯一真空与正的质量间隙。对方格 $O(4)$ 模型，确定完整转移间隙的精确首项渐近 $m_{\mathrm{lat}}(\beta)\sim 32e^{\pi/4-1/2}\sqrt{\beta}\,e^{-\pi\beta}$。该族还证明 $n\ge 3$ 的二维最近邻 $O(n)$ 模型在每个正温度都有指数型自旋相关衰减。

*手稿*：$O(3)$ massive continuum limit（$O(3)$ 有质量连续极限）· $O(3)$ isolated particle pole（$O(3)$ 孤立粒子极点）· Exact mass asymptotics for the two-dimensional $O(4)$ lattice model（二维 $O(4)$ 格点模型的精确质量渐近）· $O(4)$ mass bounds（$O(4)$ 质量界）· $O(n)$ exponential decay（$O(n)$ 指数衰减）

### 216 · 平面 XY 模型的临界对数修正与 BKT 标度

对方格最近邻余弦 XY 模型，证明临界轴相关 $C_{\beta_c}(r)\sim Ar^{-1/4}(\log r)^{1/8}$ 与 Berezinskii–Kosterlitz–Thouless 本质奇点 $\beta_c-\beta\log\xi(\beta)\to B$，在自由盒热力学极限后 $A,B>0$。对含最近邻的有限方格对称相互作用，离散 Gaussian 高度在整个粗糙相（含其阈值）沿几何环面尺寸收敛到 Gaussian 场。临界中心磁化与自旋场的结论保留所述的高度、重整化与场输入假设。

*手稿*：The critical logarithmic correction for the planar XY model（平面 XY 模型的临界对数修正）· Critical Center Magnetization in the Planar XY Model（平面 XY 模型的临界中心磁化）· The Critical Spin Field of the Planar XY Model（平面 XY 模型的临界自旋场）· Essential Singularity of the Correlation Length in the Planar XY Model（平面 XY 模型中关联长度的本质奇点）· Critical XY correlation exponent（临界 XY 相关指数）· Height and spin-field universality（高度与自旋场的普适性）

### 217 · 低温 Sherrington–Kirkpatrick 涨落律

对每个固定逆温度 $\beta>1$，确定零场 Gaussian SK 对数配分函数的涨落尺度与极限律：方差渐近于 $c_\beta n^{1/3}$（$c_\beta>0$），确认了预测的 $n^{1/6}$ 标准差尺度。精确的中心化与标准化给出整个序列收敛到唯一刻画的非退化律。

*手稿*：Free-energy limiting law（自由能极限律）· Fluctuation scale（涨落尺度）

### 218 · 弱相互作用与无序 Ising 模型的共形普适性

方格 Ising 模型的弱有限程方格对称偶多重自旋扰动保持临界体自旋与能量极限；弱方格对称周线相互作用还给出弦状 $\mathrm{SLE}_3$ 界面极限。在足够弱的 iid 键无序（任意固定有界非退化零均值律）下，临界自旋界面在环境概率下收敛到同一律。

*手稿*：Quenched SLE3 limits for general weak random-bond Ising models（一般弱随机键 Ising 模型的淬火 SLE3 极限）· Quenched SLE3 Universality for the Weak Random-Bond Ising Model（弱随机键 Ising 模型的淬火 SLE3 普适性）· Logarithmic Relative Fluctuations in the Weakly Disordered Planar Ising Model（弱无序平面 Ising 模型的对数相对涨落）· Bulk correlation universality（体相关普适性）· SLE3 universality（SLE3 普适性）· Stopping-band resolution（停带分解）

### 219 · 弱无序随机正则图的 GOE 普适性

对每个固定度数 $d\ge 3$，均匀简单随机 $d$-正则图的体邻接特征值点过程收敛到 Gaussian 正交系综律，含三次图。在严格位于干净谱边缘内部的紧带上，同样的定能量普适性在足够弱的固定 iid 均匀对角无序下保持。

*手稿*：Fixed-energy universality for weak Anderson disorder on random regular graphs（随机正则图上弱 Anderson 无序的定能量普适性）· GOE bulk universality for fixed-degree random regular graphs（固定度数随机正则图的 GOE 体普适性）

### 220 · 随机环境中的方向零一律与 ballisticity

在 $\mathbb{Z}^d$（$d\ge 3$）上，对 iid 严格椭圆最近邻环境、以及一致椭圆下平稳遍历有限程依赖环境，方向逃逸的概率为零或一。在 $d\ge 2$ 的 iid 一致椭圆环境中，几乎必然方向瞬变蕴含具该方向上正投影的确定性极限速度，从而解决 ballisticity 猜想。

*手稿*：A directional zero–one law for finite-range-dependent random environments（有限程依赖随机环境的方向零一律）· Strict-ellipticity zero–one law（严格椭圆零一律）· Directional transience implies ballisticity（方向瞬变蕴含 ballisticity）

### 221 · 稀释自旋玻璃的 Mézard–Parisi 公式

对满足 Panchenko–Talagrand 分解性与正性假设、只有一阶矩可积的 Poisson 稀释偶元 Ising 模型，证明 Mézard–Parisi 层级空腔公式：极限自由能等于有限深度层级试探律上的下确界。这包含 Viana–Bray 模型、对称稀释偶自旋模型与加权软偶 $K$-可满足性。

*手稿*：The Mézard–Parisi formula for diluted spin glasses（稀释自旋玻璃的 Mézard–Parisi 公式）

### 222 · Perceptron 自由能与微观 jamming

对具界 Borel 对数位势的 Gaussian Ising perceptron、以及具界连续位势的 Gaussian 球面 perceptron，在每个正模式密度处确定有限温度变分自由能。一个球面推广处理双正交不变的无序，其极限奇异值分布紧支撑且无离群值。在间隔 $-1$ 处，二次惩罚球面模型有尖锐可行性阈值与极限间隙和力律，系统尺寸、零温度与临界密度按此顺序取极限。

*手稿*：Ising perceptron free energy（Ising perceptron 自由能）· Negative spherical perceptron jamming（负间隔球面 perceptron 的 jamming）· Bi-orthogonally invariant disorder（双正交不变无序）· Spherical perceptron free energy（球面 perceptron 自由能）

### 223 · 方格随机簇界面的共形极限

对 $0<q\le 4$ 的临界方格随机簇界面证明弦状 $\mathrm{SLE}_\kappa$ 极限，$\kappa=4\pi/\arccos(-\sqrt{q}/2)$：在所述的带标记边界逼近下，$q\ge 1$ 允许有界 Jordan 域、$q<1$ 允许光滑 Jordan 域。对 $1\le q\le 4$，完整嵌套平面回路收敛到 $\mathrm{CLE}_\kappa$。

*手稿*：FK interfaces and nested loops, $1\le q<4$（FK 界面与嵌套回路，$1\le q<4$）· Self-dual interfaces, $q<1$（自对偶界面，$q<1$）· Quenched SLE Universality for Weakly Disordered FK–Ising Interfaces（弱无序 FK–Ising 界面的淬火 SLE 普适性）· Thermal FK–Ising interfaces and massive SLE（热 FK–Ising 界面与有质量 SLE）· Natural Occupation Measures for Critical Square-Lattice FK Interfaces（临界方格 FK 界面的自然占位测度）· Conformal Limits of Critical Square-Lattice Random-Cluster Interfaces（临界方格随机簇界面的共形极限）

### 224 · Voronoi 渗流的临界与近临界普适性

在每个有界 Jordan 四边形中，对淬火临界 Poisson–Voronoi 穿越概率证明 Cardy 公式。以各模型自身的期望单位正方形枢轴计数归一化后，有理多边形四边形的条件联合近临界穿越阈值律在环境概率下收敛到三角格参考律。这为穿越阈值建立淬火近临界普适性。

*手稿*：From critical crossings to quenched near-critical universality in Voronoi percolation（从临界穿越到 Voronoi 渗流的淬火近临界普适性）· A Pivotal Amplitude for Voronoi Percolation from Cardy's Formula（由 Cardy 公式得到的 Voronoi 渗流枢轴幅度）· Cardy's formula for critical Poisson–Voronoi percolation（临界 Poisson–Voronoi 渗流的 Cardy 公式）

### 225 · 平衡六顶点模型的 Gaussian 自由场极限

参数 $a=b=1$、$0<c\le 2$ 的平衡方格六顶点高度场收敛到 Gaussian 自由场，含端点 $c=2$。平面状态由平衡环面极限定义。对单位高度增量与 Green 核 $-(2\pi)^{-1}\log|x-y|$，精确的方差乘子为 $1/\arcsin(c/2)$。

*手稿*：The Gaussian free field limit of the balanced six-vertex model with variance multiplier $1/\arcsin(c/2)$（方差乘子为 $1/\arcsin(c/2)$ 的平衡六顶点模型的 GFF 极限）

### 226 · 半平面中的双二聚体 $\mathrm{CLE}_4$ 猜想

解决双二聚体标度极限猜想的半平面 Temperleyan 形式：Temperleyan 方格的两个独立二聚体覆盖所形成的完整回路系收敛到嵌套 $\mathrm{CLE}_4$。收敛把每条宏观回路作为无参数曲线匹配，从而把回路可观测量的收敛升级为回路本身的收敛。

*手稿*：The curve scaling limit of half-plane double dimers（半平面双二聚体的曲线标度极限）

### 227 · Sherrington–Kirkpatrick 模型的动力学相变

对零场 Gaussian SK 热浴动力学（每自旋速率一更新），在无序概率下证明：固定 $0\le\beta<1$ 时在 $\log n$ 尺度上有最坏起点 cutoff，$\beta=1$ 时混合时间为 $n^{2/3+o(1)}$，$\beta>1$ 时从 Gibbs 采样的固定起点有拉伸指数混合。临界处，重整化后的平稳与淬火自相关过程对 Gaussian 与 Rademacher 无序都有普适随机极限；淬火极限松弛到平稳极限。

*手稿*：Universality of critical quench autocorrelations in the Sherrington–Kirkpatrick model（SK 模型临界淬火自相关的普适性）· Functional universality of critical SK autocorrelations（临界 SK 自相关的函数普适性）· High-temperature spectral gap（高温谱隙）· High-temperature cutoff（高温 cutoff）· Critical slowing down（临界慢化）· Typical-start stretched-exponential barriers（典型起点的拉伸指数障碍）· Low-temperature typical-start upper bound（低温典型起点上界）· Critical mixing（临界混合）

### 228 · 径向对势的连续相变

为三维经典粒子构造稳定的、依赖距离的对相互作用，并带一阶相变：正则自由能在某个逆温度处、在一段开密度区间上有导数跳跃。一个位势有发散的排斥核；另一个有界连续，带可积幂律尾部，实现了 Simon 连续统问题中所寻求的那类相变。

*手稿*：Temperature singularity（温度奇点）· Algebraic-decay phase transition（代数衰减相变）

### 229 · 尖锐的三态与四态重构阈值

对正则树（$d\ge 2$）与观察 Poisson 树（均值分别为 $d>1$、$d>0$）上的三态对称与四态铁磁广播，证明精确重构阈值 $d\lambda^2>1$，等号处不重构；Poisson 优势不条件于存活来平均。三态定理允许 $\lambda$ 取两种符号，并给出三社区对称随机块模型的精确弱恢复阈值。

*手稿*：The Reconstruction Threshold for the Ferromagnetic Four-State Potts Model（铁磁四态 Potts 模型的重构阈值）· A Capacity Criterion for Four-State Potts Reconstruction on Trees（树上四态 Potts 重构的容量判据）· The exact reconstruction threshold for the three-state symmetric channel（三态对称信道的精确重构阈值）

### 230 · SLE 的精确 Hausdorff 测度

对弦状 $\mathrm{SLE}_\kappa$（$0<\kappa<8$）解决 Schramm 的 Hausdorff 测度问题：显式规范 $r^d(\log\log(1/r))^{(2-d)/2}$（$d=1+\kappa/8$）使每条迹段 $\gamma([s,t])$（$0<s<t<\infty$）几乎必然有正有限测度，且每个有界圆盘内的迹有有限期望测度。

*手稿*：Exact Hausdorff gauge（精确 Hausdorff 规范）· Explicit exact Hausdorff gauge（显式精确 Hausdorff 规范）

### 231 · 自由一致生成森林是 IID 的因子

在每个无限连通局部有限简单无权图上，自由一致生成森林是独立顶点标号的因子：存在一条不使用根的同构等变规则。可数群上每个平移不变强 Rayleigh 二值过程（含具 Hermitian 正压缩核的不变行列式过程）也是 IID 的因子。

*手稿*：The free uniform spanning forest is a factor of IID（自由一致生成森林是 IID 的因子）

### 232 · Lipschitz 高度的 Gaussian 场与 SLE 界面

对有界光滑单连通域上的三角格高度模型证明 Gaussian 自由场极限：增量取 $0,\pm 2$ 的均匀奇高度与双弧边界值 $\pm 1$；以及以固定 $x\in[1/\sqrt{2},1]$ 加权的零边界整值 Lipschitz 高度。均匀实值 Lipschitz 高度也收敛到 Gaussian 场；在调谐的对侧边界幅度处，其界面收敛到弦状 $\mathrm{SLE}_4$，从而建立 Schramm 的实场/界面预测。

*手稿*：Weighted integer heights（加权整值高度）· Integer heights with two-arc boundary（双弧边界的整值高度）· Uniform real Lipschitz surfaces（均匀实值 Lipschitz 曲面）

### 233 · 临界 Ashkin–Teller 的联合标度极限

在整个临界线上（含四态 Potts 端点）确定 Ashkin–Teller 高度与两套完整流团簇的联合标度极限。在有界 Jordan 域、容许格逼近与 wired 原/free 对偶边界下，高度收敛到预测的 Gaussian 自由场，团簇收敛到同一场的典范递归集，并保留每一层嵌套深度。

*手稿*：The joint scaling limit of critical Ashkin–Teller currents（临界 Ashkin–Teller 流的联合标度极限）

### 234 · 正交不变 Ising 自旋玻璃的全温度压力

对每个固定温度，给出正交不变 Ising 自旋玻璃极限压力的精确变分公式，几乎必然且在期望意义下都成立。耦合矩阵是确定性谱的 Haar 随机旋转，该谱收敛到紧支撑律，极端特征值收敛到其支撑边缘。零场基态能量作为温度趋于零的极限随之得到。

*手稿*：All-temperature pressure for orthogonally invariant Ising spin glasses（正交不变 Ising 自旋玻璃的全温度压力）

### 235 · 随机 SAT 阈值、尖锐方差与可计算性

对有放回抽样、独立均匀符号的真子句的随机 $k$-SAT，对每个固定 $k\ge 3$ 证明有限正极限阈值、命中时间方差 $\Theta_k(n)$，以及 3-SAT 阈值的可计算性。作者声明 Gaia Carenini 在其 2026 年 10 月 5 日公开的并行 ECCC TR26-229 中对阈值存在性猜想有优先权；该族给出另一证明以及更尖锐的方差与可计算性结果。

*手稿*：Fixed-clause-size limiting threshold（固定子句大小的极限阈值）· Linear Variance of the Random 3-SAT Hitting Time（随机 3-SAT 命中时间的线性方差）· Random $k$-SAT hitting-time variance（随机 $k$-SAT 命中时间方差）· Computing the random 3-SAT threshold（计算随机 3-SAT 阈值）

### 236 · 树上自由 Ising 态的 factor-of-IID 阈值

确定无限 $d$-正则树上自由零场铁磁 Ising 态何时是独立顶点标号的因子：对 $d\ge 3$ 与 $\beta\ge 0$，恰在 $\tanh\beta\le(d-1)^{-1/2}$ 时成立（含等号）。该构造不使用根，且对每个固定树自同构几乎必然等变，解决 Lyons 问题的铁磁情形。

*手稿*：The sharp factor-of-IID threshold for the free Ising model on regular trees（正则树上自由 Ising 模型的尖锐 factor-of-IID 阈值）

### 237 · 蜂窝格行走的四分之三指数

证明 Nienhuis 预测的三分之四指数的直径形式：蜂窝格上均匀选取的 $n$ 步自避行走其直径是 $n^{3/4+o(1)}$。其局部质量与覆盖数的指数为 $4/3$。这些估计在每个充分大的固定长度上成立，跨尺度同时成立，任意高的多项式概率。

*手稿*：Radial transfer and polygon length laws（径向转移与多边形长度律）· Chords with prescribed boundary endpoints（指定边界端点的弦）· Cylinder loop weights and planar nesting（柱面回路权与平面嵌套）· Mass and covering exponents for fixed-length walks（固定长度行走的质量与覆盖指数）· Signed cylinder propagation（带符号柱面传播）· Logarithmic bridge-length windows（对数桥长窗口）· Marked polygons and one-arc bounds（带标记多边形与单弧界）· Disk transfer and confined bridge mass（圆盘转移与受限桥质量）· Polynomial vacuum representations（多项式真空表示）· Renewal and changes of law（更新与变律）· Critical strip-crossing mass（临界跨带质量）· Finite bridge moments（有限桥矩）· Cap-selected amplitudes and triangle chords（帽选幅度与三角弦）

### 238 · Thorp shuffle 的最优对数混合

证明 Thorp shuffle 在 $\Theta(\log N)$ 次物理洗牌内把 $N=2^d$ 张带标号牌随机化，确定其对于 2 的幂副数的最优混合阶。收敛是从最坏初始排序出发的全变差收敛，且针对整个排列而非单个牌位。

*手稿*：Optimal-order mixing of the Thorp shuffle（Thorp shuffle 的最优阶混合）· Random coordinate frames（随机坐标框架）· Partial-information Fourier bounds（部分信息傅里叶界）· Deterministic-sweep information（确定扫描信息）· Permutations with revealed switching（揭示切换的排列）· Routing and representation contraction（路由与表示收缩）· Row–column symmetry and sweep contraction（行列对称与扫描收缩）· Random-subspace tests and trace smoothing（随机子空间检验与迹平滑）· Compatibility entropy and spectrum（相容熵与谱）· Signed tensor densities and diagram budgets（带符号张量密度与图预算）· Conditional sweeps and analytic transfer（条件扫描与解析转移）· Strict four-row permanent inequality（严格四行永久式不等式）

### 239 · 对称符号矩阵的尖锐奇异性速率

确定对角线上、上方元素独立的对称随机符号矩阵的尖锐指数奇异性速率：均匀符号给出 $\Pr(\det A_n=0)=(1/2+o(1))^n$；对固定偏置 $p\in(0,1)\setminus\{1/2\}$，速率为 $(p^2+(1-p)^2+o(1))^n$。在偏置情形，相等的行使该速率可达。

*手稿*：The sharp exponential rate of singularity for symmetric Bernoulli matrices（对称 Bernoulli 矩阵的尖锐指数奇异速率）· The sharp singularity rate for biased symmetric sign matrices（偏置对称符号矩阵的尖锐奇异速率）

## 数理物理

### 260 · 时空 Penrose 不等式与刚性

在每个空间维数 $n\ge 3$ 上，对光滑单端渐近平坦初值证明尖锐的包围面积时空 Penrose 不等式（在主导能量、弱未来捕获、正包围面积与所述衰减假设下）：用最小包围面积给出不变 ADM 质量的下界，在额外视界假设下有等号刚性。带电的上面积界处理双重子三维数据；高维纯电推广使用匹配的中性定理。

*手稿*：Three-dimensional charged inequality（三维带电不等式）· Higher-dimensional charged reduction（高维带电归约）· Enclosing area, charge, and rigidity（包围面积、电荷与刚性）· Kerr–Newman inequality（Kerr–Newman 不等式）· Electromagnetic tails（电磁尾部与 Kerr–Newman Penrose 不等式）· Nonmaximal anti-de Sitter inequality（非极大反 de Sitter 不等式）· Maximal asymptotically hyperbolic inequality（极大渐近双曲不等式）· Local Schwarzschild–anti-de Sitter inequality（局部 Schwarzschild–反 de Sitter 不等式）· Numerical spacetime（时空 Penrose 不等式与包围面积）· Riemannian endpoint（共形流与极小前沿的 Riemann 型 Penrose 不等式）· Equality and rigidity（时空 Penrose 不等式中的等号与刚性）· Boundary graphs（时空 Penrose 不等式的边界图变形）· Area-controlled end replacement and the Bondi Penrose inequality in the CKS class（CKS 类中 Bondi Penrose 不等式的面积控制端点替换）

### 261 · Anderson 模型的局域化与离域化

解决带独立均匀格点位势的格点 Anderson 模型所预测的谱对比：二维中每个正无序强度都给出几乎必然纯点谱；在每个固定维数 $d\ge 3$ 中，足够弱的正无序在某个固定开区间上给出纯绝对连续谱且谱权非零。

*手稿*：Absolutely continuous spectrum（绝对连续谱）· Pure-point spectrum（纯点谱）

### 262 · 尖锐的一维 Lieb–Thirring 不等式

对 $1/2<\gamma<3/2$ 与满足 $\int\operatorname{tr}(W^{\gamma+1/2})<\infty$ 的任意有限矩阵位势 $W\ge 0$，证明尖锐一维 Lieb–Thirring 不等式：最优常数就是标量单束缚态值，与矩阵大小无关。所有等号情形都是标量 $\operatorname{sech}^2$ 孤子（尺度与中心独立）与零通道在同一常数酉基下的直和。

*手稿*：Equality cases in the sharp one-dimensional matrix Lieb–Thirring inequality（尖锐一维矩阵 Lieb–Thirring 不等式的等号情形）· Sharp one-dimensional Lieb–Thirring inequalities for matrix potentials（矩阵位势的尖锐一维 Lieb–Thirring 不等式）· Sharp one-dimensional Lieb–Thirring constants（尖锐一维 Lieb–Thirring 常数）

### 263 · 电离与广义电离猜想

对带两个电子自旋态的完整非相对论 Coulomb 模型，证明具 $M$ 个电荷至少为一的固定核、总电荷为 $Z$ 的分子严格束缚至多 $Z+CM$ 个电子。中性原子的第一电离能与包含除期望半个电子外全部电子的半径有普适正上下界。移除 $m$ 个电子的能量代价在 $m\to\infty$、$Z/m\to\infty$ 时有 Thomas–Fermi 渐近；中性原子外半径有相应的迭代极限渐近（先取 $Z\to\infty$）。

*手稿*：Uniform excess charge and outer radius（一致过剩电荷与外半径）· Generalized ionization energies（广义电离能）· Generalized outer-electron radii（广义外层电子半径）

### 264 · 双端 Kerr 数据附近的强宇宙监督

在每个固定旋转次极端 Kerr 桥附近证明局部强宇宙监督：光滑完备双端渐近平坦真空数据的一个加权光滑邻域中存在稠密 $G_\delta$ 子集，其极大全局双曲发展没有未来连续非退化延伸使弱联络局部平方可积。不施加对称性；延伸不必满足真空方程。

*手稿*：Future inextendibility, $L^2$ connection（未来不可延伸性与 $L^2$ 联络）· $C^1$ future inextendibility（$C^1$ 未来不可延伸性）· $C^2$ future inextendibility（$C^2$ 未来不可延伸性）

### 265 · 二维有隙面积律

对任意有限诱导方格域上有限程 Hamilton 量的唯一基态证明熵面积律，只使用统一的全系统谱隙与局部相互作用界。在开 $L\times L$ 方格上，一致有隙的最近邻基态还容许多项式键维的投影纠缠对态逼近，全局向量误差至多 $L^{-1}$。

*手稿*：Two-dimensional area law（二维面积律）· Polynomial PEPS approximation（多项式 PEPS 逼近）

### 266 · 六维恰有三个互无偏基

证明 $N(6)=3$，解决 Zauner 的六维互无偏基猜想：$\mathbb{C}^6$ 中有三个这样的基，但不可能有四个。排除性结论是在所述二进制 64 位算术与编译器条件下的完整机器核验计算。独立的配套工作对陶哲轩三次等价类之外的六阶复 Hadamard 矩阵证明 Matolcsi–Ruzsa–Weiner 傅里叶消没猜想。

*手稿*：Maximum number of bases（六维中相互无偏基的最大数目）· Exact Fourier certificates（精确傅里叶证书）

### 267 · 正温 Bose–Einstein 凝聚与量子耗尽

对三维硬球气体精确正则 Gibbs 态证明 BEC：每个固定排斥距离与足够小的固定密度都容许严格正的、与体积无关的温度，使热力学极限下的凝聚份额为正。在零温，对硬球以及散射长度为正的固定有界非负径向有限程位势，证明 Bogoliubov 首项量子耗尽律（先取热力学极限，再取稀薄极限）。

*手稿*：Bose–Einstein condensation at positive temperature in the dilute hard-sphere gas（稀薄硬球气体中的正温 BEC）· Quantum Depletion and Momentum Distribution in the Dilute Hard-Sphere Bose Gas（稀薄硬球 Bose 气体中的量子耗尽与动量分布）· Quantum Depletion for Fixed Bounded Repulsive Potentials（固定有界排斥位势的量子耗尽）· A density-uniform condensate bound for dilute Bose gases（稀薄 Bose 气体的密度一致凝聚界）· Ground-state condensation in the dilute hard-sphere gas（稀薄硬球气体的基态凝聚）

### 268 · spin-one Haldane 间隙

对偶数周期环上的纯反铁磁 Heisenberg 链证明 spin-one Haldane 间隙猜想：谱隙随链长增长保持一致为正。配套一篇对端点场 $h=3/5$ 的奇数开链建立间隙，并给出拓扑指标为 $-1$ 的边界选取无限体积态。

*手稿*：Periodic Haldane gap（周期 Haldane 间隙）· Boundary-field gap（边界场间隙）

### 269 · Laughlin 间隙与其对标量无序的稳定性

对圆球上填充 $1/3$ 的完整 $V_1$ 相互作用，证明费米 Laughlin 谱隙猜想。唯一基态在投影到最低 Landau 层的足够弱有界实标量单体势下保持一致有隙。间隙与无序阈值对所有充分大的粒子数与所有归一化位势剖面都一致。

*手稿*：Uniform Stability of the Spherical Laughlin Gap（球形 Laughlin 间隙的一致稳定性）· A Fock-space inequality and the Laughlin spectral gap（Fock 空间不等式与 Laughlin 谱隙）

### 270 · BFSS 模型的阈值与正能量束缚态

证明未形变的相对 $\mathrm{SU}(N)$ BFSS 模型对每个有限 $N\ge 2$ 恰有一个可归一化零能态，解决阈值束缚态猜想。对 $\mathrm{SU}(2)$，配套一篇证明存在无穷多个能量无界的可归一化正能量本征态，与原始 BFSS 论文在 $N=2$ 处排除额外束缚态的说法相反。

*手稿*：The unique threshold bound state of the $\mathrm{SU}(N)$ BFSS model（$\mathrm{SU}(N)$ BFSS 模型的唯一阈值束缚态）· Positive eigenvalues of the relative $\mathrm{SU}(2)$ BFSS Hamiltonian（相对 $\mathrm{SU}(2)$ BFSS Hamilton 量的正本征值）

### 271 · Bloch 定律与自发铁磁序

对每个正量子自旋的三维量子 Heisenberg 铁磁体证明带精确系数的 Bloch $T^{3/2}$ 定律，允许支撑生成 $\mathbb{Z}^3$ 的非负对称有限程耦合；热力学极限先于零场导数与低温极限。该族还对每个维数 $d\ge 3$ 的最近邻模型证明自发磁化，并确定三维最近邻耦合的第一格点修正。

*手稿*：Bloch's Law for Finite-Range Heisenberg Ferromagnets in Three Dimensions（三维有限程 Heisenberg 铁磁体的 Bloch 定律）· The first lattice correction to Bloch's law（Bloch 定律的第一格点修正）· The spherical magnetization law for the three-dimensional quantum Heisenberg ferromagnet（三维量子 Heisenberg 铁磁体的球面磁化律）· Spontaneous magnetization in the quantum Heisenberg ferromagnet（量子 Heisenberg 铁磁体中的自发磁化）

### 272 · 无密钥纠缠与 PPT-平方猜想

在 $\mathbb{C}^{10}\otimes\mathbb{C}^{10}$ 上构造纠缠态，对几乎必然完成的指定局部仪器协议，其可蒸馏密钥为零。这些协议允许联合局部处理与认证双向公开通信，无其他共享私有资源，窃听者持有输入纯化与公开记录。$\mathcal{M}_{21}(\mathbb{C})$ 上一个保迹 PPT 信道其平方不是纠缠破缺的，这推翻 Christandl 的 PPT-平方猜想。

*手稿*：Entanglement with zero distillable secret key in local dimension ten（局部维数十中零可蒸馏密钥的纠缠）

### 273 · 熵光子数不等式

对任意有限模式数中两个独立有限能 Bose 输入的束分器混合，证明熵光子数不等式：输出的熵光子数至少是输入以透射率为权的平均。允许每个输入内部任意纠缠，并且即使熵不同，乘积热输入也取等号。

*手稿*：The entropy photon-number inequality（熵光子数不等式）

### 274 · QAC0 的 Moore 奇偶猜想

在测量输出模型中解决 Moore 奇偶猜想：常深度量子电路（任意单量子比特门、无界元数 Toffoli 门、多项式多个总量子比特）不能以任何固定正最坏情形优势计算奇偶。辅助位从零开始，测量一个输出量子比特，其余寄存器可丢弃。Xu–Li 的归约对严格多数给出同样的有界误差障碍。

*手稿*：Product-projection localization（积投影局域化）· Regular trajectories and pruning（正则轨迹与剪枝）

### 275 · 连续 Coulomb 能量的 QMA-困难性

证明在三维中对电子 Coulomb 能量下确界的逼近是 QMA 困难的，极小化遍及完整带自旋费米子连续空间。即使只有位于不同有理位置的单位电荷核、多项式多电子与至少为一的能量阈值分离，确定性多项式时间归约也成立。

*手稿*：Binary nuclear charges（二进制核电荷）· Unit nuclear charges（单位核电荷）

### 276 · 广义振幅阻尼的经典容量

确定每个量子比特广义振幅阻尼信道的无助经典容量，含所有阻尼与热参数。一个显式单变量优化给出该容量，由独立二态信号系综配合集体解码达到。与任意有限维量子信道作张量积时，Holevo 容量、最小输出熵与正则化经典容量都可加。

*手稿*：Classical capacity and entropy inequalities for generalized amplitude damping（广义振幅阻尼的经典容量与熵不等式）

### 277 · 纠缠对策的阈值重复

对每个有限两人单回合对策证明指数阈值重复：若其纠缠值 $v<1$，则对 $0<\delta<1-v$，$k$ 次独立重复中至少以 $v+\delta$ 比例获胜的概率随 $k$ 指数衰减。允许任意联合有限维纠缠策略与相关问题分布。

*手稿*：Threshold parallel repetition for finite-dimensional entangled games（有限维纠缠对策的阈值并行重复）

### 278 · Kohn–Sham 系综表示的失败

构造一个三电子 Coulomb 分子，其两个核的电荷为相等的正整数，使该分子的绝对基态密度不能由单个实、与自旋无关、属于 $L^{3/2}(\mathbb{R}^3)+L^\infty(\mathbb{R}^3)$ 的局部位势给出非相互作用基态系综表示。这在该位势类中推翻 Kohn–Sham 系综可表示性；所需核电荷以非数值方式给定。

*手稿*：A Coulomb ground-state density without Kohn–Sham ensemble representation（无 Kohn–Sham 系综表示的 Coulomb 基态密度）

### 279 · 固定有限门集上的精确量子分解

给出多项式时间的一致量子电路族，以概率一输出每个整数的完整素因子分解。门数与量子比特数都是输入长度的多项式，且一个固定有限门集即可。

*手稿*：Exact quantum factoring over a fixed finite gate set（固定有限门集上的精确量子分解）

### 280 · 强有理幺顶点算子代数的强局域性

证明强局域性猜想的强有理情形：每个单的幺强有理复顶点算子代数都生成完全有理的共形网；其单模可酉化，表示范畴作为辫幺张量范畴与该网的有限指数扇区一致。

*手稿*：Strongly rational unitary vertex operator algebras and conformal nets（强有理幺顶点算子代数与共形网）

### 281 · QAOA 对 SK 模型的最优性

证明当系统尺寸先于电路深度趋于无穷时，QAOA 逼近零场 Gaussian SK 模型的基态能量：对每个精度，有限深度与不依赖尺寸和随机性的确定性角度即可达到所需的极限每自旋期望能量。这也给出大度数随机正则图上首阶最优期望 MaxCut 值（尺寸先于度数趋于无穷）。

*手稿*：QAOA attains the SK ground-state energy in the thermodynamic-first limit（QAOA 在热力学优先极限下达到 SK 基态能量）· Full support of the zero-temperature Sherrington Kirkpatrick order parameter（零温 SK 序参量的满支撑）

### 282 · 四维量子场论中的标度到共形增强

在所给的有界局部网与场重建假设下，对具有限重数离散热力学谱、有限标度支撑与物理局部标度流的四维幺正能量理论，证明标度对称蕴含局部共形对称。能动张量有保迹不改的改进，时空荷不变。结论涉及局部 Ward 恒等式，而非整个网上的全局共形作用。

*手稿*：Scale and conformal symmetry in four-dimensional operational quantum field theory（四维操作量子场论中的标度与共形对称）

### 283 · 由布尔神谕的多项式时间常数误差酉合成

解决常数误差的 Aaronson–Kuperberg 酉合成问题：在适当选取布尔神谕后，一致多项式大小的量子神谕电路可在 diamond 范数误差 $1/2$ 内逼近每个 $n$-量子比特酉信道。门、量子比特、神谕调用与查询长度都是多项式有界的。依赖目标的神谕可有不受限真值表；不声称其高效经典构造。

*手稿*：Polynomial-Time Unitary Synthesis from a Boolean Oracle（由布尔神谕的多项式时间酉合成）

### 284 · 随机-量子查询的最优指数

证明全布尔函数上的普适界 $R(f)=O((1+Q(f))^4)$ 在指数上是尖锐的，排除任何更小的幂，并推翻所猜测的三次关系。此处 $R$ 与 $Q$ 分别是误差至多 $1/3$ 的随机与量子的最坏情形位查询复杂性；查询之间的计算不受限制。

*手稿*：A Nearly Quartic Separation Between Randomized and Quantum Query Complexity（随机与量子查询复杂性之间的近四次分离）
