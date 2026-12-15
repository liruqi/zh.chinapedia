---
title: §4　局部增益与平均高度
sidebar_position: 4
tags: [AI数学, OpenAI, 比尔猜想, 费马大定理, 数论, 全译]
---

# §4　局部增益与平均高度

我们的目标是把 $D$ 上 $L_B,L_C$ 的加权和，或 $X$ 上 $L_A$ 的倍数，与引理 3.2 中的平均高度作比较。对每一项 $T$，乘积公式给出
 
$$
L_T=\sum_p\sum_{v\mid p} n_v\,\mathrm v(T)\log p,
$$

因为 $T$ 的每个阿基米德共轭模为 $|T|$。我们通过检验纤维中的点多么接近 $T=0$ 上方的各旗，来寻求一个与 $\mathrm v(T)$ 成正比的贡献。

## 4.1　局部检验与阶剖面

固定纤维中的一个点，并在每个被检验的频率处用它作为标记 $P=P_U$。在 $v\mid p$ 处取一组幺模整旗基 $\alpha,\beta$，并给 $[\alpha]$ 赋权 $w_v=w\log p$，其中 $w\ge0$。记 $S=h([\alpha])$。我们只在有限多个位、且只对六面旗使用正权；在那里 $S=S_j$、$j=0,1$。这些选择可以依赖于 $v$ 与 $P$，但在各频率间固定不变。

我们在 [31, Theorem] 的谱高度不等式框架下描述这些检验，代数构造留到 4.3 节。在被检验的、满足 $zw$ 为有理数的频率 $z>0$ 处，表示 $P$ 的一个本原行作用在一个局部化 Witt 环上的二元列向量上。我们在一层或两层中读取结果：先读它在 $\C_p$ 中的值，当该值消失时再读它的一阶系数。比值是 $p$ 的幂的频率使用同一列向量，只在每个频率处取不同的求值。对每次读取，我们把列向量限制到它前面所有读取的公共核上。该层在其核上非零输出的最小赋值称为*枢轴*。对固定的频率与读取次序，枢轴可随权连续延拓到实 $zw$。

例如，在一个接触为 $c>0$ 的旗处孤立地检验单个频率。写 $P=[\alpha+s\beta]$，其中 $\mathrm v(s)=c$。对有理 $zw$，第一层读取 $t_1+s t_2$，其中两面旗坐标的求值 $t_1,t_2$ 分别在赋值至少为 $zw/2,-zw/2$ 的 $\C_p$ 元素中独立取值。于是第一枢轴（以 $\mathrm v(p)=1$ 为单位）对每个 $zw$ 都由 [31, Lemma] 给出
 
$$
\min\{zw/2,c-zw/2\}
$$

并在 $zw=c$ 处达到最大值 $c/2$。再把列向量限制得更小不会降低这个最小值。第二层给出一个新的枢轴，即使对整 $s$ 它也可能为负。在正权下，第二个旗坐标可以有负赋值；即使在零权下，$s$ 本身的一阶系数也可以有负赋值。因此，在 $D$ 的较高频率处我们只保留一层（见方程 (4.9)）。层数——称为*阶*——由剖面给出：
 
$$
a_D=2\,\mathbf 1_{[1,2)}+\mathbf 1_{[2,5)},\qquad
 a_X=2\,\mathbf 1_{[1,4)}.\qquad(4.1)
$$

用 $a(z)$ 表示所选剖面，并置
 
$$
dR(z)=\frac{dz}{z^2},\qquad R=\int_0^\infty a(z)\,dR(z)
 =\begin{cases}13/10&\text{on }D,\\ 3/2&\text{on }X.\end{cases}
$$


为了把使用同一列向量的频率分组，写 $z=p^k u$，其中 $1\le u<p$、$k\in\Z$。在每个这样的 $u$ 处，*槽*是满足 $a(p^k u)>0$ 的指标 $k$。对 $p\ge5$，只可能出现 $k=0$。图 4.1 显示 $2$ 与 $3$ 处的重叠。

![图 4.1：各槽阶 $a(p^k u)$ 相对于基频 $u$ 的图。在每个覆盖内沿纵向读取即可找到一同检验的各层。例如在 $D$ 上对 $2$，频率 $u,2u,4u$ 在 $1\le u<5/4$ 处一同出现，阶分别为 $2,1,1$。](./img/beal-fig4-1-slots.png)

记 $m_{k,i}(u)$ 为在槽 $k$、层 $i$ 的枢轴（以 $\mathrm v(p)=1$ 为单位）。由于 $dR(p^k u)=p^{-k}dR(u)$，[31, Equation] 的积分和 $D_v^0$ 满足
 
$$
\frac{D_v^0}{\log p}
 =\int_1^p\sum_k p^{-k}\sum_{0\le i<a(p^k u)} m_{k,i}(u)\,dR(u).
$$

带权和与不同槽的各层如何交错无关 [31, Lemma]。在几乎所有位处权为零、域非分歧，且每列至多有一个槽，所以每个枢轴都由同一引理消失。在其余位处，即使零权也可能给出非零枢轴。

作为*局部增益*，我们可以取积分和经旗费用与按 $R$ 归一化后的任意有限支撑下界 $g_v$：
 
$$
g_v\le\frac{D_v^0/\log p-Sw}{R}.\qquad(4.2)
$$

于是 $D$ 上的两个区间只承担一次旗费用。我们把位于不同槽的层对的修正——[31, Section] 中的标量接触——与 $g_v$ 分开保留。它只依赖于 $p$ 与剖面。

**单点处的比较.** 使用第 3 节的 Galois 域 $E$ 与度量 $L_\infty$。由引理 3.1，标记非有理，所以 [31, Theorem] 允许上述所有权。在每个正权旗处，其单位权费用为 $\max\{S,-\tfrac12\int_0^\infty a(z)\,dz/z\}=S$，因为两个 $S_j$ 都是正的。我们不需要 $h(P)$ 的下界。取 $C_P,D_P$ 为 [31, Equations (2.3) and (2.4)] 中的两个阿基米德形式，$C_p^0$ 为标量接触，定理给出
 
$$
\sum_p\sum_{v\mid p}n_v
    \bigl(D_v^0-\tfrac12 C_p^0-w_v S\bigr)
 \le R h(P)+\tfrac12(C_P+D_P).
$$

在反射积分 $D_P$ 中处处使用 $+1$，得到上界 $D_+$。利用 $\sum_{v\mid p}n_v=1$ 把标量接触移到右边，再除以 $R$。于是
 
$$
\sum_p\sum_{v\mid p} n_v g_v\log p\le h(P)+\Phi,
 \qquad \Phi=\frac{C_P+D_++\sum_p C_p^0}{2R}.\qquad(4.3)
$$

由于标记不随频率变化，$\Phi$ 只依赖于剖面。我们使用下一小节证明的界
 
$$
\Phi_D<f_D=-.256040,\qquad \Phi_X<f_X=-.31891,\qquad(4.4)
$$


**纤维上的高度比较.** 取 $\Z$ 上满足 $|A|\le\min(|B|,|C|)$ 的本原和 $A=B+C$（其中 $D$），或 $X$ 上任意本原和 $\mathcal E$。在每个 $v$ 处选取目标速率 $r_{v,T}$；它们可依赖于 $v$ 处的重数，但在整个纤维上固定。置
 
$$
\gamma_v=
 \begin{cases}
 r_{v,B}\mathrm v(B)+r_{v,C}\mathrm v(C)&\text{on }D,\\
 r_{v,A}\mathrm v(A)&\text{on }X,
 \end{cases}
 \qquad
 \lambda_v=\gamma_v-\overline{g_v+\delta_v}.\qquad(4.5)
$$

横线表示对整个纤维取平均。我们把引理 3.2 中有限的坐标修正 $\delta_v$ 算作增益，于是 $\lambda_v$ 度量相对于目标的损失。给定目标，局部增益下界或损失上界断言：存在满足方程 (4.2) 及上述支撑条件的选择，使该界成立。对每个位和标记，我们在所有频率使用同一组旗基与权重。

对方程 (4.3) 取平均，并利用方程 (3.5) 与 (4.4)，得
 
$$
\sum_p\sum_{v\mid p}n_v\gamma_v\log p
 <\frac H{3m}+\mathcal R(a,b,c)+\frac14\log3+f
       +\sum_p\sum_{v\mid p}n_v\lambda_v\log p,\qquad(4.6)
$$

其中 $(a,b,c)=(|A|,|B|,|C|)/M$，而 $(m,\mathcal R,f)$ 在 $D$ 上等于 $(2,R_D,f_D)$，在 $X$ 上等于 $(4,R_X^*,f_X)$。因此负的损失会改进高度界。

## 4.2　两个常数的估计

[31, Equation] 中的标量接触把位于不同槽的每对层计数一次。把较高频率写成 $z=p^j u$、较低频率写成 $z/p^{j-k}=p^k u$，给出
 
$$
\frac{C_p^0}{\log p}
    =\int_1^p\sum_{k<j} p^{-j} a(p^k u)a(p^j u)\,dR(u).
$$

例如，在 $D$ 上 $2$ 处的槽在 $u,2u$ 处贡献 $\int_1^2 dR(u)=1/2$，涉及 $4u$ 的对又增加 $\tfrac34\int_1^{5/4}dR(u)=3/20$。读取图 4.1 中的全部重叠，得
 
$$
\sum_p C_p^0=
 \begin{cases}
   \tfrac{13}{20}\log 2+\tfrac4{15}\log 3&\text{on }D,\\
   \log 2+\tfrac13\log 3&\text{on }X.
 \end{cases}
$$


在倒数频率 $t=1/z$ 中，$dR$ 变成区间长度。各区间 $[l,h]$ 及其阶 $b$（忽略端点）为
 
$$
D\colon\ ([1/5,1/2],1),\ ([1/2,1],2),\qquad
 X\colon\ ([1/4,1],2).
$$

置 $F(t)=t\log t$（其中 $F(0)=0$），以及 $\Gamma=\gamma+\log(2\pi)$，其中 $\gamma$ 为 Euler 常数。由 [31, Equation]，每个区间对 $C_P$ 贡献
 
$$
\tfrac12 b^2\bigl[F(h)-F(l)-F(h-l)-(h-l)\Gamma\bigr].
$$

在 $D$ 上，阶为 $b'$ 的第二个区间 $[l',h']$ 也与第一个区间有一个交叉项贡献：
 
$$
-\tfrac12 bb'\bigl[F(h'-l)-F(l'-l)-F(h'-h)+F(l'-h)\bigr].
$$

对这个交叉项，各标记相同，核为 $1/|t-t'|$。我们利用 $F''(t)=1/t$ 以及 $F$ 在零点处的连续性积分。对 $D_+$，核 $1/(t+t')$ 对每一有序对（允许重复）给出
 
$$
\tfrac14 bb'\bigl[F(h+h')-F(h+l')-F(l+h')+F(l+l')\bigr].
$$

代入方程 (4.3) 得
 
$$
\begin{aligned}
 156\Phi_D&=132\log2-137\log3+90\log5+21\log7-69\Gamma,\\
 18\Phi_X&=69\log2-7\log3-15\log5-9\Gamma .
 \end{aligned}
$$

为界住这里以及局部估计中的对数，提出二的幂，把它们的变量化到 $1\le t\le2$ 附近。对 $y=(t-1)/(t+1)$，对数的级数以及余项的几何界给出
 
$$
0\le\log t-2\sum_{j=0}^{11}\frac{y^{2j+1}}{2j+1}
 \le\frac{2y^{25}}{25(1-y^2)}.\qquad(4.7)
$$

对 $\log 2,\log 3,\log 5,\log 7$，这分别给出下界
 
$$
.69314718,\quad 1.09861228,\quad 1.60943791,\quad 1.94591014,
$$

而加上 $10^{-8}$ 得上界。

为界住 Euler 常数，置
 
$$
g(n)=\sum_{j=1}^n\frac1j-\log n-\frac1{2n}
           +\frac1{12n^2}-\frac1{120n^4},\qquad
 g_+(n)=g(n)+\frac1{252n^6}.
$$

两者都趋于 $\gamma$。在每次前向差分中消去调和和，并把 $n$ 换成 $x>0$。所得两个函数趋于零，而在 $q=x(x+1)$ 下它们的导数分别为
 
$$
-\frac{5q+1}{30q^5},\qquad \frac{63q^2+35q+5}{210q^7}.
$$

因此 $g$ 递增，$g_+$ 递减。取 $g(10)<\gamma<g_+(10)$，其中 $7381/2520$ 为调和和。对 $\pi=16\arctan(1/5)-4\arctan(1/239)$ 中的两个交错级数各取十项，并用下一项界住误差，给出 $3.14159265358<\pi<3.14159265360$。由方程 (4.7) 现在得到 $2.41509272<\Gamma<2.41509275$。使用 $\Gamma$ 的下端点（其两个系数都为负）以及上面的对数界，就证明了方程 (4.4)。

## 4.3　局部提升与枢轴

为界住方程 (4.6) 中的损失，我们需要枢轴的下界。固定位 $v\mid p$，并通过诱导 $v$ 的嵌入把 $E$ 看作 $\overline{\Q}_p\subset\C_p$ 的子域。选取 $\Z^2$ 的一组基 $\alpha,\beta$，使得在其中 $P=[\alpha+s\beta]$，其中 $s\in E$ 在 $v$ 处为整。当不要求特定旗时，总可以按坐标轴的次序做到这一点。于是行 $\alpha+s\beta$ 是本原的。第一层通过 $\mathrm v(s)$ 度量与 $[\alpha]$ 的接近程度。计算使用 $s$ 的两个提升。一个属于用于公共列的环，在槽 $k$ 处有求值 $s^{p^k}$；另一个在每个槽处选取，使其在那里有求值 $s$。在基槽 $k=0$ 处两个求值一致，提升之差进入第二层。我们回顾 [31, Sections 2.1–2.3] 中的构造。

**两个提升.** 我们取 $A_{\inf}=W(\mathcal O_{\C_p^\flat})$，即 $\mathcal O_{\C_p^\flat}=\varprojlim_{x\mapsto x^p}(\mathcal O_{\C_p}/p)$ 上的 $p$ 典型 Witt 向量环 [43]。对 $t\in\mathcal O_{\C_p}$ 选取根 $t^{(0)}=t$；对 $i\ge0$ 选取根 $(t^{(i+1)})^p=t^{(i)}$。它们的约化给出倾斜中的一个元素，其泰希米勒提升记为 $\langle t\rangle$，称为 $t$ 的一个*括号*。括号的乘法对应于根系的乘法。特别地，当 $t\ne0$、$\mathrm v(t')\ge\mathrm v(t)$ 时，由逐坐标除法，$\langle t\rangle$ 在 $A_{\inf}$ 中整除 $\langle t'\rangle$。有限赋值相等的括号相差一个单位因子。

环 $A_{\inf}$ 是一个整环，带有 Frobenius 自同构 $\varphi$ 以及 Fontaine 的满射
 $\theta:A_{\inf}\to\mathcal O_{\C_p}$
[18, Section 1.2.2]。固定 $p$ 的一个括号。对 $k\ge0$，我们有
 
$$
\begin{array}{lll}
 \varphi\langle t\rangle=\langle t\rangle^p,&
 \theta_k=\theta\varphi^k,&
 \theta_k\langle t\rangle=t^{p^k},\\
 \xi=p-\langle p\rangle,&
 \xi_k=\varphi^{-k}\xi,&
 \ker\theta_k=\xi_k A_{\inf}.
 \end{array}
$$

在 $H_{k,2}=A_{\inf}[1/p]/(\xi_k^2)$ 中，由 $\theta_k$ 给出的求值像为 $\C_p$，核的平方为零。记 $\xi_k V$ 为 $\xi_k$ 乘以 $V\in\C_p$ 的任一提升。这把核等同于 $\C_p$，作为 $\C_p$ 上的向量空间，因为 $\xi_k$ 在取商之前是正则的。把 $A_{\inf}$ 在非零括号集合处局部化。在这个 $\operatorname{Frac}(A_{\inf})$ 的子环中，对非整 $t$ 置 $\langle t\rangle=\langle 1/t\rangle^{-1}$。映射 $A_{\inf}\to H_{k,2}$ 延拓到这个局部化，因为每个非零括号都有非零求值，因而是那里的单位。

包含 $\overline{\Q}_p\subset\C_p$ 的映射在 $k=0$ 处由 [33, Lemma] 唯一地提升为 $\varphi$-代数映射 $t\mapsto\widetilde t_k$，映入 $H_{k,2}$，一般情形再通过 $\varphi^k:H_{k,2}\to H_{0,2}$ 运输。于是 $\theta_k\widetilde t_k=t$ 且 $\varphi^k\widetilde t_k=\widetilde t_0$。对整 $t$，按 [33, Definition] 定义 $\partial t\in\C_p$：
 
$$
\widetilde t_0=\langle t\rangle+\xi\,\partial t
 \qquad(t\in\overline{\Q}_p)
$$

括号不必保持加法。取 $\langle1\rangle=1$ 时，有 $p\langle1\rangle-\langle p\rangle=\xi$，所以对这些选择有 $\partial1=0$ 与 $\partial p=1$。

在局部估计中，$c$ 是与旗的接触的下界。我们使用数据
 
$$
\mathrm v(s)\ge c,\qquad \mathrm v(\partial s)\ge d,\qquad
 c\ge0,\quad d\le c .\qquad(4.8)
$$

限制 $d\le c$ 使这些界与 $s$ 的根选择无关，下面的引理 4.1 将说明这一点。

**读取各层.** 在基频 $1\le u<p$ 处，置 $x=wu$。先取 $x$ 为有理数。令 $T$ 为赋值 $x/2$ 的括号，即 $\mathrm v(\theta T)=x/2$。$u$ 处的所有槽都使用同一输入列 $\boldsymbol y\in A_{\inf}[1/T]^2$，其中
 
$$
Y_1=\alpha\boldsymbol y\in T A_{\inf},\qquad
 Y_2=\beta\boldsymbol y\in T^{-1}A_{\inf}.
$$

由幺模性，两个坐标独立取值。在槽 $k$ 处，括号 $T$ 求值为一个赋值 $p^k x/2=zw/2$ 的元素，其中 $z=p^k u$。由于 $\theta_k$ 把 $A_{\inf}$ 满射到 $\mathcal O_{\C_p}$，这给出上面孤立检验中的两个变化范围。构成
 
$$
F_k=Y_1+\widetilde s_k Y_2\quad\text{in }H_{k,2}.
$$

在第零层读取 $\theta_k F_k$，并对二阶槽在第一层读取 $\theta_k(F_k/\xi_k)$。每一步都把输入限制到前面所有读取的公共核上。因此在第一层有 $F_k\in\xi_k H_{k,2}$。任意两个模 $\xi_k$ 的商相差 $\xi_k H_{k,2}$ 中的一个元素，所以它们给出相同的求值。枢轴 $m_{k,i}(u)$ 是第 $i$ 层非零输出的最小赋值 $\mathrm v$。这些最小值存在，并连续延拓到实 $x$。只要在每槽中第零层先于第一层，它们以权 $p^{-k}$ 的加权和就与读取次序无关 [31, Lemma]。

对相容的括号，一阶系数精确满足乘积法则。对整元素的和，我们必须允许整误差。

**引理 4.1（一阶系数）**　对 $\Q_p$ 上的代数自变量，当括号相容相乘时，$\partial$ 满足乘积法则。对 $t\ne0$，置 $\partial\log t=(\partial t)/t$。固定 $\xi$ 时，改变 $t$ 的根使 $\partial\log t$ 改变一个整元素。对 $\Z_p$ 上多项式 $Q$ 和整代数自变量 $\mathbf t$，
 
$$
Q(\mathbf t)=0\quad\Longrightarrow\quad
 \sum_i Q_{X_i}(\mathbf t)\,\partial t_i\in\mathcal O_{\C_p}.
$$

在 $\Q_p$ 的一个有限驯扩张（分歧指数 $e_0$）中，
 
$$
\mathrm v(\partial\log t)\ge-1\quad(t\ne0),\qquad
 \mathrm v(\partial t)\ge\max\{-1+1/e_0,\mathrm v(t)-1\}
       \quad(t\ \text{integral}).
$$

对非分歧单位 $a$ 和 $m\in\Z$，有 $\partial\log(p^m a)\equiv m/p\pmod{\mathcal O_{\C_p}}$。

**证明**　把 $H_{0,2}$ 中的展开相乘，即得乘积法则。$t\ne0$ 的两个括号之比属于 $1+\xi A_{\inf}$，只需对根系取除法并在 $\theta$ 处求值。这证明了关于选择的部分。把 $A_{\inf}$ 中的 $\ker\theta$ 换成另一个生成元，会把系数乘以 $A_{\inf}$ 的一个单位的求值。对于多项式法则，$Q$ 在代数提升处消失。它在各括号处的值属于 $\xi A_{\inf}$，因为其求值为零。展开到一阶即得所称的整性。对 $\Z_p$ 上多项式的 $YB(\mathbf t)-A(\mathbf t)=0$ 应用这一点，就在 $B(\mathbf t)$ 是单位且输入为整时，得到允许整误差的通常商法则。

多项式法则通过对具有可分约化的生成元取多项式，给出 $\partial$ 在非分歧整数上的整性。对最大非分歧子域上的 uniformizer $\pi$，其 Eisenstein 多项式在 $\pi$ 处的导数赋值为 $1-1/e_0$。确实，由于 $p\nmid e_0$，导数首项的赋值就是此值，而其余项的赋值至少为一。把系数当作多项式法则的自变量来对待，给出 $\mathrm v(\partial\pi)\ge-1+1/e_0$。用 $\pi$ 中的多项式表示，这一界延拓到该域的所有整数。把非零 $t$ 分解为 $\pi$ 的幂与一个单位之积，现在给出对数界，从而得出关于 $\partial t$ 的另一个估计。最后一个同余由使用 $\partial p=1$ 以及 $\partial a$ 的整性得到。□

例如，令 $p$ 为奇数，$s^2=p$，并按 [33, Section] 取 $\langle p\rangle=\langle s\rangle^2$。则 $2s\,\partial s=1$，所以尽管 $s$ 是整的，仍有 $\mathrm v(\partial s)=-1/2$。

在为 $\mathrm v(\partial\log t)$ 证明非正下界时，我们可以为每个乘积或商分别选取相容括号。这在方程 (4.8) 中已足够，因为 $d\le c$。为了保留 $\mathrm v(\partial s)$ 的正界，我们经常会在使用乘积法则之前先分解 $s$。

## 4.4　孤立频率与成对情形

我们先孤立地检验每个频率。从其他槽去掉条件会扩大读取某一层所在的核，所以其最小赋值只会下降 [31, Equation]。方程 (4.3) 中的常数 $\Phi$ 已经计入了标量接触。因此对 $c,d$（方程 (4.8) 中的界），[31, Lemma] 允许在方程 (4.2) 中作如下选择，以 $\log p$ 为单位：
 
$$
\begin{aligned}
 g_v&=\frac1R\left(\int_0^\infty I_{a(z)}(wz)\,dR(z)-Sw\right),\\
 I_0(x)&=0,\qquad I_1(x)=\min\{x/2,c-x/2\},\\
 I_2(x)&=\min\{x,d,2c-x\}.
 \end{aligned}\qquad(4.9)
$$

例如，取 $(c,d)=(3/2,1/2)$、$w=1/2$，在 $z=3$ 处单层界为 $3/4$，双层界为 $1/2$。这是在 $D$ 的较高频率处只使用一层的一个原因。

对 $p\ge5$，每个基频 $u$ 至多有一个槽。在 $2$ 与 $3$ 处，我们可以同时检验 $u$ 与 $pu$。如图 4.1 所示，当 $1\le u<\min(2,5/p)$ 时它们的阶在 $D$ 上为 $2,1$，而当 $1\le u<4/p$ 时在 $X$ 上为 $2,2$。

关键在于读取 $pu$ 时保留 $u$ 处的两个核条件。例如，在零权下，$\partial s$ 的负赋值迫使 $\theta(Y_2)$ 在该核上有正赋值。我们将看到 $\theta_1(Y_2)$ 随后也有正赋值，从而改进 $pu$ 处第一枢轴的界。

**引理 4.2（两个频率）**　假设方程 (4.8) 成立。设 $1\le u<p$、$q=p^k$，其中 $k\ge1$ 为整数，并设 $u,qu$ 处的槽的阶为 $2,j$。置 $x=wu$。由于 $dR(qu)=dR(u)/q$，每个上枢轴携带权 $1/q$ 对 $dR(u)$。对任意可测的不交对选择，我们可以如下替换方程 (4.9) 中的 $I_2(x)+I_j(qx)/q$。

1. 对 $j=1$、$x\le c$，我们可以使用
 
$$
\begin{aligned}
 J_q(x;c,d)=\min\big\{&x/2+c/q,\ x/2+d+1/q,\\
                      &3x/2+2/q,\ d-x/2+(c+1)/q\big\}.
 \end{aligned}\qquad(4.10)
$$

对 $c=w=0$、$d\le0$，这就是 $\min\{0,d+1/q\}$。

更精确地说，选取 $s$ 的一个括号（与 $x,q$ 无关）并置 $\delta=\mathrm v(\partial s)$。当 $u$ 处的两层先被读取时，它们之和为 $L=\min(x,\delta)$，且上枢轴满足
 
$$
m_{k,0}(u)/q\ \ge\ J_q(x;c,\delta)-L .
$$

即使 $\delta>c$（包括 $\delta=+\infty$），也在方程 (4.10) 中使用同一最小值。

2. 对 $j=2$、$q=p$、$w=0$、$d\le0$，我们可以使用
 
$$
\min\{0,(2+(p+1)d)/p\}.\qquad(4.11)
$$


例如，在 $p=2$ 处取 $c=w=0,\ d=-1/2$。对 $1\le u<2$，对 $u,2u$ 的孤立界在 $D$ 上之和为 $-1/2$，在对 $dR(u)$ 时的 $X$ 上之和为 $-3/4$。方程 (4.10) 与 (4.11) 把两个界都提高到零。

**证明**　在每个 $u$ 处，我们可以通过去掉所有其他槽的条件来单独处理每一对。由于只有有限多个选择，每个选择都有有界的分段连续估计，所得界可以积分。先读取 $u$ 处的两层。为使用它们在 $qu$ 处的公共核，注意对 $Y\in A_{\inf}$，
 
$$
\mathrm v(\theta_k Y)\ge\min\{1,q\,\mathrm v(\theta Y)\}.\qquad(4.12)
$$

确实 $Y-\langle\theta Y\rangle\in\xi A_{\inf}$，且 $\theta_k\langle t\rangle=t^q$，而 $\theta_k\xi=p-p^q$ 的赋值为一。

*两个下层.* 两种情形下都有 $x\le c$。按 (i) 固定 $\langle s\rangle$，并写 $D_s=\partial s$，故 $\delta=\mathrm v(D_s)$。先设 $x$ 为有理数。对输入中所用的赋值 $x/2$ 的括号 $T$，取 $r=\theta(T^2)$ 与 $\langle r\rangle=T^2$。于是 $\mathrm v(r)=x$，旗坐标为
 
$$
(Y_1,Y_2)=T^{-1}(\langle r\rangle y_1,y_2),
   \qquad y_1,y_2\in A_{\inf}.
$$

我们去掉公因子 $T^{-1}$ 计算，然后每层减去 $x/2$ 以恢复它。确实它在每个 $H_{k,2}$ 中都是单位，因此不改变核；而它在 $qu$ 处的赋值为 $-qx/2$，同时上枢轴的权为 $1/q$。

在此调整之前，由求值 $r\theta(y_1)+s\theta(y_2)$，第一枢轴为 $x$。它的核由下式给出：
 
$$
y_1=-\langle s/r\rangle y_2+\xi y,\qquad y\in A_{\inf},
 \qquad \langle r\rangle\langle s/r\rangle=\langle s\rangle .
$$

商括号是整的，因为 $\mathrm v(s)\ge x$。利用 $\widetilde s_0=\langle s\rangle+\xi D_s$，在 $H_{0,2}$ 中该核上的输出变为
 
$$
\langle r\rangle y_1+\widetilde s_0 y_2
    =\xi\bigl(r\theta(y)+D_s\theta(y_2)\bigr).
$$

第二层读取 $\xi$ 的系数。由于 $y,y_2$ 独立变化，其枢轴为 $\min(x,\delta)$。因此 $u$ 处调整后的和为
 
$$
L=x+\min(x,\delta)-2(x/2)=\min(x,\delta).
$$

在公共核 $r\theta(y)=-D_s\theta(y_2)$ 上。由于 $y,y_2$ 是整的，公共赋值至少为 $\max(x,\delta)$。于是写 $t_+=\max(t,0)$，有
 
$$
\begin{aligned}
  \mathrm v(\theta y_2)&\ge (x-\delta)_+,
  &\mathrm v(\theta_k y_2)&\ge e_2=\min\{1,q(x-\delta)_+\},\\
  \mathrm v(\theta y)&\ge (\delta-x)_+,
  &\mathrm v(\theta_k y)&\ge e_y=\min\{1,q(\delta-x)_+\},
 \end{aligned}
$$

其中右列来自方程 (4.10)。若 $D_s=0$，第二层迫使 $\theta(y)=0$，给出 $e_2=0,\ e_y=1$。

*第一个上层.* 在上槽 $\theta_k\widetilde s_k=s$ 处，而 $\theta_k\langle s\rangle=s^q$。于是代入 $y_1$，得到调整前的第一个上读数：
 
$$
(s-s^q)\theta_k(y_2)+r^q\theta_k(\xi)\theta_k(y).\qquad(4.13)
$$

由于 $\mathrm v(s-s^q)\ge c$ 与 $\mathrm v(\theta_k\xi)=1$，恢复 $T^{-1}$ 后有
 
$$
\frac{m_{k,0}(u)}q
 \ge\frac1q\min\{c+e_2,qx+1+e_y\}-\frac x2
          =J_q(x;c,\delta)-L.\qquad(4.14)
$$

为展开最小值，使用 $L+(x-\delta)_+=x$ 与 $L+(\delta-x)_+=\delta$。方程 (4.10) 中的四项关于最后一个自变量非减，所以加上 $L$ 后，可以把 $\delta$ 换成 $d$。由枢轴的连续性 [31, Lemma]，关于 $L$ 的公式和方程 (4.12) 中的界对实 $x$ 也成立。

*零权下的第二个上层.* 在情形 (ii) 中取 $q=p$、$x=0$ 与 $T=1$。我们必须在其第一次读取的核上把上输出除以 $\xi_1$。应用 $\varphi$ 以便在 $H_{0,2}$ 中工作，那里除数变为 $\xi$。由唯一性，$s$ 在那里的代数提升仍为 $\langle s\rangle+\xi D_s$。置
 
$$
a_s=\langle s\rangle-\langle s\rangle^p,\qquad
 b=\varphi(\xi)=b_0+\xi,\qquad b_0=\langle p\rangle-\langle p\rangle^p .
$$

在下核上，$H_{0,2}$ 中的上输出为
 
$$
b\varphi(y)+(a_s+\xi D_s)\varphi(y_2).
$$

用 $\theta$ 对此表达式求值，就给出方程 (4.11) 中的第一个上层，因为 $\theta\varphi=\theta_1$。

若 $\delta\ge-1/p$，在方程 (4.12) 中使用较弱的接触界 $c=0$。加上 $L$，我们发现前三个加权枢轴之和至少为 $J_p(0;0,\delta)=\min\{0,\delta+1/p\}=0$。在第一次上读取的核上，整部 $b\varphi(y)+a_s\varphi(y_2)$ 属于 $\xi A_{\inf}$。对第二层的其余贡献 $D_s\theta_1(y_2)$ 也是整的，因为 $\delta+e_2\ge0$。

现在令 $\delta=-\ell<-1/p$。这里即使除以 $\xi$ 之后，我们仍能在部分输出中保留一个因子 $\langle p\rangle$。由第二个下方程，可写 $y_2=-\langle1/D_s\rangle y+\xi t$，其中 $t\in A_{\inf}$。置 $Y=\varphi(y)$、$Z=\varphi(t)$ 与 $h=\langle1/D_s\rangle^p$，故 $\varphi(y_2)=-hY+bZ$。用下标 $*$ 表示由 $\theta$ 给出的求值。由于 $\mathrm v(h_*)=p\ell>1$ 与 $\mathrm v(b_*)=1$，第一个上枢轴至少为一。在其核上有
 
$$
b_*(Y_*+a_{s,*}Z_*)=a_{s,*}h_*Y_* .
$$

展开 $b=b_0+\xi$，得到 $H_{0,2}$ 中的完整输出为
 
$$
b_0(Y+a_s Z)-a_s hY
     +\xi\bigl(Y_*+a_{s,*}Z_*+D_s\,\theta_1(y_2)\bigr).
$$

$A_{\inf}$ 中的差 $b_0(Y+a_s Z)-a_s hY$ 求值为零。$b_0$ 与 $h$ 都被 $\langle p\rangle$ 整除，后者由于 $p\ell>1$。去掉该括号后，商仍有零求值，因而属于 $\xi A_{\inf}$。因此这个差对第二层贡献至少一的赋值。对显式的 $\xi$ 项，核方程给出 $\mathrm v(Y_*+a_{s,*}Z_*)\ge p\ell-1$，而 $e_2=1$ 给出 $\mathrm v(D_s\theta_1(y_2))\ge1-\ell$。于是这一对至少贡献
 
$$
-\ell+\frac{1+\min\{p\ell-1,1-\ell\}}p
         =\min\{0,(2-(p+1)\ell)/p\}.
$$

由于 $d\le\delta$，这就证明了方程 (4.11)。□

**在二处的第三个频率.** 在 $D$ 上 $p=2$ 处，对 $1\le u<5/4$，我们可以在 $u,2u$ 之后读取 $4u$。$2u$ 处的额外条件只会缩小 $4u$ 的核，所以引理 4.2(i) 中关于 $m_{k,0}(u)/q$ 的界适用于两个上槽。对 $x\le c$，我们得到相对于 $dR(u)$ 的下界
 
$$
J_2(x;c,\delta)+J_4(x;c,\delta)-L,\qquad
           L=\min(x,\delta).
$$

两对都包含同样的两个下层，我们只计一次。可以把 $J_2(x;c,\delta)$ 减弱为 $J_2(x;c,d)$。在 $J_4(x;c,\delta)-L$ 中我们保留实际的 $\delta$，因为被减去的项也依赖于它。对 $w=0$，方程 (4.12) 给出 $4u$ 的界为
 
$$
J_4(0;c,\delta)-\min(0,\delta)
 =\tfrac14\min\{c+\min(1,4(-\delta)_+),\ 1+\min(1,4\delta_+)\}.\qquad(4.15)
$$

当 $c\ge1$ 或 $\delta\le-1/2$ 时，它至少为 $1/4$；当 $\delta\ge d\ge0$ 时，它至少为 $\min\{c,2,1+4d\}/4$。
