---
title: 族目录七：代数、数理逻辑与群论
sidebar_position: 8
tags: [AI数学, OpenAI, 代数, 数理逻辑, 群论, 手稿目录]
---

# 族目录七：代数、数理逻辑与群论

共 38 族：代数 18 族（193–210）、数理逻辑 6 族（240–245）、群论 14 族（246–259）。这一批的分布很有意思：代数与群论一侧反例密集（Kaplansky 零因子、小 Cohen–Macaulay 模、Kurosh 除环、Eilenberg–Ganea、Thompson 群 $F$ 非可均、Boone–Higman），逻辑一侧则多为正面定理（图灵度刚性、划分原理不蕴含选择、弱正规化蕴含强正规化）。

## 代数

### 193 · Serre 交重数猜想

对任意正则局部环上非零有限生成模，只要 $M\otimes_R N$ 有有限长度且 $\dim M+\dim N=\dim R$，就证明 Serre 交重数 $\chi_R(M,N)$ 的严格正性，解决该正性猜想，含分歧的混合特征情形。

*手稿*：Positivity of Serre's Intersection Multiplicity（Serre 交重数的正性）

### 194 · Lech 重数猜想

对非零 Noether 局部环之间的每个平坦局部同态，证明 $e(R)\le e(S)$，其中 $e$ 为 Hilbert–Samuel 重数。这在每个维数与特征上解决 Lech 猜想。

*手稿*：Lech's multiplicity conjecture（Lech 重数猜想）

### 195 · 小 Cohen–Macaulay 模猜想的反例

构造 $\mathbb{C}$ 上三维完备 Noether 正规局部整环，它没有非零有限生成极大 Cohen–Macaulay 模。另有一个在 $\mathbb{C}$ 上本质有限型的二维局部整环具有同样性质，从而推翻小 Cohen–Macaulay 模猜想的整环形式。

*手稿*：A Complete Local Domain without a Small Cohen–Macaulay Module（无小 Cohen–Macaulay 模的完备局部整环）

### 196 · Kaplansky 零因子猜想的反例

构造有限表示的无挠群 $G$，其群代数 $\mathbb{F}_2[G]$ 含非零零因子，推翻 Kaplansky 零因子猜想。该群有有限二维分类空间。

*手稿*：A Torsion-Free Group Algebra with Zero Divisors（含零因子的无挠群代数）

### 197 · 非 sofic 群与群环反例

构造有限表示无挠非 sofic 群，其 $\mathbb{F}_2$ 上的群代数不是直接有限的，从而在无挠情形下也推翻 Kaplansky 猜想。配套例子在所有构型上给出单射不满射的元胞自动机，反驳 Gottschalk 的 surjunctivity 猜想。另一个反例是整群环矩阵，在有理群环上可逆，其 Fuglede–Kadison 行列式严格介于零与一之间，推翻无限制的行列式猜想。

*手稿*：Torsion-free direct-finiteness counterexample（无挠直接有限性反例）· Characteristic two（特征二）· Determinant（群环行列式猜想的反例）· Odd characteristic（奇特征）

### 198 · 小有限维数猜想的反例

构造有限维复代数，其有限维模具有无界的有限投射维数，从而推翻小有限维数猜想。

*手稿*：An algebra of infinite little finitistic dimension（无限小有限维数的代数）

### 199 · Auslander–Reiten、Tachikawa 与 Nakayama 猜想的反例

在特征二的有理函数域上构造有限维代数，推翻 Auslander–Reiten 与 Gorenstein 投射猜想以及 Tachikawa 第二猜想。一个相关的自同态代数还推翻经典、广义与强 Nakayama 猜想、Auslander–Gorenstein 猜想与 Wakamatsu tilting 猜想。这些反例在基域的每个扩张下依然成立。

*手稿*：Auslander–Reiten counterexample（Auslander–Reiten 反例）· Tachikawa's second conjecture（Tachikawa 第二猜想）

### 200 · 特征零的 Eisenbud–Green–Harris 与 lex-plus-powers

在每个特征零域上证明 Eisenbud–Green–Harris 与 lex-plus-powers 猜想：任何包含正则序列（长度任意、次数至少为二）的齐次理想，都存在具相同 Hilbert 函数、且分次 Betti 数不小的 lex-plus-powers 理想。

*手稿*：Artinian lex-plus-powers Betti theorem（Artinian lex-plus-powers Betti 定理）· Commuting division-coefficient forms（交换除系数形式）

### 201 · Kurosh 除环问题的反例

构造可数特征零除环，它在自己的中心上代数、由中心上两个元素生成，却在中心上无限维。这否定回答关于局部有限性的 Kurosh 除环问题。

*手稿*：A Counterexample to Kurosh's Division-Ring Problem（Kurosh 除环问题的反例）

### 202 · 分块 Alperin 权猜想

对每个素数、每个有限群证明数值形式的分块 Alperin 权猜想：一个块中不可约 Brauer 特征的个数等于其权的共轭类数。

*手稿*：The Blockwise Alperin Weight Conjecture（分块 Alperin 权猜想）

### 203 · 域上与离散赋值环上的 Donovan 猜想

证明 Donovan 猜想：在每个固定的特征 $p$ 代数闭域上，亏群阶有界的有限群块只有有限多个 Morita 等价类（对每个素数 $p$）。另在每个固定的完备混合特征、剩余域代数闭的离散赋值环上证明其整形式。

*手稿*：Donovan over algebraically closed fields（代数闭域上的 Donovan）· Integral Donovan over Witt vectors（Witt 向量上的整 Donovan）

### 204 · 偶数 spin 群的张量饱和

对 $\mathrm{Spin}(2n)$（$n\ge 2$）证明饱和因子为一：若三个支配整权之和落在根格中，则在任意公共正整数伸缩处的某个不变量，已给出原权重处的不变量。这解决单链饱和猜想的 $D$ 型部分。

*手稿*：Tensor saturation for even spin groups（偶数 spin 群的张量饱和）

### 205 · Saxl 猜想与通用张量平方

证明 Saxl 猜想：每个阶梯表示的张量平方都含相应对称群的每个不可约复表示。更一般地，每个 $S_n$（$n\notin\{2,4,9\}$）都有不可约表示，其张量平方含所有不可约表示。

*手稿*：Universal tensor squares（通用张量平方）· Cyclic polytabloid proof（循环多重表证明）

### 206 · 有限格表示：反例与不可判定性

某些有限格不是任何有限代数的同余格，对有限格表示问题给出否定答案。更有甚者，没有算法判定一个有限格是否有这种表示，或是否为某有限群的满子群区间。

*手稿*：Characterization and undecidability（刻画与不可判定性）· Negative solution（有限格表示问题的否定解）

### 207 · $\ell^1$-Bass 与复 Bass 迹猜想

对每个离散群证明 $\ell^1$-Bass 猜想：$\ell^1(G)$ 上幂等矩阵的 Hattori–Stallings 迹支撑在有限多个有限阶共轭类上。代数侧的配套结果对每个交换幺特征零整环上的无挠群证明整 Bass 迹猜想与 Kaplansky 幂等猜想。

*手稿*：The $\ell^1$-Bass Conjecture for Discrete Groups（离散群的 $\ell^1$-Bass 猜想）· The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture（Bass 迹猜想与特征零 Kaplansky 幂等猜想）

### 208 · 有限 Benson–Etingof–Ostrik 猜想

证明特征 $p>0$ 代数闭域 $k$ 上每个有限对称张量范畴都容许到高阶 Verlinde 范畴 $\mathrm{Ver}_{p^n}$ 的 $k$-线性正合忠实强对称幺函子；层次可依赖范畴，定理含特征二，从而解决 Benson–Etingof–Ostrik 猜想的有限情形。

*手稿*：Fiber functors for finite symmetric tensor categories in positive characteristic（正特征有限对称张量范畴的纤维函子）

### 209 · Gersten 猜想的整反例

在次数 3 与 5 上推翻无限制的整 Gersten 单射性：两个显式的混合特征 $(0,5)$ 二维分歧正则局部环，具有非零的整 $K$-理论类，却在分式域上消失。

*手稿*：Integral Gersten counterexample（整 Gersten 反例）· Degree-three Gersten counterexample（次数三的 Gersten 反例）

### 210 · Foulkes 猜想的六次幂与二次稳定化

证明 Foulkes 猜想的第六情形：对每个 $b\ge 6$ 与有限维复空间 $V$，$\mathrm{Sym}^6(\mathrm{Sym}^b V)$ 等变嵌入 $\mathrm{Sym}^b(\mathrm{Sym}^6 V)$。更一般地，典范乘法映射 $\mathrm{Sym}^b(\mathrm{Sym}^a V)\to\mathrm{Sym}^a(\mathrm{Sym}^b V)$ 在 $a\ge 2$、$b\ge a(a-1)$ 时满射，给出与维数无关的二次稳定化。

*手稿*：Sixth symmetric power（六次对称幂）· Quadratic stabilization（二次稳定化）

## 数理逻辑

### 240 · Shelah 最终范畴性猜想

在 ZFC 中证明 Shelah 最终范畴性猜想：对每个 Löwenheim–Skolem 数的界，存在统一阈值，使抽象初等类在超过该阈值的某个基数上范畴（即在给定基数下同构唯一）就蕴含在同一尾部处处范畴。在连续统假设下，某个被提出的具体 Hanf 阈值未必足够。

*手稿*：CH threshold obstruction（CH 阈值障碍）· Eventual categoricity（最终范畴性）

### 241 · 图灵度的刚性

证明图灵度的每个序自同构都是恒等，解决其刚性问题。因此不存在保相对可计算性序的非平凡重标号。

*手稿*：Rigidity of the Turing degrees（图灵度的刚性）

### 242 · 单重丢番图表示

自然数元组的每个递归可枚举集都有丢番图表示，使每个成员恰有一个辅助解、非成员没有解。这证明单重猜想，因而证明有限重猜想。在非负整数上的丢番图可解性即使加上「至多一解」的承诺仍不可判定。

*手稿*：Single-fold Diophantine representations（单重丢番图表示）

### 243 · 无选择计数不刻画多项式时间

确认 Blass–Gurevich–Shelah 的非捕获猜想：$\mathbb{F}_3$ 上线性系统的相容性定义了无序有限结构上的多项式时间查询，而带计数的无选择多项式时间不能表达它。另有结果表明，加入有见证的对称选择会严格增加表达力。两个分离都对完整计数形式成立，允许任意有限秩的遗传有限集。

*手稿*：Failure to capture polynomial time（未能刻画多项式时间）· Witnessed symmetric choice（有见证的对称选择）

### 244 · 划分原理不蕴含选择

假定 ZF 相容，构造模型使每个集合的满射像都单射入该集合，而选择公理失效；序数索引族的选择仍成立。从任何 ZFC 的可数传递模型出发，另一个构造给出具这些性质的传递对称扩张，且不产生基模型元素的新可数序列。

*手稿*：The Partition Principle does not imply Choice（划分原理不蕴含选择）

### 245 · $\beta$-Barendregt–Geuvers–Klop 猜想

对每个纯类型系统证明弱正规化蕴含强正规化：若每个合法表达式在每个合法语境中都有 $\beta$-正规形，则每个 $\beta$-归约序列都终止。这解决 $\beta$-Barendregt–Geuvers–Klop 猜想，含非函数规则与开语境。

*手稿*：Weak and strong normalization in pure type systems（纯类型系统中的弱与强正规化）

## 群论

### 246 · Cannon 猜想

每个边界同胚于 $S^2$ 的词语双曲群都容许在双曲三维空间上的真、余紧等距作用，核有限，从而证明 Cannon 猜想。于是每个这样的无挠群都是闭双曲三维流形的基本群。

*手稿*：A Modulus Proof of Cannon's Conjecture（Cannon 猜想的一个模证明）

### 247 · 无限有限表示剩余有限 2-群

构造无限有限表示剩余有限群，其每个元素的阶都是有限的 2 幂，从而即使在这一类中也否定回答有限表示 Burnside 问题。该构造还给出无限维有限表示零结合 $\mathbb{F}_2$-代数与有限表示无限维代数幺化，对相应的幂零性与 Kurosh 有限性问题给出否定答案。

*手稿*：An infinite finitely presented residually finite 2-group（无限有限表示剩余有限 2-群）· An infinite finitely presented periodic group（无限有限表示周期群）

### 248 · Thompson 群 $F$ 非可均

证明 Thompson 群 $F$（区间上二进分段线性同胚构成的群）非可均，解决其长期悬置的可均性问题。

*手稿*：Thompson's group $F$ is nonamenable（Thompson 群 $F$ 非可均）

### 249 · Eilenberg–Ganea 的有限生成反例

构造有限生成剩余有限群，其整上同调维数为二、几何维数为三，推翻 Eilenberg–Ganea 猜想：它没有二维分类空间，即使允许无限多个胞腔。

*手稿*：A finitely generated counterexample to the Eilenberg–Ganea conjecture（Eilenberg–Ganea 猜想的有限生成反例）

### 250 · Boone–Higman 猜想与高阶有限性

有限生成群的字问题可判定，当且仅当它嵌入某个有限表示单群，这证明 Boone–Higman 猜想。目标群可取 $F_\infty$ 型（每维有限多胞腔的分类空间）。单个 $F_\infty$ 型群还可包含每个有限表示群。

*手稿*：Finite algebraic envelopes（有限代数包络）· Simple $F_\infty$ overgroups（单 $F_\infty$ 超群）· Universal $F_\infty$ group（通用 $F_\infty$ 群）

### 251 · 可均性、可酉化与 Ulam 稳定性

对所有离散群解决 Dixmier 问题：可均性等价于每个一致有界希尔伯特空间表示都相似于酉表示。对可数离散群，可均性还等价于强 Ulam 稳定性：足够精确的酉近似表示在算子范数下一致接近同一（可能无限维）希尔伯特空间上的真正表示。

*手稿*：Unitarizability implies amenability for discrete groups（可酉化蕴含可均性）· Strong Ulam Stability Characterizes Amenability（强 Ulam 稳定性刻画可均性）

### 252 · 非剩余有限的无挠双曲群

构造无挠词语双曲群，它不是剩余有限的，对剩余有限性问题给出否定答案。某个固定的非恒等元素被每个交换域上每个有限维线性表示杀死，故该群在任何这样的域上都不是线性的。

*手稿*：A torsion-free hyperbolic group that is not residually finite（非剩余有限的无挠双曲群）

### 253 · 无限有限表示单可均群

构造无限有限表示单可均群，回答「这些性质能否同时成立」这一长期问题。

*手稿*：An infinite finitely presented simple amenable group（无限有限表示单可均群）

### 254 · Artin 群的分类空间与几何障碍

每个有限秩 Artin 群的 Salvetti 复形都是非球的，证明 Artin $K(\pi,1)$ 猜想。其抛物子群的任意交仍为抛物，证明抛物交猜想。另有一个显式 Artin 群，在任何非空真 CAT(0) 空间上都没有真余紧等距作用。

*手稿*：Artin $K(\pi,1)$（调和高度与 Artin $K(\pi,1)$ 猜想）· No geometric CAT(0) action（无几何 CAT(0) 作用）· Parabolic intersections（抛物交）

### 255 · 虚拟多循环群的拟等距刚性

证明与有限生成虚拟多循环群拟等距的每个有限生成群都是虚拟多循环的，解决 Eskin–Fisher–Whyte 格识别猜想。等价地，与连通单连通可解 Lie 群中格的拟等距群，是某个这类 Lie 群（可能不同）中一致格的虚拟同构像。

*手稿*：Quasi-isometric recognition of virtually polycyclic groups（虚拟多循环群的拟等距识别）

### 256 · 群上方程的 Howie 猜想

证明任意群上每个有限方程组，只要其指数和矩阵在 $\mathbb{Q}$ 上行满秩，就在某超群中有同时解，从而解决 Howie 猜想；系数群嵌入所表示的商群。配套一篇证明 Kervaire 猜想：添加一个生成元与一个关系不能使非平凡群平凡化。

*手稿*：Nonsingular systems of equations over arbitrary groups（任意群上的非奇异方程组）· The Kervaire theorem for groups（群的 Kervaire 定理）

### 257 · 无几何 CAT(0) 作用的双曲群

对「每个词语双曲群都是 CAT(0) 群」给出否定答案：构造有有限分类空间、却在任何维数的任何 proper 完备 CAT(0) 空间上都没有真余紧等距作用的词语双曲群。

*手稿*：A hyperbolic group with no geometric CAT(0) action（无几何 CAT(0) 作用的双曲群）

### 258 · 单关系群的 Gersten 猜想

证明 Gersten 猜想：每个不含 Baumslag–Solitar 子群 $\mathrm{BS}(m,n)$（$m,n\ne 0$）的有限生成单关系群都是词语双曲的。另证每个词语双曲的单关系群都虚拟紧特殊。

*手稿*：Baumslag–Solitar-free one-relator groups（无 Baumslag–Solitar 的单关系群）· Virtual compact specialness（虚拟紧特殊性）

### 259 · 无固定价格的群

构造有限生成群，它有两个本质自由的保概率测度作用而代价不同，对一般固定价格问题给出否定答案。其 Bernoulli 作用的代价有界远离一，而一列有限高度扩张的代价趋于一。

*手稿*：A group without fixed price（无固定价格的群）
