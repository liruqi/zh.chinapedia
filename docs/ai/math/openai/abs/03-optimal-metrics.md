---
title: §3　最优度量与无约束的旗权
sidebar_position: 3
tags: [AI数学, OpenAI, 张量几何, 高度不等式, 射影直线, 全译]
---

# §3　最优度量与无约束的旗权

无穷远处的度量只影响定理 2.1 中的高度。写 $h_L$ 为带度量 $L\in\operatorname{SL}_2(\R)$ 的高度，置 $\mathcal G=\sum_v n_vG_v$，并设
 
$$
\mathscr H(L)=\int a\,h_L(P)\,dR+\sum_v n_vw_v h_L(\alpha_v),
 \qquad
 \mathcal A_P(a)=C_P(a)+D_P(a).
$$

因此对稳定数据我们可以使用界
 
$$
\mathcal G\le \inf_L\mathscr H(L)+\tfrac12\mathcal A_P(a).
$$

我们通过对不同线上的行作配对来计算下确界。稳定性正是使这种配对成为可能的条件。

若一条线承载超过一半的质量，则它是唯一的，从而由 Galois 不变性是有理线。当所有标记都避开它时，进入度量计算的同样那些行列式直接界定增益。这将使我们能在推论 3.5 中逐个优化每个旗权。当该线自身被标记时，我们可以添加一个旗以达到半质量边界，在那里度量公式特别简单。

## 3.1　最优高度项

为把有限与无穷贡献放进同一个和，写 $\|x\|_v=\max_j|x_j|_v$。在每个带有标记 $[x]$ 与正阶的区间 $I$ 上，对每个嵌入 $\tau:E\hookrightarrow\C$ 使用一行，并带上所指的质量
 
$$
z_{I,\tau}=\Bigl(\prod_v\|x\|_v^{n_v}\Bigr)\tau(x),
 \qquad m_{I,\tau}=\frac1e\int_I a\,dR .
$$

对每个正旗权，使用带质量 $n_vw_v$ 的本原整行 $\alpha_v$。用 $i$ 给合并列表编号。由 2.1 节的高度公式，
 
$$
\mathscr H(L)=\sum_i m_i\log\|z_iL\|_2,\qquad
 M=\sum_i m_i=R(a)+\sum_v n_vw_v .
$$

这个加权列表在复共轭下不变。它在各线上的质量正是稳定性检验中的质量，因为嵌入把标记送到其共轭的次数相同。

对正整质量，可以把各行看作一个实二元形式的线性因子，带重数 $m_i$。于是 $\exp(2\mathscr H(L))$ 是 Stoll 与 Cremona 约化理论 [53, Section 5] 中平方范数的乘积（承继 Julia [30, pp. 35–36]）。确实，在上半平面坐标 $t\in\R,\ y>0$ 中，度量和行 $(b,c)$ 的因子为
 
$$
LL^{\mathsf T}=\frac1y
    \begin{pmatrix}t^2+y^2&t\\t&1\end{pmatrix},
 \qquad
 \|(b,c)L\|_2^2=\frac{|bt+c|^2+|b|^2y^2}{y}.
$$

我们的稳定性包含等号，对应于形式的半稳定性。

设 $M>0$ 并置 $p_i=m_i/M$。当 $d_{ij}=|\det(z_i,z_j)|>0$ 时用一条边连接 $i$ 与 $j$。行列式不等式
 
$$
\log d_{ij}\le\log\|z_iL\|_2+\log\|z_jL\|_2
$$

提示我们沿边取平均，使每一行以正确的权重出现。赋非负权 $q_{ij}=q_{ji}$，在边之外为零，满足
 
$$
\sum_j q_{ij}=2p_i\qquad\text{for every }i.\qquad(3.1)
$$

因子二使总边权为一，每条边计一次。我们在对 $ij$ 的求和中使用这一约定。

**定理 3.1（最优阿基米德度量）**　设 $z_i$ 是二维中带正质量 $m_i$ 的非零复行有限列表，作为加权列表在共轭下不变。对 $M>0$，式 (3.1) 可行当且仅当没有线的质量大于 $M/2$。在此情形
 
$$
\inf_{L\in\operatorname{SL}_2(\R)}\mathscr H(L)
     =\frac M4\max_q\sum_{ij}q_{ij}\log\frac{4p_i p_jd_{ij}^2}{q_{ij}},\qquad(3.2)
$$

其中 $q$ 满足式 (3.1)，并省略为零的加项。若某线超过一半质量，下确界为 $-\infty$；对空列表为零。对行列式为 1 的 Hermite 度量，取 $L\in\operatorname{SL}_2(\C)$，则在不需要共轭假设的情况下结论成立。

**证明**　一条边在给定线上至多有一个端点。因此该处关联之和至多为 1。反之，把周长为 1 的圆分成弧，长度分别为 $p_i$，并把指标按同线相继放置。在半质量条件下，一个均匀点及其对径点几乎必然落在来自不同线的弧上。它们指标的无序对具有所要求的分布，因为两个点各以概率 $p_i$ 遇到弧 $i$。

若某线具有质量 $m>M/2$，用因子 $e^{-t}$ 收缩它并用 $e^t$ 扩大其正交补。对共轭不变的列表，该线是实的，故我们可以在 $\R$ 上这样做。对数范数的加权和为 $(M-2m)t+O(1)$，当 $t\to\infty$ 时，给出所述发散。

此后假设数据稳定且 $M>0$。我们首先用任意度量界定边的最大值，然后从其下确界逼近的度量序列构造极大边权。

*行列式界。*
置 $K_{ij}=4p_i p_jd_{ij}^2$ 与 $J(q)=\sum_{ij} q_{ij}\log(K_{ij}/q_{ij})$。对任意可行的 $q$ 与任意实向量 $s=(s_i)$，Jensen 不等式给出
 
$$
J(q)\le \Phi(s):=
    \log\sum_{ij}K_{ij}e^{s_i+s_j}-2\sum_i p_i s_i .
$$

确实，在正权上对 $K_{ij}e^{s_i+s_j}/q_{ij}$ 的对数取平均并使用式 (3.1)。对实行，$\Phi$ 的下确界是秩一 Brascamp–Lieb 数据的 Barthe 行列式常数的对数 [1, Section 2.2, Proposition 6 of the preprint]，其中向量为 $\sqrt{2p_i}\,z_i^{\mathsf T}$、指数为 $2p_i$。这里边扮演基的角色。

给定 $L$，取 $s_i=-2\log\|z_iL\|_2$ 并正规化各行。写
 
$$
b_i=\frac{z_iL}{\|z_iL\|_2},\qquad
 S=\sum_i 2p_i b_i^*b_i,\qquad
 r_{ij}=4p_i p_j|\det(b_i,b_j)|^2=K_{ij}e^{s_i+s_j}.
$$

矩阵 $S$ 正定，因为各行张成二维空间。当 $L$ 为实且列表在共轭下不变时，它是实的。由 Cauchy–Binet 与 $\operatorname{Tr} S=2$，
 
$$
\sum_{ij}r_{ij}=\det S\le1,\qquad
 J(q)\le\Phi(s)=\frac4M\mathscr H(L)+\log\det S
                  \le\frac4M\mathscr H(L).
$$

特别地度量下确界有限。

*恢复边权。*
沿任意极小化序列我们断言 $S\to I_2$。确实，$T=(\det S)^{1/4}S^{-1/2}$ 的行列式为一，且在实度量问题中是实的。Jensen 不等式给出
 
$$
\frac2M\bigl(\mathscr H(LT)-\mathscr H(L)\bigr)
     =\sum_i p_i\log\|b_i T\|_2^2
     \le \log\bigl(\tfrac12\operatorname{Tr}(T^*ST)\bigr)
     =\tfrac12\log\det S\le0 .
$$

左边有下界 $(2/M)(\inf\mathscr H-\mathscr H(L))$，其趋于零。因此 $\det S\to1$，且两个特征值都趋于一。

由于 $0\le r_{ij}\le1$，我们可以取子列，使对每条边有 $r_{ij}\to q_{ij}$。为检验关联数，使用 $|\det(b_i,b_j)|^2=1-|b_i b_j^*|^2$。于是
 
$$
\sum_j r_{ij}=4p_i\bigl(1-\tfrac12 b_i S b_i^*\bigr)
                    \longrightarrow 2p_i .
$$

极限 $q$ 可行。在 $\log r_{ij}=\log K_{ij}-2\log\|z_i L\|_2-2\log\|z_j L\|_2$ 中，每一步都使用极限权 $q_{ij}$。它们的关联数精确成立，给出
 
$$
\frac4M\mathscr H(L)-J(q)
      =\sum_{ij:\,q_{ij}>0}q_{ij}\log\frac{q_{ij}}{r_{ij}}
       \longrightarrow 0 .
$$

因此即使不存在极小化度量，我们也得到
 
$$
\max_q J(q)=\inf_s\Phi(s)=\frac4M\inf_L\mathscr H(L).
        \qquad(3.3)
$$
 □

**达到性与半质量边界。**
证明表明，度量极小化高度当且仅当 $S=I_2$。必要性由取常值极小化序列得到，充分性用 $q_{ij}=r_{ij}$。若每条线的质量都严格小于 $M/2$，最小值存在。确实，若最大奇异值 $\lambda$ 趋于无穷，取子列使 $LL^*$ 的相应单位特征向量收敛到 $x$。满足 $z_i x\ne0$ 的行有 $\|z_i L\|_2\gg\lambda$，而所有其他行有 $\|z_i L\|_2\ge \|z_i\|_2/\lambda$。后者的总质量小于 $M/2$，故沿该子列 $\mathscr H(L)\to+\infty$。因此极小化序列有界，并在行列式为 1 的群中有收敛子列。

对带质量 $z_0$ 的行 $M/2>0$ 的稳定数据，每条正权边都与它相交，且对 $i\ne0$ 有 $q_{0i}=2p_i$。式 (3.2) 约化为
 
$$
\inf_L\mathscr H(L)=\sum_{i\ne0}m_i\log d_{0i}.\qquad(3.4)
$$

相同的行可以先合并其质量。在射影高度的列表中，代表元无关性使我们能在形成列表之前，对有理线的每次出现选取同一个本原整行。若剩下的行至少张成两条不同的线，则下确界不能达到。行列式界中的等号将迫使每个 $z_i L$（$i\ne0$）都与 $z_0 L$ 正交。例如，质量 $2,1,1$ 的行 $(1,0),(0,1),(1,1)$ 在 $t>0$ 时给出 $\mathscr H(\operatorname{diag}(t,t^{-1}))=\tfrac12\log(1+t^4)$，它当 $t\downarrow0$ 时趋于下确界零。

## 3.2　无半质量条件时的界

现在我们使用 2.1 节的算术数据，旗权任意。目标是得到一个界，它在减去正确的线性项后，当我们增大一个旗权时仍保持有限。置
 
$$
B=B(a),\qquad R=R(a),\qquad C^0=\sum_p C_p^0(a).
$$

这里 $R$ 是各标记的质量。平移贡献 $B$ 的倍数，因为基频率处的平移 $uw_v/2$ 在 $z=p^s u$ 处变为 $zw_v/2$，且 $z\,dR(z)=dB(z)$。

用本原整行表示任意有理线 $\alpha$，并仍记作 $\alpha$。对 $P=[x]\ne\alpha$ 置
 
$$
c_v(\alpha,P)=\log\frac{\|x\|_v}{|\det(\alpha,x)|_v},
 \qquad \Delta_\alpha(P)=\sum_v n_v c_v(\alpha,P).
$$

局部项与代表元无关且非负。乘积公式与行列式不等式给出
 
$$
\Delta_\alpha(P)
  =\sum_v n_v\log\|x\|_v
       +\frac1e\sum_{\tau:E\hookrightarrow\C}
                           \log|\det(\alpha,\tau(x))|
  \le h_L(\alpha)+h_L(P).\qquad(3.5)
$$

这是 3.1 节行列表中对数行列式相对于 $\alpha$ 的平均。对第二条有理线 $\beta$，它等于 $\log|\det(\alpha,\beta)|$。

**一个旗的贡献。**
对有理线 $\alpha$ 置
 
$$
B_\alpha=\int_{\{P=\alpha\}}a\,dB,\qquad
 W_1=\sum_{v:\,[\alpha_v]=\alpha} n_v w_v,\qquad
 W_2=\sum_{v:\,[\alpha_v]\ne\alpha} n_v w_v.
$$

在旗线为 $\alpha$ 的位处，负平移的列可用于除 $\alpha$ 自身之外的每个标记。平移之前，该列上的系数赋值为 $c_v(\alpha,P)$。在例外标记处，另一列是必需的，使增益中的线性项改变 $w_v B_\alpha$。

**引理 3.2（单列给出的界）**　在 $v\mid p$ 处，其中 $[\alpha_v]=\alpha$，记权 $w\ge0$ 处的增益为 $G_v(w)$，其枢轴和为 $D_v^0(w)$。在式 (2.7) 中按 $P=\alpha$ 或 $P\ne\alpha$ 把各槽分为两组，并记两组之间的接触为 $C_{\rm cross}$。则
 
$$
G_v(0)-C_{\rm cross}
   \le G_v(w)-w(B_\alpha-B/2)
   \le \tfrac12 C_p^0(a)+\int_{\{P\ne\alpha\}}a\,c_v(\alpha,P)\,dR .\qquad(3.6)
$$

对任意有理线 $\alpha$，整体界为
 
$$
\mathcal G\le \int_{\{P\ne\alpha\}}a\,\Delta_\alpha(P)\,dR
   +\tfrac12 C^0-\tfrac12(W_1-W_2)B+W_1 B_\alpha .\qquad(3.7)
$$


**证明**　先取值群中的平移。为从上界估计槽 $s$ 处层 $j$ 的枢轴，选取式 (2.1) 中平移格的任一个基列。对槽 $t$ 处每个更早的请求（计及重复）将它乘以参数 $\xi_t$。所得输入消去所有更早的层。除以 $\xi_s^j$ 消去来自当前槽的因子。每个剩余因子把式 (2.5) 中的接触加到加权赋值上。对所有层求和时，这些接触积分为 $C_p^0(a)$，其中一半在增益中被扣除。

对 $P\ne\alpha$，使用对偶于 $\beta_v$ 的列及其负平移。$v$ 处 $P$ 的本原代表元中 $\beta_v$ 的系数由幺模性具有赋值 $c_v(\alpha,P)$。因此在计入接触之前的赋值为 $c_v(\alpha,P)-zw/2$。对 $P=\alpha$，使用对偶于 $\alpha_v$ 的列，给出 $zw/2$。用 $p^{-s}dR(u)=dR(z)$ 积分即得式 (3.6) 中的上界。在旗线不同于 $\alpha$ 的位处，我们总能选取系数为单位的列，给出 $G_v\le C_p^0(a)/2+w_v B/2$。对这些界求和并利用 $c_v\ge0$ 与 $\sum_{v\mid p}n_v=1$，得到式 (3.7)。

对下界，分别检验两组。满足 $P=\alpha$ 的组只读取正平移的列，故其枢轴和从权零增加 $wB_\alpha/2$。对另一组，把两个平移都替换为 $-uw/2$。这扩大格，只会减小枢轴。公共平移给 $z$ 处每个枢轴加上 $-zw/2$，总变化为 $-w(B-B_\alpha)/2$。由式 (2.7)，权零处分离的和至少为 $D_v^0(0)-C_{\rm cross}$，而在权 $w$ 处至多为 $D_v^0(w)$。在两种权处作同样的接触扣除后，这证明下界。引理 2.2 由连续性把计算延拓到实平移。□

特别地，当 $w\to\infty$ 时 $G_v(w)=w(B_\alpha-B/2)+O(1)$。若所有标记都避开 $\alpha$，下界为 $G_v(w)\ge G_v(0)-wB/2$。满足 $S<-B/2$ 的线性代价 $wS$ 将使 $G_v(w)-wS$ 无上界。下一个结果说明，当所有标记都是无理点时，这一阈值足够。

**定理 3.3（无理标记的无约束权）**　使用 2.1 节的数据。若每个标记都是无理点，则对任意选取的非负有限支撑权 $w_v$ 与任意 $L\in\operatorname{SL}_2(\R)$，
 
$$
\mathcal G\le \int a\,h_L(P)\,dR +\tfrac12\mathcal A_P(a)
        +\sum_v n_v w_v\max\{h_L(\alpha_v),-B/2\}.\qquad(3.8)
$$

更一般地，设一条质量 $(M+\varepsilon)/2$ 的线 $\alpha$，满足 $\varepsilon>0$，且与所有标记不同。则 $\alpha$ 是有理线，并且即使允许有理标记，也有
 
$$
\mathcal G\le\int a\,\Delta_\alpha(P)\,dR
                 +\tfrac12\mathcal A_P(a)-\tfrac12\varepsilon B .\qquad(3.9)
$$


**证明**　我们首先对两条坐标线应用定理 2.1 来控制式 (3.7) 中的标量接触。结果为
 
$$
C^0-BR\le A_{\mathrm{real}}(a)\le\mathcal A_P(a).\qquad(3.10)
$$

确实，取 $L=I_2$、常值标记 $[1:0]$，在每个位处取旗基 $(0,1),(1,0)$，总旗质量 $R$。两条线的质量均为 $R$，高度为零。每个槽只读取负平移的列。2.2 节的标量输入计算给出对枢轴和的精确接触贡献 $C_p^0(a)$。故 $G_v=C_p^0(a)/2-w_v B/2$，这给出第一个不等式。对常值全实标记，符号为 $\epsilon_{IJ}=1$ 与 $\eta=-1$。由于 $a\ge0$，这些使式 (2.3) 与 (2.4) 中的每个相互作用极小，从而证明第二个不等式。

质量大于 $M/2$ 的线被所有 $\operatorname{Gal}(E/\Q)$ 固定。若它与每个标记都不同，则其全部质量来自旗，故 $B_\alpha=0$ 与 $W_1-W_2=R+\varepsilon$。于是式 (3.7) 中最后三项之和为 $(C^0-BR-\varepsilon B)/2$。式 (3.5) 给出式 (3.9)。

现在设每个标记都是无理点。对稳定数据，式 (3.8) 由定理 2.1 得到。否则把式 (3.9) 应用于超额质量的有理线 $\alpha$。写 $S=h_L(\alpha)$。由式 (3.4)，行列式积分至多为 $\int a\,h_L(P)\,dR+RS$，且 $\alpha$ 之外的每个旗的高度至少为 $-S$。因此式 (3.8) 中对旗的求和至少为
 
$$
W_1\max\{S,-B/2\}-W_2 S
    \ge (R+W_2)S-\varepsilon B/2-W_2 S
    =RS-\varepsilon B/2,
$$

如所要求。□

## 3.3　用一个旗恢复稳定性

若超额质量的线出现在标记中，式 (3.7) 包含项 $W_1 B_\alpha$。另一种办法是只在另一条线上添加刚好足够的质量以达到半质量边界。在充分大的素数处式 (3.6) 的两个界一致，故我们可以精确计算增益的变化。

**命题 3.4（任意标记）**　使用 2.1 节的数据。设 $\alpha$ 承载质量 $(M+\varepsilon)/2$，其中 $\varepsilon>0$。对任意有理线 $\beta\ne\alpha$ 与任意 $L\in\operatorname{SL}_2(\R)$，
 
$$
\mathcal G\le \mathscr H(L)+\tfrac12\mathcal A_P(a)
                 +\varepsilon\bigl(h_L(\beta)+B/2-B_\beta\bigr).
$$

对 $L$ 取下确界给出
 
$$
\begin{aligned}
\mathcal G\le{}&
     \tfrac12\mathcal A_P(a)
       +\int_{\{P\ne\alpha\}}a\,\Delta_\alpha(P)\,dR\\
&+\sum_{v:\,[\alpha_v]\ne\alpha} n_vw_v
                   \log|\det(\alpha,\alpha_v)|
       +\varepsilon\bigl(\log|\det(\alpha,\beta)|+B/2-B_\beta\bigr).
\end{aligned}
$$

可以选择 $\beta$ 使 $|\det(\alpha,\beta)|=1$。

**证明**　选取一个权为零的位 $v\mid p$，使 $C_p^0(a)=G_v(0)=0$，且对每个不同于 $\beta$ 的标记有 $c_v(\beta,P)=0$。由紧支撑、引理 2.2 以及标记列表的有限性，这些条件对所有充分大的素数成立。在权零处，幺模的旗基变换保持格。在该处取 $\beta$ 的一个完备化，并把权增加到 $\varepsilon/n_v$。由式 (3.6)，这使 $\mathcal G$ 改变 $\varepsilon(B_\beta-B/2)$，因为 $C_{\rm cross}=0$。

扩大后的总质量为 $M+\varepsilon$，恰为 $\alpha$ 上质量的两倍。数据稳定，故定理 2.1 给出第一个界。线 $\alpha$ 是有理线。在扩大的行列表中合并它的各次出现，我们可以应用式 (3.3)。$\alpha$ 之外的标记的行列式平均由式 (3.4) 给出，从而得到第二个界。最后，$\alpha$ 的一个本原整代表元有幺模补全。□

## 3.4　一个区间上的两层

考虑单个无理点。由定理 3.3，我们可以在所有位处独立选择权。现在我们只用坐标及其第一个系数的赋值来计算所得的界。这将证明定理 1.1。

对 $T>1$，置 $q=1/T$，$\ell=1-q$ 以及
 
$$
D(T)=F(2)-2F(1+q)+F(2q),\qquad F(x)=x\log x .
$$

取 $x_+=\max\{x,0\}$ 与 $\varepsilon\in\{-1,1\}$，定义
 
$$
K_\varepsilon(T)=
 -\Gamma_0+
 \frac{-F(q)-F(\ell)+\varepsilon D(T)/2
       +2\sum_{p,\,j\ge1}(\log p)(p^{-j}-q)_+}{\ell}.\qquad(3.11)
$$

求和中只出现素数幂 $p^j<T$。

**推论 3.5（一个区间上的两层）**　设 $P\in\mathbb P^1(E)\setminus\mathbb P^1(\Q)$，并固定 2.1 节的度量和旗基。写 $P=[\alpha_v+t_v\beta_v]$。设
 
$$
\nu_v(t_v)\ge c_v\ge0,\qquad
 \nu_v(\partial t_v)\ge d_v,\qquad d_v\le c_v,
$$

其中 $c_v,d_v$ 为实数且在有限集之外为零。选取 $S_v\ge\max\{h(\alpha_v),-\log T\}$。若 $d_v\le0$，我们可以改为任取 $S_v\ge0$。置
 
$$
b_v(T)=\frac1\ell\max_{w\ge0}
 \left\{\int_1^T\min\{w,d_v/u,2c_v/u-w\}\,\frac{du}{u}-S_vw\right\}.\qquad(3.12)
$$

则
 
$$
\sum_v n_v b_v(T)\le 2h(P)+K_\varepsilon(T),
$$

其中总可以取 $\varepsilon=1$；若 $P$ 全实，则还可以取 $\varepsilon=-1$。

**证明**　目标函数连续，并且最终是以 $-\log T-S_v\le0$ 为斜率的仿射函数。它取得最大值。对 $c_v=d_v=0$，我们可以取 $w_v=0$。同样的选择对 $d_v\le0$ 与 $S_v\ge0$ 也适用，因为此时最小值中的中间项给出目标函数的上界 $\ell d_v$，且在零处达到。因此命题中的替代代价只影响我们使用零权的那些位。

按刚才指定的方式取极大化权，处处标记 $P$，并给区间 $[1,T)$ 阶二。式 (3.12) 中的积分是 $I_2(uw)$ 对 $du/u^2$ 的积分。由引理 2.4 与式 (2.7)，$D_v^0-S_vw_v\ge\ell b_v(T)$。在式 (3.8) 中我们有 $B(a)/2=\log T$ 与 $R(a)=2\ell$。把标量接触移到右边，并利用 $\sum_{v\mid p}n_v=1$ 对 $v\mid p$ 求和。在除以 $\ell$ 之前，常数项的三部分为
 
$$
\begin{aligned}
\tfrac12 C_P(a)&=-\Gamma_0\ell-F(q)-F(\ell),\\
\tfrac12 D_P(a)&\le\varepsilon D(T)/2,\\
\tfrac12\sum_p C_p^0(a)&=2\sum_{p,\,j\ge1}(\log p)(p^{-j}-q)_+ .
\end{aligned}
$$

第二行是式 (2.4) 中符号取等号的情形。对全实点，我们还可以把其负号替换为 $+1$ 以得到上界。在互反频率中，$1/(s+s')$ 在 $[q,1]^2$ 上的积分等于 $D(T)$，因为 $F''(s)=1/s$。对 $p^j$ 处的接触，频率 $z$ 与 $z/p^j$ 都属于该区间当且仅当 $p^j\le z<T$。其互反长度为 $(p^{-j}-q)_+$。这给出式 (3.6)。□

**选取权。**
写 $c=c_v$，$d=d_v$，$S=S_v$，$H=\log T$ 与 $b=2c-d$。对 $w>0$，式 (3.12) 中目标函数的导数为
 
$$
\int_1^T\left(\mathbf1_{uw<d}-\mathbf1_{uw>b}\right)\frac{du}{u}-S .\qquad(3.13)
$$

确实，求导前的被积函数在 $uw<d$ 处以斜率一上升，在 $d\le uw\le b$ 处为常数，在 $uw>b$ 处以斜率负一下降。平局至多在两个频率处发生，且差商有界于一。若 $S\ge H$，或 $d\le0$ 且 $S\ge0$，取 $w=0$。对 $d\le0$ 与 $-H\le S<0$，上升区间为空。若 $b>0$，取 $w=b\exp(-S)/T$ 使下降区间的对数长度为 $-S$。若 $b=0$，目标函数为 $-(H+S)w$，可取零。

对 $d>0$ 与 $-H\le S<H$，置 $\rho=\max\{0,\log(Td/b)\}$。以下选择极大化目标函数。
 
$$
w=
 \begin{cases}
 d\exp(-S),& S\ge\rho,\\
 \sqrt{db/T}\exp(-S/2),&-\rho<S<\rho,\\
 (b/T)\exp(-S),&S\le-\rho .
 \end{cases}
$$

若 $\rho=S=0$，两种适用的选择都行。为验证该公式，式 (3.7) 中的两个积分分别为 $\log(d/w)$ 与 $\log(Tw/b)$，二者都截断到 $[0,H]$。第一种情形下第二个积分为零，最后一种情形下第一个为零，中间情形下两个对数都属于 $[0,H]$。每种情形下导数消失，且目标函数是凹的。

**证明（定理 1.1 的证明）**　取 $P=[1:x]$，$L=I_2$，并按给出积分比 $t_v$ 的顺序使用两条坐标行。两个目标高度均为零，故取 $S_v=0$。若 $d\le0$ 或 $Td\le b$，得到 $b_v(T)=d$。对 $Td>b$，置 $w=\sqrt{db/T}$。在 $d/w$ 与 $b/w$ 处拆分积分。由于它们的乘积为 $T$，两个对数项相消，我们得到
 
$$
\ell b_v(T)=2w-2c/T
          =\ell d-\frac{(\sqrt{Td}-\sqrt b)^2}{T}.
$$

这给出定理 1.1 中的公式。

作为参考，以下是由式 (3.6) 得到的严格上界。
 
$$
\begin{array}{c|rrr}
 T&2&3&4\\\hline
 K_{+1}(T)&-0.8588&-0.8521&-0.6378\\
 K_{-1}(T)&-1.1986&-1.3753&-1.2803
 \end{array}
$$

在 $T=2$ 处接触和为空，在 $3$ 处它只含 $2$，在 $4$ 处它含 $2$ 与 $3$。对舍入，使用 $\gamma>0.57720$、$\pi>3.14159$ 以及带余项的对数级数 [42, Equation and the preceding estimates]。对第一个断言取 $K_{+1}(2)$，对第二个取 $K_{-1}(3)$。□
