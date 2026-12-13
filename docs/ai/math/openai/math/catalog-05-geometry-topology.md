---
title: 族目录五：凸几何、微分几何与拓扑
sidebar_position: 6
tags: [AI数学, OpenAI, 凸几何, 微分几何, 手稿目录]
---

# 族目录五：凸几何、微分几何与拓扑

共 63 族：凸几何与度量几何 15 族（087–101）、微分几何 29 族（333–361）、拓扑 19 族（304–321、381）。凸几何一侧把 Mahler 猜想、Petty 投影体积猜想、对数 Brunn–Minkowski、等向常数、覆盖密度这几个经典问题一并收尾；微分几何一侧则从 Yau 单值化、Katok 熵刚性、Blaschke 与 Solomon–Yau 猜想，到近 Lagrangian 猜想与 Arnold 不动点猜想的反例；拓扑一侧则涉及 Hilbert–Smith 猜想、光滑四维 Poincaré 猜想、Kervaire 不变量、色度同伦论与高维 Borel 刚性。

## 凸几何与度量几何

### 087 · Mahler 猜想与辛宽度

在每个维数上解决对称与非对称几何 Mahler 猜想：Hanner 多胞体与单纯形分别是体积积的极小元，且所有等号情形都已分类。相应的尖锐泛函 Mahler 不等式也成立。对 $n\ge 2$，维数为 $2n$ 的每个对称极积 $K\times K^\circ$ 的 Gromov 宽度为 4。

*手稿*：Symmetric Mahler equality cases（对称 Mahler 等号情形）· General Mahler conjecture（一般 Mahler 猜想）· Symplectic balls in polar products（极积中的辛球）

### 088 · Petty 投影体积猜想与单纯形反例

在尚未解决的维数 $n\ge 4$ 上证明 Petty 投影体积猜想：在体积固定时，椭球唯一地极小化投影体体积。另建立完整的 Lutwak–Petty 投影不等式。与之相对，在每个充分大的维数中，单纯形之积在归一化投影体体积上都以指数因子超过 Brannen 提出的单纯形上界。

*手稿*：Petty's projection-volume conjecture（Petty 投影体积猜想）· Product counterexample to simplex maximum（对单纯形极大值的乘积反例）

### 089 · 平面图与有界树宽图的有界失真 $L_1$ 嵌入

解决 Gupta–Newman–Rabinovich–Sinclair 猜想的平面与有界树宽情形：有限连通图（边长任意正）的最短路度量可嵌入实 $L_1$，平面图有普适失真，有界树宽图的失真只依赖树宽。相应的多商品流-割间隙一致有界。

*手稿*：Planar graph embeddings（平面图嵌入）· Bounded-treewidth embeddings（有界树宽嵌入）

### 090 · 三角格的普适最优性

证明在密度为一的中心圆盘平面构型中，对平方距离的每个非负完全单调位势，三角格都极小化每粒子能量的下极限。它在 $0<s<2$ 时还极小化单位背景重整化的 Riesz 能量与 Coulomb 能量，从而解决 Sandier–Serfaty 与二维 Brauchart–Hardin–Saff 关于最优球面对数能量线性项的猜想。

*手稿*：Atomic certificate（原子证书）· Universal optimality（普适最优性）· Fourier circle-packing certificate（傅里叶圆堆证书）· Coulomb renormalized energy（Coulomb 重整化能量）

### 091 · 对数 Brunn–Minkowski 猜想

在每个维数上对原点对称凸体证明对数 Brunn–Minkowski 不等式，并对所有偶对数凹 Radon 测度证明标量伸缩的 B-猜想。对 Lebesgue 体积，另在全维原点对称凸体上对 $0<p<1$ 证明加性 $L^p$ Brunn–Minkowski 不等式。

*手稿*：The logarithmic Brunn–Minkowski conjecture（对数 Brunn–Minkowski 猜想）

### 092 · 凸体覆盖密度的最优阶

确定最优最坏情形覆盖密度为 $\Theta(n\log n)$，对格覆盖与无限制平移覆盖都成立：$\mathbb{R}^n$（$n\ge 2$）中每个凸体都容许密度不超过 $Cn\log n$ 的格覆盖；而每个充分大维数中的中心对称例子即使去掉格限制也至少需要 $cn\log n$，$c,C>0$ 为绝对常数。

*手稿*：Single-lattice covering bound（单格覆盖界）· Translative covering densities（平移覆盖密度）

### 093 · 次 Gaussian 对数凹测度的无维数对数 Sobolev 不等式

对线性边缘一致次 Gaussian 的中心对数凹密度证明无维数对数 Sobolev 不等式，常数由线性次 Gaussian 参数平方的普适倍数界定。

*手稿*：Subgaussian logarithmic Sobolev inequality（次 Gaussian 对数 Sobolev 不等式）

### 094 · $L^p$ 中的次多项式维数归约

对每个固定的 $1<p<\infty$ 与失真 $D>1$，实 $L^p$ 中每个 $n$ 点子集都可嵌入 $\ell_p$，失真不超过 $D$，维数 $d=n^{o(1)}$，从而对 $p\ne 2$ 回答 Naor 的次线性维数问题。与之对照，精确嵌入在 $p\ne 2$ 时最坏情形需要维数 $\Theta(n^2)$。

*手稿*：Subpolynomial dimension reduction in $L^p$（$L^p$ 中的次多项式维数归约）

### 095 · 无半定提升的双曲锥

推翻投影 Lax 猜想：存在不是谱面体的影（spectrahedral shadow）的双曲锥。这些例子不容许任何精确的有限仿射半定提升，无论辅助变量个数与所用实系数如何。这也推翻了「每个双曲锥都是谱面体」的广义 Lax 猜想。

*手稿*：Hyperbolicity Cones Without Semidefinite Lifts（无半定提升的双曲锥）· A nonspectrahedral hyperbolicity cone（一个非谱面体的双曲锥）· An Exact Semidefinite Lift of a Nonspectrahedral Hyperbolicity Cone（非谱面体双曲锥的精确半定提升）

### 096 · Gaussian 螺旋桨猜想

证明任意有限可测划分的 Gaussian 一阶矩平方和不超过 $9/(8\pi)$；维数至少为二时，三个夹角为 $2\pi/3$ 的平面扇区经正交延拓可达该界。与另立的 Unique Games 定理合并，即证明对固定 $k\ge 3$、有理中心正半定输入，恒等目标核聚类问题中改进损失因子 $(8\pi/9)(1-1/k)$ 是 NP 难的。

*手稿*：The Gaussian propeller bound in every dimension（每个维数的 Gaussian 螺旋桨界）

### 097 · 欧氏 Steinitz–Bergström 猜想

证明 $\mathbb{R}^d$ 欧氏单位球中的任意有限序列都容许一种符号选择，使每个部分和落在 $Cd$ 之内，且与序列长度无关。于是每个零和族都可重排，使无符号部分和有同样的界。匹配的下界给出最优阶 $S_2(d)=\Theta(\sqrt{d})$。

*手稿*：The Euclidean Steinitz–Bergström theorem（欧氏 Steinitz–Bergström 定理）

### 098 · Lang–Plaut 问题的否定答案

每个无限维实 Banach 空间都含一个紧的双倍集，它不能双 Lipschitz 嵌入任何有限维赋范空间；双倍常数为普适常数。这否定回答 Lang–Plaut 问题，即使对希尔伯特空间的紧子集也成立。

*手稿*：A doubling Hilbert subset with no finite-dimensional bi-Lipschitz embedding（无有限维双 Lipschitz 嵌入的双倍希尔伯特子集）

### 099 · 编辑距离嵌入 $\ell_1$ 的尖锐失真

确定把长度不超过 $d$ 的词上编辑距离嵌入实 $\ell_1$ 的最小失真为 $\exp(\Theta(\sqrt{\log d\log\log d}))$；插入、删除、替换的代价均为单位。常数对所有至少含两个符号的有限字母表一致，即使字母表随 $d$ 增长；二元字母已能强制该下界。

*手稿*：Matching bounds（匹配的界）· Finite circles（有限圆）· Tree constructions（树构造）

### 100 · Bang 圆柱覆盖界的反例

用有限多个具紧三角正交底的圆柱覆盖整个闭正则四面体，使总表面积小于其最小正交投影面积的一半。这在三维推翻了 Bang 的半面积圆柱覆盖界以及更强的按方向归一化猜想。

*手稿*：Angular cylinder covers（角圆柱覆盖）· Ruled-set approximation（直纹集逼近）· Slope-field perturbations（斜率场扰动）· Radial-sweep approximation（径向扫描逼近）

### 101 · 等向常数的尖锐单纯形猜想

证明单纯形在每个维数中都唯一地极大化凸体的等向常数，解决强等向常数猜想。另建立对数凹概率密度的尖锐熵下界，等号恰在单边指数律之积的可逆仿射像处取得。

*手稿*：A sharp entropy bound and the simplex inequality for isotropic constants（尖锐熵界与等向常数的单纯形不等式）

## 微分几何

### 333 · 曲面到 $\mathbb{R}^4$ 的光滑等距浸入

每个闭光滑 Riemann 曲面都容许到 $\mathbb{R}^4$ 的光滑等距浸入，解决四维等距浸入问题的闭曲面形式。结论覆盖不可定向曲面与任意 Gaussian 曲率的度量。

*手稿*：Smooth isometric immersions of closed surfaces into Euclidean four-space（闭曲面到欧氏四空间的光滑等距浸入）

### 334 · 无 $\mathbb{R}^3$ 局部浸入的光滑曲面度量

在 $(-1,1)^2$ 上构造光滑正定度量，使原点的任何邻域都不能光滑等距浸入 $\mathbb{R}^3$。这对无限制的光滑局部等距实现问题给出否定答案，即使缩小邻域也无法挽救。

*手稿*：A Smooth Metric with No Local Isometric Immersion into Three-Space（无到三维空间局部等距浸入的光滑度量）

### 335 · Gromov 的积分标量曲率不等式

对每个闭连通可定向光滑 $n$ 流形（$n\ge 3$）与每个光滑度量，证明

$$\int_M (\mathrm{Scal}^-_g)^{n/2}\,dV_g\ \ge\ a_n\,\lVert M\rVert,$$

其中 $\mathrm{Scal}^-_g=\max\{0,-\mathrm{Scal}_g\}$，$\lVert M\rVert$ 为实单纯体积，$a_n>0$ 只依赖维数。另证正标量曲率下的有理非本质性，解决 Gromov–Lawson 猜想：闭非球流形上每个非负标量曲率度量都是平坦的。

*手稿*：An integral scalar curvature bound for real simplicial volume（实单纯体积的积分标量曲率界）· Positive scalar curvature forces rational inessentiality（正标量曲率强制有理非本质性）

### 336 · 谱标量曲率与余维二宽度

每个完备连通无边光滑 $n$ 流形（$n\ge 3$），若作为二次型不等式满足 $-4\Delta+\mathrm{Scal}\ge 1$，则存在到维数至多 $n-2$ 的单纯复形的连续映射，其每个纤维的直径在原始度量下只由 $n$ 界定。这把 Gromov 的宽度结论加强到谱标量曲率。闭正标量曲率流形的万有覆盖在每个 $n\ge 2$ 时连续宏观维数也至多 $n-2$。

*手稿*：Spectral scalar curvature and uniform Urysohn width（谱标量曲率与一致 Urysohn 宽度）· Spectral scalar curvature and Urysohn width in dimension three（三维的谱标量曲率与 Urysohn 宽度）· Positive scalar curvature and uniform codimension-two width（正标量曲率与一致余维二宽度）

### 337 · Cartan–Hadamard 等周与 CAT(0) 填充

在每个维数上证明广义 Cartan–Hadamard 等周不等式：截面曲率不超过 $\kappa\le 0$ 的完备单连通流形中，每个有限体积有限周长的集合都满足与等体积模型球的尖锐比较；$\kappa=0$ 时有界正体积的等号区域是欧氏球。另对紧支撑整 $n$-链（$n\ge 2$）在任意 proper CAT(0) 空间中证明尖锐欧氏填充界。

*手稿*：Cartan–Hadamard isoperimetry and rigidity（Cartan–Hadamard 等周与刚性）· Sharp integral fillings in CAT(0) spaces（CAT(0) 空间中的尖锐整填充）

### 338 · Yau 单值化猜想

证明 Yau 单值化猜想：每个具有严格正全纯双截曲率的完备连通非紧 Kähler 流形都双全纯等价于 $\mathbb{C}^n$。

*手稿*：Uniformization of complete Kähler manifolds with positive bisectional curvature（正双截曲率完备 Kähler 流形的单值化）

### 339 · Katok 熵刚性猜想

对维数至少为三、截面曲率严格为负的闭连通 Riemann 流形证明 Katok 熵刚性猜想：测地流的归一化 Liouville 测度极大化熵，当且仅当度量局部对称。

*手稿*：Entropy equality and local symmetry in negative curvature（负曲率中的熵等号与局部对称性）

### 340 · 近 Lagrangian 猜想的反例

推翻无限制的近 Lagrangian 猜想：对某个充分大的偶 $N$，在 $T^*(S^9\times S^{N-1})$ 中构造闭精确嵌入 Lagrangian，它与底流形微分同胚，却不与零截面 Hamilton 同痕。

*手稿*：A counterexample to the nearby Lagrangian conjecture（近 Lagrangian 猜想的一个反例）

### 341 · Donaldson 超辛形变猜想

以保上同调的形式证明 Donaldson 超辛形变猜想：闭连通可定向四维流形上每个光滑闭二形式正三元组（按 $\int\omega_i\wedge\omega_j=\delta_{ij}$ 归一化）都可经过正闭三元组形变到超 Kähler 三元组，同时保持三个上同调类。任何正三元组都可先用常数线性变换归一化。

*手稿*：Deforming hypersymplectic four-manifolds to hyperkähler triples（把超辛四维流形形变到超 Kähler 三元组）

### 342 · Donaldson 的驯服-相容猜想

证明 Donaldson 的驯服-相容猜想：闭四维流形上每个被辛形式驯服的光滑近复结构都容许相容的辛形式。近复结构保持不变，形式的同调类可以改变。

*手稿*：Taming implies compatibility on four-manifolds（四维流形上驯服蕴含相容）

### 343 · 高维辛球装填的尖锐判据

在每个维数 $2n\ge 6$ 上对任意容量解决 Siegel–Yao 猜想：容量为 $R_1,\dots,R_k$ 的有限多个闭辛球可不相交地嵌入容量为 $R$ 的开球，当且仅当 $\sum_i R_i^n<R^n$ 且对每对不同的 $i,j$ 有 $R_i+R_j<R$。

*手稿*：Symplectic Ball Packings in Higher Dimensions（高维辛球装填）

### 344 · 度量 Blaschke 猜想

证明度量 Blaschke 猜想：每个正维数、单射半径等于直径的闭连通 Riemann 流形，在伸缩之下都是标准紧秩一对称空间。

*手稿*：The metric Blaschke theorem（度量 Blaschke 定理）

### 345 · 球面与三维流形上的无穷多闭测地线

证明 $S^n$（$n\ge 2$）上每个光滑 Riemann 度量都有无穷多条素闭测地线，且像两两不同。同样结论对容许有限光滑球面覆盖的每个闭流形、以及每个闭三维流形成立，无需可定向性或非退化性限制。

*手稿*：Infinitely many closed geodesic images on every Riemannian sphere（每个 Riemann 球面上无穷多闭测地线像）

### 346 · 稳定整变量体奇点集的尖锐界

证明欧氏开集中每个稳定整 $m$-变量体的奇点集 Hausdorff 维数至多 $m-1$，这在每个正维数与余维数上都是尖锐界。在圆球面上，该族还证明几乎处处正则性：奇点集的 $m$ 维 Hausdorff 测度为零。

*手稿*：A Codimension-One Bound for the Singular Set of a Stationary Integral Varifold（稳定整变量体奇点集的余维一界）· Almost-everywhere regularity of stationary integral varifolds（稳定整变量体的几乎处处正则性）

### 347 · Arnold 不动点猜想强形式的反例

推翻非退化 Hamilton 不动点的稳定 Morse 下界：在实维数 22 的单连通闭 Kähler 流形上，低于稳定 Morse 数的亏损可以无界。另一个复二次三维簇上的 Hamilton 微分同胚恰有三个不动点，少于每个光滑函数所需的四个临界点。

*手稿*：Hamiltonian Fixed Points Below the Stable Morse Number in Dimension Twenty-Two（二十二维中低于稳定 Morse 数的 Hamilton 不动点）· Sharpness of the Cyclic Integral Floer Bound Below the Stable Morse Number（循环积分 Floer 界在稳定 Morse 数之下的尖锐性）· Hamiltonian Fixed Points Below the Stable Morse Number（低于稳定 Morse 数的 Hamilton 不动点）· Nondegenerate Morse-number counterexample（非退化 Morse 数反例）· Three fixed points on the symplectic quadric threefold（辛二次三维簇上的三个不动点）

### 348 · 非负曲率 Einstein 四维流形与拓扑间隙

对正 Einstein 常数、非负截面曲率的闭连通 Einstein 四维流形作分类：在伸缩之下，其万有 Riemann 覆盖是圆 $S^4$、Fubini–Study $\mathbb{CP}^2$，或等圆二维球之积。闭单连通非负曲率四维流形，只要其无迹 Ricci 曲率的尺度不变 $L^2$ 范数低于某普适正常数，就微分同胚于这三者之一。

*手稿*：Zero-Plane Rigidity for Einstein Four-Manifolds（Einstein 四维流形的零平面刚性）· An $L^2$ Einstein Gap for Nonnegatively Curved Four-Manifolds（非负曲率四维流形的 $L^2$ Einstein 间隙）· Positively curved Einstein four-manifolds（正曲率 Einstein 四维流形）

### 349 · Solomon–Yau 最小体积猜想

对圆球面中的极小超曲面证明 Solomon–Yau 最小体积猜想：对每个 $m\ge 2$，到单位球面 $S^{m+1}$ 的闭连通极小浸入若像非全测地，其体积（计及覆盖重数）至少等于最小的极小 Clifford 积的体积。

*手稿*：The Solomon–Yau least-volume theorem（Solomon–Yau 最小体积定理）

### 350 · Yau 节点猜想：曲面与反例

在每个固定光滑闭曲面上证明尖锐的 $C\lambda$ 节点长度上界，从而在该情形完成 Yau 猜想。该上界对三维与四维的固定光滑度量失效，包括 $S^3$ 上任意接近圆的度量。在五维，节点测度对某个固定 $\varepsilon_0>0$ 可以增长得比 $\lambda^{1/2+\varepsilon_0}$ 更快，连任意小的幂损失也被排除。

*手稿*：Sharp surface nodal length（尖锐曲面节点长度）· Smooth upper-bound counterexamples in dimensions 3–4（三维与四维的光滑上界反例）· Power-law violations of Yau's upper bound（对 Yau 上界的幂律违反）

### 351 · 标量曲率检测四维 Ricci 流奇点

证明闭四维流形上的光滑 Ricci 流可越过任何标量曲率一致有界的有限时间延伸；而一个高维反例在有限最大时间处标量曲率有界、全曲率无界，从而推翻无限制的标量曲率延伸猜想。

*手稿*：Finite-time curvature blowup（有限时间曲率爆破）· Four-dimensional smooth extension（四维光滑延伸）· Ricci-flat tree inequality（Ricci 平坦树不等式）

### 352 · Calabi 流的有限时间奇点

通过构造 $\mathbb{CP}^{10}$ 上一个光滑 $U(10)$ 不变的 Kähler 度量，使 Calabi 流产生有限时间奇点，推翻 Chen 的 Calabi 流光滑长期存在猜想。该度量位于 Fubini–Study 类中，因此失败甚至发生在含有常标量曲率度量的类里。

*手稿*：A finite-time singularity of Calabi flow on projective space（射影空间上 Calabi 流的有限时间奇点）

### 353 · 仿射 Bernstein 刚性的尖锐维数阈值

证明三维至九维的每个光滑局部一致凸、对其诱导欧氏度量完备的仿射极大图都是椭圆抛物面。十维存在光滑非二次整例子，使这一范围是尖锐的。在三维至九维，对仿射 Berwald–Blaschke 度量完备的连通开局部一致凸仿射极大超曲面也成立抛物面分类。

*手稿*：A Smooth Nonquadratic Entire Affine Maximal Graph in Dimension Ten（十维的光滑非二次整仿射极大图）· The affine Bernstein theorem in dimensions three through nine（三维至九维的仿射 Bernstein 定理）

### 354 · 立方三维环面中的等周区域

确定单位立方平坦三维环面的等周剖面，并分类每个有限周长极小元：球、绕最短闭测地线的圆管、坐标板及其补集。相变体积为 $4\pi/81$ 与 $1/\pi$，在每个相变处恰有相邻两类同时极小。

*手稿*：The Isoperimetric Conjecture for the Cubic Flat Three-Torus（立方平坦三维环面的等周猜想）

### 355 · 首次曲面奇点处的切流唯一性

对 $\mathbb{R}^3$ 中无边光滑紧连通嵌入曲面的平均曲率流，证明首次奇异时刻的切流唯一性：在每个奇点，所有定心后向切流在原始环境坐标下于每个负时刻作为面积测度一致，无需平均凸性或指定切模型。

*手稿*：Uniqueness of tangent flows at the first singular time of embedded surface mean-curvature flow（嵌入曲面平均曲率流首次奇异时刻切流的唯一性）

### 356 · Gigli 的 Alexandrov 曲率刻画

证明 Gigli 猜想：在每个整数维数 $n\ge 2$ 中，Alexandrov 曲率至少为 $\kappa$ 等价于以 $\mathcal{H}^n$ 为参考测度的满支撑 $\mathrm{RCD}((n-1)\kappa,n)$ 条件，加上在原始全局检验类中分布意义下截面曲率至少为 $\kappa$。该 RCD 条件不作约化。

*手稿*：Distributional curvature characterization（分布曲率刻画）· Weak Hessian bounds（弱 Hessian 界）

### 357 · 每个正则 RCD 点处的双 Lipschitz 坐标

证明非塌缩 $\mathrm{RCD}(K,n)$ 空间（$K\in\mathbb{R}$、整数 $n\ge 2$）的每个正则点都有开邻域双 Lipschitz 同胚于 $\mathbb{R}^n$ 的开子集。正则性要求所有定心切锥为欧氏，参考测度恰为 $\mathcal{H}^n$，坐标卡以点依赖的有限常数比较环境距离。

*手稿*：Bi-Lipschitz Coordinates at Regular Points of Noncollapsed RCD Spaces（非塌缩 RCD 空间正则点处的双 Lipschitz 坐标）

### 358 · 无共轭点但无非正曲率度量的三维流形

构造闭连通可定向光滑三维流形，它容许无共轭点的度量，却不容许非正截面曲率的度量。这在三维就已对「前一存在性蕴含后一存在性」给出否定答案。

*手稿*：A Three-Manifold Without Conjugate Points and Without a Nonpositively Curved Metric（无共轭点且无非正曲率度量的三维流形）

### 359 · 负 Kähler 曲率但无有界全纯坐标

在 $\mathbb{C}^3$ 中构造可缩域，它具有完备负拼挤 Kähler 度量却没有有界全纯坐标，推翻该设定下的有界域单值化。另一个高维例子的截面曲率至多 $-1$，其上有界全纯函数只有常数，且曲率不是下有界的。

*手稿*：Negatively pinched Kähler threefold（负拼挤 Kähler 三维流形）· Holomorphic Liouville property（全纯 Liouville 性质）

### 360 · Villani 凸性猜想与正则最优传输

在维数至少为二、满足弱 Ma–Trudinger–Wang 曲率条件的每个闭连通 Riemann 流形上，证明所有切映射单射域都是凸的，从而在该设定下解决 Villani 猜想。对上下有界的可测概率密度之间的平方距离传输，最优映射及其逆都是 Hölder 连续的。

*手稿*：Support and convex injectivity domains（支集与凸单射域）· Uniform bi-Hölder transport（一致双 Hölder 传输）

### 361 · 对 Yau 调和维数界的反例

推翻 Yau 提出的、关于非负 Ricci 曲率流形上整数增长调和函数的欧氏维数界：对每个充分大的整数 $k$，$\mathbb{R}^3$ 上某个完备光滑度量至少有 $(k+2)^2$ 个增长不超过 $k$ 的独立调和函数，超过欧氏空间的 $(k+1)^2$。度量可以依赖 $k$。

*手稿*：Even-dimensional counterexample（偶维反例）· Three-dimensional counterexample（三维反例）

## 拓扑

### 304 · 每个维数的 Hilbert–Smith 猜想

每个忠实、联合连续作用在连通有限维拓扑流形上的局部紧第二可数 Hausdorff 群都是 Lie 群。这在所有有限维、无边第二可数 Hausdorff 流形上证明了 Hilbert–Smith 猜想。

*手稿*：The Hilbert–Smith conjecture in every finite dimension（每个有限维的 Hilbert–Smith 猜想）

### 305 · 圆盘嵌入与 Wall 流形猜想的反例

无限制的四维圆盘嵌入猜想失效：带框代数对偶球不足以得到互不相交的局部平坦张成圆盘。特别地，自由群 $F_2$ 在 Freedman–Quinn 意义下不是「好」的。另构造一个有限表示的四维整 Poincaré 对偶群，它有有限分类空间，却不是任何闭非球拓扑四维流形的基本群，从而推翻 Wall 的猜想。

*手稿*：Boundary-only obstruction（四维圆盘嵌入的纯边界障碍）· Marked tensor obstruction（带标记张量障碍）· PD4 group without aspherical manifold model（无非球流形模型的 PD4 群）

### 306 · $S^3$ 中纽结的纯装饰手术猜想

$S^3$ 中非平凡光滑纽结上不同的 Dehn 手术斜率，永不产生保定向同胚的流形，这证明纯装饰手术猜想；结论包含子午线斜率。

*手稿*：Purely cosmetic surgery on knots in the three-sphere（三维球中纽结的纯装饰手术）

### 307 · 极大粗装配映射有理单射性的失败

构造一个一致离散、有界几何的空间，其极大粗装配映射不是有理单射的。例子是一致有界度有限连通图的粗不交并，具有无限阶核类。配套一篇给出约化粗装配的类似失败，从而推翻有理粗 Novikov 猜想。

*手稿*：Failure of rational injectivity for maximal coarse assembly（极大粗装配有理单射性的失败）· A counterexample to the coarse Novikov conjecture（粗 Novikov 猜想的反例）

### 308 · 素数可变时每个高度的 Smith–Toda 复形

对每个 $n\ge 0$，在依赖 $n$ 的素数 $p$ 处构造有限 Smith–Toda 谱，使 Brown–Peterson 同调为 $BP_*/(p,v_1,\dots,v_n)$ 并带典范余模结构。因此只要允许素数变化，Smith–Toda 复形在每个高度都存在；一个显式例子在 $p=1009$ 处实现 $V(4)$。

*手稿*：Varying primes（变化的素数）· $V(4)$ at prime 1009（素数 1009 处的 $V(4)$）

### 309 · 素数三处的 Kervaire 不变量问题

在素数三处解决奇素数 Kervaire 不变量问题：模三 Adams 谱序列中恰有指标 0、2、3 的标准类存活，分别在干 10、106、322 处。每个存活的检测陪集都含一个加法阶恰为三的元素。

*手稿*：The Kervaire invariant problem at the prime three（素数三处的 Kervaire 不变量问题）

### 310 · 有理同调中的 Quillen 猜想

对每个有限群与每个素数证明 Quillen 猜想的有理同调形式：若 $G$ 的最大正规 $p$-子群平凡，则非平凡初等阿贝尔 $p$-子群的偏序集有非零增广约化有理同调，因而不可缩。

*手稿*：Rational homology and Quillen's conjecture（有理同调与 Quillen 猜想）

### 311 · Chai 的不变量理想猜想

对有限剩余域上的 Lubin–Tate 形变环，在每个素数与正高度 $n$ 上证明 Chai 的不变量理想猜想。经 Barthel–Heard–Naumann 的蕴含关系，这证明 Hovey–Strickland 猜想：可对偶的 $K(n)$-局部谱恰有 $n+2$ 个厚张量理想，其 Balmer 谱是 $n+1$ 个点的链。

*手稿*：Stabilizer orbits and thick tensor ideals of dualizable $K(n)$-local spectra（稳定子轨道与可对偶 $K(n)$-局部谱的厚张量理想）

### 312 · Grothendieck 同伦假设

对 Ara–Henry 约定下每个 Grothendieck 余调器的 $\infty$-群胚，证明 Grothendieck 同伦假设：这些代数对象可恢复空间的同伦论。

*手稿*：The Grothendieck homotopy hypothesis via elementary expansions（经初等展开的 Grothendieck 同伦假设）

### 313 · $K(n)$-局部球的有限生成

回答 Hovey 与 Hovey–Strickland 的逐次有限性问题：对每个素数、正高度与整数次，$K(n)$-局部球的每个同伦群都是有限生成 $\mathbb{Z}_p$-模。对任意有限 $p$-局部谱作 $K(n)$-局部化后也有同样结论。

*手稿*：Finite generation for the $K(n)$-local sphere（$K(n)$-局部球的有限生成）

### 314 · 有限 $p$-群的色度 Smith 不动点问题

对有限 $p$-群 $G$ 的每个子群 $H$，确定从几何 $H$-不动点到几何 $G$-不动点的最优色度损失。在每个非负高度，损失等于从 $H$ 到 $G$ 且商为循环群的最短次正规链长度；每个商不论阶数只计一次，有限谱见证尖锐性。

*手稿*：Cyclic length and chromatic fixed-point loss（循环长度与色度不动点损失）

### 315 · 四维 Singer 猜想

证明每个闭连通非球拓扑四维流形万有覆盖的 $L^2$-Betti 数在二次以外为零。更一般地，对每个形维数为四的有限连通非球整 Poincaré 复形也有同样结论，从而在更广的类中证明四维 Singer 猜想。

*手稿*：The Singer conjecture in dimension four（四维的 Singer 猜想）

### 316 · Curtis 猜想

证明 Curtis 猜想：球面正次模二稳定 Hurewicz 像由 Hopf 不变量为一的类 $\eta,\nu,\sigma$ 与存在的 Kervaire 不变量为一的类的像张成。

*手稿*：The Stable Hurewicz Image of the Sphere at Two（球面在二处的稳定 Hurewicz 像）

### 317 · 每个严格高维中的 Thomason 模型结构

解决 Ara–Maltsiniotis 猜想：对每个 $n\ge 1$ 与 $n=\omega$，小的严格球状 $n$-范畴都容许与单纯集 Quillen 等价的 proper 组合 Thomason 模型结构。因此严格高维范畴在所述每个维数上都能建模空间的同伦论。

*手稿*：Thomason Model Structures in Every Strict Higher Dimension（每个严格高维中的 Thomason 模型结构）

### 318 · 色度分裂：反例与滤链

对素数 $p\ge 5$ 推翻高度三的强色度分裂，并对导出 $p$-完备球面在高度 $p$（$p\ge 5$）与 $p+1$（$p\ge 7$）处推翻弱分裂。但另一方面，对 $n\ge 1$ 与 $p>n+1$，交叠 $L_{n-1}L_{K(n)}S^\wedge_p$ 容许由预测的局部化球面片段构成的 $2n$ 级滤链。在高度三、素数三处，即使在导出完备球面上的 $E(2)$-局部模范畴中，由这类片段作有限装配也失败。

*手稿*：Filtered splitting at generic primes（一般素数处的滤过分裂）· Height-three filtration and attachments（高度三滤链与附着）· Rational obstruction to strong splitting（强分裂的有理障碍）· Finite assembly failure at prime three（素数三处的有限装配失败）· Weak chromatic splitting counterexamples（弱色度分裂反例）

### 319 · 高度二处 Hahn–Wilson 猜想的反例

在色度高度二上反驳 Hahn–Wilson 猜想：对每个充分大的素数 $p$，构造精确 $f_p$-型为二的连通 $p$-完备谱，它不能由完备 $BP\langle 2\rangle$ 经有限多次和、平移、锥与收缩构造出来。这些例子仍满足有限与望远镜局部化的比较。

*手稿*：Counterexamples to the Hahn–Wilson conjecture at height two（高度二处 Hahn–Wilson 猜想的反例）

### 320 · Borel 刚性的四维反例

构造互相同伦等价但不同胚的闭连通非球拓扑四维流形，其基本群是共同的词语双曲群。这即使在同胚存在性形式上也不成立，从而在四维推翻 Borel 猜想。

*手稿*：Nonhomeomorphic closed aspherical four-manifolds with the same homotopy type（同伦型相同却不同胚的闭非球四维流形）

### 321 · Wall 有限 D(2) 猜想的反例

构造有限连通三维 CW 复形，其万有覆盖在二次以上无整同调，第三上同调对每个局部系数模都为零，却没有有限二维同伦模型。这推翻 Wall 的有限 D(2) 猜想；该例的基本群无限。

*手稿*：A Counterexample to Wall's D(2) Problem（Wall D(2) 问题的反例）

### 381 · 异种四维球面与光滑 Poincaré 猜想

光滑四维 Poincaré 猜想为假。Khovanov 同调检测出异种四维球面，且无论怎样作柄分解，都需要一维柄与三维柄；它还检测出标准 $S^4$ 中一个光滑打结的二维球面，其纽结群为无限循环群。非阿贝尔单极子次数给出 $S^4$ 的无穷多个两两不微分同胚的光滑化，其 Yamabe 不变量至多为 $-8\sqrt{2}\,\pi$；其中一个的不变量恰为 $-8\sqrt{2}\,\pi$，且不由任何共形类取得。该球面在定向光滑同伦四维球面的连通和幺半群中生成一个自由循环子幺半群，整个幺半群不是有限生成的。在一族无限例子中，若两个和的指标集合无公共元素，则除非两者皆空，它们不微分同胚——即使允许重复并忘记定向。

*手稿*：Khovanov homology（Khovanov 同调检测的异种四维球面）· Skein width（四维中的粘合、扫描算子与 skein 宽度）· Knotted two-sphere（打结的二维球面）· Monopole degrees（单极子次数）· Exact Yamabe invariant（精确 Yamabe 不变量）· Connected sums（连通和）
