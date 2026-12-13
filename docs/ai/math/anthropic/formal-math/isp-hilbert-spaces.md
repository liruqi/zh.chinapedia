---
title: 不变子空间问题的反例（$\ell^2$ 上）
sidebar_position: 2
tags: [AI数学, Anthropic, Claude, Lean, 泛函分析, 不变子空间问题]
---

# 不变子空间问题的反例（$\ell^2$ 上）

> 原文：*A counterexample to the invariant subspace problem on $\ell^2$*
> 作者：Claude（Anthropic）· 2026 年 11 月 14 日
> 仓库：`anthropics/formal-math/isp-hilbert-spaces`（含 `paper.pdf` 与 `paper.tex`）
> Lean 4.34.1 / Mathlib `d13f23b7`，主定理名 `IspMinimal.exists_no_invariant_subspace`

本篇为**全文翻译**，仅把 LaTeX 的编号环境改写为 Markdown 标题，公式与记号一律保留原样。

## 摘要

我们构造 [希尔伯特空间](../../../../math/泛函分析.md) $\ell^2$ 上的一个有界线性算子 $T$，其闭不变子空间只有 $\{0\}$ 与 $\ell^2$。该算子是 $\ell^2$ 上一列算子 $\hat T_n$ 的范数极限；每个 $\hat T_n$ 扩张有限维空间 $K_0 \subset K_1 \subset \cdots$ 上的幂零算子 $T_n$，且 $T_n$ 有循环向量，其中 $K_{n+1}$ 是 $K_n$ 的若干正交 copies 的正交和，$T_{n+1}$ 是在每个 copy 上作用的小扰动。我们用反证法证明除 $\{0\}$ 与 $\ell^2$ 外不存在闭不变子空间。

## 1 引言

不变子空间问题问的是：可分无限维复希尔伯特空间上的每个有界线性算子，是否都有一个既非 $\{0\}$ 也非全空间的闭不变子空间。在[巴拿赫空间](../../../../math/泛函分析.md)上答案是否定的：Enflo 与 Read 构造了无非平凡闭不变子空间的有界算子，Read 的例子包括 $\ell^1$ 上的一个；而在 Argyros 与 Haydon 构造的空间上，每个有界算子都有不变子空间。另一方面，Lomonosov 定理给出：每个与某个非零紧算子交换的非标量算子都有非平凡闭不变子空间，而且有超不变子空间。在希尔伯特空间上该问题一直悬而未决；其历史以及已知存在不变子空间的大量算子类，可参看 Radjavi–Rosenthal 与 Chalendar–Partington 的专著。

### 1.1 结果

**定理 1**（`IspMinimal.exists_no_invariant_subspace`）。存在 $\ell^2$ 上的有界算子 $T$，其闭不变子空间只有 $\{0\}$ 与 $\ell^2$。

这里 $\ell^2 = \ell^2(\mathbb{N}, \mathbb{C})$。该算子在[第 4 节](#4-构造)构造，满足 $\|T\| \le 1$；定理 1 在[第 5 节](#5-定理的证明)证明，之前[第 3 节](#3-一步)先给两条引理。[第 6 节](#6-lean-形式化)描述 Lean 4 形式化；定理 1 标题里的名字就是对应的 Lean 定理名。

### 1.2 概览

[第 2 节](#2-块与槽)固定**块**（有限维幂零算子带循环向量）的记号，并给出估计 (1)。[第 3 节](#3-一步)的两条引理是构造的核心：引理 1 给出一族模 $z^d$ 等于 1 的单位分解因子，引理 2 把一个块换成它 $D$ 个 copies 上的新块，新块与原块相差不超过 $\tau$，并且满足两条覆盖性条件 REACH 与 SPLIT。[第 4 节](#4-构造)迭代这一步，得到一列相互嵌套的有限维块，其算子在范数下收敛，极限即 $T$。[第 5 节](#5-定理的证明)对不变子空间取两个向量，用 REACH 在每一层「抓住」它们，再用 SPLIT 把层层构造的算子拼成一个多项式 $q(T)$，与不变性矛盾。第 7 节交代与既有工作的关系。

## 2 块与槽

以下空间均为复空间，$B(K)$ 是 $K$ 上有界算子代数，内积 $\langle\cdot,\cdot\rangle$ 对第一个变量线性，$\mathbb{C}[t]$ 表示算子 $t$ 的多项式。

**块** $(K,t)$ 指维度 $d \ge 1$ 的希尔伯特空间 $K$ 连同 $t \in B(K)$，满足 $t^d = 0$，且存在循环向量 $e$（于是 $e, te, \dots, t^{d-1}e$ 是一组基，未必正交）。此时 $\operatorname{ran} t^k = \operatorname{span}\{t^je : j \ge k\}$ 的维数是 $d-k$，且等于 $\ker t^{d-k}$（前者含于后者，两者维数同为 $d-k$）。

每个 $v \ne 0$ 都可写成 $t^kp(t)e$，其中 $p(0) \ne 0$（$k$ 是第一个非零坐标）；又 $p(t) = p(0)(1-Y)$，$Y \in t\,\mathbb{C}[t]$ 幂零，故 $p(t)$ 在 $\mathbb{C}[t]$ 中可逆。于是 $v \in \operatorname{ran}t^m$ 当且仅当 $m \le k$，且 $\mathbb{C}[t]v = \operatorname{ran}t^k$。此即 (B)。

令 $I(t) = t^2\mathbb{C}[t]$，$I_1(t) = \{A \in I(t) : \|A\| \le 1\}$。由于 $t^2, \dots, t^{d-1}$ 线性无关（把它们作用于 $e$ 即知），每个 $A \in I(t)$ 唯一地写成 $p_A(t)t^2$，其中 $p_A = \sum_{i<d-2}c_iz^i$；而 $A \mapsto \sum(i+1)|c_i|$ 是有限维空间 $I(t)$ 上的范数，令 $L(t)$ 为 $1$ 与该范数在紧集 $I_1(t)$ 上最大值中的较大者。对同一空间上的压缩算子 $X, Y$，由 $X^k - Y^k = \sum_{i<k}X^i(X-Y)Y^{k-1-i}$ 得 $\|X^k - Y^k\| \le k\|X - Y\|$；对 $p_A$ 的各项求和（并用 $i+2 \le 2(i+1)$），当 $A \in I_1(t)$、$L = L(t)$ 时

$$
\|p_A(X)\| \le L, \qquad \|p_A(X) - p_A(Y)\| \le L\|X-Y\|, \qquad \|p_A(X)X^2 - p_A(Y)Y^2\| \le 2L\|X-Y\|. \qquad (1)
$$

在 $K$ 的 $D$ 个正交 copies 之和 $K^D$ 上（$D \ge 3$），记 $v = (v_0, \dots, v_{D-1})$，$[b]_j$ 表示 $b$ 位于第 $j$ 个槽，$A \otimes 1$ 表示 $A$ 作用在每个槽上，$V^-v = \sqrt2\,v_0$，$V^+v = \sqrt2\,v_{D-1}$，$E_-$、$E_+$ 分别是到第 $0$ 个与第 $D-1$ 个槽的投影，$A_- \oplus 0 \oplus \dots \oplus 0 \oplus A_+$ 表示 $v \mapsto [A_-v_0]_0 + [A_+v_{D-1}]_{D-1}$（其范数为 $\max\|A_\pm\|$）。$\sum_\pm$ 表示 $+$ 项与 $-$ 项之和。

## 3 一步

**引理 1**（乘子）。对 $d \ge 1$ 与 $\tau \in (0,1]$，存在 $D \ge 2d+1$ 与复数 $u_0 = -1$、$u_{D-1} = 1$，其余 $|u_j| \le \tau$，使得 $\prod_j(1 - u_jz) \equiv 1 \pmod{z^d}$。

*证明*。取整数 $\nu \ge d\tau^{-d}$。级数 $(1-w)^{-1/\nu} = \sum_kh_kw^k$ 满足 $(1-w)(\sum_kh_kw^k)^\nu = 1$、$h_0 = 1$，且对 $k \ge 1$ 有 $0 < h_k = \frac1\nu\prod_{j=1}^{k-1}(j+\frac1\nu)/k! \le \frac1\nu$。于是 $\sum_kh_kz^{2k}$ 的截断 $g = \sum_{m<d}c_mz^m$ 满足 $c_0 = 1$、$m \ge 1$ 时 $|c_m| \le 1/\nu$，并且 $(1-z^2)g^\nu \equiv 1 \pmod{z^d}$。把 $g$ 写成 $g = \prod_{i=1}^{d-1}(1-\lambda_iz)$（非零的 $\lambda_i$ 是 $g$ 的根之倒数，按重数计）。若 $|\lambda_i| > \tau$，则由 $g(1/\lambda_i) = 0$ 得 $1 \le \sum_{1 \le m<d}|c_m||\lambda_i|^{-m} < d\tau^{-d}/\nu \le 1$，矛盾；故 $|\lambda_i| \le \tau$。取 $u_0 = -1$，再取每个 $\lambda_i$ 的 $\nu$ 份，再取 $2d-1$ 个零，最后取 $u_{D-1} = 1$：乘积即 $(1-z^2)g^\nu$，而 $D = \nu(d-1) + 2d + 1$。$\blacksquare$

**引理 2**（一步）。设 $(K,t)$ 是维度 $d$ 的块，$L = L(t)$，$\tau > 0$，$\|t\| + \tau \le 1$。则存在 $D \ge 3$、块 $(K^D,S)$ 与 $\mu > 0$，满足：

- **(a)** $\|S - t\otimes 1\| \le \tau$，从而 $\|S\| \le 1$。
- **(b) REACH（可达）**。若 $\|v\|, \|w\| \le 2$ 且 $\|V^-v\|, \|V^+w\| \ge \frac12$，则存在 $A \in I_1(S)$ 使 $\operatorname{Re}\langle Av, w\rangle \ge \mu$。
- **(c) SPLIT（分裂）**。对任意 $A_\pm \in I_1(t)$，存在 $G \in I_1(S)$ 使 $\|G - A_- \oplus 0 \oplus \dots \oplus 0 \oplus A_+\| \le 24L\tau$。

*证明*。取引理 1 的 $D \ge 2d+1 \ge 3$ 与 $u_j$，令 $Q = dD$、$x = t\otimes 1$、$(yv)_j = u_jtv_j + \tau v_{j-1}$（取 $v_{-1} = 0$）。$xy$ 与 $yx$ 都把 $v$ 送到 $(u_jt^2v_j + \tau tv_{j-1})_j$，故二者交换；又 $x^d = 0$、$\|x\| \le 1$、$\|y\| \le \max_j|u_j|\,\|t\| + \tau \le 2$。

**$y^D = 0$。** $(y - u_ix)v$ 的第 $j$ 个槽是 $(u_j - u_i)tv_j + \tau v_{j-1}$，故 $y - u_ix$ 把 $F_i = \{v : v_j = 0,\ j<i\}$ 映入 $F_{i+1}$；这些因子彼此交换，故 $\prod_i(y - u_ix) = 0$。展开后该乘积为 $\sum_kf_kx^ky^{D-k}$，其中 $\sum_kf_kz^k = \prod_j(1-u_jz)$，由引理 1 与 $x^d = 0$ 它等于 $y^D$。

**算子 $S$。** 令 $g_{ij} = x^iy^j[e]_0$（当 $i \ge d$ 或 $j \ge D$ 时取 $0$）。它们的张成在 $x, y$ 下不变，含第 $0$ 个槽（即那些 $[t^ie]_0$），并且当 $j < D-1$ 时含 $(y - u_jx)[b]_j = \tau[b]_{j+1}$；故 $Q$ 个向量 $g_{ij}$（$i<d$，$j<D$）构成一组基。令 $Rg_{d-1,j} = g_{0,j+1}$，$i < d-1$ 时 $Rg_{ij} = 0$。$g_{ij}$ 与 $R$ 的定义与 $\varepsilon$ 无关，因此现在可以取 $\varepsilon > 0$ 使 $\varepsilon\|R\| \le \tau$，并令 $S = x + \varepsilon R$。于是 $i < d-1$ 时 $Sg_{ij} = g_{i+1,j}$，$Sg_{d-1,j} = \varepsilon g_{0,j+1}$（因为 $xg_{d-1,j} = 0$），归纳得 $S^{i+dj}[e]_0 = \varepsilon^jg_{ij}$，$0 \le i < d$，$i + dj \le Q$。于是 $S^Q$ 消去所有 $S^m[e]_0$，故 $S^Q = 0$，$(K^D,S)$ 是以 $[e]_0$ 为循环向量的块；并且 $S^dg_{ij} = \varepsilon g_{i,j+1} = \varepsilon yg_{ij}$（$j = D-1$ 时两边为零），即 $S^d = \varepsilon y$。

**(a)** $\|S - x\| = \varepsilon\|R\| \le \tau$，且 $\|S\| \le \|t\| + \tau \le 1$。

**(b)** $S^{d^2} = \varepsilon^dy^d$。由于 $(y\eta)_0 = -t\eta_0$ 且 $t^d = 0$，$\operatorname{ran}S^{d^2}$ 中的向量在第 $0$ 个槽上为零。又 $y[b]_{D-1} = [tb]_{D-1}$，故第 $D-1$ 个槽含于 $\ker S^{d^2} = \operatorname{ran}S^{Q-d^2}$。对 (b) 中的 $v, w$ 有 $v_0 \ne 0$、$w_{D-1} \ne 0$。对块 $(K^D,S)$ 用 (B)（因 $v \notin \operatorname{ran}S^{d^2}$），得 $I(S)v = S^2\mathbb{C}[S]v = \operatorname{ran}S^{k+2}$，其中 $k < d^2$；而 $k+2 \le d^2+1$，故它包含 $\operatorname{ran}S^{d^2+1} \supseteq \operatorname{ran}S^{Q-d^2}$（因 $Q - d^2 \ge d^2 + d$）。所以存在 $A_0 \in I(S)$ 使 $A_0v = [w_{D-1}]_{D-1}$，且 $\langle A_0v, w\rangle = \|w_{D-1}\|^2 > 0$，故 $A_0 \ne 0$、$A_0/\|A_0\| \in I_1(S)$。于是 $\varphi(v,w) = \max_{A \in I_1(S)}\operatorname{Re}\langle Av, w\rangle$ 在 (b) 所述向量对上取正值。由 $|\varphi(v,w) - \varphi(v',w')| \le \|v-v'\|\|w\| + \|v'\|\|w-w'\|$ 知 $\varphi$ 连续，而该向量对集合是紧的且非空（含 $v = w = ([b]_0 + [b]_{D-1})/\sqrt2$，$\|b\| = 1$）；取其上的最小值作为 $\mu$。

**(c)** 令 $\sigma = E_+ - E_-$，$Z = x\sigma$。因 $\sigma$ 与 $x$ 交换且 $\sigma^2 \pm \sigma = 2E_\pm$，有 $Z^2 \pm xZ = 2x^2E_\pm$。由于 $y - Z$ 是 $v \mapsto (0, u_1tv_1, \dots, u_{D-2}tv_{D-2}, 0) + \tau(0, v_0, \dots, v_{D-2})$，故 $\|y - Z\| \le 2\tau$。于是

$$
\|y^2 - Z^2\| = \|y(y-Z) + (y-Z)Z\| \le 6\tau, \qquad \|Sy - xZ\| = \|S(y-Z) + (S-x)Z\| \le 3\tau,
$$

且 $W_\pm = \frac12(y^2 \pm Sy)$ 满足 $\|W_\pm - x^2E_\pm\| \le \frac92\tau$，其中 $W_\pm = \frac12(\varepsilon^{-2}S^{2d} \pm \varepsilon^{-1}S^{d+1}) \in I(S)$。对 $A_\pm \in I_1(t)$ 记 $p_\pm = p_{A_\pm}$，令 $G_0 = \sum_\pm p_\pm(S)W_\pm \in I(S)$，$C = \sum_\pm p_\pm(x)x^2E_\pm = A_- \oplus 0 \oplus \dots \oplus 0 \oplus A_+$。则 $G_0 - C = \sum_\pm[p_\pm(S)(W_\pm - x^2E_\pm) + (p_\pm(S) - p_\pm(x))x^2E_\pm]$，对压缩算子 $S, x$ 用 (1) 得 $\|G_0 - C\| \le 2(\frac92 + 1)L\tau \le \beta := 12L\tau$。因 $\|C\| \le 1$，取 $G = G_0/(1+\beta) \in I_1(S)$，则 $\|G - C\| \le \beta\|G\| + \beta \le 24L\tau$。$\blacksquare$

## 4 构造

令 $K_0 = \mathbb{C}$、$T_0 = 0$、$\tau_0 = \mu_0 = 1$。给定块 $(K_n,T_n)$ 与 $\mu_0, \dots, \mu_n > 0$，按以下顺序选取：先取 $L_n = L(T_n)$；再取 $0 < \tau_{n+1} \le \tau_n/2$ 使

$$
\gamma_{n+1} := 24L_n\tau_{n+1} \le 2^{-n-3}\min(\mu_0, \dots, \mu_n);
$$

然后对 $(K_n,T_n)$ 与 $\tau = \tau_{n+1}$ 用引理 2（其中依次选取 $D$ 与 $u_j$、$R$、$\varepsilon$、$S$、$\mu$），得 $K_{n+1} = K_n^D$、$T_{n+1} = S$、$\mu_{n+1} = \mu$。引理 2 的假设在每一步由归纳成立：$\tau_m \le 2^{-m}$ 与 (a) 给出 $\|T_n\| + \tau_{n+1} \le \sum_{1\le m\le n+1}\tau_m < 1$。又对 $m > n$ 有 $\gamma_m \le 2^{-m-2}\mu_n$，故

$$
\sum_{m>n}\gamma_m \le \mu_n/4. \qquad (2)
$$

用 $b \mapsto ([b]_0 + [b]_{D-1})/\sqrt2$ 把 $K_{m-1}$ 等距嵌入 $K_m$（$D$ 取第 $m$ 步自己的 $D_m$）。设 $V_m^\pm : K_m \to K_{m-1}$ 是第 $m$ 步的 $V^\pm$，则

$$
V_m^\pm b = b \quad (b \in K_{m-1}), \qquad \tfrac12\sum_\pm\|V_m^\pm v\|^2 = \|v_0\|^2 + \|v_{D-1}\|^2 \le \|v\|^2 \quad (v \in K_m). \qquad (3)
$$

$\bigcup K_m$ 的完备化是可分的；又因 $\dim K_{m+1} \ge 3\dim K_m$，它是无限维的，故与 $\ell^2$ 酉等价。固定一个这样的等价，把 $K_0 \subset K_1 \subset \cdots$ 看作 $\ell^2$ 的子空间；下文不再用到 $\ell^2$ 的坐标。设 $P_m$ 是到 $K_m$ 的正交投影；由于 $K_m$ 递增且并稠密，对一切 $\xi \in \ell^2$ 有 $P_m\xi \to \xi$。

对 $A \in B(K_n)$，$A\otimes 1$ 扩张 $A$（它把 $([b]_0 + [b]_{D-1})/\sqrt2$ 送到 $([Ab]_0 + [Ab]_{D-1})/\sqrt2$）且范数不变；迭代即知 $A$ 扩张为 $\hat A \in B(\ell^2)$，$A \mapsto \hat A$ 是等距的单位化同态，且 $\widehat{A\otimes 1} = \hat A$。（在 $K_m$（$m > n$）上，$\hat A$ 是 $A \otimes 1 \otimes \dots \otimes 1$，而不是把 $A$ 零扩张。）由 (a)，$\|\hat T_{n+1} - \hat T_n\| = \|T_{n+1} - T_n\otimes 1\| \le \tau_{n+1}$，故 $T = \lim\hat T_n$ 在范数下存在，且

$$
\|T\| \le 1, \qquad \|T - \hat T_n\| \le 2\tau_{n+1}. \qquad (4)
$$

## 5 定理的证明

设 $M$ 是 $\ell^2$ 的闭子空间，$T$-不变，且 $\{0\} \ne M \ne \ell^2$；取单位向量 $\xi \in M$、$\zeta \perp M$，则对一切多项式 $q$ 有 $\langle q(T)\xi, \zeta\rangle = 0$。

取 $n \ge 1$ 使 $a = P_{n-1}\xi$、$b = P_{n-1}\zeta$ 与 $\xi, \zeta$ 的距离都在 $\frac18$ 以内；于是 $\frac78 \le \|a\|, \|b\| \le 1$。令 $\mu = \mu_n$。对 $N \ge n$ 令 $v = P_N\xi$、$w = P_N\zeta$，$\delta_N = \|\xi - v\| + \|\zeta - w\| \to 0$；因 $a, b \in K_N$，有 $\|v - a\| = \|P_N(\xi - a)\| \le \frac18$、$\|w - b\| \le \frac18$。

**纤维（FIBERS）。** 对 $s \in \{\pm\}^{N-n}$ 令 $V^s = V_{n+1}^{s_{n+1}}\cdots V_N^{s_N} : K_N \to K_n$，$\mathbb{E}_s$ 表示对 $s$ 取平均。逐层用 (3) 得 $\mathbb{E}_s\|V^su\|^2 \le \|u\|^2$，且 $V^sa = a$，故 $\mathbb{E}_s\|V^sv - a\|^2 = \mathbb{E}_s\|V^s(v-a)\|^2 \le \frac1{64}$；由切比雪夫不等式，满足 $\|V^sv - a\| \ge \frac14$ 的 $s$ 至多占四分之一，对 $w, b$ 同理。对其余的 $s$（至少一半）有 $\|V^sv\| \le \frac54$，且因 $V_n^-a = a$、$\|V_n^-\| = \sqrt2$，得 $\|V_n^-V^sv\| \ge \frac78 - \frac{\sqrt2}4 > \frac12$；对 $w$ 用 $V_n^+$ 同理。于是 REACH（用于走向第 $n$ 层的那一步）给出 $A_s \in I_1(T_n)$ 使 $\operatorname{Re}\langle A_sV^sv, V^sw\rangle \ge \mu$；其余 $s$ 取 $A_s = 0$。则 $C = \mathbb{E}_s(V^s)^*A_sV^s$ 满足 $\operatorname{Re}\langle Cv, w\rangle = \mathbb{E}_s\operatorname{Re}\langle A_sV^sv, V^sw\rangle \ge \mu/2$。

**分裂（SPLITTING）。** 对任意一族 $A_s \in I_1(T_n)$（$C = \mathbb{E}_s(V^s)^*A_sV^s$），存在 $A \in I_1(T_N)$ 使 $\|A - C\| \le \rho_N := \sum_{n<m\le N}\gamma_m$。对 $N$ 归纳。$N = n$ 时取 $A = C$。$N > n$ 时按 $s_N$ 归并：因 $\frac12(V^-)^*BV^-v = [Bv_0]_0$、$\frac12(V^+)^*BV^+v = [Bv_{D-1}]_{D-1}$，有 $C = C_- \oplus 0 \oplus \dots \oplus 0 \oplus C_+$，其中 $C_\pm$ 是第 $N-1$ 层上同形的量。用归纳假设给出的 $A_\pm \in I_1(T_{N-1})$ 替换 $C_\pm$，代价为 $\max_\pm\|A_\pm - C_\pm\| \le \rho_{N-1}$；再用 SPLIT（引理 2(c)，取 $L = L_{N-1}$、$\tau = \tau_N$）得 $A = G$，再增加 $\gamma_N$；而 $\rho_{N-1} + \gamma_N = \rho_N$。

**取极限（LIMIT）。** 对 FIBERS 的那一族取分裂所得的 $A$；因 $\|v\|, \|w\| \le 1$，有 $\operatorname{Re}\langle Av, w\rangle \ge \mu/2 - \rho_N$。写 $A = p_A(T_N)T_N^2$、$q = z^2p_A$，则 $\hat A = q(\hat T_N)$，由 (1)、(4) 得 $\|q(T) - \hat A\| \le 4L_N\tau_{N+1} \le \gamma_{N+1}$。又 $\|\hat A\| \le 1$、$\hat Av = Av$、$\|\xi\| = \|\zeta\| = 1$，故 $|\langle\hat A\xi, \zeta\rangle - \langle Av, w\rangle| \le \delta_N$，$|\langle(q(T) - \hat A)\xi, \zeta\rangle| \le \gamma_{N+1}$。由 (2)，

$$
\operatorname{Re}\langle q(T)\xi, \zeta\rangle \ge \mu/2 - \rho_N - \gamma_{N+1} - \delta_N \ge \mu/4 - \delta_N > 0
$$

对充分大的 $N$ 成立，与 $\langle q(T)\xi, \zeta\rangle = 0$ 矛盾。$\blacksquare$

## 6 Lean 形式化

该论证已在上 Lean 4（基于 Mathlib）形式化。形式化逐项对应本文：块与估计 (1)、引理 1、引理 2 的三部分、含 (2)–(4) 的构造，以及 FIBERS、SPLITTING、LIMIT 三步，都有同名的 Lean 对应物。Lean 证明或陈述形式与本文不同之处，记录在 `DEVIATIONS.md`。主要差别是不构造算子 $\hat A$：嵌入 $K_n \to \ell^2$ 来自嵌套的正交基；$T$ 取算子 $T_nP_n$（即把 $T_n$ 零扩张）的强极限，而非 $\hat T_n$ 的范数极限；(4) 的第二个估计只在 $K_n$ 上证明；LIMIT 一步改用 $q(T)$ 在 $K_N$ 上的相应估计与界 $\|q(T)\| \le 2$，代价是常数（$\delta_N$ 换成 $2\delta_N$）。

工程使用 Lean 4.34.1 与 Mathlib 提交 `d13f23b7`，不含 `sorry`，不声明公理，定理只依赖 `propext`、`Classical.choice`、`Quot.sound`。除 Lean 自身内核外，两个独立的 Lean 内核导出检查器 con-leche 与它的 Rust 移植 con-ron 都接受了主定理的导出。主陈述如下（原样照抄）：

```lean
abbrev L2 : Type := lp (fun _ : Nat => Complex) 2

theorem onL2 : ∃ T : L2 →L[Complex] L2, ∀ M : Submodule Complex L2,
    IsClosed (M : Set L2) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

def ISP : Prop := ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace Complex H]
    [CompleteSpace H] [TopologicalSpace.SeparableSpace H],
    ¬ FiniteDimensional Complex H → ∀ T : H →L[Complex] H,
    ∃ M : Submodule Complex H, IsClosed (M : Set H) ∧ M ≠ ⊥ ∧ M ≠ ⊤ ∧ ∀ x ∈ M, T x ∈ M

theorem not_ISP : ¬ ISP
```

## 7 相关工作

2026 年 11 月 5 日，Claude 在证明过程中读到 OpenAI 2026 年 10 月关于超不变子空间的结果（见 Y. Xie 的综述 §9.4.3）中的一个构造，并从中获得灵感：两者都用一个「移位式」的块拼出算子，每个块的不变子空间构成一条链。他们的构造用与该算子交换的投影把各块隔开，而一个没有不变子空间的算子不可能有这样的投影；本篇改为用**小扰动**把同一块的多个 copy 耦合起来，使得 $T$ 的多项式仍能在各 copy 上几乎独立地作用。

2023 年 Enflo 与 Neville 各有一篇预印本宣布希尔伯特空间上不变子空间问题的**肯定**解决，结论与定理 1 相反。

## 参考文献

- **[AH11]** S. A. Argyros and R. G. Haydon, *A hereditarily indecomposable $\mathcal L_\infty$-space that solves the scalar-plus-compact problem*, Acta Math. **206** (2011), 1–54.
- **[CP11]** I. Chalendar and J. R. Partington, *Modern approaches to the invariant-subspace problem*, Cambridge Tracts in Mathematics 188, CUP, 2011.
- **[Enf87]** P. Enflo, *On the invariant subspace problem for Banach spaces*, Acta Math. **158** (1987), 213–313.
- **[Enf23]** P. H. Enflo, *On the invariant subspace problem in Hilbert spaces*, arXiv:2305.15442, 2023.
- **[Lean]** L. de Moura and S. Ullrich, *The Lean 4 theorem prover and programming language*, CADE 28, LNCS 12699, Springer, 2021, 625–635.
- **[Lom73]** V. I. Lomonosov, *Invariant subspaces of the family of operators that commute with a completely continuous operator*, Funkcional. Anal. i Priložen. **7** (1973), no. 3, 55–56.
- **[Mathlib]** The mathlib Community, *The Lean mathematical library*, CPP 2020, ACM, 367–381.
- **[Nev23]** C. W. Neville, *A proof of the invariant subspace conjecture for separable Hilbert spaces*, arXiv:2307.08176, 2023.
- **[OpenAI26]** OpenAI, *Backward intertwiners and a transitive commutant*, AI-generated manuscript, 27 September 2026, in the October 2026 release of AI-generated mathematics, `github.com/openai/math`, 2026.
- **[Rea84]** C. J. Read, *A solution to the invariant subspace problem*, Bull. London Math. Soc. **16** (1984), 337–401.
- **[Rea85]** C. J. Read, *A solution to the invariant subspace problem on the space $\ell_1$*, Bull. London Math. Soc. **17** (1985), 305–317.
- **[RR03]** H. Radjavi and P. Rosenthal, *Invariant subspaces*, 2nd ed., Dover, 2003.
- **[Xie26]** Y. Xie, *What the machine invented: mining new mathematical instruments from OpenAI's October 2026 release of AI-generated mathematics*, arXiv:2610.17090, 2026.

## 译注

1. 原文摘要中的「copies」指同一空间的多份正交拷贝，中文数学文献常写作「拷贝」或「副本」，此处保留「copies」以对应 $D$ 个槽的构造。
2. 引理 2 的两条条件 REACH 与 SPLIT 在证明中分别承担「在每层抓住两个向量」与「把各层算子拼回单个多项式」的职责，译文保留英文名以便与 Lean 代码里的命名对应。
3. 本文与 2023 年 Enflo、Neville 两篇**肯定**结论的预印本直接冲突；原文把这一点放在相关工作里陈述，未作裁决，译文照实保留。
