---
title: 族目录四：偏微分方程与动力系统
sidebar_position: 5
tags: [AI数学, OpenAI, 偏微分方程, 动力系统, 遍历论, 手稿目录]
---

# 族目录四：偏微分方程与动力系统

共 28 族：偏微分方程 16 族（362–377）、动力系统与遍历论 12 族（143–154）。这一批的覆盖面很宽——从 De Giorgi 猜想在八维的尖锐端点、无穷调和函数的 $C^{1,\alpha}$ 正则性，到 Rokhlin 多重混合、Sinai 正熵猜想、双曲台球、自相似测度的熵率维数公式，另有一篇用 [纳维-斯托克斯方程](@site/docs/math/纳维-斯托克斯方程.md) 的受迫流实现通用计算。

## 偏微分方程

### 362 · 相对论 Vlasov–Maxwell 方程的全局光滑性

对三维单组分相对论 Vlasov–Maxwell 系统证明大初值的全局存在性与唯一性：光滑可容许初值可以是任意的，只要粒子密度紧支撑、电磁场能量有限且各阶导数有界；解在每个有限时间区间上保持光滑。

*手稿*：Global classical solutions of the three-dimensional relativistic Vlasov–Maxwell system（三维相对论 Vlasov–Maxwell 系统的全局经典解）

### 363 · 具精确局部守恒的 Boltzmann 非唯一性

对三维周期硬球 Boltzmann 方程，由同一个非负初值密度构造两个不同的全局熵解：速度支撑有界，质量、能量与绝对熵有限；两者都在 $L^1$ 中强连续，且满足质量、动量与动能的精确局部守恒。

*手稿*：Nonuniqueness with local conservation for the hard-sphere Boltzmann equation（硬球 Boltzmann 方程具局部守恒的非唯一性）· Nonuniqueness for the periodic hard-sphere Boltzmann equation（周期硬球 Boltzmann 方程的非唯一性）

### 364 · Boltzmann 生存期内的动力学极限与涨落

在具有一致 Gaussian 衰减的每个正则动力学区间上，由三维巨正则牛顿气体导出非线性 Boltzmann 方程。稳定的有限程径向位势可以有吸引井与奇异排斥核；需假定初始对排除性与空间可和 Gaussian 密度及梯度界。配套一篇给出有限维硬球 Gaussian 涨落：以精确微观期望为中心，由线性涨落 Boltzmann 方程支配。

*手稿*：Boltzmann–Grad limit for stable radial potentials（稳定径向位势的 Boltzmann–Grad 极限）· Hard-sphere fluctuations（硬球涨落）

### 365 · 由单一边界片联合恢复度量与联络

在一个至少三维的紧连通流形上，平凡 Hermite 二阶丛上光滑度量与光滑酉联络可由任意非空开边界片上的零频测量确定，直到在该片上固定的微分同胚与规范。输入与观测使用同一片边界。对照之下，三维球上不同的、一致正有界可测标量电导率可以有完全相同的全域边界数据。

*手稿*：Determination of a metric and a unitary connection from one boundary patch（由单一边界片确定度量与酉联络）· Smooth anisotropic uniqueness（光滑各向异性唯一性）· Measurable scalar nonuniqueness（可测标量非唯一性）

### 366 · 平面 Mumford–Shah 正则性猜想

对具界忠实数据的约化绝对平面 Mumford–Shah 极小元，解决其内部正则性猜想：局部上不连续集是 $C^{1,\alpha}$ 弧、正则裂纹尖端，或三条弧以 $120^\circ$ 相交；任何紧内部区域只与有限多个全局连通分量相交。

*手稿*：Interior regularity of planar Mumford–Shah minimizers（平面 Mumford–Shah 极小元的内部正则性）

### 367 · 单相 Bernoulli 问题的临界维数

确定七是首个存在非平坦、一次齐次单相 Bernoulli 能量全局极小元的维数。于是极小自由边界直到六维都是光滑的，更高维时其奇点集维数至多 $n-7$。

*手稿*：The critical dimension for one-phase Bernoulli minimizers（单相 Bernoulli 极小元的临界维数）

### 368 · 三维 Ball–Evans 逼近问题

解决三维 Ball–Evans 逼近问题：$\mathbb{R}^3$ 中任意有界域之间的每个 $W^{1,p}$ 同胚（$1\le p<\infty$）都是到同一目标的光滑微分同胚的强 $W^{1,p}$ 极限。

*手稿*：Diffeomorphic approximation, $1\le p\le 2$（微分同胚逼近，$1\le p\le 2$）· Diffeomorphic approximation, $p>2$（微分同胚逼近，$p>2$）

### 369 · 单连通平面域的 hot spots 猜想

证明 Burdzy 单连通 hot spots 猜想的一个严格形式：在每个光滑有界单连通平面域上，第一个正 Neumann 特征值的每个非零特征函数都没有内部临界点，因此所有全局极值都在边界上。允许特征值重数。

*手稿*：Strict hot spots and absence of interior critical points on smooth simply connected planar domains（光滑单连通平面域上的严格 hot spots 与内部临界点的缺失）

### 370 · 次临界 Lane–Emden 与 Hénon–Lane–Emden 猜想

解决次临界 Lane–Emden 猜想及其加权 Hénon 推广：对 $n\ge 2$、$p,q>0$ 与实数 $A,B$，当

$$\frac{n+A}{p+1}+\frac{n+B}{q+1}>n-2$$

时，系统 $-\Delta u=|x|^A v^p$、$-\Delta v=|x|^B u^q$ 没有正的整解（要求解在原点连续、其余处经典）。无需对称性或增长假设。结合已知的径向存在性，对 $n\ge 3$ 与 $A,B>-2$ 得到精确的存在性判据。

*手稿*：The Subcritical Hénon–Lane–Emden Conjecture（次临界 Hénon–Lane–Emden 猜想）

### 371 · 散焦 Schrödinger 方程的稳定爆破

对充分大的奇非线性幂，在 $H^k(\mathbb{T}^{12})$（$k>8$）中构造非空开集，使标量散焦非线性 Schrödinger 方程的解在有限时间爆破。于是在这一超临界区域，有限时间爆破在 Sobolev 扰动下是稳定的。

*手稿*：Stable self-similar blowup for a supercritical defocusing Schrödinger equation on the torus（环面上超临界散焦 Schrödinger 方程的稳定自相似爆破）

### 372 · 光滑各向同性弹性的全局唯一性

证明在 $\mathbb{R}^3$ 中每个有界连通光滑域上，完整的静态边界位移-牵引数据可同时确定光滑实 Lamé 模量，只要闭包上 $\mu>0$ 且 $3\lambda+2\mu>0$。不需要解析性、不需接近常系数，也不需边界附近的先验知识。

*手稿*：Global Uniqueness for the Smooth Isotropic Elasticity Inverse Problem（光滑各向同性弹性反问题的全局唯一性）

### 373 · 三边缘 Coulomb 输运中的非可达性

即使在光滑、相同的空间密度下，最优三粒子 Coulomb 构型也不必是第一粒子的确定性函数：Monge 下确界与 Kantorovich 下确界相等，但 Monge 下确界不可达。同样的现象对每个维数至少为二中的每个反幂 Riesz 指数都出现，只需在该情形选取合适的密度。

*手稿*：A counterexample to the Monge ansatz for the three-marginal Coulomb cost（三边缘 Coulomb 代价下 Monge 拟设的反例）

### 374 · 最优传输映射的尖锐三分之一稳定性

对维数至少为二、具内部的紧凸体上的均匀源测度 $\rho$，二次最优传输映射在固定紧集内的所有目标上一致满足

$$\|T_\mu-T_\nu\|_{L^2(\rho)}\ \le\ C\,W_2(\mu,\nu)^{1/3}.$$

指数是尖锐的，即使对三原子目标也如此，从而推翻 Letrouit 猜想中的平方根界。

*手稿*：Sharp One-Third Stability of Brenier Maps（Brenier 映射的尖锐三分之一稳定性）

### 375 · 八维的 De Giorgi 猜想

在其尖锐的八维端点上证明 De Giorgi 猜想：$\Delta u=u^3-u$ 的每个在某一方向上严格递增的整 $C^2$ 解 $u:\mathbb{R}^8\to(-1,1)$ 只依赖一个线性坐标。一个更强的定理在无能量增长假设下把 $\mathbb{R}^7$ 上所有稳定整解 $v:\mathbb{R}^7\to[-1,1]$ 分类为常值井或平面过渡。

*手稿*：A positive resolution of De Giorgi's conjecture in dimension eight（八维 De Giorgi 猜想的肯定解决）

### 376 · 受迫 Navier–Stokes 流中的通用计算

在固定的平坦三维域上，构造从静止出发的粘性不可压流，使其在光滑外力下执行通用计算：一个可终止的编译器把图灵机与输入译成外力的有限指令程序，当且仅当机器停机时指定粒子到达固定区域。粘性系数固定、为正且可计算。

*手稿*：Finite instructions and shear flows（有限指令与剪切流）· Fixed particle test（固定粒子检验）· Eventually stationary forcing（最终静止的外力）· Geometric programs for solenoidal forcing（螺线管外力的几何程序）· Prefix instructions and incompressible flows（前缀指令与不可压流）· Rapidly vanishing forcing（快速消失的外力）· Velocity-field detection（速度场探测）· Scalar potentials and slow clocks（标量位势与慢时钟）· Incompressible box transport（不可压盒输运）

### 377 · 无穷调和函数的内部 $C^{1,\alpha}$ 正则性

在每个维数 $d\ge 3$ 上，对有界无穷调和函数证明一致的内部 $C^{1,\alpha_d}$ 正则性，指数为正且只依赖维数。梯度在半单位球上的上确界范数与 Hölder 半范数由维数相关常数乘以单位球上的振幅界定。指数不是显式的。

*手稿*：Uniform Interior $C^{1,\alpha}$ Estimates for Infinity-Harmonic Functions（无穷调和函数的一致内部 $C^{1,\alpha}$ 估计）

## 动力系统与遍历论

### 143 · Hilbert 第十六问题的极限环一致界

解决 Hilbert 第十六问题中的一致有界性断言：实平面多项式向量场的孤立周期轨道个数由只依赖其次数的有限常数界定。对经典的五次 Liénard 系统，精确上界是两条极限环。

*手稿*：Uniform limit-cycle bounds（一致极限环界）· Quintic Liénard limit cycles（五次 Liénard 极限环）

### 144 · Banach 简单 Lebesgue 谱问题

在光滑动力系统范围内解决 Banach 简单 Lebesgue 谱问题的保概率形式：标准体积三维环面的一个光滑保体积微分同胚，在其整个复均零 $L^2$ 空间上有简单 Lebesgue 谱——单个实观测量的双边迭代构成该空间的正交基。

*手稿*：A smooth three-torus diffeomorphism with simple Lebesgue spectrum（具简单 Lebesgue 谱的光滑三维环面微分同胚）

### 145 · Rokhlin 多重混合问题

证明每个可逆混合保概率变换都是所有有限阶混合的，对单个变换解决 Rokhlin 多重混合问题：只要所有两两时间间隔都发散，任意有限个可测集的相关就收敛到其测度之积。

*手稿*：Rokhlin's multiple-mixing problem for one transformation（单变换的 Rokhlin 多重混合问题）

### 146 · 标准映射的 Sinai 正熵猜想

证明二维环面上的标准正弦映射对每个充分大的正参数都关于面积有正度量熵，从而对原始族建立 Sinai 的正参数测度猜想，并给出更强的「全参数尾部」结论。

*手稿*：Positive Metric Entropy for the Standard Map at Large Parameters（标准映射在大参数下的正度量熵）

### 147 · 近边界 Birkhoff 猜想

对正曲率的光滑严格凸平面台球解决近边界 Birkhoff 猜想：若一个完整的掠射环带被各自不变的本质曲线连续叶状化，则该台球是椭圆；光滑闭凸焦散的连续物理环带也足够。

*手稿*：Analytic caustic collars（解析焦散环带）· Billiard rigidity（台球刚性）

### 148 · 直线上自相似测度的维数公式

对由有限多个压缩相似映射生成的直线上每个自相似测度，证明 $\dim_H\mu=\min\{1,\ h_{\mathrm{RW}}/\chi\}$，其中 $h_{\mathrm{RW}}$ 是随机复合映射的熵率，$\chi$ 是平均对数压缩率。这在无分离条件下解决熵率维数猜想，允许精确重叠与不等压缩比。

*手稿*：The entropy-rate dimension formula for self-similar measures on the line（直线上自相似测度的熵率维数公式）

### 149 · 弱可逆反应网络的持久性

对每个固定的正常数速率、有限弱可逆质量作用系统证明持久性猜想：每个正化学计量相容类（即使无界）都有公共的紧凸前向不变吸收集，因此该类中所有正轨道最终共享正的下界与有限的上界浓度。

*手稿*：Uniform Permanence in Weakly Reversible Mass-Action Systems（弱可逆质量作用系统中的一致持久性）· Boundedness and persistence of weakly reversible mass-action systems（弱可逆质量作用系统的有界性与持久性）

### 150 · 无理三角台球的弱混合

证明每个至少有一个角相对 $\pi$ 无理的、非退化欧氏三角形中的台球流，关于归一化面积乘均匀方向都是弱混合的。这把遍历性加强到整个无理角类，且无需一般性假设或 Diophantine 限制。

*手稿*：Weak mixing of triangular billiards with an irrational angle（具无理角三角台球的弱混合）· Ergodicity of triangular billiards with an irrational angle（具无理角三角台球的遍历性）

### 151 · Shub 熵猜想的 $C^1$ 反例

构造紧光滑流形上的非可逆 $C^1$ 自映射，拓扑熵为零，但在第二同调上的特征值为 2。这推翻一般 $C^1$ 自映射的同调熵下界：同调增长不必强制正轨道复杂度。

*手稿*：A $C^1$ Counterexample to the Entropy Conjecture（熵猜想的一个 $C^1$ 反例）

### 152 · 零熵不保证光滑正体积模型

构造标准非原子概率空间上的零熵遍历可逆变换，它不可测共轭于任何保持严格正光滑概率密度、定义在紧有限维流形上的 $C^\infty$ 微分同胚。一个例子即排除所有有限维。

*手稿*：A zero-entropy system without a smooth positive-volume model（无光滑正体积模型的零熵系统）

### 153 · Bernoulli 卷积的算术分类

对每个 $\lambda\in(0,1)$，用显式的代数单位有限集给出无穷、单侧逼近条件，对无偏 Bernoulli 卷积的奇异与绝对连续情形作分类。另证 $(1,2)$ 中每个四次 Salem 数的倒数处都奇异，给出倒数 Pisot 参数之外的例子。

*手稿*：Arithmetic classification and non-Pisot singularity for Bernoulli convolutions（Bernoulli 卷积的算术分类与非 Pisot 奇异性）

### 154 · 混合变换的点态多重遍历平均

对每个可逆混合保概率变换与每个有限长度，证明连续多重遍历平均几乎处处收敛；对每个固定的有界函数元组，其极限是各积分的乘积，沿所有正平均长度成立。无需混合速率或概率空间的标准性假设。

*手稿*：Pointwise Multiple Ergodic Averages for Mixing Transformations（混合变换的点态多重遍历平均）· Pointwise convergence of fourfold ergodic averages for mixing transformations（混合变换四重遍历平均的点态收敛）· Triple ergodic averages with distinct integer slopes（不同整数斜率的三重遍历平均）· Pointwise convergence of triple ergodic averages for mixing transformations（混合变换三重遍历平均的点态收敛）
