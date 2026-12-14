---
title: §1　引言
sidebar_position: 1
tags: [AI数学, OpenAI, 黎曼猜想, 戴德金ζ函数, 张量几何, 全译]
---

# §1　引言

本文证明每个数域 $K$ 上的扩展黎曼猜想（Extended Riemann Hypothesis，以下简称 ERH）。以 $O_K$ 记 $K$ 的整数环；对非零整理想 $\mathfrak a$，以 $N\mathfrak a=\lvert O_K/\mathfrak a\rvert$ 记其范数。$K$ 的[戴德金 ζ 函数](@site/docs/math/戴德金ζ函数.md) [Ded, 补编 XI] 由

$$\zeta_K(s)=\sum_{\mathfrak a\ne 0}(N\mathfrak a)^{-s}=\prod_{\mathfrak p}\bigl(1-(N\mathfrak p)^{-s}\bigr)^{-1}\qquad(\Re s>1)$$

给出，其中求和遍历非零整理想，乘积遍历非零素理想。Hecke [Hec] 证明了 $\zeta_K$ 可亚纯延拓至全平面，且只有一个极点，即 $s=1$ 处的单极点。

**定理 1.1（扩展黎曼猜想）**　对每个数域 $K$，$\zeta_K(s)$ 在条带 $0<\Re s<1$ 内的每个零点都落在直线 $\Re s=1/2$ 上。

当 $K=\mathbb Q$ 时，戴德金 ζ 函数就是[黎曼 ζ 函数](@site/docs/math/黎曼猜想.md) $\zeta(s)$。特别地，本文的论证给出了[黎曼猜想](@site/docs/math/黎曼猜想.md)（RH）的一个新证明 [Rie]。

**推论 1.2**　在条带 $0<\Re s<1$ 内，有限阶 Hecke L 函数的全部零点，以及任意数域上 Artin L 函数的全部零点与极点，都落在 $\Re s=1/2$ 上。

对固定的 Galois 扩张 $K/k$，仅凭 $\zeta_K$ 的猜想就足以定位 $K/k$ 的全部 Artin L 函数的零点与极点（命题 3.4）。本文的论证不排除临界线上的极点。

## 1.1　早期工作

对 $\mathbb Q(\sqrt{-3})$ 上的 Dirichlet L 函数与有限阶 Hecke L 函数，推论 1.2 强化了本文作者早先得到的无零点区域 $\Re s>7/8$ [QRH, Theorem 1.1]。

Alpöge 宣布了一个借助 Claude 得到的[广义黎曼猜想](@site/docs/math/广义黎曼猜想.md)证明 [Alp]。该公告提出，证明中那一串 theta 提升应当被看作 Stepanov 方法中「重数」的类比。

稍后另有他人宣布了全实域与 CM 域上 ERH 的 AI 辅助证明（例如 [Ax, Liu]）。

Alpöge 随后又宣布，Claude 在 [Twe, 第 I、IV 节] 中给出了 ERH 的证明，但这些证明尚未公开；所声称的确切命题见一份 Lean 文件 [Alp S]。

本文不主张优先权（就这一概念适用的意义而言），尽管本文的完成与公告 [Twe] 中提到的任何证明都无知识上的关联。本文论证的性质与 [Alp] 很不相同，即便专门化到 $\mathbb Q$ 时也是如此。

## 1.2　思路概述

我们以 $\mathbb Q$ 上的 RH 情形来说明论证；第 2 节给出更完整的提纲，任意数域情形的证明自第 3 节开始。

我们的范本是 Stepanov 方法 [Ste]——它用于估计有限域上曲线的有理点个数；我们沿用 Bombieri 在曲线黎曼猜想证明中所作的简化 [Bom, §I–II]。所要寻求的，是对素数的加权计数给出一个类似的上界。

要点在于：如何在这个计数中给每个素数配上高重数，同时让上界保持很小。我们先试着用单个行列式做到这一点；真正的证明用一个**张量**（带若干个下标的数组）取而代之。

### 1.2.1　Stepanov 方法

设 $X$ 是 $\mathbb F_Q$（$Q$ 个元素的有限域）上的光滑投射曲线，固定一个有理点 $P_\infty$，其余有理点共 $N$ 个。Stepanov 的想法是：找一个非零有理函数 $f$，使它在每个这样的点上都至少 $r$ 阶消失，$r\ge 1$ 为某个整数。若 $f$ 的极点总次数不超过 $D$，则

$$rN\le f\ \text{零点的总次数}=f\ \text{极点的总次数}\le D\qquad(1.1)$$

于是 $N\le D/r$。我们要的，是仅用 $Q$ 与亏格来界住 $D/r$。

**例 1.3**　例如取投射直线，$P_\infty=\infty$。怎样才能让一个多项式在每个 $a\in\mathbb F_Q$ 处消失，而又不使它恒为零？把 $B(X,Y)=Y-X$ 分别限制到对角线与 Frobenius 图上，得到

$$B(t,t)=0,\qquad B(t,t^Q)=t^Q-t\ne 0 .$$

这两个限制在任意 $a\in\mathbb F_Q$ 处取值相同，因为 $a^Q=a$。于是我们找到了 $t^Q-t$ 的全部 $Q$ 个根。再取 $r$ 次幂，得

$$\prod_{a\in\mathbb F_Q}(t-a)^r=(t^Q-t)^r\qquad(1.2)$$

左边的分解在每个有理点处给出一个 $r$ 阶零点，故零点总次数为 $rN$；右边的首项 $t^{rQ}$ 表明唯一的极点在无穷远处，阶为 $rQ$。于是可取 $D=rQ$，并重新得到 $N\le Q$。

在亏格为 $g$ 的曲线 $X$ 上，Bombieri 考虑 $X\times X$ 上一个非零的有理函数空间，其中的函数沿对角线消失，并满足给定的极点界。通过比较极点阶数，他证明了限制到 Frobenius 图上时，这个空间上的映射是单射。

Frobenius 图与对角线在每个有理点 $P$ 处相交于 $(P,P)$。因此该空间中任一非零函数限制后都是非零的 $f$，它在全部 $N$ 个点上消失。取 $Q=r^2$、$r>(g+1)^2$，Bombieri 用 Frobenius 把 $f$ 做成 $r$ 次幂，极点界为 $D=rQ+(2g+1)Q-r$（见 2.2 节）。每个零点的阶至少为 $r$。在 (1.1) 两边同加 $r$ 以计入 $P_\infty$，得 (1.3)

$$r(N+1)\le D+r=rQ+(2g+1)Q .$$

### 1.2.2　RH 的证明

现在考虑 $\mathbb Z$ 上的类似故事。为说明张量需要满足什么样的界，先看单个整数 $n\ne 0$。固定整数 $M\ge 2$。此处 $\sum_{p\le M}\log p$ 扮演 (1.1) 中 $N$ 的角色，$\log\lvert n\rvert$ 扮演次数的角色。若对每个素数 $p\le M$ 都有 $p^r\mid n$，且 $\log\lvert n\rvert\le D$，则

$$r\sum_{p\le M}\log p\ \le\ \log\lvert n\rvert\ \le\ D\qquad(1.4)$$

如表 1.1 所示，(1.4) 是 (1.1) 的算术类比：在 (1.1) 中次数相等，这里代之以 $\mathbb Q$ 上的**乘积公式**，它把 $\log\lvert n\rvert$ 写成 $n$ 的素因子上的 $\log p$ 之和，并按重数计数。

表 1.1　用单个整数模拟张量不等式。

|  | $\mathbb F_Q$ 上的曲线 | 整数 |
| --- | --- | --- |
| 计数的对象 | 有理点 $P\ne P_\infty$ | 素数 $p\le M$ |
| 计数中的权重 | $1$ | $\log p$ |
| 辅助对象 | $f\ne 0$ | $n\ne 0$ |
| 局部贡献（在 $P$ 或 $p$ 处） | $\ge r$ | $\ge r\log p$ |
| 被 $D$ 界住的量 | 极点的次数 | $\log\lvert n\rvert$ |
| 结论 | $N\le D/r$ | $\sum_{p\le M}\log p\le D/r$ |

**第一次尝试。** 能否用 Frobenius 构造一个非零整数 $n$，使它在每个素数 $p\le M$ 处都「消失」，以类比 Bombieri 论证中的 $f$？在 $p$ 处消失意味着被 $p$ 整除。固定整数 $a\ge 2$。由于 $p$ 次幂 Frobenius 固定 $\mathbb F_p$ 的每个元素，我们得到 Fermat 同余

$$a^p-a\equiv 0\pmod p .$$

于是 $a^p-a$ 在 $p$ 处消失。困难在于：(1.2) 中同一个多项式 $t^Q-t$ 在仿射直线的每个有理点处都消失，而整数 $a^p-a$ 却依赖于我们想让它在哪一点消失的那个素数本身。

为了在 $r=1$ 时构造 (1.4) 中的 $n$，可在 $M+1$ 个互不相同的整数处取值 $1,t,\dots,t^M$，并把 $n$ 取为所得 Vandermonde 矩阵的行列式。它是非零的，因为它是这些整数两两之差（共 $\binom{M+1}{2}$ 个因子）的乘积。对每个素数 $p\le M$，$t$ 与 $t^p$ 对应的两列在模 $p$ 下相同，于是同一个整数 $n$ 在所有这些素数处消失。

若取 $0,1,\dots,M$，则每两个之差绝对值不超过 $M$。由 $d=\binom{M+1}{2}$ 个因子之积可知

$$\sum_{p\le M}\log p\ \le\ (M+1)\log M ,$$

这比平凡界 $M\log M$ 还差。

**概念的验证：更锐的局部下界。** 在 $r=1$ 的 (1.4) 中，每个素数只被计了一次。若在每个素数处分别换基，就能把整除 $n$ 的素数的高次幂显露出来：左边的 $\log\lvert n\rvert$ 下界变好，而 $n$ 与右边的上界不变。例如当 $2p\le M$ 时，把 $t^{2p}$ 换成 $(t^p-t)^2$，相当于加上前面各列的线性组合，使该列被 $p^2$ 整除。一般地，$t^j$ 对应的列至少给出 $\lfloor j/p\rfloor$ 个 $p$ 因子。

设生成 Vandermonde 矩阵的 $M+1$ 个整数都落在 $[0,H]$ 内。行列式是 $d=\binom{M+1}{2}$ 个两两之差的乘积，故总次数为 $d$；每个差的绝对值至多 $H$，所以 $\lvert n\rvert\le H^d$。把 $\log\lvert n\rvert$ 的两个界都除以 $d$，得

$$\frac1d\sum_{p\le M}\Bigl(\sum_{j=0}^{M}\Bigl\lfloor\frac jp\Bigr\rfloor\Bigr)\log p\ \le\ \frac1d\log\lvert n\rvert\ \le\ \log H .\qquad(1.5)$$

由于 $1+\cdots+M=d$，左边 $\log p$ 的系数介于 $1/p-M/d$ 与 $1/p$ 之间。对整数 $0,\dots,M$ 可取 $H=M$。Chebyshev 的估计把总舍入误差界在 $O(1)$，由此得到 Mertens 上界 [Mer]

$$\sum_{p\le M}\frac{\log p}{p}\ \le\ \log M+O(1).$$

这已经给出一个非平凡的估计。能否让某些素数带上更高的重数，同时保持 (1.5) 中的上界 $\log H$？

**证明的形状。** 固定一个充分大的素数 $q$，令 $x\to\infty$。在 (1.5) 中取 $M\ge qx$，只保留 $(x,qx]$ 内的素数。即便用了更大的权重 $(\log p)/p$，它们的和仍保持有界：事实上由素数定理，

$$\sum_{x<p\le qx}\frac{\log p}{p}\ =\ \log q+o(1)\qquad(x\to\infty).\qquad(1.6)$$

主项 $\log q$ 就是区间 $(x,qx]$ 的对数长度 $\int_x^{qx}dt/t$。反设 RH 不成立。我们将用 $\zeta$ 在临界线外的一个非平凡零点，找出一族总对数长度不超过 $\log q$ 的区间之并，使得其上的 $(\log p)/p$ 之和超过 $\log q$。当把所有端点同乘一个在适当范围内变动的公共因子时，这份超额会一直保持（见 2.3 节）。

此时与 (1.6) 还不矛盾，因为超额可能趋于零。要探测这份超额，需要多精确的上界？

为示意，设 (1.6) 中单个区间上的和为 $\log q+\varepsilon$，$\varepsilon>0$。取正整数 $m$ 使 $q^m>M$，并让那 $M+1$ 个互不相同的整数落在 $[0,q^m)$ 内，于是可取 $H=q^m$。当 $x$ 增大时，$\log q+\varepsilon$ 远低于 (1.5) 中出现的上界 $\log H=m\log q$。

若能给 $(x,qx]$ 中每个素数配上权重 $m(\log p)/p$，同时保持 (1.5) 的上界，就得到

$$m\sum_{x<p\le qx}\frac{\log p}{p}=m(\log q+\varepsilon)\ \le\ \log H .\qquad(1.7)$$

左端超出 $m\log q$ 的量为 $m\varepsilon$，因此只要 $\log H$ 的增量更小，就仍导出矛盾。

我们将取 $H>q^m$，以便能选到两个模 $q^m$ 同余的互不相同整数。更确切地，取 $H=q^{m+A}$，整数 $A\ge 1$。此时 (1.5) 中的上界成为

$$\log\lvert n\rvert\ \le\ \log H=m\log q+A\log q .\qquad(1.8)$$

下面把 Bombieri 简化后的有限域曲线 Stepanov 方法与我们的 RH 论证作对比。对有理点，在 (1.3) 中取 $N+1=Q+\Delta$、$r=Q$；对素数，在候选界 (1.7) 中用 (1.8) 的 $\log H$：

$$r(Q+\Delta)\le rQ+(2g+1)Q\quad\Longleftrightarrow\quad \Delta\le (2g+1)Q ,\qquad(1.9)$$

$$m(\log q+\varepsilon)\le m\log q+A\log q\quad\Longleftrightarrow\quad m\varepsilon\le A\log q .\qquad(1.10)$$

(1.9) 与 (1.10) 中主项都相消。若 RH 不成立，我们可以随 $m$ 变动来选取区间，使得即便 $\varepsilon\to 0$ 也有 $m\varepsilon\to\infty$；于是可令 $A\to\infty$ 且保持 $A\log q<m\varepsilon$，这些区间上 (1.10) 的类比便给出矛盾。

**除重数之外还需要什么？** (1.10) 中的因子 $m$ 扮演 (1.9) 中消失阶数 $r$ 的角色。但零函数在每一点处以任意阶消失。为推出 (1.9)，Bombieri 还必须说明限制到 Frobenius 图上的 $f$ 不恒为零。

在 (1.5) 中我们同样需要 Vandermonde 行列式 $n$ 非零；等价地，矩阵的各行 $(1,y,\dots,y^M)$ 必须线性无关。(1.8) 中更大的范围让我们可以把 $0$ 与 $q^m$ 都取作这些整数 $y$ 中的两个。下面写出它们各自行的前两个元素：左边按模 $q^m$ 的最小非负剩余取值，右边按整数本身取值。

$$\begin{pmatrix}1&0\\1&0\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}1&0\\1&q^m\end{pmatrix}\qquad(1.11)$$

从右往左读 (1.11)，可以把第二列置为零。对行与列作任何线性运算都无法逆转这一步，因为那样秩就必须从一增加到二。

这一秩的增量正是 Stepanov 论证中 $f\not\equiv 0$ 的替代物。不过 (1.11) 右边的行列式是 $q^m$，因而它在每个素数 $p\ne q$ 处都是单位。我们的难题是：在保住秩增量的同时，让我们想计数的那些素数获得 (1.7) 中的重数 $m$。

**制造重数。** 提高重数的一个平凡办法是把 Vandermonde 行列式 $n$ 升到 $m$ 次幂。但这会把 (1.5) 中的 $\log\lvert n\rvert$ 与次数 $d$ 同时乘以 $m$，商不变。

Bombieri 如何在 (1.3) 的极点界内取得重数 $r$？回忆 $Q=r^2$。他在曲线上选取有理函数 $u_i,v_i$，使它们在 $P_\infty$ 之外处处正则，并且 $\sum_i u_i(x)v_i(y)^r$ 在对角线上消失。分别限制到对角线与 Frobenius 图上，就得到

$$\sum_i u_i^r v_i=0,\qquad f=\sum_i u_i^r v_i^{Q}=\Bigl(\sum_i u_i v_i^{r}\Bigr)^{r}.\qquad(1.12)$$

Frobenius 在此起了两次作用。其一，在每个有理点 $P\ne P_\infty$ 处 $v_i(P)^Q=v_i(P)$，故左边的消失关系给出 $f(P)=0$。其二，取 $r$ 次幂是可加的，因为 $r$ 是特征的一个幂；这给出 (1.12) 中最后的等号。于是 Bombieri 界住了其极点的那个非零函数 $f$，本身已经是 $r$ 次幂。

在 $\mathbb Z$ 上，这两次使用 Frobenius 牵涉到不同的素数。在我们计数的每个素数 $p$ 处，同余式 $a^p\equiv a\pmod p$ 扮演 $v_i(P)^Q=v_i(P)$ 的角色；我们已经用它使 Vandermonde 行列式模 $p$ 消失。而要引入高次幂，我们改用固定辅助素数 $q$ 处的 Frobenius：若 $m$ 是 $q$ 的幂，则把一位 $q$ 进制数字升到 $m$ 次幂不会改变它模 $q$ 的值。

为看清想法，在 (1.8) 中取 $A=1$，并考虑 $[0,q^{m+1})$ 中所有 $q$ 的倍数

$$y=q^m v,\qquad 0\le v<q .$$

在 (1.11) 中我们用了 $v=0,1$。现在用 $1,y,\dots,y^{q-1}$ 这 $q$ 列：把 $y$ 换成它模 $q^m$ 的剩余后，得到 $q$ 行完全相同；而在整数本身取值时，这 $q$ 行是独立的。因此全部秩的变化只来自一位 $q$ 进制数字 $v$。

回忆 (1.11) 中秩的增量扮演 Bombieri 论证中「不消失」的角色。为了在素数 $p$ 处获得重数，我们必须指定模 $q$ 的某些辅助剩余；有一个量刻画：固定这些剩余之后，从 $y\bmod q$ 走到 $y\bmod q^{m}$ 时秩增加了多少。

> 译注：本段原文在该 PDF 中双栏抽取错乱，译文按上下文与后文 (1.13)、(1.14) 的用法复原。

若辅助剩余确定了 $v$，它们也就确定了 $y=q^mv$，秩便停留在一。一般地，若 $v$ 仍有 $s$ 个可能取值，则对应的 $s$ 个整数给出 $s$ 行独立的 Vandermonde 行，而它们在模 $q^m$ 下全都相同。因此留下的 $v$ 的选择越多，秩的增量越大。我们希望的是：在 $p$ 处取得重数 $m$，同时让 $v$ 的全部 $q$ 种可能都保持开放。

要看清这如何可能，令第二位数字 $b$ 与 $v$ 独立变动，并写

$$y=q^m(v-b)+q^m b .\qquad(1.13)$$

知道第一个加项模 $q^{m+1}$，等价于知道 $c=(v-b)\bmod q$。对固定的 $c$，$v$ 仍可任意选取，因为可以取 $b=(v-c)\bmod q$；于是从一到 $q$ 的整个秩增量得以保留。若把 $b$ 也指定，就能反解 $v=(b+c)\bmod q$，整个增量便丧失。

能否让 (1.13) 的第二个加项成为 $m$ 次幂，同时保持 $v$ 的全部 $q$ 种选择？下面是想法的线索。取 $m$ 为 $q$ 的幂。由于 $b^m\equiv b\pmod q$（可视为 $q$ 处 Frobenius 的影子），可把 (1.13) 改写成

$$y=\underbrace{q^m(v-b^m)}_{w}+\underbrace{q^m b^m}_{z=(qb)^m},\qquad w\equiv q^m c\pmod{q^{m+1}}.\qquad(1.14)$$

于是 $w\bmod q^{m+1}$ 仍然只确定 $c$。我们引入了一个 $m$ 次幂，同时保住了从一到 $q$ 的整个秩增量。

**重数与秩增量。** 回到函数域情形：Bombieri 论证中的 $f$ 由 (1.12) 是 $r$ 次幂，故其零点重数至少为 $r$。在 $\mathbb Z$ 上，(1.14) 中 $z=(qb)^m$，但 $p$ 未必整除 $qb$。与 Vandermonde 的例子一样，我们利用各次幂之间模 $p$ 的同余式，$b^m$ 的 $m$ 个因子各用一个。

为了让全部 $m$ 个因子在 $p$ 处都有贡献，把每个因子写成和式，展开乘积，只保留其中某些项。Frobenius 告诉我们 $b^m\equiv b\pmod q$，但丢掉那些项之后还剩什么？若把 (1.14) 中的 $b^m$ 换成 $q$ 的倍数，则 $w\equiv q^m v\pmod{q^{m+1}}$，这个剩余会泄露 $v$，秩增量随之丧失。

我们用**算术张量几何** [ATG]，它建立在 Strassen 的张量渐近谱 [Str] 之上。$\log$ 秩的类比依赖于张量各下标在平面上的位置 [Geom]。我们利用这些位置来挑选若干项，使它们的和在 $p$ 处给出重数 $m$，而在 $q$ 处的贡献几乎与一位自由变动的数字相当。

在计入辅助剩余之后，每增加 $A$ 位额外数字，这一 $\log$ 秩的类比量仍至少增加 $c_0A$，其中 $c_0>0$ 为某个固定常数。若 RH 不成立，素数和中的超额按 (1.10) 乘以 $m$ 后，会迫使同一增量随 $A\to\infty$ 趋于零，矛盾。第 2 节将同时说明这两个界。

> 译注：原文此处为全书目次（20 章 + 附录 A + 参考文献，页码 1–144）。译本各章独立成页，导航见[译本说明](index.md)与站点侧边栏。
