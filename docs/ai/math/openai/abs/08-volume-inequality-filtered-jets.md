---
title: §8　带滤过射流的体积不等式
sidebar_position: 8
tags: [AI数学, OpenAI, 张量几何, 高度不等式, 射影直线, 全译]
---

# §8　带滤过射流的体积不等式

在定理 2.1 的每个带标记频率处，我们将需要一个适配该处标记的单项式基。6.6 节的局部体积允许各行以这种方式变化。然而在定理 7.4 的校准中，包的各行 $L_i$ 是固定的，只有它们的阶随槽变化。

这两种描述之间的联系是按阶的滤过。在层 $j$ 上，我们保留那些至少能读出 $j$ 层的行的张成。由引理 6.18(b)，保持这些张成的基变换在体积计算中每层贡献一个行列式。然后我们可以过渡到相继的坐标块，并在相应的商上计算它们的体积。我们将用原始包、基变换的行列式以及各块上的度量来界定全体有限位处所得体积之和。

## 8.1　数据与体积比较

令 $E/\Q$ 为全虚 Galois 数域，$\mathcal G=\operatorname{Gal}(E/\Q)$、$e=[E:\Q]$、整数环 $\mathcal O$ 以及对数根判别式 $D_E=e^{-1}\log|\operatorname{disc}E|$。除另有说明外，$v$ 遍历各有限位。在 $v\mid p$ 处记 $E_v$ 的整数为 $\mathcal O_v$，并使用 $n_v=[E_v:\Q_p]/e$ 与 $\nu_v=-\log|\cdot|_v$，满足 $\nu_v(p)=\log p$。记 $\operatorname{avg}$ 为到 $\C$ 的 $e$ 个嵌入上的平均。

一个槽是对 $(g,u)\in\mathcal G\times(0,\infty)$。所有依赖于槽的数据在每个 $g$ 的有限区间分片的每一片上为常数，端点忽略。一个剖面是槽上的实阶梯函数，具有紧支撑。在两个积分中都使用 $g$ 中的计数测度
 
$$
B(f)=\int f\,dB=\sum_g\int_0^\infty f(g,u)\,\frac{du}{u},
 \qquad
 R(f)=\int f\,dR=\sum_g\int_0^\infty f(g,u)\,\frac{du}{u^2}.
$$


**定义 8.1（包行与三角化）**　取长度为 $r\ge1$ 的列 $y$，其有序块 $y_h$ 的长度为 $r_h\ge1$。固定 $k\ge1$ 个包行 $L_i\in E^r$。每个包有 $m\ge2$ 个叶，具有公共份额 $c_l=2^{-\lambda_l}$、$1\le l\le m$，其中 $\lambda_l$ 为正整数且 $\sum_l c_l=1$。指示剖面 $d_{il}$ 指定包 $i$ 的叶 $l$ 在何处被标记。记
 
$$
q_i=\sum_l d_{il},\qquad
 (B_i,R_i)=(B(q_i),R(q_i)),\qquad
 (B_{il},R_{il})=(B(d_{il}),R(d_{il})).
$$

在每个槽处，满足 $q_i>0$ 的行必须在 $E$ 上独立。它们具有阶 $q_i$ 并定义滤过
 
$$
V_j=\operatorname{span}_E\{L_i:q_i\ge j\},\qquad j\ge1 .
$$

在此槽处，选取 $V_1$ 的一个具有正整数阶的新基。施加两个条件。

1. 在每个 $j\ge1$ 处，阶至少为 $j$ 的新行构成 $V_j$ 的一个基。令 $D_{\rm mult}$ 为 $j$ 上这些基在相应包基中之表达式的行列式之积。空行列式等于一。符号无关紧要。

2. 把每个新行指派到一个块 $h$。它必须在所有更后的块上消失。它在 $h$ 上的限制是其*首限制*，并携带相同的阶。对每个 $h$，这些限制必须独立。

令 $Q_h$ 为指派到块 $h$ 的阶之和，并置
 
$$
B_h=B(Q_h),\qquad R_h=R(Q_h),\qquad \Delta_h=\frac{R_h}{e r_h}.
$$

$B,R$ 上的下标 $i$ 指包，$h$ 上的下标指块。

这些正是引理 6.18(b),(c) 的行运算。虽然基可以随槽变化，滤过决定阶之和。事实上，令 $H_h$ 为支撑到块 $h$ 的行空间，且 $H_0=0$。则
 
$$
Q_h=\sum_{j\ge1}
       \bigl(\dim(V_j\cap H_h)-\dim(V_j\cap H_{h-1})\bigr).\qquad(8.1)
$$

在新行的非零组合中，对所用最后一个块的限制由该处的独立性非零。因此指派到 $h$ 为止的新基 $V_j$ 的行张成 $V_j\cap H_h$。取差就计入层 $j$ 处指派到 $h$ 的行，求和则每个行按其阶计数。此外，$\dim V_j$ 在任一基中计入阶至少为 $j$ 的行，故正整数阶的整个多重集被保持。特别地
 
$$
\sum_h Q_h=\sum_i q_i,\qquad e\sum_h r_h\Delta_h=\sum_i R_i .\qquad(8.2)
$$


**例 8.2（一次阶的改变）**　回到例 7.1 的 $L_1=(1,1)$、$L_2=(1,2)$，具有两个标量块。对正阶 $q_1,q_2$，在第一个块中置 $2L_1-L_2=(1,0)$，阶为 $\min(q_1,q_2)$。对第二个块保留一个具有该阶的最大阶行。对阶对 $(2,1)$ 与 $(1,2)$，在层一处的相应基变换为
 
$$
\begin{pmatrix}2&-1\\1&0\end{pmatrix},
 \qquad
 \begin{pmatrix}2&-1\\0&1\end{pmatrix}.
$$

第二个首限制从 $1$ 变为 $2$。在层二处，幸存的包行在两种情形下均不变。因此 $D_{\rm mult}$ 分别为 $1$ 与 $2$。一般而言，只有前 $\min(q_1,q_2)$ 层使用两行行列式。

**旗与度量。**
在 $v$ 处的块 $h$ 上，取有序行基 $F_{vh}\in\operatorname{GL}_{r_h}(\mathcal O)$，其非增实权 $w_{vhj}$ 之和为零。这些权在有限多个位之外消失。令 $D_v(h)$ 为定义 6.17 中对这个基、这些权以及 $h$ 上带其阶的首限制的局部体积。

回忆式 (2.2) 的枢轴计算。这里在每个 $1\le u<p$ 处，我们取所有槽 $(g,p^s u)$，并在旗基中使用移位 $u w_{vhj}$。槽求值把 $g$ 应用于系数，故首限制是在应用 $g$ *之前*指定的。每层贡献其枢轴赋值乘以 $p^{-s}$。用 $dR(u)$ 对和积分，由引理 6.18(a) 给出 $D_v(h)$，其中包含定义 6.17 中带符号移位与分母的调整。由 6.6 节，这些体积在有限集之外消失。

在每个嵌入处给整个行空间一个 Hermitian 度量，与复共轭相容。给块 $h$ 在 $H_h/H_{h-1}$ 上的商度量。对这个商的有序基 $F$，令 $\operatorname{GS}_j(F)$ 为行 $j$ 在投影掉其前驱后的长度。置
 
$$
G_h=\operatorname{avg}\sum_j\log\operatorname{GS}_j(I_{r_h}),
 \qquad
 S_v=\sum_{h,j} w_{vhj}\operatorname{avg}
                           \log\operatorname{GS}_j(F_{vh}).
$$

因此 $G_h$ 是坐标基的平均对数体积。

**定义 8.3（容许块）**　每个标量块都是容许的。对 $r_h>1$，把其行空间与标准单项式基中的 $\operatorname{Sym}^N(E^2)$ 等同，$N=r_h-1$。省略秩二数据上的块指标，要求以下条件。

1. 在 $v$ 处，对基 $(\alpha_v,\beta_v)\in\operatorname{GL}_2(\mathcal O)$ 与 $w_v\ge0$，$F_{vh}$ 的各行及其相应权为
 
$$
\alpha_v^{N-j}\beta_v^j,\qquad w_v(N/2-j),\qquad 0\le j\le N .
$$


2. 取非负整数剖面 $a,b$ 与每个槽处 $E^2$ 的一个基 $(\lambda,\mu)$。首限制及其阶为
 
$$
\lambda^{N-j}\mu^j,\qquad b+a(N-j),\qquad 0\le j\le N ,
$$

其中略去阶零的行。

3. 记 $W=\sum_v n_v w_v$。对每个 $E$-线 $V\subset E^2$，令
 
$$
M(V)=\sum_{v:\,E\alpha_v=V} n_v w_v
       +\frac1e R\big(a\,\mathbf 1_{E\lambda=V}\big).
$$

*稳定性条件*是：对每个 $V$，$M(V)\le \tfrac12\big(W+R(a)/e\big)$。

于是每条线至多可承载有限旗与槽方向合质量的二分之一。偏移 $b$ 对所有单项式贡献相同，不进入此检验。8.2 节利用稳定性来找两个独立的短行，其次数为 $N$ 的乘积给出该块的一个基。

**剖面的能量。**
包的项组合了无穷远处与有限位处的相互作用。在每个嵌入处，式 (5.2) 对相同标号使用 $1/|x-y|$，对互反频率 $x,y$ 中的复共轭标号使用 $1/(x+y)$。通过用 $f$ 在该处的值的平方加权每个单区间项、用两值之积加权每个对项，把这些形式的平均 $A$ 延拓到剖面 $f$。5.1 节的细分恒等式仍成立，因为细分一个常数片会把该恒等式中的每一项乘以同一个平方。在 $v\mid p$ 处，$C_v(f)$ 对相同基频率 $u$ 处不同槽 $(g,p^s u)$ 的无序对之接触积分，同样用两值之积加权（式 (6.3) 与 (6.10)）。定义
 
$$
\begin{aligned}
A_\Gamma(f)&=A(f)-\tfrac12\log(2\pi\exp(1))\,R(f^2),\\
C(f)&=\sum_v n_v C_v(f),\\
\mathcal W(f)&=A_\Gamma(f)+\tfrac12 D_E R(f^2)
                        +B(f)R(f)/e-C(f).
\end{aligned}
$$

在 $C(f)$ 中仅有限多个项非零。在充分大的非分歧素数处，支撑中任何频率比都不是该素数的非平凡幂，且同一频率处不同自同构的接触为零。我们称 $\mathcal W$ 为槽剖面上的二次能量。

**定理 8.4（带滤过射流的体积比较）**　在全虚 Galois 数域 $E/\Q$ 上，取如定义 8.1 的包行与三角化。对任意如上与共轭相容的 Hermitian 度量与有限旗，且所有块在定义 8.3 意义下容许，有
 
$$
\begin{aligned}
 \sum_v n_v\sum_h D_v(h)
 &\le \sum_h\Delta_h(B_h-eG_h)+e\sum_v n_v S_v\\
 &\quad+\sum_i\left(C(q_i)-\frac{B_iR_i}{e}
                      +\sum_l\frac{\mathcal W(d_{il})}{c_l}\right)\\
 &\quad+\int\operatorname{avg}\log|D_{\rm mult}|\,dR
        +\sum_{i:\,R_i>0} R_i\operatorname{avg}
                                 \log(\sqrt k\,\|L_i\|).
\end{aligned}\qquad(8.3)
$$

最后一行使用相应嵌入处的阿基米德绝对值与完整行范数。

对包 $i$ 的括号等于
 
$$
A_\Gamma(q_i)+\tfrac12 D_E R(q_i^2)
 +\underbrace{\left(\sum_l\frac{\mathcal W(d_{il})}{c_l}
                       -\mathcal W(q_i)\right)}_{\text{dispersion}} .
$$

最后一项差记录了分别处理各叶的效应。由二次性它等于 $\sum_l c_l\mathcal W(d_{il}/c_l-q_i)$，因为 $\sum_l d_{il}=q_i$ 且 $\sum_l c_l=1$。在 §9 中我们将从上方界定这一离散度，并使用对包行的联合界。

**推论 8.5（加权框架）**　在定理 8.4 的假设下，令 $I=\{i:R_i>0\}$。在每个嵌入处选择 $t_i>0$（对 $i\in I$），与共轭相容，使
 
$$
\sum_{i\in I} t_i^2|L_i y|^2\le\|y\|_*^2
                   \qquad\text{for every }y\in\C^r,\qquad(8.4)
$$

其中 $\|\cdot\|_*$ 是列上的对偶范数。则式 (8.3) 成立，只是其最后对包范数之和被替换为
 
$$
-\sum_{i\in I}R_i\operatorname{avg}\log t_i .
$$


**证明计划。**
我们改造 [42, Sections 9 and 14] 的中性替换与比较论证。短的辅助行将使我们能在乘积公式中使用单个检验，同时按位改变每个块上的深度（8.2 与 8.3 节）。对整张成包行，校准与局部重叠随后在由这些行确定的度量中给出体积比较（8.4 与 8.5 节）。最后，缩放这些行并添加阶零的包，通过极限实现任意度量与推论 8.5 的权（8.6 节）。

## 8.2　短辅助行

固定一个块 $h$ 与一个自同构 $\sigma\in\mathcal G$。我们寻求 $\chi$ 的一组基在带
 
$$
[s,\rho s],\qquad \rho=\exp(\delta),\quad \delta>0,\quad
 s=\rho^n,\quad n\in\Z_{>0}.
$$

中以高相对频率 $u$ 作用于 $\sigma(y_h)$。该基必须满足两类界。在有限旗处，其系数必须尊重移位 $w_{vhj}$。在无穷远处，我们希望把块每个坐标上的抽头深度降低近 $\Delta_h$。事实上，对 7.1 节的均值剩余宽度 $\bar W$，这一降低节省一个主项 $e r_h\Delta_h\bar W=R_h\bar W$。由式 (8.2)，总节省抵消标记的主代价。在 5.1 节的模式 R 中，这要求 $\chi$ 的元素的对数大小除以 $u$ 至多为 $-\Delta_h$（差一小误差）。

如此小元素的来源是允许极点的集合。在一个大的非分歧素数 $p$ 处，我们将在频率 $u/p$ 处使用足够深的阶 $q$ 射流，以供给频率 $u$ 处分母 $p^q$ 所需的移位 $q\log p/u$（8.3 节）。若 $\phi_v$ 是 $v\mid p$ 处的算术 Frobenius，则该射流必须具有标号 $g=\phi_v^{-1}\sigma$，使得 $\phi_v g=\sigma$。

**格。**
把所有阶支撑包含在一个固定正长度区间 $[u_{\min},u_{\max}]\subset(0,\infty)$ 中。固定此区间的一个有限分片，与 $\delta$ 无关，在其上所有槽数据对每个 $g$ 为常数，包括所有指示端点作为分点。若 $[s/p,\rho s/p]$ 位于某片之闭包中，则称素数 $p$ 对该带为*共振*的。使用该片内点处的数据。此约定也适用于 $s/p$ 以下的剖面值。由于 $p\ge s/u_{\max}$，对大的 $s$，这类素数避开分歧、加权位下方的所有素数以及任何其他固定有限例外集。

对这些 $s$，令 $\Lambda_{h,\sigma}(s)\subset E^{r_h}$ 为带有以下局部条件的 $\mathcal O$-格。

1. 在 $h$ 上有非零权的位处，在共轭行基中写 $\chi=\sum_j x_j\,\sigma(F_{vh})_j$。要求
 
$$
\log|x_j|_v\le s\min(w_{vhj},\rho w_{vhj})
             =\min_{s\le u\le\rho s}u w_{vhj},
 \qquad \log 0=-\infty .
$$


2. 在 $v\mid p$ 处，对共振的 $p$，使用局部格
 
$$
\mathcal O_v^{r_h}+\sum_{r'}\mathcal O_v\,p^{-q(r')}\sigma(r').
$$

这里 $r'$ 遍历 $h$ 上对所指片上的 $g=\phi_v^{-1}\sigma$ 的首限制，$q(r')$ 是该限制的阶。

3. 其他处使用 $\mathcal O_v^{r_h}$。

这些是完全局部格，在每个 $s$ 处只有有限集之外是标准的。清除分母并应用孙子定理，就给出具有这些完备化的完全全局格。

**引理 8.6（有界间隙处的短行）**　对每个容许块 $h$、每个 $\sigma\in\mathcal G$、每个 $\eta>0$ 以及所有充分小的 $\delta>0$，存在一个无界正整数集 $n$，其间隙有界，使得 $\Lambda_{h,\sigma}(s)$、$s=\rho^n$ 包含 $E^{r_h}$ 的一个 $E$-基，其行满足
 
$$
\log\|\chi\|_\infty\le s(-\Delta_h+\eta),
 \qquad
 \|\chi\|_\infty=\max_{\iota:E\hookrightarrow\C,\,j}|\iota(\chi_j)|.
$$

该指标集可依赖于对 $(h,\sigma)$。

**证明**　一个标量计算与一个对称幂构造把问题化归为寻找两个独立的短行。余体积控制两个对数极小值之和。若第二个在连续带上过大，则第一个在整段中的某一条线上异常小。 [42, Lemma] 的证明通过每个极点处的全部额度并使用严格的稳定性余量来界定该线上的贡献。我们将计数方向与该线重合的极点，并用其高度控制其余部分。这将允许稳定性检验中取等号。

**计数极点。**
对任意固定剖面 $f$（对每个 $g$ 在所选每片上为常数，其余处为零），
 
$$
\sum_{p\ \mathrm{resonant}}\log p
    \sum_{v\mid p}n_v f(\phi_v^{-1}\sigma,s/p)
       =s R(f)/e+O(\delta s)+o(s).\qquad(8.5)
$$

这里所有 $o(s)$ 估计都在固定 $\delta$ 处取 $s\to\infty$，而 $O(\delta s)$ 上的常数对小 $\delta$ 一致。对闭包为 $[\ell,b_0]$ 且 $\delta$ 充分小的片，素数区间为 $[\rho s/b_0,s/\ell]$，长度为 $s(1/\ell-1/b_0)+O(\delta s)$。对每个 $\phi\in\mathcal G$，该处带权 $\sum_{v\mid p} n_v\mathbf 1_{\phi_v=\phi}$ 的 $\log p$ 之和在 $o(s)$ 误差内等于区间长度除以 $e$。这是固定域 Chebotarev 估计 [42, Lemma(i)]（来自 Lagarias 与 Odlyzko [32, Theorem 1.3, Equations (1.6)–(1.7)]）。位权把素数均匀分布在其 Frobenius 共轭类上。对各片求和并利用置换 $\phi\mapsto\phi^{-1}\sigma$，给出式 (8.3)。

**相继极小值。**
对完全 $\mathcal O$-格 $\Lambda\subset E^d$，令 $l_j$ 为在 $\|\cdot\|_\infty$ 中包含 $\Lambda$ 个在 $E$ 上独立的行的最小半径的对数。则
 
$$
\sum_{j=1}^d l_j=\frac1e\log\operatorname{covol}(\Lambda)+O_{E,d}(1).\qquad(8.6)
$$

事实上，在维数为 $ed$ 的实 Minkowski 空间中的普通对数极小值编号 $(j-1)e+1$ 到 $je$ 位于 $l_j$ 与 $l_j+O_E(1)$ 之间。任何 $(j-1)e+1$ 个有理独立向量至少张成 $j$ 个 $E$ 维数，而用 $\mathcal O$ 的一个固定整基乘 $j$ 个独立行，得到 $je$ 个有理独立向量。把 Minkowski 第二定理 [11, Chapter VIII, Section 4.3, Theorem V]、[25, Theorem 1.2, Equation (1.3)] 应用于固定单位球。把格搬到 $\Z^{ed}$ 的线性映射用余体积除球的体积。

我们通过局部指标计算相对于 $\mathcal O^d$ 的归一化对数余体积的变化。在幺模局部基中，系数界 $\log|x|_v\le A$ 贡献 $-n_v A'$，其中 $A'$ 是 $A$ 向下舍入到对数值群的结果。事实上此系数对应的分数理想有一个绝对对数大小为 $A'$ 的生成元，乘以它会按 $\exp([E_v:\Q_p] A')$ 缩放局部体积。特别地，阶为 $q$ 的极点恰贡献 $-n_v q\log p$。

对标量块，权消失，且每个槽至多有一个首限制。在充分大的共振素数处，所有非零可能性在施加 $\sigma$ 后也是局部单位。式 (8.3) 与 (8.4) 给出 $l_1=-sR(Q_h)/e+O(\delta s)+o(s)$，这在每个充分高的带上就足够。

**对称块化归到秩二。**
现在 $r_h=N+1$。对阶 $b+a(N-j)$ 求和得到
 
$$
\Delta_h=R(b)/e+N\Delta',\qquad \Delta'=R(a)/(2e).
$$

取一个非零标量，其在共振处的极点阶至多为 $b$，其余处为整。由标量计算，我们可达到对数大小 $-sR(b)/e+O(\delta s)+o(s)$。对剩余部分，用同样的三条局部规则定义秩二格 $\Lambda_2(s)$，其中旗基为 $\sigma(\alpha_v,\beta_v)$、权为 $w_v/2,-w_v/2$、极点生成元为 $p^{-a}\sigma(\lambda)$。

设 $\Lambda_2(s)$ 包含两个对数大小至多为 $s(-\Delta'+\epsilon)$ 的独立行。形成它们的 $N+1$ 个次数为 $N$ 的单项式，并各乘以刚选出的标量。这些行构成 $E$ 上的一个基且属于 $\Lambda_{h,\sigma}(s)$。事实上，在旗处及带内任意 $u$ 处，一个在 $N-j$ 处取第一系数、在 $j$ 处取第二系数的乘积，其对数绝对值至多为 $u w_v(N/2-j)$。由超度量不等式，和也满足同一界。在共振处，对大的 $s$，$\sigma(\lambda,\mu)$ 是局部幺模的，故 $\sigma(\lambda^{N-j}\mu^j)$ 上的系数极点阶至多为 $b+a(N-j)$。在其他处整性保持。在无穷远处，展开每个乘积至多在对数大小上花费 $N\log 2$。取 $0<N\epsilon<\eta/2$，然后令 $\delta$ 小、$s$ 大。剩下要在有界间隙处用这个 $\epsilon$ 得到两个秩二行。

**最短线的持续性。**
记 $\Lambda_2(s)$ 的对数极小值为 $l_1(s),l_2(s)$。在旗处，两个系数界之和为 $-(\rho-1)s w_v/2$，在有限多个加权位处有有界舍入误差。在共振处，极点贡献 $-n_v a\log p$。因此由式 (8.3) 与 (8.4)，
 
$$
l_1(s)+l_2(s)=-2s\Delta'+O(\delta s)+o(s).\qquad(8.7)
$$

若 $l_2(s)>s(-\Delta'+\epsilon)$ 则称 $n$ 为坏的。对小的 $\delta$ 与大的 $s$，在任意坏指标处我们有
 
$$
l_1(s)<s(-\Delta'-\epsilon/2).
$$

于是所有最短行都落在一条 $E$-线上。

对两个连续的坏指标，这条线是相同的。事实上，满足 $\log D=O(\delta s)+o(s)$ 的正整数 $D$ 通过乘法把 $\Lambda_2(s)$ 送到 $\Lambda_2(\rho s)$。在旗处加入底层素数的足够幂，以把第二个界收紧 $(\rho-1)\rho s w_v/2$。对在本次步进中离开其片的每个共振素数 $[\ell,b_0]$，加入 $p^{\max a}$ 以清除极点。每个这样的素数都在 $[\rho s/b_0,\rho^2s/b_0]$ 中，因为它已满足 $p\le s/\ell$。由 [42, Lemma(i)]（用整个群），它们的总对数大小为 $O(\delta s)+o(s)$。所有未变的共振保持其方向与阶。因此最短行的像的对数范数至多为
 
$$
s(-\Delta'-\epsilon/2)+O(\delta s)+o(s)
           <\rho s(-\Delta'+\epsilon)<l_2(\rho s)
$$

对充分小的 $\delta$ 与大的 $s$ 成立。如所称，它落在下一条最短线上。

**限制到一条线的代价。**
最短线可以从一段到下一段改变。我们需要一个估计，它适用于任意一段的末端，其误差可用该线在起始处的高度界定。对任意 $E$-线 $U\subset E^2$，令 $m_U(s)$ 表示 $U\cap\Lambda_2(s)$ 中某个非零行的最小范数之对数。记
 
$$
h_{\max}(U)=\sum_{v\ \mathrm{all}} n_v\log\|z\|_v,
 \qquad 0\ne z\in U,
$$

其中使用坐标最大范数，且通常的局部次数在无穷远处也除以 $e$。这就是把局部指数分别写出的对数射影高度 [20, Section 1]。由乘积公式它独立于 $z$ 且非负。我们断言关于 $U$ 一致地有
 
$$
m_U(s)=s\big(W/2-M(\sigma^{-1}U)\big)
                +O(1+h_{\max}(U))+O(\delta s)+o(s).\qquad(8.8)
$$


为此，归一化 $z$ 使一个坐标等于 $1$。则每个位处 $\log\|z\|_v\ge0$，且 $\log\|z\|_\infty\le e h_{\max}(U)$。满足 $tz\in\Lambda_2(s)$ 的标量 $t\in E$ 构成一个分数理想。在有限位处，令 $d_v$ 为对 $t\in E_v^\times$、局部格所允许的最大 $\log|t|_v$。局部理想由任何达到此界的标量生成。由于 $\|t\|_\infty\le\|tz\|_\infty\le
\|t\|_\infty\|z\|_\infty$，式 (8.4) 的秩一情形给出
 
$$
m_U(s)=-\sum_{v\ \mathrm{finite}} n_v d_v+O(1+h_{\max}(U)).
$$


在满足 $w_v>0$ 的有限多个位处使用基 $\sigma(\alpha_v,\beta_v)$，在共振处使用基 $\sigma(\lambda,\mu)$，其他地方使用坐标基。令 $c_v(z)$ 为 $z$ 在此基中最后一个非零系数，$A_v$ 为该系数在格中的对数界。系数界非增，故 $A_v$ 是对应于 $z$ 的非零系数的界中最小的。具体地，对 $V=\sigma^{-1}U$，
 
$$
\begin{array}{lc|cc}
 \text{place} & \text{direction }V_0 & A_v\ (V=V_0) & A_v\ (V\ne V_0)\\ \hline
 \text{weighted} & E\alpha_v & s w_v/2 & -\rho s w_v/2\\
 \text{resonant} & E\lambda & a\log p & 0
\end{array}
$$

其他处为 $A_v=0$。在使用其的位处每个基都是幺模的。因此只需使 $\log|t|_v+\log\|z\|_v\le A_v$，而对最后一个非零系数的约束是必要的。于是
 
$$
A_v-\log\|z\|_v-\theta_v\le d_v
                  \le A_v-\log|c_v(z)|_v ,
$$

其中舍入误差 $\theta_v$ 在固定旗处有界，其他处为零。

上界涉及许多素数，但系数形式来自一个固定有限列表。对每个在 $U$ 上非零的这种形式 $c$，乘积公式给出
 
$$
\sum_{v\ \mathrm{all}} n_v\big|\log|c(z)|_v\big|
  =2\sum_{v\ \mathrm{all}} n_v\log^+|c(z)|_v
  \le 2h_{\max}(U)+O_c(1).
$$

事实上，在有限集之外有 $|c(z)|_v\le C_v'\|z\|_v$，常数 $C_v'=1$。因此按所选形式对各位置分组，给出
$\sum_v n_v d_v=\sum_v n_v A_v+O(1+h_{\max}(U))$
在有限位上的求和。旗和从 $-sW/2$ 开始（差 $O(\delta s)$），并在每次匹配的旗处加上 $s n_v w_v$。对共振，把式 (8.3) 应用于 $a\,\mathbf 1_{E\lambda=V}$。这种形式的剖面只有有限多个可能，故误差关于 $V$ 一致。这就证明了式 (8.6)。

**一段的长度。**
取一段具有公共最短线 $U$ 的有限坏指标序列。令 $s,s'$ 为第一带与最后带的下端点。在第一带上对一条最短行计算 $h_{\max}(U)$。阿基米德贡献至多为 $l_1(s)$，有限旗至多贡献 $sW/2$，而由式 (8.3) 总极点额度为 $O(s)$。因此 $h_{\max}(U)=O(s)$。在最后带上，稳定性给出 $M(\sigma^{-1}U)\le W/2+\Delta'$。式 (8.6) 现在给出
 
$$
-s'\Delta'-O(s)-O(\delta s')-o(s')
       \le m_U(s')=l_1(s')<-s'(\Delta'+\epsilon/2).
$$

先取 $\delta$ 充分小，再取 $s$ 充分大。我们得到 $\epsilon s'/4\le O(s)$。由于每一步把下端点乘以固定因子 $\rho>1$，这就界定了每个这种段的长度。容许两个独立短行的指标因而无界且间隙有界，完成了证明。 □

**注 8.7（秩二格的尖锐性）**　设一条固定线 $V$ 承载一半质量，或在此计算中允许它超过一半。置 $\tau=M(V)-(W/2+\Delta')\ge0$。由式 (8.6)，
 
$$
m_{\sigma V}(s)=-s(\Delta'+\tau)+O(\delta s)+o(s).
$$

若一条最短行落在 $\sigma V$ 上，则它为 $l_1(s)$，且式 (8.5) 决定 $l_2(s)$。否则由独立性 $l_2(s)\le m_{\sigma V}(s)$，而 $l_2(s)\ge(l_1(s)+l_2(s))/2$。对固定 $\tau>0$，在 $\delta$ 小且 $s$ 大时后一种情形不可能。对 $\tau=0$，它的两个界在所指精度内一致。在所有情形下
 
$$
l_2(s)=-s(\Delta'-\tau)+O(\delta s)+o(s).
$$

因此在等号处，对每个固定容差与所有充分小的 $\delta$，两个行在每个充分高的带上都可用。严格的过量会阻止对任意小容差获得所需的节省。

## 8.3　带滤过行的中性替换

在式 (5.1) 中，单个检验确定每个有限位处的读数。我们希望使用 $v$ 处的旗 $F_{vh}$，并在无穷远处把块 $h$ 上的坐标抽头深度降低 $\Delta_h$。引理 8.6 的短行实现这两项改变。我们将用这些行上的窗口替换坐标抽头，同时在极限中保持尺度零处的值不变。这推广了 [42, Theorem] 的中性替换。这里一个带可在多个方向上有极点，每个有其自身的阶。我们将用滤过把每个极点匹配到一个具有该阶的射流。

**三个检验。**
使用定理 8.4 的数据，暂时假设 $L_1,\ldots,L_k$ 为整且张成 $E^r$。取有理素数的一个非空有限集 $\mathcal P$。要求它们上方的所有位之集 $\mathcal S_0$（称为*小位*）包含各权的支撑、体积 $D_v(h)$、接触 $C_v(q_i),C_v(d_{il})$ 以及所有 $g(D_{\rm mult})$ 的赋值。由 6.6 节与槽分片的有限性，这是可行的。

选取递减的正块增量 $t_h$，其相继间隙对小位处的定理 6.21 足够大。要求每个间隙（包括到零的最后一个间隙）超过
 
$$
2+2\max_{v,h,j}|w_{vhj}|+2\max_h\Delta_h .
$$

接着为定理选取充分大的 $U$，并取大于 $t_1+1+\max_{v,h,j}|w_{vhj}|$。这些间隙在三个检验中保持块的顺序，并留有单位深度用于射流的转移。

对每个充分大的 $G$，取定理 7.4 中带 $h_*=U$ 的一个校准系统。我们可以假设 $T_M/C_0>T_P>\max_\alpha d_\alpha+U$，其中 $C_0$ 为 (1) 部分的射流供给常数，并假设每个叶与标号的扩大当前带在各包上互不相交。在正尺度处全程取 $\kappa=\kappa_0$。每个检验从定义 7.3 中 $X=(x,y)$ 上的基开始。它包含叶标记、通过 $T_P$ 在 $X\bmod P_L$ 上的前缀抽头，以及通过 $d_\alpha$ 在带撇输出 $X'=(x',y')$ 上的字面抽头。回忆预备在所有输出上通过同一幺模指标变换 $\alpha$ 作用。

在每个指标 $\alpha$ 与批坐标处，增量 $t$ 意指在 $d_\alpha+t$ 处的字面抽头。三个检验都以增量 $U$ 抽头差形式 $x'_i-L_i y'$。每个块 $y'_h$ 上的其余抽头为
 
$$
\begin{array}{ccl}
 \hline
 \text{Test}&\text{Rows applied to }y'_h&\text{Increment on row }j\\
 \hline
 T^0 & I_{r_h} & t_h\\
 T^- & I_{r_h} & t_h-\Delta_h\\
 T^v & F_{vh} & t_h+w_{vhj}\\
 \hline
\end{array}\qquad(8.9)
$$

当权在 $v$ 处消失时，幺模性使 $T^v$ 等价于 $T^0$。

用 5.1 节的伸缩约定，记 $C(T)$ 为尺度零处的值，$\overline W_v(T)$ 为 $v$ 处（尺度 $\kappa_0>0$）的均值。对槽剖面 $f$，$C(f)$ 仍表示接触形式。检验值与约定 7.2 中一样是相对于背景的增量，除以 $A b\omega_0$。令 $\mathcal A_\infty$ 为式 (5.1) 中 $X$ 上的标记对阿基米德代价 $F(T)$ 的贡献，取同样的归一化。对每个旧标记使用模式 M。对当前标记，使用定理 5.1 的式 (5.3)，对每个 $(\alpha,i,l)$ 把 $b$ 个坐标分组，其中 $Y$ 由式 (7.2) 中均方根的上界给出。

**命题 8.8（中性替换）**　对每个这样的校准系统、每个 $1\le L\le L_*$ 以及任意有限位有限集 $\mathcal S\supseteq\mathcal S_0$，式 (8.7) 的检验满足
 
$$
\sum_{v\in\mathcal S} n_v
      \big(C(T^0)-\overline W_v(T^v)\big)
 \le C(T^-)-C(T^0)+\mathcal A_\infty .\qquad(8.10)
$$


**证明**　固定 $G,L$、该校准系统与 $\mathcal S$。对任意大的完全分裂素数 $P$，我们将构造一个带有短行上窗口的检验 $T^*$，并证明
 
$$
0\le \delta_P:=C(T^0)-C(T^*)=O(P^{-1}).\qquad(8.11)
$$

各行的分母会在式 (5.1) 中引入许多额外位。在 $p$ 上方的每个这样的位处，我们将缩放深度，把损失界定为 $O((\log p)/p)$ 乘以 $\delta_P$。对固定的对数带长度，总加权损失随后至多为 $O(\delta_P\log P)=o(1)$。

**一个公共周期。**
为证明式 (8.8)，我们将把一个坐标与一个模 $P$ 的新标号比较。在 $P$ 上方的一个位处，若其带覆盖长度为 $\log P$ 的完整周期，则每个共轭可对应一个剩余数字。我们使用相对频率 $u$，故实际频率为 $\kappa_0 u$。

固定 $0<\eta<1/3$，并对所有 $(h,\sigma)$ 在引理 8.6 中选取充分小的 $0<\delta<\log 2$，其中 $\rho=\exp(\delta)$ 且 $(1-\rho^{-1})\max_h\Delta_h\le\eta$。对每一对保留带 $[s,\rho s]$、$s=\rho^n$，该引理在其上给出对数大小至多为 $s(-\Delta_h+\eta)$ 的基。我们需要在 $E$ 中完全分裂的任意大素数 $P$，使对每一对，其 $P$ 上方的 $O_\delta(\log P)$ 个带在对数频率中覆盖 $\R/(\log P)\Z$。该素数必须对所有对都有效，尽管它们的带选择可以不同。

以下是 [42, Lemma] 对这个有限族的论证。对固定的一对，由有界间隙，对数中心 $(n+1/2)\delta$ 的 $\delta/8$-邻域之并在正半轴上有正下密度 $d$。若对数圆上某点最终与所有中心的距离至少为 $\delta/4$，则称 $P$ 为例外的。该点周围长度为 $\delta/8$ 的区间的周期指示函数在该并的尾部消失。这些指示函数在 $[0,X]$ 上（当 $X\to\infty$ 时）有极限均值 $\delta/(8\log P)$，且在极限中两两不相关。对互异素数，周期之比为无理数，故圆的乘积的每个非平凡 Fourier 特征沿平移均值为零。这给出等分布，从而给出关于两个区间指示函数的断言。

因此，这些指示函数的有限和若极限均值为 $\mu$，其极限方差至多为 $\mu$，且由于在尾部消失而至少为 $d\mu^2$。故 $\sum_P1/\log P$ 在例外素数上收敛，即使对所有对取并之后也如此。由 [42, Lemma(i)] 对恒等类，它在完全分裂素数上发散。对每个剩余的完全分裂素数，在圆上取 $\lceil4\log P/\delta\rceil$ 个等距点。在每个点的 $\delta/4$ 内选取一个中心，取 $s\ge P$。圆上每一点于是都在某个所选中心的 $\delta/8+\delta/4<\delta/2$ 以内，故各带覆盖整个圆。

通过只替换式 (8.7) 中的附加块抽头，从 $T^0$ 形成 $T^*$。对每个 $(h,\sigma)$、每个所选带以及该带上的每个基行 $\chi$，在每个指标与批坐标处读出
 
$$
\chi\,\sigma(y'_h)\quad\text{on }[s,\rho s]
                     \quad\text{at top }d_\alpha+t_h
$$


**一行所需的深度。**
为把这些窗口与坐标窗口比较，在输出扇区上取输入 $z_j$，清除任何分母后在零处抽头。在 $t(u)$ 处、对 $a_j\in E$ 满足 $\sum_j a_j z_j$ 的一个窗口，由输入上连线 $a_j\ne0$ 处、顶为
 
$$
\begin{cases}
      t(u)+\log|a_j|_v/u & \text{at }v\text{ with scale }\kappa_0,\\
      t(u) & \text{at scale zero}.
 \end{cases}
$$

的窗口供给。事实上，对整输入，用公分母 $D$ 清除系数。按 $Da_j$ 拉回并使用可加性，如 [40, Theorem] 与 [42, Section] 中那样。正尺度处的移位为 $(-\log |D|_v+\log|Da_j|_v)/u$，而在尺度零处赋值消失。若 $D_j$ 清除 $z_j$，则把此计算应用于带系数 $a_j/D_j$ 的 $D_jz_j$，恰好加上经由 $D_j z_j$ 读出 $z_j$ 的调整 $-\log|D_j|_v/u$。对整输入，我们可以把负顶截断为零，而字面抽头供给直到其自身深度的每个窗口。

**恢复尺度零处的值。**
在尺度零处，标量规则适用于每个基及其逆。因此在所选带上，所加窗口等价于 $\sigma(y'_h)$ 上的坐标窗口。特别地，$T^0$ 供给 $T^*$，故 $\delta_P$ 是恢复块抽头的代价。我们将用所选带与基一致地界定这一代价。

我们使用 [42, Lemma, Lemma] 的瓷砖论证。向一个大独立瓷砖添加一个有界坐标，几乎不增加其字母表大小的对数。然而对一个和的抽头必须同时支付该瓷砖窗口以及该坐标上仍缺失的信息。

逐个恢复抽头。固定 $y'_h$ 的一个坐标 $y$ 及其顶 $t=d_\alpha+t_h$。在一个零尺度极限系统中，记 $b_y$ 为在那里抽头 $y$ 仍需的代价（在系统归一化之前）。取与一个在零处抽头的输出类型独立变量 $z$ 的乘积。其字母表是 $\mathcal O$ 中的瓷砖，其在固定整基中的坐标从 $0$ 到 $P-1$。

在与 $\sigma(y)$ 相同的带上，对全部 $\sigma(z)$ 的窗口列表（顶为 $t$），在瓷砖初始抽头之上的零尺度代价为 $\omega_0 t e\log P$。为得下界，在 $v\mid P$ 处的一个正尺度极限系统中工作。对每个 $\sigma$，在投影端点处切开对数圆，并把每片一次提升到所选带。这为 $P$ 给出一个对数长度为 $\log P$ 的完全简单带。由完全分裂与孙子定理，$z$ 在各位 $\sigma^{-1}v$ 处的剩余把该瓷砖双射地等同于 $e$ 个独立剩余字母表。把每个共轭的列表限制到其完全简单带。我们现在在相应剩余的一个提升上得到 $\sigma$ 处的第一层。该提升可依赖于所有剩余。对这个有限列表，按式 (6.11) 选取公共精度。由定理 6.8(iii)、(vi)，联合代价为式 (6.13) 中表达式的 $\omega_0$ 倍，给出 $\omega_0 t e\log P$，其中每个剩余对应一项 $\omega_0 t\log P$，在任意能量处成立。支配把此下界移交给完整整列表的零尺度值，而在 $t$ 处对 $z$ 的抽头给出反向界。每次伸缩时对数圆只是被平移，报告因子恢复深度 $t$。

令 $b_+$ 为在乘积中于 $t$ 处抽头 $y+z$ 的零尺度代价。和抽头通过减去 $y$ 上的窗口来供给瓷砖窗口。因此我们可以先附着瓷砖窗口而不改变总增量 [40, Proposition]。它们的自变量只涉及 $z$，使两个因子保持独立。由解耦 [40, Lemma]，和抽头的剩余代价至少为 $b_y$。事实上，我们可以在一个足以区分所有和值（在把瓷砖输入置零前后均如此）的整数模下作加法。

若 $M$ 界定 $y$ 的整基坐标的绝对值，我们得到
 
$$
\omega_0 t e\log P+b_y\le b_+
                   \le \omega_0 t e\log(P+2M).
$$

对上界，和在零处抽头，具有完整输出类型并至多取 $(P+2M)^e$ 个值。因此锥抽头界 [40, Proposition] 直接适用。带撇坐标的范围在 $P$ 增长时固定。对 $b_y\le\omega_0 t e\log(1+2M/P)$ 求和、归一化并取均值，就证明了式 (8.8)。

**无穷远与 $\mathcal S$ 中的位。**
检验 $T^*$ 的顶为常数。用标记代价 $\mathcal A_\infty$ 与对新窗口的模式 R 应用式 (5.1)。除 $\mathcal S$ 外，再包含至少对一个所选带共振的素数上方的所有位之集 $\mathcal H$。由 $\Lambda_{h,\sigma}(s)$ 的定义，这些集覆盖每个分母。对大的 $P$，它们互不相交，因为共振的 $p$ 满足 $p\ge P/u_{\max}$。

在无穷远处，$y'_h$ 的有限范围与 $\chi$ 上的界，允许在每个嵌入处使用同一个对数大小界 $V=s(-\Delta_h+\eta)+K$，其中 $K>0$ 独立于 $P,s$。$s\le u\le\rho s$ 处的移位满足
 
$$
\frac Vu\le -\Delta_h+(1-\rho^{-1})\Delta_h+\eta+K/P
             \le -\Delta_h+3\eta
$$

对大的 $P$ 成立，包括 $\Delta_h=0$ 的情形。于是由 $T^-$ 通过把 $3\eta$ 加到其块增量上所得的 $T^-_\eta$，在尺度零处供给修改后的窗口。在归一化之前，模式 R 中的代价为每窗口 $\omega_0(\log 5)/s$ [42, Equation]。总计为 $O_\delta((\log P)/P)$。由定理 5.1，这些额外窗口不改变对标记代价的界。

在 $h$ 上有非零权的 $v\in\mathcal S$ 处，用旗行写 $\chi=\sum_j a_j\sigma(F_{vh})_j$。$T^v$ 的抽头也在相同深度给出共轭旗值上的抽头。格条件给出
 
$$
\log|a_j|_v\le s\min(w_{vhj},\rho w_{vhj})\le u w_{vhj}.
$$

因此正尺度标量规则供给每个新窗口。在 $v\in\mathcal S$ 处权为零的块上，各行是局部整的，且 $T^v$ 供给坐标抽头。因此 $\overline W_v(T^*)\le\overline W_v(T^v)$ 在 $\mathcal S$ 上成立。

**额外位。**
所选带不有关于 $P$ 的频率上界。因此我们需要一个损失估计，能够在不计数 $\mathcal H$ 下方素数的情况下求和。仿照 [42, Lemma, proof of Theorem]，我们将把 $v\mid p$ 处的损失界定为 $z_p\delta_P$，其中
 
$$
z_p=\frac{m\log p}{p u_{\min}}\in(0,1)
$$

对大的 $P$ 成立。在 $z_p T$ 中，把所有位点（包括背景的位点）与所有顶乘以 $z_p$，保持频率与 $\kappa_0$ 固定。这与 5.1 节的单位改变不同。我们证明 $z_pT^0$ 在 $v$ 处的每个正尺度极限系统中供给 $z_pT^*$。

在 $p$ 处无共振的任意带上，局部整性与缩放后的坐标抽头就足够。固定 $(h,\sigma)$ 的一个共振带 $[s,\rho s]$ 并置
 
$$
I=[s/p,\rho s/p],\qquad g=\phi_v^{-1}\sigma,\qquad
          a=z_p(d_\alpha+t_h).
$$

这里对大的 $P$，$p$ 非分歧，且槽数据在 $g$ 处 $I$ 的内点上为常数。考虑那里指派到块 $h$、阶为 $q$ 的一行，其首限制为 $r'$。相应的极点生成元为 $p^{-q}\sigma(r')$，且 $1\le q\le m$。它在 $a$ 处的窗口要求通过
 
$$
a+H(u),\qquad H(u)=\frac{q\log p}{u}\le z_p
                              \qquad(u\in pI).
$$

在 $\sigma(r'y'_h)$ 上的窗口。我们说明如何从 $I$ 上的射流得到这一额外高度。

对大的 $P$，所有固定的行变换与限制在 $p$ 之上都是整的。我们可以用一个与 $p$ 互素的固定整数全局清除其分母，该整数在局部射流上以单位作用，并在 $v$ 处对窗口给出零移位。对局部比较，在 $\mathcal O/p^{L'}$ 上以公共精度工作。具体地，用整数 $n'\ge1$ 把所有能量界定为 $n'\log p$，包括从零起度量的最终窗口。取 $L'\ge m+n'-1$ 与根指标 $m'>L'$，满足 $p^{m'-L'}\ge n'$，如阶界 $J=m$ 下的式 (6.11) 所需。

由定理 7.4(1)，$z_p T_M$ 处的当前标记通过 $z_p(d_\alpha+U)$ 在 $x'_i$ 上于 $g$ 处供给阶 $q_i$ 的射流，因为 $T_M/C_0>d_\alpha+U$。减去被抽头的差就给出 $L_i y'$ 上的这些射流。把指派到 $y'$ 的行写成其两种描述：
 
$$
\sum_{i:\,q_i\ge q} b_i L_i y'
          = r'y'_h+\sum_{h'<h} r_{h'}y'_{h'} .
$$

由层 $q$ 上张成的保持，限制 $q_i\ge q$ 成立。右侧的更早块通过至少 $a+z_p$ 被抽头，且 $z_p(d_\alpha+U)>a+z_p$。因此阶规则、标量规则与加法规则通过 $a+z_p$ 在 $r'y'_h$ 上供给阶 $q$ 的射流。用块 $h$ 上的坐标抽头（定理 6.8(i)、(ii)）把其底升至 $a$。

例如，在 $(q_1,q_2)=(1,2)$ 的例 8.2 中，第二个块使用 $2y'_2=L_2 y'-y'_1$。虽然第一个块阶为一，$y'_1$ 上的字面抽头足够深，可以在阶二处减去它。因此我们在 $2y'_2$ 上保留两层。

在频率 $u/p$ 处，我们现在可以使用 $a$ 之上的高度 $H(u)$。在频率 $u$ 处，同一高度具有能量 $q\log p$，即从未分歧 Frobenius 的阶 $q$ 到阶一的完整额度。图 8.1 说明了这一转移。

![图 8.1：从射流到窗口的一步，按 $H(u)<z_p$ 绘制。底及其上方所用的高度保持固定。频率乘以 $p$，恰好给出容许系数 $p^{-q}$ 所需的能量。](./img/abs-fig8-1-jet-window.png)

在底 $a$ 处，式 (6.12) 取 $j=q$ 与 $r=k=1$，由于 $\phi_v g=\sigma$ 给出
 
$$
J_1(\sigma,pI,a+H)
       \le J_q(g,I,a+H(p\,\cdot)) \le J_q(g,I,a+z_p).
$$

由定理 6.8(iii)，第一个探针是 $\sigma(r'y'_h)$ 上升高底之上的普通窗口。$y'_h$ 上的抽头在 $a$ 处供给共轭自变量，故我们也得到从底零起的窗口。由标量规则得到极点生成元所需的窗口。

最后在此槽处用坐标行把所有首限制补成一个 $E$-基。它们独立，且跨所有槽只需有限多个补全。对大的 $P$，共轭基在 $v$ 处是幺模的，因为其行列式在那里是单位。在此基中，$\chi$ 上的格条件允许每个 $\sigma(r')$ 上取 $p^{-q}\mathcal O_v$ 中的系数，而在补充行上只允许整系数。由于基与 $\chi$ 都属于 $E$，这些系数也属于 $E$。这就证明了 $\chi\,\sigma(y'_h)$ 上整个窗口的供给，从而证明 $z_pT^*$ 的供给。

**求和并去掉替换。**
对 $z_pT^*$ 与 $(1-z_p)T^*$ 应用衰退，然后对整检验 $z_pT^0$ 使用刚证明的供给与支配 [42, Theorem]。衰退允许分母。由约定 7.2，被减去的值关于背景尺度线性。对每个这样的尺度，背景的值在零尺度与正尺度极限系统中一致。因此尺度零处的齐性给出
 
$$
\begin{aligned}
 \overline W_v(T^*)
 &\le \overline W_v(z_p T^*)+(1-z_p)C(T^*)\\
 &\le z_p C(T^0)+(1-z_p)C(T^*)=C(T^*)+z_p\delta_P .
 \end{aligned}
$$

对一个带，每个共振的 $p$ 都位于 $[s/u_{\max},s/u_{\min}]$ 中，这是一个固定对数长度的区间。因此由 [42, Lemma(ii)] 用整个群对该带得 $\sum_p z_p=O(1)$。由于 $\sum_{v\mid p}n_v=1$，对 $O_\delta(\log P)$ 个所选带求和给出 $\sum_{v\in\mathcal H}n_v z_{p_v}=O_\delta(\log P)$，其中 $p_v$ 是 $v$ 下方的素数。因此 $\mathcal H$ 对式 (5.1) 左端的贡献从下方被 $-O_\delta(\delta_P\log P)=o(1)$ 界定。

合并该式中所有位处的界，得到
 
$$
\sum_{v\in\mathcal S} n_v\big(C(T^*)-\overline W_v(T^v)\big)
 \le C(T^-_\eta)-C(T^*)+\mathcal A_\infty+o(1).
$$

在固定 $\eta,\delta$ 下令 $P\to\infty$。由于 $\mathcal S$ 固定，式 (8.8) 在两边把 $C(T^*)$ 替换为 $C(T^0)$。现在令 $\eta\downarrow0$。由固定字母表上的抽头界，把有限多个块顶增加 $3\eta$ 花费 $O(\eta)$。这给出式 (8.10)。 □

## 8.4　图度量与阿基米德项

命题 8.8 中 $P$ 与 $\eta$ 处的极限是在固定 $G,L$ 下取的。因此有限集 $\mathcal S$ 可随 $G$ 变化。现在我们对式 (8.10) 的右端关于 $1\le L\le L_*$ 取平均，记此平均为 $\langle\cdot\rangle_L$，并令 $G$ 增长。我们将看到零尺度值的下降如何支付无穷远处标记的主项。

**差形式之后的度量。**
在每个嵌入处，式 (7.2) 中的预测器给出 $x_i$ 上坐标行的正交长度 $\exp(B_i/e)$ 以及 $y_j$ 上的 $1$。在 $T^0$ 与 $T^-$ 中，Gram–Schmidt 的前几行都是差形式 $x_i-L_i y$。两行在图 $x_i=L_i y$ 上一致，当且仅当其差位于这些形式的张成中。投影掉该张成给出最小行范数的延拓。等价地，对偶列范数限制到该图上，如 [42, Lemma] 的证明中那样。它变为
 
$$
\left(\|y\|_2^2+
             \sum_i \exp(-2B_i/e)\,|L_i y|^2\right)^{1/2}.\qquad(8.12)
$$

我们称 $y$ 上的对偶行度量为*图度量*。直到 8.6 节，都用此度量来计算 $G_h,S_v$，并取 8.1 节的相继块商。

**块深度一个单位花费什么。**
在带定理 7.4(3) 枢轴扣除的预测器中，块 $h$ 上公共增量的系数（在关于 $L$ 平均之前）为
 
$$
r_h e(\bar W-\log P_L)+eG_h-B_h .
$$

宽度项计入 $r_h$ 个坐标。对数剩余长度之和为 $eG_h$，因为更早的块已在图度量中被投影掉。对枢轴扣除，在块上对式 (7.1) 求和。各层的维数差伸缩为式 (8.1) 中的那些。因此
 
$$
\sum_{j\text{ in block }h}\beta_j
                         =\int Q_h\,dB=B_h .
$$

基与差形式上的增量在两个检验中一致。把每个块系数乘以 $-\Delta_h$，取平均并利用来自式 (8.2) 的 $e\sum_h r_h\Delta_h=\sum_iR_i$，给出
 
$$
\begin{aligned}
 \big\langle C(T^-)-C(T^0)\big\rangle_L
    ={}&-\big(\bar W-\langle\log P_L\rangle_L\big)\sum_i R_i\\
       &+\sum_h\Delta_h(B_h-eG_h)+o(1).
 \end{aligned}\qquad(8.13)
$$


**标记的联合代价。**
记 $\bar\ell_l=\operatorname{avg}_\alpha\ell_{\alpha l}$ 为叶 $l$ 上旧带的平均名义对数长度。我们断言
 
$$
\mathcal A_\infty\le
 \bar W\sum_i R_i+
 \sum_{i,l}\frac{1}{c_l}
   \left(\mathcal W(d_{il})+C(d_{il})
                      +\frac{R_{il}\bar\ell_l}{e}\right)+o(1).\qquad(8.14)
$$

旧标记本身贡献 $o(1)$。事实上，相对单位中的倒数下频率至多为 $\exp(-G+\epsilon)$，而 log 长度上的正下界使 $\psi$ 在模式 M 中有界 [42, Equation]。每坐标有 $O(G)$ 个旧标记，对数大小为 $O(G^{100})$，且扇区质量与 $\omega_0$ 之比有界。

对非空当前组 $(\alpha,i,l)$，令 $J$ 为其扩大后的相对带（包括自同构标号），$J^0$ 为名义列表。对大的 $G$，固定标号的各片仍有互不相交的内部，因为原片是极大的。在频率中乘以 $c_l$ 把倒数坐标伸缩 $1/c_l$ 倍。因此
 
$$
A(J^0)=A(d_{il})/c_l,\qquad
       R(J)=R_{il}/c_l+O(\epsilon).
$$

由式 (7.2)，我们可以取
 
$$
\log Y=c_l W_\alpha+\frac{\ell_{\alpha l}+B_{il}}{e}
           +\frac{D_E}{2}-\frac12\log(2\pi\exp(1))+o(1).
$$

事实上中心化只会减小均方。该界一致地趋于无穷。

定理 5.1 把组代价除以 $b\omega_0$ 界定为
 
$$
\frac{\omega_l}{\omega_0}
          \big(R(J)\log Y+A(J^0)+o(1)\big),
$$

其中 $\omega_l$ 是叶质量。对每个 $i,l$，标号与片数为固定，端点趋于 $J^0$ 的端点。误差关于 $\alpha$ 一致，因为该定理中的误差独立于其余检验数据。为用 $R_{il}/c_l$ 替换 $R(J)$，我们必须控制乘以 $\log Y=O(G^{100})$ 后的误差。由 7.1 节，$\epsilon=\exp(-(\log G)^2)$ 与 $\omega_l/\omega_0-1$ 都比 $G^{-1}$ 的任何幂衰减更快，故即使在此乘法之后两个误差都是 $o(1)$。因此该组至多贡献
 
$$
\frac{1}{c_l}\left[
       R_{il}\left(c_l W_\alpha+
                    \frac{\ell_{\alpha l}+B_{il}}{e}
                      +\frac{D_E}{2}\right)+A_\Gamma(d_{il})
                    \right]+o(1).
$$

由于 $d_{il}^2=d_{il}$，括号中与 $W_\alpha,\ell_{\alpha l}$ 无关的项之和为 $\mathcal W(d_{il})+C(d_{il})$，由 8.1 节。空组贡献零。关于 $\alpha$ 取平均并使用 $\sum_l R_{il}=R_i$，得到式 (8.11)。

在式 (8.10) 与 (8.11) 中，$\bar W$ 的系数相消。有限位仍须恢复前缀贡献 $\langle\log P_L\rangle_L\sum_i R_i$、旧长度 $\bar\ell_l$ 与叶接触 $C(d_{il})$。

## 8.5　有限位与图度量

保留 8.3 节的整张成行与校准包，在有限位处取 $\kappa=\kappa_0$。置
 
$$
\mathscr L_v=C(T^0)-\overline W_v(T^v),\qquad R_*=\sum_i R_i .
$$

把式 (8.10) 与 (8.11) 上界中的前缀项、叶接触项与旧带项合并为
 
$$
\mathcal B_L=R_*\log P_L+
   \sum_{i,l}\frac{1}{c_l}
      \left(C(d_{il})+\frac{R_{il}\bar\ell_l}{e}\right).
$$

我们将通过在式 (8.10) 的有限侧从下方界定 $\langle\sum_{v\in\mathcal S} n_v\mathscr L_v\rangle_L$ 来恢复 $\langle\mathcal B_L\rangle_L$。集合 $\mathcal S$ 可随 $G$ 增长。

我们改造 [42, Sections 14.3–14.6] 的论证。大素数处的一次 Frobenius 步将计入旧长度 $\bar\ell_l$。在 $\mathcal S_0$ 的固定位处，我们将通过度量前述内部的重叠来恢复叶接触与前缀项。为计入射流与行抽头在前缀*之上*共享的内容，我们将把它们的公共探针转移到独立包 $Z$。

**只使用深度的一部分。**
Frobenius 规则中的能量界把我们可以在大素数 $p$ 处转移的高度限制在阶 $(\log p)/p$。校准给出前述在全深度处的零尺度代价。下一引理让我们在完整比较中使用在约化深度处的节省，其误差正比于所用的比例。

**引理 8.9（约化深度）**　在 8.3 节的校准包系统中，令 $Y$ 为 $T^0$ 或 7.1 节中增量界为 $U$ 的混合检验。对 $T^0$ 使用 $X$ 上的前述，对混合检验使用 $X,Z$ 上的两个前述。取标记与前缀顶 $0\le m_*\le T_M$、$0\le t_*\le T_P$，并置
 
$$
s=\max\{m_*/T_M,t_*/T_P\}>0 .
$$

令 $Y_*$ 由在这些约化顶处的前述读数组成，且所有背景位点按 $s$ 缩放。记它们在系统归一化中的个体容量之和为 $\mathcal A_*$。按每坐标与单位扇区质量，一个标记贡献其扩大对数长度的 $m_*$ 倍，一个前缀贡献 $t_* e\log P_L$。对所有充分大的 $G$，关于这些选择与 $v$ 一致有
 
$$
C(Y)-\overline W_v(Y)
 \ge \mathcal A_*-\overline W_v(Y_*)-sG^{110}.\qquad(8.15)
$$


**证明**　如 [42, Lemma]，把 $Y,Y_*$ 视为位点与顶的向量，包括背景尺度。在 $Y_*$ 中把 $Y$ 的所有进一步抽头置零，它们在那里被供给。由约定 7.2，衰退 [42, Equation] 与凸性适用于增量值，因为被减去的背景值对两个极限系统是公共的，且关于背景尺度线性。利用 $Y-Y_*=(1-s)Y+s(Y-Y_*/s)$ 给出
 
$$
\overline W_v(Y)
 \le \overline W_v(Y_*)+C(Y-Y_*)
 \le \overline W_v(Y_*)+(1-s)C(Y)+sC(Y-Y_*/s).
$$


令 $\mathcal A$ 表示前述容量之和的完整值。定理 7.4(2) 与乘积可加性给出 $C(Y)\ge\mathcal A-o(1)$。在 $Y-Y_*/s$ 中，背景位点位于原点，标记顶与前缀顶为 $T_M-m_*/s$ 与 $T_P-t_*/s$，由 $s$ 的选择二者都非负。因此由个体容量的线性性，前述代价至多为 $\mathcal A-\mathcal A_*/s$。为供给其他每个抽头，只需把所有无撇输出抽头到 $2G^6>\max_\alpha d_\alpha+U$。在这个公共深度处，我们可以计算带撇输出及其所有线性组合。由定义 7.3，即使所有背景位点都在原点，输出也在零处抽头。在固定整基中，每个无撇坐标的值域的对数大小为 $O(G^{100})$，由其所有嵌入处的界得。因此除以 $A b\omega_0$ 后，由抽头界 [40, Proposition]，这些进一步抽头的总代价为 $O(G^{106})$。于是
 
$$
s\big(C(Y)-C(Y-Y_*/s)\big)\ge\mathcal A_*-sG^{110},
$$

这证明了式 (8.15)。 □

**大素数处的旧带。**
使用相对频率中的名义叶带，省略端点扩大。令 $\mathcal S_1$ 为所有素数 $p$ 上方位点之集，在其中某个旧带 $D'$ 与某个 $x_i$ 包的同一叶上的某个当前带 $I$ 相遇于 $pI$。在固定 $G$ 处该集有限。旧频率超过 $\exp G$，而当前带位于 $(0,\infty)$ 的一个固定紧子区间中。因此 $\log p\ge G-O(1)$，故对大的 $G$，所有这些素数都非分歧，且 $\mathcal S_1$ 与 $\mathcal S_0$ 不相交。在这些位处 $T^v$ 与 $T^0$ 等价。我们断言关于 $L$ 一致地有
 
$$
\sum_{v\in\mathcal S_1} n_v\mathscr L_v
     \ge \sum_{i,l}\frac{R_{il}\bar\ell_l}{e c_l}-o(1).\qquad(8.16)
$$


若没有当前带，两个和都为零。否则对所有当前叶带的倒数频率选取固定界 $K_0$。在 $\mathcal S_1$ 处的 $v\mid p$，应用引理 8.9，取
 
$$
Y=T^0,\qquad t_*=0,\qquad m_*=K_0\,\frac{\log p}{p}.
$$

在每个正尺度极限系统中先读 $Y_*$ 的当前标记。固定一个指标 $\alpha$ 与该指标处叶 $l$ 上包 $x_i$ 的一个标号为 $\sigma$、带为 $D'$ 的旧标记。记 $g=\phi_v^{-1}\sigma$，其中 $\phi_v$ 为算术 Frobenius。令 $I_g$ 为该叶上标号为 $g$ 的当前带之并。对满足 $pt\in D'$ 的 $t\in I_g$，两个标记都达到高度
 
$$
h(t)=\frac{\log p}{pt}\le m_* .
$$

在频率 $pt$ 处此高度具有能量 $\log p$。在底零处的一个公共充分细有限商上，使用定理 6.8(iii)、(v) 的阶一 Frobenius 规则。于是当前标记通过 $\phi_v g=\sigma$ 在该像上供给 $pt$ 处高度为 $h(t)$ 的窗口。我们可以在与旧标记相同的提升上读出这个子窗口。由窗口亏损公式 [40, Proposition, Theorem]，添加此旧标记的代价比其容量少至少
 
$$
\int_{I_g\cap(D'/p)} h(t)\,d\log(pt)
   =\frac{\log p}{p}\int_{I_g}\mathbf 1_{D'}(pt)\,\frac{dt}{t^2}
$$

（按每批坐标与单位叶质量）。在所有当前标记仍在场时逐个添加旧标记。把没有这种重叠的当前标记与所有旧标记的代价用其个体容量界定。$Y_*$ 中的前缀代价为零。

对固定 $\sigma$，每个位恰好选择一个 $g$，即使不同标号的当前带相交。按 $g$ 对各位置分组并固定 $t\in I_g$。如 [42, Equation] 中那样，我们需要对单个 Frobenius 元素的加权素数计数。把 [42, Lemma(ii)] 应用于 $D'/t$ 与单点集 $\{\sigma g^{-1}\}$。对某个 $c_E>0$，
 
$$
\sum_{p\in D'/t}\frac{\log p}{p}
          \sum_{v\mid p} n_v\mathbf 1_{\phi_v=\sigma g^{-1}}
   =\frac1e\int_{D'}\frac{du}{u}
      +O_E\big(\exp(-c_E\sqrt G)\big).
$$

事实上 $p$ 上方的权在其 Frobenius 类内均匀。对大小为 $d$ 的类，由 Lagarias 与 Odlyzko [32, Theorem 1.3, Equations (1.6)–(1.7)] 的密度 $d/e$ 因此要乘以 $1/d$。部分求和给出关于上端点一致的误差，因为下端点的对数至少为 $G-O(1)$ 且域固定。

对 $dt/t^2$ 积分并对 $g$ 求和。$d_{il}$ 的各带乘以了 $c_l$，故
 
$$
\sum_g\int_{I_g}\frac{dt}{t^2}=\frac{R_{il}}{c_l}.
$$

对此叶上各旧带的下界求和给出 $R_{il}\ell_{\alpha l}/(ec_l)$（差可忽略误差）。旧标记类型只有 $O(G)$ 种，且 $\omega_l/\omega_0$ 差可忽略误差等于一。因此求和并除以 $A b\omega_0$，就用 $\bar\ell_l$ 替换 $\ell_{\alpha l}$，并给出式 (8.12) 的主项。

式 (8.15) 中的误差 $sG^{110}$ 每个位进入一次。对给定 $D'$，所有可能素数位于 $\inf D'/b_+$ 与 $\sup D'/b_-$ 之间，其中 $0<b_-<b_+$ 包含当前频率。此素数区间的对数长度就是 $D'$ 的对数加上 $\log(b_+/b_-)$，故由定义 7.3 为多对数级。用整个 Galois 群与 $\sum_{v\mid p}n_v=1$ 的同一素数估计给出
 
$$
\sum_{v\in\mathcal S_1} n_v sG^{110}
 \le K_0 G^{-190}\sum_{D'}
     \sum_{\inf D'/b_+\le p\le\sup D'/b_-}\frac{\log p}{p}
 =O(G^{-189}\,\textup{polylog})=o(1),
$$

其中外层求和取遍各标记类型。这证明了式 (8.12)。

**小位处的比较。**
固定 $p$ 上方的 $v\in\mathcal S_0$。记 $T_X,T_Z$ 为定义 7.3 的两个基。在 $\kappa=\kappa_0$ 处，基 $T_X$ 已在 $X'$ 上供给射流。因此行抽头与前缀之上的射流共享的部分在 $X'$ 上不额外花费。我们如何度量这一节省？

在两个基上都取混合检验 $Y$，其差形式行与旗行取 $T^v$ 的原增量，现在作用于 $X'+Z'$。通过相减，混合抽头揭示 $Z'$ 上的共享读数，而校准的前缀延拓将给出其代价的下界。我们可以在每个 $v$ 处分别选择 $Y$，因为式 (8.10) 中只出现 $X$ 上的检验。如 [42, Equation] 中那样，写
 
$$
\begin{aligned}
 \mathscr L_v
  ={}& \big[C(Y)-\overline W_v(Y)\big]\\
   &+\big[\overline W_v(Y)-\overline W_v(T^v)-C(T_Z)\big]\\
   &-\big[C(Y)-C(T^0)-C(T_Z)\big].
\end{aligned}\qquad(8.17)
$$

我们用叶接触与前缀从下方界定第一个括号，用前缀之上的重叠从下方界定第二个括号。对第三个括号，我们需要零尺度代价变化的上界。

我们在 6.8 节末尾的报告单位中使用命题 6.20 与定理 6.21。在伸缩 $\lambda>0$ 处取基带 $\lambda[1,p)$ 并把深度除以 $\lambda$。这保持式 (6.14) 中的能量。特别地，$(U/\lambda)\sup(\lambda[1,p))=Up$，故式 (6.16) 中相同数目的额外数字在每次伸缩都足够。

*前述。*
我们断言关于 $L$ 一致地有
 
$$
C(Y)-\overline W_v(Y)
 \ge \sum_{i,l}\frac{C_v(d_{il})}{c_l}
                  +R_*\nu_v(P_L)-o(1).\qquad(8.18)
$$

在引理 8.9 中取 $t_*=G^{60}$ 与 $m_*=C_0t_*$，其中标记供给常数 $C_0=3^{\max_l\lambda_l}$ 取自定理 7.4(1)。则对大的 $G$ 有 $s=G^{-190}$，故 $sG^{110}=G^{-80}$。

在每个正尺度极限系统中先读 $Y_*$ 的当前标记。在 $x_i$ 的叶 $l$ 上，它们到名义带的限制是频率 $t$ 处剖面 $d_{il}(g,t/c_l)$ 的阶一射流，由定理 6.8(iii) 得。由命题 6.20，它们在充分细商上的并在每坐标与单位叶质量下的容量为
 
$$
m_* B_{il}-C_v(d_{il})/c_l.
$$

按 $c_l$ 伸缩保持对数长度并把接触积分除以 $c_l$。实际叶上的代价至多为该容量。加上端点边距至多花费其普通窗口容量，故节省 $C_v(d_{il})/c_l$ 保持。

现在加上前缀抽头。由于 $m_*\le s T_M$ 与 $m_*/C_0=t_*$，定理 7.4(1) 在每个无撇的 $x_i$ 上于底零处给出并 $\mathcal J=J(q_i,t_*)$。在模被 $P_L$ 整除且精度足够的公共商上，记 $t_*$ 处的前缀探针为 $b_{\rm pre}$。由满射拉回 [40, Lemma]，其容量为 $t_* e\log P_L$。亏损界与模性 [40, Proposition, Proposition, Proposition] 把添加此前缀的代价按每坐标与单位输出质量界定为
 
$$
\operatorname{cap}(\mathcal J\vee b_{\rm pre})-\operatorname{cap}\mathcal J
 =\operatorname{cap}b_{\rm pre}-\operatorname{cap}(\mathcal J\wedge b_{\rm pre})
 =t_* e\log P_L-R_i\nu_v(P_L).
$$

对最后一个等式应用命题 6.20(i)。事实上 $\nu_v(P_L)=L\log p=O(G^{40})$，故 $t_*$ 关于 $L$ 一致地超过所需线性阈值。$y,Z$ 上的旧标记与前缀至多花费其容量。对节省求和、归一化并取均值，就给出式 (8.15) 中所需的对 $\mathcal A_*-\overline W_v(Y_*)$ 的界，因为 $\omega_l/\omega_0$ 与一之差可忽略。这证明了式 (8.14)。

*前缀之上的重叠。*
记
 
$$
\Pi_v=\sum_h\big(t_h B_h+D_v(h)\big)
      -\int\nu_v\big(g(D_{\rm mult})\big)\,dR-\sum_i C_v(q_i).
$$

这是式 (6.28) 中前缀之上的容量。为在式 (8.13) 中计入它，我们证明
 
$$
\big\langle\overline W_v(Y)-\overline W_v(T^v)-C(T_Z)\big\rangle_L
       \ge \Pi_v-o(1).\qquad(8.19)
$$

该容量给出在新鲜输入上的代价。在 $Z'$ 上，基 $T_Z$ 已存在。为控制在此基之上的代价，我们使用两种附着次序，如 [42, Equation and Figure] 中那样。我们证明混合抽头供给 $Z'$ 上的公共探针。然后我们可以先读此探针，并用解耦估计其余混合抽头的代价。

在一个正尺度极限系统中工作。在每个指标 $\alpha$ 处的元组与每个批坐标上，于底 $d_\alpha$ 处应用定理 6.21，取
 
$$
P=P_L,\qquad H=T_P-d_\alpha=G^{250}-G^6+O(G).
$$

$t_h$ 之间的间隙与 8.3 节中 $U$ 的选择允许使用三角公式。由于 $\nu_v(P_L)=O(G^{40})$，所需深度阈值关于 $L,\alpha$ 一致成立。固定定理 6.21 中充分数目的 $l_0$ 个额外数字，独立于 $G,L$ 与极限系统。为前缀延拓选取固定正整数 $a_0\ge l_0$。取公共模数 $m_{\rm quo}$ 被 $P_{L+a_0}$ 整除，且 $\operatorname{ord}_p(m_{\rm quo}/P_L)$ 大到足以同时满足 6.8 节中的比较以及标记顶 $T_M$ 处引理 7.7 从底零起的供给。此精度可随 $G$ 增长，独立于固定延拓 $a_0$。由定理 6.8，射流在任何更高容许精度下经约化拉回。

在底 $d_\alpha$ 处，令 $b_{\rm pre}$ 为模 $P_L$ 通过 $T_P$ 的前缀。令 $M$ 通过 $T_P$ 在前 $k$ 个坐标上读阶 $q_i$ 的射流，并令 $A_0$ 以 $T^v$ 的增量抽头差形式行与旗行。最后令 $T$ 以增量 $U$ 抽头模 $P_Lp^{l_0}$ 的元组。定理 6.21 的公共探针为
 
$$
Q=(b_{\rm pre}\vee M)\wedge(b_{\rm pre}\vee A_0)
                           \wedge(b_{\rm pre}\vee T).
$$

此交中的每个上界都有不同作用。

1. 在 $X'$ 上，基 $T_X$ 供给 $b_{\rm pre}\vee M$。由于顶公共且矩阵幺模，预备保持前缀。由定理 7.4(1)，当前标记给出通过 $T_M/C_0\ge T_P$ 的射流。把它们顶限制为 $T_P$，并用基底抽头由定理 6.8(i) 把底升至 $d_\alpha$。

2. 在 $X'+Z'$ 上，混合检验利用两个前缀与行抽头供给 $b_{\rm pre}\vee A_0$。因此它在 $X'+Z'$ 与 $X'$ 上都供给 $Q$。由 4.3 节的子群规则，通过相减给出 $Z'$ 上的 $Q$。

3. 在 $Z'$ 上我们有 $b_{\rm pre}\le Q\le b_{\rm pre}\vee T$。由于 $p\in\mathcal P$，我们有 $P_Lp^{l_0}\mid P_{L+a_0}$，且 $U\le H$。因此 $Q$ 介于普通前缀与其模 $P_{L+a_0}$ 通过 $T_P$ 的延拓之间。

令 $\mathbf Q$ 在 $Z'$ 上列出这些探针，$\mathbf F$ 列出延拓后的前缀。由 (ii)，混合抽头之后 $\mathbf Q$ 的代价为零。其自变量是 $Z'$ 的字面约化，而 $Z'$ 已经在两个基上定义。因此由 [40, Proposition]，我们可以在混合抽头*之前*附着 $\mathbf Q$ 的新副本而不改变总代价。新的附着完全发生在 $Z$ 因子中。

使用式 (7.3) 中 $T_Z$ 之上的长度增量 $\ell$ 与代价 $c$。由式 (6.28)，$A b$ 个元组各在归一化前贡献 $\omega_0(\operatorname{cap}Q-\operatorname{cap}b_{\rm pre})
=\omega_0\Pi_v$。因此 $\ell(\mathbf Q)=\Pi_v$，且 (iii) 给出
 
$$
c(\mathbf Q)\ge\Pi_v-\mathcal E,\qquad
 \mathcal E=\ell(\mathbf F)-c(\mathbf F).
$$

事实上亏损界用剩余长度界定完成 $\mathbf Q$ 到 $\mathbf F$ 的代价。此论证不需要带撇元组之间的独立性。

$X$ 与 $Z$ 因子保持独立。由解耦 [40, Lemma]，随后的混合抽头至少花费与把 $Z'$ 输入置零时相同行抽头的代价。此步在一个足以区分其字面值（在代换前后均如此）的有限商中实现这些和。记在报告单位中的个体检验值为 $W_v$，两个相继增量因此给出
 
$$
\begin{aligned}
 W_v(Y)-W_v(T_X)-W_v(T_Z)
     &\ge c(\mathbf Q)+ W_v(T^v)-W_v(T_X),\\
 W_v(Y)-W_v(T^v)-W_v(T_Z)&\ge \Pi_v-\mathcal E .
 \end{aligned}
$$

第二行只通过固定检验的值依赖极限系统，因为前缀延拓的长度固定。因此在取均值之前，我们可以在每个极限系统中分别选择 $Q$。定理 7.4(5) 用 $C(T_Z)$ 替换 $\overline W_v(T_Z)$（差可忽略误差），并在 $L$-平均中把 $\mathcal E$ 的均值界定为 $o(1)$。这证明了式 (8.15)。

*零尺度代价。*
剩下要证明
 
$$
\big\langle C(Y)-C(T^0)-C(T_Z)\big\rangle_L
       \le e S_v+\sum_h t_h B_h+o(1).\qquad(8.20)
$$

把包行堆叠成 $L_\circ$。混合行基
 
$$
\begin{pmatrix}I_k&-L_\circ\\0&\bigoplus_h F_{vh}\end{pmatrix}
$$

是幺模的，且在 $G$ 增长时固定，故最终其所有嵌入元素的绝对值至多为 $G$。由 $t_h$ 中的间隙与权的排序，增量在 $[0,U]$ 中非增排列。

因此定理 7.4(3)、(4) 以相同的包与当前尺度 $\kappa_0$ 适用于 $T^0$ 与 $Y$。比较式 (7.2) 中的两个预测器。差形式行在两个检验中贡献相同。在块 $h$ 上，两者中的增量之和都为 $r_h t_h$，因为 $\sum_j w_{vhj}=0$。这抵消了 $b_L$ 的贡献。投影掉差形式行与前面各块，给出 8.4 节的图度量之商。在此度量中
 
$$
\operatorname{avg}\sum_j\log\operatorname{GS}_j(F_{vh})
       =G_h+\operatorname{avg}\log|\det F_{vh}|=G_h
$$

由单位 $\det F_{vh}$ 的乘积公式。具有公共增量 $t_h$ 的部分因此也相消。剩余的加权对数长度对嵌入与块求和，给出 $e S_v$。各基的代价由乘积可加性相消，而 $T^0$ 中的枢轴扣除由 8.4 节贡献 $+\sum_h t_h B_h$。这给出式 (8.16)。

**求和与相消。**
把式 (8.14)、(8.15) 与 (8.16) 代入式 (8.13)。$\Pi_v$ 中的项 $\sum_h t_h B_h$ 抵消刚计算的枢轴扣除。用权 $n_v$ 在固定集 $\mathcal S_0$ 上求和。对每个 $L$ 及在每个槽处，乘积公式分别给出
 
$$
\sum_{v\in\mathcal S_0}n_v\nu_v(P_L)=\log P_L,\qquad
 \sum_{v\in\mathcal S_0}n_v\nu_v\big(g(D_{\rm mult})\big)
               =\operatorname{avg}\log|D_{\rm mult}|.
$$

事实上所有相关有限赋值都支撑在那里，且 $g$ 置换阿基米德平均中的各嵌入。体积、旗贡献与接触也在 $\mathcal S_0$ 之外消失。

加上式 (8.12) 并置 $\mathcal S=\mathcal S_0\cup\mathcal S_1$。收集在 $\mathcal B_L$ 中的三项现在一同出现，
 
$$
\begin{aligned}
 \left\langle\sum_{v\in\mathcal S}n_v\mathscr L_v\right\rangle_L
 &\ge \langle\mathcal B_L\rangle_L
        +\sum_v n_v\sum_h D_v(h)-e\sum_v n_v S_v\\
 &\quad-\int\operatorname{avg}\log|D_{\rm mult}|\,dR
        -\sum_i C(q_i)-o(1).
\end{aligned}
$$

在式 (8.10) 的右端，$\bar W R_*$ 在式 (8.10) 与 (8.11) 中的两个贡献相消。因此
 
$$
\big\langle C(T^-)-C(T^0)+\mathcal A_\infty\big\rangle_L
 \le\langle\mathcal B_L\rangle_L
   +\sum_h\Delta_h(B_h-eG_h)
   +\sum_{i,l}\frac{\mathcal W(d_{il})}{c_l}+o(1).
$$

在每个 $G,L$ 处用此有限集 $\mathcal S$ 应用命题 8.8，关于 $L$ 取平均，并消去 $\langle\mathcal B_L\rangle_L$。令 $G$ 趋于无穷，就得到图度量中整张成行的比较，
 
$$
\begin{aligned}
 \sum_v n_v\sum_h D_v(h)
 &\le\sum_h\Delta_h(B_h-eG_h)+e\sum_v n_v S_v\\
 &\quad+\sum_{i,l}\frac{\mathcal W(d_{il})}{c_l}
        +\sum_i C(q_i)+\int\operatorname{avg}\log|D_{\rm mult}|\,dR .
\end{aligned}\qquad(8.21)
$$


## 8.6　任意度量与加权框架

在式 (8.17) 中，包行确定度量。为独立地规定它，我们使用式 (8.9) 中平方图范数向线性形式的绝对值平方的分解。用 $R_i>0$ 缩放包行将在归一化后给出式 (8.4) 左边的和。阶零的包供给剩余的平方。三角化后的行可以全程保持固定。

**证明（推论 8.5 与定理 8.4 的证明）**　固定式 (8.4) 中所需的度量与权 $t_i$，取 $I=\{i:R_i>0\}$。在 $I$ 之外一直到端点处阶为零的包可以丢弃。每个满足 $i\in I$ 的 $L_i$ 由正阶槽处的独立性非零。

**实现对偶形式。**
对大的实数 $H$，为 $i\in I$ 选择 $a_i\in E^\times$，使 $a_iL_i$ 为整，且在每个嵌入 $\iota$ 处
 
$$
\iota(a_i)=\exp(H+B_i/e)\,t_i+O(1)\qquad(8.22)
$$

其中 $t_i$ 在 $\iota$ 处取。事实上，若整数 $d>0$ 清除 $L_i$ 的分母，则 $d\mathcal O$ 嵌入为与共轭相容的元组之实空间中的一个满格。在固定基本平行体中的舍入同时给出所有嵌入处的有界误差。目标趋于无穷，故对大的 $H$ 所得标量非零。

在每个嵌入处选取大小为 $r$ 的矩阵 $A_\iota$，使
 
$$
\|A_\iota y\|_2^2
    =\|y\|_*^2-\sum_{i\in I}t_i^2|\iota(L_i)y|^2 .
$$

右端是半正定的，且其矩阵的半正定平方根与共轭相容。逐元素应用格论证，给出整矩阵 $A_H$，在每个嵌入处满足 $\iota(A_H)=\exp(H)A_\iota+O(1)$。

使用行 $a_iL_i$ 及其原有叶。附加 $A_H$ 的行与 $I_r$ 的坐标行，都取空叶与相同的份额。即使 $I$ 为空，坐标行也保证张成。所加的行具有 $B_i=0$。因此坐标行给出式 (8.9) 中欧几里得项的第二份副本，且列上的新图范数满足
 
$$
\begin{aligned}
 \exp(-2H)\|y\|_{*,H}^2
 &=\exp(-2H)\left(2\|y\|_2^2+\|\iota(A_H)y\|_2^2\right)\\
 &\quad+\sum_{i\in I}\exp(-2H-2B_i/e)|\iota(a_iL_i)y|^2\\
 &\longrightarrow\|y\|_*^2 .
 \end{aligned}
$$

收敛是在 Hermitian 形式的空间中。

**缩放的代价。**
对每个固定 $H$ 应用式 (8.17)，在增大 $H$ 之前先在 $G$ 中取完极限。行缩放保持定义 8.1 的每个滤过空间 $V_j$。因此保持相同的三角化基就保持 $Q_h$、首限制、所有局部体积与各稳定性条件。而这些基在包行中的行列式表达式确实会改变。行 $i$ 在一个槽处恰好出现在 $q_i$ 个层上，故新的行列式之积为
 
$$
D_{\rm mult}\prod_{i\in I}a_i^{-q_i}.
$$

由于 $\int q_i\,dR=R_i$，式 (8.18) 给出积分对数的变化为
 
$$
-\sum_{i\in I}R_i\operatorname{avg}\log|a_i|
 =-H R_*-\sum_i\frac{B_iR_i}{e}
       -\sum_{i\in I}R_i\operatorname{avg}\log t_i+o(1).
$$


由对偶性，乘以 $\exp(H)$ 的新行范数趋于所需范数。商度量与 Gram–Schmidt 长度在正定度量处连续变化，例如由 Gram 行列式公式。因此在新图度量中我们有
 
$$
G_h^{(H)}=G_h-r_h H+o(1),\qquad S_v^{(H)}=S_v+o(1).
$$

事实上各权在每个块上之和为零，且在固定有限位集之外消失。由式 (8.2)，$-e\sum_h\Delta_h G_h$ 的变化为 $H R_*+o(1)$，抵消上面的 $-H R_*$ 项。所有对式 (8.17) 有贡献的叶与包剖面都不变。令 $H$ 趋于无穷即证明推论 8.5。取 $t_i=1/(\sqrt{k}\,\|L_i\|)$ 由对偶性可行，因为 $|I|\le k$，并给出定理 8.4。 □

**选取权。**
假设 $I\ne\varnothing$，回忆 $R_*=\sum_{i\in I} R_i$，对 $i\in I$ 置 $p_i=R_i/R_*$，并记 $\mathcal H(p)=-\sum_{i\in I}p_i\log p_i$。由对偶性，选择 $t_i=\sqrt{p_i}/\|L_i\|$ 满足式 (8.4)。它把范数界中的 $(R_*/2)\log k$ 替换为 $(R_*/2)\mathcal H(p)$，其中由 Jensen 不等式有 $\mathcal H(p)\le\log|I|\le\log k$。为利用各行线的相对位置，我们可以在每个嵌入处分别优化。第四部分将在所有嵌入处使用单一权。

**命题 8.10（最优框架权）**　固定一个嵌入。假设 $I\ne\varnothing$。对 $i\in I$，在对偶列范数的正交归一坐标中表示 $L_i$，并令 $P_i=L_i^*L_i/\|L_i\|^2$ 为相应的秩一正交投影。在式 (8.4) 约束下，$-\sum_{i\in I}R_i\log t_i$ 对 $t_i>0$ 的最小值为
 
$$
\sum_{i\in I}R_i\log\|L_i\|
   +\frac{R_*}{2}\left(\mathcal H(p)+
       \max_{\substack{D\succeq0\\ \operatorname{tr}D=1}}
          \sum_{i\in I}p_i\log\operatorname{tr}(DP_i)\right),\qquad(8.23)
$$

其中 $D$ 遍历 Hermitian 矩阵，$\log 0=-\infty$。对任意最大化 $D$，最优权满足
 
$$
\lambda_i:=t_i^2\|L_i\|^2=\frac{p_i}{\operatorname{tr}(DP_i)} .
$$


**证明**　以下所有和都遍历 $I$。约束为 $\sum_i\lambda_iP_i\preceq I_r$，要最小化的量为 $\sum_i R_i\log\|L_i\|-(R_*/2)\sum_i p_i\log\lambda_i$。对式 (8.23) 中的任意 $D$，置 $z_i=\operatorname{tr}(DP_i)$。对数的凹性与矩阵约束给出
 
$$
\sum_i p_i\log(\lambda_i z_i/p_i)
   \le\log\sum_i\lambda_i z_i\le0.
$$

整理即把式 (8.23) 作为下界。

由紧性与上半连续性，最大化 $D$ 存在。与 $I_r/r$ 比较可知其所有 $z_i$ 都为正。对任意秩一正交投影 $P$，在 $s=0$ 处沿 $(1-s)D+sP$ 的右导数非正。因此
 
$$
\operatorname{tr}\left(P\sum_i\frac{p_i}{z_i}P_i\right)
   =\sum_i\frac{p_i}{z_i}\operatorname{tr}(PP_i)\le 1 .
$$

检验每个这样的 $P$ 即证明 $\lambda_i=p_i/z_i$ 的可行性。这些值在两个对数界中都给出等号。$\sum_i p_i\log\lambda_i$ 的严格凹性给出最优 $\lambda_i$ 的唯一性。在成对嵌入处共轭该构造，给出相容的权。 □

若各行 $L_i$、$i\in I$ 两两正交，则最优的 $\lambda_i$ 全等于一。事实上，通过检验其自身直线可知每个至多为一，且所有这些界可以同时达到。此时代价恰为 $\sum_i R_i\log\|L_i\|$。

第二种情形是带其给定质量的各直线在一个 $d$ 维子空间上构成加权紧框架，即对其正交投影 $P_0$ 有 $\sum_i p_iP_i=P_0/d$。则
 
$$
\sum_i p_i\log\operatorname{tr}(DP_i)
 \le \log\operatorname{tr}(DP_0/d)\le-\log d .
$$

每条线都位于该子空间中，故 $D=P_0/d$ 给出等号。最优 $\lambda_i$ 为 $d p_i$，而 $\sum_i R_i\log\|L_i\|$ 之外的代价恰为 $(R_*/2)(\mathcal H(p)-\log d)$。特别地，当所有行都落在同一条线上时，熵界是最优的。

**公共权。**
为 9.1 节，令 $\Lambda\ge1$ 在每个嵌入处界定从欧几里得 $\C^k$ 到整个行空间的映射（把第 $i$ 个单位向量送到 $L_i$）的算子范数。由对偶性，在每个嵌入处
 
$$
\sum_{i=1}^k|L_i y|^2\le\Lambda^2\|y\|_*^2 .\qquad(8.24)
$$

因此对所有 $i\in I$ 有 $t_i=1/\Lambda$，满足式 (8.4)，并在推论 8.5 中给出代价 $R_*\log\Lambda$。
