---
title: 族目录三：实复分析、泛函分析与算子代数
sidebar_position: 5
tags: [AI数学, OpenAI, 泛函分析, 调和分析, 算子代数, 手稿目录]
---

# 族目录三：实复分析、泛函分析与算子代数

共 46 族：实复分析 16 族（071–086）、泛函分析 11 族（322–332）、算子代数 19 族（285–303）。这三块在这批手稿中密度很高：调和分析一侧几乎把 Falconer、Kakeya、Bochner–Riesz、局部光滑、Carleson 收敛这一串经典猜想全部推到了终点；算子代数一侧则给出了 Kadison–Kaplansky、自由群因子同构、Connes 双中心化子、Naimark 问题等若干反例与证明。

## 实复分析与调和分析

### 071 · Koebe 圆域猜想与圆域刚性

解决 Koebe 圆域猜想的存在性部分：黎曼球面上的每个域都共形等价于一个补分量全为圆盘或点的域。另证边界共形可去的圆域是刚性的——到另一个圆域的每个共形等价都是 Möbius 变换，这建立了 He–Schramm 猜想的这一方向。

*手稿*：Removable boundaries and rigidity（可去边界与刚性）· Koebe's circle-domain conjecture（Koebe 圆域猜想）

### 072 · Brennan 猜想与对 Kraetzer 预测的反例

证明 Brennan 猜想：对从单连通平面域到圆盘的每个共形双射 $\varphi$，$|\varphi'|^s$ 在 $4/3<s<4$ 时面积可积。尖锐的普适积分均值恒等式为 $B_{\mathcal{S}}(t)=|t|-1$（$t\le -2$）。有界单叶函数的严格界 $B_b(-1)<1/4$ 在该参数处推翻了 Kraetzer 的预测。

*手稿*：Brennan's conjecture（Brennan 猜想）· Strict inverse-first-power bound（严格的逆一次幂界）

### 073 · Falconer 距离猜想

在每个维数 $d\ge 2$ 上解决 Falconer 距离猜想：$\mathbb{R}^d$ 中 Hausdorff 维数大于 $d/2$ 的每个紧集 $E$ 都确定一个 Lebesgue 测度为正的[欧氏距离](@site/docs/math/欧几里得空间.md)集合。

*手稿*：The Falconer distance conjecture in all dimensions（所有维数的 Falconer 距离猜想）

### 074 · 三维与四维的 Kakeya 问题

解决三维的 Kakeya 极大猜想与四维的 Hausdorff 维数猜想。三维情形：半径 $\delta$ 的管极大算子把 $L^3(\mathbb{R}^3)$ 映入 $L^3(S^2)$，对每个 $\varepsilon>0$ 范数为 $O_\varepsilon(\delta^{-\varepsilon})$。四维情形：每个在每一方向都含单位线段的集合，其 Hausdorff 维数为四。

*手稿*：3D Kakeya maximal conjecture（三维 Kakeya 极大猜想）· 4D Kakeya Hausdorff dimension（四维 Kakeya Hausdorff 维数）

### 075 · $L\log L$ 傅里叶收敛猜想

证明 $L\log L(\mathbb{T})$ 中每个复值函数的通常对称傅里叶部分和沿完整序列几乎处处收敛，从而解决 $L\log L$ 尺度上的经典充分性猜想。

*手稿*：Almost-everywhere Fourier convergence in $L\log L$（$L\log L$ 中的几乎处处傅里叶收敛）

### 076 · 超平坦实 Littlewood 多项式

对每个充分大的整数长度 $N$，构造系数为连续 $N$ 个 $\{-1,1\}$ 值的多项式，使其模在整个单位圆上一致地等于 $(1+o(1))N$。因此实 Littlewood 多项式是超平坦的，实端点也不例外。其二元优值因子（merit factor）趋于无穷，推翻 Turyn 的有界优值因子猜想。

*手稿*：Ultraflat real Littlewood polynomials（超平坦实 Littlewood 多项式）· Nearly minimal maxima and positive minima of Littlewood polynomials（Littlewood 多项式的近极小极大值与正极小值）· Asymptotically minimal maxima of real Littlewood polynomials（实 Littlewood 多项式的渐近极小极大值）

### 077 · 正曲率曲面的傅里叶限制

对三维空间中的正曲率曲面证明对角傅里叶延拓猜想：对每个紧光滑正曲率曲面 $\Sigma\subset\mathbb{R}^3$（含带边曲面），延拓算子对每个 $p>3$ 都从 $L^p(\Sigma)$ 有界映入 $L^p(\mathbb{R}^3)$。

*手稿*：Sphere restriction（球面限制）· Diagonal Fourier extension（对角傅里叶延拓）

### 078 · 三维 Bochner–Riesz 猜想

在其严格区间内解决三维 Bochner–Riesz 猜想：只要 $\delta>\max\{3|1/p-1/2|-1/2,\,0\}$，阶为 $\delta$ 的 Bochner–Riesz 乘子对每个 $1\le p\le\infty$ 都在 $L^p(\mathbb{R}^3)$ 上有界。

*手稿*：Bochner–Riesz multipliers in three dimensions（三维 Bochner–Riesz 乘子）

### 079 · 欧氏波方程的局部光滑

在每个空间维数 $n\ge 2$ 上证明 Sogge 的局部光滑猜想，相对尖锐 Sobolev 阈值只有任意小的损失。该波动估计给出 Bochner–Riesz 猜想，并对 $2\le p<\infty$ 给出这些平均的极大界与 Stein 平方函数的尖锐界；还给出球面、紧抛物面与截锥在猜想区间内部的傅里叶限制，以及 Schrödinger 方程的局部光滑。Kakeya 与 Nikodym 极大猜想随之成立，特别地每个欧氏 Kakeya 集都有满 Hausdorff 维数。

*手稿*：Local smoothing for the Euclidean wave equation（欧氏波方程的局部光滑）· Critical local smoothing for the three-dimensional wave equation（三维波方程的临界局部光滑）

### 080 · Carleson Schrödinger 收敛问题的 Sobolev 端点

对每个 $f\in H^{n/(2(n+1))}(\mathbb{R}^n)$ 与每个维数 $n\ge 2$，证明当 $t\downarrow 0$ 时 $e^{it\Delta}f\to f$ 几乎处处收敛，达到 Carleson Schrödinger 收敛问题的尖锐 Sobolev 等号情形，含平面端点 $H^{1/3}$。

*手稿*：Planar endpoint convergence（平面端点收敛）· Higher-dimensional endpoint convergence（高维端点收敛）

### 081 · 高余维的 David–Semmes Riesz 变换问题

解决剩下的高余维 Riesz 变换可求长问题：对 $d\ge 4$ 与 $2\le n\le d-2$，$\mathbb{R}^d$ 上 $n$-Ahlfors–David 正则的 Radon 测度，只要其 $n$ 维 Riesz 变换在所有正硬截断上一致 $L^2$ 有界，就在 $n$ 上一致可求长。可求长的界只依赖维数、正则性与算子界。

*手稿*：Riesz transforms and uniform rectifiability in higher codimension（高余维的 Riesz 变换与一致可求长性）

### 082 · 三角 Hilbert 变换的极大与变差界

对每个 $r>2$，从复 $L^3(\mathbb{R}^2)\times L^3(\mathbb{R}^2)$ 到 $L^{3/2}(\mathbb{R}^2)$ 证明极大界与环形 $r$-变差界。极大估计同时控制两个硬截断端点，并给出几乎处处收敛与范数收敛。再与第三个输入配对，就在对称的 $L^3\times L^3\times L^3$ 点处解决三角 Hilbert 变换估计。

*手稿*：Annular variation of the triangular Hilbert transform at the symmetric point（对称点处三角 Hilbert 变换的环形变差）· An $L^3$ bound for the dyadic triangular Hilbert form（二进三角 Hilbert 形式的 $L^3$ 界）· The maximal triangular Hilbert transform at the symmetric point（对称点处的极大三角 Hilbert 变换）

### 083 · Lipschitz 方向上 Hilbert 变换的 Stein 猜想

对任意 Lipschitz 单位向量场，在积分长度不超过其 Lipschitz 常数倒数的绝对倍数时，证明平面 Hilbert 变换的一致强 $L^2$ 界。该估计对内截断一致，给出 $L^2$ 有界的principal value 算子，从而在这个短尺度上建立 Stein 的弱型猜想。

*手稿*：A uniform Hilbert transform estimate for Lipschitz directions（Lipschitz 方向的一致 Hilbert 变换估计）

### 084 · Erdős 相似猜想的几何情形

对每个固定的 $q\in(0,1)$，构造 $[0,1]$ 中测度任意接近一的紧子集，它不含 $\{q^n: n\ge 1\}$ 的平移且非平凡伸缩的副本（伸缩可取任一种符号）。这解决每个比值下 Erdős 相似猜想的几何级数情形。

*手稿*：The geometric case of the Erdős similarity conjecture（Erdős 相似猜想的几何情形）· The dyadic case of the Erdős similarity conjecture（Erdős 相似猜想的二进情形）

### 085 · 平面中心极大函数的端点正则性

解决 Hajłasz–Onninen 极大函数正则性问题中的平面中心圆盘情形：对每个实值 $f\in W^{1,1}(\mathbb{R}^2)$，中心圆盘极大函数满足 $\|\nabla Mf\|_1\le C\|\nabla f\|_1$，$C$ 为绝对常数；它局部属于 $W^{1,1}$ 且有整体可积的弱梯度。

*手稿*：An Endpoint Gradient Bound for the Centered Disk Maximal Operator（中心圆盘极大算子的端点梯度界）

### 086 · 三线性 Hilbert 变换的 $L^3$ 界

证明带平移 $x-t$、$x-2t$、$x-3t$ 的主值三线性 Hilbert 变换从 $L^3(\mathbb{R})^3$ 有界映入 $L^1(\mathbb{R})$，解决斜率 1、2、3 的标准猜想的 $L^3$ 指数情形。

*手稿*：An $L^3$ bound for the trilinear Hilbert transform（三线性 Hilbert 变换的 $L^3$ 界）

## 泛函分析与度量几何

### 322 · Tingley 球等距问题

解决 Tingley 问题：任意两个非零实 Banach 空间的单位球面之间的每个满等距都唯一延拓为整个空间的满实线性等距。结论不限维数，因此单位球面的度量几何在线性等距意义下完全决定 Banach 空间。

*手稿*：A positive solution to Tingley's problem（Tingley 问题的肯定解）

### 323 · 可分商问题的相对独立性

在可测基数相容的前提下，证明可分商问题独立于 ZFC：断言「每个无限维 Banach 空间都有可分无限维商」可以对所有实与复 Banach 空间成立，而连续统假设会在两个域上都给出反例。

*手稿*：Relative independence of the separable quotient problem（可分商问题的相对独立性）

### 324 · 无双线性同构的 Lipschitz 等价

构造整体双 Lipschitz 等价但不同构的可分实 Banach 空间，对可分 Lipschitz 同构问题给出否定答案。可见即使把度量结构精确到双 Lipschitz 等价，也不足以决定可分 Banach 空间的线性同构类。

*手稿*：Lipschitz equivalence without linear isomorphism（无双线性同构的 Lipschitz 等价）· Bi-Lipschitz $c_0$ absorption（双 Lipschitz $c_0$ 吸收性）

### 325 · 完全 Crouzeix 猜想

解决完全 Crouzeix 猜想：对复[希尔伯特空间](https://en.wikipedia.org/wiki/Hilbert_space)上每个有界算子 $A$ 与每个有限矩阵值多项式 $P$，有

$$\|P[A]\|\ \le\ 2\sup_{z\in W(A)}\|P(z)\|,$$

其中 $W(A)$ 为数值域。常数 2 是尖锐的，与矩阵大小无关，且在无限维中成立。

*手稿*：Direct proof（直接证明）· Structural proof（结构证明）

### 326 · 逼近性质下的余型–余型猜想

对具有逼近性质的实 Banach 空间解决余型–余型猜想：这样的非零空间是 $K$-凸的，当且仅当它与其对偶都有有限的 Rademacher 余型（指数可以不同）。等价地说，这些余型假设强制非平凡的 Rademacher 型。

*手稿*：The cotype–cotype conjecture under the approximation property（逼近性质下的余型–余型猜想）

### 327 · Markov 型刻画超自反性

证明每个具有某 $p>1$ 的 Markov 型 $p$ 的实 Banach 空间都容许等价的[一致凸](https://en.wikipedia.org/wiki/Uniformly_convex_space)范数，回答 Naor 的重赋范问题。与已知的逆命题合并，就以非平凡 Markov 型刻画了超自反性。

*手稿*：Nontrivial Markov Type Forces Superreflexivity（非平凡 Markov 型强制超自反性）

### 328 · 自反 Banach 空间中非扩张映射的不动点

解决 Kirk 的自反空间不动点问题：实自反 Banach 空间中非空闭有界凸子集上的每个非扩张自映射都有不动点。结论使用原范数，不假定一致凸性。

*手稿*：Fixed Points of Nonexpansive Maps in Reflexive Banach Spaces（自反 Banach 空间中非扩张映射的不动点）

### 329 · Pietsch 度量熵对偶猜想的反例

推翻 Pietsch 关于度量熵的无维数对偶猜想：原点对称凸体在与极体覆盖数的猜想比较中违反任意一组普适常数的取法，即使覆盖体是立方体也如此。

*手稿*：Counterexamples to the duality conjecture for metric entropy（度量熵对偶猜想的反例）

### 330 · Kalton Lipschitz 自由逼近问题的否定答案

构造一个可数一致离散度量空间，其实 Lipschitz 自由 Banach 空间具有逼近性质但不具有有界逼近性质，从而否定回答 Kalton 的问题：有限秩算子在每个紧集上逼近恒等算子，但其范数没有共同的有限界。

*手稿*：A uniformly discrete counterexample to bounded approximation in Lipschitz-free spaces（Lipschitz 自由空间中有界逼近的一致离散反例）

### 331 · 无渐近一致凸重赋范的渐近中点一致凸性

构造一个实自反 Banach 空间，它具有渐近中点一致凸的范数，却没有等价的渐近一致凸范数，从而把 Baudier 的分离推广到自反空间。在同一空间中，深度 $k$ 的可数分叉菱形所需的扭曲至少为 $\sqrt{1+k/12}$，因此即使自反，中点一致凸性也不强制菱形扭曲一致有界。

*手稿*：Reflexive tree-space example（渐近中点一致凸性与无界菱形失真）· Midpoint lenses（中点透镜）· Midpoint and tree energies（中点与树能量）· Daugavet subspace moduli（Daugavet 子空间模）· Bounded tree potentials（有界树位势）· Independent products in real $L_1$（实 $L_1$ 中的独立乘积）· Two recursive potentials（两个递归位势）

### 332 · $\ell_1$ 的度量 Markov 余型二

证明实 $\ell_1$ 具有度量 Markov 余型二，回答 Mendel 与 Naor 的问题。于是从实希尔伯特空间任意子集到 $\ell_1$ 的每个 Lipschitz 映射都可延拓到全空间，Lipschitz 常数只有普适的乘性损失，从而解决这一目标下 Ball 的延拓问题。

*手稿*：Metric Markov Cotype Two of $\ell_1$（$\ell_1$ 的度量 Markov 余型二）

## 算子代数

### 285 · Baum–Connes 与 Kadison–Kaplansky 的反例

通过装配映射在有理单射性上的失败与另一个满射性上的失败，推翻无系数约化 Baum–Connes 猜想；一个有限生成无挠的例子见证单射性的失败。另有一个无挠群，其约化群 $C^*$-代数含非平凡投影，推翻 Kadison–Kaplansky 猜想。

*手稿*：Baum–Connes injectivity（Baum–Connes 单射性）· Kadison–Kaplansky counterexample（Kadison–Kaplansky 反例）· Irrational-trace Baum–Connes counterexample（无理迹 Baum–Connes 反例）

### 286 · 格 von Neumann 代数的算术刚性

对与特征零局部域上性质 $(T)$ 格可公度的 ICC 群的标量扭群因子之间、以及任意 ICC 群因子之间的有限指数双模作分类：每个这样的双模都是有限指数子群同构与有限维投射表示所生模型之有限和的加项。该分类还在所述稳定等价意义下恢复群、标量余圈与放大尺度。

*手稿*：Twisted finite correspondences（扭有限对应）· Arithmetic category and stable recovery（算术范畴与稳定恢复）

### 287 · 所有非阿贝尔自由群因子同构

解决自由群因子同构问题：$L(\mathbb{F}_2)\cong L(\mathbb{F}_3)$，从而所有插值自由群因子（含 $L(\mathbb{F}_\infty)$）彼此同构；它们的共同因子的基本群为 $\mathbb{R}_{>0}$。

*手稿*：An isomorphism of the free group factors（自由群因子的一个同构）

### 288 · Kadison 相似猜想

证明 Kadison 相似猜想：从幺复 $C^*$-代数到某希尔伯特空间上算子的每个有界复线性幺同态，在有界可逆算子共轭之后都成为 $\ast$-同态。

*手稿*：Kadison's similarity theorem through uniform derivation estimates（经一致导子估计的 Kadison 相似定理）

### 289 · 强 Kadison–Kastler 猜想

证明同一希尔伯特空间上足够接近的幺 von Neumann 代数，可由任意接近恒等算子的酉元共轭，容差是单位球间算子范数距离意义下的普适常数。反例表明：单侧近包含情形下近恒等共轭不成立，且任意接近的范数可分 $C^*$-代数未必能经环境酉元共轭。

*手稿*：Universal strong Kadison–Kastler stability（普适强 Kadison–Kastler 稳定性）· Near Inclusions of von Neumann Algebras Without Small Spatial Embeddings（无小空间嵌入的 von Neumann 代数近包含）· Close Separable $C^*$-Algebras Without Spatial Conjugacy（无空间共轭的接近可分 $C^*$-代数）

### 290 · Connes 双中心化子猜想与相对双中心化子

对每个可分预对偶的 III$_1$ 型因子与每个忠实正规态，证明 Connes 双中心化子猜想。更一般地，对可分预对偶、存在忠实正规条件期望的 von Neumann 代数包含 $N\subset M$，构造可均的期望子代数 $P\subset N$ 使 $P'\cap c(M)=N'\cap c(M)$，从而解决相对双中心化子猜想。

*手稿*：Core-commutant preservation（核心-中心化子保持）· Modular spectral averages（模谱平均）

### 291 · Toms–Winter 与等变 Jiang–Su 稳定性

对可数离散可均群在简单可分幺无限维核稳定有限 Jiang–Su 稳定 $C^*$-代数上的每个作用，证明等变 Jiang–Su 稳定性，在不对迹动力系统作限制的情况下解决 Szabó 猜想的这一情形。该族还证明幺 Toms–Winter 猜想：在简单可分幺无限维核设定下，严格比较、有限核维数与 Jiang–Su 稳定性三者等价。

*手稿*：Equivariant Jiang–Su Stability for Amenable Actions in the Unital Stably Finite Case（幺稳定有限情形下可均作用的等变 Jiang–Su 稳定性）· Cuntz comparison and absorption（Cuntz 比较与吸收）· Nuclear dimension and Jiang–Su stability（核维数与 Jiang–Su 稳定性）· Uniform property $\Gamma$（一致性质 $\Gamma$）

### 292 · Kirchberg 范数超幂嵌入问题的反例

构造一个显式可分幺满群 $C^*$-代数，它不能幺嵌入任何固定的非零幺核 $C^*$-代数的范数超幂，无论自然数上取哪个自由超滤子。取目标为 $\mathcal{O}_2$ 即对 Kirchberg 范数超幂嵌入问题给出否定答案。

*手稿*：An explicit obstruction to nuclear norm-ultrapower embeddings（核范数超幂嵌入的一个显式障碍）

### 293 · 超不变子空间问题的反例

在每个无限维可分复[希尔伯特空间](https://en.wikipedia.org/wiki/Hilbert_space)上构造非零范数拟幂零算子，使不存在非零真闭子空间在所有与之交换的算子下不变。该构造还在超有限 II$_1$ 型因子中给出没有非平凡不变投影的算子。

*手稿*：Invariant-projection counterexamples for every irrational rotation（每个无理旋转的不变投影反例）· Backward intertwiners and a transitive commutant（后向 intertwiner 与传递中心化子）

### 294 · Kaplansky 拟迹猜想的反例

推翻 Kaplansky 拟迹猜想：构造一个可分幺复 $C^*$-代数，它容许归一化 2-拟迹，而所有这些都是非加性的。其推论是两个幺简单稳定有限 $C^*$-代数可以有真正无限的极小张量积，其中一个因子是 $C_r^*(\mathbb{F}_2)$。

*手稿*：A counterexample to Kaplansky's quasitrace conjecture and failure of tensor-product stable finiteness（Kaplansky 拟迹猜想的反例与张量积稳定有限性的失败）

### 295 · Kadison–Ringrose 上同调猜想

证明复 von Neumann 代数上次数至少为二、系数取在代数自身中的每个有界 Hochschild 余圈都有有界原语。等价地说，所有高阶有界 Hochschild 上同调群为零，从而解决 Kadison–Ringrose 猜想。

*手稿*：Vanishing of higher bounded Hochschild cohomology（高阶有界 Hochschild 上同调的非消没）

### 296 · 有限因子的生成元问题

证明每个可分预对偶的 II$_1$ 型因子都由单个算子生成，等价地由两个自伴算子生成，从而解决生成元问题。更强的结论是：对这类因子的每个不可约包含 $P\subset M$，满足 $M=W^*(P,u)$ 的酉元 $u$ 在迹 2-范数拓扑下构成稠密的 $G_\delta$ 集。

*手稿*：Relative generation and the generator problem for finite factors（相对生成与有限因子的生成元问题）

### 297 · Naimark 问题的 ZFC 反例

给出 Tanaka 的 ZFC 构造的另一种方案：一个幺无限维简单复 $C^*$-代数，具有忠实迹态，且在酉等价意义下恰有一个非零不可约表示。于是无限制的紧算子刻画在不加额外集合论假设时失效；该反例不可分。

*手稿*：A counterexample to Naimark's problem in ZFC（Naimark 问题在 ZFC 中的反例）

### 298 · Voiculescu 自由熵等式猜想的反例

在有迹 von Neumann 代数中构造有界自伴元组，使其微态自由熵与非微态自由熵满足 $-\infty<\chi<\chi^*<\infty$，从而对 Voiculescu 的有限熵等式问题给出否定答案：即使两者都有限，矩阵逼近定义与自由 Fisher 信息定义也不同。

*手稿*：A finite-entropy separation of microstates and nonmicrostates free entropy（微态与非微态自由熵的有限熵分离）

### 299 · Kirchberg–Rørdam 特征判据

非零幺可分复 $C^*$-代数 Jiang–Su 稳定，当且仅当对每个自由超滤子，其范数中心列代数没有特征。这回答 Kirchberg–Rørdam 特征问题：每个这样的无特征代数的无限极小张量幂都 Jiang–Su 稳定，回答 Dadarlat–Toms 问题。

*手稿*：The Kirchberg–Rørdam character criterion（Kirchberg–Rørdam 特征判据）

### 300 · Popa–Vaes 二次强算子铺砌猜想

证明复 von Neumann 代数的每个自伴元相对任一极大阿贝尔子代数都容许强算子铺砌，块数 $O(\varepsilon^{-2})$；范数界在用一个强拓扑下任意接近恒等的投影压缩之后成立，从而解决 Popa–Vaes 二次铺砌猜想。

*手稿*：Approximation paving（逼近铺砌）· Quadratic strong-operator paving（二次强算子铺砌）

### 301 · Razak–Jacelon 稳定化之后的迹锥分类

用扩张下半连续迹权的完整拓扑锥，对与 Razak–Jacelon 代数及紧算子作张量积之后的可分核复 $C^*$-代数作分类，回答 Robert 的迹锥问题；结论覆盖具有任意理想结构以及有限与无限子商的情形。

*手稿*：The trace cone classifies Razak–Jacelon stabilizations（迹锥分类 Razak–Jacelon 稳定化）

### 302 · 极小整数作用的 Phillips–Toms 公式

对无限紧可度量化空间 $X$ 的每个极小同胚 $h$，$\mathrm{C}(X)\rtimes_h\mathbb{Z}$ 的比较半径等于平均维数 $\dim(X,h)$ 的一半（含无穷值）。平均维数为零等价于小边界性质、Jiang–Su 稳定性与有限核维数；此时核维数至多为一。

*手稿*：Boundary-preserving cobordism compression（保边界配边压缩）· Radius equals half mean dimension（半径等于平均维数的一半）

### 303 · 从通常纯无限到强纯无限

对复 $C^*$-代数解决 Kirchberg 与 Rørdam 的通常-强纯无限性问题：对正合代数，只要每个正元的某个固定有限放大具有真无限性即已足够。于是每个具有该性质的可分核代数都吸收 $\mathcal{O}_\infty$，且不需幺性或单性假设。

*手稿*：Weak pure infiniteness and $\mathcal{O}_\infty$ absorption（弱纯无限性与 $\mathcal{O}_\infty$ 吸收）
