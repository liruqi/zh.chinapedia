---
title: §10　代数旗与独立阶
sidebar_position: 10
tags: [AI数学, OpenAI, 张量几何, 高度不等式, 射影直线, 全译]
---

# §10　代数旗与独立阶

在定理 2.1 中，旗是有理的，且每个嵌入对每个标记以相同阶检验。因此引理 9.2 把局部体积表示为 $A$ 上相同贡献之和加一个来自不同的项。对代数旗，甚至方向都可随嵌入变化。我们直接在 6.2 节的系数环上工作。这也使我们在每个嵌入处独立规定标记与阶（定理 10.2）。

改变系数域的关键是对局部增益涉及不同的一个修正。我们首先用它扩大域，直到每个正权旗都有整基。然后在定理 10.9 中，我们在旗的定义域上计算增益，即使标记位于该域之外。对 CM 域，从每个共轭对只检验一个嵌入，就消去整个反射积分。

## 10.1　带独立阶的不等式

令 $E/\Q$ 为有限 Galois 域，群 $\mathcal G$ 的阶为 $e$。使用 2.1 节的有限位 $v$、权 $n_v=[E_v:\Q_p]/e$ 与赋值 $\nu_v(p)=\log p$。在每个嵌入 $\iota:E\hookrightarrow\C$ 处选取与复共轭相容的行列式为一的 Hermitian 度量。对非零行 $x\in E^2$ 记
 
$$
d_v(x)=\min_j\nu_v(x_j),\qquad
 h([x])=\frac1e\sum_\iota\log\|\iota(x)\|_\iota-\sum_v n_v d_v(x).
$$

乘积公式使之成为 $\mathbb P^1(E)$ 上的高度。

在每个 $v$ 处选取一条旗线 $\alpha_v\in\mathbb P^1(E)$ 与一个仅有限多个为正的权 $w_v\ge0$。对每个 $g\in\mathcal G$ 取 $(0,\infty)$ 中紧支撑的非负整数阶梯剖面 $a_g$。在 $a_g>0$ 处由阶梯指定一条线 $\Lambda_g(u)\in\mathbb P^1(E)$。使用有限区间分片，并只在其阶为正处对涉及标记的表达式积分。在槽 $(g,u)$ 处区分
 
$$
\underbrace{\Lambda_g(u)}_{\text{line for stability and height}}
 \qquad\text{and}\qquad
 \underbrace{P_g(u)=g\Lambda_g(u)}_{\text{line seen by evaluation}} .
$$

例如，一个公共求值标记 $P(u)$ 要求 $\Lambda_g(u)=g^{-1}P(u)$。记 $\mathbf a=(a_g)_g$。线 $L$ 的质量为
 
$$
M(L)=\sum_{v:\,\alpha_v=L} n_v w_v+
       \frac1e\sum_g\int_{\{\Lambda_g=L\}}a_g\,dR ,
 \qquad dR=\frac{du}{u^2}.\qquad(10.1)
$$

若每个 $M(L)$ 至多为总和的一半（允许等号），则称数据是稳定的。

**定义 10.1（代数旗的局部增益）**　在 $v\mid p$ 处，使用秩二中式 (6.19) 在 $S_E=A\otimes_\Z\mathcal O_E$ 上的体积，权为 $w_v/2,-w_v/2$。选取 $\mathcal O_E\otimes_\Z\Z_p$ 上的一个基，其第一行在每个局部因子上张成 $\alpha_v$。在带标记的槽处，在 $g^{-1}v$ 为本原的 $\Lambda_g(u)$ 上请求一行 $x$，阶为 $a_g(u)$，使得 $d_v(gx)=0$。记所得体积为 $V_v^E$。取 $\delta_v=\nu_v(\mathfrak D_{E_v/\Q_p})$ 与来自式 (6.10) 的标量接触 $C_v$，置
 
$$
G_v^E=\frac1e\left(V_v^E-\frac12 C_v(\mathbf a)
                        -\frac{\delta_v}{4} R(\mathbf a^2)\right),
 \qquad R(\mathbf a^2)=\sum_g\int a_g^2\,dR .\qquad(10.2)
$$


在每个局部因子上缩放旗行使其坐标为整且其中一个为单位，然后把它补成基。两种选择相差一个可逆下三角矩阵，由于 $w_v/2\ge-w_v/2$（6.6 节），它保持移位格。把本原带标记行重新缩放到另一行，由引理 6.18(b) 对体积增加零。在有限多个位之外，所有标记的固定代表元已是本原的，故 6.6 节的有限支撑断言适用。在每个非分歧素数处不同是平凡的。因此即使 $E$ 是全实域，$G_v^E$ 也在有限多个位之外消失。

**阿基米德形式。**
假设 $E$ 是全虚域。回忆 9.5 节中对每个复共轭 $c$ 把 $g$ 连接到 $cg$ 的图。令 $\mathcal G^+$ 由两个这种共轭之积生成，则一个分量的两侧为 $\mathcal G^+g$ 与 $\mathcal G^+cg$，可能重合。选取紧支撑非负阶梯剖面 $\mathbf b=(b_g)_g$，满足
 
$$
b_g\ge a_g,\qquad b_{kg}=b_g\quad(k\in\mathcal G^+).\qquad(10.3)
$$

这些*包络*控制 9.5 节中阶列表的截断。例如 $b_g=\max_{g'}a_{g'}$ 是可容许的。

取公共分片的片 $s=(g,I)$，数据在其上为常数，包括满足 $b_s>0$ 但 $a_s=0$ 的片。按定义 9.13 把它们分组成类。每个无标记片自成一类。带标记片的类携带单条线 $\Lambda_g(u)$；若它使用多个自同构，则其区间与阶必须在其分量的每一侧上一致。

回忆 8.1 节的形式 $A_\Gamma$。记 $-\kappa_{sz}$ 为它在两个互异片无序对上的系数，包括式 (5.2) 中对嵌入的平均。为形成 $A_{*,\mathbf b}(\mathbf a)$，保留 $A_\Gamma(\mathbf a)$ 的对角项以及同一类中各片之间的项。对不同类中的片 $s,z$，使用式 (9.19)，现在允许实包络。取 $r_s=a_s/b_s$ 对 $b_s>0$、其他情形取 $r_s=0$，把 $-\kappa_{sz}a_s a_z$ 替换为
 
$$
\kappa_{sz}\left(a_sa_z+\tfrac12 b_sb_z(r_s-r_z)^2\right)
       =\tfrac12\kappa_{sz} b_s b_z(r_s^2+r_z^2).\qquad(10.4)
$$

对整包络，把平方差项乘以 $J/2$ 给出引理 9.15 中主代价的 $\kappa_{sz}$ 倍。命题 9.14 把网格余项计入阿基米德误差。右端的表达式表明，即使满足 $a_z=0<b_z$ 的无标记片 $z$ 也能贡献 $\kappa_{sz}b_s b_z r_s^2/2$。在 10.5 节中，我们将在嵌入的整个轨道上平衡这两个加项。

若每个带标记片保持其类，细分保持该形式。带标记片内部的新项由 2.1 节的细分恒等式合并，无标记片内部的项消失，其余积分可加。

**定理 10.2（独立阶）**　令 $E/\Q$ 为有限 Galois 全虚域。使用定义 10.1 的数据，配以与共轭相容的行列式为一的 Hermitian 度量。假设式 (10.1) 中的质量满足稳定性。对每个如式 (10.2) 的族 $\mathbf b$（允许实值）以及如上每个到类的分组，
 
$$
\sum_v n_v\big(G_v^E-w_v h(\alpha_v)\big)
 \le \frac1e\sum_g\int a_g h(\Lambda_g)\,dR
                  +\frac1{2e} A_{*,\mathbf b}(\mathbf a).\qquad(10.5)
$$


若 $\mathbf a$ 本身满足式 (10.2) 中的不变性，取 $\mathbf b=\mathbf a$ 就消去式 (10.3) 中的截断修正。这在 Galois CM 域中总是可行，因为唯一的复共轭给出 $\mathcal G^+=\{1\}$。

## 10.2　改变系数域

在固定的 $v\mid p$ 处，设旗 $\alpha_v$ 定义在子域 $F\subset E$ 上。记 $m=[F:\Q]$、$\Sigma=\operatorname{Hom}_\Q(F,E)$ 与 $d=[E:F]$。我们希望仅用 $F$ 的 $m$ 个嵌入计算 $G_v^E$。假设阶与求值线只依赖于到 $F$ 的限制，
 
$$
a_g=a_\sigma,\qquad g\Lambda_g=P_\sigma,\qquad \sigma=g|_F .\qquad(10.6)
$$

这里 $\mathbf a_F=(a_\sigma)_{\sigma\in\Sigma}$ 与各 $P_\sigma$ 为阶梯数据，且各线只在正阶处指定。域 $F$ 可以是非正规的，每个 $P_\sigma$ 可以在 $E$ 中任意位置有坐标。

$F$ 的每个嵌入有 $d$ 个提升到 $E$。我们将在这些提升处的联合检验与 $F$ 上检验的 $d$ 个独立副本比较。嵌入矩阵与层参数变化都影响体积，正如引理 9.2 中那样。它们的合并贡献解释了式 (10.2) 中的系数 $1/4$。

**$F$ 上的局部计算。**
固定诱导 $v$ 的 $\iota_v:E\hookrightarrow\C_p$，并记 $\iota_v\sigma(F)$ 的完备化为 $K_\sigma\subset E_v$。写 $\delta_{v,\sigma}=\nu_v(\mathfrak D_{K_\sigma/\Q_p})$。在基频率 $u\in[1,p)$ 处使用框架
 
$$
S_F=A\otimes_\Z\mathcal O_F,\qquad
 \theta_{\sigma,s}(x\otimes y)
    =\theta(\varphi^s x)\,\iota_v\sigma(y),\qquad s\in\Z .
$$

对 $\tau=(\sigma,s)$，令 $w$ 为 $\iota_v\sigma$ 诱导的 $F$ 的位，$\bar\sigma$ 为其剩余嵌入。在分量 $(w,\mathrm{Fr}^{-s}\bar\sigma)$ 上使用 6.2 节中 $\ker\theta_\tau$ 的生成元 $\xi_\tau$，在其他分量上置 $\xi_\tau=1$。此分量上的两个槽使用同一源域 $F_w$，尽管它们的像 $K_\sigma,K_{\sigma'}$ 可以不同。在式 (6.3) 中，对 $F_w$ 的素元的像使用 $\iota_v\sigma(\pi_w)$ 与 $\iota_v\sigma'(\pi_w)$，并把那里的 $d_v$ 替换为 $(\log p)/e(F_w/\Q_p)$，其中 $e(F_w/\Q_p)$ 为分歧指数。事实上在相等移位处，各嵌入在 $F_w$ 的非分歧子域上一致；在不相等移位处，两个素元像在 Frobenius 移位前有相同赋值。令 $C_v^F(\mathbf a_F)$ 为此框架中式 (6.10) 的对和。

按定义 10.1 在 $\mathcal O_F\otimes_\Z\Z_p$ 上选取旗基 $F_v$。在阶为 $q=a_\sigma(p^s u)>0$ 的 $\tau$ 处，在 $v$ 为本原的 $P_\sigma(p^s u)$ 上取一行 $\lambda_\sigma\in E^2$。即使其坐标位于 $F$ 之外，2.2 节的单根论证把 $\iota_v\lambda_\sigma$ 唯一地代数提升到 $S_F[1/p]/(\xi_\tau^q)$ 上的 $\widetilde\lambda_\tau$。

从值群中的列 $c\in S_F^2$ 与 $x=u w_v/2$ 开始。在每个槽处按序请求层 $0\le j<q$，任意交错各槽。在更早请求的核上，取映射
 
$$
c\longmapsto
 \theta_\tau\!\left(
   \frac{\widetilde\lambda_\tau F_v^{-1}
                  \operatorname{diag}(T_x,T_{-x})c}{\xi_\tau^j}\right).
$$

的输出中的最小赋值。分子在增厚中计算。在 $\tau$ 处更早的消失允许该除法。用因子 $p^{-s}$ 对这些枢轴求和，由连续性延拓到实移位，并在 $[1,p)$ 上对 $dR$ 积分。记结果为 $V_v^F$，并置
 
$$
G_v^F=\frac1m\left(V_v^F-\frac12 C_v^F(\mathbf a_F)
               -\frac14\sum_{\sigma\in\Sigma}
                      \delta_{v,\sigma}\int a_\sigma^2\,dR\right).\qquad(10.7)
$$


**引理 10.3（系数的相对改变）**　对 $F$ 上的旗与满足式 (10.4) 的求值数据，$S_F$ 上的枢轴和良定义且
 
$$
\frac{V_v^E}{d}-V_v^F
 =\frac{C_v(\mathbf a)}{d}-C_v^F(\mathbf a_F)
 =\frac12\sum_{\sigma\in\Sigma}
     (\delta_v-\delta_{v,\sigma})\int a_\sigma^2\,dR .\qquad(10.8)
$$

特别地 $G_v^E=G_v^F$。

**证明**　先在值群中取移位。对任意容许的请求阶，引理 2.2 的枢轴构造在 $S_F$ 上都有效。事实上由有限接触，在反转 $p$ 后互异槽参数两两互素。每个移位行在其局部化增厚中有一个单位元素，因为其求值非零且约化核幂零。孙子定理的论证给出 $S_F[1/p]$ 上的一列，其更早各层为零而所请求层非零。清除 $p$ 的一个幂，就给出 $S_F$ 上自由输入坐标中的这样一列。因此在每个相继自由核上，层值生成 $\mathcal O_{\C_p}$ 的一个非零分数主理想。利用满射 $\theta_\tau$ 消元并用正则元素 $\xi_\tau$ 乘枢轴列，保持核自由。我们将从比较得到独立于次序的结论。

*比较输入。*
选取 $\mathcal O_F\otimes_\Z\Z_p$ 上 $\mathcal O_E\otimes_\Z\Z_p$ 的一个基。在后者的每个因子上，无挠性由离散赋值环上的无挠性得出，且其上局部次数之和为 $d$。因此 $S_E$ 上的初始输入由 $S_F$ 上输入的 $d$ 个副本组成，使用相同的旗基与括号。对 $\tau=(\sigma,s)$ 处的请求，一起处理其 $d$ 个提升 $\tau'=(g,s)$、$g|_F=\sigma$。我们证明在每个这样的步骤后各核仍为 $d$ 个副本。

*参数的变化。*
映射 $S_F\to S_E$ 把 $\xi_\tau$ 送入 $(\xi_{\tau'})$。记 $\xi_\tau=w_{\tau'}\xi_{\tau'}$。通过在 $A$ 中由式 (9.3) 把两个参数都与 $\xi_s$ 比较，给出
 
$$
\nu_v(\theta_{\tau'}w_{\tau'})
      =\delta_v-\delta_{v,\sigma}
      =\nu_v(\mathfrak D_{E_v/K_\sigma}).\qquad(10.9)
$$

事实上两次比较的乘子在求值后的赋值分别为 $\delta_v$ 与 $\delta_{v,\sigma}$。这就是 [42, Equation] 中生成元的相对改变，两个框架中具有相同的 Frobenius 平移。最后一个等式是不同的传递性 [51, Chapter III, Proposition 8]。

*联合层映射。*
假设 $\tau$ 处的 $j$ 层已经消失，且当前核由较小核的 $d$ 个副本组成。反转 $p$ 后的增厚映射由唯一性保持代数提升。因此在较大增厚中，该行的提升由第二个张量因子中的 $g^{-1}\lambda_\sigma$ 给出。在用 $\xi_{\tau'}^j$ 代替 $\xi_\tau^j$ 除法之后，$d$ 个较小层值的列乘以
 
$$
M_j=\operatorname{diag}_{\tau'\mid\tau}\big(\theta_{\tau'}(w_{\tau'})^j\big)
       B_\sigma,\qquad
 B_\sigma=\big(\iota_v g(b_i)\big)_{g|_F=\sigma,\,1\le i\le d}.
$$

这里 $\iota_v g$ 由连续性作用于所指的局部因子。$\sigma$ 的 $d$ 个延拓诱导从 $E\otimes_{F,\iota_v\sigma}K_\sigma$ 到 $\C_p$ 的不同 $K_\sigma$-代数映射。源是维数为 $d$ 的可分代数，故这些就是全部这种映射。因此 $B_\sigma^{\mathsf T}B_\sigma$ 是在此基中的相对迹配对，在 $K_\sigma$ 处求值。其行列式生成判别式，即不同的范数 [51, Chapter III, Propositions 6 and 10]。$K_\sigma$ 上方每个局部因子由 $\Q$ 上的 Galois 对称性具有相对不同的赋值 $\delta_v-\delta_{v,\sigma}$。按局部次数加权给出
 
$$
\nu_v(\det B_\sigma)=\tfrac d2(\delta_v-\delta_{v,\sigma}),
$$

如 [42, Equation] 中那样。

特别地 $M_j$ 在 $\C_p$ 上可逆。其核条件恰为所有 $d$ 个较小层值的消失，这证明了归纳。若较小层的像为 $y\mathcal O_{\C_p}$，则 $d$ 个副本独立遍历此理想。因此联合像为 $M_j(y\mathcal O_{\C_p})^d$。由引理 9.1，相对于 $d$ 个较小枢轴贡献的增加为
 
$$
p^{-s}\nu_v(\det M_j)=p^{-s}d(j+\tfrac12)(\delta_v-\delta_{v,\sigma}).
$$

$j+\tfrac12$ 在 $0\le j<q$ 上的和为 $q^2/2$。用 $p^{-s}dR(u)=dR(p^s u)$ 积分。这证明了体积比较，并把选择的独立性从 $S_E$ 转移过来。关于移位的连续性由与引理 2.2 中相同的单调性与公共平移得出。对标量输入、零移位与行 $1$，各枢轴计入对接触，故该计算也给出接触比较。减去接触修正的一半，留下 $\tfrac14\sum_\sigma(\delta_v-\delta_{v,\sigma})\int a_\sigma^2\,dR$。这消去式 (10.5) 中不同项的变化，因为每个 $\sigma$ 在式 (10.2) 中出现 $d$ 次。 □

**例 10.4（非分歧系数域）**　若 $p$ 在 $F$ 中非分歧，则 $S_F$ 是 $A$ 的 $m$ 个副本之积。在由 $\iota_v\sigma$ 在 $s=0$ 处索引的副本中，$s$ 处的求值通过 $s$ 次幂的算术 Frobenius 作用于非分歧常数。因此槽处的嵌入可随 $s$ 变化，而该副本中的旗基保持固定。若 $p$ 在 $F$ 中完全分裂，每个副本在所有 $s$ 处只使用一个嵌入。对公共的 $P_\sigma=P$ 与 $a_\sigma=a$，$G_v^F$ 随后是在 $\Q_p^2$ 中带共轭旗方向的 $A$ 上对 $m$ 个计算取平均。

## 10.3　不等式与公共阶情形的证明

**证明（定理 10.2 的证明）**　先取 $b_g$ 为整值的。为应用定理 8.4，我们需要单个数域上的整旗基。我们证明式 (10.5) 的所有项在获得它们所需的扩张下保持。然后我们改造命题 9.5 的计算。

*扩张。*
在相对次数为 $d$ 的有限 Galois 扩张中，由位与嵌入的限制拉回旗、权与度量。在 $g$ 的每个提升处使用 $a_g,b_g,\Lambda_g$。求值标记在原域上满足式 (10.4)，故引理 10.3 保持各增益。$v$ 上方位点的权之和为 $n_v$，且每个自同构有 $d$ 个提升。因此高度与质量以及两个加权高度和都不变。

由于每个复共轭都提升，上方的偶子群满射到 $\mathcal G^+$。因此包络条件保持。对单个自同构处的类，在该自同构的每个提升处取一个副本。对使用多个自同构的类，分别在每个上方分量中取其原像。每一侧满射到下方的一侧，故提升后的类满足定义 9.13。一个自同构处的对角项与对项提升 $d$ 次。对阿基米德嵌入的任何延拓，一条共轭边 $\{g,cg\}$ 恰好提升为 $d$ 条边，各经过 $g$ 的一个提升，因为 $cg\ne g$。端点位于上方同一分量中，故沿每条提升边属于同一类的关系被保持。由式 (5.2)，这些就是全部相互作用。现在对嵌入取平均把 $A_{*,\mathbf b}(\mathbf a)$ 乘以 $d$，正如对 $e$ 那样。

对每个正权旗，令 $\mathfrak a$ 为其两个坐标生成的分数理想。类群的有限性 [34, Theorem 4.4] 给出对某个 $l\ge1$ 有 $\mathfrak a^l=(z)$。对有限多个旗中的每一个，添加 $z$ 的一个 $l$ 次根，并取 Galois 闭包。在新域中，扩张后的理想由该根生成，因为分数理想构成无挠群。用该根除旗行，并应用 Bézout 把它补成行列式为一的基。这些基在进一步扩张下仍幺模。在零权处我们可以使用标准基，因为那里的格与旗无关。

*对称块。*
给定 $\varepsilon>0$，用推论 9.7 取 $\max_g b_g$ 来固定公共迹剖面 $t\ge\tfrac12\max_g b_g$，满足 $|W_\Q(t)|<\varepsilon$。细化分片以包含 $t$。在每个带标记片处把 $\Lambda_g$ 的一个代表 $\lambda_g$ 补成行列式为一的对 $(\lambda_g,\mu_g)$，其他处使用标准对。在每个嵌入处给对称块配备由给定 Hermitian 度量的张量幂诱导的商度量。命题 9.14 现在给出，在分圆扩张之后并对充分大的偶数 $n$，一个具有这些对与阶的呈现
 
$$
q_{g,i}=nt+a_g(i-n/2),\qquad 0\le i\le n .
$$

9.1 节的四个误差（使用式 (9.26) 中的目标值）之和至多为 $\varepsilon eJ$。这里 $E,e$ 指当前域，$r=n+1$ 与 $J=n(n+1)(n+2)/6$。偏移 $nt-na_g/2$ 为非负整数。按 9.1 节给整旗基的单项式 $i=n,\ldots,0$ 以权 $w_v(i-n/2)$。阶与权的相继差分别为 $a_g$ 与 $w_v$。因此定义 8.3 中的质量恰为式 (10.1) 中的质量。

*不同与高度。*
从本原行过渡到所选 $\lambda_g$，由引理 6.18(b)，给 $V_v^E$ 加上代表项
 
$$
U_v=\sum_g\int a_g\,d_v(g\lambda_g)\,dR
$$

在系数框架中的引理 9.3 与式 (9.3) 给出
 
$$
\begin{aligned}
 D_v(\mathrm{sym})
    &=J\big(V_v^E+U_v-C_v(\mathbf a)/2\big)+r C_v(\widehat{nt})\\
    &=eJ G_v^E+J U_v+er C_p^0(nt)
       +\frac{\delta_v}{2}\sum_g\int\sum_i q_{g,i}^2\,dR .
\end{aligned}\qquad(10.10)
$$

事实上 $\sum_i q_{g,i}^2=r(nt)^2+Ja_g^2/2$。中心化部分 $Ja_g^2/2$ 计入定义 10.1 中的不同项。用权 $n_v$ 对有限位求和式 (10.7) 的最后一项，根据式 (9.2) 把 $\delta_v$ 替换为 $D_E$。这因此消去此块的整个判别式贡献，因为从包到块的过渡在每个槽处保持正整数阶的多重集。

在无穷远处，前导行在应用 $g$ 之前使用 $\lambda_g$。式 (9.6) 中的对数二项式项如式 (9.7) 中那样相消，因为 $q_{g,i}+q_{g,n-i}=2nt$。系数 $\sum_i q_{g,i}(2i-n)$ 为 $Ja_g$。在有限位 $g$ 置换各位及其权，给出 $\sum_v n_v d_v(g\lambda_g)=\sum_v n_v d_v(\lambda_g)$。因此
 
$$
\begin{aligned}
 L_\infty-e\Delta_{\rm sym}G_{\rm sym}-J\sum_v n_v U_v
      &=J\sum_g\int a_g h(\Lambda_g)\,dR ,\\
 S_v  &=J w_v h(\alpha_v).
 \end{aligned}
$$

第二个等式使用全局本原旗基。第一个不需要阿基米德度量在 $g$ 下的不变性，因为我们只置换了有限位。

*结论。*
如命题 9.5 的证明中那样应用推论 8.5。每个标量块把其能量贡献给剩余。公共均值 $nt$ 仍给出 $\Delta_{\rm sym}=R(nt)$ 与 $B_{\rm sym}=er B(nt)$。把它们的乘积与式 (9.26) 的均值部分合并，并减去式 (10.7) 的均值接触项。这给出
 
$$
er\left(B(nt)R(nt)+A_{\rm real}(nt)-\sum_p C_p^0(nt)\right)
      =er n^2 W_\Q(t).
$$

目标值的剩余部分为 $J A_{*,\mathbf b}(\mathbf a)/2$。在刚证明的相消之后，比较变为
 
$$
\begin{aligned}
 eJ\sum_v n_v\big(G_v^E-w_v h(\alpha_v)\big)
 &\le J\sum_g\int a_g h(\Lambda_g)\,dR
              +\tfrac J2 A_{*,\mathbf b}(\mathbf a)\\
 &\quad + er n^2 W_\Q(t)+\varepsilon eJ .
 \end{aligned}
$$

除以 $eJ$ 后最后一行至多为 $7\varepsilon$，因为 $rn^2/J=6n/(n+2)<6$。归一化不等式中的其他项在扩张下不变。令 $\varepsilon$ 趋于零即对整包络证明式 (10.5)。

最后，把所有 $b_g$ 按正因子公共缩放不改变式 (10.3)。这通过清除分母证明有理包络的结果。在每个区间与每一侧上从上方用有理数逼近正实值，同时保持零值固定。式 (10.3) 随后逐项过渡到极限。 □

**公共阶。**
当 $a_g=a$ 对每个自同构成立时，式 (9.3) 把局部增益简化为
 
$$
G_v^E=\frac{V_v^E}e-\frac12 C_p^0(a)
                      -\frac{\delta_v}2\int a^2\,dR.\qquad(10.11)
$$

令 $D_+(a)$ 表示式 (2.4) 中的积分，处处取正号。

**定理 10.5（带公共阶的代数旗）**　令 $E/\Q$ 为任意有限 Galois 扩张。使用 10.1 节的稳定数据，其中对每个 $g$ 取 $a_g=a$。则
 
$$
\begin{aligned}
 \sum_v n_v\big(G_v^E-w_v h(\alpha_v)\big)
 &\le \frac1e\sum_g\int a\,h(\Lambda_g)\,dR\\
 &\quad+\frac12\left(\frac1e\sum_g C_{\Lambda_g}(a)+D_+(a)\right).
 \end{aligned}\qquad(10.12)
$$

这里 $C_{\Lambda_g}$ 使用式 (2.3)。若对所有 $g$ 有 $P_g=P$，我们可以用 $D_P(a)$ 替换 $D_+(a)$，并在每个满足
 
$$
P(u')=cP(u)\quad\text{for every complex conjugation \(c\) of \(E\)} .\qquad(10.13)
$$

的对上使用负号。

**证明**　必要时添加 $\sqrt{-1}$，并对新次数使用 $e$。引理 10.3 保持各增益，位权与提升计数如定理 10.2 的证明中那样保持质量与高度。每个复共轭都提升。以 $b_g=a$ 应用定理 10.2，在每个 $g$ 处每条线取一个类。同自同构项给出 $\sum_g C_{\Lambda_g}(a)$。在每个嵌入处，$e/2$ 个无序共轭对在完整正方形上对 $a(u)a(u')\,dB\,dB'$ 贡献正核 $1/(2(u+u'))$，给出 $eD_+(a)$。若 $P_g=P$，则 $C_{\Lambda_g}(a)=C_P(a)$。引理 9.16 沿共轭边合并类以给出 $e(C_P(a)+D_P(a))$。在每次平均中除以 $e$ 恢复原域。 □

例如，在虚二次域中，对两个互异的共轭标记，它们区间的相互作用在 $C_P$ 中为正，在 $D_P$ 中为负。对有理旗与 $P_g=P$，引理 10.3 取 $F=\Q$ 给出 $G_v^E=G_v$。取 2.1 节的公共实度量，则所有 $h(\Lambda_g)$ 都等于 $h(P)$，且该界恰为定理 2.1。

## 10.4　分配旗质量

扩大域的自由使我们能在同一个位处使用多个旗。一个应用是在稳定性检验中把单个旗质量分配在它的共轭之间。

**命题 10.6（分裂旗质量）**　在定理 10.2 或定理 10.5 中，允许在每个 $v$ 处有有限多对 $(\alpha_{v,j},w_{v,j})$，概率为 $\pi_{v,j}$。所有权非负且在有限位集之外消失。通过为每对在 $\alpha_{v,j}$ 上放 $n_v\pi_{v,j}w_{v,j}$ 来检验稳定性，同时保持带标记质量不变。在此条件下，同一边界成立，只需把 $G_v^E-w_v h(\alpha_v)$ 替换为
 
$$
\sum_j\pi_{v,j}
       \left(G_v^E(\alpha_{v,j},w_{v,j})-w_{v,j}h(\alpha_{v,j})\right).
$$


**证明**　先在正权位处取有理概率，公分母为 $N$。对 $N=1$ 无需证明。我们寻求一个扩域，使每个加权位有 $N$ 个等权的提升。只需找到一个与 $E$ 不相交的 $N$ 次循环域，其中这些位下方的有限有理素数集 $T$ 完全分裂。

选取 $T$ 之外、与 $N$ 互素、在 $E$ 中非分歧且在
 
$$
\Q(\zeta_N,p^{1/N}:p\in T).
$$

中完全分裂的素数 $\ell$。由 Chebotarev 定理 [32, Theorem 1.3]（或对恒等类的 [42, Lemma(i)]），这是可能的。则 $\ell\equiv1\bmod N$，且每个 $p\in T$ 是模 $\ell$ 的 $N$ 次幂。模 $(\Z/\ell\Z)^\times$ 的 $N$ 次幂之子群固定 $\Q(\zeta_\ell)$ 的一个 $N$ 次循环子域。每个 $p\in T$ 在此子域中完全分裂，因为其 Frobenius 把 $\zeta_\ell$ 送到 $\zeta_\ell^p$。$\ell$ 处的完全分歧使该子域与 $E$ 不相交 [34, Theorem 6.4(c) and Example 8.18]。因此在复合域中每个加权位 $v$ 有 $N$ 个权为 $n_v/N$ 的提升。把第 $j$ 个旗与权指派给 $N\pi_{v,j}$ 个提升。相应定理在那里适用，旧带标记项由扩张论证保持，规定的增益由引理 10.3 保持。

现在用有理概率向量逼近每个相关概率向量。为处理稳定性检验中的等号，令 $\varepsilon$ 为任一所得线质量超过新总和一半的最大正超出量，没有时取零。在两个固定未使用的位处，通过在其位处各自给权 $\varepsilon/n_v$，在原有限列表之外的各两条互异有理线上各加质量 $\varepsilon$。这把阈值提高 $\varepsilon$ 并给出稳定数据。应用有理情形。原稳定性给出 $\varepsilon\to0$，故两个所加高度项消失，且相应增益由引理 6.18 中的连续性回到其零权值。 □

**推论 10.7（共轭旗）**　在定理 10.5 中设对所有 $g$ 有 $P_g=P$。在每个加权位处，在 $\alpha_v$ 的共轭上任取一个概率分布 $\pi_v$。可以用 $L$ 上各线的旗质量 $n_vw_v\pi_v(L)$ 检验稳定性，在式 (10.12) 中用 $\sum_L\pi_v(L)h(L)$ 替换 $h(\alpha_v)$，并保持 $G_v^E$ 不变。取定理 2.1 的公共实度量时，这保持高度项。特别地，对该度量，若所有标记与所有正权旗线都是非有理的，则无需稳定性限制该界成立。

**证明**　对 $\rho\in\mathcal G$，$S_E$ 个共轭上的映射 $1\otimes\rho$ 对旗取共轭，并把槽 $(g,s)$ 搬运到 $(g\rho^{-1},s)$，求值不变。由 $\rho g^{-1}P=(g\rho^{-1})^{-1}P$，相应的带标记线在此搬运下一致。它在等同下保持移位格与层条件，因而也保持体积。应用命题 10.6。对最后的断言，把每个旗质量均匀分布在其轨道上。每个标记已在其轨道上均匀贡献，且所用的每条轨道至少有两个元素。 □

## 10.5　在选定嵌入与 CM 类型上的检验

固定次数为 $m$ 的子域 $F\subset E$，并使用 10.2 节中的 $\Sigma=\operatorname{Hom}_\Q(F,E)$。假设所有旗都定义在 $F$ 上，且阶与求值线满足式 (10.4)。在选择 $F$ 的嵌入之前，我们记录如何在这些坐标中计算高度以及不同的修正。

**注 10.8（优化度量）**　把旗高度移到定理 10.2 的右端。定理 3.1 计算所得高度项之和的下确界。对一般数据，为每个旗与每个正质量带标记片选取代表 $x$，在应用 $g$ 之前使用线 $\Lambda_g$。在每个嵌入 $\iota:E\hookrightarrow\C$ 处，形成行列表
 
$$
\exp\!\left(-\sum_v n_v d_v(x)\right)\iota(x)
$$

旗的质量为 $n_v w_v$，标记的质量为 $e^{-1}\int_I a_g\,dR$。对每个列表应用式 (3.2) 的 Hermitian 版本并在 $\iota$ 上取平均。共轭列表容许共轭的度量选择，故相容性不改变下确界。

对式 (10.4) 使用 $\Lambda_g=g^{-1}P_{g|_F}$ 与 $a_g=a_{g|_F}$。为优化单个实度量，把各列表在所有嵌入上合并，并把每个质量除以 $e$。在式 (10.1) 的稳定性假设下每个列表稳定，故它们的平均也稳定。合并后的列表是共轭不变的，因此式 (3.2) 的实版本适用。

**系数域的判别式。**
用 $\big(V_v^F-C_v^F(\mathbf a_F)/2\big)/m$ 代替 $G_v^F$ 使增益的加权和增加
 
$$
\frac{D_F}{4m}\sum_{\sigma\in\Sigma}\int a_\sigma^2\,dR ,
             \qquad D_F=\frac{\log|\operatorname{disc}F|}{m}.
$$

事实上对每个 $\sigma$ 有 $\sum_v n_v\delta_{v,\sigma}=D_F$。先把各位按 $\sigma F$ 分组，然后如 [42, Section] 中那样使用其不同的范数。

**配对嵌入。**
现在取 $a_\sigma=f_\sigma a$，在每个 $F$ 的嵌入处用一个常数因子 $f_\sigma\ge0$ 改变阶。因此若在增益中省略不同，就会给式 (10.14) 的右端加上 $\frac{D_F}{4m}\sum_\sigma f_\sigma^2\int a^2\,dR$。取因子零与一，就把比较限制到所选的一组嵌入。为计算反射项，我们需要知道复数共轭能配对哪些嵌入。

令 $A$ 遍历 $\mathcal G^+$ 经后复合作用在 $\Sigma$ 上的轨道，其中 $\mathcal G^+$ 如 10.1 节由两个共轭之积生成。该子群是正规的，因为共轭集是共轭不变的。每个共轭诱导同一个对合 $A\mapsto\bar A$，因为任意两个之积属于 $\mathcal G^+$。允许固定轨道。特别地，对全实的 $E$，各共轭平凡作用。这些轨道及其对合在扩大 $E$ 时不变，因为 $E/\Q$ 正规且所有共轭都提升。

**定理 10.9（固定系数域）**　令 $F\subset E$ 为有限 Galois 扩张 $E/\Q$ 中的任意数域，取 $m=[F:\Q]$ 与 $e=[E:\Q]$。在 $E$ 的有限位处取旗 $\alpha_v\in\mathbb P^1(F)$，配以有限支撑的非负权 $w_v$。使用如定理 2.1 的一个实度量。令 $a$ 为 $(0,\infty)$ 中紧支撑的非负整数阶梯剖面。对每个 $\sigma\in\Sigma$ 选取整数值的 $f_\sigma\ge0$，满足 $a_\sigma=f_\sigma a$，以及 $E$ 上在 $a_\sigma>0$ 处的阶梯标记 $P_\sigma$。置 $S_A=\sum_{\sigma\in A} f_\sigma^2$。

假设当旗获得 $n_vw_v$、而 $g^{-1}P_{g|_F}(u)$ 对每个 $g\in\mathcal G$ 获得 $f_{g|_F}a(u)\,dR/e$ 时，没有一条线拥有超过总质量一半的质量。则对式 (10.5) 的局部增益，
 
$$
\begin{aligned}
 \sum_v n_v\big(G_v^F-w_v h(\alpha_v)\big)
 &\le \frac1m\sum_\sigma f_\sigma\int a\,h(P_\sigma)\,dR\\
 &\quad+\frac1{2m}\left(\sum_\sigma f_\sigma^2 C_{P_\sigma}(a)
           +D_+(a)\sum_A\sqrt{S_A S_{\bar A}}\right).
\end{aligned}\qquad(10.14)
$$

当 $f_\sigma=0$ 时省略涉及 $P_\sigma$ 的项。

**证明**　必要时添加 $\sqrt{-1}$。使用式 (10.4)，写 $f_g=f_{g|_F}$。引理 10.3 把 $E$ 上的增益等同于 $F$ 上的增益。在定理 10.2 中，在每个自同构处为每条线使用单独的类。限制把侧 $\mathcal G^+g$ 满射到 $g|_F$ 的轨道上，因为 $(kg)|_F=k\circ(g|_F)$。对 $g|_F\in A$，取实包络
 
$$
b_g=B_A a,\qquad B_A=\sqrt{S_A}.
$$

它支配 $f_g a$ 且在每一侧上为常数。在给定满足 $f_g>0$ 的 $g$ 处，比值 $a_g/b_g=f_g/B_A$ 在 $a$ 的支撑上为常数。因此在 $g$ 处的片之间没有截断修正，且它们包括对角项在内的总贡献为 $f_g^2 C_{P_{g|_F}}(a)$。当 $f_g=0$ 时此贡献消失。公共度量给出 $h(g^{-1}P_\sigma)=h(P_\sigma)$。每个 $\sigma$ 有 $e/m$ 个延拓，计入右端的前两个和。

固定一个共轭 $c$，计算从 $A$ 上方起始的有向边 $g\to cg$。当 $B_A B_{\bar A}>0$ 时，式 (10.3) 中除核外的 $a(u)a(u')$ 的乘子为
 
$$
\frac12\left(f_g^2\frac{B_{\bar A}}{B_A}
                    +f_{cg}^2\frac{B_A}{B_{\bar A}}\right).
$$

这里包括 $f_g=0$ 或 $f_{cg}=0$ 的边。当 $g|_F$ 遍历 $A$ 时，$(cg)|_F$ 遍历 $\bar A$，两者重数都是 $e/m$。因此乘子之和为
 
$$
\frac{e}{2m}\left(S_A\frac{B_{\bar A}}{B_A}
                 +S_{\bar A}\frac{B_A}{B_{\bar A}}\right)
       =\frac em\sqrt{S_A S_{\bar A}} .
$$

包络平衡两个加项。若任一包络消失，则这对轨道之间的所有相互作用由式 (10.3) 消失，给出同样的答案。对 $A$ 求和把每条无序边计两次，即使对固定轨道也如此。把核 $1/(2(u+u'))$ 折半，就恰给出 $D_+(a)$ 中的系数。此计数独立于 $c$，故对嵌入取平均并除以 $2e$ 给出式 (10.14) 的最后一项。 □

**嵌入的子集。**
对 $E$ 上标记的单个阶梯函数 $P$，选取 $F$ 的嵌入的延拓 $\widetilde\sigma\in\mathcal G$ 并取 $P_\sigma=\widetilde\sigma P$。当 $g$ 遍历固定 $\sigma$ 的延拓时，自同构 $g^{-1}\widetilde\sigma$ 恰好一次遍历 $\operatorname{Gal}(E/F)$。因此每个所选嵌入对 $P$ 在 $F$ 上的共轭均匀贡献。取 $f_\sigma$ 为大小为 $j$ 的集合的指示函数。由于 $\sum_A\sqrt{S_A S_{\bar A}}\le\sum_A S_A=j$，式 (10.14) 的右端至多为
 
$$
\frac jm\left(\int a\,h(P)\,dR+
                        \tfrac12\big(C_P(a)+D_+(a)\big)\right).
$$

局部框架只使用 $F$ 的 $m$ 个嵌入，且该界没有随标记在 $F$ 上的次数增长。

**推论 10.10（CM 类型）**　在定理 10.9 中设 $F$ 是 CM 域，按上面的方式取 $P_\sigma=\widetilde\sigma P$，并令 $f_\sigma$ 选取一个 CM 类型，即每个共轭对取一个嵌入。在所述稳定性假设下，
 
$$
\sum_v n_v\big(G_v^F-w_v h(\alpha_v)\big)
             \le \frac12\int a\,h(P)\,dR + \frac14 C_P(a).
$$


**证明**　CM 域是全实域的完全虚二次扩张。每个复共轭逐点固定该实域的像，并互换其每个嵌入的两个延拓。因此所有共轭在 $\Sigma$ 上作用相同，故轨道 $A$ 都是单点。$S_A,S_{\bar A}$ 中恰一个为一，另一个为零。反射和消失，两个剩余和各使用 $m/2$ 个嵌入。 □

**例 10.11（$\Q(i)$ 的一个嵌入）**　取 $F=E=\Q(i)$ 并选取恒等嵌入。令 $a$ 为单个区间 $I$ 的指示函数，满足 $\sup I/\inf I<5$，并取 $P=[1:2]$。在 $v\mid5$ 处给旗 $[1:i]$ 权 $w_v=R(I)$，其中 $i\equiv2\bmod v$。其他处使用权零。旗与标记各有质量 $R(I)/2$，故稳定性以等号成立。

在 $v$ 处，每个频率轨道与 $I$ 至多相交一次，且 $5$ 上方的两个分量中只有一个携带请求。在基 $(1,i),(0,1)$ 中，带标记行具有系数 $1,2-i$。由于 $2+i$ 是单位且 $(2-i)(2+i)=5$，我们有 $\nu_v(2-i)=\log5$。在频率 $u\in I$ 处，枢轴是两个移位赋值中较小者。接触与不同的赋值都消失，故
 
$$
G_v^F=\frac12\int_I
         \min\{u w_v/2,\ \log5-u w_v/2\}\,dR(u).
$$

因子 $1/2$ 来自系数域的次数。

在每个权为零的位 $w$ 处使用基 $(1,2),(0,1)$。只检验第一坐标，故由引理 6.18(a) 有 $V_w^F=C_w^F(\mathbf a_F)$。对单个自同构，6.6 节中的接触来自 $I$ 与 $p^{bf_w}I$ 的重叠，其中 $f_w$ 为剩余次数，$b\ge1$。在 $p\ge5$ 或在惰性素数 $3$ 处没有接触，因为 $3^2>5$。这些素数非分歧，故其零权增益消失。

在 $2$ 上方的唯一一位 $w$ 处，素元 $1+i$ 有 Eisenstein 多项式 $X^2-2X+2$。其在该处的导数为 $2i$，故不同的赋值为 $\log 2$。分歧指数为二且 $f_w=1$。接触因此为 $(\log 2)\big(R(I\cap 2I)+R(I\cap 4I)\big)/2$，而式 (10.5) 给出
 
$$
G_w^F=\frac{\log 2}{8}
          \big(R(I\cap 2I)+R(I\cap 4I)-R(I)\big).
$$

最后 $n_v=1/2$ 且 $n_w=1$。由于所选嵌入没有所选共轭，推论 10.10 给出
 
$$
\tfrac12\big(G_v^F-R(I)h([1:i])\big)+G_w^F
 \le \tfrac12 R(I)h([1:2])
           +\tfrac18 R(I)\big(\mathcal H(T_I)-\Gamma_0\big).
$$

