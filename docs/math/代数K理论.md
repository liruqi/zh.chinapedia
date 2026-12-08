---
title: 代数K理论
---

**代数 K 理论**（英语：algebraic K-theory）是[数学](./数学.md)中的一个重要研究领域，它把[环](https://en.wikipedia.org/wiki/Ring_(mathematics))与[概形](./环的谱.md)上的[向量丛](https://en.wikipedia.org/wiki/Vector_bundle)（或更一般地，[投射模](https://en.wikipedia.org/wiki/Module_(mathematics))与[凝聚层](https://en.wikipedia.org/wiki/Coherent_sheaf)）的[格罗滕迪克群](https://en.wikipedia.org/wiki/Grothendieck_group)推广到一族高阶群 $K_n$。名称中的"K"来自德语 *Klasse*（类）。它既是环上的[同调理论](https://en.wikipedia.org/wiki/Homology_theory)，又是[代数簇](https://en.wikipedia.org/wiki/Algebraic_variety)上的[上同调理论](https://en.wikipedia.org/wiki/Cohomology_theory)，在[代数几何](./代数几何.md)、[代数数论](./代数数域.md)与[代数拓扑](https://en.wikipedia.org/wiki/Algebraic_topology)之间有深刻联系。

低阶 K 群先被发现，其含义可用其他代数结构充分描述。例如若 $F$ 是[域](./域（数学）.md)，则 $K_0(F)\cong\Z$，与[向量空间维数](https://en.wikipedia.org/wiki/Dimension_%28vector_space%29)的概念密切相关；对[交换环](./交换环.md) $R$，$K_0(R)$ 与 $R$ 的[皮卡群](./皮卡群.md)相关，而当 $R$ 是[数域](./代数数域.md)的[整数环](./整数环.md)时，这推广了[理想类群](./理想类群.md)的经典构造。$K_1(R)$ 与[单位群](https://en.wikipedia.org/wiki/Group_of_units) $R^\times$ 密切相关；若 $R$ 是域，则它就是单位群。对数域 $F$，$K_2(F)$ 与[类域论](./类域论.md)、[希尔伯特符号](https://en.wikipedia.org/wiki/Hilbert_symbol)以及二次方程在完备化上的可解性有关。相比之下，为环的高阶 K 群找到正确定义是奎伦的一项艰难成就，而关于代数簇高阶 K 群的许多基本事实直到 Thomason 的工作才为人所知。

## 历史

### 格罗滕迪克群 $K_0$

19 世纪，黎曼与其学生罗赫证明了今称[黎曼–罗赫定理](./黎曼–罗赫定理.md)的结果。若 $X$ 是[黎曼面](./黎曼球面.md)，则 $X$ 上[亚纯函数](./亚纯函数.md)之集与亚纯[微分形式](https://en.wikipedia.org/wiki/Differential_form)之集都是向量空间。$X$ 上的[线丛](https://en.wikipedia.org/wiki/Line_bundle)确定这些空间的子空间；若 $X$ 是射影的，则这些子空间有限维。黎曼–罗赫定理断言这些子空间维数之差等于线丛的次数（衡量扭曲程度）加上 1 减去 $X$ 的亏格。20 世纪中叶，该定理被希策布鲁赫推广到所有代数簇，成为关于[欧拉示性数](https://en.wikipedia.org/wiki/Euler_characteristic)的陈述：代数簇上[向量丛](https://en.wikipedia.org/wiki/Vector_bundle)的欧拉示性数（其上同调群维数的交错和）等于平凡丛的欧拉示性数加上由向量丛的[示性类](https://en.wikipedia.org/wiki/Characteristic_class)带来的修正项。

K 理论之名来自格罗滕迪克 1957 年的一个构造，出现在他推广希策布鲁赫定理的[格罗滕迪克–黎曼–罗赫定理](https://en.wikipedia.org/wiki/Grothendieck%E2%80%93Riemann%E2%80%93Roch_theorem)中。设 $X$ 是光滑代数簇。格罗滕迪克给 $X$ 上每个向量丛配一个不变量，即其**类**；$X$ 上所有类之集被记作 $K(X)$（取自德语 *Klasse*）。按定义，$K(X)$ 是 $X$ 上向量丛同构类的[自由阿贝尔群](https://en.wikipedia.org/wiki/Abelian_group)的[商群](./群（数学）.md)，故为阿贝尔群。若向量丛 $V$ 对应的基元素记作 $[V]$，则对每个短正合列

$$
0\to V'\to V\to V''\to 0
$$

格罗滕迪克施加关系 $[V]=[V']+[V'']$。这些生成元与关系定义了 $K(X)$，它们蕴含 $K(X)$ 是与正合列相容地给向量丛配不变量的普遍方式。

格罗滕迪克采取的观点是：黎曼–罗赫定理是关于簇之间态射的陈述，而不是关于簇本身的。他证明了存在从 $K(X)$ 到 $X$ 的[周群](https://en.wikipedia.org/wiki/Chow_group)的同态，来自 $X$ 的[陈特征](https://en.wikipedia.org/wiki/Chern_character)与[托德类](https://en.wikipedia.org/wiki/Todd_class)。此外，他证明了到光滑簇 $Y$ 的[真态射](https://en.wikipedia.org/wiki/Proper_morphism) $f\colon X\to Y$ 确定一个同态 $f_*\colon K(X)\to K(Y)$，称为**前推**。这就给出从 $X$ 上向量丛出发确定 $Y$ 的周群中元素的两种方式：或先算 K 理论中的前推、再用 $Y$ 的陈特征与托德类；或先用 $X$ 的陈特征与托德类、再算周群中的前推。格罗滕迪克–黎曼–罗赫定理说二者相等。当 $Y$ 是点时，向量丛就是向量空间，其类就是维数，该定理特化为希策布鲁赫定理。

群 $K(X)$ 今称 $K_0(X)$。把向量丛换成[投射模](https://en.wikipedia.org/wiki/Module_(mathematics))后，$K_0$ 也对非交换环有定义，并在[群表示](https://en.wikipedia.org/wiki/Group_representation)中有应用。阿蒂亚与希策布鲁赫迅速把格罗滕迪克的构造搬到拓扑中，用以定义[拓扑 K 理论](https://en.wikipedia.org/wiki/Topological_K-theory)。拓扑 K 理论是[广义上同调理论](https://en.wikipedia.org/wiki/Extraordinary_cohomology_theory)的最早例子之一：它给每个（满足某些温和技术条件的）拓扑空间 $X$ 配一列群 $K_n(X)$，满足除正规化公理之外的全部[艾伦伯格–斯廷罗德公理](https://en.wikipedia.org/wiki/Eilenberg%E2%80%93Steenrod_axioms)。然而代数簇的设定要刚性得多，拓扑中灵活可用的构造在此不可得。虽然 $K_0$ 似乎具备成为代数簇与非交换环上同调理论开端的必要性质，高阶 $K_n(X)$ 却没有明确定义。即便这类定义被发展出来，关于限制与粘合的技术问题通常也迫使 $K_n$ 只对环定义，而不对簇定义。

### $K_0$、$K_1$ 与 $K_2$

与群环的 $K_1$ 密切相关的一个群早先由 J. H. C. 怀特海引入。庞加莱曾试图用三角剖分定义流形的贝蒂数，但其方法有严重漏洞：他无法证明流形的两个三角剖分总给出相同的贝蒂数。细分不改变贝蒂数是显然的，因而有公共细分的两个三角剖分给出相同贝蒂数也是显然的；未知的是任意两个三角剖分都有公共细分。这一假设成为所谓[主猜想](https://en.wikipedia.org/wiki/Hauptvermutung)。三角剖分在细分下的稳定性促使怀特海引入[单纯同伦型](https://en.wikipedia.org/wiki/Simple_homotopy_type)的概念：单纯同伦等价由如下方式添加单形或胞腔来定义——每个新增的单形或胞腔形变收缩到旧空间某个细分中。这一动机的部分理由是：三角剖分的细分与原剖分单纯同伦等价，故有公共细分的两个三角剖分必单纯同伦等价。

怀特海通过引入称为**挠**的不变量，证明单纯同伦等价是比同伦等价更细的不变量。同伦等价的挠取值于今称**怀特海群** $Wh(\pi)$ 的群，其中 $\pi$ 是目标复形的基本群。怀特海找到了非平凡挠的例子，从而证明某些同伦等价不是单纯的。后来发现怀特海群是 $K_1(\Z\pi)$ 的商群，其中 $\Z\pi$ 是 $\pi$ 的整[群环](https://en.wikipedia.org/wiki/Group_ring)。再后米尔诺用与怀特海挠相关的 Reidemeister 挠否证了主猜想。

环的 $K_1$ 的第一个恰当定义由 Bass 与 Schanuel 给出。在拓扑 K 理论中，$K_1$ 用空间[悬垂](https://en.wikipedia.org/wiki/Suspension_%28topology%29)上的向量丛定义；这类向量丛都来自[粘合构造](https://en.wikipedia.org/wiki/Clutching_construction)，即把空间两半上的两个平凡向量丛沿公共带粘合。粘合数据用[一般线性群](./一般线性群.md)表达，但由初等矩阵（对应初等行或列变换的矩阵）给出的元素定义了等价的粘合。受此启发，Bass–Schanuel 把环 $R$ 的 $K_1$ 定义为 $\operatorname{GL}(R)/\operatorname{E}(R)$，其中 $\operatorname{GL}(R)$ 是无限一般线性群（所有 $\operatorname{GL}_n(R)$ 的并），$\operatorname{E}(R)$ 是初等矩阵子群。他们还给出了环同态的 $K_0$ 定义，并证明 $K_0$ 与 $K_1$ 可拼入一个类似[相对同调](https://en.wikipedia.org/wiki/Relative_homology)正合列的正合列。

这一时期 K 理论的工作在 Bass 的专著《代数 K 理论》中达到顶点。除系统阐述当时已知结果外，Bass 改进了许多定理的陈述。特别值得注意的是，Bass 在其与 Murthy 早期工作的基础上给出了今称[代数 K 理论基本定理](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebraic_K-theory)的第一个证明：这是一个联系环 $R$ 的 $K_0$、$R$ 的 $K_1$、[多项式环](./多项式.md) $R[t]$ 与局部化 $R[t,t^{-1}]$ 的四项正合列。Bass 认识到该定理完全用 $K_1$ 描述了 $K_0$；把这一描述递归应用，就得到负 K 群 $K_{-n}(R)$。在独立的工作中，Karoubi 对某些范畴给出了负 K 群的另一套定义，并证明与 Bass 的定义给出相同的群。

下一项重大进展是 $K_2$ 的定义。施坦伯格研究了域上 Chevalley 群的[泛中心扩张](https://en.wikipedia.org/wiki/Universal_central_extension)，用生成元与关系显式给出了该群。对初等矩阵群 $\operatorname{E}_n(k)$，其泛中心扩张今写作 $\operatorname{St}_n(k)$，称为**施坦伯格群**。1967 年春，米尔诺把 $K_2(R)$ 定义为同态 $\operatorname{St}(R)\to\operatorname{E}(R)$ 的核。$K_2$ 进一步延拓了已知的 $K_1$、$K_0$ 正合列，并在数论中有引人注目的应用。松本英也 1968 年的论文证明：对域 $F$，

$$
K_2(F)\cong F^\times\otimes_{\Z}F^\times/\left\langle x\otimes(1-x):x\in F\setminus\{0,1\}\right\rangle.
$$

这一关系也为[希尔伯特符号](https://en.wikipedia.org/wiki/Hilbert_symbol)所满足，后者表达二次方程在[局部域](./p进数.md)上的可解性。特别地， Tate 得以证明 $K_2(\Q)$ 本质上围绕[二次互反律](./二次互反律.md)组织起来。

### 高阶 K 群

1960 年代末至 1970 年代初，人们提出了若干高阶 K 理论的定义。Swan 与 Gersten 都给出了对所有 $n$ 的 $K_n$ 定义，Gersten 证明二者等价，但这两个理论是否满足全部预期性质并不清楚。Karoubi 与 Villamayor 对所有 $n$ 定义了性质良好的 K 群，但其 $K_1$ 有时是 Bass–Schanuel $K_1$ 的真商群；他们的 K 群今称 $KV_n$，与 K 理论的同伦不变修正有关。

部分受松本定理启发，米尔诺给出了域的高阶 K 群的一个定义。他自称这一"纯粹 ad hoc"，而且它既不像是能推广到所有环，也不像是域的高阶 K 理论的正确**定义**。很久以后，Nesterenko 与 Suslin、以及 Totaro 发现米尔诺 K 理论实际上是域的真实 K 理论的直和项：K 群有一个称为**权滤过**的滤过，而域的米尔诺 K 理论是 K 理论的最高权分次片。此外 Thomason 发现对一般簇并不存在米尔诺 K 理论的类似物。

第一个被广泛接受的高阶 K 理论定义是奎伦的。作为其在拓扑中[亚当斯猜想](https://en.wikipedia.org/wiki/Adams_conjecture)工作的一部分，奎伦构造了从[分类空间](https://en.wikipedia.org/wiki/Classifying_space) $B\operatorname{GL}(\mathbb F_q)$ 到 $\psi^q-1$ 的同伦纤维的映射，其中 $\psi^q$ 是作用在 $BU$ 上的第 $q$ 个[亚当斯运算](https://en.wikipedia.org/wiki/Adams_operation)。该映射是无环的；把 $B\operatorname{GL}(\mathbb F_q)$ 稍作修改得新空间 $B\operatorname{GL}(\mathbb F_q)^+$ 后，映射成为同伦等价。这一修改称为[加构造](https://en.wikipedia.org/wiki/Plus_construction)。自格罗滕迪克以来，人们已知亚当斯运算与陈类、K 理论相关，于是奎伦把 $R$ 的 K 理论定义为 $B\operatorname{GL}(R)^+$ 的同伦群。这不仅重新得到了 $K_1$ 与 $K_2$，K 理论与亚当斯运算的关系还使奎伦能够算出有限域的 K 群。

分类空间 $B\operatorname{GL}$ 是连通的，故奎伦的定义给不出正确的 $K_0$，也给不出负 K 群。由于 $K_0$ 已有公认定义，这一困难可以回避，但技术上仍显别扭。概念上的问题在于：该定义源自 $\operatorname{GL}$，而 $\operatorname{GL}$ 经典上是 $K_1$ 的来源；由于 $\operatorname{GL}$ 只知道如何粘合向量丛、不知道向量丛本身，它无法描述 $K_0$。

受与奎伦的讨论启发，Segal 很快以 Γ 对象之名引入了构造代数 K 理论的另一途径。Segal 的途径是格罗滕迪克 $K_0$ 构造的同伦类似物：格罗滕迪克用丛的同构类，Segal 则用丛本身并把丛的同构作为数据的一部分。这给出一个[谱](https://en.wikipedia.org/wiki/Spectrum_%28topology%29)，其同伦群即高阶 K 群（含 $K_0$）。然而 Segal 的途径只能对分裂正合列施加关系，不能对一般正合列施加。在环上投射模范畴中每个短正合列都分裂，故 Γ 对象可用于定义环的 K 理论；但代数簇上向量丛范畴与环上全体模范畴中存在非分裂短正合列，故 Segal 的途径不适用于所有关心的情况。

1972 年春，奎伦找到了构造高阶 K 理论的另一途径，事后证明极为成功。这一新定义从[正合范畴](https://en.wikipedia.org/wiki/Exact_category)出发——这类范畴满足某些与模范畴或向量丛范畴相似但稍弱的形式性质。由此他借助称为 **Q 构造**的新装置构造了一个辅助范畴。与 Segal 的 Γ 对象一样，Q 构造根源也在格罗滕迪克的 $K_0$ 定义；但与格罗滕迪克的定义不同，Q 构造造出的是范畴而非阿贝尔群；与 Segal 的 Γ 对象不同，Q 构造直接对短正合列工作。若 $C$ 是[阿贝尔范畴](https://en.wikipedia.org/wiki/Abelian_category)，则 $QC$ 是与 $C$ 有相同对象、态射由 $C$ 中短正合列定义的范畴。正合范畴的 K 群是 $\Omega BQC$ 的同伦群，即[几何实现](https://en.wikipedia.org/wiki/Simplicial_set)的[环路空间](https://en.wikipedia.org/wiki/Loop_space)（取环路空间以修正指标）。奎伦还证明了"$+=Q$ 定理"，即他的两套 K 理论定义相互一致。这既给出正确的 $K_0$，又带来更简单的证明，但仍给不出负 K 群。

所有阿贝尔范畴都是正合范畴，但并非所有正合范畴都是阿贝尔的。由于奎伦能在这一更一般的情形下工作，他能把正合范畴当作证明中的工具，从而证明代数 K 理论的许多基本定理。此外还可证明 Swan 与 Gersten 早先的定义在特定条件下与奎伦的等价。

此时 K 理论似乎既是环的同调理论又是簇的上同调理论。但它的许多基本定理都带着所论环或簇是正则的这一假设。人们期望的基本关系之一是把簇 $X$ 与其开子集 $U$ 的 K 理论联系起来的长期正合列（"局部化序列"）。奎伦无法在完全一般的情形下证明局部化序列的存在，但能对一个相关理论——**G 理论**（有时称 K′ 理论）——证明其存在。G 理论在学科发展早期由格罗滕迪克定义：他把簇 $X$ 的 $G_0(X)$ 定义为 $X$ 上凝聚层同构类上的自由阿贝尔群，模去由凝聚层正合列给出的关系。在后继作者采用的范畴框架中，簇的 K 理论是其向量丛范畴的 K 理论，而 G 理论是其凝聚层范畴的 K 理论。奎伦不仅证明了 G 理论局部化正合列的存在，还证明了对于正则环或簇 K 理论等于 G 理论，因而正则簇的 K 理论有局部化正合列。由于该序列是本学科许多事实的基础，正则性假设渗透了高阶 K 理论的早期工作。

### 代数 K 理论在拓扑中的应用

代数 K 理论在拓扑中最早的应用是怀特海的挠构造。一个密切相关的构造由 Wall 于 1963 年找到：被有限复形支配的空间 $X$ 有一个广义欧拉示性数，取值于 $K_0(\Z\pi)$ 的商群，其中 $\pi$ 是空间的基本群。这一不变量称为 **Wall 有限性障碍**，因为 $X$ 同伦等价于有限复形当且仅当该不变量为零。Siebenmann 在其学位论文中找到了类似的不变量，给出开流形成为带边紧流形内部的一个障碍。

怀特海挠最终被以更直接 K 理论的方式重新解释，这一重新解释通过 [*h* 配边](https://en.wikipedia.org/wiki/H-cobordism)的研究实现。两个 $n$ 维流形 $M,N$ 称为 *h* 配边的，若存在 $(n+1)$ 维带边流形 $W$，其边界是 $M$ 与 $N$ 的不交并，且 $M,N$ 到 $W$ 的包含都是同伦等价。Smale 的 *h* 配边定理断言：若 $n\ge5$、$W$ 紧且 $M,N,W$ 单连通，则 $W$ 同构于柱体 $M\times[0,1]$。该定理证明了 $n\ge5$ 的[庞加莱猜想](https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture)。

若 $M,N$ 不假定单连通，则 *h* 配边未必是柱体。分别由 Mazur、Stallings 与 Barden 得到的 *s* 配边定理解释了一般情形：*h* 配边是柱体当且仅当包含 $M\subset W$ 的怀特海挠为零。这推广了 *h* 配边定理，因为单连通假设蕴含相应怀特海群平凡。事实上 *s* 配边定理蕴含 *h* 配边的同构类与怀特海群元素之间存在双射。

与 *h* 配边存在性相关的显然问题是其唯一性，自然的等价概念是[同伦](https://en.wikipedia.org/wiki/Homotopy)。Cerf 证明：对维数至少 5 的单连通光滑流形 $M$，*h* 配边的同伦等价于称为伪同伦的较弱概念。Hatcher 与 Wagoner 研究了伪同伦空间的连通分支，把它与 $K_2(\Z\pi)$ 的一个商群联系起来。

*s* 配边定理的恰当语境是 *h* 配边的分类空间。若 $M$ 是 CAT 流形，则 $H^{\mathrm{CAT}}(M)$ 是分类 $M$ 上 *h* 配边丛的空间。*s* 配边定理可重述为：该空间的连通分支集就是 $\pi_1(M)$ 的怀特海群。这个空间包含的信息严格多于怀特海群。对这些问题的考察促使 Waldhausen 引入其空间的代数 K 理论：$M$ 的代数 K 理论是一个空间 $A(M)$，其构造使其对高阶 K 群所起的作用本质上与 $K_1(\Z\pi_1(M))$ 对 $M$ 所起的作用相同。特别地，Waldhausen 证明存在从 $A(M)$ 到空间 $Wh(M)$ 的映射，它推广了 $K_1(\Z\pi_1(M))\to Wh(\pi_1(M))$，且其同伦纤维是一个同调理论。

为充分发展 *A* 理论，Waldhausen 在 K 理论基础上作出了重要的技术推进：他引入了 [Waldhausen 范畴](https://en.wikipedia.org/wiki/Waldhausen_category)，并对 Waldhausen 范畴 $C$ 引入以 $C$ 中上纤维化链定义的单纯范畴 $S_\bullet C$（$S$ 取自 Segal）。这使 K 理论的基础不再需要借助正合列的类似物。

### 代数拓扑与代数几何在代数 K 理论中的交汇

奎伦建议其学生 Brown：或许可以建立层的[谱](https://en.wikipedia.org/wiki/Spectrum_%28algebraic_topology%29)理论，而 K 理论会是其中一例。K 理论谱层将给簇的每个开子集配上该开子集的 K 理论。Brown 在学位论文中发展了这一理论，Gersten 同时也有同样想法。1972 年秋西雅图的一次会议上，二人共同发现了一个从 $\mathcal K_n$（$X$ 上 $K_n$ 群的层）的层上同调到全空间 K 群的[谱序列](https://en.wikipedia.org/wiki/Spectral_sequence)，今称 [Brown–Gersten 谱序列](https://en.wikipedia.org/wiki/Brown%E2%80%93Gersten_spectral_sequence)。

Bloch 受 Gersten 关于 K 群层的工作影响，证明了正则曲面上同调群 $H^2(X,\mathcal K_2)$ 同构于 $X$ 上余维 2 闭链的周群 $CH^2(X)$。受此启发，Gersten 猜想：对分式域为 $F$ 的[正则局部环](https://en.wikipedia.org/wiki/Regular_local_ring) $R$，$K_n(R)$ 对一切 $n$ 单射入 $K_n(F)$。不久奎伦证明了当 $R$ 含域时该猜想成立，并用之证明了对一切 $p$ 有

$$
H^p(X,\mathcal K_p)\cong\operatorname{CH}^p(X),
$$

即所谓 **Bloch 公式**。此后 Gersten 猜想虽有进展，一般情形仍未解决。

Lichtenbaum 猜想：数域的 [ζ 函数](./戴德金ζ函数.md)的特殊值可用该域整数环的 K 群表出。已知这些特殊值与整数环的[平展上同调](./平展上同调.md)有关，故奎伦推广了 Lichtenbaum 猜想，预测存在类似拓扑 K 理论中[阿蒂亚–希策布鲁赫谱序列](https://en.wikipedia.org/wiki/Atiyah%E2%80%93Hirzebruch_spectral_sequence)的谱序列：从环 $R$ 的平展上同调出发，在足够高的次数上、并在对 $R$ 中可逆素数 $l$ 完备化后，收敛到 $R$ 的 K 理论的 $l$ 进完备化。在 Lichtenbaum 研究的情形中该谱序列退化，从而给出其猜想。

对素数 $l$ 局部化的必要性使 Browder 想到应当有带有限系数的 K 理论变体。他引入了作为 $\Z/l\Z$ 向量空间的 K 理论群 $K_n(R;\Z/l\Z)$，并找到了拓扑 K 理论中 Bott 元素的类似物。Soulé 用这一理论构造了"平展[陈类](https://en.wikipedia.org/wiki/Chern_class)"，即拓扑陈类的类似物，把代数 K 理论的元素映为[平展上同调](./平展上同调.md)中的类。与代数 K 理论不同，平展上同调高度可算，故平展陈类成为探测 K 理论中元素存在性的有效工具。随后 Dwyer 与 Friedlander 发明了平展拓扑下 K 理论的类似物，称平展 K 理论。对复数上定义的簇，平展 K 理论同构于拓扑 K 理论；而且平展 K 理论容许一个类似奎伦所猜想谱序列的谱序列。Thomason 约在 1980 年证明：把 Bott 元素取逆后，带有限系数的代数 K 理论同构于平展 K 理论。

整个 1970 年代与 1980 年代初，奇异簇上的 K 理论仍缺乏恰当基础。人们相信奎伦的 K 理论给出了正确的群，但并不知道这些群具备全部预期性质。为此代数 K 理论必须重述，这由 Thomason 在一部冗长的专著中完成（他把该书部分归功于已故友人 Trobaugh）。Thomason 把 Waldhausen 的 K 理论构造与格罗滕迪克《代数几何 Séminaire》第六卷中相交理论的基础结合起来；在那里 $K_0$ 用代数簇上层的复形描述。Thomason 发现，若在层的[导出范畴](https://en.wikipedia.org/wiki/Derived_category)中工作，则一个层复形何时能从簇的开子集延拓到整个簇有简单描述。把 Waldhausen 的 K 理论构造应用于导出范畴，Thomason 得以证明代数 K 理论具备上同调理论的全部预期性质。

1976 年，Dennis 发现了基于 [Hochschild 同调](https://en.wikipedia.org/wiki/Hochschild_homology)的全新计算技术，其核心是 Dennis 迹映射——从 K 理论到 Hochschild 同调的同态。Dennis 迹映射对有限系数 K 理论的计算似乎有效，但对有理计算效果较差。Goodwillie 受其"函子演算"启发，猜想存在介于 K 理论与 Hochschild 同调之间的理论，称之为拓扑 Hochschild 同调，因为其基环应是球谱。1980 年代中期，Bökstedt 给出了满足 Goodwillie 几乎全部猜想性质的拓扑 Hochschild 同调定义，使进一步计算 K 群成为可能。Bökstedt 版本的 Dennis 迹映射是谱的变换 $K\to THH$，它通过 $THH$ 上圆周作用的不动点分解，提示了与[循环同调](https://en.wikipedia.org/wiki/Cyclic_homology)的关系。在证明[诺维科夫猜想](https://en.wikipedia.org/wiki/Novikov_conjecture)的代数 K 理论类似物的过程中，Bökstedt、Hsiang 与 Madsen 引入了拓扑循环同调。

## 低阶 K 群

低阶 K 群先被发现，并有各种 ad hoc 但仍有用的描述。以下 $A$ 为[环](https://en.wikipedia.org/wiki/Ring_(mathematics))。

### $K_0$

函子 $K_0$ 把环 $A$ 映为其[有限生成](https://en.wikipedia.org/wiki/Finitely_generated_module)[投射模](https://en.wikipedia.org/wiki/Module_(mathematics))同构类集合的[格罗滕迪克群](https://en.wikipedia.org/wiki/Grothendieck_group)（把直和视为幺半群运算）。任何环同态 $A\to B$ 通过把投射 $A$ 模 $M$ 的类映为 $M\otimes_AB$ 而给出映射 $K_0(A)\to K_0(B)$，故 $K_0$ 是协变[函子](https://en.wikipedia.org/wiki/Functor)。

#### $K_0$ 作为环

若 $A$ 是交换环，则投射模的张量积仍是投射模，故张量积诱导乘法使 $K_0$ 成为以 $[A]$ 为单位元的交换环。外积类似地诱导 [λ 环](https://en.wikipedia.org/wiki/%CE%9B-ring)结构。[皮卡群](./皮卡群.md)嵌入为单位群 $K_0(A)^\ast$ 的子群。

### $K_1$

Bass 给出了这一定义，它推广了环的单位群：$K_1(A)$ 是[无限一般线性群](./一般线性群.md)的[阿贝尔化](https://en.wikipedia.org/wiki/Abelianization)：

$$
K_1(A)=\operatorname{GL}(A)^{\mathrm{ab}}=\operatorname{GL}(A)/\left[\operatorname{GL}(A),\operatorname{GL}(A)\right],
$$

其中

$$
\operatorname{GL}(A)=\varinjlim\operatorname{GL}(n,A)
$$

是各 $\operatorname{GL}(n)$ 的[正向极限](https://en.wikipedia.org/wiki/Direct_limit)（把 $\operatorname{GL}(n)$ 作为右下角添 1 的分块对角矩阵嵌入 $\operatorname{GL}(n+1)$），$[\operatorname{GL}(A),\operatorname{GL}(A)]$ 是其[换位子群](https://en.wikipedia.org/wiki/Commutator_subgroup)。把**初等矩阵**定义为单位矩阵加一个非对角元所得的矩阵（这是线性代数中初等矩阵的子集）。[怀特海引理](https://en.wikipedia.org/wiki/Whitehead%27s_lemma)说由初等矩阵生成的群 $\operatorname{E}(A)$ 等于换位子群 $[\operatorname{GL}(A),\operatorname{GL}(A)]$。群 $\operatorname{GL}(A)/\operatorname{E}(A)$ 最早由怀特海定义并研究，称环 $A$ 的**怀特海群**。

#### 相对 $K_1$

相对 K 群用"双环"定义：

$$
K_1(A,I)=\ker\left(K_1(D(A,I))\to K_1(A)\right).
$$

有自然[正合列](https://en.wikipedia.org/wiki/Exact_sequence)

$$
K_1(A,I)\to K_1(A)\to K_1(A/I)\to K_0(A,I)\to K_0(A)\to K_0(A/I).
$$

#### 交换环与域

对[交换环](./交换环.md) $A$ 可定义行列式 $\det\colon\operatorname{GL}(A)\to A^\times$，它在 $\operatorname{E}(A)$ 上为零，因而下降为映射 $\det\colon K_1(A)\to A^\times$。由于 $\operatorname{E}(A)\triangleleft\operatorname{SL}(A)$，还可定义**特殊怀特海群** $SK_1(A)=\operatorname{SL}(A)/\operatorname{E}(A)$。上述映射通过 $A^\times\to\operatorname{GL}(1,A)\to K_1(A)$ 分裂，故为满射，其核为特殊怀特海群，于是得到分裂短正合列

$$
1\to SK_1(A)\to K_1(A)\to A^\ast\to1,
$$

它是定义[特殊线性群](https://en.wikipedia.org/wiki/Special_linear_group)的通常分裂短正合列

$$
1\to\operatorname{SL}(A)\to\operatorname{GL}(A)\to A^\ast\to1
$$

的商。行列式由把单位群 $A^\times=\operatorname{GL}(1,A)$ 包含进 $\operatorname{GL}(A)$ 而分裂，故 $K_1(A)\cong A^\times\oplus SK_1(A)$。

当 $A$ 是[欧几里得整环](./欧几里得定理.md)（如域或整数环）时 $SK_1(A)$ 为零，行列式是 $K_1(A)\to A^\times$ 的同构。对[主理想整环](./主理想整环.md)这一般**不成立**，这是欧几里得整环不能推广到所有主理想整环的少数数学特征之一。Ischebeck（1980）与 Grayson（1981）给出了 $SK_1$ 非零的主理想整环的具体例子。若 $A$ 是商域为[代数数域](./代数数域.md)的戴德金整环，则米尔诺证明 $SK_1(A)$ 为零。

$SK_1(A)$ 的消失可解释为 $K_1$ 由 $\operatorname{GL}_1$ 的像生成。当这一点不成立时，可以问 $K_1$ 是否由 $\operatorname{GL}_2$ 的像生成；对戴德金整环确实如此：$K_1$ 由 $\operatorname{GL}_1$ 与 $\operatorname{SL}_2$ 在 $\operatorname{GL}$ 中的像生成。由 $\operatorname{SL}_2$ 生成的 $SK_1$ 子群可用 Mennicke 符号研究。对模极大理想的商全为有限的戴德金整环，$SK_1$ 是挠群。

对非交换环一般无法定义行列式，但映射 $\operatorname{GL}(A)\to K_1(A)$ 是行列式的推广。

#### 中心单代数

对域 $F$ 上的[中心单代数](https://en.wikipedia.org/wiki/Central_simple_algebra) $A$，[约化范数](https://en.wikipedia.org/wiki/Reduced_norm)给出行列式的推广，即映射 $K_1(A)\to F^\times$，$SK_1(A)$ 可定义为其核。**Wang 定理**说若 $A$ 的次数为素数则 $SK_1(A)$ 平凡，这可推广到无平方因子的次数。Wang 还证明数域上任何中心单代数的 $SK_1(A)$ 平凡，但 Platonov 给出了次数为素数平方而 $SK_1(A)$ 非平凡的例子。

### $K_2$

米尔诺找到了 $K_2$ 的正确定义：它是 $A$ 的[施坦伯格群](https://en.wikipedia.org/wiki/Steinberg_group_%28K-theory%29) $\operatorname{St}(A)$ 的[中心](https://en.wikipedia.org/wiki/Center_of_a_group)。它也可定义为映射

$$
\varphi\colon\operatorname{St}(A)\to\operatorname{GL}(A)
$$

的[核](https://en.wikipedia.org/wiki/Kernel_%28algebra%29)，或初等矩阵群的[舒尔乘子](https://en.wikipedia.org/wiki/Schur_multiplier)。对域，$K_2$ 由施坦伯格符号决定，导出松本定理。

可算得任何有限域的 $K_2$ 为零。$K_2(\Q)$ 的计算要复杂得多，Tate 证明了

$$
K_2(\Q)=(\Z/4)^\ast\times\bigoplus_{p\ \text{奇素数}}(\Z/p)^\ast,
$$

并指出其证明沿用了高斯关于二次互反律的第一个证明。对非阿基米德局部域，$K_2(F)$ 是一个有限[循环群](./群（数学）.md)与一个[可除群](https://en.wikipedia.org/wiki/Divisible_group)的直和。又有 $K_2(\Z)=\Z/2$，一般地数域整数环的 $K_2$ 有限；$K_2(\Z/n)$ 当 $n$ 被 4 整除时为 $\Z/2$，否则为零。

#### 松本定理

**松本定理**断言：对域 $k$，

$$
K_2(k)=k^\times\otimes_{\Z}k^\times/\left\langle a\otimes(1-a)\mid a\ne0,1\right\rangle.
$$

松本原来的定理更一般：对任何[根系](https://en.wikipedia.org/wiki/Root_system)，它给出非稳定 K 理论的表示；除辛根系外这一表示与上式相同。

#### 长正合列

若 $A$ 是分式域为 $F$ 的戴德金整环，则有[长正合列](https://en.wikipedia.org/wiki/Long_exact_sequence)

$$
K_2F\to\bigoplus_{\mathfrak p}K_1A/\mathfrak p\to K_1A\to K_1F\to\bigoplus_{\mathfrak p}K_0A/\mathfrak p\to K_0A\to K_0F\to0,
$$

其中 $\mathfrak p$ 取遍 $A$ 的素理想。相对 $K_1$ 与 $K_0$ 的正合列也可延拓：

$$
K_2(A)\to K_2(A/I)\to K_1(A,I)\to K_1(A)\to\cdots
$$

#### 配对

存在从 $K_1$ 到 $K_2$ 的配对：给定 $A$ 上交换的矩阵 $X,Y$，取施坦伯格群中分别映为 $X,Y$ 的元素 $x,y$，则换位子 $xyx^{-1}y^{-1}$ 是 $K_2$ 中的元素。该映射并不总是满射。

## 米尔诺 K 理论

上述域 $k$ 的 $K_2$ 表达式促使米尔诺如下定义"高阶" K 群：

$$
K^M_*(k):=T^*(k^\times)/\left(a\otimes(1-a)\right),
$$

即把[张量代数](https://en.wikipedia.org/wiki/Tensor_algebra) $T^\bullet(k^\times)$ 模去由 $\{a\otimes(1-a):a\ne0,1\}$ 生成的双边理想后的分次片。对 $n=0,1,2$ 它与下面定义的高阶 K 群一致，但对 $n\ge3$ 一般不同。例如 $K^M_n(\mathbb F_q)=0$（$n\ge2$），而 $K_n(\mathbb F_q)$ 对奇 $n$ 非零。

张量代数上的张量积诱导乘积 $K_m\times K_n\to K_{m+n}$，使 $K^M_*(F)$ 成为[分次环](./分次代数.md)，且是分次交换的。

元素 $a_1\otimes\cdots\otimes a_n$ 在 $K^M_n(k)$ 中的像称为**符号**，记作 $\{a_1,\ldots,a_n\}$。对 $k$ 中可逆的整数 $m$，有映射

$$
\partial\colon k^\ast\to H^1(k,\mu_m),
$$

其中 $\mu_m$ 表示某个可分扩张中 $m$ 次[单位根](./单位根.md)之群。它延拓为

$$
\partial^n\colon k^\ast\times\cdots\times k^\ast\to H^n\left(k,\mu_m^{\otimes n}\right),
$$

满足米尔诺 K 群的定义关系，故 $\partial^n$ 可视为 $K^M_n(k)$ 上的映射，称为**伽罗瓦符号**映射。

域的平展（或伽罗瓦）上同调与模 2 的米尔诺 K 理论之间的关系即[米尔诺猜想](https://en.wikipedia.org/wiki/Milnor_conjecture_%28K-theory%29)，由沃埃沃德斯基证明；奇素数的类似陈述是 [Bloch–加藤猜想](https://en.wikipedia.org/wiki/Bloch-Kato_conjecture)，由沃埃沃德斯基、Rost 等人证明。

## 高阶 K 理论

被接受的高阶 K 群定义由奎伦给出，此前几年间人们提出过若干互不相容的定义。该纲领的目标是用[分类空间](https://en.wikipedia.org/wiki/Classifying_space)给出 $\mathbf K(R)$ 与 $\mathbf K(R,I)$ 的定义，使得 $R\mapsto\mathbf K(R)$ 与 $(R,I)\mapsto\mathbf K(R,I)$ 是映入空间的[同伦范畴](https://en.wikipedia.org/wiki/Homotopy_category)的函子，且相对 K 群的长期正合列作为[纤维化](https://en.wikipedia.org/wiki/Fibration) $\mathbf K(R,I)\to\mathbf K(R)\to\mathbf K(R/I)$ 的[同伦长正合列](https://en.wikipedia.org/wiki/Long_exact_sequence_of_homotopy_groups)出现。

奎伦给出了两种构造——"加构造"与"Q 构造"，后者随后被以不同方式修改。两种构造给出相同的 K 群。

### 加构造

环的高阶代数 K 理论的一种可能定义是

$$
K_n(R)=\pi_n\left(B\operatorname{GL}(R)^+\right),
$$

其中 $\pi_n$ 是[同伦群](https://en.wikipedia.org/wiki/Homotopy_group)，$\operatorname{GL}(R)$ 是矩阵规模趋于无穷时一般线性群的[正向极限](https://en.wikipedia.org/wiki/Direct_limit)，$B$ 是同伦论中的分类空间构造，上标 $+$ 是奎伦的[加构造](https://en.wikipedia.org/wiki/Plus_construction)。他最初在研究 $\operatorname{GL}_n(\mathbb F_q)$ 的[群上同调](https://en.wikipedia.org/wiki/Group_cohomology)时发现这一想法，并注意到其中一些计算与 $K_1(\mathbb F_q)$ 有关。

该定义只对 $n>0$ 成立，故常通过

$$
K_n(R)=\pi_n\left(B\operatorname{GL}(R)^+\times K_0(R)\right)
$$

定义高阶代数 K 理论。由于 $B\operatorname{GL}(R)^+$ 道路连通而 $K_0(R)$ 离散，这一定义在高次上不变，且对 $n=0$ 也成立。

### Q 构造

Q 构造给出与加构造相同的结果，但适用于更一般的情形；而且该定义更直接，因为由 Q 构造定义的 K 群按定义就是函子性的，这在加构造中并非自动成立。

设 $P$ 是[正合范畴](https://en.wikipedia.org/wiki/Exact_category)，联系于 $P$ 定义新范畴 $QP$，其对象同于 $P$，而从 $M'$ 到 $M''$ 的态射是图

$$
M'\longleftarrow N\longrightarrow M''
$$

的同构类，其中第一个箭头是容许[满态射](https://en.wikipedia.org/wiki/Epimorphism)，第二个箭头是容许[单态射](https://en.wikipedia.org/wiki/Monomorphism)。（$QP$ 中态射的定义与[动机](./动机（代数几何）.md)范畴中的态射类似。）再用分类空间构造 $BQP$（定义为 $QP$ 的[神经](https://en.wikipedia.org/wiki/Nerve_%28category_theory%29)的[几何实现](https://en.wikipedia.org/wiki/Geometric_realization)）把它变成拓扑空间，于是正合范畴 $P$ 的第 $i$ 个 **K 群**定义为

$$
K_i(P)=\pi_{i+1}\left(\mathrm BQP,0\right),
$$

其中 $0$ 是固定的零对象。注意群胚的分类空间 $B\mathcal G$ 把同伦群上移一度，故 $K_i$ 取空间的 $\pi_{i+1}$。

这一定义与上述 $K_0(P)$ 的定义一致。若 $P$ 是有限生成投射 $R$ 模范畴，则它对一切 $n$ 与上述 $B\operatorname{GL}^+$ 定义一致。

更一般地，对[概形](./环的谱.md) $X$，其高阶 K 群定义为 $X$ 上局部自由[凝聚层](https://en.wikipedia.org/wiki/Coherent_sheaf)（正合范畴）的 K 群。

还常用如下变体：不取有限生成投射（即局部自由）模，而取有限生成模，所得的 K 群通常写作 $G_n(R)$。当 $R$ 是[诺特](https://en.wikipedia.org/wiki/Noetherian_ring)[正则环](https://en.wikipedia.org/wiki/Regular_ring)时 G 理论与 K 理论一致：正则环的整体维数有限，即任何有限生成模都有有限投射消解 $P_\bullet\to M$，由此可证典范映射 $K_0(R)\to G_0(R)$ 是同构，$[M]=\sum\pm[P_n]$。该同构也延拓到高阶 K 群。

### S 构造

K 理论群的第三种构造是 Waldhausen 的 **S 构造**，它适用于带上纤维化的范畴（也称 [Waldhausen 范畴](https://en.wikipedia.org/wiki/Waldhausen_category)），这比正合范畴更一般。

## 例子

尽管奎伦的代数 K 理论为代数几何与拓扑的诸多方面提供了深刻洞见，除少数孤立而有趣的情形外，K 群一直被证明极难计算。

### 有限域的代数 K 群

高阶代数 K 群最早也最重要的计算之一由奎伦本人对[有限域](https://en.wikipedia.org/wiki/Finite_field)作出。若 $\mathbb F_q$ 是含 $q$ 个元素的有限域，则

$$
K_0(\mathbb F_q)=\Z,\qquad K_{2i}(\mathbb F_q)=0\ (i\ge1),\qquad K_{2i-1}(\mathbb F_q)=\Z/(q^i-1)\Z\ (i\ge1).
$$

（这里 $K_{2i-1}(\mathbb F_q)=\Z/(q^i-1)\Z$。）

Jardine（1993）用不同方法重新证明了奎伦的计算。

### 整数环的代数 K 群

奎伦证明：若 $A$ 是数域 $F$ 的[代数整数](./代数整数.md)环，则 $A$ 的代数 K 群有限生成。Borel 用此计算了 $K_i(A)$ 与 $K_i(F)$ 模挠。例如对整数 $\Z$，Borel 证明（模挠）

- 正 $i$ 时 $K_i(\Z)/\text{tors.}=0$，除非 $i=4k+1$（$k$ 为正）；
- 正 $k$ 时 $K_{4k+1}(\Z)/\text{tors.}=\Z$。

$K_{2i+1}(\Z)$ 的挠子群以及有限群 $K_{4k+2}(\Z)$ 的阶已被确定，但后者是否循环、以及 $K_{4k}(\Z)$ 是否为零，取决于关于分圆整数类群的 [Vandiver 猜想](https://en.wikipedia.org/wiki/Vandiver%27s_conjecture)。详见 [Quillen–Lichtenbaum 猜想](https://en.wikipedia.org/wiki/Quillen%E2%80%93Lichtenbaum_conjecture)。

## 应用与未决问题

代数 K 群用于 L 函数特殊值的猜想、岩泽理论非交换主猜想的表述，以及高阶调节子的构造。

[Parshin 猜想](https://en.wikipedia.org/wiki/Parshin%27s_conjecture)涉及有限域上光滑簇的高阶代数 K 群，断言此时这些群在模挠意义下为零。

另一个由 Bass 提出的基本猜想（[Bass 猜想](https://en.wikipedia.org/wiki/Bass%27_conjecture)）断言：当 $A$ 是有限生成的 $\Z$ 代数时，所有群 $G_n(A)$ 都有限生成。

## 参见

- [皮卡群](./皮卡群.md)
- [理想类群](./理想类群.md)
- [动机（代数几何）](./动机（代数几何）.md)
- [分次代数](./分次代数.md)
- [环的谱](./环的谱.md)
- [拓扑 K 理论](https://en.wikipedia.org/wiki/Topological_K-theory)

## 参考文献

- Bass, Hyman (1968). *Algebraic K-Theory*. W. A. Benjamin.
- Milnor, John (1971). *Introduction to Algebraic K-Theory*. Princeton University Press **72**.
- Quillen, Daniel (1973). "Higher algebraic K-theory I". *Lecture Notes in Mathematics* **341**, 85–147.
- Srinivas, V. (1996). *Algebraic K-Theory* (2nd ed.). Birkhäuser.
- Weibel, Charles (2013). *The K-book: An Introduction to Algebraic K-theory*. American Mathematical Society.
- Thomason, R. W.; Trobaugh, Thomas (1990). "Higher algebraic K-theory of schemes and of derived categories". In *The Grothendieck Festschrift III*, Progress in Mathematics **88**, 247–435.

## 外部链接

- [Algebraic K-theory](https://en.wikipedia.org/wiki/Algebraic_K-theory)（英文维基百科）
- [Topological K-theory](https://en.wikipedia.org/wiki/Topological_K-theory)（英文维基百科）
