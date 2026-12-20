---
title: §1　引言
sidebar_position: 1
tags: [AI数学, OpenAI, Tate 猜想, 算术几何, 全译]
---

# §1　引言

## 1.1　Tate 猜想

设 $p$ 为素数。我们证明有限生成、特征 $p$ 的域上光滑射影簇的除子 Tate 猜想 [72, Conjecture 1]。

**主定理**　设 $Y$ 是特征 $p>0$ 的有限生成域 $K$ 上任意维数的光滑射影簇。对每个素数 $\ell\ne p$，除子循环映射
 $$
c_1\colon\operatorname{Pic}(Y)\otimes_\mathbb{Z}\mathbb{Q}_\ell\longrightarrow
 H^2_{\text{ét}}(Y_{\bar K},\mathbb{Q}_\ell(1))^{\operatorname{Gal}(\bar K/K)}
$$
是满射。若 $K$ 有限，则把 $\mathbb{Q}_\ell$ 换成 $\mathbb{Z}_\ell$ 后它仍为满射。

现设 $K$ 是特征 $p$ 的整体函数域。我们按 Tate 的表述 [74, §4, p. 425] 对每个阿贝尔簇 $A/K$ 证明 Birch–Swinnerton-Dyer 猜想。Tate–Shafarevich 群 $\text{Ш}(A/K)$ 有限，且
 $$
\operatorname{ord}_{s=1}L(A,s)=\operatorname{rk} A(K).
$$
关于 $s=1$ 处的首项系数，见 1.2 节。

我们从以下有限域上曲面的定理推出这两个结果。

**定理 1.1（有限域上的曲面）**　设 $S$ 是有限域 $k_0$ 上的光滑射影曲面，不一定几何连通。对每个在 $k_0$ 中可逆的素数 $\ell$，循环映射 $c_1$ 把 $\operatorname{Pic}(S)\otimes_\mathbb{Z}\mathbb{Q}_\ell$ 满射到 $H^2_{\text{ét}}(S_{\overline{k_0}},\mathbb{Q}_\ell(1))$ 中的几何 Frobenius 不变元上。并且有 $-\operatorname{ord}_{s=1}\zeta(S,s)=\rho_S$，其中 $\rho_S$ 是 $\operatorname{Pic}(S)$ 在 $\operatorname{NS}(S_{\overline{k_0}})$ 中像的秩。

## 前人的工作

Tate 提出定理 1.1 的两个断言 [71, Conjectures 4.2 and 4.3, p. 294]，并在 [74, §5, Theorem 5.2(ii)–(iv), p. 436] 中把它们联系起来。在有限域上，A. J. de Jong 把光滑射影簇除子的有理 Tate 猜想归约到曲面情形。Morrow [55, §4, Theorem 4.3] 简化了 de Jong 的证明。

Ambrosi [2, Corollary 1.2.3] 把主定理的有理断言精确归约到定理 1.1 所证的曲面情形。Kahn [38, Proposition 7 and Théorème 8] 给出了这一归约的另一证明。我们在第 14 节处理整系数。

对于有限域上两条光滑射影几何连通曲线的乘积，该猜想由 Tate 关于 Jacobian 的同态定理 [73, Main Theorem] 推出。

对特征至少为五的有限域上的 K3 曲面，参见 [49] 中定理 1 之后关于 Nygaard、Nygaard–Ogus、Maulik 与 Charles 工作的叙述。Madapusi Pera [49, Theorem 1] 在奇特征下证明了该猜想。特征二的情形见其 [42, Theorem A.1 and erratum, p. 1] 的附录 A，以及 Ito、Ito 与 Koshikawa 对 Proposition A.12 的修补 [35, Proposition 6.5 and Remark 6.9]。

我们使用阶数递增的 Brauer 类，这在 Lieblich、Maulik 与 Snowden 关于 K3 曲面上扭曲层的工作 [48, Propositions 3.2.8 and 3.5.6] 中已有先例。Charles [11, Theorem 1.3 and §4] 把这一方法发展为特征至少为五时的另一证明。

Birch 与 Swinnerton-Dyer [6] 对 $\mathbb{Q}$ 上的椭圆曲线表述了他们的猜想。关于从定理 1.1 推出整体函数域上 $\text{Ш}(A/K)$ 有限性的经典论证，见 Geisser [24, Corollary 5.4]。Kato 与 Trihan [39, p. 541] 在假定 $\text{Ш}(A/K)$ 的一个主成分有限的前提下陈述了秩与首项系数公式。

## 1.2　Birch–Swinnerton-Dyer 猜想

设 $K$ 是特征 $p$ 的整体函数域，常数域为 $\mathbb{F}_q$。写 $K=\mathbb{F}_q(B)$，其中 $B$ 是 $\mathbb{F}_q$ 上的光滑射影几何连通曲线。设 $A/K$ 是阿贝尔簇，置 $r=\operatorname{rk} A(K)$。记 $B$ 的闭点集为 $|B|$。固定素数 $\ell\ne p$ 并置
 $$
P_v(T)=\det(1-T\Phi_v\mid H^1_{\text{ét}}(A_{\bar K},\mathbb{Q}_\ell)^{I_v}),
 \qquad L(A,s)=\prod_{v\in |B|} P_v(q_v^{-s})^{-1}.
$$
这里 $q_v=\#\kappa(v)$，$I_v$ 是惯性群，$\Phi_v$ 是 $v$ 处的几何 Frobenius。我们包含坏约化位，并取由曲线上同调给出的 $q^{-s}$ 中的有理延拓（引理 13.12，参见 [25, §§2, 4]）。在良好约化处，$P_v(1)$ 计数约化阿贝尔簇在 $\kappa(v)$ 上的点数。以 $K_v$ 记 $v$ 处的完备化，置
 $$
\text{Ш}(A/K)=\ker\left(H^1(K,A)\longrightarrow\prod_{v\in|B|} H^1(K_v,A)\right).
$$

设 $\mathcal{A}/B$ 为 $A$ 的 Néron 模型，并置 $c_v=\#\pi_0(\mathcal{A}_v)(\kappa(v))$。于是 $c_v=1$ 在每个良好约化位成立。记 $\chi(B,\operatorname{Lie}\mathcal{A})$ 为其在 $\mathbb{F}_q$ 上的 Lie 代数丛的 Euler 示性数。

设 $\operatorname{Reg}(A/K)$ 是 Poincaré 丛在 $A(K)$ 与 $A^\vee(K)$ 的自由商上双线性 Néron–Tate 高度在整基下的绝对行列式。我们使用自然对数，使 $v$ 的权为 $\log q_v$，并约定空行列式为一。

我们采用 Tate 的表述 [74, §1, (A), (B)]，包含全部 Euler 因子 [25, Conjecture 2.1, Proposition 4.4 and Corollary 4.5]。

**定理 1.2（Birch–Swinnerton-Dyer）**　对整体函数域 $K$ 上的每个阿贝尔簇 $A$，群 $\text{Ш}(A/K)$ 有限，包括其 $p$-主成分，并且 $\operatorname{ord}_{s=1}L(A,s)=r$。此外，
 $$
\lim_{s\to1}\frac{L(A,s)}{(s-1)^r}
 =
 \frac{\#\text{Ш}(A/K)\,\operatorname{Reg}(A/K)}
      {\#A(K)_{\rm tors}\,\#A^\vee(K)_{\rm tors}}\,
 q^{\chi(B,\operatorname{Lie}\mathcal{A})}\prod_v c_v .\qquad(1.1)
$$

与定理 1.1 的联系来自把 $K$ 上的曲线看作 $\mathbb{F}_q$ 上曲面的泛纤维。我们把 $A$ 嵌入这样一条曲线的 Jacobian 中，并利用曲面上的一个对应来回收 $A$ 的首项系数（第 13 节）。

## 1.3　证明概要

我们的证明使用*算术张量几何* [58, §1]。从一个本不该存在的算术对象出发，我们构造一个线性算法。来自计算复杂性的下界表明，这个算法太高效了，不可能存在。对 Tate 猜想，论证分四步。

1. *孤立代数性的障碍。* 从一个假设的非代数 Tate 类出发，我们得到阶数任意大的 Brauer 类。

2. *把障碍转化为线性代数中的节省。* 一个非零 Brauer 类迫使某些截面空间消失。这降低了计算上同调的复形中某个微分的秩。

3. *放大这一节省。* 秩在张量积下相乘。通过张量幂技巧的一个变体，秩的适度下降会给出占据几乎全空间的核。

4. *构造高效算法。* 这样我们就能以极少的通信交换两条消息，从而与来自计算复杂性的下界矛盾。

我们不知道此前有哪种处理 Tate 猜想的方法以这种方式使用通信下界。从哲学上看，计算复杂性可以视为对抽屉原理的一种细化。普通的抽屉原理说，你不能把较大的集合单射到较小的集合中。复杂性理论给出了更微妙的方式，说明一个数学对象无法在资源不足时从另一个数学对象得到。

这一观点把看起来无关的算术问题联系起来。在 $abc$ 猜想的直接证明中 [57, §1.6]，位于相距很远高度处的例外三元组若过多，就能让我们以有界的额外代价标记 $m$ 个张量因子之一，从而违反以 $\log m$ 速度增长的下界。在 Schanuel 猜想的证明中 [63, §§1.2, 6]，算术张量几何通过周期估计进入，这些估计界住多项式基消失阶的截断均值。

现在我们稍详细地概述，在 Tate 猜想的证明中如何实施这四步。

**第一步：从 Tate 类到 Brauer 类。**　为简化，我们在本概述中假设定理 1.1 中的曲面 $S$ 几何连通。设 $k$ 是其有限基域 $k_0$ 的代数闭包。

假设一个 Frobenius 不变类位于 $S$ 上除子张成空间之外。它也位于 $S_k$ 上除子张成空间之外，否则我们可以对其 Galois 共轭取平均。清除分母得到 $\mathbb{Q}_\ell$-张成空间之外的一个类 $\gamma\in H^2_{\text{ét}}(S_k,\mathbb{Z}_\ell(1))$。对 $n=\ell^t$，Kummer 序列 $1\to\mu_n\to\mathbb{G}_m\xrightarrow{n}\mathbb{G}_m\to1$ 给出
 $$
\operatorname{Pic}(S_k)\xrightarrow{n}\operatorname{Pic}(S_k)\xrightarrow{c_1}
 H^2_{\text{ét}}(S_k,\mu_n)\longrightarrow\operatorname{Br}(S_k)\xrightarrow{n}\operatorname{Br}(S_k),
$$
其中 $\operatorname{Br}(S_k)=H^2_{\text{ét}}(S_k,\mathbb{G}_m)_{\rm tors}$。令 $b_t$ 为 $\gamma\bmod\ell^t$ 在 $\operatorname{Br}(S_k)$ 中的像。若所有 $b_t$ 都消失，正合性会给出兼容的原像于 $\operatorname{Pic}(S_k)/\ell^t$ 中，且在每一层唯一。于是 $\gamma$ 将来自 $\varprojlim_t\operatorname{Pic}(S_k)/\ell^t=\operatorname{NS}(S_k)\otimes\mathbb{Z}_\ell$，因为 $\operatorname{Pic}^0(S_k)$ 是 $\ell$-可除的。Néron–Severi 群由除子类生成，所以 $\gamma$ 的有理像会落在它们的 $\mathbb{Q}_\ell$-张成空间内。这与我们对 $\gamma$ 的选取矛盾。因此对某个 $t$ 有 $b_t\ne0$。

令 $i$ 为第一个满足 $b_i\ne0$ 的指标。映射 $\mu_{\ell^{t+1}}\to\mu_{\ell^t}$ 把根取 $\ell$ 次幂，故 $\ell b_{t+1}=b_t$。取 $b_0=0$，我们有 $\ell b_i=b_{i-1}=0$。因此
 $$
\ell^{t-i}b_t=b_i\ne0,\qquad \ell^{t-i+1}b_t=0,\qquad
 \operatorname{ord}(b_t)=\ell^{t-i+1}\quad(t\ge i).
$$
特别地，$b_t$ 的阶趋于无穷。

**第二步：从 Brauer 类到秩下降。**　我们将通过研究沿两条曲线的截面来检测 Brauer 类的消失。为第四步的构造，我们先过渡到一个带有支配生成有限有理映射 $V\dashrightarrow S_k$ 的光滑射影曲面 $V$。

在 $V$ 上选取两条横截相交的光滑曲线，并吹起它们除一个交点外的所有交点，剩下的交点记为 $z$。再在每条曲线上远离 $z$ 处各吹起一个点。在所得曲面 $X$ 上，严格变换 $H_1,H_2$ 只在 $z$ 相交（图 1.1）。

![图 1.1：$X$ 上的竖直曲线收缩到 $V$ 上的第二个交点。其两个标记点记录那里的切方向。我们略去其他例外曲线。虚线箭头是有理的。](./img/tate-fig1-1-surface-modification.png)

对这些吹起 $X\to V$，我们使用 Brauer 群双有理不变性的一个推论。拉回保持 $\operatorname{Br}(V)$ 中每个类的阶，因为 $\operatorname{Br}(V)$ 与 $\operatorname{Br}(X)$ 都单射到其公共函数域的 Brauer 群中 [13, Theorem 3.5.4]。

从 $k(S_k)$ 过渡到 $k(V)$ 可能降低 $b_t$ 的阶，但只降低一个有界因子。对可分部分，先限制再余限制会乘以次数。纯不可分部分保持 $\ell$-主挠元。

由引理 3.1，我们可以选取与所有除子类正交的 $\gamma$。于是 $b_t$ 的一个固定非零倍数在 $k(X)$ 上拉回为类 $\beta_t\in\operatorname{Br}(X)[\ell^t]$（见 (9.2)）。因此由第一步，其阶 $m_t$ 对某个与 $t$ 无关的 $c>0$ 满足 $c\ell^t\le m_t\le\ell^t$。对 $0\le x<m_t$，我们称 $x$ 为倍数 $x\beta_t$ 的*标签*。对 $x$ 的一个*猜测*是同一范围内提出的值 $j$。由阶的定义，
 $$
x=j\quad\Longleftrightarrow\quad (x-j)\beta_t=0.
$$
除子类会有零 Brauer 像，因此每个差都会给出零。这是我们使用起点为非代数 Tate 类这一事实的关键之处。

我们用非零 Brauer 类作为粘合线丛的障碍。回忆向量丛的过渡矩阵在三重交上满足 $g_{uv}g_{vw}g_{wu}=I$。若 Brauer 类 $\theta$ 由标量上循环 $(\alpha_{uvw})$ 表示，则*$\theta$-扭曲向量丛*满足修改后的粘合律
 $$
g_{uv}g_{vw}g_{wu}=\alpha_{uvw}I .
$$
*扭曲线丛*是秩为这样的秩一的丛。此时 $g_{uv}$ 都是标量，所以该方程把 $\alpha$ 表示为余边界。特别地，扭曲线丛能在 $X$ 上存在，仅当 $\theta=0$。

设 $j\ne x$。我们在 $X$ 上构造具有相反扭曲 $\theta$ 与 $-\theta$ 的丛 $L_+$ 与 $L_-$，其中对某个与 $\ell$ 互素的 $a$ 有 $\theta=a(x-j)\beta_t$。该扭曲在 $X$ 上非零，但在 $H_1\cup H_2$ 的一个加厚 $D$ 上变为平凡。按我们的平凡化选取（定义 3.3），$L_+|_D$ 与 $L_-|_D$ 是普通向量丛。$D$ 上的截面由两条加厚曲线上在交处一致的截面组成（图 1.2）。

![图 1.2：曲线 $H_1$ 与 $H_2$ 在 $z$ 处相交。在 $z$ 处的局部参数 $u,v$ 下，它们的方程为 $v=0$ 与 $u=0$。这里 $D$ 是两个阴影一阶邻域的并。其方程为 $u^2v^2=0$。在深色重叠上，截面必须在模 $(u^2,v^2)$ 下一致，故连 $uv$ 的系数也必须一致。](./img/tate-fig1-2-thick.png)

当 $D$ 充分厚时，这两个限制不能同时有非零截面。事实上，假设 $s_+$ 与 $s_-$ 是这样的截面。扭曲在张量积中相消，于是我们得到普通丛的一个截面，
 $$
s_+\otimes s_-\in H^0\bigl(D,(L_+\otimes L_-)|_D\bigr).
$$
关键的几何步骤（引理 5.5）是证明这个张量积在 $D$ 上非零，并延拓为 $X$ 上一般秩为一的映射 $L_-^\vee\to L_+$。由于 $X$ 是光滑曲面，像的双对偶将是一个具有 $L_+$ 的非零扭曲 $\theta$ 的线丛。这与秩一情形下的粘合方程矛盾。因此 $H^0(D,L_+|_D)$ 与 $H^0(D,L_-|_D)$ 中至少一个消失。

我们把这种截面的损失转化为矩阵秩的下降。重叠上的粘合条件进入计算上同调的复形的微分。为看出符号，考虑一个起点为 $C^0\xrightarrow{d^0}C^1\xrightarrow{d^1}C^2$ 的复形。写 $h^i=\dim H^i$，我们有
 $$
\operatorname{rk} d^0=\dim C^0-h^0,\qquad
 \operatorname{rk} d^1=\dim C^1-\dim C^0+h^0-h^1 .
$$
在固定维数下，$h^0$ 的下降会扩大 $d^0$ 的像，而 $d^1$ 必须消灭这个像。我们控制 $h^1$，使 $h^0-h^1$ 下降。为比较标签 $x$ 与猜测 $j$，我们从 $d^1$ 中提取一个方阵 $T(x,j)$。它的*秩分数* $\rho(T(x,j))$ 是其秩除以其列数。对大的 $t$，若 $j=x$，该分数至少为 $1-t^{-10}$；若 $j\ne x$，则至多为 $1-\delta$，其中 $0<\delta<1$ 固定。

**第三步：张量幂技巧。**　为导出矛盾，我们要构造一个以少于下界所允许的通信量交换消息的算法。它的基本运算把一方的标签 $x$ 加到另一方的标签 $y$ 上。在由标签索引的基 $(f_y)$ 上，令 $S_j f_y=f_{y+j}$，加法模 $m_t$。我们可以把所需平移写成对 $x$ 的所有猜测 $j$ 之和：
 $$
S_x = \sum_{j=0}^{m_t-1} \mathbf{1}_{\{j=x\}} S_j .
$$
指示函数挑出正确的猜测。我们将用*秩分数*逼近这个指示函数的矩阵来加权这些平移。对 $j=x$，我们需要几乎满秩。对 $j\ne x$，我们需要秩分数之*和*很小。第二步的界 $(m_t-1)(1-\delta)$ 随 $t$ 增长。

对每个 $x,j$，我们在互不相交的数据集上如第二步那样构造 $r$ 个矩阵 $T_1,\ldots,T_r$（2.3 节），并置 $P_j(x)=T_1\otimes\cdots\otimes T_r$。由于秩与维数在张量积下相乘，秩分数也相乘。于是第二步的两个界给出
 $$
\rho(P_j(x))=\prod_{i=1}^r\rho(T_i)
 \ \begin{cases}
   \ge (1-t^{-10})^r\ge 1-rt^{-10}&\text{if }j=x,\\
   \le (1-\delta)^r&\text{if }j\ne x.
 \end{cases}
$$
取阶为 $t^2$ 的 $r$。则 $\rho(P_x(x))$ 趋于一，而 $j\ne x$ 的秩分数之和至多为 $\ell^t(1-\delta)^r$，它趋于零。图 1.3 说明了五个可能平移下的这种放大。

![图 1.3：模五加 $3$。条形表示对五个平移加权之矩阵的秩分数。在此例中，对 $y\mapsto y+3$ 每个因子满秩，否则秩分数为 $1/2$。其余四个平移之和从 $2$ 降到 $4\cdot(1/2)^5=1/8$。](./img/tate-fig1-3-indicator.png)

**第四步：交换消息的算法。**　用矩阵 $P_j(x)$ 代替标量系数，我们得到
 $$
\sum_{j=0}^{m_t-1} P_j(x)\otimes S_j
      = P_x(x)\otimes S_x+\sum_{j\ne x}P_j(x)\otimes S_j .
$$
由于每个 $S_j$ 可逆，$\rho(P_j(x)\otimes S_j)=\rho(P_j(x))$。由秩的次可加性，最后一个和的秩分数至多为 $\sum_{j\ne x}\rho(P_j(x))$，由第三步它趋于零。我们可以加上一个秩为 $\dim\ker P_x(x)$ 的矩阵使 $P_x(x)$ 可逆。在第一个因子上应用逆，得到 $(x,y)\mapsto(x,y+x)$，误差的秩分数很小。三次这样的加法，其间穿插基变换，给出标签的近似交换。在 2.3 节中，我们在整条消息上实施这些运算，每条消息由 $s^2$ 个标签组成，其中 $s$ 的阶为 $t^2$。

为解释该算法的效率，我们回到 $V$ 的选取。我们把 $S_k$ 与 $\mathbb{P}^3$ 中的一个*Hermitian 曲面*作比较，后者由 $\sum_{i=0}^3 u_i^{a+1}=0$ 给出，其中 $p$ 为 $a$ 的幂。这个名字来自 $\mathbb{F}_{a^2}/\mathbb{F}_a$ 的共轭 $\bar u=u^a$ 所满足的恒等式 $u^{a+1}=u\bar u$。这些曲面光滑且次数无界。因此我们可以用一把曲面束把其中一个与 $S_k$ 的双有理投影连接起来，并添加平面以匹配次数（图 1.4）。

![图 1.4：铅笔对应纤维与它的修改。左侧，我们通过爆破 $f$ 在投影 $S_k$ 上方分量 $V$ 上的点得到 $X$。虚线箭头是有理的。右侧，$f$ 从 Hermitian 曲面拉回线丛 $\mathcal L$。](./img/tate-fig1-4-deformation.png)

该曲面束右端的 Hermitian 曲面 $W_r$ 的关键性质是：$H^2_{\text{ét}}(W_r,\mu_{\ell^t})$ 中的每个类都来自一个除子。事实上，通过平面的纯不可分参数化给出 $\operatorname{Br}(W_r)[\ell^t]=0$（8.1 节）。

经过有限基变换后，我们把上同调类模 $\ell^t$ 从一端追踪到另一端。在 $X$ 上，其 Brauer 像为 $\beta_t$。在另一端，该类从 $W_r$ 拉回，因此由 Kummer 序列其 Brauer 像消失。在那里我们可以用一张短列表中的小块直和来逼近粘合矩阵。插值把这一逼近带回到 $X$，而在那里我们得到了秩下降。

这里 $\beta_t$ 的大阶至关重要。每个标签携带 $\log_2 m_t=t\log_2\ell+O(1)$ 比特。列表中不同块的个数以及它们的大小都至多按 $t$ 的多项式增长。因此 $O(\log t)$ 比特足以指定一个块及它在其中的位置。

对由 $s^2$ 个标签组成的消息，同样的差异仍然存在。该消息携带 $s^2\log_2 m_t$ 比特，而指定组合算子的一个块及其位置只需 $o(s^2t)$ 比特（2.3 节）。由引理 2.12，即使允许秩分数很小的误差，有界次数的这种运算也不能交换这些消息。这与我们的构造矛盾，从而排除了第一步的非代数 Tate 类。

为证明交换消息的下界，我们使用 Strassen 的张量渐近谱理论 [66]。该理论使人能够界住线性代数算法的计算复杂性。值得注意的是，相关的几何方法 [59] 给出了矩阵乘法 [62, §1.3] 与有限 Fourier 变换 [60, §2.1] 的下界，以及多带图灵机上整数乘法的一个条件下界 [61, Theorem 1.2 and §7.1]。

**本文的组织。**　第一部分证明交换消息的下界，并从两条曲线上的粘合方程构造第二步的矩阵。第二部分构造曲面族，并利用与 Hermitian 曲面的比较，用小块逼近粘合矩阵。这就完成了有限域上曲面的 Tate 猜想证明。第三部分推出 Birch–Swinnerton-Dyer 公式与主定理。

我们首先证明，由小块同时逼近会排除第二步的秩间隙（定理 2.7）。然后我们转向两条曲线上的粘合方程。假定定理 3.11(i)–(iii) 的几何输入，我们从这些方程构造所需的秩间隙（定理 5.1）。
