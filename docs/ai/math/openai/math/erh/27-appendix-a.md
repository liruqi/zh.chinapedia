---
title: 附录 A　短区间中的素数
sidebar_position: 21
tags: [AI数学, OpenAI, 黎曼猜想, 戴德金ζ函数, 张量几何, 全译]
---

# 附录 A　短区间中的素数

在第 3 节中，临界线之外的一个带内零点会迫使某个 Frobenius 类中的素数超额。现在我们把显式公式用在相反的方向：由定理 1.1 所有带内零点都在临界线上，我们便可保证每个类在每个充分长的区间中都有素数。

我们再次使用 Deuring 的循环约化，采用 Lagarias–Odlyzko 给出的形式 [LO, 第 4 节, 引理 4.1]。他们使用一个在范数的对数中呈三角形的权，然后固定两端之比以界住 GRH 下的最小素数 [LO, 第 9 节, (9.8)–(9.9) 及其后一段]。这里我们在相对长度收缩时一致地估计一个光滑加权计数。我们只计范数与判别式互素的一次素数。以 $\eta$ 记区间长度除以其左端点；这个区间上的光滑权能探测到高度 $1/\eta$ 量级的零点，而该范围内的零点数核计了误差估计中涉及 $[L:\mathbb Q]$ 的那一项。

**推论 A.1**　设 $L/F$ 是群为 $G$ 的有限 Galois 扩张，$C$ 是密度 $\delta_C=\lvert C\rvert/\lvert G\rvert$ 的共轭类。记 $n_L=[L:\mathbb Q]$、$D_L=\lvert\operatorname{disc}L\rvert$、$H_L=\log(2D_L)$。令 $P_C$ 由 $F$ 中范数为（与 $D_L$ 互素的）有理素数、且 Frobenius 落在 $C$ 中的素数组成。则对 $x\ge2$、$0<\eta\le1$ 与 $w\in C_c^\infty((0,1))$，

$$\sum_{p\in P_C}w\Bigl(\frac{Np-x}{x\eta}\Bigr)\log Np=\delta_C\,x\eta\int_0^1w(t)\,dt+O_w\Bigl(\sqrt x\,\bigl(H_L+n_L\log(1/\eta)\bigr)\Bigr).$$

> 译注：上式的主项在原文抽取中整段丢失（仅存误差项 $+O_w(\sqrt x(H_L+n_L\log(1/\eta)))$）。此处按标准显式公式复原；下文「$xM(1)=\eta x\int_0^1w$ 在 $1$ 处的贡献」与「$h/\log(2x)$ 的主项」正是它的两个组成部分。

特别地，存在绝对常数 $c>0$，使只要 $0<h\le x$ 且 $h\ge c\sqrt x\,\bigl(H_L+n_L\log(x/h)\bigr)$，就有

$$\#\{p\in P_C:\ x<Np<x+h\}\ \gg\ \delta_C\,\frac{h}{\log(2x)},$$

其隐含常数是绝对的。当 $h=x$ 时，只需 $x\ge c^2H_L^2$。

**证明。** 固定 $g\in C$，置 $U=\langle g\rangle$、$B=L^U$。通过计数 $B$ 中 Frobenius 为 $g$ 的素数，我们可以只用阿贝尔 $L$-函数。因子 $\delta_C^{-1}$ 将由「计数 $F$ 中一个素数的各提升」恢复。考虑

$$D(s)=-\sum_{\chi\in\widehat U}\overline{\chi}(g)\,\frac{L_B'}{L_B}(s,\chi),$$

其中各原初 Hecke 函数是 $L/B$ 的那些。它们的乘积是 $\zeta_L$，故其带内零点（按重数计）恰是 $\zeta_L$ 的带内零点。

置 $W(u)=w((u-1)/\eta)$（在别处取零）。它的 Mellin 变换 $M(s)=\int_0^\infty W(u)u^{s-1}du$ 由支撑界与对 $\log u$ 的三次分部积分满足

$$\lvert M(\sigma+it)\rvert\ll_w\eta(1+\eta\lvert t\rvert)^{-3}\qquad(-1/2\le\sigma\le2).$$

在 $\Re s=2$ 上对 $ds/(2\pi i)$ 积分 $D(s)x^sM(s)$：这用 $W(n/x)$ 给 $D$ 的 Dirichlet 系数加权。像 (3.8) 的证明那样移到 $\Re s=-1/2$。对固定的域与 $\eta$，水平积分消失，因为再作分部积分可得任意快的衰减。平凡特征在 $1$ 处贡献 $xM(1)=\eta x\int_0^1w$；每个因子的带内零点 $\rho$ 则按其出现次数贡献 $-x^\rho M(\rho)$ 乘其特征权重。

我们需要一个对域与对 $\eta$ 都一致的零点计数。令 $\Xi_L$ 为完备 $\zeta$ 函数乘以 $s(s-1)$。在 $1/2$ 附近配对 Hadamard 乘积中的各因子，得

$$\sum_\rho\Re\frac{1}{1/2+it-\rho}=\Re\frac{\Xi_L'}{\Xi_L}(2+it)\ll H_L+n_L\log(2+\lvert t\rvert),$$

这里用了 Euler 乘积与 Stirling 公式 [LO, 引理 5.4, (5.12)–(5.13)]。此处与下文 $\rho$ 都按重数取遍带内零点。每个满足 $\lvert\Im\rho-t\rvert\le1$ 的零点至少贡献 $1/5$；到高度 $1/\eta$ 为止只有 $O(1/\eta)$ 个单位区间，而 Mellin 界中的因子 $\eta$ 恰好抵偿它。超过这个高度后，因子 $(1+\eta\lvert t\rvert)^{-3}$ 使该和收敛。对所有单位区间求和，用 $\log(2+\lvert t\rvert)\le\log(1/\eta)+\log(2+\eta\lvert t\rvert)$ 与 Minkowski 界 $n_L\ll H_L$，并由定理 1.1 得

$$\sum_\rho\lvert x^\rho M(\rho)\rvert\ll_wx\bigl(H_L+n_L\log(1/\eta)\bigr).$$

零点处的阶由函数方程总共贡献 $O_w(n_L)$。在新线上，这些函数方程与实部 $3/2$ 处的 Euler 乘积给出

$$\Bigl\lvert\frac{L_B'}{L_B}\bigl(-1/2+it,\chi\bigr)\Bigr\rvert\ll\log(D_BN\mathfrak f_\chi)+[B:\mathbb Q]\log(2+\lvert t\rvert),$$

其中 $\mathfrak f_\chi$ 是导子、$D_B$ 是绝对判别式，实伽马因子的平移为 $0$ 或 $1$。由导子–判别式公式 $\prod_\chi(D_BN\mathfrak f_\chi)=D_L$ [LO, 定理 7.1 的证明]。与 $M$ 的界积分，即得此线上的总误差 $O_w\bigl(x^{-1/2}(H_L+n_L\log(1/\eta))\bigr)$。

对 $B$ 的求和仍含素数幂、更高剩余次数的素数以及 $D_L$ 的除子上的素数。我们先删去范数为 $p^j$（$j\ge2$）的全部项：在 $p^j$ 处的绝对系数至多 $n_L\log p$——确实，$p$ 上方一个剩余次数为 $f$ 的 $B$ 中素数对每个特征至多贡献 $f\log p$，且仅在 $f\mid j$ 时；对 $p$ 上方的各素数求和并用 $\lvert U\rvert[B:\mathbb Q]=n_L$。Chebyshev 界给出 $\sum_{j\ge2}\sum_{p^j\le2x}\log p\ll x+x^{1/3}\log(2x)$。故删去这些幂与剩余的 $D_L$ 的除子素数引入误差 $O_w(n_L\sqrt x+n_L\log D_L)$；当 $x\ge H_L^2$ 时这是 $O_w(xH_L)$。

对 $x<H_L^2$，「删去 $D_L$ 的除子素数」的误差估计可能过大。此时我们改用带非负权的全计数来界住被删的项，这需要在分歧素数处也有非负性。在 $B$ 的一个素处，若惯性群为 $I\subseteq U$，则只有平凡于 $I$ 的特征对局部对数导数有贡献 [Neu, 第 VII 章], [LO, 第 3 节, (3.1)–(3.6)]。若 $U/I$ 中的 Frobenius 为 $a$，由正交性，该素数的第 $j$ 次幂处的特征和为 $\lvert U/I\rvert\mathbf 1_{\{a^j=gI\}}$。因此平滑之前 $D$ 的全部素数幂贡献都非负。取 $\lvert w\rvert$ 的一个固定的、支撑在 $(0,1)$ 中的光滑优函数，则被删项之和被该优函数的全和界住；由围道估计这是 $O_w\bigl(\eta x+\sqrt x(H_L+n_L\log(1/\eta))\bigr)$，而因 $x<\sqrt xH_L$ 这已足够。

在 $B$ 中存活下来的素数处，正交性给 Frobenius 为 $g$ 者权重 $\lvert U\rvert$，其余为零。每个这样的素数落在 $F$ 的一个一次素数之上；对 $F$ 中 Frobenius 为 $a\in G$ 的这样的素数，$B$ 中其上的一次素数对应于被 $a$ 固定的陪集 $bU$，其在 $L/B$ 中的 Frobenius 为 $b^{-1}ab$。恰有 $\lvert Z_G(g)\rvert/\lvert U\rvert$ 个陪集在 $a\in C$ 时给出 $g$，否则为零。乘以 $\lvert U\rvert$ 得

$$\lvert Z_G(g)\rvert\mathbf 1_C(a)=\lvert G\rvert F_C(a)=\delta_C^{-1}\mathbf 1_C(a).$$

这正是 (3.2) 中除以 $\lvert G\rvert$ 之前的提升计数；权重 $\delta_C^{-1}\mathbf 1_C$ 在 $G$ 上的平均为一，正是所述主项所需。

最后取定积分一且 $w\ge0$，并令 $\eta=h/x$。由尺寸条件，对大的绝对常数 $c$ 合并误差至多 $h/2$；而在除以 $\delta_C$ 之前每个素数至多贡献 $\lVert w\rVert_\infty\log(2x)$。与归一化和的下界 $h/2$ 比较，即得所断言的计数。$\square$
