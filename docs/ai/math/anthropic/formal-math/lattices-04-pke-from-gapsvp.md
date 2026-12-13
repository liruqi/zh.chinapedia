---
title: 由 $\tilde O(n)$ 内 GapSVP 出发的公钥加密（经典归约）
sidebar_position: 8
tags: [AI数学, Anthropic, Claude, Lean, 格密码, LWE, 公钥加密]
---

# 由 $\tilde O(n)$ 内 GapSVP 出发的公钥加密（经典归约）

> 原文：*Public-key encryption from GapSVP within $\tilde O(n)$, classically: an adaptive reduction to decision LWE in dimension $kn$ with exponential modulus*
> 作者：Anthropic（Claude）· 2026 年 11 月
> 仓库：`anthropics/formal-math/lattices/papers/04-pke-from-gapsvp-classical.pdf`

## 摘要

我们给出两个从秩 $n$ 的 GapSVP 到维数 $kn$（$k \le n^{O(1)}$）的**判定 LWE** 的经典归约，噪声率 $\alpha \ge n^{-O(1)}$、模 $q \ge 2^{n/2}/\alpha$，逼近因子取 $\tilde O(kn\alpha^{-1/k})$ 而非 $\tilde O(n/\alpha)$；$k = 1$ 的情形分别属于 Peikert（search LWE）与 Peikert–Regev–Stephens-Davidowitz（任意模数的判定 LWE）。我们的归约运行时间为 $n^{O(k)}$ 与 $n^{O(1)}(\log n)^{O(k)}$，再乘输入长度的多项式。因此，模 $2^n$、维数 $kn$ 的 Regev 加密体制，在适当参数与可忽略解密误差下，对经典概率多项式时间算法是 IND-CPA 安全的——除非这样的算法能在无穷多个秩 $n$ 上、以 $n^{1+1/k+o(1)}$（固定 $k$），或以 $n(\log n)^{3/2+\delta}$（$\delta > 0$，且 $k = \Theta(\log n/\log\log n)$ 适当）的因子解出 GapSVP。对公钥加密，已发表的多项式时间归约从 GapSVP 达到的因子在经典情形是 $\tilde O(n^2)$、量子情形是 $\tilde O(n^{1.5})$；找到因子更小的到 LWE 的归约属于 Bennett 提出的一个公开问题。结合 Brakerski–Langlois–Peikert–Regev–Stehlé 的归约，第二个归约说明：对 $c, \delta > 0$，维数 $n' = \Theta(n^2\log n/\log\log n)$、噪声率 $n^{-c} \le \beta < 1$（可有效计算）、模 $2^{n}n'/\beta \le q' \le 2^n$（包括多项式模数）的判定 LWE，经典地至少与秩 $n$ 上因子 $n(\log n)^{3/2+\delta}$ 内的 GapSVP 一样难。第一个归约在 $\tilde O(k\sqrt n\alpha^{-1/k})$ 内还适用于「格子 $U \ne 0$ 上 $\det(U)^{1/\mathrm{rk}\,U}$ 的最小值」的间隙问题。

## 1 引言

### 1.1 主结果

按已发表的多项式时间归约，公钥加密可建立在 GapSVP 的困难性上：量子算法下因子 $\tilde O(n^{1.5})$，经典算法下 $\tilde O(n^2)$；这里 $\tilde O$ 隐藏 $(\log n)^{O(1)}$ 因子。这些论文把秩 $n$、因子 $\tilde O(n/\alpha)$ 内的 GapSVP 归约到维数 $n$、模 $q$、噪声率 $\alpha$ 的 search LWE：Regev 的条件是 $\alpha q > 2^n$，Peikert 的条件是 $q \ge 2^{n/2}$；两个归约都可推广到判定版本，且对模数无代数限制。加密体制在 Regev 的多项式模数下需要 $\alpha \approx n^{-1/2}$，在 Peikert 的指数模数下需要 $\alpha \approx n^{-1}$。找到逼近因子更小的到 LWE 的归约，是 Bennett 公开问题的一部分。

**定义 1.1**。(a) 对格 $U \ne 0$，令 $\mathrm{nd}(U) = \det(U)^{1/\mathrm{rk}\,U}$ 为其**正规化行列式**，$\det(U)$ 是 $(\mathrm{span}\,U)/U$ 的体积，即一组基的 Gram 矩阵行列式的平方根。格 $L$ 的**最小正规化行列式** $\mathrm{nd}_{\min}(L)$ 是 $\mathrm{nd}(U)$ 在 $L$ 的所有非零子格（所有秩）上的最小值。

(b) 对 $\gamma \ge 1$，秩 $n$、因子 $\gamma$ 内的 **GapSVP** 是承诺问题 $\mathrm{GapSVP}_\gamma$ 在全秩格上的限制：给定秩 $n$ 的格 $L \subset \mathbb{Q}^n$ 的基与有理数 $d > 0$，已知 $\lambda_1(L) \le d$ 或 $\lambda_1(L) > \gamma d$，判定是哪种；$\lambda_1(L)$ 是 $L$ 的第一最小值，即非零格向量的最小欧几里得范数。概率算法解此问题，指对每个这样的输入以至少 $\frac23$ 的概率答对。

(c) $\mathrm{LWE}_{n',m,q,\alpha}$ 是带取整高斯误差的 LWE 的平均情形**判定**版本，即把 $m$ 个对 $(a, \langle a, s\rangle + e) \in \mathbb{Z}_q^{n'}\times\mathbb{Z}_q$ 与 $m$ 个独立均匀的对区分开。这里 $s \in \mathbb{Z}_q^{n'}$ 为所有对共有，$s$、向量 $a$ 与误差 $e$ 相互独立，$s$ 与各 $a$ 均匀，每个误差是宽度 $\alpha q$ 的连续高斯取整到最近整数（模 $q$ 后即 Regev 的分布 $\bar\Psi_\alpha$）。$n'$ 是维数、$q$ 是模数、$\alpha$ 是噪声率。

(d) **无状态神谕**对每次查询以只依赖该查询的概率接受或拒绝；给定查询，回答与先前的回答及一切其他随机选择独立。它在 $\mathrm{LWE}_{n',m,q,\alpha}$ 上的**优势**是「接受如上 $m$ 个 LWE 样本」与「接受 $m$ 个均匀对」两个概率之差的绝对值。每次查询都用新鲜随机性运行的概率算法是无状态神谕。

由 Minkowski 第一定理，秩 $n$ 的格满足 $\lambda_1(L)/n \le \mathrm{nd}_{\min}(L) \le \lambda_1(L)$。

**定理 1.2**。对每个 $c \ge 1$，存在数 $C$ 与概率算法：设 $n \ge 3$、$q \ge 2$、$k, m, p \ge 1$ 为整数，$0 < \alpha < 1$ 且 $\alpha^2$ 有理，$k, m, p, 1/\alpha \le n^c$、$\alpha q \ge 2^{n/2}$；令 $T_0 = \ln n + \sqrt k\ln\ln n$。给定这些数、秩 $n$ 的格 $L \subset \mathbb{Q}^n$ 的基、有理数 $d > 0$、以及在 $\mathrm{LWE}_{kn,m,q,\alpha}$ 上优势至少 $1/p$ 的无状态神谕，算法以至少 $\frac23$ 的概率判定

$$
\lambda_1(L) \le d \quad\text{还是}\quad \lambda_1(L) > Ckn\,T_0\,(T_0/\alpha)^{1/k}\,d,
$$

时间为 $n(\ln n)^{kC}$ 乘输入比特长度的多项式。

**定理 1.3**。对每个 $c \ge 1$，存在数 $C$ 与概率算法：数同定理 1.2，但取 $T_0 = \ln n + \sqrt k\ln n$。给定同样的输入与神谕，算法以至少 $\frac23$ 的概率判定

$$
\mathrm{nd}_{\min}(L) \le d \quad\text{还是}\quad \mathrm{nd}_{\min}(L) > C\sqrt{kn}\,T_0\,(T_0/\alpha)^{1/k}\,d,
$$

时间为 $n^{Ck}$ 乘输入比特长度的多项式。

定理 1.3 由第一个归约证明（§6），定理 1.2 由第二个归约证明（§7）。对有界的 $k$，定理 1.3 蕴含定理 1.2；对一切 $k$，定理 1.3 与上述 $\lambda_1$ 和 $\mathrm{nd}_{\min}$ 的不等式给出定理 1.2 的断言，只是 $T_0$ 与运行时间取定理 1.3 的。第二个归约判定的是「$\lambda_1(L) \le d$ 还是 $\mathrm{nd}_{\min}(L) > \gamma d$」（定理 7.15），其中 $\gamma$ 使 $n\gamma$ 不超过定理 1.2 的逼近因子；如果把 $\lambda_1(L) \le d$ 换成承诺 $\mathrm{nd}_{\min}(L) \le d$，结论仍然成立——前提是 $\mathrm{nd}_{\min}$ 在格的张量积上可乘，这是 Bost 的一个问题（注 7.17）。

对 $k = 1$，逼近因子就是既有到 search LWE 的归约的因子，差对数因子：定理 1.2 的 $k = 1$ 情形（差对数因子）属于 Peikert 与 Peikert–Regev–Stephens-Davidowitz；对素因子多项式有界的适当模数（含 2 的幂），它可由 Peikert 的结果与 search-to-decision 归约得到。离散高斯误差的情形见相关文献，那里允许更小的模数，代价是模数与运行时间之间的权衡。定理 1.3 的问题是「最稠密子格问题」的间隙版本：后者问的是 $L$ 的非零子格 $U$ 满足 $\mathrm{nd}(U) \le \gamma\,\mathrm{nd}_{\min}(L)$，对某个 $\gamma = O(\log n)$，这样的子格可由概率算法在 $2^{O(n)}$ 时间内找到。若 $0 < \varepsilon \le \frac12$ 且 $\ln(1/\varepsilon) \le (\log n)^{O(1)}$，则 $\mathrm{nd}_{\min}(L)$ 在 $(\log n)^{O(1)}$ 因子内是对偶格平滑参数 $\eta_\varepsilon$ 的倒数，故定理 1.3 也适用于该参数的逼近（推论 8.4）。若定理 1.2 中 $\lambda_1(L) \le d$、或定理 1.3 中 $\mathrm{nd}_{\min}(L) \le d$，则对每个无状态神谕输出都以至少 $\frac23$ 的概率正确，**无需关于其优势的假设**（定理 7.15(a)、定理 6.3(a)，二者对一般参数成立）。

### 1.2 结果的含义

把这两个归约与 Regev 的加密体制结合，即得摘要中的 IND-CPA 结论：体制的模为 $2^n$、维数 $kn$，只要不存在能在无穷多个秩上以 $n^{1+1/k+o(1)}$（固定 $k$）或 $n(\log n)^{3/2+\delta}$（$k = \Theta(\log n/\log\log n)$）的因子解 GapSVP 的经典概率多项式时间算法，它就是 IND-CPA 安全的。这里的关键是：逼近因子从 $\tilde O(n)$ 提到 $\tilde O(kn\alpha^{-1/k})$，当 $k$ 取 $\Theta(\log n/\log\log n)$ 时可把因子压到 $n(\log n)^{3/2+\delta}$ 量级——而这是目前已知最好的经典归约因子。

反向的合成（第二个归约 + Brakerski 等人的归约）给出：判定 LWE 在维数 $n' = \Theta(n^2\log n/\log\log n)$、噪声率 $n^{-c} \le \beta < 1$、模 $2^n n'/\beta \le q' \le 2^n$（**包括多项式模数**）下，经典地至少与秩 $n$ 上 $n(\log n)^{3/2+\delta}$ 内的 GapSVP 一样难。这一点值得强调：以往「多项式模数的 LWE 与 GapSVP 一样难」只知道在更强假设或量子归约下成立。

## 2 两个归约的结构

**第一个归约**（§6，定理 6.3）。它把 GapSVP 归约到「维数 $kn$、模 $q \ge 2^{n/2}/\alpha$ 的判定 LWE」，逼近因子 $\tilde O(k\sqrt n\alpha^{-1/k})$。技术核心是把 $\mathrm{nd}_{\min}$（或 $\lambda_1$）的比较写成「稠密子格的间隙问题」，再用 LWE 神谕在**张量积格**上逐层估计：$k$ 层张量积把逼近因子中的 $\alpha^{-1}$ 摊成 $\alpha^{-1/k}$，这正是 $k$ 的由来。运行时间 $n^{O(k)}$ 来自 $k$ 层构造与每层的估计次数（至多 $1/\varepsilon$ 次，$\varepsilon = M^{-22k}$）。

**第二个归约**（§7，定理 7.15）。它是**自适应**的：算法在运行中根据神谕的回答决定下一次查询的格与目标（算法 7.14 与 7.11 交替），最终判定 $\lambda_1(L) \le d$ 还是 $\mathrm{nd}_{\min}(L) > \gamma d$。其逼近因子在 $n\gamma$ 的意义下与定理 1.2 一致，运行时间 $n^{O(1)}(\log n)^{O(k)}$，优于第一个归约的 $n^{O(k)}$。两个归约互不包含：第一个给出 $\mathrm{nd}_{\min}$ 的间隙版本（定理 1.3），第二个给出 $\lambda_1$ 的版本（定理 1.2）且对一切 $k$ 都可用。

两个归约都只用 LWE 神谕的**优势**（至少 $1/p$），不假设它是求解器；并且对「承诺成立的那一侧」无需任何优势假设。

## 3 各节内容提要

| 节 | 内容 |
| --- | --- |
| §1 | 引言、定义（$\mathrm{nd}$、GapSVP、LWE、无状态神谕）、定理 1.2 与 1.3、与已知结果的比较。 |
| §2 | 预备：格的张量积、$\mathrm{nd}$ 的性质、$\lambda_1$ 与 $\mathrm{nd}_{\min}$ 的不等式、平滑参数。 |
| §3–§5 | 估计子程序：由 LWE 神谕估计 $\mathrm{nd}$（算法 5.5）、误差分析与成功概率。 |
| §6 | 第一个归约（定理 6.3）：$k$ 层张量积、$\mathrm{nd}_{\min}$ 的间隙判定、定理 1.3 的证明。 |
| §7 | 第二个归约（定理 7.15）：自适应查询、从 $\mathrm{nd}_{\min}$ 的界到 $\lambda_1$ 的判定、定理 1.2 的证明。 |
| §8 | 应用：Regev 体制的 IND-CPA 安全性、平滑参数的逼近（推论 8.4）、与既有归约的比较。 |

## 译注

1. 本文的标题强调 **classically**（经典）：此前 $\tilde O(n)$ 级的 GapSVP 到 LWE 的归约多以量子形式出现（Regev），或需要更大的逼近因子。这里把因子降到 $\tilde O(kn\alpha^{-1/k})$，代价是 LWE 的维数变成 $kn$、模数是指数级的 $2^n$。
2. 「adaptive reduction」（自适应归约）指归约在运行中根据神谕回答选择下一次查询；这与「一次生成全部查询」的非自适应归约不同，也是第二个归约能取得 $n^{O(1)}(\log n)^{O(k)}$ 时间的原因。
3. 「stateless oracle」（无状态神谕）的引入是为了让优势的定义干净：每次查询用新鲜随机性，回答因此与历史无关，归约才能把多次查询视为独立试验。
4. 本页译摘要与第 1 节（含两个主定理），并对第 2 节的结构与 §3–§8 作提要；详细证明未逐段翻译。
