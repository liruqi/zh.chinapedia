---
title: 黎曼猜想缩短证明纲要
description: Michael O. Rubinstein《黎曼猜想缩短证明纲要》中文译本（v1.5.7）
date: 2026-11-30
source: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf
version: 1.5.7
---

# 黎曼猜想缩短证明纲要

**Michael O. Rubinstein**（滑铁卢大学纯粹数学系）

> 版本 1.5.7，2026 年 11 月 29 日
>
> 原文：[AN OUTLINE OF THE SHORTENED PROOF OF THE RIEMANN HYPOTHESIS](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf)
>
> 本文是原文的中文翻译，章节、定理与公式编号均与原文一一对应。术语与英文原文并列处，以英文为准；引用文献保留英文原题。

**摘要.** 本文给出[黎曼猜想](https://zh.chinapedia.org/wiki/math/%E9%BB%8E%E6%9B%BC%E7%8C%9C%E6%83%B3)之缩短形式证明的纲要。第 1–4 步把黎曼猜想归约为：对某个虚二次域 $\Q(\sqrt{-d})$ 中惰性素数上的一个和式，证明一个单侧界——这四步分别是 Landau 判别法、素数和式、一个正性论证，以及二次 twist 的零点密度估计。第 5–8 步解释其机制：切比雪夫原理；具有复乘的函数的导数被惰性素数强制整除；一个高斯范数与 Chowla–Selberg 周期，使“大小”可以与“整除性”相比较；以及用格拉姆行列式取代单个整数。第 9–10 步说明三个定理——上界（A、B）与下界（C），都相对于一个从不被计算的巨大主项——如何给出主不等式，并由此给出界 $y^{-1/2+\varepsilon}$，其中指数 $1/2$ 来自迭代了 $\sqrt{x}$ 次的 theta 提升。第 11–14 步概述这三个定理的证明：一个使提升可计算的跷跷板恒等式；大小与整除性的对账；一个二阶矩论证；以及由乘积公式出发、使用 twist、Hecke L 值与欧拉系统的下界。第 15 步把论证推广到 Dirichlet L 函数。附录给出数值算例。

## 0. 纲要

**1. 单侧界（Landau，1905）。** 计数素数时的误差只需从上界控制，因为临界线之外的一个零点会迫使它在两个方向上都变大。（§1）

**2. 惰性素数上的和式。** 证明通过一个加权和来计数素数：对在一个精心选取的虚二次域 $\Q(\sqrt{-d})$ 中保持素性的素数 $p$，取其在 $p^{h}\equiv 1 \pmod Q$ 的奇次幂上的加权和；并证明该和式的误差至多为 $y^{-1/2+\varepsilon}$。（§2）

**3. 无循环论证。** 被 twist 的 L 函数的零点以与 $\zeta$（[黎曼 ζ 函数](https://zh.chinapedia.org/wiki/math/%E9%BB%8E%E6%9B%BC%CE%B6%E5%87%BD%E6%95%B0)）的零点相反的符号进入和式，因此要排除 $\zeta$ 的某个给定零点，只需选出一个 $d$，使 $\varphi(Q)$ 个 twist $L(s,\psi\chi_{d})$（$\psi \bmod Q$）在临界线右侧、围绕该零点的一个固定方盒内都没有零点。（§3）

**4. 二次 twist 的零点密度。** 靠近临界线的 twist 零点随 $d$ 增大而变密，但距其固定距离之外的零点稀少，故大多数素数 $d$ 在该方盒内没有零点。（§4）

**5. 切比雪夫原理。** 一个被许多素数整除、但本身不太大的正整数，可以从上方界定这些素数上的一个和式。（§5）

**6. 复乘强制惰性素数的整除性。** 具有复乘的函数的导数被惰性素数的指定幂次整除，而且每个素数只舍入一次，而不是像切比雪夫阶乘那样在每个素数幂处都要舍入。（§6）

**7. 高斯范数与周期。** 把导数向量（写成 theta 函数变量的多项式）放在一个高斯范数中度量——其中单项式 $z^{j}$ 的平方长度为 $j!$——就能在主阶上比较大小与整除性；而在线性项上，格的周期经由 Chowla–Selberg 公式提供素数和式的常数 $\frac{L'}{L}(1,\chi_{d})-\gamma$。（§7）

**8. 格拉姆行列式。** 许多此类向量的平方体积，上界由 Hadamard 不等式给出，下界则由乘积公式给出——后者是“非零整数至少为 1”的高维版本。（§8）

**9. 一个主项，双侧界定。** 定理 A 与 B 给出上界，定理 C 相对于同一个巨大主项 $h$ 给出下界，于是 $h$ 无需被计算就自行消去，只留下控制素数和式误差的一个不等式。（§9）

**10. 迭代与平方根。** 每个 theta 提升都再贡献一次惰性素数整除性，增益关于 $m$ 是线性的；而累积代价的界关于 $m$ 是二次的。取 $m\asymp \sqrt{x}$ 便使这些代价保持在误差预算之内，再除以 $m$ 就得到指数 $\tfrac12$，从而得到黎曼猜想。（§10）

**11. 跷跷板恒等式。** 沿一条以不定空间开头的酉群链所作的提升，由积分而非有限类和定义；它等于一个固定常数乘以沿一条正定格链所作的提升——后者是 CM theta 导数的有限矩阵，因此其大小与整除性都是可计算的。（§11）

**12. 短形式（定理 A）。** 对所有权值，把每个导数的大小与其被保证的惰性素数整除性相加，并选取一个辅助素数 $N$ 吸收剩余的线性项，即可证明：提升比主项 $h$ 短 $m\cdot \mathrm{rem}$，误差很小。（§12）

**13. 足够多的形式（定理 B）。** 一个二阶矩计算表明，庞加莱级数几乎是一个等距，其平移均匀铺开，因此可控数量的短形式平移就填满了目标空间的几乎全部。（§13）

**14. 整形式是长的（定理 C）。** 在每个素数 $\ell$ 处读取乘积公式——该处使用为 $\ell$ 选定的一个特征作 twist——就把下界化为 Hecke L 值的比值，而其中出现的分母可用欧拉系统界定。（§14）

**15. Dirichlet L 函数。** 同一论证把 $Q$ 换成 $Q$ 乘以模数，就证明了每个 Dirichlet L 函数的[广义黎曼猜想](https://zh.chinapedia.org/wiki/math/%E5%B9%BF%E4%B9%89%E9%BB%8E%E6%9B%BC%E7%8C%9C%E6%83%B3)。（§15）

**算例.** 附录 A 在三个小模型上以真实数字实施第 6–10 步的构造：单个向量、一个 $8\times 8$ 格拉姆行列式，以及在三个格类上的一条提升链。

第 1–4 步构成解析归约：它们把黎曼猜想归约为——对某个固定剩余类中的每个素数 $d$——某个素数和式的上界。第 5–8 步描述证明该界的对象及其为何有效。第 9–10 步由三个定理 A、B、C 导出该界，从而导出黎曼猜想；第 11–14 步概述三者的证明。解析归约与构造之间只通过下面的界 (2.9) 相互作用，而构造也只通过第 9 节的主不等式 (M) 达到该界。

### 论证梗概

在细节之前，先说明整个论证如何拼合。记号在本节稍后汇总，每一点都在所指的章节中展开。

**素数和式（第 2 步）。** 令 $Q=18480$，令 $d\equiv Q/2-1 \pmod Q$ 为素数，并置 $K=\Q(\sqrt{-d})$。令 $\chi_{d}$ 为模 $d$ 的 Legendre 符号，$\Lambda$ 为 von Mangoldt 函数，$\varphi$ 为欧拉函数。在解析一侧，缩短证明是经典的。它考虑和式

$$
S_{d}(y)=\sum_{\substack{n\le y\\ n\equiv 1 \pmod Q}}\Lambda(n)\bigl(1-\chi_{d}(n)\bigr)\left(\frac{1}{n}-\frac{1}{y}\right)
$$

（见 (2.3)），只有一个参数，即素数 $d$。（较早的双素数表述使用因子 $1+\chi_{q_{\mathrm{old}}}(n)$ 与 $1-\chi_{d}(n)$，带两个素数参数 $q_{\mathrm{old}}$ 与 $d$。）整除 $Q$ 的每个素数在 $K$ 中分裂。构造要求 $Q$ 是 $1680=2^{4}\cdot 3\cdot 5\cdot 7$ 的倍数，理由来自算术一侧：因子 $16$ 与 $3$ 给出 $d\equiv 7 \pmod 8$ 与 $d\equiv -1\pmod 3$，使得 $2$ 与 $3$ 分裂，正如构造所需；而因子 $5$ 与 $7$，连同 $Q$ 的某个辅助倍数 $q$ 中 $2$ 与 $3$ 的幂次，确保构造中使用的分圆域包含 $5040=7!$ 次单位根。Lean 证明取 $Q=18480=1680\cdot 11$，我们也如此，尽管因子 $11$ 并不必要（第 6 节）。

除分歧素数 $d$ 的幂次（单独处理，见第 12 节）之外，因子 $1-\chi_{d}(n)$ 把和式限制在 $K$ 中惰性素数的奇次幂上。对于这些项，具有 $K$ 之复乘的 theta 函数强制指定的整除性。这个特定的光滑化权 $\frac1n-\frac1y$ 来自算术一侧出现的素数幂计数。条件 $n\equiv 1 \pmod Q$ 同样来自算术一侧。

固定一个大的整数 $x$，它是 $y$ 的取值，和式要在该处被界定。证明把以集合 $\Phi_{a}$ 为指标（$\tau\equiv 1\pmod Q$ 的剩余类，在模 $q$ 的单位群中）的微分坐标，与以 $\Phi_{b}$ 为指标（一个稀疏的、$\equiv -1\pmod Q$ 的剩余类子集）的坐标配对。对惰性素数的奇次幂 $p^{h}$，配对剩余类同余（引理 6.1，来自 $p$ 处的 Frobenius 自同构）把 $\tau$ 与 $-p^{h}\tau$ 配对。对于 $\tau\in\Phi_{a}$，其配对点只有在 $p^{h}\equiv 1 \pmod Q$ 时才可能落在 $\Phi_{b}$ 中。这就在截断 $x$ 处产生了 $n\equiv 1\pmod Q$ 所需的贡献。其余坐标在更大的截断 $x_{1}$ 处、对模 $Q$ 的所有类都有贡献，而该贡献由经典素数定理处理（第 9 节）。

**零点（第 1、3、4 步）。** 由于同余条件，和式涉及模 $Q$ 的所有特征 $\psi$，包括主特征（它给出 $\zeta$），并且经由 $\chi_{d}(n)$ 涉及所有被 twist 的特征 $\psi\chi_{d}$。类 $n\equiv 1$ 给每个 $\psi$ 相同的权 $1$。因此若若干 $L(s,\psi)$ 在同一点 $\rho$ 取零，它们的贡献相加，无法抵消 $\zeta$ 的零点贡献。$L(s,\psi\chi_{d})$ 的零点以相反符号进入，可能把它抵消。但对 $\zeta$ 的一个位于临界线右侧的固定零点 $\rho$，可以选出 $d$，使得没有 $L(s,\psi\chi_{d})$ 在包含 $\rho$ 的方盒 $\operatorname{Re}s\ge\beta,\ |\operatorname{Im}s|\le H$ 内有零点，其中 $\tfrac12<\beta<\operatorname{Re}\rho$ 且 $H\ge|\operatorname{Im}\rho|$。该方盒还包含实线段 $(\beta,1)$，这是 Landau 引理（引理 1.1）所需要的：排除 twist 在其中的实零点，才能保证变换没有实极点、其符号不会阻碍正性论证。（用振荡的语言说：若某个 twist 有实零点 $u>\operatorname{Re}\rho$，它会贡献一个量级为 $y^{u-1}$ 的负项，可能掩盖来自 $\rho$ 的正振荡部分。）

尽管 twist 的零点随 $d$ 增大而变密，一个零点密度估计（定理 4.1）表明，对固定的 $\beta>\tfrac12$ 与 $H$，该类中几乎所有素数 $d$ 都使任何 $L(s,\psi\chi_{d})$ 在方盒内无零点（第 3、4 节）。因此只需证明与黎曼猜想相容的单侧界，即对余项

$$
R(y)=S_{d}(y)-\frac{\log y}{\varphi(Q)}-c_{d},
$$

其中 $c_{d}$ 是使 $R(y)\to 0$ 的常数：对每个固定的素数 $d\equiv Q/2-1\pmod Q$ 与每个 $\varepsilon>0$，要求对所有充分大的 $y$ 有 $R(y)\le y^{-1/2+\varepsilon}$。单侧判别法（定理 3.2）随即排除零点 $\rho$。

**整除性与大小（第 5–7 步）。** 原理是切比雪夫的（第 5 节）：一个被许多素数幂强制整除、但本身不太大的量，可以从上方界定这些素数幂上的和式。在惰性素数 $p$ 处，Frobenius 在 $K$ 上表现为复共轭，而具有 $K$ 之整数环复乘的椭圆曲线有超奇异约化。这在相应 theta 函数的高阶导数的适当组合中强制额外的 $p$ 整除性。该现象对 $\Q(i)$ 是经典的：双纽线正弦在原点的、阶数至少为 $p$ 的导数，对每个素数 $p\equiv 3\pmod 4$ 都被 $p$ 整除。增益来自 $p$ 的奇次幂，这正是因子 $1-\chi_{d}(n)$ 所选取的。

基本函数是平移并归一化的 sigma 函数

$$
\theta(z)=\exp\left(-\frac{\pi z\bar{t}_{0}}{A_{\Lambda}}\right)\frac{\sigma_{\Lambda}(z+t_{0})}{\sigma_{\Lambda}(t_{0})},
$$

其中 $\Lambda$ 是一个具有 $K$ 之整数环复乘的格，$A_{\Lambda}$ 是周期平行四边形的面积。半周期 $t_{0}$、$\sigma_{\Lambda}$ 的归一化以及 $\Lambda$ 的尺度在 (6.18) 之后指定。证明对由扭点造成的 $\theta$ 的平移之积、并复合以线性形式求导。用到三条性质。

- **代数性。** $\theta$ 在 $0$ 处的导数是代数数，因此可以谈论整除性并使用乘积公式。
- **Galois 共轭。** 共轭的 theta 导数由共轭格的 theta 函数描述，归一化因子受控。这允许在每个共轭处使用同样的大小估计。
- **大小对整除性。** 构造把对数平方范数与两倍的对数整除性相比较，后者由惰性素数奇次幂处的权 $1-\chi_{d}$ 编码。高斯范数提供阶乘型的大小计费，Chowla–Selberg 周期提供匹配的 $\frac{L'}{L}(1,\chi_{d})-\gamma$ 项。指定的权重与辅助素数 $N$ 完成比较（第 7、12 节）。

**格拉姆行列式、提升与三个定理（第 8–14 步）。** 证明不用单个整数，而用许多向量的格拉姆行列式

$$
\det\bigl(\langle v_{i},v_{j}\rangle\bigr)>0
$$

（第 8 节）。在正定酉群上源形式之归一化庞加莱像的有限平移中，选取彼此独立的目标形式 $y_{i}$。这些 $y_{i}$ 位于 $K$ 的分圆扩张 $E=K(e^{2\pi i/q})$ 上的不定酉群上，而 $v_{i}=\Theta_{1}y_{i}$ 是 $y_{i}$ 沿一条由 $m\asymp\sqrt{x}$ 个 theta 提升组成的链（终止于正定群）的像。该链在目标空间上是单射，故 $v_{i}$ 独立、其格拉姆行列式为正。以不定群开头的那条链上的提升由自守积分而非有限类和定义。跷跷板恒等式（第 11 节）把庞加莱像的提升，差一个固定常数，表示为源形式沿大秩正定埃尔米特格链之提升的有限组合，其矩阵是 theta 导数的有限和。每个提升再贡献一次素数和式，而 $m$ 个提升的累积代价（其界关于 $m$ 是二次的）在此规模的 $m$ 下仍在总误差允许范围之内。

三个定理相对于一个公共的、非常大的主项 $h$ 陈述，给出该界。

- **定理 A** 提供一族张成空间的整源形式，其目标像及其在有限群下的全部平移，在每个共轭处的 $m$ 步提升的平方长度对数至多为 $h-m\cdot\mathrm{rem}$ 加一个误差，其中 $\mathrm{rem}$ 是素数和式各余项的组合。它还界定了平移像的有限族的指数。
- **定理 B** 表明，可控数量的这些目标像的平移张成 $D$ 维目标空间的几乎全部。
- **定理 C** 对几乎填满目标空间的独立目标形式给出 $c+2\delta\ge D(h-\text{误差})$。这里 $c$（余体积）是它们 $m$ 步提升的 $\sigma$-共轭之格拉姆行列式对数的一个上界，对 $\mathbb{C}$ 的所有自同构 $\sigma$ 一致；而 $\delta$（指数）度量清除分母的代价。证明使用乘积公式与 twist，连同 Hecke L 值、Galois 表示与欧拉系统。

定理 A 与 B 提供足够多的、提升很短的目标形式，Hadamard 不等式随即给出可容许的 $c$，而 $\delta$ 也由 A、B 控制。与 C 比较，主项 $h\ge 0$ 消去，留下主不等式 (M)，即 $m\cdot\mathrm{rem}$ 的上界，从而是 $\mathrm{rem}$ 的上界。此时 $\mathrm{rem}$ 由两尺度恒等式 (9.6) 用 $x$ 与 $x_{1}$ 处的余项表出。除以其归一化因子得

$$
R(x)\le \frac{\varphi(Q)(\log b)^{6}}{m}+|R(x_{1})|+(\log b)|R_{1}(x_{1})|,
$$

其中 $b$ 是辅助权重，$R_{1}$ 是无同余条件时的余项。给定 $\varepsilon>0$，先选取 $\eta$ 使 $0<6\eta<\varepsilon$ 且 $\eta<\tfrac{1}{100}$，再让 $x\to\infty$。参数允许 $\log b\le 2x^{\eta}$，而 $\log x_{1}$ 按 $x$ 的正幂增长，故素数定理使最后两项可忽略。由于 $m\ge\sqrt{x}$，这给出对所有大整数 $x$ 有 $R(x)\le x^{-1/2+\varepsilon}$，实数 $y$ 的界随之成立（第 10 节）。最后，把 $Q$ 换成 $Q$ 乘以 Dirichlet 特征 $\chi$ 的模数，就同样得到 $L(s,\chi)$ 的广义黎曼猜想（第 15 步，第 15 节）。

**记号.** 主要字母及其定义所在的节。有些字母被使用两次，已注明；上下文总能判断。

| 记号 | 含义 |
|---|---|
| $Q,d,\chi_{d},K$ | 模数 $18480$；素数 $d\equiv Q/2-1\pmod Q$；模 $d$ 的 Legendre 符号；域 $\Q(\sqrt{-d})$（§2） |
| $S_{d}(y),c_{d},R(y)$ | 素数和式、其常数、其余项（§2）；$R_{1},c_{1}$ 是 $Q=1$ 时的同一对象（§9） |
| $\psi,\xi$ | 模 $Q$ 的 Dirichlet 特征；在 §8–§14 中 $\xi$ 是 $E$ 的范一 idèle 群的特征（一个“twist”）；$\psi(x)$ 也是切比雪夫函数（§1） |
| $q,E,f,\tau$ | $Q$ 的一个倍数；域 $K(e^{2\pi i/q})$；$f=\varphi(q)$；$(\Z/q)^{\times}$ 中一个剩余类，用作 $E$ 的一个嵌入的指标（§6） |
| $x,x_{1},b,a,m$ | 尺度、第二截断、权重、阶 $a=xb$、提升个数（§9） |
| $\Phi_{a},\Phi_{b},A_{0},B_{0},\kappa$ | 特殊剩余类、它们的个数、权重（§9） |
| $s_{\mathrm{fin}},s_{\mathrm{main}},\mathrm{rem},s_{\infty}$ | 被保证的整除性、其平均值、余项（§9）；计入一个导数的大小（§12） |
| $h=h_{\mathrm{main}},E$ | 主项（§12）与误差 $fa(\log b)^{4}$；$h$ 在 $p^{h}$ 中也是指数 |
| $r,k,t,M,N$ | 秩与水平（§11）；此处的 $N$ 是素数 |
| $X_{j},Y_{j},\Theta_{\xi},P,G$ | 两条空间链、提升链、庞加莱映射、有限群（§8） |
| $S,D,n,H,H_{\sigma}$ | 源空间、目标空间维数、向量个数、格拉姆行列式及其共轭版本（§8）；$H$ 也是方盒的高度（§3） |
| $\omega,\Omega$ | CM 格的复周期，与正实尺度 (7.11)（§7） |
| $\zeta$ | 黎曼 ζ 函数；$\zeta'$、$\zeta'/\zeta$ 为其导数与对数导数（§1） |

**背景与现状.** 2026 年 11 月 20 日，L. Alpöge 宣布了黎曼猜想以及 Dirichlet L 函数之广义黎曼猜想的证明，该证明由 Anthropic 的 Claude 生成，并在 Lean 证明助手中形式化 [1]。五天后，L. Sernau 及合作者发布了一个短得多的形式证明 [39]，本文即遵循后者：约 300,000 行 Lean 代码，紧凑版为 76,000 行（不计注释与空行），而原始版本总共约 1700 万行。两者都已被独立证明检查器反复核验 [41]。

缩短证明保留了 Alpöge 的核心思想：用 theta 函数的导数构造具有大的、指定素数幂整除性的代数量，然后把它们的整除性与大小相比较。若干论证被替换：局部参数中的显式公式提供整除性估计；Poisson 求和提供筛法估计；而格拉姆行列式的乘积公式取代了早先对格斜率的比较。最终的解析论证也更短：零点密度估计让我们为每个候选零点选取一个辅助二次特征，随后 Landau 的正性论证给出矛盾。早先 Vandiver 型的上同调界被避免，尽管 Galois 表示、$p$ 进 Hodge 理论与欧拉系统仍在分母的控制中出现。

我们证明或勾勒了：解析归约（第 1–4 步）、两尺度恒等式、由定理 A、B、C 导出主不等式 (M)、以及由 (M) 导出最终界。定理 A、B、C 我们精确陈述，并在第 11–14 节勾勒其证明——点名每一步及其输入，但不作证明；Lean 开发的长度正落在这些地方。

本纲要是借助 AI 模型 Claude Fable 5.2、Claude Opus 5.5、Codex Astra 6.2、Codex Sol 6.1 与 Gemini Carbon 从形式证明中提取的，其中大部分文字由它们完成，但我重塑了结构，并引导它们充实或简化某些部分，目标是做出一份尽量用经典解析数论语言、尽量具体的研读指南。这项工作仍在进行，本文档将继续演进。

## 1. 单侧界已经足够

令 $\Lambda$ 为 von Mangoldt 函数，$\psi(x)=\sum_{n\le x}\Lambda(n)$。Landau 观察到，若

$$
(1.1)\qquad \bigl|\psi(x)-x\bigr|\le C_{\varepsilon}x^{1/2+\varepsilon}\quad\text{对每个 }\varepsilon>0,
$$

则黎曼猜想成立；不需要下界。原因是正性。

**引理 1.1**（Landau [22]；[38, Lemma 15.1]）. 设 $g:[0,\infty)\to[0,\infty)$ 可测，且在任意有界集上有界，并设

$$
(1.2)\qquad F(s)=\int_{0}^{\infty}g(v)e^{-sv}\,dv
$$

对某个实数 $s$ 收敛。设 $\sigma_{c}$ 为其收敛的实数 $s$ 之下确界。则 $F$ 在 $\operatorname{Re}s>\sigma_{c}$ 内解析；且若 $\sigma_{c}>-\infty$，则 $F$ 不能解析延拓到实点 $s=\sigma_{c}$ 的邻域。

**如何由 (1.1) 得到黎曼猜想（RH）.** 固定 $\tfrac12<\theta<1$。则对大 $x$ 有 $Cx^{\theta}-\psi(x)+x\ge 0$，且由于

$$
(1.3)\qquad \int_{1}^{\infty}\psi(x)x^{-s-1}\,dx=-\frac{1}{s}\frac{\zeta'}{\zeta}(s)\qquad(\operatorname{Re}s>1),
$$

我们有

$$
(1.4)\qquad \int_{1}^{\infty}\bigl(Cx^{\theta}-\psi(x)+x\bigr)x^{-s-1}\,dx=\frac{C}{s-\theta}+\frac{1}{s}\frac{\zeta'}{\zeta}(s)+\frac{1}{s-1}\qquad(\operatorname{Re}s>1).
$$

取 $x=e^{v}$，这就是一个对大 $v$ 非负的函数的 Laplace 变换；来自小 $x$ 的部分是整函数。右端在实半直线 $(\theta,\infty)$ 上解析：$\zeta$ 在 $(0,1)$ 内无零点（因为 $(1-2^{1-s})\zeta(s)=\sum_{n\ge1}(-1)^{n-1}n^{-s}>0$），而在 $s=1$ 处极点相消，因为

$$
(1.5)\qquad \frac{1}{s}\frac{\zeta'}{\zeta}(s)+\frac{1}{s-1}=1+\gamma+O(|s-1|)\qquad(s\to 1).
$$

由引理 1.1，收敛横坐标至多为 $\theta$，故该变换在 $\operatorname{Re}s>\theta$ 内解析。$\zeta$ 的一个满足 $\operatorname{Re}\rho>\theta$ 的零点 $\rho$ 会在那里给出极点。由于 $\theta>\tfrac12$ 任意，$\zeta$ 没有实部大于 $\tfrac12$ 的零点；再由使零点关于直线 $\operatorname{Re}s=\tfrac12$ 对称的函数方程，即得 RH。$\square$

换个说法：一个 $\beta>\tfrac12$ 的零点 $\rho=\beta+i\gamma$ 使 $\psi(x)-x$ 以约 $x^{\beta}$ 的振幅正负振荡。排除大的正向偏移，就已排除该零点。证明并非对 $\psi$ 应用此法，而是对第 2 步的和式应用，形式为定理 3.2。

## 2. 惰性素数上的和式

固定

$$
(2.1)\qquad Q=18480=2^{4}\cdot 3\cdot 5\cdot 7\cdot 11,\qquad \varphi(Q)=3840,
$$

以及一个素数 $d\equiv 9239 \pmod Q$。于是 $d\equiv 7\pmod 8$ 且对 $p=3,5,7,11$ 有 $d\equiv -1\pmod p$。令 $\chi_{d}(n)=\left(\frac{n}{d}\right)$ 为 Legendre 符号。由于 $d\equiv 3\pmod 4$，二次互反律表明 $\chi_{d}$ 是虚二次域

$$
(2.2)\qquad K=\Q(\sqrt{-d})
$$

的特征，因此素数 $p\ne d$ 模 $d$ 非平方当且仅当它在 $K$ 中惰性，是平方当且仅当它分裂。等价地，由二次互反律，奇素数 $p\ne d$ 惰性当且仅当 $-d$ 模 $p$ 非平方；素数 $2$ 分裂，因为 $d\equiv 7\pmod 8$。对 $d$ 的同余使 $2,3,5,7,11$ 分裂。

第 6–14 步的构造在 $K$ 的分圆扩张 $E=K(e^{2\pi i/q})$ 中工作，其中模数 $q$ 由 $Q$ 构造。该域以及 $d$ 上同余条件的理由在第 6 节描述，那里首次用到它们；第 2–4 节的解析归约只需要 $Q,d,\chi_{d}$。

**定义 2.1.** 对 $y>0$ 置

$$
(2.3)\qquad S_{d}(y)=\sum_{\substack{n\le y\\ n\equiv 1\pmod Q}}\Lambda(n)\bigl(1-\chi_{d}(n)\bigr)\left(\frac{1}{n}-\frac{1}{y}\right),\qquad R(y)=S_{d}(y)-\frac{\log y}{\varphi(Q)}-c_{d},
$$

其中 $\gamma$ 是欧拉常数，$\psi_{0}$ 是模 $Q$ 的主特征，且

$$
(2.4)\qquad c_{d}=\frac{1}{\varphi(Q)}\Bigl[\frac{L'}{L}(1,\chi_{d})-\gamma-1+\sum_{\psi\ne\psi_{0}}\Bigl(\frac{L'}{L}(1,\psi\chi_{d})-\frac{L'}{L}(1,\psi)\Bigr)\Bigr].
$$

在素数幂 $n=p^{h}$ 处的权 $\Lambda(n)(1-\chi_{d}(n))$ 为

| 情形 | 权 |
|---|---|
| $p$ 分裂，任意 $h$ | $0$ |
| $p$ 惰性，$h$ 奇 | $2\log p$ |
| $p$ 惰性，$h$ 偶 | $0$ |
| $p=d$，任意 $h$ | $\log d$ |

于是 $S_{d}$ 以权 $\frac1n-\frac1y$（一条在 $n=y$ 处衰减到 $0$ 的斜坡）把惰性素数的奇次幂 $p^{h}\equiv 1\pmod Q$ 计数两次。同余条件加在素数幂上，而不是素数上：对 $d=9239$，素数 $p=21121$ 是惰性的且 $p\equiv 2641\pmod Q$，但 $p^{3}\equiv 1\pmod Q$。（$d$ 的满足 $d^{h}\equiv 1\pmod Q$ 的幂次也出现，但数量很少。）$S_{d}$ 的期望值由等差数列中的素数定理计算。

**命题 2.2**（期望值；[已证明]）. 当 $y\to\infty$ 时 $S_{d}(y)=\dfrac{\log y}{\varphi(Q)}+c_{d}+o(1)$；亦即 $R(y)\to 0$。

*证明.* 由模 $Q$ 特征的正交性，

$$
(2.5)\qquad S_{d}(y)=\frac{1}{\varphi(Q)}\sum_{\psi\bmod Q}\bigl(\Sigma_{\psi}(y)-\Sigma_{\psi\chi_{d}}(y)\bigr),\qquad \Sigma_{\xi}(y)=\sum_{n\le y}\xi(n)\Lambda(n)\left(\frac{1}{n}-\frac{1}{y}\right).
$$

对非主特征 $\xi$，$L(s,\xi)$ 在 $\operatorname{Re}s=1$ 上无零点，且关于 $\xi$ 的素数定理给出 $\sum_{n\le y}\xi(n)\Lambda(n)/n\to-\frac{L'}{L}(1,\xi)$ 与 $\frac1y\sum_{n\le y}\xi(n)\Lambda(n)\to 0$，故 $\Sigma_{\xi}(y)\to-\frac{L'}{L}(1,\xi)$。这适用于 $\xi=\psi\ne\psi_{0}$ 以及每个 $\xi=\psi\chi_{d}$。对 $\psi_{0}$，素数定理的形式 $\sum_{n\le y}\Lambda(n)/n=\log y-\gamma+o(1)$ 与 $\frac1y\sum_{n\le y}\Lambda(n)\to 1$，在去掉整除 $Q$ 之素数的幂次后给出

$$
(2.6)\qquad \Sigma_{\psi_{0}}(y)=\log y-\gamma-1-\sum_{p\mid Q}\frac{\log p}{p-1}+o(1).
$$

最后，$L(s,\psi_{0}\chi_{d})=L(s,\chi_{d})\prod_{p\mid Q}(1-\chi_{d}(p)p^{-s})$，且对 $p\mid Q$ 有 $\chi_{d}(p)=1$，故

$$
(2.7)\qquad -\frac{L'}{L}(1,\psi_{0}\chi_{d})=-\frac{L'}{L}(1,\chi_{d})-\sum_{p\mid Q}\frac{\log p}{p-1}.
$$

相减，关于 $p\mid Q$ 的和相消，结果即 (2.4)。常数 $c_{d}$ 是实的，因为 $\psi$ 与 $\bar\psi$ 的项互为复共轭。$\square$

**$R$ 度量什么.** 令 $\Psi_{d}(t)=\sum_{n\le t,\ n\equiv 1\,(Q)}\Lambda(n)(1-\chi_{d}(n))$ 为素数幂的加权计数。由于 $\frac1n-\frac1y=\int_{y}^{n}t^{-2}\,dt$，

$$
(2.8)\qquad S_{d}(y)=\int_{1}^{y}\frac{\Psi_{d}(t)}{t^{2}}\,dt,\qquad R(y)=-\int_{y}^{\infty}\frac{\Psi_{d}(t)-t/\varphi(Q)}{t^{2}}\,dt,
$$

第二式用了 $R(y)\to 0$。因此 $R$ 是计数 $\Psi_{d}$ 之误差的光滑化尾部。一个形如 $\Psi_{d}(t)-t/\varphi(Q)=O(t^{1/2+\varepsilon})$ 的界会给出 $R(y)=O(y^{-1/2+\varepsilon})$；而证明直接对光滑化误差取得了单侧界。

常数 $c_{d}$ 有两类项。主特征贡献 $\frac{L'}{L}(1,\chi_{d})-\gamma$（以及来自光滑化的 $-1$）；这正是第 7 节的周期所匹配的项。特征 $\psi\ne\psi_{0}$ 贡献其余的和。在 Lean 开发中，同一常数以一个由 $L(s,\psi)$ 与 $L(s,\psi\chi_{d})$ 的对数导数构造的函数的 $\operatorname{Re}G_{Q}(1)$ 出现。

**目标.** 对每个素数 $d\equiv 9239\pmod Q$ 与每个 $\varepsilon>0$，

$$
(2.9)\qquad R(y)\le y^{-1/2+\varepsilon}\quad\text{对所有充分大的 }y.
$$

只需要这个上界（第 1 步），阈值可以依赖于 $d$，而且该界对该类中的每个 $d$ 都会被证明（第 5–14 步）。

## 3. 为何不是循环论证

$S_{d}$ 中的第一个和式看到 $L(s,\psi)$（$\psi\bmod Q$）的零点，其中包括 $\zeta$ 的零点；第二个看到被 twist 的函数 $L(s,\psi\chi_{d})$ 的零点。一个 $d$，但有 $\varphi(Q)=3840$ 个 twist。针对 $\zeta$ 的一个给定零点，只选一个素数 $d$。但和式 $S_{d}$ 跑遍 $n\equiv 1\pmod Q$，而检出该同余要用到模 $Q$ 的所有特征：

$$
(3.1)\qquad \mathbf{1}_{n\equiv 1\,(Q)}=\frac{1}{\varphi(Q)}\sum_{\psi\bmod Q}\psi(n).
$$

所以 $S_{d}$ 中被 twist 的那一半对每个 $\psi\bmod Q$ 都涉及 $L(s,\psi\chi_{d})$，它们全都必须在方盒内无零点。（施加同余条件，是因为第 6–14 步的构造经由第 9 节剩余类 $\tau$ 的选取，产生惰性素数的奇次素数幂 $p^{h}\equiv 1\pmod Q$。）这就是我们说“那些 twist”的原因：一个二次特征 $\chi_{d}$，乘以全部 3840 个特征 $\psi$。于是人们或许担心，界定 $R$ 需要 twist 的黎曼猜想。并不需要，因为两类零点以相反符号进入。令

$$
(3.2)\qquad \Phi_{d}(s)=\int_{1}^{\infty}R(y)y^{-s}\,dy\qquad(\operatorname{Re}s>1).
$$

**命题 3.1**（[已证明]）. $\Phi_{d}$ 在 $\operatorname{Re}s>0$ 内亚纯，在 $s=1$ 处解析。其在 $\operatorname{Re}s>0$ 内可能的极点都是单极点，位于 $L(s,\psi)$ 与 $L(s,\psi\chi_{d})$ 的非 $1$ 零点 $z$ 处，留数为

$$
(3.3)\qquad \operatorname*{Res}_{s=z}\Phi_{d}(s)=\frac{N(z)-N_{d}(z)}{\varphi(Q)\,z(1-z)},
$$

其中 $N(z)$ 与 $N_{d}(z)$ 分别是 $L(s,\psi)$ 与 $L(s,\psi\chi_{d})$（$\psi\bmod Q$）在 $z$ 处的零点数（计重数）。（当 $N(z)=N_{d}(z)$ 时没有极点。）

*证明.* 令

$$
(3.4)\qquad A_{d}(s)=\frac{1}{\varphi(Q)}\sum_{\psi\bmod Q}\Bigl(\frac{L'}{L}(s,\psi\chi_{d})-\frac{L'}{L}(s,\psi)\Bigr)=\sum_{n\equiv 1\,(Q)}\frac{\Lambda(n)\bigl(1-\chi_{d}(n)\bigr)}{n^{s}}\qquad(\operatorname{Re}s>1),
$$

这里用了特征的正交性。由于 $\int_{n}^{\infty}\left(\frac1n-\frac1y\right)y^{-s}\,dy=n^{-s}/\bigl(s(s-1)\bigr)$，对 (2.3) 逐项积分得

$$
(3.5)\qquad \Phi_{d}(s)=\frac{A_{d}(s)}{s(s-1)}-\frac{1}{\varphi(Q)(s-1)^{2}}-\frac{c_{d}}{s-1}.
$$

右端在 $\operatorname{Re}s>0$ 内亚纯。由 (2.4) 中 $c_{d}$ 的定义，以及如命题 2.2 证明中那样在 $p\mid Q$ 处 Euler 因子的相消，有 $A_{d}(s)=\frac{1}{\varphi(Q)(s-1)}+c_{d}+\frac{1}{\varphi(Q)}+O(|s-1|)$，故 $s=1$ 处的奇点可去。在点 $z\ne 1$ 处，对数导数给 $A_{d}$ 一个留数为 $\bigl(N_{d}(z)-N(z)\bigr)/\varphi(Q)$ 的单极点（或没有极点），再除以 $z(z-1)$ 即得所述留数。$\square$

形式上，在逆变换中移动积分线就把 (3.5) 变成显式公式

$$
(3.6)\qquad R(y)=\frac{1}{\varphi(Q)}\sum_{z}\bigl(N(z)-N_{d}(z)\bigr)\frac{y^{z-1}}{z(1-z)}+(\text{来自 }\operatorname{Re}s\le 0\text{ 的项}),
$$

求和跑遍满足 $0<\operatorname{Re}z<1$ 的零点 $z$［启发式：不声称收敛，该公式也未被使用］。它一眼展示了机制：$L(s,\psi)$ 在 $z=\beta'+i\gamma'$ 处的零点贡献一个振幅约 $y^{\beta'-1}$ 的振荡，而 twist 的零点贡献相反符号的振荡；对实零点 $z\in(0,1)$，系数 $1/\bigl(z(1-z)\bigr)$ 为正。在实线段 $0<z<1$ 上有 $z(1-z)>0$。所以 $\zeta$ 的零点给出一种符号的留数，twist 的零点给出另一种符号的留数。

**一族之内无相消.** 由于

$$
(3.7)\qquad \mathbf{1}_{n\equiv a\,(Q)}=\frac{1}{\varphi(Q)}\sum_{\psi\bmod Q}\bar\psi(a)\psi(n),
$$

对与 $Q$ 互素的 $a$，$L(s,\psi)$ 的零点以权 $\bar\psi(a)$ 进入。对一般的类 $a$，这些是单位根，多个 $L(s,\psi)$ 共有的零点可能相消。对 $a=1$，每个权都是 $\bar\psi(1)=1$，故共有的零点相加：这就是为何 $N(z)$ 就是总重数，而 $\zeta$ 的零点给出 $N(\rho)\ge 1$。对 twist 亦然。相消只可能发生在两族之间，而 $d$ 的选取消除了它。

**定理 3.2**（单侧判别法；[已证明]）. 设 $\tfrac12<\beta<1$，$H\ge 0$。假设 (i) 对所有充分大的 $y$ 有 $R(y)\le y^{\beta-1}$；(ii) 没有 $L(s,\psi\chi_{d})$（$\psi\bmod Q$）在方盒 $\operatorname{Re}s\ge\beta,\ |\operatorname{Im}s|\le H$ 内取零。

则没有 $L(s,\psi)$（$\psi\bmod Q$）在满足 $\operatorname{Re}\rho>\beta$、$|\operatorname{Im}\rho|\le H$ 的点 $\rho\ne 1$ 处取零。

*证明.* 对大的 $Y$ 令

$$
(3.8)\qquad F(s)=\int_{Y}^{\infty}\bigl(y^{\beta-1}-R(y)\bigr)y^{-s}\,dy=\frac{1}{s-\beta}-\Phi_{d}(s)+(\text{整函数}),
$$

这是一个非负函数的变换。若收敛横坐标 $\sigma_{c}$ 超过 $\beta$，Landau 引理会强制在实点 $\sigma_{c}$ 处出现奇点，它必是 $\Phi_{d}$ 的一个留数为负的单极点：当 $s$ 沿实轴下降趋于 $\sigma_{c}$ 时 $F(s)\to+\infty$，因为被积函数非负，故 $F$ 的极点留数为正。但在实线段 $(\beta,1)$ 上，由 (ii) twist 不取零，故 $\Phi_{d}$ 在其中的每个留数都是 $N(u)/\bigl(\varphi(Q)u(1-u)\bigr)\ge 0$，且 $\Phi_{d}$ 在 $u\ge 1$ 处解析。因此 $\sigma_{c}\le\beta$，$\Phi_{d}$ 在 $\operatorname{Re}s>\beta$ 内解析。在方盒内的点 $\rho$ 处，由 (ii) 有 $N_{d}(\rho)=0$，故留数为 $N(\rho)/\bigl(\varphi(Q)\rho(1-\rho)\bigr)$，它必须为零；于是 $N(\rho)=0$。$\square$

某个 $L(s,\psi)$ 在 $(\beta,1)$ 内的实零点会给出符号有利的留数。因此关于 Siegel 零点不需要任何信息。唯一需要避开的零点是 twist 的零点，而且只在一个有界方盒内。方盒有两个职责：它包含实线段 $(\beta,1)$（Landau 引理在此应用），也包含点 $\rho$ 本身。非实 $\rho$ 的一个小邻域不够，因为它无法提供实轴上的论证。

**推论 3.3**（[已证明，给定 (2.9) 与定理 4.1]）. 黎曼猜想成立。

*证明.* 设 $\zeta(\rho)=0$，$\tfrac12<\operatorname{Re}\rho<1$。选取 $\tfrac12<\beta<\operatorname{Re}\rho$ 与 $H=|\operatorname{Im}\rho|$；这固定了方盒。取定理 4.1 给出的 $d$，使 (ii) 成立。由 (2.9)，(i) 成立。定理 3.2 表明 $\zeta(s)\prod_{p\mid Q}(1-p^{-s})$（主特征的 L 函数）在 $\rho$ 处不取零，矛盾。$\square$

选择的次序很重要。(2.9) 的界对该类中的每个 $d$ 由不使用任何零点信息的构造证明。之后，给定零点 $\rho$，才选取方盒、再选取 $d$，随后 $d$ 在 $y\to\infty$ 时固定。同一论证给出每个 $L(s,\psi)$（$\psi\bmod Q$）的广义黎曼猜想；对一般的模数，$Q$ 要放大（第 15 节）。

## 4. 用零点密度估计选取 $d$

**定理 4.1**（素数的选取；[来自 Lean；下面概述]）. 设 $\beta>\tfrac12$、$H$ 为实数。则存在素数 $d\equiv 9239\pmod Q$，使得对每个模 $Q$ 的特征 $\xi$，

$$
(4.1)\qquad L(s,\xi\chi_{d})\ne 0\quad\text{对 }\operatorname{Re}s\ge\beta,\ |\operatorname{Im}s|\le H.
$$

更精确地，取 $\beta=\tfrac12+9\delta$，则至多有 $KX^{1-\delta/2}$ 个不超过 $X$ 的素数 $d$ 不满足此性质，其中 $K$ 依赖于 $Q,\delta,H$。

**为何尽管零点变密仍然可信.** 对导子为 $q$ 的本原特征 $\chi$，$L(s,\chi)$ 在 $0<\operatorname{Im}s\le H$ 中的零点数为 [6, 第 16 章]

$$
(4.2)\qquad \frac{H}{2\pi}\log\frac{qH}{2\pi e}+O(\log qH).
$$

对固定高度这是 $O_{H}(\log q)$，而且预期就按这个尺度增长。因此 $d$ 增大时，twist $L(s,\xi\chi_{d})$ 在任何固定高度范围内都有越来越多的零点。但定理 4.1 的方盒不是临界线的邻域。它是 $\operatorname{Re}s\ge\beta$、$\beta>\tfrac12$ 固定的区域，即位于临界线右侧固定距离 $\beta-\tfrac12$ 处。相关的事实是另一类：对每个固定的 $\beta>\tfrac12$，零点密度估计把“在方盒内有零点的特征”的数目界定为小于族的大小。在 GRH 下盒内根本没有零点；定理只要求这对一个 $d$ 成立，并证明它对几乎所有 $d$ 成立。零点密度估计使之定量化。

令 $N(\sigma,T,\chi)$ 为 $L(s,\chi)$ 在矩形 $\sigma\le\operatorname{Re}s\le 1,\ |\operatorname{Im}s|\le T$ 内的零点数，$S(X)$ 为导子不超过 $X$ 的实本原特征之集。Heath-Brown 关于实特征的大筛给出 [11, Theorem 3]

$$
(4.3)\qquad \sum_{\chi\in S(X)}N(\sigma,T,\chi)\ll_{\varepsilon}(XT)^{\varepsilon}X^{3(1-\sigma)/(2-\sigma)}T^{(3-2\sigma)/(2-\sigma)},
$$

它在 $X$ 方面改进了 Jutila 早先的界 [12]

$$
(4.4)\qquad \sum_{\chi\in S(X)}N(\sigma,T,\chi)\ll_{\varepsilon}(XT)^{(7-6\sigma)/(6-4\sigma)+\varepsilon}.
$$

对固定的 $T=\max(1,H)$，$X$ 的指数小于 $1$ 当且仅当 $\sigma>\tfrac12$（对 Jutila 的指数亦然）。由于 $S(X)$ 约有 $\frac{6}{\pi^{2}}X$ 个元素，盒内每个特征的平均零点数趋于 $0$，尽管高度 $H$ 以下零点总数按 $\log X$ 增长。用固定特征 $\psi\bmod Q$ 作 twist 得到的 $\psi\chi_{d}$ 同法处理。证明使用一个弱得多的估计，仅由 Pólya–Vinogradov 不等式推出，而这已足够：坏 $d\le X$ 的个数为 $O(X^{1-\delta/2})$，而容许的素数 $d\le X$ 的个数约为 $X/\log X$。要点不在于 $L(s,\chi_{d})$ 的零点少，而在于 $\tfrac12+9\delta$ 右侧的零点少。

**证明概述.** 证明在 [39] 的 `Lib/Analytic/QuadraticTwist.lean` 中；我们描述它［来自 Lean］。对满足 $|c(n)|\le 1$ 的序列 $c$ 与奇偶性 $j\in\{0,1\}$，令

$$
(4.5)\qquad \theta_{c}(u)=u^{1/2}\sum_{n\ge1}c(n)(nu)^{j}e^{-\pi n^{2}u^{2}},\qquad J(c,T)=\int_{1/T}^{\infty}\bigl(|\theta_{c}(u)|+|\theta_{\mu c}(u)|\bigr)\frac{du}{u}.
$$

**(1) 零点被检出.** 设 $\chi\ne 1$ 是导子不超过 $T^{2}$ 的本原特征，$j$ 为其奇偶性（$\chi(-1)=(-1)^{j}$），$\mu$ 为 Möbius 函数。若 $L(s,\chi)$ 有零点满足 $\operatorname{Re}s\ge\tfrac12+9\delta$、$|\operatorname{Im}s|\le H$，则对大 $T$ 有

$$
(4.6)\qquad J(\chi,T)>T^{2\delta}.
$$

做法是在 $\tfrac12\le\operatorname{Re}z\le 2$ 上对

$$
(4.7)\qquad \Psi(z)=\Gamma_{j}(z)L(z,\chi)M(z)-\Gamma_{j}(z)^{2}
$$

应用三线定理，其中

$$
(4.8)\qquad \Gamma_{j}(z)=\tfrac12\pi^{-(z+j)/2}\Gamma\!\left(\frac{z+j}{2}\right),\qquad M(z)=\int_{1/T}^{\infty}\theta_{\mu\chi}(u)u^{z-1/2}\frac{du}{u}.
$$

$\theta_{\chi}$ 在 $z-\tfrac12$ 处的 Mellin 变换是 $\Gamma_{j}(z)L(z,\chi)$；$M$ 是 $\mu\chi$ 相应的变换在 $1/T$ 处截断：一个 mollifier，在 $\operatorname{Re}z=2$ 上逼近 $\Gamma_{j}(z)/L(z,\chi)$。故 $\Psi$ 在 $\operatorname{Re}z=2$ 上为 $O(1/T)$。在 $\operatorname{Re}z=\tfrac12$ 上它至多约为 $J^{2}$：$\theta_{\chi}$ 的函数方程把 $u<q^{-1/2}$ 的范围折到 $u>q^{-1/2}\ge 1/T$，这就是为何 $J$ 只在 $u\ge 1/T$ 上积分，以及为何导子必须不超过 $T^{2}$。在零点处 $\Psi$ 等于 $-\Gamma_{j}^{2}$，它与 $0$ 有正距离。

**(2) $J$ 平均而言很小.** 第 1 步需要本原特征，故固定一个模 $Q$ 的特征 $\xi$，令 $\xi^{*}$ 为诱导它的本原特征，导子 $q_{\xi}\mid Q$。则 $\xi^{*}\chi_{d}$ 是本原的，导子为 $q_{\xi}d$，而 $L(s,\xi\chi_{d})$ 与 $L(s,\xi^{*}\chi_{d})$ 只差整除 $Q$ 之素数处的 Euler 因子，这些因子的零点位于 $\operatorname{Re}s=0$。对整数 $v\ge1$ 令 $\alpha_{v}(n)=\xi^{*}(n)\left(\frac{-v}{n^{\circ}}\right)$，这是一个 Jacobi 符号，其中 $n^{\circ}$ 是 $n$ 的奇数部分。由于 $d\equiv 7\pmod 8$，二次互反律给出 $\left(\frac{n}{d}\right)=\left(\frac{-d}{n^{\circ}}\right)$，故 $\alpha_{d}=\xi^{*}\chi_{d}$：这些 twist 就在 $\alpha_{v}$ 之中。（本节对 $d\equiv 7\pmod 8$ 的用法正在于此。）把平方展开、平凡地界定 $(nn')^{\circ}$ 为平方的数对、其余用 Pólya–Vinogradov 不等式，可得 $\alpha_{v}$ 的 theta 级数的均方界：

$$
(4.9)\qquad \sum_{v\le T^{2}}J(\alpha_{v},T)\ll T^{2+\delta}.
$$

**(3) 计数.** 取 $T^{2}=QX$，则对 $d\le X$，$\xi^{*}\chi_{d}$ 的导子不超过 $T^{2}$。每个坏 $d$ 贡献超过 $T^{2\delta}$，故对有限多个 $\xi$ 中的每一个，满足 $d\le X$ 的坏 $d$ 有 $\ll X^{1-\delta/2}$ 个。由分部求和，坏 $d$ 满足 $\sum(\log d)/d<\infty$，而在全部素数 $d\equiv 9239\pmod Q$ 上该和发散（等差数列中的 Mertens 定理 [6]）。故并非所有素数都是坏的。

## 5. 切比雪夫原理

切比雪夫的论证（Erdős 的版本 [23]）基于对二项式系数 $\binom{2n}{n}$ 的一个简单观察：每个满足 $n<p\le 2n$ 的素数都整除它，而它不超过 $4^{n}$，故

$$
(5.1)\qquad \sum_{n<p\le 2n}\log p\le\log\binom{2n}{n}\le n\log 4.
$$

一个非零整数的整除性与其大小相比较，就从上方界定了一个素数上的加权和。这正是第 1 步所需的方向。同一推理适用于数域（次数 $n$）中的非零代数整数 $\Delta$，例如一个行列式。设对每个 $p$ 有 $p^{e_{p}}\mid\Delta$，且对每个到 $\mathbb{C}$ 的嵌入 $\sigma$ 有 $|\sigma(\Delta)|\le e^{U}$（“在每个共轭处”）。则：

- **范数.** $N(\Delta)=\prod_{\sigma}\sigma(\Delta)$ 是非零有理整数，故 $|N(\Delta)|\ge 1$。
- **整除性.** $p^{ne_{p}}\mid N(\Delta)$，因为 $p$ 的范数是 $p^{n}$。
- **合并.**

$$
(5.2)\qquad n\sum_{p}e_{p}\log p\le\log|N(\Delta)|=\sum_{\sigma}\log|\sigma(\Delta)|\le nU,
$$

故 $\sum_{p}e_{p}\log p\le U$。

只在单个嵌入处的界不够：$1-\sqrt2$ 是非零代数整数，其绝对值小于 $1$。证明用的正是这套方案，但有两处改动（第 8、9 节）。其行列式是正定埃尔米特型的格拉姆行列式 $H$；其余体积界 $c$ 在每个共轭处给出 $\log|\sigma(H)|\le c$（格拉姆行列式的共轭如何被界定见第 8 节）。又因 $H$ 可能有分母，范数被乘积公式取代（第 8 节），分母由一个指数控制。

切比雪夫方法因舍入而只给出量级。$p$ 在 $a!$ 中的指数是

$$
(5.3)\qquad v_{p}(a!)=\left\lfloor\frac{a}{p}\right\rfloor+\left\lfloor\frac{a}{p^{2}}\right\rfloor+\cdots,
$$

每个素数幂处的取整损失至多 $1$，与主项同阶。此处的构造先证明一个光滑的整除性界，即斜坡之和

$$
(5.4)\qquad \left(\frac{a}{p^{h}}-w\right)_{+}=a\left(\frac{1}{p^{h}}-\frac{1}{x}\right)_{+},\qquad x=\frac{a}{w},\qquad u_{+}=\max(u,0),
$$

然后才在把强制因子除尽时、每个素数舍入一次。由于阶 $a=xb$ 远大于截断 $x$（第 9 节），这个最终的舍入在除以 $a$ 之后可忽略：代价为 $O(b/a)=O(1/x)$［来自 Lean］。这里 $a$ 是求导阶数，$w$ 是花在配对剩余类 $-p^{h}\tau$ 上的权重（引理 6.1），$x=a/w$ 是素数和式的长度（第 6、9 节）。把 $\log p$ 乘以这些斜坡、对惰性素数的奇次幂 $n=p^{h}$ 求和，得

$$
(5.5)\qquad a\sum_{\substack{n=p^{h}\\ p\ \text{惰性},\ h\ \text{奇}}}\log p\left(\frac{1}{n}-\frac{1}{x}\right)_{+},
$$

它是形如 (2.3) 的 $S_{d}(x)$ 这类和式的 $a^{2}$ 倍：斜坡正是权 $\frac1n-\frac1x$。（同余 $n\equiv 1\pmod Q$ 由第 9 节对剩余类的选取提供。剩余类及其配对点在第 6 节定义：模 $q$ 的剩余类 $\tau$ 标出域 $E$ 的一个复嵌入，从而标出 theta 函数的一个变量。）据我们所知，没有单个整数能完成这件事（第 9 节），而证明的其余部分以更强的形式提供三个要素：惰性素数强制的整除性（斜坡给出，第 6 步）；与之匹配的大小（第 7 步）；以及一个行列式，其上界（Hadamard，定理 A 与 B）与下界（乘积公式，定理 C）相差一个小的误差（第 8、9 步）。
## 6. 复乘强制惰性素数的整除性

**域 $K$ 与 $E$，以及配对同余.** *为何需要这些背景.* 第 6–14 步的构造使用 $K$ 的分圆扩张 $E$ 来组织其坐标，产生代数数（所用到的具体元素落在 $\Q$ 的一个有限扩张 $F$ 中，乘积公式施加于 $F$），并逐个复嵌入读取它们被惰性素数 $p$ 的整除性。关于 $E$ 的、定义配对剩余类的局部事实，是一个模 $p$ 的同余，它把以剩余类 $\tau$ 为指标的嵌入与以 $-p^{h}\tau$ 为指标的嵌入联系起来（引理 6.1）。该同余是证明中三个特征的来源：第 5 节的斜坡 (5.4)；第 6 节中变量的耦合；以及第 2 节素数和式 $S_{d}$ 中 $n\equiv 1\pmod Q$ 的限制。它也解释了 $d$ 上的同余条件。我们具体描述 $E$。

**域.** 固定一个模数 $q$，它是 $Q$ 的倍数且与 $Q$ 有相同的素因子；在证明中 $q$ 是 $Q$ 乘以 $2$ 与 $3$ 的幂次。令 $\zeta=e^{2\pi i/q}$，

$$
(6.1)\qquad E=K(\zeta)=\Q(\sqrt{-d},\zeta),
$$

它是 $\Q$ 上次数为 $2\varphi(q)$ 的域（因 $d$ 不整除 $q$，而后者的素因子都是 $Q$ 的素因子，故 $\sqrt{-d}\notin\Q(\zeta)$）。$E$ 的每个元素可写成

$$
(6.2)\qquad \alpha=\sum_{k\bmod q}c_{k}\zeta^{k},\qquad c_{k}=u_{k}+v_{k}\sqrt{-d}\in K,\quad u_{k},v_{k}\in\Q.
$$

**以剩余类为指标的嵌入.** 把 $\sqrt{-d}$ 送到 $i\sqrt{d}$ 的 $E\to\mathbb{C}$ 的嵌入，以剩余类 $\tau\in(\Z/q)^{\times}$ 为指标：嵌入 $\tau$ 把 $\zeta$ 送到 $e^{2\pi i\tau/q}$。记 $\alpha(\tau)$ 为 $\alpha$ 的像，称之为 $\alpha$ 在 $\tau$ 处的坐标：

$$
(6.3)\qquad \alpha(\tau)=\sum_{k}c_{k}e^{2\pi ik\tau/q}\qquad(\sqrt{-d}\mapsto i\sqrt{d}).
$$

其余 $\varphi(q)$ 个嵌入是这些的复共轭。故 $\alpha$ 由它的 $f=\varphi(q)$ 个坐标决定。（在文献中，剩余类 $\tau$ 标出 $E$ 的一个无穷位。）证明中的 theta 函数对每个 $\tau$ 有一个复变量 $z_{\tau}$，而“在 $\tau$ 处求导”指对 $z_{\tau}$ 求导。

**引理 6.1**（配对剩余类；[已证明]）. 设 $p$ 为满足 $p\nmid q$ 的素数（因 $2\mid q$，故 $p$ 为奇素数），且 $-d$ 模 $p$ 非平方。令

$$
(6.4)\qquad R_{p}=\Z_{(p)}[\zeta,\sqrt{-d}]\subset E
$$

为 (6.2) 中 $u_{k},v_{k}$ 的分母都与 $p$ 互素者构成的环，并令 $F_{p}$ 为 $E$ 的自同构，满足

$$
(6.5)\qquad F_{p}(\zeta)=\zeta^{p},\qquad F_{p}(\sqrt{-d})=-\sqrt{-d}.
$$

则对每个 $\alpha\in R_{p}$ 与每个 $h\ge1$，

$$
(6.6)\qquad \alpha^{p^{h}}-F_{p}^{h}(\alpha)\in pR_{p}.
$$

在坐标下，对奇数 $h$：存在一个 $\beta\in R_{p}$，使得对每个剩余类 $\tau$ 有

$$
(6.7)\qquad \alpha(\tau)^{p^{h}}-\alpha(-p^{h}\tau)=p\,\beta(\tau).
$$

*证明.* 因 $p\nmid q$，$\zeta\mapsto\zeta^{p}$ 是 $\Q(\zeta)$ 的自同构；又因 $\sqrt{-d}\notin\Q(\zeta)$，$E$ 的自同构可以独立地作用在 $\zeta$ 与 $\sqrt{-d}$ 上。故 $F_{p}$ 存在，且把 $R_{p}$ 映到自身。在环 $R_{p}/pR_{p}$ 中，映射 $x\mapsto x^{p}$ 是环同态，因为 $(x+y)^{p}\equiv x^{p}+y^{p}\pmod p$。它在生成元上与 $F_{p}$ 一致：

- $u^{p}\equiv u$ 对 $u\in\Z_{(p)}$（Fermat）；
- $\zeta^{p}=F_{p}(\zeta)$；
- $(\sqrt{-d})^{p}=(-d)^{(p-1)/2}\sqrt{-d}\equiv-\sqrt{-d}=F_{p}(\sqrt{-d})$，由 Euler 判别法。

故对所有 $\alpha\in R_{p}$ 有 $\alpha^{p}\equiv F_{p}(\alpha)\pmod{pR_{p}}$。因 $F_{p}$ 把 $pR_{p}$ 映到自身，归纳给出 $\alpha^{p^{h}}=(\alpha^{p^{h-1}})^{p}\equiv F_{p}(\alpha^{p^{h-1}})\equiv F_{p}^{h}(\alpha)$，即 (6.6)。取 $\beta=\bigl(\alpha^{p^{h}}-F_{p}^{h}(\alpha)\bigr)/p\in R_{p}$。

至于坐标，如 (6.2) 写 $\alpha=\sum_{k}c_{k}\zeta^{k}$。对奇数 $h$，$F_{p}^{h}(\alpha)=\sum_{k}\bar c_{k}\zeta^{p^{h}k}$，其中 $\bar c_{k}=u_{k}-v_{k}\sqrt{-d}$。嵌入 $\tau$ 把它送到

$$
(6.8)\qquad \sum_{k}\bar c_{k}e^{2\pi ip^{h}k\tau/q}=\sum_{k}c_{k}e^{-2\pi ip^{h}k\tau/q}=\alpha(-p^{h}\tau),
$$

因为 $\tau$ 把 $\bar c_{k}$ 送到 $c_{k}$ 之像的复共轭。把嵌入 $\tau$ 施加于 $\alpha^{p^{h}}-F_{p}^{h}(\alpha)=p\beta$ 即得所证。$\square$

对奇数 $h$，我们称 $-p^{h}\tau$ 是 $\tau$ 在 $p^{h}$ 处的**配对点**。在文献中 $F_{p}$ 是 $p$ 处的 Frobenius 自同构，而 $\tau\mapsto-p\tau$ 是它在嵌入上的作用；符号的出现是因为 $p$ 惰性，故 $F_{p}$ 在 $K$ 上表现为复共轭。对偶数 $h$，$F_{p}^{h}$ 固定 $\sqrt{-d}$，同一论证给出 $\alpha(\tau)^{p^{h}}\equiv\alpha(p^{h}\tau)$，没有复共轭。构造使用的是奇 $h$ 处的配对点，这与权 $1-\chi_{d}(p^{h})$ 中的奇次幂相对应。引理不适用于分歧素数 $p=d$，它的幂次在 $S_{d}$ 中也带权；证明单独处理 $d$（第 12 节）。

**对 $q$ 与 $d$ 的要求.** 引理需要 $p\nmid q$：此时 $\tau\mapsto-p^{h}\tau$ 是 $(\Z/q)^{\times}$ 的置换，故每个坐标都有配对点，第 6 节的耦合得以定义。（若 $p\mid q$，乘以 $p$ 在 $(\Z/q)^{\times}$ 上甚至没有定义。）构造在每个惰性素数处使用该引理，故要求：

$$
(6.9)\qquad \text{整除 }q\text{ 的每个素数都在 }K\text{ 中分裂},
$$

于是每个惰性素数都与 $q$ 互素。这是对 $d$ 的条件，由同余 $d\equiv Q/2-1\pmod Q$ 安排：此时 $d\equiv 7\pmod 8$ 且对每个奇素数 $\ell\mid Q$ 有 $d\equiv -1\pmod\ell$，故 $-d$ 模 $8$ 与模每个这样的 $\ell$ 都是平方。模数受如下约束［来自 Lean］。在证明中 $q=Q\cdot 3^{c}\cdot 2^{s}$，其中 $c\ge5$、$s$ 很大；额外的 $2$ 与 $3$ 的幂次使特殊剩余类 $\tau\equiv 1\pmod Q$ 的个数（即 $q/Q=f/\varphi(Q)$）达到构造所需之大。故 $2$ 与 $3$ 总整除 $q$。

- $q$ 必须被 $5040=7!=2^{4}\cdot 3^{2}\cdot 5\cdot 7$ 整除，使 $E$ 包含 $5040$ 次单位根，构造的整体部分要用到它们。由于 $q/Q$ 是 $2$ 与 $3$ 的幂之积，因子 $5$ 与 $7$ 必须来自 $Q$。
- 由 (6.9)，整除 $q$ 的素数 $2$ 与 $3$ 必须在 $K$ 中分裂。在 $d\equiv Q/2-1\pmod Q$ 下，这要求 $16\mid Q$（以得 $d\equiv 7\pmod 8$）与 $3\mid Q$（以得 $d\equiv -1\pmod 3$）。
- 特殊剩余类是类 $\tau\equiv\pm1\pmod Q$（第 9 节），它们的分离在证明的若干处被用到。这也是素数和式被限制在 $n\equiv 1\pmod Q$ 的原因。因此 $1680=2^{4}\cdot 3\cdot 5\cdot 7$ 必须整除 $Q$。Lean 开发取 $Q=18480=1680\cdot 11$，但因子 $11$ 并不必要：我们用 $1680$ 替换 $18480$、把相应的小素数界从 $p\ge13$ 调为 $p\ge11$，重建了 Lean 证明的可读版与紧凑版，两者都无错编译，且仍只用三条标准公理［已核验］。取 $Q=18480$ 时素数 $2,3,5,7,11$ 分裂，故每个惰性素数至少为 $13$；这是 (6.9) 的推论，不是额外要求。

**双纽线模型.** 现在转向函数本身。本小节仅为示例。域 $\Q(i)$ 不是证明所用的域之一。双纽线正弦是证明所用机制的最简单模型：具有复乘的函数的导数——从而第 8 节中由这类导数构造的行列式——被惰性素数整除，这里指在 $\Q(i)$ 中惰性的素数。证明所用的域 $\Q(\sqrt{-d})$ 在模型之后、下文“在证明中”一段讨论。

双纽线正弦 $\mathrm{sl}$，即 $t\mapsto\int_{0}^{t}du/\sqrt{1-u^{4}}$ 的逆函数，是方格上的椭圆函数。它具有复乘：$\mathrm{sl}(iz)=i\,\mathrm{sl}(z)$，更一般地，对所有整数 $m,n$，$\mathrm{sl}\bigl((m+ni)z\bigr)$ 都可通过 $\mathrm{sl}(z)$ 表出。这由 Euler 加法定理得出：

$$
(6.10)\qquad \mathrm{sl}(u+v)=\frac{\mathrm{sl}\,u\,\mathrm{sl}'v+\mathrm{sl}\,v\,\mathrm{sl}'u}{1+\mathrm{sl}^{2}u\,\mathrm{sl}^{2}v},\qquad \mathrm{sl}'(u)^{2}=1-\mathrm{sl}(u)^{4}.
$$

公式中出现 $\mathrm{sl}'$，故一般地 $\mathrm{sl}\bigl((m+ni)z\bigr)$ 是 $\mathrm{sl}(z)$ 与 $\mathrm{sl}'(z)$ 的有理函数；例如 $\mathrm{sl}(2z)=2\,\mathrm{sl}\,z\,\mathrm{sl}'z/(1+\mathrm{sl}^{4}z)$。当 $m+n$ 为奇数时，平方根 $\mathrm{sl}'=\pm\sqrt{1-\mathrm{sl}^{4}}$ 相消，$\mathrm{sl}\bigl((m+ni)z\bigr)$ 只是 $\mathrm{sl}(z)$ 的有理函数（Abel）。例如

$$
(6.11)\qquad \mathrm{sl}(3z)=\mathrm{sl}\,z\cdot\frac{3-6\,\mathrm{sl}^{4}z-\mathrm{sl}^{8}z}{1+6\,\mathrm{sl}^{4}z-3\,\mathrm{sl}^{8}z}.
$$

双纽线正弦在 $0$ 处的导数 $A_{a}=\mathrm{sl}^{(a)}(0)$ 是整数：对 $a=1,5,9,13,\dots$ 依次为 $1,-12,3024,-4390848,\dots$，且当 $a\not\equiv 1\pmod 4$ 时 $A_{a}=0$。（这由 $\mathrm{sl}''=-2\,\mathrm{sl}^{3}$ 与 $\mathrm{sl}'^{2}=1-\mathrm{sl}^{4}$ 得出；参见 Hurwitz [13]。）

**定理 6.2**（[7]）. 对每个素数 $p\equiv 3\pmod 4$ 与每个 $a$，

$$
(6.12)\qquad p^{\lfloor ap/(p^{2}-1)\rfloor}\mid A_{a}.
$$

满足 $p\equiv 3\pmod 4$ 的素数恰是使 $-1$ 模 $p$ 非平方者，即 $\Q(i)$ 的惰性素数；第 2 节的特征 $\chi_{d}$ 在此由模 $4$ 的特征 $\chi_{4}$ 取代。指数是每个素数舍入一次，而不是像 Legendre 公式那样每个素数幂舍入一次，而

$$
(6.13)\qquad \frac{ap}{p^{2}-1}=a\left(\frac{1}{p}+\frac{1}{p^{3}}+\frac{1}{p^{5}}+\cdots\right)
$$

恰好只含 $p$ 的奇次幂，与权 $1-\chi_{d}(p^{h})$（它对偶数 $h$ 为零）相匹配。指数是一个下界；它在多数情形下被取到（在 $p\le a\le 6001$ 的情形中占 $99.6\%$［已计算］）。

**例 6.3**（[已计算]）. $A_{2001}$ 有 $5203$ 位数字。该界在 $2001$ 以下全部 $155$ 个满足 $p\equiv 3\pmod 4$ 的素数处恰好取到（如 $3^{750},7^{291},11^{183}$），而 $6000$ 以下没有满足 $p\equiv 1\pmod 4$ 的素数整除它。

**命题 6.4**（每个奇素数处的同余；[已证明]）. 对每个奇素数 $p$ 与每个 $a\ge1$，

$$
(6.14)\qquad A_{a+p-1}\equiv A_{p}A_{a}\pmod p,\qquad A_{p}\equiv
\begin{cases}
(-1)^{(p-1)/4}\dbinom{(p-1)/2}{(p-1)/4}, & p\equiv 1\pmod 4,\\[4pt]
0, & p\equiv 3\pmod 4.
\end{cases}
$$

对 $p\equiv 1\pmod 4$，该二项式系数不被 $p$ 整除，故 $p\mid A_{a}$ 与否只取决于 $a\bmod (p-1)$。

*证明.* 令 $x=\mathrm{sl}(z)$，$y=\mathrm{sl}'(z)$，则 $x'=y$，$y'=-2x^{3}$，$y^{2}=1-x^{4}$。故 $A_{n}$ 是 $D^{n}x$ 在 $(x,y)=(0,1)$ 处的值，其中 $D$ 是满足 $Dx=y$、$Dy=-2x^{3}$ 的导子；特别地 $A_{n}$ 是整数。现在模 $p$ 工作。令 $Y=(1-x^{4})^{1/2}\in\mathbb{F}_{p}[[x]]$（常数项为 $1$），$D=Y\,d/dx$，于是 $Dx=Y$、$DY=-2x^{3}$。由 Leibniz 法则，$D^{p}$ 仍是导子，因为中间的二项式系数模 $p$ 为零。由

$$
(6.15)\qquad D^{2}(Yx^{k})=Y\Bigl(k(k-1)x^{k-2}-(k+2)(k+3)x^{k+2}\Bigr)
$$

归纳可知 $D^{2r+1}x=YP_{r}(x)$，其中 $P_{r}$ 是次数至多 $2r$ 的多项式。故 $D^{p}x=YP(x)$，$\deg P\le p-1$。把 $D^{p}$ 作用于 $Y^{2}=1-x^{4}$ 得 $D^{p}Y=-2x^{3}P$。因 $D$ 与 $D^{p}$ 交换，$D(YP)=D^{p}Y$，即 $-2x^{3}P+(1-x^{4})P'=-2x^{3}P$。于是 $P'=0$，结合 $\deg P\le p-1$ 知 $P$ 为常数 $c$。故在 $x$ 与 $Y$ 的多项式上 $D^{p}=cD$；在 $x=0$ 处取 $D^{p}x$ 得 $c\equiv A_{p}$，而 $D^{a+p-1}x=D^{a-1}(cDx)=cD^{a}x$ 给出该同余。

为算 $c$，写 $Y^{-1}=\sum_{j\ge0}b_{j}x^{j}$，$F(x)=\sum_{j=0}^{p-2}b_{j}x^{j+1}/(j+1)$。则 $DF=1-b_{p-1}x^{p-1}+O(x^{p})$，故 $(D^{p}F)(0)=-b_{p-1}(p-1)!=b_{p-1}$（Wilson 定理），而 $D^{p}F=cDF$ 给出 $(D^{p}F)(0)=c$。最后，$b_{p-1}$ 是 $(1-x^{4})^{-1/2}$ 中 $x^{p-1}$ 的系数：当 $p\equiv 3\pmod 4$ 时为 $0$；当 $p=4r+1$ 时为 $(-1)^{r}\binom{-1/2}{r}\equiv(-1)^{r}\binom{(p-1)/2}{r}\pmod p$，它不被 $p$ 整除。$\square$

**注 6.5**（分裂素数；[已计算]）. 本注中 $a\equiv 1\pmod 4$，即非零 $A_{a}$ 的指标。$A_{2001}$ 在 $6000$ 以下没有分裂素因子并非定理，也不会一直成立：分裂素数 $8101$ 整除 $A_{2001}$。由命题 6.4，分裂素数 $p$ 整除某个 $A_{a}$ 当且仅当它整除有限多个满足 $1<r<p$、$r\equiv 1\pmod 4$ 的 $A_{r}$ 之一。（该二项式系数是 Hasse 不变量。）对 $2000$ 以下的 $147$ 个分裂素数，这样的数对 $(p,r)$ 共 $35$ 个，而若每个 $A_{r}$ 以概率 $1/p$ 被 $p$ 整除则期望为 $35.8$ 个。但它们集中在少数素数上：$157$ 以下没有分裂素数整除任何 $A_{a}$，而 $157\mid A_{a}$ 恰当 $a\equiv 101\pmod{156}$。分裂素数零散地整除 $A_{a}$，像 Bernoulli 数的非正规素数那样，而不像惰性素数那样系统性地整除。

**为何惰性素数会整除.** 把一个函数写成 $f(z)=g(z/\varpi)$，其中 $g$ 的 Taylor 系数 $g_{j}$ 是 $p$ 进整数，$\varpi$ 满足 $v_{p}(\varpi)=\lambda$。则

$$
(6.16)\qquad f^{(j)}(0)=j!\,g_{j}\varpi^{-j},\qquad v_{p}\bigl(f^{(j)}(0)\bigr)\ge v_{p}(j!)-j\lambda.
$$

所以导数被 $p$ 整除的速率是 $v_{p}(j!)\approx j/(p-1)$，减去重标度的代价 $j\lambda$。一切都取决于重标度能使函数 $p$ 进整到何种程度，而这由乘法定理决定。对奇素数 $p$，乘法定理（如 (6.11)）给出 $\mathrm{sl}(pz)=T\,P(T^{4})/R(T^{4})$，其中 $T=\mathrm{sl}(z)$，$P,R$ 是整系数多项式且 $R(0)=1$。故 $\mathrm{sl}(pz)$ 是 $T$ 的整系数幂级数，$\mathrm{sl}(pz)=pT+\cdots$。

- **$p\equiv 3\pmod 4$.** 模 $p$，$T^{k}$（$k<p^{2}$）的每个系数都消失，而 $T^{p^{2}}$ 的系数是单位 [40]。当 $v_{p}(T)=1/(p^{2}-1)$ 时项 $pT$ 与 $T^{p^{2}}$ 平衡，这就是重标度：$\lambda=1/(p^{2}-1)$。净速率为

$$
(6.17)\qquad \frac{1}{p-1}-\frac{1}{p^{2}-1}=\frac{p}{p^{2}-1}.
$$

- **$p\equiv 1\pmod 4$.** 此时 $p=\pi\bar\pi$，$\pi=m+ni$，且对适当归一化的 $\pi$ 有 $\mathrm{sl}(\pi z)\equiv\mathrm{sl}(z)^{p}\pmod\pi$（Eisenstein 同余）。项 $\pi T$ 与 $T^{p}$ 在 $v_{p}(T)=1/(p-1)$ 处平衡，故 $\lambda=1/(p-1)$，增益与损失相消：没有强制整除性。这就是为何 CM 导数只“看见”惰性素数，而且只看见它们。（用椭圆曲线的话说：惰性素数处的约化是超奇异的，其形式群高度为二 [40]。）

高度解释了首项速率。上面的简单估计在 $v_{p}(j!)=(j-s_{p}(j))/(p-1)$ 中丢掉了数字和 $s_{p}(j)/(p-1)$；定理中精确的指数 $\lfloor jp/(p^{2}-1)\rfloor$ 需要更精细的论证 [7]。

**两类 CM 函数.** 本文中出现两个附着于 CM 格 $\Lambda$ 的不同函数，不应混淆。

- **椭圆函数**，例如 $\mathrm{sl}$，或对一般格而言的 $t=-2\wp/\wp'$。它亚纯、双周期，极点在距 $0$ 有限距离 $\rho$ 处。由 Cauchy 不等式，其对 $0$ 的第 $j$ 阶导数对每个 $r<\rho$ 不超过 $j!\,r^{-j}\max_{|z|=r}|f|$；对 $\mathrm{sl}$ 与 $t$（极点是单极点），在最近极点处的展开表明，在不取零的那些指标上其大小约为 $j!\,\rho^{-j}$。它以速率 $jp/(p^{2}-1)$ 被惰性素数整除。本节与附录 A 的例子属此类。
- **theta 函数**。证明所微分的函数 $\theta$ 是整函数：它是格之 sigma 函数 $\sigma_{\Lambda}$ 经半周期 $t_{0}$ 平移、乘以指数因子并归一化至 $\theta(0)=1$ 的结果，

$$
(6.18)\qquad \theta(z)=\exp\left(-\frac{\pi z\bar t_{0}}{A_{\Lambda}}\right)\frac{\sigma_{\Lambda}(z+t_{0})}{\sigma_{\Lambda}(t_{0})},
$$

其中 $A_{\Lambda}$ 是 $\Lambda$ 的周期平行四边形面积。这里 $\Lambda$ 具有 $K=\Q(\sqrt{-d})$（$d\equiv 7\pmod 8$）之整数环的复乘，$\sigma_{\Lambda}$ 是 Weierstrass sigma 函数乘以因子 $e^{cz^{2}}$，使得

$$
\sigma_{\Lambda}(z+l)=\varepsilon(l)\exp\left(\frac{\pi\bar l}{A_{\Lambda}}\left(z+\frac{l}{2}\right)\right)\sigma_{\Lambda}(z)\qquad(l\in\Lambda),
$$

其中对 $l\in 2\Lambda$ 有 $\varepsilon(l)=1$，否则 $\varepsilon(l)=-1$。点 $t_{0}$ 是半周期（模 $\Lambda$ 唯一），使得 $\omega_{0}t_{0}$ 与 $\bar\omega_{0}t_{0}$ 都不在 $\Lambda$ 中，其中 $\omega_{0}=(1+\sqrt{-d})/2$；而 $\Lambda$ 与 $t_{0}$ 同时缩放使得 $\wp''_{\Lambda}(t_{0})=2$。在此归一化下，$\theta$ 在 $0$ 处的导数是代数数［来自 Lean］。奇数阶导数为零，且对偶数 $n$，$(\sqrt{-d})^{n/2}\theta^{(n)}(0)$ 是代数整数：函数 $u(z)=\wp_{\Lambda}(z+t_{0})-\wp_{\Lambda}(t_{0})$ 满足 $u''=6u^{2}+a_{1}^{2}u+2$、$u(0)=u'(0)=0$，其中 $a_{1}^{2}=12\wp_{\Lambda}(t_{0})$ 是代数整数，且 $(\log\theta)''=\theta''(0)-u$，其中 $\sqrt{-d}\,\theta''(0)$ 是代数整数［这两个整性陈述来自 Lean］；对 $u$ 的方程求导表明 $u$ 在 $0$ 处的导数是代数整数，指数函数的导数是其指数之导数的整系数多项式，而 $\theta^{(n)}(0)$ 中每一项至多含 $n/2$ 个因子 $\theta''(0)$。

证明对由扭点造成的 $\theta$ 之平移的乘积（带有属于该平移的指数因子）、并复合以多变量线性形式求导。与椭圆函数不同，它没有极点，故其导数的界来自高斯增长而非最近极点：在半径约 $\sqrt{j}$ 的圆上用 Cauchy 估计，给出形如 $C_{1}C_{2}^{j}\sqrt{j!}$ 的上界（是上界，不是渐近）。证明中使用的精确界是定理 A 的大小估计。它在 $0$ 处的导数也比 $t$ 的导数更不易被整除：对双纽线格之 sigma 函数，第 $401$ 阶导数被 $3^{48}$ 整除，而按上述速率应为 $3^{150}$［已计算］。两者之间的联系是每个惰性素数 $p$ 处的正规形式

$$
(6.19)\qquad \theta(\varpi z)=W(z)\exp\left(\frac{\varpi^{p+1}}{p}\Xi(z)\right),
$$

其中 $W,\Xi$ 是 $p$ 进整系数的幂级数，$\varpi$ 是上一小节那样的重标度数［来自 Lean］。故 $\theta$ 是整级数乘以指数因子。在多变量情形，正是这个因子把变量 $z_{\tau}$ 与配对剩余类的变量耦合起来，而证明以可核算的代价处理它（第 12 节）。所以证明中使用的陈述不是“$\theta$ 的导数以速率 $jp/(p^{2}-1)$ 被整除”，而是下面关于导数之适当组合的斜坡估计。

**在证明中.** 同一机制对 $K=\Q(\sqrt{-d})$ 成立。对格 $\omega\mathcal{O}_{K}$（其中 $\omega$ 是第 7 节适当归一化的周期），$t=-2\wp/\wp'$ 在 $0$ 处的导数以速率 $np/(p^{2}-1)$ 被惰性素数整除。对 $d=9239$（类数 $139$），界 $\lfloor np/(p^{2}-1)\rfloor$ 在全部十个 $p\le71$ 的惰性素数处、对奇 $n\le241$ 成立，其中 $96.6\%$ 的情形取等号［已计算］；附录 A 的 A.3 节详细处理 $d=23$。当类数大于一时，第 8 节的类和涉及 $K$ 的全部理想类的格，如该例所示。在证明中，基本函数是格 $\omega\mathcal{O}_{K}\subset\mathbb{C}$ 的 theta 函数 (6.18)，其中 $\mathcal{O}_{K}=\Z+\Z\frac{1+\sqrt{-d}}{2}$；第 8 节的多变量 theta 函数是 $\theta$ 在变量 $z_{\tau}$ 的线性形式处取值后的乘积。变量 $z_{\tau}$ 上阶为 $a$ 的导数，由引理 6.1 的同余与配对剩余类的变量 $z_{-p^{h}\tau}$ 相联系：证明把它们配成单项式 $z_{\tau}^{p^{h}}z_{-p^{h}\tau}$（见 (12.13)）。整除性 $a/p^{h}$ 只有在花掉配给对方、阶为 $\kappa(-p^{h}\tau)$ 的额度之后才能在 $\tau$ 处获得，故 $p^{h}$ 贡献的被保证整除性是 (5.4) 中的斜坡 $\bigl(a/p^{h}-\kappa(-p^{h}\tau)\bigr)_{+}$［来自 Lean］；第 12 节在 (12.14) 中导出它。

## 7. 高斯范数与周期

仅有整除性界定不了任何东西；它必须与大小相比较，而要使比较给出 $x^{-1/2}$ 量级的误差，两者必须在主项上一致。单个导数做不到这一点。在双纽线例子中 $\log|A_{2001}|\approx 11980$，而惰性素数只解释约 $6188$：仅一半（§9）。证明作两处调整。

- **向量与高斯范数.** 它处理导数向量，用高斯（Bargmann–Fock）范数度量

$$
(7.1)\qquad \|g\|^{2}=\frac{1}{\pi}\int_{\mathbb{C}}|g(z)|^{2}e^{-|z|^{2}}\,dA(z)
$$

（$g$ 是 theta 函数之变量 $z$ 的多项式；多变量时每个变量一个这样的因子）。单项式彼此正交，且 $\|z^{j}\|^{2}=j!$：在极坐标下

$$
(7.2)\qquad \frac{1}{\pi}\int_{\mathbb{C}}z^{j}\bar z^{k}e^{-|z|^{2}}\,dA=\frac{1}{\pi}\int_{0}^{2\pi}e^{i(j-k)\phi}\,d\phi\int_{0}^{\infty}r^{j+k+1}e^{-r^{2}}\,dr=\delta_{jk}\,j!.
$$

故

$$
(7.3)\qquad \Bigl\|\sum_{j}c_{j}z^{j}\Bigr\|^{2}=\sum_{j}|c_{j}|^{2}j!.
$$

在这个范数下，Taylor 级数的项 $c_{j}z^{j}$（$c_{j}=f^{(j)}(0)/j!$）的平方长度是 $|f^{(j)}(0)|^{2}/j!$ [24]。对具有复乘的椭圆函数（如第 6 节的 $\mathrm{sl}$），比较的两侧于是为：

  - **大小**：$|f^{(j)}(0)|$ 约为 $j!$ 乘一个几何因子，故平方长度的对数为 $\log j!+O(j)=j\log j+O(j)$；
  - **整除性（计两次）**：$f^{(j)}(0)$ 在每个惰性素数处被 $p^{\lfloor jp/(p^{2}-1)\rfloor}$ 整除，而对惰性素数用 Mertens 定理 $\sum_{p\le j,\ p\ \text{惰性}}(\log p)/p=\tfrac12\log j+O(1)$，故 $2\sum_{p}\frac{j}{p}\log p=j\log j+O(j)$。

于是在高斯范数下，大小与整除性在线性项 $j\log j$ 上一致。若用绝对值度量，单个导数只显示出一半（第 9 节）。对双纽线正弦，比较可一直做到关于 $j$ 的线性项，而且完全显式（附录 A 的 A.1 节）：令 $\mathrm{size}(n)=\log(A_{n}^{2}/n!)$，$\mathrm{ramp}(n)$ 为第 5 节的斜坡在惰性素数上的和，则

$$
(7.4)\qquad \mathrm{size}(n)-\mathrm{ramp}(n)=2n\log\frac{2}{\pi}+o(n),
$$

而对 $n=2001$，两侧（量级约 $10^{4}$）与此相差 $4.4$。

两点提醒。其一，这比较的是一个平方长度的大小与其分子的两倍整除性：$|f^{(j)}(0)|^{2}/j!$ 不是整数，除以 $j!$ 在有限素处并非免费，对单个导数得不到任何不等式。其二，证明中的函数是 theta 函数而非椭圆函数（第 6 节），它们的大小不是从最近极点读出的。对证明所用的向量，这一比较正是第 12 节各估计的内容：阶为 $j$ 的导数被计入大小 $s_{\infty}(j)=\log j!+j\log(M/\Omega)$，即 (12.1)［来自 Lean］。

- **周期.** 下一项关于阶 $j$ 是线性的，它由格的尺度支配。**CM 周期.** 设 $E_{0}$ 是椭圆曲线 $y^{2}=4x^{3}-g_{2}x-g_{3}$，$g_{2},g_{3}$ 为代数数，且具有 $\mathcal{O}_{K}$（$K=\Q(\sqrt{-d})$）的复乘。其周期格 $\{\int dx/y\}$ 是 $\omega\mathfrak{a}$，其中 $\mathfrak{a}$ 是 $K$ 的一个分式理想，$\omega\in\mathbb{C}^{\times}$；更换模型或理想把 $\omega$ 乘上一个代数量。这个 $\omega$ 是 $K$ 的 CM 周期，在代数因子的意义下良定义。对格 $\omega\mathcal{O}_{K}$，Weierstrass 函数满足 $\wp'^{2}=4\wp^{3}-g_{2}\wp-g_{3}$，其中 $g_{2},g_{3}$ 为代数数，故 $t=-2\wp/\wp'$ 之类函数的 Taylor 系数是代数数（适当归一化后是代数整数）。这就是为何证明中的函数附着于格 $\omega\mathcal{O}_{K}$ 而不是 $\mathcal{O}_{K}$。

  **为何大小含 $j\log(1/|\omega|)$.** 把格按 $\omega$ 缩放就缩放了变量。对 $t_{\Lambda}=-2\wp_{\Lambda}/\wp'_{\Lambda}$，精确规律是 $t_{\omega\Lambda}(z)=\omega\,t_{\Lambda}(z/\omega)$，故 $t_{\omega\Lambda}^{(j)}(0)=\omega^{1-j}t_{\Lambda}^{(j)}(0)$；归一化 theta 函数按 $F(z/\omega)$ 缩放，带 $\omega^{-j}$。两种情形下线性项都是 $j\log(1/|\omega|)$。等价地，$f$ 的最近奇点距离正比于 $|\omega|$，而具有单极点的椭圆函数（如 $t$）的第 $j$ 阶导数至多约 $j!(\rho|\omega|)^{-j}$，其中 $\rho$ 是对格 $\mathcal{O}_{K}$ 而言 $0$ 到最近极点的距离（$v$ 阶极点会多出一个 $j^{v-1}$ 量级的因子）。故

$$
(7.5)\qquad \log|f^{(j)}(0)|\le\log j!+j\log\frac{1}{\rho|\omega|}+O(1),
$$

而在平方长度中周期贡献 $-2j\log|\omega|$。

  **Chowla–Selberg 公式 [4].** 设 $d\equiv 3\pmod 4$ 为素数、$d>3$（如证明中）；令 $D=-d$，$e_{K}=|\mu_{K}|=2$ 为 $K$ 中单位根数，$h_{K}$ 为类数。则 $\omega$ 等于一个代数数乘以

$$
(7.6)\qquad \omega_{\mathrm{CS}}=\frac{\sqrt{\pi}}{d}\prod_{a=1}^{d-1}\Gamma\!\left(\frac{a}{d}\right)^{e_{K}\chi_{d}(a)/(4h_{K})}.
$$

这个古典公式解释了 $\frac{L'}{L}(1,\chi_{d})$ 为何出现。构造使用一个精确的归一化：每个共轭 CM 曲线的格面积被固定，只差一个在每个素数处都是单位的数；另有因子计入 $E$ 的判别式。该因子在不整除 $q$ 的素数处是单位，故不改变惰性素数处的赋值。合起来给出 (7.11) 中的精确尺度 $\Omega$［来自 Lean］。

  **例.** 该公式对每个虚二次域都成立，只需把 $\chi_{d}$ 换成该域的特征。对 $K=\Q(i)$（$D=-4$，$e_{K}=4$，$h_{K}=1$），曲线 $y^{2}=4x^{3}-4x$ 是双纽线曲线，其实周期是双纽线常数

$$
(7.7)\qquad \varpi=2\int_{0}^{1}\frac{dt}{\sqrt{1-t^{4}}}=\frac{\Gamma(1/4)^{2}}{2\sqrt{2\pi}}=2.62205\ldots,
$$

而 (7.6) 给出 $\omega_{\mathrm{CS}}=\sqrt{\pi}\,\Gamma(\tfrac14)/\Gamma(\tfrac34)=2\varpi$，这里用了 $\Gamma(\tfrac14)\Gamma(\tfrac34)=\pi\sqrt2$。

  **Lerch 公式 [5].** 对 Hurwitz zeta 函数 $\zeta(s,x)$，

$$
(7.8)\qquad \left.\frac{\partial}{\partial s}\zeta(s,x)\right|_{s=0}=\log\Gamma(x)-\frac12\log(2\pi).
$$

由于 $L(s,\chi_{d})=d^{-s}\sum_{a=1}^{d-1}\chi_{d}(a)\zeta(s,a/d)$ 且 $\sum_{a}\chi_{d}(a)=0$，这给出

$$
(7.9)\qquad \sum_{a=1}^{d-1}\chi_{d}(a)\log\Gamma\!\left(\frac{a}{d}\right)=L'(0,\chi_{d})+L(0,\chi_{d})\log d.
$$

  **周期与 $\frac{L'}{L}(1,\chi_{d})$**［已证明，由 (7.6) 与 (7.9)］. Dirichlet 类数公式 $h_{K}=e_{K}\sqrt{d}\,L(1,\chi_{d})/(2\pi)$ [6, 第 6 章, (15)] 与函数方程 $L(0,\chi_{d})=\sqrt{d}\,L(1,\chi_{d})/\pi$ [6, 第 9 章, (13)–(14)] 给出 $L(0,\chi_{d})=2h_{K}/e_{K}$。由此，(7.6) 与 (7.9) 给出 $\log\omega_{\mathrm{CS}}=\tfrac12\log\pi+\tfrac12\bigl(\frac{L'}{L}(0,\chi_{d})+\log d\bigr)$。而 $\Lambda(s)=(d/\pi)^{(s+1)/2}\Gamma(\tfrac{s+1}{2})L(s,\chi_{d})=\Lambda(1-s)$ 的函数方程给出 $\frac{L'}{L}(0,\chi_{d})+\frac{L'}{L}(1,\chi_{d})=-\log\frac{d}{\pi}+\gamma+\log2$。于是

$$
(7.10)\qquad |\omega_{\mathrm{CS}}|^{2}=2\pi^{2}\exp\left(\gamma-\frac{L'}{L}(1,\chi_{d})\right).
$$

对 $\Q(i)$，这读作 $\varpi^{2}=\frac{\pi^{2}}{2}\exp\bigl(\gamma-\frac{L'}{L}(1,\chi_{4})\bigr)$，其中 $\chi_{4}$ 是模 $4$ 的特征。故平方长度中的因子 $|\omega|^{-2j}$ 贡献 $j\bigl(\frac{L'}{L}(1,\chi_{d})-\gamma\bigr)$，再加上 $j$ 乘以一个由 $2,\pi$ 与代数数构成的常数之对数。第一部分正是命题 2.2 中 $\varphi(Q)c_{d}$ 的主特征部分。Lean 开发把周期连同这些常数、(7.6) 的代数因子以及域 $E$ 的归一化一起打包为

$$
(7.11)\qquad \Omega=\exp\left(\gamma-\operatorname{Re}\frac{L'}{L}(1,\chi_{d})\right)\cdot 2\pi\,\mathrm{rd}_{E},
$$

其中 $\mathrm{rd}_{E}=|\mathrm{disc}(E)|^{1/[E:\Q]}$ 是域 $E$ 的根判别式。（因 $\chi_{d}$ 为实特征，$\frac{L'}{L}(1,\chi_{d})$ 是实的；Lean 写其真实部。）$c_{d}$ 中来自 $\psi\ne\psi_{0}$ 的其余项从不需要匹配：它们在两尺度恒等式（命题 9.2）中相消。匹配本身在第 12 节完成。

于是周期解释了常数 $\frac{L'}{L}(1,\chi_{d})-\gamma$。此时还剩下其他线性项：以 $c_{1}=\frac{L'}{L}(1,\chi_{d})-\gamma-1$ 与 $G_{0}=\log(M\,\mathrm{rd}_{E}/2\pi)$，有 $\log(M/\Omega)=1+c_{1}+G_{0}$，而来自权重与水平 $M$ 的项由辅助素数 $N$ 的选取补偿（第 12 节）。此后剩下的就是余项 $R$［来自 Lean］。周期涉及 $\frac{L'}{L}(1,\chi_{d})$ 是很自然的：和式 $\sum\chi_{d}(n)\Lambda(n)/n$ 的值为 $-\frac{L'}{L}(1,\chi_{d})$（命题 2.2），而周期正是 $K$ 的算术进入 CM 导数之大小的方式。

## 8. 格拉姆行列式

对每个大的 $x$，我们将构造一个正代数数 $H$，它具有下列性质。这些性质用第 9 节的参数陈述：$m\approx\sqrt{x}$ 是提升个数，$E=fa(\log b)^{4}$ 是误差单位，$\mathrm{rem}$ 是余项 (9.3)——两尺度恒等式（命题 9.2）用它来度量 $R(x)$。

**(H1) 几乎 $D$ 个向量的格拉姆行列式.** $H=\det\bigl(\langle v_{i},v_{j}\rangle\bigr)_{1\le i,j\le n}$，其中 $v_{1},\dots,v_{n}$ 是带正定埃尔米特内积空间中的向量，$n$ 接近维数 $D$：

$$
(8.1)\qquad \left(1-\frac{4}{b^{2}}\right)D\le n\le D.
$$

**(H2) 在每个共轭处都小.** 对 $\mathbb{C}$ 的每个自同构 $\sigma$，令 $H_{\sigma}$ 为对每个元素作用 $\sigma$ 所得向量 $\sigma v_{i}$ 的格拉姆行列式。则对每个 $\sigma$

$$
(8.2)\qquad \log H_{\sigma}\le n\,h-m\cdot\mathrm{rem}+E.
$$

用第 9 节的语言，该族的余体积至多等于右端。于是 $\log|\sigma(H)|$ 对 $H$ 的每个共轭满足同一界（见 (8.25)）；反之不成立。这里 $h\ge0$ 是一个巨大、对每个向量都相同、且从不被计算的量。

**(H3) 作为分母很少的代数数，它很大.** 向量的分母由一个指数界定：$\delta\le 10D\log(1+2b^{2})\,fa(\log b)^{3}$；且只要该族余体积至多为 $c$（第 9 节；此时在每个共轭处 $\log|\sigma(H)|\le c$），就有

$$
(8.3)\qquad D(h-3E)\le c+2\delta.
$$

性质 (H2) 扮演切比雪夫上界 $\binom{2n}{n}\le4^{n}$ 在除去素数之后的角色，而 (H3) 扮演“非零整数至少为 $1$”的角色（第 5 节）。同一个 $h$ 出现在两处：它等于一个向量的大小减去它被保证的整除性。由于 $n\le D$，把 (H2) 与 (H3) 合并时它相消，第 9 节表明剩下的是主不等式 $m\cdot\mathrm{rem}\le fa(\log b)^{5}$。第 10 节把它转成 $R(x)$ 的界。性质 (H2) 与 (H3) 就是定理 (A)–(C)［来自 Lean］。本节从总体形状到具体元素描述该行列式与这些向量。附录 A 以真实数字算出三个小例子：单个向量、一个 $8\times8$ 格拉姆行列式，以及在三个格类上的一条提升链。它还展示未受控的余因子位于何处，并回顾证明如何处理它。

**为何用格拉姆行列式.** 对向量 $v_{1},\dots,v_{n}$，格拉姆行列式

$$
(8.4)\qquad H=\det\bigl(\langle v_{i},v_{j}\rangle\bigr)_{1\le i,j\le n}>0
$$

是它们张成的盒子的平方体积；它为正恰在 $v_{i}$ 线性无关时。在证明中 $v_{i}$ 是独立目标形式的提升，它们独立是因为提升链在目标形式上单射——对未 twist 的链与所用的每个 twist 都如此［来自 Lean］。这是一个算术非消去性命题，而非线性代数；它也使下面的行列式比值良定义。关于 $H$ 的三条事实扮演切比雪夫三条事实的角色：

**(1) 大小.** Hadamard 不等式

$$
(8.5)\qquad H\le\prod_{i=1}^{n}\|v_{i}\|^{2}
$$

用第 7 步的高斯范数从上方界定它。

**(2) 整除性.** 若向量的每个元素都被 $p$ 的某个幂整除，则它对 $H$ 的贡献亦然；第 6 步的惰性素数整除性传给 $H$。

**(3) 下界.** 对非零整数是“$\ge1$”。对代数数，乘积公式扮演这个角色：对 $(0\ne\alpha)$ 在数域中，

$$
(8.6)\qquad \prod_{\sigma}|\sigma(\alpha)|\cdot\prod_{\mathfrak{p}}\prod_{\mathfrak{p}\mid p}|\alpha|_{\mathfrak{p}}=1,
$$

第一个乘积跑遍域到 $\mathbb{C}$ 的嵌入 $\sigma$，第二个跑遍其素理想，$|\alpha|_{\mathfrak{p}}=(N\mathfrak{p})^{-v_{\mathfrak{p}}(\alpha)}$（对代数整数这就是第 5 节的范数论证）。故一个被素数高度整除的非零代数数，只要分母受控，就必须在无穷位处很大。

在证明中乘积公式施加于一个固定数：目标空间一组基之提升的未 twist 格拉姆行列式 $H_{e}$，它是把 $y_{1},\dots,y_{n}$ 用 $n'=D-n$ 个辅助形式补全得到的。于是第一个乘积就是 $H_{e}$ 之范数的绝对值，即其全部共轭之积；这就是为何需要在每个共轭处都有界——单个嵌入处的界对范数毫无信息。原族通过其余体积界进入：若辅助提升在每个共轭处的对数平方长度至多 $B_{\mathrm{aux}}$，则 Fischer 不等式与 (8.25) 给出

$$
(8.7)\qquad |\sigma(H_{e})|^{2}\le H_{\sigma^{c}}H_{\sigma}\le H_{\sigma^{c}}H_{\sigma}\,e^{2n'B_{\mathrm{aux}}}\le e^{2(c+n'B_{\mathrm{aux}})}.
$$

所以补全行列式的每个共轭都以 $c$ 为上界，配合局部比较就给出定理 C 对余体积参数 $c$ 的下界。它并不是 $n\times n$ 行列式 $H$ 本身的范数下界。（两者不同：取 $\beta=q\sqrt2-1$，$y=(\sqrt2,\beta)$，$z=(0,1)$，则 $H=\langle y,y\rangle=1+\sqrt2$ 的范数为 $1$，而 $y,z$ 的行列式为 $2$。）下面的 twist 行列式 $Z(\xi)$ 只作为这一个 $H_{e}$ 的局部比较之用；不需要任何单个 twist 在每个素数处都管用。

这些事实决定了向量必须是什么。

- **以正确的速率被整除.** 其元素必须被每个惰性素数 $p$ 按第 5 节斜坡的速率整除，使被保证的整除性等于 (9.1) 中的素数和式 $s_{\mathrm{fin}}$，它超出其平均值的部分就是 $\mathrm{rem}$。CM theta 函数的导数恰有此整除性（第 6 节）。
- **长度可计算.** 其长度必须在每个共轭处有界，且与整除性有相同的主项。这是高斯范数与周期的作用（第 7 节）。
- **是代数的、分母受控**，以便乘积公式适用。
- **数量多.** 只有几乎填满 $D$ 维空间的族才能得到 $Dh$ 量级的下界；故有 (8.1)。一个或少数几个向量承载不了它：单个 CM 导数的乘积、比值或小行列式都不够（第 9 节），正是高维数 $n$ 与众多变量使大小与整除性在所需误差内一致。
- **被放大.** 余项必须在 (8.2) 中以因子 $m\approx\sqrt{x}$ 出现：把主不等式除以 $m$ 正是产生指数 $\tfrac12$ 的地方（第 10 节）。

**向量如何构造.** 向量分三个阶段构造，

$$
(8.8)\qquad \varphi\ \xrightarrow{\ \ }\ y=gP\varphi\ \xrightarrow{\ \ }\ v=\Theta_{1}y,
$$

从源形式 $\varphi$ 经目标形式 $y$ 到它在 $m$ 个 theta 提升之链下的像 $v$。这里 $P$ 是庞加莱级数，$g$ 是有限群 $G$ 的元素；带归一化常数的精确映射是 (11.2)。每个阶段满足上面一项要求：

- 源形式是长度与整除性可计算之处，即 CM theta 导数的有限和，也是短整向量被找到之处（定理 A）；
- 目标形式是存在几乎填满已知维数 $D$ 之空间的族之处（定理 B），也是下界 (H3) 被证明之处（定理 C）；
- 提升链把余项乘以 $m$，其最后一个空间是正定的，故最终向量又是数的有限列表。

我们先描述共同的要素：域、格、形式与 theta 提升；然后描述三个阶段。要记住的类比是固定亏格（genus）中的二次型理论，其 theta 级数由正定形式构造。

**域 $E$ 与埃尔米特向量.** 惰性素数处的整除性每次在一个复嵌入处读取，而斜坡来自把嵌入 $\tau$ 与其配对点 $-p^{h}\tau$ 相联系的同余（第 6 节）。为了把不同的求导阶数放在不同的嵌入处、从而产生截断 $x$ 与 $x_{1}$，需要许多以剩余类为指标的嵌入。令 $E$ 为 (6.2) 中数构成的域，$q$ 等于 $Q$ 乘以 $2$ 与 $3$ 的幂，使每个数有 $f=\varphi(q)\ge3840$ 个坐标 $\alpha(\tau)$，$\tau\in(\Z/q)^{\times}$。其整数环 $\mathcal{O}_{E}$ 由代数整数 $\alpha$ 组成。记 $E^{l}$ 为 $E$ 中元素的 $l$ 元组，即秩 $l$ 的埃尔米特空间。向量 $u\in E^{l}$ 有坐标 $u(\tau)\in\mathbb{C}^{l}$（每个剩余类 $\tau$ 一个），其在 $\tau$ 处的长度是 $|u(\tau)|^{2}=\sum_{i}|u_{i}(\tau)|^{2}$。

**格与类.** 格的 theta 函数是 CM 导数的来源，而一个亏格的类使每个和式有限。基本格是 $\mathcal{O}_{E}^{l}$，即整元素的向量。格 $L\subset E^{l}$ 属于该亏格，若它在每个素数处看起来都像 $\mathcal{O}_{E}^{l}$：对每个素数 $p$ 存在一个保长、$p$ 进元素的矩阵把 $L$ 带到 $\mathcal{O}_{E}^{l}$（每个 $p$ 一个矩阵）。两个格属于同一类，若存在一个元素在 $E$ 中的保长矩阵把一个带到另一个。该亏格中只有有限多个类 $L_{1},\dots,L_{\nu}$。这是埃尔米特格的经典理论，即二次型之亏格与类的酉对应物 [9, 10]。用群论的话说，这些类是酉群的双陪集 $U(E)\backslash U(\mathbb{A}_{f})/\mathrm{Stab}(L)$，其个数由 Borel 定理有限 [3]，其加权计数（质量）由质量公式给出 [8]。例如对二次型，$16$ 个变量中的偶幺模正定形式构成一个含两个类的亏格，$24$ 个变量中则是一个含 $24$ 个类的亏格（Niemeier）。

**形式.** 一个向量必须是一个带正定内积的代数数的有限列表。一个**形式**（Gross 意义下的“代数模形式” [15]）是类上的函数 $\varphi$，$L_{i}\mapsto\varphi(L_{i})$，取值于一个固定有限维多项式空间，并与每个 $L_{i}$ 的对称性相容。故形式只是一个数的向量的有限列表。经典原型是正定四元数代数：其理想类上的函数（由 Brandt 矩阵作用）就是权 $2$、素数水平的模形式（Eichler 的基问题）。

**theta 函数与提升.** CM 导数由此成为向量的元素；正定格之间提升的矩阵是一个 theta 导数的有限阵列。对秩 $l$ 的格 $L$ 与秩 $l'$ 的格 $L'$，令 $\mathrm{Hom}(L,L')$ 为把 $L$ 映入 $L'$ 的 $l'\times l$、元素在 $E$ 中的矩阵构成的格。其 theta 函数是这些矩阵上的高斯和，每个剩余类 $\tau$ 有一个矩阵变量 $z_{\tau}$。在 $0$ 处对矩阵元素的多项式 $P$ 求导得到一个数 $J(L,L')$：把 $L$ 映入 $L'$ 的矩阵的多项式加权计数，即一个二次型被另一个表示的表示数的类比。theta 提升通过类和把秩 $l$ 的格上的形式送到秩 $l'$ 的格上的形式：

$$
(8.9)\qquad (\mathrm{lift}\,\varphi)(L')=\sum_{i=1}^{\nu}\frac{1}{|\mathrm{Aut}\,L_{i}|}J(L_{i},L')\,\varphi(L_{i}),
$$

完全像 Brandt 矩阵作用于类上的函数。由于取值是多项式，$J(L_{i},L')$ 是多项式空间之间的线性映射。用坐标写出：以 $\alpha$ 为指标取源类 $L_{i}$ 处值的基、以 $\beta$ 为指标取目标类 $L'_{j}$ 处值的基，并置 $\Gamma_{i}=\mathrm{Aut}\,L_{i}$，则

$$
(8.10)\qquad (\mathrm{lift}\,\varphi)_{j,\beta}=\sum_{i}\frac{1}{|\Gamma_{i}|}\sum_{\alpha}K_{j,\beta;i,\alpha}\,\varphi_{i,\alpha},
$$

其中每个元素 $K_{j,\beta;i,\alpha}$ 是某个 CM theta 函数的规定归一化导数，是代数数。所以 theta 提升是一个有限块矩阵，一条提升链就是这类矩阵的乘积；若 $V$ 是以最终向量为列的矩阵，则第 8 节的格拉姆行列式是 $H=\det(V^{*}BV)$，其中 $B$ 是类权 $1/|\Gamma'_{j}|$ 与系数度量的块对角矩阵。源形式是任意的这类系数列表；被提升的向量其元素才是 theta 导数之和。这些 theta 函数分解为第 6 节单变量函数 $\theta$ 在变量之线性形式处取值后的乘积，故 $J$ 的每个元素都是第 6 步那类 CM 导数的多项式［来自 Lean］。

**求导阶数.** 被保证的整除性必须再现带 $S_{d}$ 之截断的素数和式。阶数是规定的：在 $\tau\equiv 1\pmod Q$ 的变量 $z_{\tau}$ 上阶为 $a=xb$，其中 $\log b\approx x^{\varepsilon}$；并在每个剩余类 $\sigma$ 处、在约 $k$ 个额外变量上指定一个权重 $\kappa(\sigma)$，在 $\sigma\equiv -1\pmod Q$ 的稀疏集合 $\Phi_{b}$ 上 $\kappa=b$，其余处 $\kappa=a/x_{1}$（第 9 节）。经第 6 步的斜坡，这些权重产生截断 $x$ 与 $x_{1}$（第 9 节）。

**第一、二阶段：源形式与目标形式.** 上界 (H2) 对源形式证明，其长度可通过正定格计算。下界 (H3) 需要一个几乎填满 $D$ 维空间的族，而一个源空间的像太少。单个线性映射产生的独立形式不超过 $\dim S$；填满目标空间的是庞加莱映射之像在有限群 $G$ 下的平移。而庞加莱级数本身需要目标空间是不定的。形式 $P\varphi$ 由一个 Bessel 周期定义：它是这样的形式——对 $Y_{0}$ 上任意形式 $y$，它与 $y$ 的内积等于 $y$ 乘以 $\varphi$ 在酉群之子群 $R$ 上的积分，$R$ 是一个幂幺子群（以一般加法特征加权）与 $X_{0}$ 之酉群的乘积。这样的幂幺子群只有在 $Y_{0}$ 含迷向向量（长度为 $0$ 的非零向量）时才存在，而双曲平面正提供这些。在每个剩余类 $\tau$ 处正定的空间没有迷向向量，因为迷向向量在每个 $\tau$ 处长度都为 $0$。不定群还承载定理 B 的分析：二阶矩通过展开庞加莱级数计算，无穷位处用离散序列的 Bessel 函数取代 Petersson 的 J-Bessel 核。正定一侧以两种方式被恢复。沿提升链，符号不断改变直到最后一个空间 $Y_{m}$ 正定（第三阶段）。而与 $Y_{0}$ 只差符号的那些空间（其中最后一个正定）在好形式之间带有相同的 Hecke 特征值、且重数相同，这正是定理 B 中把维数 $D$ 与质量相比较的方式［来自 Lean］。源空间的一个像只是目标空间的一小部分；约 $\log b\cdot D/\dim S$ 个平移填满除比例 $4/b^{2}$ 之外的全部（定理 B）。

源形式是 $E$ 上秩 $k$ 的格上的形式，在 $\tau\equiv 1\pmod Q$ 的变量 $z_{\tau}$ 上阶为 $a$，水平在两个辅助素数之积 $M=p_{0}p_{1}$ 处以及另一个素数 $N$ 处。庞加莱级数 $P$ 把源形式送到目标形式：一个更大的、秩 $r$ 的不定埃尔米特空间（源空间加双曲平面再加一条负长度直线）之酉群上的自守形式。经过一个投影后，再以有限群

$$
(8.11)\qquad G=\prod_{i=0,1}\ \prod_{w\mid p_{i}}\mathrm{GL}_{r}(\mathbb{F}_{p_{i}})
$$

的元素 $g$ 作平移，其中 $w$ 跑遍 $p_{i}$ 上方 $f$ 个选定的 $E$ 的素理想，各自的剩余域为 $\mathbb{F}_{p_{i}}$。令 $D$ 为目标形式空间的维数，$S$ 为源形式空间（更确切地说，是在 $N$ 处满足一个温和条件的那些，即第 11 节的分歧源形式）。(8.8) 的前两个阶段是 $\varphi\mapsto y=gP\varphi$。选取 $n$ 个线性无关的此类目标形式 $y_{1},\dots,y_{n}$，$n$ 在范围 (8.1) 内（定理 B，第 13 节），并置 $v_{i}=\Theta_{1}y_{i}$。

**第三阶段：提升链与跷跷板恒等式.** 每个提升再贡献一次惰性素数盈余，故 $m$ 个提升的链把 $\mathrm{rem}$ 乘以 $m$；累积代价的界关于 $m$ 是二次的，在 $m\asymp\sqrt{x}$ 时仍在误差预算之内（第 10 节）。(8.8) 中的映射 $\Theta_{1}$ 是沿一条埃尔米特空间链的 $m$ 个 theta 提升的复合：

$$
(8.12)\qquad Y_{0}\to Y_{1}\to\cdots\to Y_{m},\qquad \operatorname{rank}Y_{j}=r+jt,\quad t=5r.
$$

这里 $Y_{0}$ 是目标形式的不定空间。具体地，$Y_{j}$ 的秩为 $r+jt$，恰有 $\lfloor(m-j)/2\rfloor$ 个负平方：对 $0\le j<m$，经过基变换后其形式是一个正定单位矩阵，加上 $\lfloor(m-1-j)/2\rfloor$ 个双曲平面 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$，若 $m-1-j$ 为奇数再加一条长度为 $-N$ 的直线。双曲平面的基向量就是迷向向量。最后一个空间 $Y_{m}$ 正定［来自 Lean］。（箭头是形式的提升，而不是空间的包含：旧坐标的符号从一个空间到下一个会改变。）下标 $1$ 表示未使用 twist。（twist $\xi$ 是 $E$ 的范一 idèle 群的有限阶特征，在第 11 节定义。把它插入每个提升得到 twist 链 $\Theta_{\xi}$。这些 twist 只在下界（第 14 节）中使用；它们不是第 3、4 节的 Dirichlet 特征 $\psi\chi_{d}$，关于其 L 函数的零点未作任何假设。）

从 $Y_{0}$ 出发的提升无法用类和计算：不定空间上的形式是无穷对称空间上的函数，而不是有限多个类上的函数。跷跷板恒等式用类和取代它们。与 (8.12) 并列，有一条正定空间链 $X_{j}=E^{k+j(t+1)}$（$0\le j\le m$），从源形式的空间 $X_{0}$ 开始，而在这些空间上每个提升都是如上所述的有限类和。源形式 $\varphi$ 的复合提升 $L_{1}\varphi$ 是 $m$ 个提升 $X_{0}\to X_{1}\to\cdots\to X_{m}$ 之复合的有限组合，限制在 $X_{m}$ 中一个长度为 $N$ 的向量的正交补上（该空间秩为 $k+m(t+1)-1=r+mt$，即 $Y_{m}$ 的秩），再除以 $\pi_{N}\bar\pi_{N}=N$ 的元素 $\bar\pi_{N}\in\mathcal{O}_{E}$ 的幂次。第 11 节的跷跷板恒等式 (11.3) 说：对在 $N$ 处满足温和条件的源形式，$\Theta_{1}(P\varphi)=c_{ss}L_{1}\varphi$，其中常数 $c_{ss}\ne0$。用形式的映射画成图：

$$
(8.13)\qquad
\begin{array}{ccccccc}
X_{0} & \longrightarrow & X_{1} & \longrightarrow & \cdots & \longrightarrow & X_{m}\\[2pt]
{\scriptstyle P}\big\downarrow & & & & & & \big\downarrow{\scriptstyle \text{限制、除以 }\bar\pi_{N}\text{ 的幂}}\\[2pt]
Y_{0} & \longrightarrow & Y_{1} & \longrightarrow & \cdots & \longrightarrow & Y_{m}
\end{array}
$$

上排是正定的，其中每个箭头都是有限类和。下排以目标形式的不定空间开始、以正定空间结束。跷跷板恒等式说这个方块在常数 $c_{ss}$ 的意义下交换。名字来自 Kudla [17]。设 $(G_{1},G'_{1})$ 与 $(G_{2},G'_{2})$ 是同一辛群中的对偶对（各组通过 Weil 表示作用于对方的 theta 函数 [30]），交叉嵌套：$G_{2}\subset G_{1}$ 且 $G'_{1}\subset G'_{2}$。则对 $G'_{1}$ 上的形式 $f$ 与 $G_{2}$ 上的形式 $h$，

$$
(8.14)\qquad \bigl\langle \theta(f)|_{G_{2}},h\bigr\rangle_{G_{2}}=\bigl\langle f,\theta(h)|_{G'_{1}}\bigr\rangle_{G'_{1}},
$$

因为两端都是同一个 theta 核乘以 $f\bar h$ 在 $G_{2}\times G'_{1}$ 上的积分，只是积分次序不同。把两个包含画成交叉，图形象一个跷跷板。证明交换积分次序 $m$ 次，把从不定空间 $Y_{0}$ 出发的提升换成正定格之间的提升。最后，该链与有限群 $G$ 的作用交换［来自 Lean］，而幂等元 $e_{0}$ 位于 $G$ 的群代数中（第 11 节）。故对目标形式 $y=gp\varphi$（$p$ 如 (11.2)），

$$
(8.15)\qquad v=\Theta_{1}y=\frac{c_{B}}{|G|}\,g\,e_{0}\,L_{1}\varphi,
$$

而常数 $c_{ss}$ 相消。这里 $c_{B}$ 是一个正有理数，在第 12 节固定，用来除掉被保证的整除性。

**向量 $v_{i}$.** 每个 $v_{i}=\Theta_{1}y_{i}$ 是提升链最后一个空间 $Y_{m}$ 上的形式（第 11 节），那是一个正定埃尔米特空间，秩为

$$
(8.16)\qquad R=r+mt=r(1+5m),\qquad 5x^{11/2}\lesssim R\lesssim 30x^{11/2}.
$$

- **元素.** 对秩 $R$ 的每个格类 $L$（在 $Y_{m}$ 的水平上：$M$ 上方的素数以及 twist 的模数），值 $v_{i}(L)$ 是一个多项式，即权表示中系数构成的向量。故 $v_{i}$ 是以（类，系数）对为指标的数的列表。由 (8.15)，它们每一个都等于一个常数乘以一个有限和——对 $X_{0},\dots,X_{m}$ 中格的类 $L_{0},\dots,L_{m}$ 求和——求和项是乘积 $J(L_{0},L_{1})\cdots J(L_{m-1},L_{m})$ 与源形式之值 $\varphi(L_{0})$ 的积。它们是代数数，而在第 12 节的归一化 $c_{B}$ 之后，它们整除到指数为止［来自 Lean］。
- **内积.** 对多项式值使用第 7 节的高斯范数，

$$
(8.17)\qquad \langle v,w\rangle=\sum_{L}\frac{1}{|\mathrm{Aut}\,L|}\bigl\langle v(L),w(L)\bigr\rangle.
$$

这里 $L$ 跑遍秩 $R$ 的格在 $Y_{m}$ 水平上的类，$\mathrm{Aut}\,L$ 是把 $L$ 映到自身、元素在 $E$ 中、保持水平结构的保长矩阵之群（有限，因 $Y_{m}$ 正定）。这些数如何进入证明在本节末尾说明。在 Lean 中，$v(L)$ 是权表示某个固定整基下的系数向量，其平方长度是 $\bar u^{t}Cu$，$C$ 是正定整矩阵，$u$ 是系数列。这个 $C$ 不是基多项式高斯配对之矩阵 $F$：两者由 $CF=h_{\mathrm{hook}}\cdot I$ 相联系，$h_{\mathrm{hook}}$ 是 hook 数，这是对偶性加一个归一化［来自 Lean］。高斯配对解释了大小估计中的阶乘；在有限素处，阶乘与 hook 数经此归一化被核销。
- **维数.** $v_{i}$ 位于该水平上 $Y_{m}$ 的全部形式之空间，其维数为 $\sum_{L}\dim V^{\Gamma_{L}}$，其中 $V$ 是权表示、$\Gamma_{L}=\mathrm{Aut}\,L$ 是有限群 [15]；这至多为（类数）$\times\dim V$。水平的指数至多 $MfR^{2}$［来自 Lean］。仅作粗略定位、不是已证估计：

$$
(8.18)\qquad \log\dim\approx fR^{2}\log M\approx x^{22+\varepsilon}
$$

［启发式］，大于 $\log n$。故 $n$ 个向量只张成该空间的一小部分。环境维数从未被用到：下面的格拉姆矩阵是 $n\times n$ 的，只有内积 (8.17) 进入。

**$D$ 与 $n$ 有多大.** 参数满足

$$
(8.19)\qquad x^{5}\le r\le 3x^{5},\qquad k\le r\le 2k,\qquad x^{11}\le f\le x^{12},\qquad b^{20}\le M\le b^{22},
$$

而目标空间的维数被界定为

$$
(8.20)\qquad \left(1-5b^{-4}\right)\dim S_{\mathrm{full}}\le D\le |G|\cdot\deg\cdot\mathrm{mass}(E,r),\qquad |G|\le Mfr^{2},
$$

其中 $\deg$ 是无穷位处表示的维数，$\mathrm{mass}(E,r)$ 是 $\mathcal{O}_{E}^{r}$ 之亏格的质量［来自 Lean］。这里 $S_{\mathrm{full}}$ 是全部源形式的空间。下界成立是因为庞加莱映射接上投影 $e_{0}$ 在均方意义下几乎是等距（第 13 节）；这界定了其核的维数不超过 $5b^{-4}\dim S_{\mathrm{full}}$，但不使它单射。这些都是不等式，而证明不需要更多。仅作粗略定位：若水平因子 $Mfr^{2}$ 支配 (8.20) 的两端（如质量公式所示），则

$$
(8.21)\qquad \log n\asymp\log D\asymp fr^{2}\log M\asymp x^{21+\varepsilon}
$$

（相差 $\log x$ 的因子）［启发式；本文与 Lean 均未证明］。素数 $d$ 只通过 $E$ 的判别式与质量进入，两者都是更低阶的。$D$ 与 $n$ 在证明中都不被计算：只用到 (8.1) 中的比值 $n/D$，而 $D$ 在第 9 节像 $h$ 一样相消。

**内积如何被使用.** 证明从不计算格拉姆矩阵的元素 $\langle v_{i},v_{j}\rangle$。它仅通过长度 $\|v_{i}\|$ 从上方界定 $H$，并整体地从下方界定它。

**(8.17) 说了什么.** 每个值 $v(L)$ 是系数向量，由 (8.17) 之后描述的整矩阵 $C$ 配对。为作比较、并看清阶乘来自何处，这里是变量 $z=(z_{1},\dots,z_{s})$ 之多形式式的原始配对：第 7 节的高斯内积，每个变量一个高斯因子，也叫 Fischer 内积。单项式 $z^{\alpha}=z_{1}^{\alpha_{1}}\cdots z_{s}^{\alpha_{s}}$ 彼此正交，$\|z^{\alpha}\|^{2}=\alpha!=\alpha_{1}!\cdots\alpha_{s}!$，故对 $P=\sum_{\alpha}p_{\alpha}z^{\alpha}$、$Q=\sum_{\alpha}q_{\alpha}z^{\alpha}$，

$$
(8.22)\qquad \langle P,Q\rangle=\sum_{\alpha}\bar p_{\alpha}q_{\alpha}\alpha!=\overline{P}(\partial)Q\ (0),
$$

关于第一个变量共轭线性，如此处所有内积。这里 $\overline{P}(\partial)$ 是把 $P$ 的系数取共轭、每个 $z_{i}$ 换成 $\partial/\partial z_{i}$ 所得。第二个等号成立是因为 $\partial^{\beta}z^{\alpha}$ 在 $0$ 处当 $\beta=\alpha$ 时为 $\alpha!$、否则为 $0$。故原则上 $\langle v_{i},v_{j}\rangle$ 是有限计算：列出类 $L$，按 (8.15) 把每个 $v_{i}(L)$ 算成 theta 导数的类和，再用 $C$ 配对系数向量。实践中这不可及：类数天文般巨大（比较 (8.18)），而单个值 $v_{i}(L)$ 是对所有空间 $X_{0},\dots,X_{m}$ 之类求和。

**上界只用对角元.** Hadamard 不等式只需要平方长度 $\|v_{i}\|^{2}=\langle v_{i},v_{i}\rangle$，而且只需要它们的上界。定理 A（第 12 节）提供之［来自 Lean］：

- 由 (8.15)，$v_{i}$ 是一个常数乘以复合提升：theta 导数 $J$ 之积的有限组合，即第 6 节 CM theta 函数 $\theta$ 之积在 $0$ 处导数的组合。
- 每个这样的导数经第 7 节的高斯范数被界定。这正是 $\|z^{j}\|^{2}=j!$ 与周期 $\Omega$ 通过 (12.1) 的大小 $s_{\infty}(j)$ 进入之处。类和中的项数只贡献低阶误差。
- **每个共轭.** $v_{i}$ 的元素、从而 $H$，是代数数。乘积公式涉及每个共轭的 $|\sigma(H)|$，故需要对 $\mathbb{C}$ 的每个自同构 $\sigma$ 都有界。对向量 $v$ 记 $\sigma v$ 为对每个元素作用 $\sigma$ 所得向量，并置

$$
(8.23)\qquad \|v\|_{\sigma}^{2}=\langle \sigma v,\sigma v\rangle,\qquad H_{\sigma}=\det\bigl(\langle \sigma v_{i},\sigma v_{j}\rangle\bigr)_{1\le i,j\le n}\ge0,
$$

即共轭向量的格拉姆行列式。定理 A 对每个 $\sigma$ 用同一估计界定 $\|v_{i}\|_{\sigma}$；这行得通，是因为归一化 CM theta 函数及其扭点平移的 Taylor 级数，被固定 $K$ 的自同构带到共轭 CM 格上的相应级数。（移动 $\sqrt{-d}$ 的自同构先与复共轭复合。）线性形式与有限平移数据被带过去，只差一个受控的标量；而 Chowla–Selberg 归一化固定了导数尺度之绝对值（(7.6) 后的注）。故同一高斯估计在每个共轭处都适用［来自 Lean；比较 Shimura [31]，尽管 Lean 用的是单值化而非互反律］。

共轭 $\sigma(H)$ 一般不是行列式 $H_{\sigma}$，也不必为正。（对一维向量 $v=\sqrt{1+\sqrt2}$，$H=1+\sqrt2$，而共轭 $1-\sqrt2$ 为负，同时 $|\sigma v|^{2}=\sqrt2-1$。）所用坐标下内积的系数是有理的，故

$$
(8.24)\qquad \sigma\langle v,w\rangle=\langle \sigma^{c}v,\sigma w\rangle,\qquad \sigma^{c}(z)=\sigma(\bar z),
$$

这是两个不同共轭之间的配对。（若所有元素都落在每个嵌入都与复共轭交换的域中，例如 CM 域，则 $\sigma^{c}=\sigma$ 且 $\sigma(H)=H_{\sigma}$；Lean 的论证不需要这一条。）行列式的 Cauchy–Schwarz 不等式随即给出

$$
(8.25)\qquad |\sigma(H)|^{2}\le H_{\sigma^{c}}H_{\sigma}.
$$

故只需对每个 $\sigma$ 界定 $H_{\sigma}$，而 Hadamard 不等式做到了：$\log H_{\sigma}\le\sum_{i}\log\|v_{i}\|_{\sigma}^{2}$。这就是第 9 节的余体积界，配合 (8.25) 就在每个共轭处给出 $\log|\sigma(H)|\le c$［来自 Lean］。

**下界用补全的行列式.** 定理 C（第 14 节）把所选形式补全成基之后使用乘积公式。其假设是它们提升之格拉姆行列式 $H_{\sigma}$ 的余体积界，以及控制提升之分母的指数界（第 9 节）；两者都是上界。结论是余体积参数 $c$ 的下界，通过对不同 twist 的行列式作比较得到。它不是 $H$ 本身的下界（见上面关于补全行列式的注）。单个格拉姆元素从不出现；证明只用行列式的比值［来自 Lean］。

- **补全成基，以及 twist 行列式.** 下面的比值关乎提升作为整个目标空间上的映射，而非所选的 $n$ 个向量。故先把族 $y_{1},\dots,y_{n}$ 用少量辅助形式补全为目标空间的基 $w_{1},\dots,w_{D}$，代价很小（第 14 节）。对 twist $\xi$ 令

$$
(8.26)\qquad Z(\xi)=\det\bigl(\Theta_{\xi}^{*}\Theta_{\xi}\bigr),
$$

即 twist 链在整个 $D$ 维目标空间上的行列式。对基 $w$，提升 $\Theta_{\xi}w_{i}$ 的格拉姆行列式等于 $Z(\xi)$ 乘以 $w$ 的格拉姆行列式，故在比值 $Z(1)/Z(\xi)$ 中基的选择相消。（仅对 $n$ 个向量则不然：在平面中取 $\Theta_{1}=\mathrm{diag}(2,1)$、$\Theta_{\xi}=I$、$y_{1}=e_{2}$，单个向量的比值为 $1$，而整个映射的比值为 $4$。）对每个素数 $\ell$ 与每个到 $\mathbb{Q}_{\ell}$ 代数闭包的嵌入 $\iota$，取一个导子与 $\ell$ 互素的 twist $\xi_{\iota}$；它可以依赖 $\iota$。指数假设对此类 twist 一致成立，故 twist 格拉姆行列式在 $\iota$ 处的分母被指数界定，于是在 $\iota$ 处需要控制的是比值 $Z(1)/Z(\xi_{\iota})$。

- **交换恒等式.** 把 $m$ 个提升之链的比值，与辅助的单步提升 $W_{j}\to V_{j}$（秩 $r$ 与 $r+t$ 的空间之间）的比值 $Z_{j}(1)/Z_{j}(\xi^{j})$（$1\le j\le m$）相比较。这些是比较用的提升，不是链中相继的映射 $Y_{j-1}\to Y_{j}$；空间 $W_{j}$ 只在符号上与 $Y_{0}$ 不同，并带有相同的 Hecke 特征值与相同重数，这正是两端维数都为 $D$ 的原因。（链中的映射是不同维数空间之间的，故这不是行列式的乘性。）工具是 Siegel–Weil 型的交换恒等式。Siegel–Weil 公式 [20, 21] 源于 Siegel 关于表示数的质量公式。它说 theta 函数在酉（或正交）群上的积分是一个 Eisenstein 级数；等价地，theta 函数在一个亏格的类上的加权平均 $\sum_{L}|\mathrm{Aut}\,L|^{-1}\theta_{L}$ 也是。交换恒等式比较互补秩的酉群上两个这样的 theta 积分。它们相差一个因子 $c$，其 $|c|^{2}$ 等于一个常数乘以剩余域基数之幂与部分 L 值（去掉有限多个 Euler 因子的 L 函数）之绝对值平方的幂之积。施加 $m^{2}$ 次、每次一个空间网格的方块，它就把 twist 从整条链移到单步提升上（第 14 节）。

- **单步提升、Hecke 算子与 L 值.** Hecke 算子是有限位处平移的有限和；在证明中，这些位是 $E$ 的、与其复共轭不同的位（它们位于极大实子域 $E^{+}$ 的在 $E$ 中分裂的位之上），并且远离选定的位。在正定空间上它是类和算子 $\varphi\mapsto\bigl(L\mapsto\sum_{L'}\varphi(L')\bigr)$，求和跑遍在该位之外与 $L$ 一致、在该位处与 $L$ 有固定相对位置的格 $L'$；它是 Brandt 矩阵的类比。Hecke 特征形式是这些算子的公共特征向量。特征形式在证明中有两个用途：在不同符号的空间之间匹配重数、从而匹配维数与 Hecke 算子的行列式；以及读出提升的 Hecke 多项式，后者把提升与具有相同特征值的正交形式区分开（第 14 节）。没有任何特征形式的 L 函数被求值。对一般的单步提升，Rallis 内积公式（[18, 28]；酉群的一般情形见 [29, 16]）——它由 Siegel–Weil 公式经加倍方法得到——被用作算子的恒等式：提升接上其伴随，等于一个非零常数乘以 Hecke 算子的收敛级数。迹的比较把该算子的行列式从 $W_{j}$ 上的好形式带到 $Y_{0}$ 上的好形式，而不用把其特征值当作 L 值求值。把平方范数用 L 值表出的显式公式，针对的是从 $U(1)$ 上常函数 $1$ 到正定 $U(2z)$（$z>1$）的辅助提升；Hecke 特征是它们 theta 数据的一部分。连同交换恒等式，这些在 $V_{j}$ 上的形式上给出比较算子 $U_{j,\eta}$，对应单步 twist $\eta$（在链中 $\eta=\xi^{j}$）。令 $u_{j,\eta}$ 为在好形式上的单步提升，$Z_{j}(\eta)=\det(u_{j,\eta}^{*}u_{j,\eta})$，$P_{j,\eta}$ 为到 $u_{j,\eta}$ 之像的正交投影。则

$$
(8.27)\qquad Z_{j}(\eta)\,\Delta_{j}(\eta)=C_{j}\,\frac{\Gamma_{j}(\eta)}{\Gamma_{j}(1)}^{D},\qquad \Delta_{j}(\eta)=\det\left(P_{j,\eta}U_{j,\eta}\Big|_{\operatorname{im}u_{j,\eta}}\right),
$$

其中 $C_{j}\ne0$ 不依赖 $\eta$，而 $\Gamma_{j}$ 是 $E$ 的部分 Hecke L 值之绝对值平方与剩余域基数之幂的显式乘积［来自 Lean］。这里 Hecke L 函数是 $L(z,\chi)=\sum_{\mathfrak{a}}\chi(\mathfrak{a})N\mathfrak{a}^{-z}$（对 $\mathcal{O}_{E}$ 的理想 $\mathfrak{a}$ 求和，$\chi$ 为 Hecke 特征），在整数 $1\le z\le t$ 处取值（级数在右半平面收敛，必要时取解析延拓之值）。行列式 $\Delta_{j}$ 在大小与分母上都被界定；它不被求值。所得高度界回吐每个单步提升在主量 $h=h_{\mathrm{main}}$（(12.2)）中的份额，即其闲置方向（约 $k$ 个额外变量被微分到阶 $\kappa(\sigma)$）的代价。对提升与 $D$ 个维数求和，这就是定理 (C) 中的项 $Dh$。

所以 $v_{1},\dots,v_{n}$ 的格拉姆元素从不被计算。定理 A 经高斯范数在每个共轭处界定其长度。定理 C 用补全成基、twist 比较与乘积公式从下方界定余体积参数。经 Hecke L 值的显式计算针对的是从 $U(1)$ 出发的辅助提升；一般的单步行列式只被比较与界定，不逐个求值。

## 9. 一个主项，双侧界定

**主不等式.** 附着于大整数 $x$ 的构造使用下列数据（第 11 节把它们全部列出）［来自 Lean］。固定 $0<\varepsilon<\tfrac{1}{100}$。

- $x_{1}=\lfloor\exp(x^{\varepsilon/6})\rfloor$；整数 $b$ 满足 $x^{\varepsilon}\le\log b\le x^{\varepsilon}+1$；$a=xb$；整数 $m$ 满足 $\sqrt{x}\le m\le 2\sqrt{x}$。
- $f=\varphi(q)$ 个剩余类 $\tau\in(\Z/q)^{\times}$；其中 $\Phi_{a}=\{\tau\equiv 1\pmod Q\}$，有 $A_{0}=f/\varphi(Q)$ 个元素；以及一个稀疏集合 $\Phi_{b}\subset\{\tau\equiv -1\pmod Q\}$，有 $B_{0}$ 个元素，且 $A_{0}\le B_{0}\log b$。
- 权重 $\kappa(\tau)=a/x=b$ 对 $\tau\in\Phi_{b}$，其余处 $\kappa(\tau)=a/x_{1}$。

令 $\lambda(n)=\Lambda(n)(1-\chi_{d}(n))$，即 $S_{d}$ 中不带同余条件的权。对剩余类 $\tau$ 与实数 $y>0$ 置

$$
(9.1)\qquad s_{\mathrm{fin}}(y,\tau)=\sum_{\substack{n\ge1\\(n,q)=1}}\lambda(n)\left(\frac{y}{n}-\kappa(-n\tau)\right)_{+},\qquad s_{\mathrm{main}}=a\left(\log a-\frac{1}{f}\sum_{\sigma}\log\kappa(\sigma)+c_{1}\right),
$$

其中 $-n\tau$ 是 $\Z/q$ 中的乘积，对 $\sigma$ 的求和跑遍所有剩余类，且

$$
(9.2)\qquad c_{1}=\frac{L'}{L}(1,\chi_{d})-\gamma-1
$$

是 $Q=1$ 时的常数 (2.4)。条件 $(n,q)=1$ 使 $\kappa(-n\tau)$ 有定义，且不损失什么：对其它 $n$ 有 $\lambda(n)=0$，因为由 (6.9) 整除 $q$ 的每个素数都在 $K$ 中分裂；又对 $y\le a$ 该和有限，因为 $n>\max(x,x_{1})$ 的项为零。故 $s_{\mathrm{fin}}(y,\tau)$ 是斜坡 (5.4) 之和：在 $\tau$ 处被保证的整除性（第 6 节）。量 $s_{\mathrm{main}}$ 是大小平均而言允许的量（第 12 节）。余项是盈余

$$
(9.3)\qquad \mathrm{rem}=\sum_{\tau\in\Phi_{a}}\bigl(s_{\mathrm{fin}}(a,\tau)-s_{\mathrm{main}}\bigr),
$$

而主不等式 (M)（本节末由定理 (A)、(B)、(C) 导出）说 $m\cdot\mathrm{rem}\le fa(\log b)^{5}$。

**一个恒等式中的两个尺度.** 令 $R_{1}(y)=\sum_{n\le y}\lambda(n)\bigl(\frac1n-\frac1y\bigr)-\log y-c_{1}$ 为不带同余条件时素数和式的余项，即 $Q=1$ 时 $R$ 的类比。

**引理 9.1**（[已证明]）. 对整数 $A\ge1$ 与实数 $0<z\le A$，

$$
\begin{aligned}
(9.4)&\qquad \sum_{n\equiv 1\,(Q)}\lambda(n)\left(\frac{A}{n}-\frac{A}{z}\right)_{+}=A\left(R(z)+\frac{\log z}{\varphi(Q)}+c_{d}\right),\\
(9.5)&\qquad \sum_{n\ge1}\lambda(n)\left(\frac{A}{n}-\frac{A}{z}\right)_{+}=A\bigl(R_{1}(z)+\log z+c_{1}\bigr).
\end{aligned}
$$

*证明.* 当 $n\le z$ 时该项为 $A\bigl(\frac1n-\frac1z\bigr)$，当 $n>z$ 时为 $0$。与 (2.3) 比较。$\square$

**命题 9.2**（两尺度恒等式；[已证明]）.

$$
(9.6)\qquad \mathrm{rem}=a\bigl[B_{0}\bigl(R(x)-R(x_{1})\bigr)+A_{0}R_{1}(x_{1})\bigr].
$$

*证明.* 固定与 $q$ 互素的 $n$。映射 $\tau\mapsto-n\tau$ 把 $\Phi_{a}$ 双射到 $\equiv -n\pmod Q$ 的剩余类之集。该集合在 $n\equiv 1\pmod Q$ 时包含 $\Phi_{b}$，否则与之不交。故在前一情形恰有 $B_{0}$ 个 $\tau\in\Phi_{a}$ 使 $-n\tau\in\Phi_{b}$，后一情形一个也没有。由于 $\kappa$ 在 $\Phi_{b}$ 上为 $a/x$、其余处为 $a/x_{1}$，

$$
(9.7)\qquad \sum_{\tau\in\Phi_{a}}\left(\frac{a}{n}-\kappa(-n\tau)\right)_{+}=A_{0}\left(\frac{a}{n}-\frac{a}{x_{1}}\right)_{+}+\mathbf{1}_{n\equiv1\,(Q)}B_{0}\left[\left(\frac{a}{n}-\frac{a}{x}\right)_{+}-\left(\frac{a}{n}-\frac{a}{x_{1}}\right)_{+}\right].
$$

乘以 $\lambda(n)$ 并对 $n$ 求和。取 $A=a$、$z=x_{1}$ 或 $x$，引理 9.1 给出

$$
(9.8)\qquad \sum_{\tau\in\Phi_{a}}s_{\mathrm{fin}}(a,\tau)=a\left[A_{0}\bigl(R_{1}(x_{1})+\log x_{1}+c_{1}\bigr)+B_{0}\left(R(x)-R(x_{1})+\frac{\log(x/x_{1})}{\varphi(Q)}\right)\right].
$$

至于主项，$\sum_{\sigma}\log\kappa(\sigma)=f\log(a/x_{1})-B_{0}\log(x/x_{1})$，故由 $f=A_{0}\varphi(Q)$ 得

$$
(9.9)\qquad A_{0}s_{\mathrm{main}}=a\left[A_{0}(\log x_{1}+c_{1})+\frac{B_{0}\log(x/x_{1})}{\varphi(Q)}\right].
$$

相减即得。$\square$

该恒等式解释了设计。$\Phi_{a}$ 的所有剩余类都看到直到大截断 $x_{1}$ 的素数，用完整的权 $\lambda$。$B_{0}$ 个特殊剩余类把截断降到 $x$，且只对 $n\equiv 1\pmod Q$。故在尺度 $x$ 处被度量的恰是 $R(x)$；$x_{1}$ 处的项在第 10 节被移除。常数 $c_{d}$ 只出现在差 $R(x)-R(x_{1})$ 中并在此相消。所以 $c_{d}$ 中来自 $\psi\ne\psi_{0}$ 的项从不需要匹配；只有进入 $s_{\mathrm{main}}$ 的 $c_{1}$ 必须由大小匹配，而它确实被匹配了，经由周期（第 7、12 节）。

**为何单个整数不行.** 设某个非零有理整数 $\Delta$ 具有强制的整除性与大小

$$
(9.10)\qquad \sum_{p\ \text{惰性}}v_{p}(\Delta)\log p\ge aS_{d}(x)-(\text{小}),\qquad \log|\Delta|\le a\left(\frac{\log x}{\varphi(Q)}+c_{d}\right)+ax^{-1/2+\varepsilon}.
$$

则 (2.9) 立即成立。但这些条件迫使 $\Delta$ 几乎完全由它的惰性素因子构成：其余部分的对数至多为整体的比例 $x^{-1/2}$。据我们所知没有这样的数接近。对双纽线的数，惰性素数承担约一半的 $\log|A_{a}|$（$a=2001$ 时为 $51.7\%$）［已计算］，而切比雪夫型乘积、Hankel 行列式以及这些数的比值都停留在约一半附近、或者不是整数［已计算］。

**证明的出路.** 证明并不让余因子变小。它用同一个主项 $h=h_{\mathrm{main}}$（显式量 (12.2)）来比较长度：一个向量闲置方向的大小减去它们被保证的整除性。它巨大，数值从不需要。在双纽线例子里它对应余因子的对数，即一个数中不由惰性素数构成的部分；这仅是类比。

一段话说完该论证：惰性素数带来的额外整除性使被提升的向量比这个基线更短，缩短量与素数和式中的正误差成正比。定理 A 与 B 提供足够多的独立目标形式，在每个共轭处提升都很短，从而占据目标空间 $D$ 个维数的几乎全部。定理 C 相对于同一基线从下方界定这类族的体积，并允许分母。比较两个界消去 $h$，并界定素数和式的正误差，这正是 Landau 论证所需的方向。

目标形式族 $y_{1},\dots,y_{n}$ 以两种方式度量。

- **余体积.** 若对 $\mathbb{C}$ 的每个自同构 $\sigma$ 有 $\log H_{\sigma}\le c$（$H_{\sigma}$ 是共轭的未 twist 提升 $\sigma v_{i}$、$v_{i}=\Theta_{1}y_{i}$ 的格拉姆行列式 (8.23)），则称其余体积至多为 $c$。此时由 (8.25)，在 $H$ 的每个共轭处有 $\log|\sigma(H)|\le c$。
- **指数.** 若对每个素数 $\ell$ 与元素所在域到 $\mathbb{Q}_{\ell}$ 代数闭包的每个嵌入 $\iota$（等价地，$\ell$ 上方的每个素理想），存在一个 $\iota$ 进元素的矩阵 $U_{\iota}$，其行列式赋值至多 $\delta_{\ell}$，使得该族经 $U_{\iota}$ 变换后的提升 $\Theta_{\xi}$ 在 $\iota$ 处为整——同时对导子与 $\ell$ 互素的所有 $m$ 重 twist $\xi$ 成立（第 11 节）——则称其指数至多为 $\delta=\sum_{\ell}\delta_{\ell}\log\ell$（$\delta_{\ell}\ge0$）。矩阵可以依赖 $\iota$；界 $\delta_{\ell}$ 不依赖。下面定理 C 中的因子 $2$ 有初等来源：用 $U$ 改变向量把格拉姆矩阵变为 $U^{*}HU$，带两个行列式因子。

三个定理在 Lean 开发中被证明［来自 Lean］；其精确形式与证明在第 12–14 节：

**(A) 短形式.** 其提升在每次平移 $g\in G$ 之后、在每个共轭处的平方长度至多为

$$
(9.11)\qquad e^{\,h-m\cdot\mathrm{rem}+fa(\log b)^{4}}
$$

的整源形式张成源空间 $S$。此外，由整源形式经一组平移 $T$ 得到的目标形式，其指数至多 $|T|\cdot\dim S\cdot 2fa(\log b)^{3}$。

**(B) 足够多的形式.** 它们之像的有限多个平移至少张成 $D$ 维目标空间的 $(1-4/b^{2})D$ 维。

**(C) 整形式是长的.** 若 $n\ge(1-4/b^{2})D$ 个独立目标形式的指数至多 $\delta$、余体积至多 $c$，则

$$
(9.12)\qquad D\left(h-3fa(\log b)^{4}\right)\le c+2\delta.
$$

**相消.** 记 $E=fa(\log b)^{4}$。由 (B)，$S$ 在一组平移 $T$ 下的像至少张成 $(1-4/b^{2})D$ 维，且 $|T|\cdot\dim S\le 5D\log(1+2b^{2})$（定理 13.1）。由 (A)，短整形式张成 $S$，故它们的像张成同一空间，于是可在短整形式之像中选出 $n\ge(1-4/b^{2})D$ 个独立目标形式。其指数至多

$$
\delta\le|T|\cdot\dim S\cdot 2fa(\log b)^{3}\le 10D\log(1+2b^{2})\,fa(\log b)^{3}.
$$

Hadamard 不等式给出余体积界

$$
(9.13)\qquad c=n\left(h-m\cdot\mathrm{rem}+E\right),
$$

而 (C) 给出下界

$$
(9.14)\qquad D(h-3E)\le c+2\delta,\qquad \left(1-\frac{4}{b^{2}}\right)D\le n\le D,\quad \delta\le10D\log(1+2b^{2})fa(\log b)^{3}.
$$

合并得

$$
(9.15)\qquad n\cdot m\cdot\mathrm{rem}\le (n-D)h+(3D+n)E+2\delta.
$$

由于 $n\le D$ 且 $h\ge0$，项 $(n-D)h$ 至多为 $0$，可以丢弃：这就是主项 $h$ 的相消，其值从未被用到。除以 $n\ge D/2$，

$$
(9.16)\qquad m\cdot\mathrm{rem}\le\frac{7E+4\delta}{D}\le 7fa(\log b)^{4}+40\log(1+2b^{2})\,fa(\log b)^{3},
$$

而大 $b$ 时 $\log(1+2b^{2})\le3\log b$，故右端至多 $fa(\log b)^{5}$：

$$
\mathrm{(M)}\qquad m\cdot\mathrm{rem}\le fa(\log b)^{5}
$$

［(A)、(B)、(C) 来自 Lean；此处的推导已证明］。假设 $n\ge(1-4/b^{2})D$ 是定理 C 所需，因为只有几乎填满空间的族才能有 $Dh$ 量级的下界；推导本身只用 $n\ge D/2$。定理 C 是“非零整数至少为 $1$”的类比，也是困难的部分；其证明在第 14 节概述。乘积公式本身只给出大小与分母的比较。它不产生项 $Dh$：那是定理 C 的算术内容，也是为何该行列式不能简单地被别的大整数取代。

## 10. 迭代与平方根

构造施加一条 $m$ 个 theta 提升的链，

$$
(10.1)\qquad X_{0}\xrightarrow{T_{1}}X_{1}\xrightarrow{T_{2}}\cdots\xrightarrow{T_{m}}X_{m},
$$

而由跷跷板恒等式（第 11 节），向量 $v_{i}$ 差一个常数就是源形式的复合提升。提升在形成行列式之前施加于每个向量，所以仍只有一个格拉姆行列式。每个提升再贡献一次惰性素数整除性，这就是 (M) 左端为 $m\cdot\mathrm{rem}$ 的原因。右端 $fa(\log b)^{5}$ 是包含全部 $m$ 个提升之代价后的总允许量。这些代价中有三个的界关于 $m$ 是二次的：(C) 中的比较算子 $O(fm^{2}b(\log b)^{2})$ 与分母 $O(fm^{2}b\log b)$；(A) 中素数 $N$ 处的损失，其中 $\log N\asymp m\log b$，即 $O(mfb\log N)=O(fm^{2}b\log b)$。在 $m\asymp\sqrt{x}$ 时它们都在各自的允许量（约为 $fxb$ 乘对数幂）之内［来自 Lean］。（把一个数取 $m$ 次幂无济于事：它同样把误差乘以 $m$。）

**由 (M) 到 $R$ 的界.**

**引理 10.1**（[已证明，给定 (M)]）. 对每个充分大的整数 $x$，用第 9 节的数据 $b,m,x_{1}$，

$$
(10.2)\qquad R(x)\le\frac{\varphi(Q)(\log b)^{6}}{m}+|R(x_{1})|+(\log b)|R_{1}(x_{1})|.
$$

*证明.* 由 (M) 与 (9.6)，

$$
(10.3)\qquad B_{0}\bigl(R(x)-R(x_{1})\bigr)+A_{0}R_{1}(x_{1})\le\frac{f(\log b)^{5}}{m}=\frac{A_{0}\varphi(Q)(\log b)^{5}}{m}.
$$

除以 $B_{0}$ 并用 $A_{0}/B_{0}\le\log b$。$\square$

**引理 10.2**（固定模数的素数定理；[6, 第 20 章]）. 对固定的 $Q$ 与 $d$ 以及每个 $B>0$，对所有充分大的 $y$ 有 $|R(y)|\le(\log y)^{-B}$ 与 $|R_{1}(y)|\le(\log y)^{-B}$。

这是命题 2.2 把 $o(1)$ 换成 de la Vallée Poussin 误差项：对模 $Q$ 或 $Qd$ 的每个特征 $\xi$，当 $\xi$ 非主时 $\psi(t,\xi)=\sum_{n\le t}\xi(n)\Lambda(n)$ 为 $O\bigl(t\exp(-c\sqrt{\log t})\bigr)$；又因 $\frac1n-\frac1y=\int_{y}^{n}t^{-2}\,dt$，$\Sigma_{\xi}(y)=\int_{1}^{y}\psi(t,\xi)t^{-2}\,dt=-\frac{L'}{L}(1,\xi)-\int_{y}^{\infty}\psi(t,\xi)t^{-2}\,dt$。由于模数固定，可能的例外零点只改变常数与阈值。没有使用任何黎曼猜想质量的估计：在 $x_{1}\approx\exp(x^{\varepsilon/6})$ 处的界 $(\log x_{1})^{-B}$ 已经是 $x$ 的一个幂。

**定理 10.3**（单侧界；[已证明，给定 (M)]）. 对每个素数 $d\equiv Q/2-1\pmod Q$ 与每个 $\eta>0$，对所有充分大的实数 $y$ 有 $R(y)\le y^{-1/2+\eta}$。这就是 (2.9)。

*证明.* 固定 $\varepsilon=\min(\eta/7,\tfrac{1}{200})$，使 (M) 适用。取大整数 $x$。由于 $\log x_{1}\ge\tfrac12x^{\varepsilon/6}$，取 $B\ge24/\varepsilon$ 的引理 10.2 给出 $|R(x_{1})|\le x^{-2}$ 与 $|R_{1}(x_{1})|\le x^{-2}$。配合 $m\ge\sqrt{x}$ 与 $\log b\le2x^{\varepsilon}$，引理 10.1 给出

$$
(10.4)\qquad R(x)\le 64\varphi(Q)x^{-1/2+6\varepsilon}+x^{-2}+2x^{\varepsilon-2}\le\bigl(64\varphi(Q)+3\bigr)x^{-1/2+6\varepsilon}.
$$

对实数 $y\ge2$ 与 $n_{0}=\lfloor y\rfloor$，和式 $S_{d}$ 从 $n_{0}$ 到 $y$ 的增加量为

$$
(10.5)\qquad \sum_{n\le n_{0}}\lambda(n)\mathbf{1}_{n\equiv1\,(Q)}\left(\frac{1}{n_{0}}-\frac{1}{y}\right)\le\frac{1}{y}\sum_{n\le n_{0}}2\Lambda(n)\le\frac{12}{y},
$$

这里用了切比雪夫界 $\sum_{n\le u}\Lambda(n)\le6u$ [38, 第 2 章]，而项 $-\log y/\varphi(Q)$ 不增加。故 $R(y)\le R(n_{0})+12/y$。由于 $n_{0}\ge y/2$ 且指数为负，$n_{0}^{-1/2+6\varepsilon}\le2y^{-1/2+6\varepsilon}$。于是对大 $y$ 有 $R(y)\le(128\varphi(Q)+18)y^{-1/2+6\varepsilon}\le y^{-1/2+\eta}$，因为 $7\varepsilon\le\eta$。$\square$

连同定理 3.2 与 4.1，这就是黎曼猜想。指数 $\tfrac12$ 是最后一步的优化：它正是 $m$ 的线性增益与二次代价相遇之处。

## 11. 跷跷板恒等式

第 9、10 节由定理 (A)、(B)、(C) 导出黎曼猜想。第 11–14 节概述这三个定理如何证明。Lean 开发的长度正落在这些地方：我们描述每一步并点名其输入，但不作证明。第 11–14 节中每一陈述除非另有标注，均为［来自 Lean］。

**尺度 $x$ 处的数据.** 固定 $0<\varepsilon<\tfrac{1}{100}$。对每个充分大的整数 $x$，证明附上下列数；它们的存在性是 Lean 开发的一部分。

| 角色 | 大小 |
|---|---|
| $x_{1}$ 素数和式的第二截断 | $\lfloor\exp(x^{\varepsilon/6})\rfloor$ |
| $b$ $\Phi_{b}$ 各剩余类处的权重；$q x_{1}$ 的倍数 | $x^{\varepsilon}\le\log b\le x^{\varepsilon}+1$ |
| $a$ $\Phi_{a}$ 各剩余类处的求导阶数 | $xb$ |
| $m$ theta 提升的个数；$2$ 的幂 | $\sqrt{x}\le m\le2\sqrt{x}$ |
| $r$ 目标空间的秩；$3$ 的幂 | $x^{5}\le r\le3x^{5}$ |
| $k$ 源格的秩 | $k=r+1-m$ |
| $t$ 每个提升使秩增加 $t+1$（正定侧）或 $t$（不定侧） | $t=5r$ |
| $q$ | $Q\cdot3^{l_{0}}\cdot2^{s}$，其中 $2^{s}=m^{22}$、$l_{0}$ 为 $3$ 的幂，$27s<l_{0}\le81s$ |
| $f$ $\varphi(q)$，剩余类 $\tau$ 的个数 | $x^{11}\le f\le x^{12}$ |
| $M$ $p_{0}p_{1}$，两个在 $E$ 中完全分裂的素数 | $b^{20}\le M\le b^{22}$ |
| $N$ 素数，$N=\pi_{N}\bar\pi_{N}$，$\pi_{N}\in\mathcal{O}_{E}$ | $m\log b\le\log N\le30m\log b$ |

这些尺度彼此相差很远：

$$
(11.1)\qquad (\log b)^{100}\le x,\qquad x^{106}\le x_{1},\qquad x_{1}^{106}\le b,
$$

故按递增顺序它们是 $\log b,\,x,\,x_{1},\,b,\,M,\,N$。第 9 节的集合 $\Phi_{b}$ 由形如 $-g^{e}$ 的剩余类构成，其中 $g=1+3^{l_{0}}Q$，$e$ 取自一个 Behrend 型集合 [2, 27]。它的选取使得：$\Phi_{b}$ 中没有任何剩余类有两个配对点 $\pm\ell^{i}\sigma,\pm\ell^{j}\sigma$（$0<i<j<l_{0}$，$\ell\le kt$ 为素数）也落在 $\Phi_{b}$ 中（模掉 $q$ 中与 $\ell$ 互素的部分）。

**空间、提升与 twist.** 所有空间都是 $E$ 上的埃尔米特空间，用坐标写出。

- **正定链.** $X_{j}=E^{k_{j}}$，$k_{j}=k+j(t+1)$，$0\le j\le m$，其形式为 $\sum_{i}\bar z_{i}w_{i}$，格为 $\mathcal{O}_{E}^{k_{j}}$。源形式生活在 $X_{0}$ 上，而 theta 提升 $X_{j-1}\to X_{j}$ 是第 8 节的类和矩阵。
- **不定链.** $Y_{0}$ 是 $X_{0}$ 加双曲平面再加一条长度 $-N$ 的直线，秩 $r=k+m-1$；$Y_{j}$ 的秩为 $r+jt$。目标形式是 $Y_{0}$ 之酉群上的自守形式，在无穷远有固定的离散序列类型，且只在 $M$ 上方的素数处有水平。
- **twist.** twist $\xi$ 是 $E$ 的范一 idèle 群的有限阶特征，在 $E$ 的范一元素处与在无穷远处平凡。其局部数据是 $E$ 的一个有限素理想集 $T$ 上的驯顺特征，$T$ 与 $MN$ 互素且 $T\cap\bar T=\varnothing$：它对每对共轭素数 $w\ne\bar w$ 至多含一个，且不含等于其共轭的素数。（在极大实子域的某个分裂为 $w\bar w$ 的素数处，范一元素 $u$ 满足 $u_{\bar w}=\bar u^{-1}_{w}$，故它在 $w$ 处的分量决定它；这就是每对只需一个素数的原因。）$E$ 的相应 Hecke 特征是 $x\mapsto\xi(x/\bar x)$，一个反分圆特征；其导子支撑在 $T$ 的素数及其共轭上。每个 twist 给出一条提升链 $Y_{0}\to Y_{1}\to\cdots\to Y_{m}$，记作 $\Theta_{\xi}$；$\Theta_{1}$ 是未 twist 的链。若 $\xi,\xi^{2},\dots,\xi^{m}$ 的局部特征在 $T$ 的每个素数处都非平凡，则称该 twist 是 $m$ 重的。第 8 节的向量是目标形式 $y_{i}$ 的未 twist 提升 $v_{i}=\Theta_{1}y_{i}$。

**庞加莱级数与有限群.** 庞加莱级数 $P$ 把源形式送到 $Y_{0}$ 上的自守形式。有限群 (8.11) 的 $G$ 经 $M$ 处的水平作用于这些形式。每个因子 $\mathrm{GL}_{r}(\mathbb{F}_{p})$ 的一族选定的不可约特征以标号索引：$\mathbb{F}_{p}$ 上次数 $r$、常数项非零的首一无平方多项式 [14]。（并非每个不可约特征都如此出现：$\mathrm{GL}_{2}(\mathbb{F}_{2})$ 有三个，而这样的多项式只有一个，$X^{2}+X+1$。）一族标号是好的，若没有标号有根 $x$ 满足 $x^{q_{2}}=1$（其中 $q_{2}=(Qd)^{s+6}$，故特别地 $1$ 不是根），且 $p_{0},p_{1}$ 上方各至少有一个标号是本原的（不可约，且有一个根生成 $r$ 次域的乘法群）。目标形式是好族之中心幂等元 $e_{0}$ 的像。置

$$
(11.2)\qquad p=c_{B}c_{ss}^{-1}|G|e_{0}P,
$$

其中 $|G|$ 清除 $e_{0}$ 的分母，$c_{ss}$ 是下面跷跷板恒等式的常数，$c_{B}$ 是第 12 节固定的正有理数。对 $g\in G$，平移 $gp$ 把源形式送到目标形式；这些就是 (8.8) 的映射 $\varphi\mapsto y=gP\varphi$（差常数）。

**恒等式.** 源形式 $\varphi$ 在 twist $\xi$ 下的复合提升 $L_{\xi}\varphi$，是由 $\xi$ 构造的 $m$ 个提升之链 $X_{0}\to X_{1}\to\cdots\to X_{m}$ 的有限组合，限制在 $X_{m}$ 中一个长度为 $N$ 的向量的正交补上，再除以 $\bar\pi_{N}$ 之共轭的幂之积。由于在每个共轭处 $|\bar\pi_{N}|=N^{1/2}$，该除法在 $\Phi_{a}$ 的每个剩余类处把平方长度降低约 $Na$，而末坐标的齐性固定了 $\bar\pi_{N}$ 的幂次与大小的节省。除法在 $N$ 上方素数处代价很小，是一个单独的局部估计、定理 A 的一部分，允许损失 $2mfb$［来自 Lean］。源形式在 $N$ 处分歧，若它在每个整除 $\pi_{N}$ 的素数处之缩放的均值均为 $0$；这是一个相对余维可忽略的条件，而小的损失计入定理 B。跷跷板恒等式说：对每个分歧源形式 $\varphi$ 与每个 twist $\xi$，

$$
(11.3)\qquad \Theta_{\xi}(P\varphi)=c_{ss}\cdot L_{\xi}\varphi,
$$

其中常数 $c_{ss}\ne0$ 既不依赖 $\xi$ 也不依赖 $\varphi$。（它并不声称右端非零。）这正是使构造可计算的原因。左端生活在一个不定酉群上，那里没有有限类和。右端是正定格上 CM theta 函数之导数的有限矩阵，其大小（第 7 节）与整除性（第 6 节）都可触及。该恒等式是 Kudla 意义下的迭代跷跷板恒等式。

## 12. 短形式：定理 A

**陈述.** 对阶为 $j$ 的导数计入大小

$$
(12.1)\qquad s_{\infty}(j)=\log j!+j\log\frac{M}{\Omega},
$$

其中 $\Omega$ 是第 7 节的周期 (7.11)。除 $\Phi_{a}$ 各剩余类处的阶 $a$ 之外，每个提升还在约 $k$ 个额外闲置方向上、在每个剩余类 $\sigma$ 处微分到阶 $\kappa(\sigma)$。主量就是这些的代价，即大小减被保证的整除性：

$$
(12.2)\qquad h_{\mathrm{main}}=mk\sum_{\sigma\in(\Z/q)^{\times}}\Bigl(s_{\infty}\bigl(\kappa(\sigma)\bigr)-s_{\mathrm{fin}}\bigl(\kappa(\sigma),\sigma\bigr)\Bigr)\ \ge0.
$$

它巨大且从不被计算；这就是第 9 节的 $h$。令 $S$ 为分歧源形式的空间，$S_{\Z}$ 为取整值的那些。

**定理 12.1**（A：短形式；[来自 Lean]）. (a) 满足

$$
(12.3)\qquad \bigl\|\Theta_{1}(gp\varphi)\bigr\|_{\sigma}^{2}\le\exp\bigl(h_{\mathrm{main}}-m\cdot\mathrm{rem}+fa(\log b)^{4}\bigr)\quad\text{对所有 }g\in G\text{ 与所有 }\sigma
$$

的 $\varphi\in S_{\Z}$ 张成 $S$。(b) 对有限集 $T\subset G$，取自 $\bigcup_{g\in T}gp(S_{\Z})$ 的每个目标形式族，其指数至多 $|T|\cdot\dim S\cdot2fa(\log b)^{3}$。

**$h_{\mathrm{main}}-m\cdot\mathrm{rem}$ 从何而来.** 记 $E_{0}=fa(\log b)^{3}$，故 $E=E_{0}\log b$。这种界不可能对每个整源形式都成立：一个形式的大整数倍有很大的提升。故第一步是选择。

- **短源形式.** 存在张成 $S$ 的整源形式，其值在每个共轭处的平方长度至多 $e^{E_{0}}$。（在施加 $N$ 处条件之前，支撑在单个类上、多项式值有短基的形式即可做到；施加该条件至多把平方长度乘以 $4^{f}$。）下面的估计施于这些形式，这就是 (a) 中张成陈述的来源。由 (11.3)，提升是复合提升，即 theta 导数的一个组合。关于它证明三件事。

**(1) 大小.** 在每个共轭处，其平方长度之对数至多

$$
(12.4)\qquad mk\sum_{\sigma}s_{\infty}\bigl(\kappa(\sigma)\bigr)+m\sum_{\tau\in\Phi_{a}}s_{\infty}(a)-A_{0}a\log N+2E_{0},
$$

其中一个 $E_{0}$ 来自源形式、一个来自核的估计。$m$ 个提升中的每一个都在 $k$ 个闲置方向上微分到阶 $\kappa(\sigma)$、在 $\Phi_{a}$ 的各剩余类处微分到阶 $a$，而最后除以 $\bar\pi_{N}$ 在 $\Phi_{a}$ 的每个剩余类处节省 $a\log N$。该界来自第 7 节的高斯范数；类和中的项数是低阶误差。

**(2) 整除性.** 在 $K$ 中不分裂的素数 $p$ 处，复合提升被 $p^{\mathrm{gain}_{p}}$ 整除，只差一个有界的损失，其中

$$
(12.5)\qquad 2\sum_{p}\mathrm{gain}_{p}\log p=m\Bigl[\sum_{\tau\in\Phi_{a}}s_{\mathrm{fin}}(a,\tau)+k\sum_{\sigma}s_{\mathrm{fin}}\bigl(\kappa(\sigma),\sigma\bigr)\Bigr].
$$

$s_{\mathrm{fin}}$ 中的斜坡 $\bigl(y/p^{h}-\kappa(-p^{h}\tau)\bigr)_{+}$ 是 $p^{h}$ 的贡献，如第 6 节；在惰性 $p$ 处只出现奇 $h$。

**(3) 归一化.** 把映射乘以正有理数 $c_{B}=\prod_{p}p^{-\lfloor \mathrm{gain}_{p}-\mathrm{err}_{p}\rfloor}$，乘积跑遍 $K$ 中不分裂的小素数以及 $N$（此处增益为 $0$，故指数 $\ge0$），带误差允许量 $\mathrm{err}_{p}$。形式在 (b) 的指数范围内保持整性，且

$$
(12.6)\qquad \log c_{B}\le-\sum_{p}\mathrm{gain}_{p}\log p+E_{0}+b.
$$

(8.15) 中的因子 $|G|e_{0}g$ 至多耗 $x^{99}$。由于 $c_{B}$ 在平方长度中出现两次，用大小减去整除性即知：归一化提升的平方长度之对数至多 $x^{99}+4E_{0}+2b$ 加上

$$
(12.7)\qquad \underbrace{mk\sum_{\sigma}\Bigl(s_{\infty}(\kappa(\sigma))-s_{\mathrm{fin}}(\kappa(\sigma),\sigma)\Bigr)}_{h_{\mathrm{main}}}+m\sum_{\tau\in\Phi_{a}}\bigl(s_{\mathrm{main}}-s_{\mathrm{fin}}(a,\tau)\bigr)+A_{0}\bigl(m\,s_{\infty}(a)-s_{\mathrm{main}}-a\log N\bigr).
$$

中间一项由 (9.3) 等于 $-m\cdot\mathrm{rem}$。最后一项是误差，这由 $N$ 的选取保证：括号至多 $32a\log b$，故由 $A_{0}=f/\varphi(Q)$ 与 $\varphi(Q)\ge32$，该项至多 $fa\log b$。总之对大 $x$ 有

$$
(12.8)\qquad \log\bigl\|\Theta_{1}(gp\varphi)\bigr\|_{\sigma}^{2}\le h_{\mathrm{main}}-m\cdot\mathrm{rem}+x^{99}+4E_{0}+2b+fa\log b\le h_{\mathrm{main}}-m\cdot\mathrm{rem}+E,
$$

这就是 (a)。由 Stirling 公式与 (7.11)，

$$
\begin{aligned}
(12.9)&\qquad s_{\infty}(a)=a\left(\log a-1-\gamma+\operatorname{Re}\frac{L'}{L}(1,\chi_{d})+\log\frac{M\,\mathrm{rd}_{E}}{2\pi}\right)+O(\log a),\\
(12.10)&\qquad s_{\mathrm{main}}=a\left(\log a-\overline{\log\kappa}-1-\gamma+\operatorname{Re}\frac{L'}{L}(1,\chi_{d})\right),
\end{aligned}
$$

其中 $\overline{\log\kappa}=\frac1f\sum_{\sigma}\log\kappa(\sigma)$。项 $a\log a$、$-a$、$-\gamma a$ 与 $a\operatorname{Re}\frac{L'}{L}(1,\chi_{d})$ 彼此一致：这就是第 7 节预告的经周期的匹配。一个提升剩下的部分是 $a(\overline{\log\kappa}+G_{0})$，$G_{0}=\log(M\,\mathrm{rd}_{E}/2\pi)$，而 $N$ 的选取使

$$
(12.11)\qquad \log N=m\,\overline{\log\kappa}+(m-1)G_{0}-\frac{15}{2}\log b+O\bigl(\sqrt{\log b}\bigr),
$$

从而 $m\bigl(s_{\infty}(a)-s_{\mathrm{main}}\bigr)-a\log N=O(a\log b)$。素数 $N$ 不能再取大：源形式的个数按 $N^{kf}$ 增长，而定理 (B) 需要在固定范围内源形式与目标形式个数之比。故 $\log N$ 由 (A) 从下方、由 (B) 从上方夹定。在 Lean 中这个选择是单侧的，取值 (12.11) 之上约 $\sqrt{\log b}$ 宽的窗口内。

**整除性里装了什么.** 在 $K$ 中惰性的素数 $p$ 处，出发点是第 6 节的正规形式 (6.19)；$v_{p}(j!)$ 中的数字和损失与指数因子由局部估计控制。对 theta 函数之乘积，指数因子把 $\tau$ 与其配对点 $-p^{h}\tau$ 耦合，而求导方向被改变（以行列式为代价），使这些耦合以所需阶数消失。更详细地［来自 Lean］：

- **耦合从何而来.** 多变量 theta 函数是对 $p$ 进整向量 $u_{j}$（元素在 $E$ 中、构成单位分解）的乘积：

$$
(12.12)\qquad \prod_{j}\theta(\varpi\,u_{j}^{*}z)^{w_{j}},\qquad \sum_{j}w_{j}u_{j,i}(\tau)\overline{u_{j,i'}(\sigma)}=\delta_{\tau\sigma}\delta_{ii'},\qquad u_{j}^{*}z=\sum_{\tau,i}u_{j,i}(\tau)z_{\tau,i},
$$

其中 $u_{j}$ 只有有限多个、重数 $w_{j}$ 为正整数；每个 $u_{j}^{*}z$ 是变量的线性形式。在正规形式 (6.19) 中，指数相加为 $\frac{\varpi^{p+1}}{p}\sum_{j}w_{j}\Xi(u_{j}^{*}z)$。模 $p$ 时 $p^{h}$ 次幂的交叉项消失，而引理 6.1 把 $u(\tau)^{p^{h}}$ 变成 $u(-p^{h}\tau)$。配合单位分解，这给出

$$
(12.13)\qquad \sum_{j}w_{j}(u_{j}^{*}z)^{p^{h}}(u_{j}^{*}z)\equiv\sum_{\tau,i}z_{\tau,i}^{p^{h}}z_{-p^{h}\tau,i}\pmod p.
$$

故指数中次数为 $p^{h}+1$ 的项把 $\tau$ 处的变量与配对剩余类处的变量配对。指数中 $p$ 的倍数无妨，因为 $v_{p}(\varpi^{p+1})=(p+1)/(p^{2}-1)=1/(p-1)$ 恰是指数函数具有 $p$ 进整系数的阈值；它可以被 $W$ 吸收。

- **斜坡从何而来.** 在剩余类 $\tau\in\Phi_{a}$ 处，$a$ 次微分全在一个方向上。在配对点 $\tau'=-p^{h}\tau$ 处，约有 $\kappa(\tau')$ 组、每组 $k$ 次微分。两者之间的耦合可用两种方式消除：在 $\tau'$ 处的 $\kappa(\tau')$ 组上各用一次模 $p$ 的同余，代价是行列式赋值中各 $1$，共 $\kappa(\tau')$；或者在 $\tau$ 处的 $a$ 次微分上各用一次模 $p^{1/p^{h}}$ 的同余，代价各 $1/p^{h}$，共 $a/p^{h}$。（为何一组 $k$ 个方向的同余代价是 $1$ 而不是 $k$：对 $k$ 个整数的向量 $v$，用行运算模 $p$ 清除除一个最小赋值元素外的所有元素、再把它乘以 $p$，可找到行列式为 $p$ 的整矩阵 $U$，使 $Uv$ 的每个元素都被 $p$ 整除。对 $p=5$、$v=(2,3)$，$U=\begin{pmatrix}5&0\\1&1\end{pmatrix}$ 给出 $Uv=(10,5)$。）取较便宜的一种，代价为 $\min(a/p^{h},\kappa(\tau'))$，而增益 $a/p^{h}$ 减去该代价即

$$
(12.14)\qquad \frac{a}{p^{h}}-\min\left(\frac{a}{p^{h}},\kappa(-p^{h}\tau)\right)=\left(\frac{a}{p^{h}}-\kappa(-p^{h}\tau)\right)_{+},
$$

即斜坡。在 $\Phi_{a}$ 之外的两个剩余类之间，同样的选择代价为 $k\min\bigl(\kappa(\sigma)/p^{h},\kappa(\sigma')\bigr)$，$h_{\mathrm{main}}$ 中的因子 $k$ 由此而来。这解释了首项；实际的计数包含秩的位移与修正，它们被计入局部误差，而关于所有素数与耦合同时作选择则是局部估计的内容。

有三类素数需要更多处理。

- **例外素数**：惰性 $p\not\equiv\pm1\pmod m$，使得对某个 $\tau\in\Phi_{a}$ 与某个满足 $p^{h-1}<m$ 的奇 $h$ 有 $-p^{h}\tau\in\Phi_{a}$。对这些情形，增益用初等因子很小的 Hecke 算子修补。
- **分歧素数 $d$.** 由于 $d\equiv Q/2-1\pmod Q$，一个剩余类与其配对点 $-d^{h}\tau$ 永远不会落在同一类模 $Q$ 中，故它们绝不会同时属于 $\Phi_{a}$ 或同时属于 $\Phi_{b}$；这界定了 $d$ 处的修正。
- **素数 $N$ 单独处理.** 把一个整源模在每源维余长 $O(mfb)$ 处收紧，在所得到的子模上，复合提升在 $N$ 处赋值至少 $-2mfb$。提升的归一化清除剩余的分母。相应的指数对数损失（每源维）为 $O(mfb\log N)=O(fm^{2}b\log b)$。

模 $Q$ 的两个类 $\pm1$ 还有两处用途：例外素数不能把 $\Phi_{a}$ 的剩余类带到 $\Phi_{b}$ 中的类，故标为 Hecke 修补的剩余类避开 $\Phi_{b}$；而由于 $\Phi_{b}$ 落在单一类中，$\Phi_{b}$ 的剩余类在素数 $d$ 处没有配对点位于 $\Phi_{b}$。

## 13. 足够多的形式：定理 B

**定理 13.1**（B：足够多的形式；[来自 Lean]）. $D>0$，且存在 $T\subset G$ 满足

$$
(13.1)\qquad |T|\cdot\dim S\le 5D\log(1+2b^{2}),
$$

使得像 $gp(S)$（$g\in T$）共同张成一个维数至少 $(1-4/b^{2})D$ 的子空间。

证明是一个二阶矩论证，分四步。

**(1) 二阶矩.** 庞加莱映射 $P$（适当缩放后的 $P$）定义在全部源形式之空间 $S_{\mathrm{full}}$ 上。接上投影 $e_{0}$ 之后，它几乎是到目标形式中的等距，而其平移平均而言几乎正交：

$$
(13.2)\qquad \Bigl\|\sum_{g\in G}P^{*}gP\Bigr\|_{\mathrm{HS}}^{2}\le\left(1+\frac{9}{b^{4}}\right)(\dim S_{\mathrm{full}})^{2}\deg\cdot\mathrm{mass}(E,r),
$$

这里用 Hilbert–Schmidt 范数。把坏标号投影掉、再限制到分歧源形式 $S$，只损失可控的一小部分维数；这构成最终的 $4/b^{2}$ 的一部分。左端通过展开庞加莱级数计算；各项用反复的 Poisson 求和与局部 Bessel 函数求值，并证明除主项外都很小。

**(2) 维数.** 由 (8.20)，$D\le|G|\cdot\deg\cdot\mathrm{mass}(E,r)$。这用到了与同秩正定酉群的比较——在其好形式之间每个 Hecke 特征值系统的重数相同（一个简单的迹公式），以及质量作为类之加权计数的定义。

**(3) 不被计算的因子相消.** 相乘得

$$
(13.3)\qquad D\sum_{g\in G}\|P^{*}gP\|_{\mathrm{HS}}^{2}\le|G|\left(1+9b^{-4}\right)(\dim S_{\mathrm{full}})^{2},
$$

而因子 $\deg\cdot\mathrm{mass}$ 已相消。

**(4) 少数几个平移.** 由 Cauchy–Schwarz 不等式，这些平移会铺开：任何漏掉目标空间一定比例的子空间，都会被某个平移的像实质地遇到。机制只有一行：取 $A=\sum_{g}gPP^{*}g^{-1}$，对子空间 $W$ 有 $\sum_{g}\|\mathrm{pr}_{W}gP\|_{\mathrm{HS}}^{2}=\operatorname{tr}(\mathrm{pr}_{W}A)$，且 $\|A\|_{\mathrm{HS}}^{2}=|G|\sum_{g}\|P^{*}gP\|_{\mathrm{HS}}^{2}$。在整个源空间上贪心地选平移，每步至多把漏掉的比例乘以 $1-2\dim S_{\mathrm{full}}/(5D)$，当漏掉 $2/b^{2}$ 时停止；这给出 $|T|$ 的界。把 $|T|$ 个平移各自从 $S_{\mathrm{full}}$ 限制到分歧形式 $S$（相对余维至多 $b^{-8}$ 的子空间），至多再损失 $2/b^{2}$［来自 Lean］。平移个数约为 $\log b$ 乘以 $D/\dim S$；进入第 9 节指数界的是 $|T|\cdot\dim S$ 的界。

## 14. 整形式是长的：定理 C

第 9 节的定理 (C) 是下界，是“非零整数至少为 $1$”的类比。其证明把乘积公式与每个素数处选定的 twist 结合起来，并且对它上方的每个素理想分别进行。

**(1) 补全成基.** 用至多 $(4/b^{2})D$ 个辅助形式把 $y_{1},\dots,y_{n}$ 补全为目标空间的基。它们的未 twist 提升在每个共轭处平方长度至多 $\exp(2x_{1}^{2}b^{2})$，其 twist 提升在乘以一个受控非零数 $\gamma(\xi)$ 之后变为整。这个数的大小与代价都计入误差：由于 $D-n\le4D/b^{2}$ 且 $b$ 远大于 $x_{1}^{2}$，总量至多 $(D-n)(2x_{1}^{2}b^{2}+b)\le D(8x_{1}^{2}+4/b)$，远小于 $Db$。这就是为何该族必须填满目标空间除比例 $4/b^{2}$ 之外的全部。

**(2) 乘积公式.** 对这组基之未 twist 提升的格拉姆行列式施加乘积公式。差一个基自身的格拉姆行列式，它就是整条链的行列式

$$
(14.1)\qquad Z(\xi)=\det\bigl(\Theta_{\xi}^{*}\Theta_{\xi}\bigr)\quad\text{在 }\xi=1\text{ 处},
$$

如 (8.26)。在各共轭处其大小由余体积界定。在到 $\mathbb{Q}_{\ell}$ 代数闭包的嵌入 $\iota$ 处，其赋值可以在一个 twist 族中读取——取一个为 $\iota$ 选定、导子与 $\ell$ 互素的 twist $\xi_{\iota}$——因为指数假设对此类 twist 一致成立。于是下界归结为在乘积公式中界定比值 $Z(1)/Z(\xi_{\iota})$。在该比值中，链的（不被计算的）常数相消。

**(3) 从整条链到单步提升.** 链行列式之比，连同显式的交换因子，被表示为 $m$ 个关于辅助单步提升的比值：

$$
(14.2)\qquad \frac{Z(1)}{Z(\xi)}\ \longleftrightarrow\ \prod_{j=1}^{m}\frac{Z_{j}(1)}{Z_{j}(\xi^{j})},
$$

其中 $Z_{j}$ 是秩 $r$ 与 $r+t$ 的空间之间提升 $W_{j}\to V_{j}$ 在好形式上的行列式。这些是比较用的提升，不是链中相继的映射（第 8 节）。这依赖于一个 Siegel–Weil 型的交换恒等式：互补秩的酉群上两个 theta 积分相差一个因子 $c$，其 $|c|^{2}$ 等于一个常数乘以剩余域基数之幂与部分 L 值绝对值平方之幂的积。由提升与转置提升连接的空间网格中的路径，被一次一个方块、分 $m^{2}$ 步搬移。

**(4) 单个提升与 Hecke L 值.** 对每个辅助单步提升，比较算子给出恒等式 (8.27)：格拉姆行列式之比 $Z_{j}(1)/Z_{j}(\xi^{j})$ 等于比较行列式之比与 $E$ 的部分 Hecke L 值之比的乘积。比较行列式既需要大小的界、也需要分母的界。这里用到的范数公式是针对从 $U(1)$ 出发的辅助提升的；它们不是 $W_{j}$ 上一般特征形式的求值。Hecke 值出现在点 $1\le z\le t$ 处，特征权重在 $z$ 与 $4b$ 之间。所得估计回吐每个单步提升闲置方向的主量：定理 (C) 中的 $Dh$ 由此而来。

**(5) 分母.** 把整形式投影到提升上可能有分母。它们是同余数（比较 Hida [35]）：与提升正交、但在许多素数处有相同 Hecke 特征值的形式（伪提升）可能与提升同余。通过附着于这些形式的 Galois 表示，同余数被 Galois 上闭链群（Selmer 群）的大小界定。奇类由有限水平的欧拉系统论证界定（Stickelberger 定理与 Kolyvagin 方法；比较 [36, 37]；不使用 Iwasawa 理论主猜想）。正 twist 中的偶类无需一致界：Taylor 与 Wiles [34] 引入的那类辅助素数处的线性关系，以有界损失控制它们。未 twist 的情形用 $E$ 的类数，$\log h_{E}\le x^{30}$。

**(6) twist 的选取.** 对每个素数 $\ell$ 与每个到 $\mathbb{Q}_{\ell}$ 代数闭包的嵌入 $\iota$，存在一族导子与 $\ell$ 互素的 $m$ 重 twist，其分母很小、其 L 值之比的高度至多 $x_{1}$。该 twist 可以依赖 $\iota$。乘积公式所施于的那个行列式保持不变；随位改变的只是用以估计单个局部赋值的辅助 twist 行列式。一个提升的代价有两个主要部分。按每个目标维计，比较算子的阿基米德大小为 $O\bigl(fmb(\log b)^{2}\bigr)$，而分母（由素数处的局部亏量支配）耗费 $O(fmb\log b)$。沿整条链，这些界为 $O\bigl(fm^{2}b(\log b)^{2}\bigr)$ 与 $O(fm^{2}b\log b)$，而允许量分别为 $fa(\log b)^{4}$ 与 $fa(\log b)^{3}$ 量级。由于 $a=xb$，在 $m\asymp\sqrt{x}$ 时两者都以对数余量成立，这解释了第 10 节所选的尺度。这一步的输入是证明中最深的部分：附着于酉群上自同构形式的 Galois 表示（[32, 33]；在 Lean 中通过 Shimura 簇与 $p$ 进 Hodge 理论构造，形式较弱但已足够：在至多若干素数处、达到任意指定 $\ell$ 进精度的 Frobenius 与 Hecke 多项式之相容性）、类域论，以及分圆域上的欧拉系统。

## 15. Dirichlet L 函数

**定理 15.1**（[来自 Lean；此处勾勒归约]）. 设 $\chi$ 是模 $q_{\chi}\ge1$ 的 Dirichlet 特征。则 $L(s,\chi)$ 在 $\operatorname{Re}s>\tfrac12$ 内无零点（对主 $\chi$，$s=1$ 是极点）。

论证相同，只作三处替换。(1) 把 $Q$ 换成 $Q'=Qq_{\chi}$，把类 $Q/2-1$ 换成 $Q'/2-1$。该类中的素数 $d$ 仍 $\equiv 7\pmod 8$、与 $Q'$ 互素，且模每个整除 $Q'$ 的奇素数有 $d\equiv -1$，故整除 $Q'$ 的每个素数都在 $K$ 中分裂，如 (6.9) 所要求。(2) 把 $\varphi(Q)$ 换成 $\varphi(Q')$。第 2–3 节的和式跑遍模 $Q'$ 的特征，其中有 $\chi$ 所诱导的模 $Q'$ 特征 $\chi_{\mathrm{ind}}$。(3) 最后用 $L(s,\chi_{\mathrm{ind}})=L(s,\chi)\prod_{p\mid Q'}(1-\chi(p)p^{-s})$ 取代主特征的那个公式。对非主 $\chi$，点 $s=1$ 就是 Dirichlet 定理。

其余一切不变：主不等式 (M) 对 $Q$ 的每个正倍数（取代 $Q$）都被证明，而单侧界中的常数变为 $128\varphi(Q')+18$。

## 什么是经典的，什么是新的

解析归约（第 1–4 步）在工具上是经典的：Landau 引理、Laplace 变换显式的极点结构，以及用 theta 级数与 Pólya–Vinogradov 不等式证明的零点密度估计。局部算术的机制（第 6 步，以及第 7 步中的周期）也是经典的：格 $\mathcal{O}_{K}$、函数 $\wp$、复乘、Deuring 在惰性素数处的超奇异约化，以及 Chowla–Selberg 公式。证明所需、在多变量下一致且带显式损失的估计不是经典定理；它是形式化开发的成果。切比雪夫原理（第 5 步）来自 1850 年。

新的是那个整体对象及其下界：酉群上代数模形式的格拉姆行列式，由迭代 theta 提升构造；以及定理 C——它用相对于同一主项的下界取代“非零整数至少为 $1$”，所用工具是 twist、Hecke L 值、欧拉系统，以及附着于酉群上自同构形式的 Galois 表示。该证明能否被简化——例如改用二次型的经典 theta 级数，或给出定理 C 更透明的证明——仍是未决问题。

## 附录 A. 算例

本附录在第 8 节构造的三个小模型上把每个要素都写出来：具有复乘的函数的导数、高斯范数、一个格拉姆行列式及其大小与因式分解、格的类、类和，以及一条提升链。所有数字都是［已计算］：代数算术是精确的，对数用数值计算。这些模型不是证明中的对象。它们只用一个复变量，而证明用 $f\ge3840$ 个；它们没有庞加莱级数、没有目标形式、没有 twist；其中也没有任何东西对应定理 C。它们展示的是上界一侧的记账：大小、整除性与周期如何比较，以及不受控的余因子位于何处。

### A.1. 单个向量：大小对素数和

取第 6 节的双纽线正弦，$A_{n}=\mathrm{sl}^{(n)}(0)$，以及单向量 $c_{n}z^{n}$，$c_{n}=A_{n}/n!$。在高斯范数下其平方长度为 $A_{n}^{2}/n!$。置

$$
(A.1)\qquad \mathrm{size}(n)=\log\frac{A_{n}^{2}}{n!},\qquad \mathrm{ramp}(n)=\sum_{k\ge1}\lambda(k)\left(\frac{n}{k}-1\right)_{+},\qquad \lambda(k)=\Lambda(k)\bigl(1-\chi_{4}(k)\bigr),
$$

其中 $\chi_{4}$ 是模 $4$ 的特征。故 $\lambda(k)$ 在 $p\equiv 3\pmod 4$ 的素数的奇次幂处为 $2\log p$、在 $2$ 的幂处为 $\log2$、其余处为 $0$；$\mathrm{ramp}(n)$ 是权为 $1$ 的斜坡 (5.4) 之和。A.1 与 A.2 中，$n$ 与 $a$ 都跑遍模 $4$ 余 $1$ 的正整数，因为否则 $A_{n}=0$。注意 $A_{n}^{2}/n!$ 不是整数。我们把它的分子 $A_{n}^{2}$ 的大小与由其整除性（由 $\mathrm{ramp}(n)$ 计数）相比较；这不是对 $A_{n}^{2}/n!$ 作因式分解，后者的分母自有其素因子。两个经典事实：

$$
\begin{aligned}
(A.2)&\qquad \mathrm{ramp}(n)=n\log n+n\left(\frac{L'}{L}(1,\chi_{4})-\gamma-1\right)+o(n),\\
(A.3)&\qquad \mathrm{size}(n)=n\log n+n\left(\frac{L'}{L}(1,\chi_{4})-\gamma-1+2\log\frac{2}{\pi}\right)+\frac12\log n+O(1).
\end{aligned}
$$

第一式由分部求和、从 $\sum_{k\le y}\lambda(k)/k=\log y-\gamma+\frac{L'}{L}(1,\chi_{4})+o(1)$ 与 $\sum_{k\le y}\lambda(k)\sim y$ 得出 [6]。至于第二式，$\mathrm{sl}$ 的最近极点在四点 $(\pm1\pm i)\varpi/2$，距离 $R=\varpi/\sqrt2$，其中 $\varpi=\Gamma(\tfrac14)^{2}/(2\sqrt{2\pi})=2.62205\ldots$；故 $|A_{n}|/n!$ 为 $R^{-n}$ 相差一个有界因子，$\mathrm{size}(n)=\log n!-2n\log R+O(1)$。对 $\Q(i)$ 的特征 $\chi_{4}$，Lerch 公式 (7.9) 与函数方程给出

$$
(A.4)\qquad \frac{L'}{L}(1,\chi_{4})=\gamma+2\log2+3\log\pi-4\log\Gamma\!\left(\tfrac14\right)=0.245609\ldots,
$$

因而 $-2\log R=\frac{L'}{L}(1,\chi_{4})-\gamma+2\log\frac{2}{\pi}$。于是素数和式的超越常数被格的周期再现，且

$$
(A.5)\qquad \mathrm{size}(n)-\mathrm{ramp}(n)=2n\log\frac{2}{\pi}+o(n).
$$

剩下的项是一个几何因子 $(2/\pi)^{2n}$。所以 $n\log n$ 项一致，常数 $\frac{L'}{L}(1,\chi)-\gamma-1$ 经周期而一致。这解释了大小估计中依赖周期的常数。它只是关于大小的陈述：它不给出有理数 $A_{n}^{2}/n!$ 之整除性与大小之间的不等式，而因子 $(2/\pi)^{2n}$ 也不能简单缩放掉，因为 $(\pi/2)^{n}A_{n}$ 不再是代数数。在证明中，整归一化以及定理 A、C 中对分母的控制补齐了所缺的东西。

| $n$ | $\mathrm{size}(n)$ | $\mathrm{ramp}(n)$ | $2n\log(2/\pi)$ | $\mathrm{size}-\mathrm{ramp}-2n\log(2/\pi)$ |
|---:|---:|---:|---:|---:|
| 101 | 245.18 | 333.26 | −91.22 | 3.14 |
| 201 | 621.88 | 798.85 | −181.54 | 4.57 |
| 501 | 2000.46 | 2446.69 | −452.49 | 6.26 |
| 1001 | 4684.57 | 5584.78 | −904.07 | 3.86 |
| 2001 | 10744.89 | 12547.71 | −1807.23 | 4.41 |

在 $n=2001$ 处，数 $10745$、$12548$ 与 $-1807$ 合起来得 $4.4$。剩下的是 $\tfrac12\log n$ 加一个常数，减去素数和式的误差项 (A.2)。它并不随 $n$ 增大而有界：它在该误差项的尺度上波动（对 $n\le10^{8}$，其绝对值始终小于 $0.17\sqrt{n}$）；对它的单侧界就是对 $p\equiv 3\pmod 4$ 的素数上的一个和式之误差的界。这就是证明之主不等式的形状。

**实际存在的整除性.** 对 $n=2001$，每个 $p\equiv 3\pmod 4$ 的素数在 $A_{n}$ 中的指数恰为 $\lfloor np/(p^{2}-1)\rfloor$，且 $v_{2}(A_{n})=(n-1)/2$。计两次，它们贡献 $12376.59+1386.29=13762.88$，大于 $\mathrm{ramp}(n)=12547.71$：取整在每个素数处只舍入一次，而斜坡是一致可保证的量。

**余因子.** 写 $A_{n}^{2}=P_{n}C_{n}^{2}$，其中 $P_{n}$ 是由 $2$ 与 $p\equiv 3\pmod 4$ 的素数构成的部分，$C_{n}$ 是其余部分。对 $n=2001$，

$$
(A.6)\qquad \log A_{n}^{2}=23959.01,\quad \log P_{n}=13762.88,\quad \log C_{n}^{2}=10196.13,\quad \log n!=13214.13.
$$

$6000$ 以下没有 $p\equiv 1\pmod 4$ 的素数整除 $C_{n}$；它是大素数的乘积。$A_{n}$ 是非零整数只给出 $C_{n}\ge1$，从而 $\log A_{n}^{2}\ge\log P_{n}$：一个 $23959$ 与 $13763$ 之间的不等式，差了近一倍。比较 (A.5) 之所以精确，是因为 $\log C_{n}^{2}$ 与 $\log n!$ 在尺度 $n\log n$ 上一致（此处 $10196$ 对 $13214$），而整数论证给不出 $C_{n}$ 那样强的下界。这就是不受控的余因子。

### A.2. 一个 $8\times8$ 格拉姆行列式

现在取八个向量。固定 $a\equiv 1\pmod 4$ 与次数 $n_{j}=a+4j$（$0\le j\le7$）。令 $v_{i}$ 为 $\mathrm{sl}^{(4i)}$（$0\le i\le7$）之 Taylor 级数在这些次数上的部分：

$$
(A.7)\qquad v_{i}(z)=\sum_{j=0}^{7}A_{a+4i+4j}\frac{z^{n_{j}}}{n_{j}!},\qquad \langle v_{i},v_{i'}\rangle=\sum_{j=0}^{7}\frac{A_{a+4i+4j}A_{a+4i'+4j}}{n_{j}!},
$$

因为 $\|z^{n}/n!\|^{2}=1/n!$。令 $X=(A_{a+4i+4j})_{0\le i,j\le7}$，格拉姆行列式为

$$
(A.8)\qquad H=\det\bigl(\langle v_{i},v_{i'}\rangle\bigr)=\frac{(\det X)^{2}}{\prod_{j}n_{j}!},
$$

一个正有理数。其整除性如下保证。每个元素 $A_{n}$ 对 $p\equiv 3\pmod 4$ 都被 $p^{e_{p}(n)}$ 整除，$e_{p}(n)=\lfloor np/(p^{2}-1)\rfloor$。展开行列式得

$$
(A.9)\qquad v_{p}(\det X)\ge g_{p}:=\min_{\sigma}\sum_{j=0}^{7}e_{p}\bigl(a+4j+4\sigma(j)\bigr),
$$

最小值跑遍 $\{0,\dots,7\}$ 的全部置换 $\sigma$。对 $a=5$ 一切都可印出：

$$
\begin{aligned}
(A.10)&\qquad \det X=2^{216}\,3^{109}\,5^{51}\,7^{31}\,11^{17}\,13^{14}\,17^{8}\,19^{7}\,23^{5}\,29^{2}\,31,\\
(A.11)&\qquad H=2^{301}\,3^{155}\,5^{72}\,7^{44}\,11^{24}\,13^{20}\,17^{11}\,19^{10}\,23^{7}\,29^{2}\,31.
\end{aligned}
$$

保证的指数 (A.9) 为 $g_{3}=92,\ g_{7}=31,\ g_{11}=17,\ g_{19}=7,\ g_{23}=5,\ g_{31}=1$：除 $3$ 之外每个素数处都恰好取到。对 $a=5$，$\det X$ 只有小素因子，这是椭圆函数 Taylor 系数之 Hankel 行列式的本性——它们有封闭形式（比较 Frobenius 与 Stickelberger [25]、Milne [26]）；我们并未由这些公式导出本例，而对 $a=101$ 与 $a=501$ 大素数确实出现。$\log H$ 的预算，对三个 $a$ 值：

| | $a=5$ | $a=101$ | $a=501$ |
|---|---:|---:|---:|
| $\log H$ | 782.0 | 3229.2 | 17684.2 |
| Hadamard 界 $\sum_{i}\log\|v_{i}\|^{2}$ | 1070.7 | 3715.7 | 18396.8 |
| $\log(\det X)^{2}=\log H+\sum_{j}\log n_{j}!$ | 1115.3 | 6703.8 | 39323.1 |
| $p\equiv 3\ (4)$，保证值 $2\sum_{p}g_{p}\log p$ | 483.8 | 3255.8 | 20223.1 |
| $p\equiv 3\ (4)$，$p<3000$，实际值 | 521.1 | 3304.7 | 20266.6 |
| 素数 $2$ | 299.4 | 831.8 | 3049.8 |
| $p\equiv 1\ (4)$，$p<3000$ | 294.8 | 330.2 | 330.2 |
| 其余（$3000$ 以上的素数，两类） | 0.0 | 2237.2 | 15676.5 |
| $\sum_{j}\log n_{j}!$ | 333.3 | 3474.6 | 21638.9 |

可以读出四件事。

- Hadamard 不等式有余地地成立：八个向量远非正交。
- 保证的整除性 (A.9) 在这些素数处几乎就是全部整除性。
- 在 $(\det X)^{2}$ 中，$p\equiv 3\pmod 4$ 的素数承担 $47\%$、$49\%$、$52\%$：约一半，与单个导数相同。取行列式并不改变这一份额。
- 高斯权重除以 $\prod_{j}n_{j}!$，在大小上约占另一半。故 $\log H$ 与分子 $(\det X)^{2}$ 的整除性相当：$782$ 对 $521$，$3229$ 对 $3305$，$17684$ 对 $20267$。差值比主项低阶。如 A.1，这比较的是大小；阶乘同时也是 $H$ 的分母。

### A.3. 三个类：$K=\Q(\sqrt{-23})$

域 $\Q(\sqrt{-23})$ 的类数为 $3$。其类是形式 $x^{2}+xy+6y^{2}$ 与 $2x^{2}\pm xy+3y^{2}$ 的类，格为 $[1,\tau_{c}]$，$\tau_{c}=(-b_{c}+\sqrt{-23})/(2a_{c})$，$(a_{c},b_{c})=(1,1),(2,1),(2,-1)$。三个 $j$-不变量是

$$
(A.12)\qquad X^{3}+3491750X^{2}-5151296875X+12771880859375
$$

的根。其中一个生成三次域 $\Q(\alpha)$，$\alpha^{3}=\alpha+1$，该域的三个嵌入给出三个 $j$-不变量。嵌入 $\alpha\mapsto1.3247$、$\alpha\mapsto-0.6624\pm0.5623i$ 分别对应三个类，实的那一个对应主类。曲线

$$
(A.13)\qquad y^{2}=x^{3}+Ax+B,\quad A=-1747440\alpha^{2}-2315520\alpha-1321920,\quad B=1837866240\alpha^{2}+2434707072\alpha+1387435392,
$$

具有 $K$ 之整数环的复乘，其判别式的范数为 $-2^{7}23^{3}36233$，故除可能的 $2,3,23$ 之外在每个素数处有良好约化（事实上只在 $2$ 与 $23$ 上方的素数处坏）；素数 $2$ 与 $3$ 在 $K$ 中分裂。它的三个共轭就是三个格，各按自己的周期缩放。令 $t=-x/y=-2\wp/\wp'$，并

$$
(A.14)\qquad \tau_{n}=t^{(n)}(0)\in\Q(\alpha),\qquad \tau_{n}(c)=\tau_{n}\text{ 在类 }c\text{ 处的值}.
$$

例如 $\tau_{5}=83877120\alpha^{2}+111144960\alpha+63452160$，范数为 $2^{24}3^{12}\cdot5^{3}\cdot11\cdot17\cdot23$，在主类处的值为 $3.58\cdot10^{8}$，在另外两类处为 $(1.14\pm0.18i)\cdot10^{5}$。

**整除性.** 惰性素数是 $5,7,11,17,19,37,\dots$。每个在 $\Q(\alpha)$ 中分解为两个素理想。在 $1\le n\le121$（$n$ 奇，$n\ne3$）的 $60$ 个非零导数 $\tau_{n}$ 中，两个素理想都至少整除 $\tau_{n}$ 达 $\lfloor np/(p^{2}-1)\rfloor$ 次，而对 $p=5,7,11,17,19,37$，两个指数中较小者等于该数的情形分别有 $50,56,59,60,60,60$ 个。该界不必在两个素理想处都取到：对 $p=11$、$n=97$，两个指数是 $9$ 与 $8$。在分裂素数 $13,29,31$ 处指数从不超过 $1$。

**大小对素数和.** 对三个类取大小的平均：

$$
(A.15)\qquad S(n)=\frac13\sum_{c}\log\frac{|\tau_{n}(c)|^{2}}{n!},\qquad \mathrm{ramp}(n)=\sum_{k}\Lambda(k)\bigl(1-\chi_{23}(k)\bigr)\left(\frac{n}{k}-1\right)_{+}.
$$

此处及以下 $n$ 为奇数且 $n\ne3$，因为否则 $\tau_{n}=0$。$t$ 距 $0$ 最近的极点在最短周期之半处，故 $S(n)=\log n!-2\bigl(\sum_{c}n\log(|\omega_{c}|/2)\bigr)+O(1)$，其中 $h=3$ 是类数、$\omega_{c}$ 是第 $c$ 个格的最短周期。周期由 $\Delta=(2\pi)^{12}\eta(\tau_{c})^{24}\omega_{c}^{-12}$ 给出，$\eta$ 为 Dedekind eta 函数；把 Kronecker 极限公式 [19] 对类求和、与 $\zeta_{K}=\zeta\cdot L(\cdot,\chi_{d})$ 结合，形式为

$$
(A.16)\qquad \frac{L'}{L}(1,\chi_{d})=\gamma-\log2-\frac12\log d-\frac{2}{h}\sum_{c}\log\left(\sqrt{y_{c}}\,|\eta(\tau_{c})|^{2}\right),\qquad y_{c}=\operatorname{Im}\tau_{c},
$$

（等价于第 7 节的 Chowla–Selberg 公式；$d=4$ 时即 (A.4)）它用 $\frac{L'}{L}(1,\chi_{d})$ 表出 $\log|\eta(\tau_{c})|^{2}$ 的平均。结果是

$$
(A.17)\qquad S(n)-\mathrm{ramp}(n)=nE+o(n),
$$

$$
(A.18)\qquad E=\log2-2\log\pi+\frac12\log23+\frac13\sum_{c}\log y_{c}+\frac{1}{18}\log|N\Delta|=5.8763\ldots,
$$

其中 $|N\Delta|=2^{7}23^{3}36233$。常数 $\frac{L'}{L}(1,\chi_{23})-\gamma-1=-1.99934$ 又一次相消，而 $E$ 是由模型尺度固定的初等常数。

| $n$ | $S(n)$ | $\mathrm{ramp}(n)$ | $nE$ | $S-\mathrm{ramp}-nE$ |
|---:|---:|---:|---:|---:|
| 25 | 173.82 | 33.79 | 146.91 | −6.87 |
| 49 | 377.43 | 95.15 | 287.94 | −5.65 |
| 73 | 593.18 | 167.36 | 428.97 | −3.15 |
| 97 | 816.91 | 248.34 | 570.00 | −1.43 |
| 121 | 1046.62 | 339.48 | 711.04 | −3.90 |

于是三个格的周期、对类取平均后，再现了在 $\Q(\sqrt{-23})$ 中惰性素数上的和式之常数。这就是类数大于一时的第 7 步。

### A.4. 类和与一条提升链

此时一个形式是三个类 $c\in\Z/3$ 上的函数，取多项式值。阶为 $n$ 的提升是带矩阵

$$
(A.19)\qquad M_{n}=\left(\tfrac12\,\tau_{n}(c-b)\right)_{c,b\in\Z/3}
$$

的类和，其中 $\tfrac12=1/|\mathrm{Aut}|$（单位 $\pm1$），$c-b$ 是从格 $b$ 到格 $c$ 的映射之格的类。取九个源形式 $\varphi_{b,i}$，$b\in\Z/3$，$i\in\{0,1,2\}$：支撑在类 $b$ 上、取值为 $w^{2i}$ 的形式。第一次提升用源多项式微分 $t$，保留次数 $n_{1}\in\{25,27,29\}$：

$$
(A.20)\qquad v^{(1)}_{b,i}(c)(z_{1})=\frac12\sum_{n_{1}}\tau_{n_{1}+2i}(c-b)\frac{z_{1}^{n_{1}}}{n_{1}!}.
$$

每一次进一步的提升带来一个新变量 $z_{l}$，保留次数 $n_{l}\in\{25,27\}$：

$$
(A.21)\qquad v^{(m)}_{b,i}(c)(z_{1},\dots,z_{m})=\sum_{c_{1},\dots,c_{m-1}}\ \sum_{n_{1},\dots,n_{m}}\frac{\tau_{n_{1}+2i}(c_{1}-b)}{2}\prod_{l=2}^{m}\frac{\tau_{n_{l}}(c_{l}-c_{l-1})}{2}\prod_{l=1}^{m}\frac{z_{l}^{n_{l}}}{n_{l}!},\qquad c_{m}=c.
$$

故 $v^{(m)}$ 的每个坐标都是沿类链 $b\to c_{1}\to\cdots\to c_{m}$ 的有限和，其项是 CM 导数之积，如第 8 节。内积是 $\langle v,w\rangle=\sum_{c}\tfrac12\langle v(c),w(c)\rangle$（用高斯范数），而 $H_{m}$ 是 $v^{(m)}_{b,i}$ 的 $9\times9$ 格拉姆行列式。矩阵 $M_{n}$ 是循环矩阵，故彼此交换、也与各自的伴随交换。置

$$
(A.22)\qquad \Pi=\frac{M_{25}^{*}M_{25}}{25!}+\frac{M_{27}^{*}M_{27}}{27!}.
$$

对每个新变量的次数求和，把类上的恒等替换为 $\Pi$，在第一次之后的每次提升各一次，而第一次提升的九个向量构成方阵。故

$$
(A.23)\qquad H_{m}=H_{1}\,(\det\Pi)^{3(m-1)}.
$$

$H_{m}$ 是正有理数：类的循环移位与复共轭（它们生成三个共轭域的全部对称）都固定 $\det\Pi$ 与 $H_{1}$。

| | $m=1$ | $m=2$ | $m=3$ |
|---|---:|---:|---:|
| 向量个数 | 9 | 9 | 9 |
| 所在空间的维数 | 9 | 18 | 36 |
| $\log H_{m}$ | 2546.10 | 4872.23 | 7198.37 |
| Hadamard 界 | 2776.09 | 5102.23 | 7428.36 |
| $v_{5}(H_{m})$：实际（保证） | 48（42） | 84（78） | 120（114） |
| $v_{7}(H_{m})$ | 38（30） | 71（57） | 104（84） |
| $v_{11}(H_{m})$ | 18（18） | 36（36） | 54（54） |
| $v_{17}(H_{m})$，$v_{19}(H_{m})$ | 9（9） | 18（18） | 27（27） |

保证的指数取自如 (A.9) 的元素，减去 $p$ 在高斯权重之阶乘中的指数。表格显示：

- **每个提升带来相同的增量.** 由 (A.23)，$\log H_{m}$ 每步增加 $3\log\det\Pi=2326.14$，而 $5,7,11,17,19$ 的指数每步增加 $36,33,18,9,9$。这演示了第 10 步的重复整除增益：每个提升再贡献一次惰性素数整除性。本模型中初始因子只付一次；模型不展示证明中累积的代价（其界关于 $m$ 是二次的）。这种精确性是本模型的特征——九个向量构成一个完整的轨道；在证明中，相应的增益与误差正是定理 A–C 的内容。
- **向量只填满其空间的一小部分.** 在 $m=3$ 时九个向量位于 $36$ 维空间中；格拉姆矩阵仍是 $9\times9$ 的，只有内积进入。
- **Hadamard 界比 $\log H_{m}$ 大 $230.0$**（每个 $m$ 都是；这是一项数值观察，(A.23) 并不蕴含它）。
- **模型未展示的.** 在这些小阶数上，(A.17) 的尺度项 $nE$ 占主导，而类和由主类支配——主类处 $\tau_{n}$ 大得多——而不是由类上的平均支配。故此处惰性素数只占 $\log H_{m}$ 的一小部分。主项的匹配需要大的阶数，如 A.1 与 A.3，以及证明中的归一化。

### A.5. 证明如何处理余因子

在 A.1 与 A.2 中，数分解为（惰性素数）$\times$（余因子），而余因子约占对数的一半。余因子是非零整数只给出它至少为 $1$，远不足以平衡大小所需的下界。证明并不试图界定单个余因子，而是如下进行（第 9、10 节）。

- 它用高斯范数度量向量，使一个向量的大小与其两倍整除性有相同的主项，如 (A.5) 与 (A.17)。每个向量在除去被保证的整除性之后剩下一个量 $h$：巨大，且不被计算。
- 定理 A 在每个共轭处从上方界定每个向量：其对数平方长度至多 $h-m\cdot\mathrm{rem}+E$。素数和式的误差 $\mathrm{rem}$ 在此进入，即斜坡所保证的整除性与其平均值之差。配合 Hadamard 不等式，这给出余体积界 $c\le n(h-m\cdot\mathrm{rem}+E)$。
- 定理 C 是下界：对几乎填满 $D$ 维目标空间、余体积至多 $c$、分母由指数 $\delta$ 控制的族，它给出 $D(h-3E)\le c+2\delta$。这就取代了“余因子至少为 $1$”。它是证明的困难部分，而控制 $\delta$ 是其困难输入之一。
- 合并：$D(h-3E)\le n(h-m\cdot\mathrm{rem}+E)+2\delta$。由于 $n\le D$ 且 $h\ge0$，含 $h$ 的项消失，只剩 $m\cdot\mathrm{rem}$ 的界。余因子从不被计算：它被同一量从双侧界定。

## 参考文献

[1] L. Alpöge, announcement of a Lean proof of RH and Dirichlet GRH, 20 November 2026, https://alpo.ge/remark.pdf.

[2] F. A. Behrend, On sets of integers which contain no three terms in arithmetical progression, Proc. Nat. Acad. Sci. U.S.A. 32 (1946), 331–332.

[3] A. Borel, Some finiteness properties of adele groups over number fields, Publ. Math. IHÉS 16 (1963), 5–30.

[4] A. Selberg, S. Chowla, On Epstein's zeta-function, J. reine angew. Math. 227 (1967), 86–110.

[5] M. Lerch, Další studie v oboru Malmsténovských řad, Rozpravy České Akad., Třída II, 3 (1894), no. 28, 1–61.

[6] H. Davenport, Multiplicative Number Theory, 3rd ed., revised by H. L. Montgomery, Graduate Texts in Mathematics 74, Springer, 2000.

[7] M. O. Rubinstein, The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function, Hexagon 2611.00832, version 1, 23 November 2026, https://hexagonmath.org/2611.00832v1.

[8] W. T. Gan, J. P. Hanke, J.-K. Yu, On an exact mass formula of Shimura, Duke Math. J. 107 (2001), 103–133.

[9] R. Jacobowitz, Hermitian forms over local fields, Amer. J. Math. 84 (1962), 441–465.

[10] G. Shimura, Arithmetic of unitary groups, Ann. of Math. 79 (1964), 369–409.

[11] D. R. Heath-Brown, A mean value estimate for real character sums, Acta Arith. 72 (1995), 235–275.

[12] M. Jutila, On mean values of Dirichlet polynomials with real characters, Acta Arith. 27 (1975), 191–198.

[13] A. Hurwitz, Über die Entwicklungskoeffizienten der lemniskatischen Funktionen, Math. Ann. 51 (1899), 196–226.

[14] J. A. Green, The characters of the finite general linear groups, Trans. Amer. Math. Soc. 80 (1955), 402–447.

[15] B. H. Gross, Algebraic modular forms, Israel J. Math. 113 (1999), 61–93.

[16] W. T. Gan, Y. Qiu, S. Takeda, The regularized Siegel–Weil formula (the second term identity) and the Rallis inner product formula, Invent. Math. 198 (2014), 739–831.

[17] S. S. Kudla, Seesaw dual reductive pairs, in Automorphic Forms of Several Variables (Katata, 1983), Progr. Math. 46, Birkhäuser, 1984, 244–268.

[18] S. Rallis, Injectivity properties of liftings associated to Weil representations, Compositio Math. 52 (1984), 139–169.

[19] C. L. Siegel, Lectures on Advanced Analytic Number Theory, Tata Institute Lectures on Mathematics 23, Bombay, 1961 (Chapter I, §1, Theorem 1).

[20] C. L. Siegel, Über die analytische Theorie der quadratischen Formen, Ann. of Math. 36 (1935), 527–606.

[21] A. Weil, Sur la formule de Siegel dans la théorie des groupes classiques, Acta Math. 113 (1965), 1–87.

[22] E. Landau, Über einen Satz von Tschebyschef, Math. Ann. 61 (1905), 527–550.

[23] P. Erdős, Beweis eines Satzes von Tschebyschef, Acta Litt. Sci. Szeged 5 (1932), 194–198.

[24] V. Bargmann, On a Hilbert space of analytic functions and an associated integral transform, Part I, Comm. Pure Appl. Math. 14 (1961), 187–214.

[25] G. Frobenius, L. Stickelberger, Über die Addition und Multiplication der elliptischen Functionen, J. reine angew. Math. 88 (1880), 146–184.

[26] S. C. Milne, Hankel determinants of Eisenstein series, in Symbolic Computation, Number Theory, Special Functions, Physics and Combinatorics, Dev. Math. 4, Kluwer, 2001, 171–188.

[27] A. Shapira, Behrend-type constructions for sets of linear equations, Acta Arith. 122 (2006), 17–33.

[28] S. Rallis, L-functions and the Oscillator Representation, Lecture Notes in Math. 1245, Springer, 1987.

[29] S. S. Kudla, S. Rallis, A regularized Siegel–Weil formula: the first term identity, Ann. of Math. 140 (1994), 1–80.

[30] A. Weil, Sur certains groupes d'opérateurs unitaires, Acta Math. 111 (1964), 143–211.

[31] G. Shimura, Theta functions with complex multiplication, Duke Math. J. 43 (1976), 673–696.

[32] S. W. Shin, Galois representations arising from some compact Shimura varieties, Ann. of Math. 173 (2011), 1645–1741.

[33] G. Chenevier, M. Harris, Construction of automorphic Galois representations, II, Camb. J. Math. 1 (2013), 53–73.

[34] R. Taylor, A. Wiles, Ring-theoretic properties of certain Hecke algebras, Ann. of Math. 141 (1995), 553–572.

[35] H. Hida, Congruence of cusp forms and special values of their zeta functions, Invent. Math. 63 (1981), 225–261.

[36] K. Rubin, Euler Systems, Ann. of Math. Stud. 147, Princeton Univ. Press, 2000.

[37] J. Coates, W. Sinnott, An analogue of Stickelberger's theorem for the higher K-groups, Invent. Math. 24 (1974), 149–161.

[38] H. L. Montgomery, R. C. Vaughan, Multiplicative Number Theory I, Cambridge, 2007.

[39] L. Sernau et al., shortened Lean proof of RH and Dirichlet GRH, https://github.com/lsernau/grh-lean, November 2026.

[40] J. H. Silverman, The Arithmetic of Elliptic Curves, 2nd ed., Springer, 2009.

[41] A. Sutherland, verification records, https://math.mit.edu/~drew/grh/ and https://math.mit.edu/~drew/shortgrh/.
