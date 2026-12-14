---
title: 族目录六：理论计算机科学与组合数学
sidebar_position: 7
tags: [AI数学, OpenAI, 计算复杂性, 组合数学, 手稿目录]
---

# 族目录六：理论计算机科学与组合数学

共 80 族：理论计算机科学 43 族（102–142 中除 123、加 378–380）、组合数学 37 族。这一批是整座仓库里对 complexity 社区冲击最大的部分：Unique Games 猜想被证明、$L=RL=BPL$、矩阵乘法指数 $\omega\le 9/4$、整数乘法与 DFT 双双突破 $n\log n$、[指数时间假设](@site/docs/math/指数时间假设.md)被否证、强多项式线性规划回答 Smale 第九问题。

## 理论计算机科学

### 102 · Unique Games 猜想与最优逼近阈值

证明 Khot 的 Unique Games 猜想。独立的直接归约还在无权重图上建立了若干 NP 困难性：Max-Cut 超过 Goemans–Williamson 比值、Vertex Cover 低于因子二、Min-Un Cut 与有向反馈点集在任何固定常数因子内。这些直接证明使用已有的 PCP 与 Label Cover 困难性结果。

*手稿*：Unique Games theorem（Unique Games 定理）· Optimal Max-Cut hardness（最优 Max-Cut 困难性）· Factor-two Vertex Cover hardness（因子二的 Vertex Cover 困难性）· Constant-factor Min-Un Cut hardness（常数因子 Min-Un Cut 困难性）· Directed feedback vertex set hardness（有向反馈点集困难性）

### 103 · 对数空间的去随机化：$L=RL=BPL$

证明 $L=RL=BPL$，解决有界误差对数空间计算的去随机化：一个有效编译器把每个判定语言（单侧或双侧误差）的随机多项式时间对数空间机器，转成确定性对数空间判定器，并给出显式的多项式运行时间界。

*手稿*：Exact derandomization of logarithmic space: $L=RL=BPL$（对数空间的精确去随机化）

### 104 · 平均收益、随机与奇偶对策的拟多项式算法

给出用 $2^{O((\log(L+2))^2)}$ 位运算的确定性算法（$L$ 为二进制输入长度），覆盖通常的平均收益对策及两个独立扩展：在通常对策中计算精确值与最优位置策略，在回合制随机对策中计算非负下极限期望的值集，在非负下极限平均收益与奇偶条件合取时计算获胜集。带符号收益、有理概率与奇偶优先级均不受限制并按二进制编码。

*手稿*：Turn-Based Stochastic Mean-Payoff Games in Deterministic Quasipolynomial Time（回合制随机平均收益对策的确定性拟多项式时间）· Mean-payoff parity games in quasipolynomial time（平均收益奇偶对策的拟多项式时间）· Deterministic algorithm（确定性拟多项式时间的 mean-payoff 博弈）· Randomized algorithm（随机拟多项式时间的 mean-payoff 博弈）

### 105 · 具完美完备性的 2-to-1 Games 猜想

证明带完美完备性的 Khot 2-to-1 Games 猜想：对每个固定有理数 $\delta\in(0,1)$，在显式无权重实例上区分可满足的对策与最优值至多 $\delta$ 的对策是 NP 困难的。字母表只依赖 $\delta$，且每个右标签在每个约束映射下恰有两个原像。

*手稿*：Perfect completeness for 2-to-1 games（2-to-1 games 的完美完备性）

### 106 · 三可着色图着色的困难性

用任意固定数 $c\ge 3$ 种颜色给三可着色图着色是 NP 困难的。更强的结论是：对每个固定的 $0<\delta<1/3$，存在从 3SAT 出发的确定性多项式时间归约，产出简单无权重图——可满足时图是三可着色的，否则不存在大小为 $\delta n$ 的独立集（$n$ 为顶点数）。

*手稿*：Hardness of finding large independent sets in three-colorable graphs（三可着色图中寻找大独立集的困难性）

### 107 · 指数至多 $9/4$ 的矩阵乘法

在 $\mathbb{C}$ 上证明 $\omega\le 9/4$，即方阵乘法只需 $O_\varepsilon(n^{9/4+\varepsilon})$ 次算术运算。特征零时，某个内维 $n^a$（$a>0.465$）允许 $n^{2+o(1)}$ 的矩形乘法。进一步的方阵界给出：除有限多个正特征外 $\omega<2.258$，而在每个固定域上 $\omega<2.371054886006746$。

*手稿*：Exponent at most 9/4 over $\mathbb{C}$（$\mathbb{C}$ 上指数至多 9/4）· Earlier complex and rectangular bounds（早先的复与矩形界）· Staggered extraction over every field（每个域上的交错抽取）

### 108 · 永久式的三次行列式下界

对 $\mathbb{C}$ 上 $n\times n$ 永久式的边界行列式复杂性证明 $\Omega(n^3)$ 下界：即使是仿射线性矩阵行列式的逐系数极限，矩阵大小也至少为 $cn^3$（$c>0$ 为绝对常数，$n$ 充分大）；因此精确表示也有同一下界。

*手稿*：A cubic lower bound for border determinantal complexity of the permanent（永久式边界行列式复杂性的三次下界）

### 109 · 低于 $n\log n$ 的整数乘法

在单台固定的有限字母表图灵机（有限多条一维带）上，对每个输入长度都以确定性最坏情形时间 $O(n(\log n)^{1-\kappa})$ 精确相乘两个 $n$ 位整数，其中 $\kappa=2^{-182}$。这在通常多带位模型下推翻 Schönhage–Strassen 的 $n\log n$ 最优性猜想。

*手稿*：Integer multiplication below $n\log n$（低于 $n\log n$ 的整数乘法）

### 110 · 任意度量上最优阶的随机 $k$-server

在每个度量空间上建立 $k$-server 的随机竞争比 $O(\log^2(k+1))$，与最坏情形下界同阶。一个策略即可服务每个有限 oblivious 请求序列，包括无限无界度量。在有限有理度量上，其一致实现有 polynomial 预处理开销，第 $t$ 次请求的每位开销为输入长度与 $\log(t+1)$ 的多项式，并有一个有限的、依赖实例的加法移动常数。

*手稿*：Squared-logarithmic randomized $k$-server（平方对数随机 $k$-server）· Uniform computation（平方对数 $k$-server 界的一致计算）

### 111 · 对抗全知对手的单样本拟阵先知不等式

对每个事先已知的有限拟阵，给出与分布无关的在线规则：每个元素用一次独立样本，即可获得离线最优期望值的普适常数比例。值相互独立且非负，期望最优值有限。即使到达顺序对手能看到所有样本、值与规则的整个随机种子，该保证仍成立；不声称有多项式时间实现。

*手稿*：One Sample Suffices for Matroid Prophet Inequalities against an Almighty Adversary（对抗全知对手时一次样本足以给出拟阵先知不等式）

### 112 · 深度三电路超越平方根指数

构造一个确定性多项式时间的语言，其 $n$ 位成员函数在每个充分大的输入长度上都需要无界扇入 OR–AND–OR 电路中 $2^{\omega(\sqrt{n})}$ 个门，从而越过显式深度三布尔电路下界的平方根指数阈值。

*手稿*：Beyond the Square-Root Exponent for Depth-Three Boolean Circuits（深度三布尔电路超越平方根指数）

### 113 · 近似计数与完美匹配熵猜想

对任意有限简单图的完美匹配计数给出完全多项式随机近似方案（FPRAS），并能精确判定计数是否为零。另证明 Anari、Oveis Gharan 与 Vinzant 的完美匹配熵猜想：在无自环带标号多重图的每个可行边边缘向量处（含边界点），匹配律的最大熵都被界住。

*手稿*：Perfect-matching FPRAS（完美匹配 FPRAS）· Entropy and face dimension（熵与面维数）

### 114 · 公共整多拟阵基的近似计数

对两个总秩相等的整多拟阵，在给定精确秩值神谕的条件下，给出计数其公共整基的完全多项式随机近似方案。容量按二进制编码，每个整向量只计一次；神谕之外的调用与位运算在每次执行上都是多项式的。对以独立性神谕给出的拟阵，结论还覆盖指定、不受限或最大基数的公共独立集，即使秩不同也成立。

*手稿*：An FPRAS for Common Integer Polymatroid Bases with Binary Capacities（二进制容量的公共整多拟阵基 FPRAS）· Approximate counting of common bases of two matroids（两个拟阵公共基的近似计数）

### 115 · 任意边缘的列联表采样与计数

对具指定行和与列和的非负整数矩阵，给出期望多项式位时间的精确均匀采样与最坏情形多项式位时间的几乎均匀采样；维数与二进制编码的边缘不受限制。另对带任意单元上界（含结构零）的此类表计数，给出完全多项式随机近似方案，每次执行代价为多项式。

*手稿*：Exact uniform sampling（精确均匀采样）· Cell-bounded counting FPRAS（单元有界计数的 FPRAS）

### 116 · 非交换公式的一致恒等测试

对每个特征，在确定性多项式位时间内构造一个多项式维矩阵元组，用以检测该特征任意域上每个有界的非零无除法非交换公式。$\mathbb{Q}$ 上有理公式只要存在有定义的理矩阵求值，也容许多项式大小的击中集。

*手稿*：Uniform Matrix Hitting Points in Every Positive Characteristic（每个正特征中的一致矩阵击中点）· One rational matrix hitting point（一个有理矩阵击中点）· Rational-formula hitting lists（有理公式的击中清单）

### 117 · Uniform Sparsest Cut：困难性与半定间隙

证明在任何固定常数因子内近似 Uniform Sparsest Cut 是 NP 困难的，即使容量为非负有理数、需求为单位向量。Goemans–Linial 半定松弛的整性间隙至少为 $\sqrt{\log n}/(\log\log n)^3$ 阶，逼近平方根对数的上界。

*手稿*：Constant-factor hardness（常数因子困难性）· Near-square-root logarithmic integrality gaps（近平方根对数的整性间隙）

### 118 · 装箱的无界间隙与修正整数向上取整猜想

推翻 Scheithauer 与 Terno 的修正整数向上取整猜想（MIRUP）：整装箱最优值可以比其配置线性规划值超出任意大的加法常数。在任何固定加法常数内逼近最优值也是 NP 困难的，即使每件物品都超过 $1/6$、每箱至多放五件。

*手稿*：Additive hardness and unbounded configuration gaps in bin packing（装箱中的加法困难性与无界配置间隙）

### 119 · Courtade–Kumar 与 Hellinger 猜想

证明 Courtade–Kumar 猜想：在独立均匀比特的布尔函数中，经独立位翻转噪声后，单个坐标保留的互信息最多。更强的定理处理固定初始信息下的随机二值摘要。另对每个布尔输出偏置与噪声相关性证明 Hellinger 猜想。

*手稿*：Sharp binary-information contraction（尖锐的二值信息收缩）· Arbitrary-bias Hellinger contraction（任意偏置的 Hellinger 收缩）

### 120 · 一般图中近线性时间的精确匹配

给出随机算法，在 $(n+m)^{1+o(1)}$ 字时间内求出任意简单无向图的精确最大基数匹配，成功概率至少 $2/3$；时间界在每条计算路径上成立。同样的保证适用于寻找具指定可容许顶点度的生成子图，或判定其不存在。

*手稿*：Almost-Linear-Time Maximum-Cardinality Matching in General Graphs（一般图中近线性时间的最大基数匹配）

### 121 · 编辑距离的近线性期望时间近似

对每个固定有理数 $\varepsilon\in(0,1)$，给出单位代价编辑距离的随机 $(1+\varepsilon)$ 近似，最坏情形期望时间为 $N^{1+o(1)}$，成功概率至少 $2/3$。串的总长度为 $N$，符号为多项式有界整数。这是在固定精度下的渐近保证。

*手稿*：An Almost-Linear Approximation Scheme for Edit Distance（编辑距离的近线性近似方案）

### 122 · 超多项式下界与由删除迹的拟多项式重建

在每个固定删除概率 $(0,1)$ 处，重建任意长度 $n$ 的二进制串需要 $n^{\Omega(\log\log n)}$ 条独立迹，从而排除多项式样本重建。对已知固定有理保留概率，一个一致解码器达到拟多项式的样本与运行时间界。当删除概率至多 $n^{-\varepsilon}$（$\varepsilon>0$ 固定）时，两个界都成为输入与参数编码的多项式。

*手稿*：Uniform quasipolynomial-time trace reconstruction（一致拟多项式时间迹重建）· A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction（最坏情形迹重建的最新锚点归纳与谱紧掩码）· Quantitative lower bounds for trace reconstruction（迹重建的定量下界）

### 124 · 三台同型机上的多项式时间调度

解决 Garey 与 Johnson 的三处理器单位作业调度问题：对三台同型并行机上带任意优先约束的非抢占单位长度作业，确定性多项式时间算法极小化 makespan；对显式给出的优先图，它精确判定截止期可行性并构造可行调度。

*手稿*：A Polynomial-Time Algorithm for Three-Machine Unit-Job Scheduling（三机单位作业调度的多项式时间算法）

### 125 · 度量 $k$-中位的逼近阈值

对带指定候选设施的有限有理度量 $k$-中位，给出确定性多项式时间 $(1+2/e+\varepsilon)$ 近似（每个固定 $\varepsilon>0$）。假定 $P\ne NP$，最优下确逼近因子就是 $1+2/e$。

*手稿*：Single-exponential recovery（单指数恢复）· Approximation threshold（逼近阈值）

### 126 · 完美匹配的指数半定复杂性

证明完美匹配多面体的每个精确半定提升都呈指数大小，对 Rothvoss 的多项式大小提升问题给出否定答案。该界对其奇割松弛矩阵在任何固定平移 $0<\rho<1$ 之后的正半定秩都成立，允许任意实正半定因子。

*手稿*：Exponential PSD rank of positively shifted matching matrices（正平移匹配矩阵的指数 PSD 秩）

### 127 · 渐近 Gotsman–Linial 猜想

证明均匀 $n$ 维布尔立方体上次数至多 $d$ 的多项式阈值函数，其平均敏感度至多 $8d\sqrt{n}$，对 $1\le d\le n$ 一致成立。平均敏感度统计单比特翻转下的期望输出变化。这建立渐近 Gotsman–Linial 猜想，允许多项式零点取 $\operatorname{sign}(0)=1$。

*手稿*：Average sensitivity of polynomial threshold functions（多项式阈值函数的平均敏感度）

### 128 · 最短公共超串的因子二近似

给出确定性多项式时间算法，对每个有限族的显式表示串构造长度至多最优值两倍的公共超串；运行时间是完整编码输入长度（含符号标号）的多项式。

*手稿*：A Polynomial-Time 2-Approximation for Shortest Common Superstring（最短公共超串的多项式时间 2-近似）

### 129 · 双向自动机的指数状态代价

对补双向非确定有限自动机、以及用双向确定自动机模拟单向非确定自动机，证明指数下界。后者在增长有限字母表上解决 Sakoda–Sipser 状态简洁性猜想；两个结果都排除与字母表大小无关的多项式状态界。

*手稿*：Nondeterministic complementation lower bound（非确定补的下界）· Two-way deterministic state lower bound（双向确定状态下界）

### 130 · 低于 $n\log n$ 的傅里叶变换

给出长度 $n$ 离散傅里叶变换的确定性算法，对每个 $n$ 使用 $O(n(\log n)^{1-\delta})$ 次运算，$\delta=10^{-13}$ 为显式常数。模型使用精确复算术、不受限系数与给定的单位根，并计入标量准备与对数词长索引。

*手稿*：Explicit DFT power saving（显式 DFT 幂节省）· Tensor savings and Fourier circuits（张量节省与傅里叶电路）

### 131 · 指定度图切换的多项式混合

解决简单无向情形的 Kannan–Tetali–Vempala 猜想：对每个可图的带标号度序列，惰性边切换链在 $O(n^8)$ 时间内混合。同一类度约束图也可由几乎必然终止、期望多项式位运行时间的算法作精确均匀采样。

*手稿*：Polynomial mixing of the switch chain for every graphical degree sequence（每个可图度序列的切换链多项式混合）

### 132 · 二次敏感度猜想的反例

对某个固定 $\alpha>2$，构造满足 $\mathrm{bs}(f)\ge s(f)^\alpha$ 的全布尔函数，推翻敏感度猜想的二次加强。此处 $s(f)$ 统计单个有影响比特的翻转数，块敏感度 $\mathrm{bs}$ 允许不相交的比特组同时改变。

*手稿*：A superquadratic separation between sensitivity and block sensitivity（敏感度与块敏感度的超二次分离）

### 133 · Weisfeiler–Leman 细化的复杂性

在指定的顺序邻接矩阵模型中，对充分大的固定 $k$，证明联合与分离 $k$ 维 Weisfeiler–Leman 等价的无条件确定性时间下界 $n^{\Omega(k)}$。若把维数作为输入，即使限制在次立方图上，联合等价也是 EXPTIME 完全的；判定细化是否识别一个图同样 EXPTIME 完全。

*手稿*：Parity lifts and bounded-treewidth witnesses（奇偶提升与有界树宽见证）· Graph-identification complexity（图识别复杂性）· Unconditional time lower bounds（无条件时间下界）· Variable dimension equivalence（变维数等价）

### 134 · 至多三层的广义星高度

有限字母表上的每个正则语言都有广义正则表达式，其中嵌套 Kleene 星至多三层，允许在同一字母表上取并、连接与补。这建立了与自动机大小无关的绝对界，解决广义星高度问题的「一致有界」版本。

*手稿*：Finite-monoid computations（有限幺半群计算）· Star height at most four（星高度至多四）· Star height at most three（星高度至多三）

### 135 · 矩阵乘积的尖锐深度五齐次复杂性

在每个特征零域上，$n$ 个独立 $n\times n$ 变量矩阵之积的 $(1,1)$ 元素，在深度五齐次和-积电路中需要 $n^{\Theta(\sqrt{n})}$ 个门。该尖锐界允许共享门与涉及所有变量的底层线性形式。

*手稿*：Homogeneous depth-five lower bounds for iterated matrix multiplication（迭代矩阵乘法的齐次深度五下界）

### 136 · 拟线性 PCP-for-PPAD 猜想

解决拟线性 PCP-for-PPAD 猜想：长度 $N$ 的 End-of-Line 实例可归约为总长度 $N(\log N)^{O(1)}$ 的数值电路约束，使任何多项式编码的有理赋值只要在固定精度下满足除固定比例以外的全部约束，就给出端点解。这类赋值总是存在，于是只需拟线性规模的开销就得到鲁棒局部验证。

*手稿*：The PCP-for-PPAD conjecture: a quasilinear reduction（PCP-for-PPAD 猜想的拟线性归约）

### 137 · 五分之二次幂空间的单带时间模拟

用 $O(T^{2/5}\log^C(T+2))$ 空间确定固定确定性单写带机器在时间 $T$ 之前的停机与有限控制结果，改进平方根指数。带头每步至多移动一格，允许有限多条只读输入头。初始内容与 $T$ 无关，内容与输入符号可按多对数空间访问；模拟时间不受限制。

*手稿*：Simulating One-Tape Time in Two-Fifths-Power Space（五分之二次幂空间的单带时间模拟）

### 138 · $O(2^{0.49n})$ 时间的 Subset Sum

对最坏情形 Subset Sum 给出统一随机经典算法，在多项式位输入上以通常的 $O(2^{0.49n})$ 字 RAM 时间运行，$n$ 为整数个数。时间界在每次执行上成立，成功概率在每个输入上至少 $2/3$。输入可重复出现正整数；字长为 $O(n+b)$ 位（$b$ 为最大输入位长）。

*手稿*：Subset Sum in Time $O(2^{0.49n})$（$O(2^{0.49n})$ 时间的 Subset Sum）· A Low-Space Algorithm for Worst-Case Subset Sum（最坏情形 Subset Sum 的低空间算法）

### 139 · 对数凹采样的次多项式查询

对带给定极小值点、且 $I\preceq\nabla^2V\preceq 2I$ 的 $C^2$ 位势，证明要在全变差 $1/10$ 内采样，只需 $C_\varepsilon d^\varepsilon$ 次精确值与梯度查询（每个固定 $\varepsilon>0$）。该界在每次运行上成立，查询之间的计算不受限制。另有一个对数下界，故该神谕模型中最优幂律指数为零。

*手稿*：Subpolynomial query complexity for well-conditioned log-concave sampling（良态对数凹采样的次多项式查询复杂性）

### 140 · 无噪 Gaussian 回归的内存-样本下界

对固定 $A>0$，具 $Ad^2$ 个持久比特的一次学习器需要 $\Omega_A(d\log(1/\epsilon))$ 个无噪 Gaussian 样本，才能以概率 $2/3$ 把单位向量恢复到角误差 $0<\epsilon\le 1/10$，且对大的 $d$ 一致于精度。计算与随机更新不受限制，但输出只能使用终态、停机索引与新鲜随机性。

*手稿*：Memory and precision（内存与精度）· Posterior replicas（后验副本）· Localization costs（定位代价）· Projection moments and Riesz estimates（投影矩与 Riesz 估计）· Observation replacement（观测替换）· Subsphere methods（子球面方法）

### 141 · 计数层级中的实数存在论与存在-全称句式

证明实数的存在论（existential theory of the reals）落在计数层级内。更一般地，存在-全称实句式的真值可在该层级的一个固定层判定，即使其整系数多项式由算术电路给出。

*手稿*：Existential–universal real sentences in the counting hierarchy（计数层级中的存在-全称实句式）

### 142 · 素域上的确定性多项式分解

给出统一确定性算法，在 $(n+1)\log p$ 的多项式位复杂度内完整分解素域 $\mathbb{F}_p$ 上每个非零稠密 $n$ 次多项式（含重数）。素数按二进制给出，不需要随机性、整数分解或本原根神谕，也不需要 GRH 假设。

*手稿*：Deterministic Polynomial Factorization over Prime Fields（素域上的确定性多项式分解）

### 378 · 指数时间假设被否证

对每个固定的 $k\ge 2$，给出确定性算法，在 $(n+m)^{O_k(1)}2^{n/(\log n)^{1/2+o(1)}}$ 时间内统计 $n$ 变量 $m$ 子句 $k$-CNF 的满足赋值个数。由此对 ENP 中某个语言在无穷多个输入长度上给出超线性电路下界。

*手稿*：The Exponential Time Hypothesis is False（指数时间假设为假）

### 379 · 张量的欧氏几何及其在复杂性与组合中的应用

欧氏张量价格给出算术层级的严格分离、每个域上哈密顿回路的电路下界、特征二之外永久式的电路下界，以及花瓣数固定的无向日葵族的指数界。方阵乘法指数在每个域上都是 $9/4$；有限阿贝尔傅里叶变换的对数指数为 $1/2$；带上的整数乘法在单台固定机器上耗时 $n(1+\log n)^{1/2+o(1)}$，变元数的弱 ETH 给出匹配的对数指数。

*手稿*：Euclidean geometry in the asymptotic spectrum of tensors（张量渐近谱中的欧氏几何）· Paths, trees and grids separate Valiant's hierarchy（路径、树与网格分离 Valiant 层级）· Circuit lower bounds for Hamiltonian cycle and the permanent（哈密顿回路与永久式的电路下界）· The logarithmic exponent of finite Fourier transforms（有限傅里叶变换的对数指数）· The logarithmic exponent of integer multiplication on tapes（带上整数乘法的对数指数）· The matrix multiplication exponent is nine fourths（矩阵乘法指数为九分之四）· An exponential bound for sunflowers（向日葵的指数界）

### 380 · 强多项式时间线性规划

给出确定性算法，用关于变量数与约束数多项式的步数求解任意实系数的[线性规划](https://en.wikipedia.org/wiki/Linear_programming)，回答 Smale 第九问题。有界简单有理多胞体的图直径可为其面数的超多项式，推翻多项式 Hirsch 猜想。对任何指定的次多项式面维数界，这些例子还可选得使跨此类面的移动也需要超多项式步数。

*手稿*：Strongly polynomial linear programming（强多项式线性规划）· Superpolynomial graph diameter of simple polytopes（简单多胞体的超多项式图直径）

## 组合数学

### 155 · 三维周期铺砌的反例

构造 $\mathbb{Z}^3$ 中的有限平移铺砌块，它能铺满空间，却不容许完全周期的铺砌，在最小可能的格维数上推翻周期铺砌猜想。把块加厚为单位立方体，同一反例也出现在 $\mathbb{R}^3$ 中，即使允许任意实平移向量。

*手稿*：A translational tile with no fully periodic tiling in dimension three（三维中无完全周期铺砌的平移铺砌块）

### 156 · Borsuk 猜想在九维失效

构造 $\mathbb{R}^9$ 的紧子集，它不能被十个直径严格更小的集合覆盖，在九维就推翻 Borsuk 覆盖断言。该例子由 $\mathbb{R}^4$ 中到直线的秩一正交投影构成，取 Frobenius 度量。

*手稿*：A nine-dimensional counterexample to Borsuk's covering assertion（Borsuk 覆盖断言的九维反例）

### 157 · Hadwiger 与 Colin de Verdière 猜想的反例

即使在分数着色情形也推翻 Hadwiger 猜想：存在任意大的有限简单图，独立数至多二，却满足 $\chi_f(G)>h(G)$，其中 $h(G)$ 是最大团minor 的阶。另推翻分数 Colin de Verdière 色数界 $\chi_f(G)\le\mu(G)+1$。正面方向上，每个有限非空图都满足 $\chi_{\mathrm{list}}(G)\le Ch(G)$，$C$ 为普适常数。

*手稿*：Hadwiger counterexample（Hadwiger 反例）· Colin de Verdière counterexample（Colin de Verdière 反例）· Linear list-coloring bound（线性列表着色界）

### 158 · 欧氏平面不可五着色

证明欧氏平面的每个五着色都有距离为一的单色点对，对色类不作任何限制。这把 Hadwiger–Nelson 问题推进到：与经典七着色合并，平面的色数只可能取六或七。

*手稿*：The Euclidean plane is not five-colorable（欧氏平面不可五着色）

### 159 · Erdős 倒数和猜想与拟多项式 Szemerédi 界

证明 Erdős 猜想：倒数发散的正整数集合都含任意有限长度的等差数列。定量地，对每个固定 $k\ge 3$，$\{1,\dots,N\}$ 中不含非平凡 $k$ 项等差数列的子集大小至多 $C_kN\exp[-c_k(\log N)^{\varepsilon_k}]$，正常数只依赖 $k$。

*手稿*：Quasipolynomial Bounds for Arithmetic Progressions（等差数列的拟多项式界）

### 160 · 超指数的 van der Waerden 数

解决 Erdős 关于 van der Waerden 数超指数增长的问题：若 $W_r(k)$ 是迫使每个 $r$-着色出现单色 $k$ 项等差数列的最小区间长度，则对某个绝对常数 $c>0$、所有 $r\ge 2$ 与充分大的 $k$ 一致地有 $W_r(k)>k^{c\,k^{\lfloor\log_2 r\rfloor}}$。特别地，对每个固定 $r$ 有 $W_r(k)^{1/k}\to\infty$。

*手稿*：Quantitative Superexponential Bounds for van der Waerden Numbers（van der Waerden 数的定量超指数界）

### 161 · Sidorenko 猜想与 forcing 猜想的反例

用一个 35 顶点、66 边的连通二部图型推翻 Sidorenko 猜想：它的出现频率低于同边密度随机图中的频率。同一图型还推翻 Skokan 与 Thoma 的 forcing 猜想：与它的密度以及某个常数 graphon 的边密度匹配，并不强制拟随机性。

*手稿*：A counterexample to Sidorenko's conjecture（Sidorenko 猜想的反例）

### 162 · Ryser 覆盖与 Gyárfás 树覆盖猜想的反例

通过构造覆盖数为 $q+1$ 的相交 $(q+1)$-部 $(q+1)$-一致超图，对每个充分大的素数 $q$ 推翻 Ryser 覆盖猜想（其预测值为 $q$）。另一个在扩域上的构造还推翻 Gyárfás 的单色树覆盖猜想。

*手稿*：Balanced prime-order counterexamples（平衡素数阶反例）· Original counterexample（原始反例）

### 164 · Hindman 有限和与积猜想

证明 Hindman 有限和与积猜想：正整数的每个有限着色都含任意指定有限大小的集合，使其非空子集和与非空子集积全为同一颜色。

*手稿*：Monochromatic finite sums and products in the positive integers（正整数中的单色有限和与积）

### 165 · 完全图与完全二部图的精确交叉数

以 Zarankiewicz 表述解决 Harary–Hill 猜想与 Turán 砖厂问题，确定每个完全图与完全二部图的交叉数：结论证明经典画法在所有边为连续弧的平面画法中是最优的。

*手稿*：Complete graphs（完全图的交叉数）· Complete bipartite graphs（完全二部图的交叉数）

### 166 · 高维 Erdős 不同距离猜想

对每个固定 $d\ge 3$，$\mathbb{R}^d$ 中任意 $n\ge 2$ 个不同点都至少确定 $c_dn^{2/d}$ 个不同距离（$c_d>0$ 只依赖维数）。这与整数格点的阶吻合，以常数因子的界解决高维 Erdős 不同距离猜想。

*手稿*：The higher-dimensional Erdős distinct-distances conjecture（高维 Erdős 不同距离猜想）

### 167 · 钉点距离与平面单位距离的幂节省

证明弱钉点 Erdős 距离猜想：对每个固定 $\varepsilon>0$，任意 $n$ 点平面集中除 $o(n)$ 个点以外，其余点都至少确定 $n^{1-\varepsilon}$ 个不同的非零距离。互补的定理把单位距离点对数界住为 $O(n^{4/3-\delta})$，$\delta>0$ 为绝对常数。

*手稿*：Weak pinned planar distances（弱钉点平面距离）· Planar unit-distance power saving（平面单位距离的幂节省）

### 168 · Kazhdan–Lusztig 多项式的组合不变性

解决完整的组合不变性猜想：任意 Coxeter 系统中同构的 Bruhat 区间具有相同的等参数 Kazhdan–Lusztig 多项式。因此区间的抽象序决定该多项式，甚至跨不同 Coxeter 系统也成立。

*手稿*：Combinatorial invariance of Kazhdan–Lusztig polynomials（Kazhdan–Lusztig 多项式的组合不变性）

### 169 · Shareshian–Wachs 的 $e$-正性猜想

解决 Shareshian–Wachs 猜想的初等正性部分：每个自然单位区间图的色拟对称函数的初等基系数都在 $\mathbb{N}[q]$ 中。这些系数计数显式描述的排列，从而给出正性的组合解释。

*手稿*：Elementary positivity of chromatic quasisymmetric functions（色拟对称函数的初等正性）

### 170 · 非对角 Ramsey 数的尖锐对数指数

对每个固定整数 $s\ge 5$，证明当 $t\to\infty$ 时 $r(s,t)=t^{s-1}/(\log t)^{s-2+o(1)}$，从而确定对数指数并在该尺度上与经典上界吻合。此处 $r(s,t)$ 是迫使出现 $s$-团或 $t$ 点独立集的最小顶点数。

*手稿*：$r(5,t)$ logarithmic exponent（$r(5,t)$ 的对数指数）· Fixed off-diagonal Ramsey numbers（固定的非对角 Ramsey 数）

### 171 · 超立方 Ramsey 猜想

解决 Burr–Erdős 超立方 Ramsey 猜想：$n$ 维立方体的两色 Ramsey 数是 $\Theta(2^n)$。于是完全图（顶点数为立方体顶点数的普适常数倍）的每个红蓝着色都含单色的立方体副本。

*手稿*：The hypercube Ramsey number has linear order（超立方 Ramsey 数为线性阶）

### 172 · 有限欧氏 Ramsey 构型的分类

分类那些在充分高维欧氏空间的每个有限着色中都按原尺度单色出现的有限点构型。该刻画是坐标域上的一个代数条件。它还推翻 Leader–Russell–Walters 猜想（每个这样的构型都是某个有限传递集的子集）。

*手稿*：A classification of finite Euclidean Ramsey configurations（有限欧氏 Ramsey 构型的分类）

### 173 · Seymour 第二邻域猜想

证明 Seymour 第二邻域猜想：每个非空有限定向图都有顶点，其有向距离恰为二的点数不少于有向距离为一的点数。除排除自环与反向成对边之外，定向图可以任意。

*手稿*：A proof of Seymour's second-neighborhood conjecture（Seymour 第二邻域猜想的证明）

### 174 · 强细生成树的确定性构造

以构造性方式解决强细树猜想：每个至少两顶点、无自环的有限 $k$-边连通多重图都有生成树，它在每个割中所含边数至多占普适的 $C/k$ 比例。这样的树可在多项式时间内确定性找到，即使平行边重数按二进制编码。

*手稿*：Strong thin tree conjecture（强细树猜想）· Polynomial-time construction（多项式时间构造）

### 175 · Talagrand 猜想与期望阈值处的图分解

证明积分与分数期望阈值至多相差普适因子，并解决 Talagrand 的离散凸性猜想。一个应用证明 Ascoli–He–Park–Talagrand 图分解猜想：每个图的边可分成普适有界多块固定片段，每块的包含阈值至多原图积分期望阈值的普适常数倍。各片段的嵌入无需在共用顶点上一致。

*手稿*：Graph Decompositions at the Integral Expectation Threshold（积分期望阈值处的图分解）· Expectation-threshold equivalence（期望阈值等价）· Discrete convexity（离散凸性）

### 176 · 第二 Kahn–Kalai 猜想

证明第二 Kahn–Kalai 猜想：对每个有 $h\ge 1$ 条边、至多 $n$ 个顶点的有限简单图 $H$，它在 $G(n,p)$ 中的出现阈值至多 $Cp_E(n,H)(1+\log 2h)$，$C$ 普适。此处 $p_E$ 是使 $H$ 的每个子图期望副本数至少为 $1/2$ 的最小密度。

*手稿*：The second Kahn–Kalai conjecture（第二 Kahn–Kalai 猜想）

### 177 · 每个维数的有界度余边界扩张子

对每个 $d\ge 3$，构造任意大的有限 $d$ 维单纯复形，其顶点度一致有界，且在小于 $d$ 的每一度上都有统一的 $\mathbb{F}_2$ 余边界扩张性。与已知的图与二维情形合并，就在每个正维数上建立了这类扩张子的存在性。

*手稿*：Bounded-degree coboundary expanders in every dimension（每个维数的有界度余边界扩张子）

### 178 · 每个固定度数的确定性非二部 Ramanujan 图

对每个固定 $d\ge 3$，在每个充分大的偶数顶点数 $n$ 上构造简单 $d$-正则非二部 Ramanujan 图，使每个非常值邻接特征值严格落在 $-2\sqrt{d-1}$ 与 $2\sqrt{d-1}$ 之间。一个确定性算法在多项式位时间内输出完整邻接表，指数依赖 $d$。

*手稿*：Deterministic nonbipartite Ramanujan graphs in every fixed degree（每个固定度数的确定性非二部 Ramanujan 图）

### 179 · 循环 Hadamard 猜想

证明实循环 Hadamard 矩阵恰在阶 1 与 4 存在，解决循环 Hadamard 猜想。与经典的 Barker 序列结果合并可知：非平凡非周期自相关绝对值至多为 1 的二值序列，在长度 $n>1$ 时恰存在于 $n\in\{2,3,4,5,7,11,13\}$。

*手稿*：The circulant Hadamard conjecture（循环 Hadamard 猜想）

### 180 · Barnette 的哈密顿圈猜想

证明每个有限简单三次二部平面三顶点连通图都有哈密顿圈，解决 Barnette 猜想。等价地，有限简单三次三顶点连通二部 Pfaffian 图中的每条三边路径都落在某个哈密顿圈内。

*手稿*：Paired states and Hamiltonian cycles in cubic bipartite planar graphs（三次二部平面图中的成对状态与哈密顿圈）

### 181 · Erdős–Gallai 圈分解猜想

证明 $n$ 顶点有限简单无向图的边可分解为至多 $Cn$ 个简单圈与单边（$C$ 为绝对常数），解决 Erdős–Gallai 圈分解猜想，即使对稠密图也把片段数控制在显式线性界。

*手稿*：A linear cycle-and-edge decomposition of every graph（每个图的线性圈与边分解）

### 182 · 无多项式差集的幂节省

对每个次数 $k\ge 2$、首项系数为正的交截整系数多项式 $h$，证明 $\{1,\dots,N\}$ 中以 $h(1),h(2),\dots$ 的非零值为差都不出现的子集大小至多 $O_h(N^{1-c_k})$，$c_k>0$ 只依赖次数。此处「交截」指对每个模都有根。对素数变元，若 $h$ 对每个模都有单位根，幂节省同样成立，指数可依赖 $h$。

*手稿*：A power saving for intersective polynomial differences with an exponent depending only on the degree（指数只依赖次数的交截多项式差幂节省）· A Power Saving for Polynomial Differences at Prime Arguments（素数变元处多项式差的幂节省）· A power saving for square-difference-free sets（无平方差集的幂节省）

### 183 · 平面对分线与 $k$-集的幂节省

对无三点共线的点集，把平面对分线界改进为 $O(n^{4/3-\varepsilon})$，$\varepsilon>0$ 为绝对常数。更一般地，$n$ 点无三点共线集对 $1\le k\le n/2$ 有 $O(n(k+1)^{1/3-\varepsilon_0})$ 个严格可分离的 $k$-子集，$\varepsilon_0>0$ 绝对。常数与正指数都是非定量的。

*手稿*：A power saving for planar halving lines（平面对分线的幂节省）

### 184 · 禁止子图图的着色与独立集

以 correspondence 着色形式证明 Alon–Krivelevich–Sudakov 着色猜想：避开任意固定子图 $F$ 的图，在最大度 $\Delta$ 充分大时只需 $O_F(\Delta/\log\Delta)$ 种颜色。另证明 Ajtai–Erdős–Komlós–Szemerédi 独立集猜想：对固定 $r\ge 4$，每个 $n$ 顶点、平均度 $d\ge 2$ 的无 $K_r$ 图都有 $\Omega_r(n\log d/d)$ 大小的独立集。

*手稿*：Correspondence coloring graphs with a forbidden clique（带禁止团的图的 correspondence 着色）· A logarithmic independence bound for clique-free graphs（无团图的对数独立集界）

### 185 · 无限拟阵交与 packing/covering 的反例

在 ZFC 中推翻无限制的无限拟阵交与 packing/covering 猜想，所用例子是可数无限基集上的两个自对偶分割拟阵。同一批例子对 Joó 的分割拟阵问题给出否定答案。它们既非有限型也非余有限型，因此 Nash-Williams 原始的有限型猜想不在结论范围内。

*手稿*：A Counterexample to the Infinite Matroid Packing/Covering Conjecture（无限拟阵 packing/covering 猜想的反例）

### 186 · Friedgut–Kalai 图与超图阈值猜想

对图与固定一致性的超图证明 Friedgut–Kalai 阈值宽度猜想：对固定 $0<\varepsilon<1/2$，每个非平凡、递增、对重标号不变的属性，其从概率 $\varepsilon$ 到 $1-\varepsilon$ 的过渡宽度对图是 $O((\log n)^{-2})$，对 $r$-一致超图（$r\ge 3$）是 $O_r((\log n)^{-r/(r-1)})$。超图影响界对非单调属性也成立。

*手稿*：A uniform influence bound for hypergraph properties（超图属性的一致影响界）· A Sharp Threshold Bound for Monotone Graph Properties（单调图属性的尖锐阈值界）

### 187 · 21 步造出 Snaky

解决 Snaky 达成问题：Maker 在初始为空的无限方格棋盘上，能在自己 21 步之内强制造出六格 Snaky 形状。Maker 先手，每回合各占一格，平移、旋转与反射都算获胜。

*手稿*：Snaky in 21 Maker moves（21 步造出 Snaky）

### 188 · 随机三角形移除中的尖锐常数

从 $n$ 顶点完全图出发，反复删除均匀选取的剩余三角形，终点边数渐近于 $n^{3/2}/(2\sqrt{2})$，按 $n^{3/2}$ 归一化后均方收敛。这证明 Joos–Kühn 尖锐常数猜想的三角形情形。

*手稿*：The sharp terminal leave in random triangle removal（随机三角形移除中的尖锐终点余边）

### 189 · 精确的圈-团 Ramsey 数

证明 Erdős–Faudree–Rousseau–Schelp 猜想：对每个 $m\ge n\ge 3$ 有 $R(C_m,K_n)=(m-1)(n-1)+1$，唯一例外是 $R(C_3,K_3)=6$。这是完全图的每个红蓝着色中迫使红色 $m$-圈或蓝色 $n$-团的精确阈值。

*手稿*：Cycle–clique Ramsey numbers（圈-团 Ramsey 数）

### 190 · 有序二值矩阵的多项式移除失效

用一个固定的 $66\imes 66$ 零一图型推翻有序二值矩阵的多项式移除：矩阵可能需要大量二值元改动才能不含该图型，而其副本密度却小于该距离下任何已提出的多项式界。副本保持行序与列序，且零与一都须匹配。

*手稿*：Polynomial removal fails for ordered binary matrices（有序二值矩阵的多项式移除失效）

### 191 · Heilbronn 三角形问题的幂改进

对每个充分大的 $n$，在单位正方形中构造 $n$ 个点，使每个三角形面积至少为 $n^{-2+c}$，$c>0$ 为绝对常数。这推翻 Heilbronn 三角形问题中猜测的几乎 $n^{-2}$ 上界；该问题问最小的确定三角形能有多大。

*手稿*：A power improvement in the Heilbronn triangle lower bound（Heilbronn 三角形下界的幂改进）

### 192 · Gopalan–Servedio 猜想的反例

推翻关于布尔函数线性 Fourier 系数与多项式次数之比的平方根界：对每个 $C>0$，存在符号值布尔函数 $f$ 使 $\sum_i\hat f(\{i\})>C\sqrt{\deg(f)}$。于是它与单个输入比特的总带符号关联可以超出该界任意倍。

*手稿*：Unbounded Violations of the Square-Root Degree Bound（平方根次数界的无界违反）
