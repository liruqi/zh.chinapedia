---
title: §3　素数的持续超额
sidebar_position: 3
tags: [AI数学, OpenAI, 黎曼猜想, 戴德金ζ函数, 张量几何, 全译]
---

# §3　素数的持续超额

> **第一部分　从零点到有限比较**

现在回到 ERH。若猜想对某个数域不成立，则由命题 3.4，它对该数域在 $\mathbb Q$ 上的正规闭包也不成立。因此可以设 $K/\mathbb Q$ 是有限 Galois 扩张。新的问题是该计数哪些素数：例如在二次扩张中可以把分裂素数与惰性素数分开计数，惰性素数上的超额可能被分裂素数上的亏欠抵消掉。

我们给出一个判别法：$\zeta_K$ 在开条带内有临界线外零点，等价于——在任意大的尺度 $X$ 上，某个 Frobenius 类中的加权素数计数必须超出其主项一个指定量，而且同一个集合 $E$ 必须在每个这样的尺度上对一整段伸缩都适用。若只看单个伸缩 $s$，一个对数测度为零的集合也可能包含所有被采样的点 $sp/X$；而对张量构造，我们还要控制构成 $E$ 的各区间的长度与间隙。

## 3.1　临界线外条带零点的判别法

令 $G=\operatorname{Gal}(K/\mathbb Q)$，$d=\lvert G\rvert$。对未分歧素数 $p$ 与 $K$ 在其上的位 $v$，算术 Frobenius $\mathrm{Frob}_v$ 满足

$$\mathrm{Frob}_v(a)\equiv a^p\pmod v\qquad(a\in O_K).$$

当 $v$ 遍历 $p$ 上的各个位时，这些元素构成 $G$ 中的一个共轭类。取其中任一代表记作 $\mathrm{Frob}_p$。对共轭类 $C$，令 $F_C=\mathbf 1_C/\lvert C\rvert$。由 Chebotarev 密度定理 [Che]，满足 $\mathrm{Frob}_p\in C$ 的素数密度为 $\lvert C\rvert/d$，故这个权重的均值为 $1/d$。

对与零有正距离的有界可测集 $E\subset\mathbb R_{>0}$ 以及 $X,s>0$，定义

$$\lvert E\rvert_{\log}=\int_E\frac{dv}{v},\qquad S_C(X,s;E)=\sum_{\substack{p\ \text{未分歧}\\ sp/X\in E}}d_p\log p\,F_C(\mathrm{Frob}_p),\qquad d_p=\frac{p-1}{p^2}.$$

当 $K=\mathbb Q$ 时只有一个类，这就是 (2.3) 中的和。一般情形下我们把 $S_C(X,s;E)$ 与 $\lvert E\rvert_{\log}/d$ 比较；当 $\lvert E\rvert_{\log}=\log q$ 时后者为 $(\log q)/d$，仍与每位数字的对数尺度相配（见 3.6 节）。

**定理 3.1（一段伸缩）**　固定实数 $b>0$。下列两条等价。

1. $\zeta_K$ 在开临界条带内有临界线外的零点。
2. 存在 $0<\delta<10^{-3}$、一个类 $C$ 与固定的 $\ell>0$，具有如下性质：令 $\xi=\delta/1000$，沿序列 $X\to\infty$（取正实数 $m\asymp X^{1/2-\delta}$），存在可测集 $E$ 与区间 $I$，两者都在 $[m^{-\xi},m^{\xi}]$ 内，满足 $\lvert E\rvert_{\log}\le b$、$\lvert I\rvert_{\log}=\ell$，且
$$\inf_{s\in I}S_C(X,s;E)\ \ge\ \frac bd+m^{-1+\xi}.$$

若第一条成立，则可以选取 $\delta,C,\ell$，使得对每个给定的正实函数 $m=m(X)\asymp X^{1/2-\delta}$，当 $X$ 充分大时都存在合适的 $E,I$，其中阈值可依赖 $m(\cdot)$。反之，在 $\zeta_K$ 的黎曼猜想下，对每个 $0<\delta<10^{-3}$、类 $C$ 与 $\ell>0$，所述范围内的一切集合与尺度都满足

$$\inf_{s\in I}S_C(X,s;E)\ \le\ \lvert E\rvert_{\log}\Bigl(\frac1d+O_{K,\ell}\bigl(X^{-1/2}m^{\xi}\bigr)\Bigr).\qquad(3.1)$$

$I$ 与 $E$ 都可以随 $X$ 变动，但 $E$ 对整个区间 $I$ 只选一次。为构造张量，$E$ 还需要一条性质：在对数坐标下，对模 $\log q$ 的每个类选一个代表，然后把端点的小邻域修剪掉。决定这个周期的素数 $q$ 也就是我们读取数字所用的素数。区间长度或间隙若在对数尺度上度量，就称为**对数长度**或**对数间隙**。

**定义 3.2（正则数据）**　取如上 $K,G,d$。固定在 $K$ 中完全分裂的有理素数 $q$，并取 $q$ 上一个主素理想 $(\alpha)$。固定 $h\in G$ 与 $0<\delta<10^{-3}$。令

$$a=\tfrac12-\delta,\qquad \xi=\frac{\delta}{1000},\qquad X\to\infty,\qquad m=q^u\asymp X^a,\quad u\in\mathbb N .$$

**正则族**由这些数据以及每个尺度上的紧集（称为**带**）组成：

$$L^\circ\subset L\subset[m^{-\xi},m^{\xi}],\qquad H\subset[m^{-\xi},m^{\xi}].$$

上标 $\circ$ 表示修剪过的核。我们对所有充分大的 $X$ 施加下列条件，常数与 $X$ 无关。

- 每个带是至多 $m^B$ 个闭区间之并，这些区间的长度与相邻间隙至少为 $m^{-B}$（$B$ 固定）。相接的区间算作一个。带 $H$ 有 $\asymp\log m$ 个连通分支，其对数长度与相邻的对数间隙上下都由正常数界定。
- $L$ 是乘以 $q^{\mathbb Z}$ 的基本域，允许端点重叠。特别地 $\lvert L\rvert_{\log}=\log q$，并且
$$\operatorname{dist}(L^\circ,\mathbb R\setminus L)\ge m^{-B},\qquad \lvert L\setminus L^\circ\rvert_{\log}\le m^{-3}.$$

**Frobenius 类的权重。** 为什么要除以 $\lvert C\rvert$？局部论证中我们需要 $G$ 的一个指定元素作为 Frobenius。固定 $\eta\in C$。对 $\sigma\in G$，$G$ 中有多大比例的元素 $g$ 把 $\sigma$ 共轭到 $\eta$？由轨道–稳定化子定理，

$$\frac{\#\{g\in G:g^{-1}\sigma g=\eta\}}{\lvert G\rvert}=\frac{\lvert Z_G(\eta)\rvert}{\lvert G\rvert}\mathbf 1_C(\sigma)=F_C(\sigma).\qquad(3.2)$$

这里 $Z_G(\eta)$ 是 $\eta$ 的中心化子。同一个计数出现在 Bombieri 关于 Galois 覆叠的论证中 [Bom, §III, p. 240, (8)–(10)]：在带右 $G$-作用、与 Frobenius 交换的未分歧纤维上，若 Frobenius 把 $y$ 送到 $y\cdot\sigma$，则它把 $y\cdot g$ 送到 $(y\cdot g)\cdot(g^{-1}\sigma g)$。

对未分歧 $p$ 上的位 $v$，方程 $\mathrm{Frob}_v=h^{-1}$ 等价于对所有 $z\in O_K$ 有 $h(z)^p\equiv z\pmod v$。若 $C$ 是 $h^{-1}$ 的共轭类，则

$$\sum_{\substack{v\mid p\\ \mathrm{Frob}_v=h^{-1}}}\frac{[K_v:\mathbb Q_p]}{d}=F_C(\mathrm{Frob}_p).\qquad(3.3)$$

> 译注：原文 (3.3) 的式子本身在抽取中丢失，此处按紧随其后的证明文字复原；它与 (3.4) 中内层和的出现方式一致。

为看出 (3.3)，取 $d$ 个同态 $y:O_K\to\mathbb F_p$，令 $y\cdot g=y\circ g$。由于 $p$ 未分歧，它们构成单个自由的 $G$-轨道。诱导出 $v$ 的那些 $[K_v:\mathbb Q_p]$ 个映射都满足 $y(z)^p=y(\mathrm{Frob}_v z)$。把 $y$ 换成 $y\cdot g$ 就把 Frobenius 元素 $\sigma$ 换成 $g^{-1}\sigma g$。于是这个和正是 (3.2) 中取 $\eta=h^{-1}$ 的那个比例。即便类与其逆类不同，我们要数的也是作用在 $z$ 上的那个自同构的逆。

**引理 3.3（素数的超额）**　若扩展黎曼猜想不成立，则存在有限 Galois 扩张 $K/\mathbb Q$ 与定义 3.2 中的 $\delta$，使下述成立：对任意大的固定 $q$，都存在正则数据，使得对所有充分大的 $X$ 与每个 $s\in H$，

$$\sum_{\substack{p\ \text{未分歧}\\ sp/X\in L^\circ}}d_p\log p\sum_{\substack{v\mid p\\ \mathrm{Frob}_v=h^{-1}}}\frac{[K_v:\mathbb Q_p]}{d}\ \ge\ \frac{\log q}{d}+m^{-1+\xi}.\qquad(3.4)$$

事实上可以取任何使 $\zeta_K$ 违反猜想的 Galois 扩张 $K/\mathbb Q$，然后取定义 3.2 中的任何 $q$；也可以取 $m=q^{\lfloor a\log X/\log q\rfloor}$，或限制到 $X=q^{u/a}$ 使 $m=X^a$。

张量的构造只会用到各带的长度、间隙与覆盖性质；(3.4) 只在算术上界中出现。

我们把引理 3.3 与定理 3.1 的正向蕴涵一并证明。实零点按其所在的 Frobenius 类可以贡献正号或负号；对非实的共轭对，可以变动 $s$ 来取得所需符号。为分离出单个贡献，我们把一个长度为 $b$ 的区间与方差递增的高斯卷积：高斯压制虚部大的零点，而区间使每个模 $b$ 轨道上的权重之和为一。我们用这些权重为每个轨道选一个代表，且对 $H$ 中所有 $s$ 只选一次。

## 3.2　循环限制与显式公式

我们用 Artin L 函数 [Art24] 分离各 Frobenius 类的贡献。同一个特征恒等式同时控制三件事：过渡到正规闭包、显式公式中的留数，以及对 Artin L 函数的推论。此处回顾 Heilbronn 特征论证 [Heil, Sta] 与 Foote–Murty 不等式 [FM]。

**命题 3.4（固定顶域上的阶）**　设 $K/k$ 是数域的有限 Galois 扩张，群为 $G$。在开临界条带的点 $\rho$ 处令

$$n_\psi=\operatorname{ord}_\rho L(s,\psi,K/k),\qquad \Theta=\sum_{\psi\in\operatorname{Irr}(G)}n_\psi\psi,\qquad m_K(\rho)=\operatorname{ord}_\rho\zeta_K .$$

极点处的阶取负值。对 $G$ 的每个循环子群 $U$，

$$\Theta|_U=\sum_{\chi}\Bigl(\operatorname{ord}_\rho L(s,\chi,K/K^U)\Bigr)\chi\qquad(3.5)$$

是次数为 $m_K(\rho)$ 的特征（可以为零）。特别地

$$\sum_{\psi\in\operatorname{Irr}(G)}n_\psi^2\ \le\ m_K(\rho)^2 .$$

于是 $K/k$ 的任一 Artin L 函数在条带内的每个零点或极点都是 $\zeta_K$ 的零点。在 $\zeta_K$ 的单零点处，恰有一个不可约特征的阶非零；它是线性的，且消失阶为一。

**证明。** 亚纯性由 Brauer 归纳 [Br] 与有限阶特征上的 Hecke 理论得到 [Neu, 第 VI–VII 章]。由 Frobenius 互反律，限制所得 $\chi$ 的系数等于 $\operatorname{Ind}_G^U\chi$ 的阶；Artin 形式化把后者等同于 (3.5) 中的阶。后者非负，因为对应的本原 Hecke 函数在条带内全纯。$\zeta_K$ 的交换分解表明这些阶之和为 $m_K(\rho)$。取 $U=\langle g\rangle$ 得每个 $g$ 满足 $\lvert\Theta(g)\rvert\le m_K(\rho)$；在 $G$ 上对 $\lvert\Theta(g)\rvert^2$ 取平均并用正交关系即得所述不等式。当 $m_K(\rho)=1$ 时，整性至多允许一个非零系数 $\pm1$，而 $\Theta(1)=1$ 确定了符号与次数。$\square$

现在取任一违反猜想的数域 $k$，$K$ 为它在 $\mathbb Q$ 上的正规闭包。对 $K/k$，平凡特征对应 L 函数 $\zeta_k$；在 $\zeta_k$ 的条带零点 $\rho$ 处其阶为正，故命题 3.4 中的不等式迫使 $m_K(\rho)>0$。这就给出引理 3.3 所需的 Galois 反例。

为取得定义 3.2 中任意大的 $q$，取在 $K$ 的 Hilbert 类域于 $\mathbb Q$ 上的正规闭包中完全分裂的素数。对单位类应用 Chebotarev 密度定理即得无穷多个这样的素数 [LO, (1.1)]。它们在 $K$ 中的素理想在 Hilbert 类域中完全分裂，故由互反律是主理想 [Neu, 第 VI 章]。

回到 $K/\mathbb Q$，写 $G=\operatorname{Gal}(K/\mathbb Q)$。对 $g\in C$ 取 $U=\langle g\rangle$。我们用 Deuring 的归约（后被 MacCluer 重新发现）；按 Serre 的表述（见 Lagarias–Odlyzko [LO, Section 4, Lemma 4.1]），在我们这套归一化下该恒等式为

$$\frac{1}{\lvert C\rvert}\sum_{g\in C}\sum_{\chi\in\operatorname{Irr}(U)}\chi(g^{-1})L_\chi(w)=\frac{1}{d}\sum_{\chi\in\operatorname{Irr}(U)}\sum_{\sigma\in G}\chi(\sigma^{-1})L_\chi(w),$$

> 译注：这一恒等式及下文 (3.6)–(3.8) 的显示公式在 PDF 抽取中均为空白，此处按该段文字「归纳前与除以 $d$ 之前，特征和是 $\lvert U\rvert\mathbf 1_{\{g\}}$，而 $g$ 的中心化子阶为 $d/\lvert C\rvert$」复原上式；其余三式的含义改以文字说明。

因为归纳前、除以 $d$ 之前，特征和是 $\lvert U\rvert\mathbf 1_{\{g\}}$，而 $g$ 的中心化子阶为 $d/\lvert C\rvert$。令 $L_\chi(w)=L(w,\chi,K/K^U)$，并定义

$$D_C(w)=\frac{1}{\lvert C\rvert}\sum_{g\in C}\frac{L_\chi'}{L_\chi}(w)\quad\text{（按 }U\text{ 上的特征和加权）},$$

其系数由 $K$ 界定，在未分歧素数处等于 $F_C(\mathrm{Frob}_p)$。在分歧素数处我们保留由惯性不变量的作用给出的系数 [LO, Section 3, (3.1)–(3.6)]，因此整个围道移动过程中用的都是本原 L 函数。

$w=1$ 处的留数来自平凡特征，等于 $1/d$。由 $\Re w=1$ 其余部分的无零点性以及命题 3.4，$\Re w>0$ 中其他可能的极点只能是 $\zeta_K$ 在条带内的零点 $\rho$，其留数为

$$r_C(\rho)=\frac{1}{\lvert C\rvert}\sum_{g\in C}\frac{\text{（}g\text{ 处的特征和）}\cdot m_K(\rho)}{d}\quad\text{（正比于 }m_K(\rho)\text{）}.$$

共轭点处的留数互为共轭：未分歧系数是实的，而分歧素数处的修正项在 $\Re w>0$ 内全纯。同样，$\sum_C\lvert C\rvert D_C$ 与 $-\zeta_{\mathbb Q}'/\zeta_{\mathbb Q}$ 之差也是这种修正，因为 $\sum_C\lvert C\rvert F_C=1$。于是对 $\zeta_K$ 的实条带零点 $\rho$ 有

$$\sum_{C}\lvert C\rvert\,r_C(\rho)=0.\qquad(3.7)$$

> 译注：上式原文为空白，按紧随的论证复原其含义：$(1-2^{1-s})\zeta_{\mathbb Q}(s)$ 的交替级数在 $0<s<1$ 上为正，故各留数之和为零。

的确，$(1-2^{1-s})\zeta_{\mathbb Q}(s)$ 的交替级数在 $0<s<1$ 上为正，故留数之和为零：单位类贡献 $-m_K(\rho)/d$，迫使别处出现正的贡献。例如在二次扩张中，非单位类的留数为 $m_K(\rho)/2$；只数完全分裂的素数会得到错误的符号。此处对各求和，与 Bombieri 论证中对扭求和 [Bom, §III] 起同样的作用。

对对数尺度上的权重 $W$，记 $\widehat W(z)=\int_{\mathbb R}W(v)e^{zv}dv$。我们使用光滑紧支权重，以及有界区间指示函数与高斯的卷积。对这些权重，显式公式为

$$\sum_{\rho}r_C(\rho)\widehat W(\rho)+\text{（主项与阿基米德项）}=\sum_{p}\bigl(\text{加权素数项}\bigr)+O_{K,W}(B),$$

> 译注：原文 (3.8) 的显式公式在抽取中丢失，此处仅保留其结构；正文对它的用法见 2.3 节与 3.3 节。

其中 $B$ 固定。每个不同的条带零点只计一次，因为其重数已进入 $r_C(\rho)$。

为看出这一点，把 $D_C(1+z)\widehat W(z)e^{zt}$ 沿测度 $dz/(2\pi i)$ 在 $\Re z=1$ 上积分，再移到 $\Re z=-3/2$。$z=-1$ 处的项对应 $w=0$ 处可能的极点。本原有限阶 Hecke 函数的通常解析理论 [Neu, 第 VII 章]、[LO, Section 5, (5.5)–(5.9) 及上下文, Lemmas 5.4, 5.6, 6.2]、[IK, 第 5 章] 给出：在 $\Re w=1$ 上除该极点外无零点、函数方程，以及去掉极点后阶至多为一的完备化函数。由函数方程，$-1/2\le\Re w\le0$ 中的零点只能出现在阿基米德 gamma 因子的极点处，即只可能在 $w=0$。在 $\Re w=-1/2$ 上，由 Stirling 公式与 $\Re w=3/2$ 上的绝对收敛，得到对数导数的多项式界。为看出水平积分趋于零，取高度趋于 $\pm\infty$ 且与所有零点纵坐标保持多项式级距离的位置——这样的高度由圆盘内的多项式零点计数保证。那里的 Hadamard 对数导数在中间条带上多项式增长：模不超过高度两倍的零点由分离性给出多项式贡献，其余正则化项之和由常数乘高度再乘 $\sum_\rho m_K(\rho)\lvert\rho\rvert^{-2}$ 界住。$\widehat W$ 的快速垂向衰减现即给出围道移动与零点和的绝对收敛。

## 3.3　用高斯光滑挑出一个零点

设 $\zeta_K$ 在条带内有临界线外的零点。由函数方程，$\zeta_K$ 有零点 $\rho^*=\beta^*+i\gamma^*$，$1/2<\beta^*<1$。取 $0<\delta<10^{-3}$ 使 $10\delta<\beta^*-1/2$，令 $a=1/2-\delta$、$\xi=\delta/1000$。允许任意的固定周期 $b>0$ 与任意实函数 $m=m(X)\asymp X^a$；对引理 3.3 我们专门取 $b=\log q$ 与 $m=q^u$。

**引理 3.5（加权超额）**　存在共轭类 $C$，并且对所有充分大的 $X$ 存在满足定义 3.2 尺寸与间隔条件的带 $H$，以及非负、一致 Lipschitz 的权重 $W_0$，使

$$\operatorname{supp}W_0\subset[-\xi^2\log m,\xi^2\log m],\qquad \sum_{k\in\mathbb Z}W_0(v+kb)=1\quad(v\in\mathbb R).$$

且对每个 $s\in H$ 有

$$\sum_{p\ \text{未分歧}}d_p\log p\,F_C(\mathrm{Frob}_p)\,W_0\bigl(\log(sp/X)\bigr)\ \ge\ \frac bd+E_X,\qquad E_X=X^{-1/2+7\delta}.\qquad(3.9)$$

类 $C$ 以及 $H$ 各分支对数长度的一个正下界，都可以取得与 $m(\cdot)$ 无关。

光滑化由两项要求决定：变换必须分离出单个零点的贡献，即便没有零点位于最右；同时权重的各平移必须求和为一。把高斯与长度 $b$ 的区间卷积，既给出这个恒等式，又使变换在每个 $\rho-1$ 处非零（显式公式中的）。

**证明。** 令

$$T=\log X,\qquad t=T-\log s .$$

对数坐标中长度为 $b$ 的区间在 (3.8) 里给出主项 $b/d$。用方差为 $cT$ 的居高斯把它光滑化，写

$$W(v)=\bigl(\mathbf 1_{[0,b]}*\text{方差 }cT\text{ 的居高斯}\bigr)(v).$$

当 $0<c<1/100$ 且 $\lvert t/T-1\rvert<1/100$ 时，(3.8) 的余项为 $O_{K,b,c}(e^{-0.9T})$。事实上该界中的两个指数因子分别至多 $e^{(-0.99+c/2)T}$ 与 $e^{(-1.485+9c/8)T}$，第二项还带积分变量上的高斯衰减。

为看出方差随 $T$ 增大有何效果，令 $w=t/T$，并对 $\rho=\beta+i\gamma$ 定义

$$f_\rho(w)=(\beta-1)w+\frac c2\bigl((1-\beta)^2-\gamma^2\bigr).$$

除一个常数外，$r_C(\rho)\ne 0$ 时 $\rho$ 的贡献的绝对值为 $\exp(Tf_\rho(w))$；区间因子因 $\beta<1$ 永不消失。取 $c$ 足够小，使

$$\frac{\xi^2a^2}{18c}>3,\qquad f_{\rho^*}(1)>-\frac12+9\delta .$$

第二个不等式将用来控制高斯截断。我们还可以避免 $w=1$ 处的所有并列（共轭对除外）：$f_\rho(1)$ 关于 $c$ 是仿射的，而两个表达式恒等只可能发生在零点相等或共轭之时，这就至多排除可数多个 $c$。

按此选择，虚部大的零点在 $\lvert w-1\rvert<1/100$ 内一致满足 $f_\rho(w)\le-c\gamma^2/4$。因此只有有限多个零点能在 $w=1$ 附近与 $\rho^*$ 竞争；$1$ 处的最大值可取到，且在共轭意义下孤立。存在 $\epsilon>0$，使同一个零点 $\rho_0$ 及其可能的共轭在整个 $\lvert w-1\rvert\le\epsilon$ 上取最大，$f_{\rho_0}(w)\ge-1/2+8\delta$，且与其他零点保持固定的正间隙。由该间隙、二次尾部界与 (3.6)，其余全部零点贡献之和为 $O\bigl(\exp(T(f_{\rho_0}(w)-\epsilon'))\bigr)$，$\epsilon'>0$。

我们已分离出最大的指数增长率，但要有素数的超额还需正的贡献。若 $\rho_0$ 是实的，由 (3.7) 取留数为正的类，其项在该范围内始终为正；否则取单位类：由 (3.6)，两个首项之和为

$$A_0e^{Tf_{\rho_0}(w)}\cos\bigl(\theta_T-\operatorname{Im}(\rho_0)\log s\bigr),$$

其中 $A_0>0$ 为常数，相位 $\theta_T$ 与 $s$ 无关。在窗口 $\lvert\log s\rvert\le\min(\xi\log m,\epsilon T)$ 内，只保留余弦的 $1/2$ 上水平集中完全落于该窗口的连通分支（实零点情形则取该对数窗口内所有完整的区间 $[2j,2j+1]$）。取指数即得具有所需长度与间隙的带 $H$。类 $C$ 以及对数坐标下分支长度的一个正下界，都与 $m(X)$ 的选取无关。

下面把 $W$ 改成有界支集，同时保持恒等式 $\sum_{k\in\mathbb Z}W(v+kb)=1$。把高斯在 $\pm R$ 处截断（$R=(\xi/3)\log m$），重新归一化为概率密度，再与同一区间卷积得到 $W_0$。由于 $[0,b]$ 的各平移在端点之外恰好铺满，且该密度无原子，$W_0$ 对每个 $v$ 都满足该恒等式；又 $W_0$ 由有界密度给出、一致 Lipschitz，且当 $X$ 大时支在 $[-(\xi/2)\log m,(\xi/2)\log m]$ 内。

在 (3.8) 的素数一侧，这一截断与归一化在 $H$ 上一致地引入 $O(e^{-T})$ 的误差。事实上，对数范数单位区间 $[y,y+1]$ 上含 $p^{-\nu}\log p$ 的系数绝对值之和，由整数计数对 $y\ge0$ 为 $O_K((1+y)^2)$；把这个多项式界对高斯尾部积分即可，因为 $R^2/(2cT)=(\xi^2a^2/(18c)+o(1))T$。

所得求和中 $Xm^{-2\xi}\le p^\nu\le Xm^{2\xi}$。$[Y,eY]$ 中指数至少为二的素数幂按指数计共 $O(Y\log Y)$ 个，从 $Y=Xm^{-2\xi}$ 起对相应的几何界求和得 $O(X^{-1/2}m^{\xi}\log^2X)$。在素数幂的一次项上，$X$ 大时分歧素数都不出现，而把 $1/p$ 换成 $d_p$ 引入 $O(X^{-1}m^{2\xi}\log X)$ 的误差。由于 $a\xi<7\delta$，这两个误差都是 $o(E_X)$。在整个 $H$ 上正的首项 $\gg X^{-1/2+8\delta}$，其余零点只贡献其中趋于零的比例。这就证明了 (3.9)。$\square$

## 3.4　对所有选定伸缩通用的基本域

**引理 3.3 与定理 3.1 中「(1) ⇒ (2)」的证明。** 取引理 3.5 的 $W_0,C,H$。对 $\mathbb R/b\mathbb Z$ 中的一点，$W_0$ 在其各提升上的取值构成概率分布。我们为圆周上的每个短区间选一个提升。两项防备措施使这一选择对伸缩一致：把端点随机化，使某个给定素数不太可能在修剪中丢失；再在一组有限的伸缩上按所需修剪量的两倍来修剪。多出的余量让我们可以过渡到附近的所有伸缩，而不丢掉任何已计入的素数。

在圆周上取间距 $\lambda=b/\lceil bm^8\rceil\asymp m^{-8}$ 的正则网格，把每个切口在 $[-\lambda/10,\lambda/10]$ 内独立均匀地扰动。给定这些切口，对所得每个胞腔按提升后中点处的 $W_0$ 值选一个提升，每个胞腔用独立的均匀随机变量（以其左切口为索引，并与所有切口独立）。令 $\log L$ 为各提升闭胞腔之并，$\log L^\circ$ 为从两端各修剪 $m^{-12}$ 之后之并。

对每个具正概率的提升选择，各带都满足几何要求：提升后的胞腔模 $b$ 铺满，只在端点重叠，且由 $W_0$ 的支集界落在 $[-\xi\log m,\xi\log m]$ 内；修剪前的正间隙含扰动网格的整个胞腔。修剪造成至少 $2m^{-12}$ 的间隙，并去掉 $O_b(m^{-4})$ 的对数测度。取指数后，长度、间隙以及与补集的距离这几个下界至多损失一个因子 $m^{\xi}$。

对固定的 $s\in H$，先按双倍修剪计数素数。$v_p=\log(sp/X)$ 落在双倍修剪后的提升胞腔内的概率为

$$W_0(v_p)+O(m^{-4}).$$

确实，只有有限多个切口可能落到其投影的 $2m^{-12}$ 邻域内，每个的概率为 $O(m^{-12}/\lambda)$；否则条件概率是距 $v_p$ 不超过 $2\lambda$ 的某中点处的 $W_0$，于是 Lipschitz 界适用。

为控制涨落，把素数分组，使每组内的隶属事件只依赖互不相交的随机变量集合。把 $\log p$（$Xm^{-2\xi}\le p\le Xm^{2\xi}$）的取值区间分成 $M=O_b(\log m)$ 个长度至多 $b/2$ 的不交区间；在每个区间内，$v_p$ 模 $b$ 的投影保持距离。对同组中互不相同的素数 $p,p'$，

$$\lvert v_p-v_{p'}\rvert=\lvert\log p-\log p'\rvert\ge (Xm^{2\xi})^{-1}.$$

由于 $1/a+2\xi<8$，这个间隔远大于网格间距。每个隶属事件只由距其固定投影点有限多个网格步内的切口与提升变量决定；因此组内各事件独立，甚至在以切口为条件之前也独立。

对这些素数令 $w_p=d_p\log p\,F_C(\mathrm{Frob}_p)$；$X$ 大时它们都未分歧。这些非负权重之和由与全部整数上的和相比较为 $O(\log^2m)$，最大值为 $O(m^{2\xi}\log m/X)$。于是双倍修剪后的和的期望与 (3.9) 左端相差 $O(m^{-4}\log^2m)$。若向下偏离超过 $D=m^{-1+\xi}$，则至少有一组内的偏离超过 $D/M$。由组内的 Hoeffding 不等式 [Hoe, Theorem 2] 与联合界，概率至多

$$M\exp\Bigl(-\frac{2D^2}{M^2\sum_pw_p^2}\Bigr)\ \le\ M\exp\Bigl(-c_1\frac{X}{m^2\log^5m}\Bigr),$$

其中 $c_1>0$ 为常数；这里用 $\sum_pw_p^2\le(\max_pw_p)\sum_pw_p$ 把各组平方和界住。由于 $X/m^2\asymp X^{2\delta}$，再一次联合界表明，在 $\log H$ 的某个多项式规模 $m^{-13}$-网上的总失败概率趋于零。不同伸缩之间无需独立性。

现在 $D/E_X\ll X^{-6\delta+a\xi}\to 0$，故对大的 $X$，损失 $D$ 与期望的误差合起来小于 $E_X-D$。固定一个实现，使每个网点处双倍修剪后的和至少为 $b/d+D$。回到单倍修剪，在 $\log s$ 变化不超过 $m^{-13}$ 时每个已计素数都被保住，由非负性得

$$S_C(X,s;L^\circ)\ \ge\ \frac bd+m^{-1+\xi}\qquad(s\in H).$$

取 $E=L^\circ$，并在 $H$ 的某个分支内取一个对数长度固定的正区间，即得定理 3.1 的正向蕴涵。对定义 3.2 中的 $b=\log q$ 与 $m=q^u$，取 $h^{-1}\in C$ 后各带即构成正则数据，而 (3.3) 给出 (3.4)。引理 3.3 证毕。$\square$

## 3.5　反向蕴涵：用平均

**定理 3.1 证明的完成。** 设 $\zeta_K$ 的每个条带零点实部都是 $1/2$。$E$ 的边界未必有正则性；我们改为在伸缩上取平均，为显式公式取得光滑权重。令 $u_0$ 为 $\log I$ 的中点，取非负的 $\eta\in C_c^\infty((-\ell/2,\ell/2))$、积分为一，且只依赖 $\ell$。用 $\eta(u-u_0)\,du$ 对 $S_C(X,e^u;E)$ 积分。令 $v=u+\log p-\log X$，这个平均即写成

$$\int S_C(X,e^u;E)\,\eta(u-u_0)\,du=\sum_{p}\Bigl(\int w_p\,\eta(v-u_0+\log X-\log p)\,dv\Bigr).$$

固定 $v$ 时，把 $d_p$ 换成 $1/p$，并把全部未分歧素数幂纳入内层和。这些改动只会使它变大，因为 $d_p\le1/p$ 而 $F_C$ 与 $\eta$ 非负。分歧素数幂的贡献在对数支集有界之下绝对值为 $O_{K,\ell}(e^{-Y})$。取 $t=Y$、$W(x)=\eta(-x)$ 应用 (3.8)：由于提出 $e^{-Y/2}$ 后的零点和由快速衰减绝对有界，全和给出 $1/d+O_{K,\ell}(e^{-Y/2})$。用 $Y\ge\log X-2\xi\log m$，并以平均值界住下确界，即得 (3.1)。$\lvert E\rvert_{\log}\le b$ 时的误差为 $o(m^{-1+\xi})$，因为 $m/X\asymp X^{-\delta}$。等价性证毕。$\square$

## 3.6　有界高度的代表元

现在专门取 $b=\log q$。在重数 $j$ 处，素数和的主项成为 $j(\log q)/d$，这也正是 $(\alpha^j)$ 的某个生成元在各 $d$ 个嵌入下绝对值的对数之平均，因为其绝对范数为 $q^j$。要在每个嵌入处都得到界，我们把生成元乘上一个合适的单位。

以下说 $K$ 中一族代数整数具有**对数宽度** $H_0\ge0$，指的是它们在所有嵌入下的绝对值都至多 $e^{H_0}$。固定 $O_K$ 的一组整基；在整基坐标的界与对数宽度之间来回转换只改变 $O_K(1)$，因为范数等价。

对定义 3.2 中的素理想 $(\alpha)$，取

$$(\beta_j)=(\alpha^j),\qquad \lvert\sigma(\beta_j)\rvert\asymp_K q^{j/d}\qquad(j\ge0,\ \sigma:K\hookrightarrow\mathbb C).\qquad(3.10)$$

确实，任一生成元的各对数绝对值减去 $(j/d)\log q$ 后落在和为零的超平面内（复位上带权重二）；由单位定理 [Neu, 第 I 章]，乘一个单位可把该向量带入某个固定的有界基本域。取 $\beta_0=1$。由于比较所需的条件只涉及理想 $(\alpha^j)$，我们可以在构造信号之前把 $\alpha$ 换成其平衡伴随 $\beta_1$；各生成元之间不需要乘法相容性。

对 $x\in O_K$，把 $x/\beta_j$ 在整基下的坐标舍入到最近的整数（取整时半数向下）。舍入误差落在一个固定的有界盒内；于是从 $x$ 中减去 $\beta_j$ 的相应整数倍，就给出模 $\alpha^j$ 的一个代表元，它在每个嵌入下的尺寸为 $O_K(q^{j/d})$。按整向量的平移与这个舍入交换，故该代表元只依赖剩余类。
