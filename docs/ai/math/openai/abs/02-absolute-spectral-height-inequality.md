---
title: §2　绝对谱高度不等式
sidebar_position: 2
tags: [AI数学, OpenAI, 张量几何, 高度不等式, 射影直线, 全译]
---

# §2　绝对谱高度不等式

> **第一部分　高度不等式**

## 2.1　数据与陈述

我们把射影直线的代数点与有理线在有限位处作比较。被检验的点称为*标记*，检验的阶二者都可随一个正实频率变化。在 $p$ 之上的位处，乘以 $p$ 的轨道中的所有频率检验同一输入。定理 2.1 用射影高度与两个显式二次型界定合并的局部增益。

**高度与旗。**
设 $E/\Q$ 为次数 $e$ 的有限 Galois 扩张。指标 $v$ 遍历有限位，其中
 
$$
n_v=[E_v:\Q_p]/e,\qquad \nu_v=-\log|\cdot|_v,\qquad
 \nu_v(p)=\log p,\qquad \nu_v(0)=+\infty \qquad(v\mid p).
$$

固定 $L\in\operatorname{SL}_2(\R)$。对非零行 $x\in E^2$ 置
 
$$
h(x)=h([x])=\frac1e\sum_{\tau:E\hookrightarrow\C}
       \log\|\tau(x)L\|_2-\sum_v n_v\min_i\nu_v(x_i).
$$

乘积公式使其与代表元无关。在每个 $v$ 处选择一个*旗基* $\alpha_v,\beta_v$，即 $\operatorname{GL}_2(\Z)$ 中某矩阵的两行。第一行张成目标线。在 $v$ 处给该线一个实权 $w_v\ge0$。只有有限多个权可以非零。

**标记与稳定性。**
令阶剖面 $a$ 为 $(0,\infty)$ 中紧支撑的非负整值阶梯函数。在 $a(u)>0$ 处同样用阶梯函数指定一个标记 $P(u)\in\mathbb P^1(E)$。我们使用有限区间划分并忽略端点。写
 
$$
dB(u)=\frac{du}{u},\qquad dR(u)=\frac{du}{u^2},\qquad
 B(f)=\int f\,dB,\qquad R(f)=\int f\,dR
$$

并用 $B(I),R(I)$ 表示集合 $I$ 的测度。

在每个 $v$ 处给线 $[\alpha_v]$ 质量 $n_vw_v$。把 $a(u)\,dR(u)$ 平均分配到 $P(u)$ 的 Galois 共轭上。若 $\mathbb P^1(E)$ 中每条线上累积的质量至多为
 
$$
\tfrac12\left(\sum_v n_vw_v+R(a)\right).
$$

则数据是*稳定的*。等号允许成立，包括同时作为旗与标记出现的有理线。

**局部增益。**
为看清比较的尺度，取阶为一、且 $P(z)=[\alpha_v+t\beta_v]$ 与 $\nu_v(t)\ge0$ 的频率 $z$。按引理 2.4，它对 $dR(z)$ 的孤立贡献为
 
$$
\min\{zw_v/2,\ \nu_v(t)-zw_v/2\}
$$

有限 $\nu_v(t)$ 的最大值在 $zw_v=\nu_v(t)$ 处取得。更高阶检验行的一个提升的逐次系数。为同时进行这些检验，我们使用一个环，对轨道中的每个频率有一个求值。

固定 $v\mid p$ 与诱导 $v$ 的嵌入 $E\hookrightarrow\C_p$。写 $\nu$ 为 $\nu_v$ 的扩张。在 $K=\Q_p,\ \pi=p$ 的情形，我们使用 Witt 向量 [56] 与 Fontaine 求值 [22, Section 1.2.2]，即 [42, Section, Lemmas 2.3 and 2.7] 中的讨论。在倾斜赋值环
 $V_0=\mathcal O_{\C_p^\flat}=\varprojlim_{x\mapsto x^p}(\mathcal O_{\C_p}/p)$
中，我们把元素乘法地写成 $\mathcal O_{\C_p}$ 中的系统 $b=(b_0,b_1,\ldots)$，其中 $b_{i+1}^p=b_i$。置 $b^\sharp=b_0$ 与 $\nu^\flat(b)=\nu(b^\sharp)$。$V_0$ 的 $p$-典型 Witt 环是整环。写
 
$$
A=A_{\mathrm{inf}}=W(V_0),\qquad
 \varphi[b]=[b^p],\qquad \theta([b])=b^\sharp.
$$

这里 $[b]$ 是乘法 Teichmüller 提升，$\varphi$ 是 Frobenius 自同构，$\theta:A\to\mathcal O_{\C_p}$ 是满射环同态。对 $t\in\mathcal O_{\C_p}$，一个*括号* $\langle t\rangle$ 指 $[b]$，其中选取 $b$ 满足 $b^\sharp=t$。置 $\xi=p-\langle p\rangle$，我们有
 
$$
\theta_s=\theta\varphi^s,\qquad
 \xi_s=\varphi^{-s}\xi,\qquad \ker\theta_s=\xi_s A
 \quad(s\in\Z).
$$

对 $x\in(\log p)\Q$，写 $T_x$ 为赋值为 $x$ 的一个括号，使用 $x<0$ 的逆元并在 $\C_p$ 中求值。因此 $\nu(\theta_s T_x)=p^s x$。相同取值的不同选择相差 $A$ 的一个单位，这由根系统逐坐标相除得到。

把每个频率唯一地写成 $z=p^s u$，其中 $1\le u<p$。在这个基频率 $u$ 处，*槽*是满足 $a_s=a(p^s u)>0$ 的指标 $s$。对 $(\log p)\Q$ 中的平移 $\pm uw_v/2$，从由下式定义的列 $y\in\operatorname{Frac}(A)^2$ 的公共格出发：
 
$$
\alpha_v y\in T_{u w_v/2}A,\qquad
       \beta_v y\in T_{-u w_v/2}A.\qquad(2.1)
$$

在槽 $s$ 处选取一个在 $v$ 处本原的行 $\lambda_s\in E^2$，其中 $P(p^s u)$，即满足 $\min_i\nu(\lambda_{s,i})=0$。在 $H_{s,a_s}$ 中计算 $\lambda_s y$，其中
 
$$
H_{s,b}=A[1/p]/(\xi_s^b)\qquad(b\ge1).
$$

对行，使用具有指定求值的唯一代数提升。对列，只需反转非零括号，因为旗基是幺模的。这些括号是 $H_{s,b}$ 中的单位，因为它们在 $H_{s,1}=\C_p$ 中的像非零且理想 $(\xi_s)$ 是幂零的。

在每个槽处按递增次序读取各层 $j=0,\ldots,a_s-1$，各槽可以任意交错。为在 $s$ 处读取层 $j$，限制到前面所有读数的核并使用
 
$$
y\longmapsto\theta_s(\lambda_s y/\xi_s^j).
$$

在 $s$ 处前面的 $j$ 层为零，故 $\xi_s^j$ 整除 $\lambda_s y$。*枢轴* $m_{s,j}(u)$ 是一个非零输出的最小赋值。继续之前限制到这个映射的核。对每种固定的读数顺序，由连续性把枢轴延拓为实平移（引理 2.2）。由于 $dR(p^s u)=p^{-s}dR(u)$，定义
 
$$
\begin{aligned}
 D_v^0&=\int_{[1,p)}\sum_s p^{-s}\sum_{0\le j<a_s}
                           m_{s,j}(u)\,dR(u),\\
 C_p^0(a)&=(\log p)\sum_{k\ge1}\int_0^\infty
                        a(z)a(z/p^k)\,dR(z),\\
 G_v&=D_v^0-\tfrac12 C_p^0(a).
 \end{aligned}\qquad(2.2)
$$

该减法解释了单个标量输入上不同槽的接触。我们在 2.2 节验证这一解释及所有选择。

**阿基米德项。**
把带标记的频率划分成阶 $a_I$ 与标记 $P_I$ 均为常数的区间 $I$。置
 
$$
T_I=\frac{\sup I}{\inf I},\qquad
 \Gamma_0=\gamma+\log(2\pi),\qquad
 \mathcal H(T)=\frac{T\log T-(T-1)\log(T-1)}{T-1},
$$

其中 $\gamma$ 为欧拉常数。若 $P_I=P_J$ 置 $\epsilon_{IJ}=1$，否则置 $-1$。对关于零的反射使用符号
 
$$
\eta(u,u')=
 \begin{cases}
 -1 & \text{if }P(u')=cP(u)\text{ for every complex conjugation }c
                        \text{ on }E,\\
 +1 & \text{otherwise}.
 \end{cases}
$$

这里 $c$ 遍历由所有嵌入 $E\hookrightarrow\C$ 诱导的共轭。因此一个全实标记与自身配对时符号为 $-1$；被某 CM 域的典范对合互换的两个标记亦然（该域上二者均有定义）。置 $dB'=dB(u')$，并令
 
$$
\begin{aligned}
C_P(a)
 &=\tfrac12\sum_I a_I^2 R(I)\bigl(\mathcal H(T_I)-\Gamma_0\bigr)
    -\tfrac12\sum_{\{I,J\}}\epsilon_{IJ}a_Ia_J
             \int_{I\times J}\frac{dB\,dB'}{|u-u'|},\qquad(2.3)\\
D_P(a)
 &=\tfrac14\iint \eta(u,u')\frac{a(u)a(u')}{u+u'}\,dB\,dB'.\qquad(2.4)
\end{aligned}
$$

对配对的求和把每对不同的无序区间各计一次。式 (2.4) 中的积分使用完整的带标记平方。

**定理 2.1（绝对谱高度不等式）**　对任意有限 Galois 扩张 $E/\Q$、任意 $L\in\operatorname{SL}_2(\R)$ 及如上稳定的旗、权、阶与标记数据，有
 
$$
\boxed{\displaystyle
    \sum_v n_v\bigl(G_v-w_v h(\alpha_v)\bigr)
       \le \int a(u)h(P(u))\,dR(u)
                +\tfrac12\bigl(C_P(a)+D_P(a)\bigr).}
$$


在式 (2.4) 中总可以对 $+1$ 一致地使用 $a\ge0$，因为 $a\ge0$。第 9 节的证明通过比较 9.5 节中单项式的旗得到更尖锐的符号。不等式与稳定性检验的所有项在拉回到更大的有限 Galois 域下不变。特别地，没有依赖于标记的共轭个数的代价。

第 3 节优化度量并处理稳定性范围之外的数据。当每个标记都是无理点时，定理 3.3 允许任意有限支撑的非负权，只需把每个旗高度替换为 $\max\{h(\alpha_v),-B(a)/2\}$。第 10 节允许代数旗与随嵌入变化的阶。

**计算阿基米德形式。**
在互反频率 $s=1/u$ 中，测度 $dR$ 变成长度，而两个核连同其测度变成 $ds\,ds'/|s-s'|$ 与 $ds\,ds'/(s+s')$。对 $t>0$ 与 $F(0)=0$ 置 $F(t)=t\log t$。若 $I$ 变成 $[l,h]$，则
 
$$
R(I)\mathcal H(T_I)=F(h)-F(l)-F(h-l).
$$

把 $[l,h]$ 拆成长度 $b,c$，使这些式子之和增加
 
$$
F(b+c)-F(b)-F(c)=\int_0^b\int_0^c\frac{dx\,dy}{x+y},
$$

这里用到 $F''(t)=1/t$。这恰是两块之间差核的积分，即使它们相接触。它们的标记相同，故增量抵消了式 (2.3) 中的新配对项。所有其他积分在细分下可加。我们还在紧支撑实阶梯函数上使用二次型 $C_p^0(f)$ 与 $A_{\mathrm{real}}(f)=C_P(f)+D_P(f)$，其中取常值全实标记，并在 $A_{\mathrm{real}}$ 中使用负反射符号。

## 2.2　有限位处的联合检验

我们说明逐个处理各槽会损失多少。如上固定 $v\mid p$ 与基频率 $u$。

**求值与接触。**
由 [42, Lemma]，环 $A$ 是满足 $A/pA=V_0$ 的 $p$-进完备整环。一个元素是单位当且仅当其约化是单位。事实上，对 $Y=[\bar Y]+pY_1\in A$，
 
$$
\min\{p^{-s}\nu(\theta_s Y),p^{-s}\log p\}
   =\min\{\nu^\flat(\bar Y),p^{-s}\log p\}.
$$

因此任意单个求值即可检测单位。对不同槽 $s,t$，$\theta_s(\xi_t)$ 中的项具有不等的赋值 $\log p$ 与 $p^{s-t}\log p$。它们的最小值给出对称的*接触*
 
$$
\kappa_{st}=p^{-s}\nu(\theta_s(\xi_t))
           =p^{-\max(s,t)}\log p\qquad(s\ne t).\qquad(2.5)
$$

因此不同槽处的理想 $(\xi_s)$ 在 $A[1/p]$ 中互素，因为 $A[1/p]/(\xi_s)=\C_p$ 且 $\theta_s(\xi_t)\ne0$。它们的正幂仍互素。在 $A$ 上，$\xi_t$ 模 $\xi_s$ 的像具有正赋值。因此独立指定两个输出可能迫使出现分母。

**代数提升。**
对 $b\ge1$，包含 $\overline{\Q}_p\subset\C_p$ 唯一地提升为 $\Q_p$-代数映射到 $H_{s,b}$。一阶分裂见 [22, Section 1.4.7(ii)]。为对所有 $b$ 证明该断言，取 $\Q_p$ 的一个有限扩张，并选取本原元，其极小多项式为 $f$。为把其根从 $H_{s,i}$ 提升到 $H_{s,i+1}$，取任意提升 $d$ 并用 $d-f(d)/f'(d)$ 替换它。由可分性，导数为单位，且约化核平方为零，故这一修正唯一。因此这些提升在子域上、以及在 $b$ 中约化时一致。另外，对 $0\le j<b$，$\xi_s^j H_{s,b}$ 中元素除以 $\xi_s^j$ 在模 $\xi_s^{b-j}$ 下唯一，因为 $\xi_s$ 在取商之前是正则的。特别地，$\C_p$ 中的层值被确定。

**引理 2.2（枢轴）**　在式 (2.2) 中每个枢轴都存在，且连续延拓到实平移。按 $p^{-s}$ 在 $u$ 处加权的枢轴之和与其容许顺序无关。增益定义良好，且在有限多个位之外为零。

同样的枢轴与顺序断言在任何有限秩 $r$ 中、在固定基频率处成立。在基坐标中从平移 $d_1,\ldots,d_r$ 出发，于是输入为 $\operatorname{diag}(T_{d_i})A^r$，其中平移取值于值群。在有限多个槽 $s$ 中的每一个处，可以在 $H_{s,b_s}^r$ 中指定若干行，它们在求值后独立，且各自具有不超过 $b_s$ 的正整数阶。每行的各层必须按递增次序取。

**证明**　我们在一般秩中工作，先考虑值群中的平移。

*一步消元。*
新的层映射在当前核上非零。为看清这一点，使用乘以 $\operatorname{diag}(T_{d_i})$ 之前的坐标。在每个槽处，行的平移矩阵在 $H_{s,b_s}$ 中有一个可逆极大子式，因为括号在那里是单位。因此我们可以指定输出：除所考虑的那一行外所有行为零，而当新层为 $j$ 时该行为 $\xi_s^j$。这尊重所有更早的消失条件。中国剩余定理给出 $A[1/p]$ 上的一个列，在若干槽处具有这些输出。清除 $p$ 的幂，给出 $A$ 上具有相同消失条件且新层非零的列。

在自由的当前核上，新映射是线性的，其标量为 $A$ 作用在经由 $\theta_s$ 的 $\C_p$ 上。由满射性，其像是基上取值的 $\mathcal O_{\C_p}$-张成。选取具有最小赋值的列。其他每个输出除以这个输出都是整的，于是用 $\theta_s$ 提升该比值，并减去所选列的相应倍数。现在只有该列有非零输出。用它乘以 $\xi_s$，连同被改变的列给出新核的一组基。这证明了枢轴的存在性以及每一步的自由性。

*交换两步。*
考虑在槽 $s,t$ 处按任一顺序都容许的相邻两个请求（槽可以相同）。在当前基上把两个层值行正规化，使其最小赋值为零。经由 $\theta_s,\theta_t$ 把这些正规化行提升为 $A$ 上的行 $U,V$。每一行都有一个单位元素。对 $V$，先施加 $U$ 的核条件时加权枢轴的增量为
 
$$
\min\left\{\kappa_{st},\
       \min_{i<j}p^{-t}\nu\bigl(\theta_t(U_i V_j-U_j V_i)\bigr)\right\},
 \qquad \kappa_{ss}=+\infty ,\qquad(2.6)
$$

其中空最小值取 $+\infty$。

确实，$A$ 上的一次基变换把 $U$ 送到第一坐标行。它保持两行子式的理想，该理想现在由变换后 $V$ 中第一个之后的元素生成。施加 $U$ 的条件把第一列乘以 $\xi_s$。若 $V$ 的后面某个元素是单位，增量为零。否则第一元素是单位，其新的加权赋值为 $\kappa_{st}$。这证明了式 (2.6)。

对 $s=t$，该增量关于两个请求对称。对 $s\ne t$，接触至多为 $p^{-t}\log p$ 与 $p^{-s}\log p$ 两者。由上面的约化公式，把每个子式的加权赋值截断在 $\kappa_{st}$ 处，在 $s$ 与 $t$ 处得到相同结果。因此任一顺序都给两个无约束加权枢轴之和加上同样的增量，并留下同样的公共核。这些交换连通所有容许顺序，因为我们可以把第一个所需请求移到前面，然后第二个，依此类推。

*实平移。*
增大任一平移会缩小初始格，这由倾斜中括号的整除性得到。对固定顺序，每个后来的核也缩小，故每个枢轴单调不减。给所有平移加上 $x$ 会把格与每个核乘以 $T_x$，并给 $s$ 处每个枢轴加上 $p^s x$。因此每个加权枢轴关于平移的上确界范数是 $1$-Lipschitz 的。这证明连续延拓，并保持和与顺序无关。

*射影数据。*
由远离零的紧支撑，式 (2.2) 中的槽列表只在有限多个端点处改变。在每一片断上选取固定代表元与固定顺序。平移线性地依赖于 $u$，故被积函数有界且分段连续。更换本原代表元会把其前核上的每一层乘以赋值为零的标量。把 $\xi_s$ 换成 $\ker\theta_s$ 的另一个生成元同样只给出单位因子。该格只依赖于第一条旗线。确实，更换完备化把 $\beta_v$ 换成满足 $\pm\beta_v+k\alpha_v$ 的 $\pm\beta_v+k\alpha_v$，且 $T_{uw_v/2}A\subseteq T_{-uw_v/2}A$。由诱导 $v$ 的嵌入的变化，通过局部 Galois 共轭搬运整个计算。

对大的 $p$，支撑在每条轨道中至多含一个槽，所有平移为零，且 $E$ 在 $p$ 处非分歧。$E_v$ 的整数环经由剩余域的 Witt 向量提升到 $A$，用 $\varphi^{-s}$ 在 $s$ 处给出指定求值 [42, Section, Lemma]。由唯一性，这给出本原行的代数提升，且带有一个单位元素。整基变换使该行成为第一坐标。于是逐次核只是在每一步把第一列乘以 $\xi_s$，每次都给出枢轴零。没有接触，故 $G_v=0$。

最后，在扩大 $E$ 之后，我们可以在 $v$ 之上的每个位处使用旧代表元，而新的局部权 $n_{v'}$ 之和为 $n_v$。高度、共轭质量与符号条件均保持，因为 $E$ 的每个嵌入都可延拓。这证明了所述的不变性。□

**标量输入。**
在秩一中应用引理 2.2，取平移为零，在每个槽处取阶为 $a_s$ 的行 $1$。每个更早的层都已把基乘以其参数。对 $s$ 处的新层，除法恰好消去先前的因子 $\xi_s$，留下一个加权枢轴，其等于与其他槽处更早层的接触之和。因此积分的标量和为
 
$$
\int_{[1,p)}\sum_{s<t}a_s a_t\kappa_{st}\,dR(u)=C_p^0(a).
$$

确实，$z=p^t u$ 与 $k=t-s$ 给出式 (2.2) 中的积分。不同槽处的每对无序层恰贡献一次。

**例 2.3（由素因子联系的两个区间）**　在 $E=\Q$ 上选取长度为正的区间 $I\subset[1,p)$。在 $I$ 与 $pI$ 上取阶一，其他处为零，标记 $[1:0]$ 在 $I$ 上，$[1:t]$ 在 $pI$ 上（$t\in\Z$）。除一个素数 $\ell\ne p$ 处外，处处使用坐标旗基，在该素数处我们反转基。在 $\ell$ 处给 $[0:1]$ 置权 $R(a)$，其他处为零。这条线恰有总质量的一半，故数据是稳定的。

在 $p$ 处，任一槽单独都给出枢轴零。对 $u\in I$，第一个请求 $\theta(y_1)=0$ 留下公共输入 $\xi A\times A$。第二个映射现在的像为
 
$$
\theta_1(\xi)\mathcal O_{\C_p}+t\mathcal O_{\C_p}
                  =p\mathcal O_{\C_p}+t\mathcal O_{\C_p}.
$$

其枢轴为 $\min\{\log p,\nu_p(t)\}$，而接触为 $(\log p)/p$。把这个枢轴按 $1/p$ 加权后，我们得到
 
$$
G_p=\frac{R(I)\log p}{2p}
          \begin{cases}
           +1 & p\mid t,\\
           -1 & p\nmid t .
          \end{cases}
$$

例如，对 $t=p$ 与 $t=1$，标记都不同。在第一种情形（其约化一致）增益为正，在第二种情形为负。

**分离槽。**
在每个基频率处把各槽分成组，分组在某个有限区间划分的片断上保持常值。写 $D_{v,i}^0$ 为仅检验组 $i$ 得到的积分枢轴和，$C_{\rm cross}$ 为不同组中对的标量接触。则
 
$$
0\le D_v^0-\sum_i D_{v,i}^0\le C_{\rm cross}.\qquad(2.7)
$$

对下界，去掉来自其他组的更早条件会在每一步扩大核。对上界，取一个在其组内达到枢轴的列，并对其他组中每个更早的层乘以一个因子 $\xi_t$（允许重复）。它现在满足所有更早条件。其加权赋值的增量就是相应接触之和。对层求和时每个交叉对各计一次，在积分与连续延拓后证明这些界。若每组扣除自身内部接触的一半，所得增益之和与 $G_v$ 相差至多 $C_{\rm cross}/2$。当仅用孤立的枢轴和作为下界时，必须减去整个 $C_p^0(a)/2$。

## 2.3　前两层

对单个槽，第一层度量标记的位置。下一层还度量其局部坐标的两个提升之间的差异。对 $t\in\overline{\Q}_p\cap\mathcal O_{\C_p}$，令 $\widetilde t$ 为其在 $H_{0,2}$ 中的代数提升，并如 [42, Definition] 那样在 $\Q_p$ 上写
 
$$
\partial t=\theta\bigl((\widetilde t-\langle t\rangle)/\xi\bigr)
$$

对 $t\ne0$，$t$ 的两个括号之比属于 $1+\xi A$，因为其求值为 $1$。因此改变括号使 $\partial t$ 改变 $t\mathcal O_{\C_p}$ 中的一个元素。仅改变生成元 $\xi$ 只是用单位重新缩放系数。因此满足 $d\le\nu(t)$ 的界 $\nu(\partial t)\ge d$ 是内在的。对 $t=0$，我们有 $\partial t=0$。

**引理 2.4（孤立的层）**　在带标记的频率 $z=p^s u$ 处设
 
$$
P(z)=[\alpha_v+t\beta_v],\qquad
 \nu(t)\ge c\ge0,\qquad \nu(\partial t)\ge d,\qquad d\le c .
$$

置 $x=zw_v$。对阶一与阶二，对 $D_v^0$ 的各自贡献（用 $dR(z)$ 表示）至少为
 
$$
I_1(x)=\min\{x/2,c-x/2\},\qquad
 I_2(x)=\min\{x,d,2c-x\}.
$$

对孤立槽，精确值就是这些公式取 $c=\nu(t)$ 与 $d=\min\{\nu(t),\nu(\partial t)\}$，并允许对 $t=0$ 取 $c=d=+\infty$。

**证明**　由式 (2.7) 及其证明，只需使用该槽。所示代表元是本原的，因为旗矩阵幺模且 $t$ 是整的。应用 $\varphi^s$ 把计算搬运到 $\theta$。这把 $\xi_s$ 送到 $\xi$，把平移送到 $\pm x/2$。在 $H_{0,2}$ 中写 $\widetilde t=\langle t\rangle+\xi Z$，故 $\theta(Z)=\partial t$。平移基中的行变成
 
$$
(U,\ V+\xi ZT_{-x/2}),\qquad
      U=T_{x/2},\qquad V=\langle t\rangle T_{-x/2}.
$$

先取值群中的平移。第一个枢轴为 $r=\min\{x/2,\nu(t)-x/2\}$。

用达到 $r$ 的列消去另一个常数项。对列的两种选取，乘子分别为 $V/U$ 与 $U/V$。两种情形下比值都由相应根系统的整除性而属于 $A$。除以 $\xi$ 后被改变的列给出如下层值。
 
$$
\begin{array}{ccc}\hline
  \text{Pivot column} & \text{Other entry after division}
                   & \text{Valuation after evaluation}\\ \hline
  1 & ZT_{-x/2} & \nu(\partial t)-x/2\\
  2 & -(U/V)ZT_{-x/2} & \nu(\partial t)+x/2-\nu(t)\\ \hline
 \end{array}
$$

对 $t=0$，第一种情形适用，乘子为零。两种情形下赋值均为 $\nu(\partial t)-r$。所选列在核基中乘以 $\xi$，再次给出赋值 $r$。因此两个枢轴之和为
 
$$
r+\min\{r,\nu(\partial t)-r\}
    =\min\{x,\nu(\partial t),2\nu(t)-x\}.
$$

由于 $\min\{x,2\nu(t)-x\}\le\nu(t)$，在赋值 $\nu(t)$ 或更高的系数上的任何不确定性都不改变该和。精确值由连续性延拓到实平移。代入这些下界即得两个估计。□

**例 2.5（第二枢轴随频率变化）**　设 $p$ 为奇数，$t=p^2$ 且 $w_v=\log p$。选取 $\langle p^2\rangle=\langle p\rangle^2$ 给出 $\partial(p^2)=2p$。图 2.1 比较第一个枢轴与两者之和。对 $1\le z\le2$，孤立的枢轴为
 
$$
m_{0,0}(z)=\frac z2\log p,\qquad
        m_{0,1}(z)=\left(1-\frac z2\right)\log p.
$$

第二层在 $z=1$ 处使第一贡献加倍，而在 $z=2$ 处不增加任何东西。确实在 $z=2$ 处两个元素 $\langle p\rangle$ 与 $p^2/\langle p\rangle$ 的赋值相同。两者之差为
 
$$
\frac{p^2-\langle p\rangle^2}{\langle p\rangle}
          =\xi\frac{p+\langle p\rangle}{\langle p\rangle},
$$

它在下一层给出单位 $2$。

例如，保持这个局部坐标，在 $[1,2)$ 上取阶二，在 $[2,3)$ 上取阶一，其他处为零。由于 $[1,3)\subseteq[1,p)$，在 $v$ 处每条轨道中至多有一个槽。先读实线再读虚线给出
 
$$
\frac{G_v}{\log p}=\int_1^2\frac{dz}{z^2}
      +\int_2^3\left(2-\frac z2\right)\frac{dz}{z^2}
   =\frac56-\frac12\log\frac32 .
$$


![图 2.1：对奇素数取 $t=p^2$ 时的孤立层。虚线给出第一个枢轴，实线给出和。阴影区域的高度等于第二个枢轴（以 $\log p$ 为单位）。该和在 $1\le z\le 3$ 上保持最大值。](./img/abs-fig2-1-isolated-layers.png)
