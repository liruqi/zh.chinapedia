---
title: §3　两个具有相同六面旗的覆盖
sidebar_position: 3
tags: [AI数学, OpenAI, 比尔猜想, 费马大定理, 数论, 全译]
---

# §3　两个具有相同六面旗的覆盖

为证明定理 1.2 与定理 1.3，我们把本原和 $A=B+C$ 视为射影直线上的一个点 $-B/C$。$B,C,A$ 的整除性分别对应于与 $0,\infty,1$ 的局部接近。我们构造两个覆盖，在上面可以用同一组六个有理目标来度量这种接近。覆盖 $D$ 同时度量 $B$ 与 $C$，而覆盖 $X$ 度量 $A$。$-B/C$ 上方各点的平均高度首项分别为 $H/6$ 与 $H/12$。

## 3.1　纤维与有理目标

我们用 $D$ 表示 $\Z$ 中的和，其中 $|A|\le\min(|B|,|C|)$，并允许 $B,C$ 取任一次序。用 $X$ 表示 $\mathcal E$ 中任意本原和，包括 $\Z$ 中的和。在两个环中都把 $L_T=\log|T|$ 写作 $T=A,B,C$。在源坐标 $U$ 中，目标将构成两个三角形 $U^3=1$ 与 $U^3=-1$。为把这些三角形送到所需的基点，我们在立方映射之后接一个分式线性变换，再接平方或四次幂。$-B/C$ 上方的纤维由下式给出：
 
$$
\begin{array}{cll}
 D & \qquad r^2=-B/C & \qquad\displaystyle U^3=\frac{1+r}{1-r}\\[10pt]
 X & \qquad t^4=-B/C & \qquad\displaystyle U^3=r=i\frac{1+t}{1-t}
\end{array}
\qquad (i^2=-1).\qquad(3.1)
$$

由于 $ABC\ne0$，基坐标避开 $0,1,\infty$。因此 $D$ 上的 $r$ 与 $X$ 上的 $t$ 都不能取 $0,1,-1$ 或 $\infty$。每个值给出三个不同点，在 $D$ 上共六个点，在 $X$ 上共十二个点。在 $D$ 上，变换 $U\mapsto\zeta U$ 与 $U\mapsto1/U$ 分别固定和取反 $r=(U^3-1)/(U^3+1)$。它们在 $K$ 上生成一个六阶二面体群，按次数计正好穷尽全部覆叠变换。

图 3.1 描绘了六边形 $U^6=1$ 的像。我们把基值 $0,\infty,1$ 用 $B=0,C=0,A=0$ 标记。在 $D$ 上，两个三角形分别穷尽 $B=0$ 与 $C=0$ 上方的纤维，其中由 $r$ 的平方产生重数二。在 $X$ 上，六个顶点都是 $A=0$ 上方的单点。$A=0$ 上方的其余点是 $t=-1,1$ 上方的 $U=0,\infty$，每个重数为三。例如，在剩余特征为 $p>3$ 的位处，若 $A$ 约化为零，则 $t$ 的四个值约化为 $t^4=1$ 的四个不同根，因为 $C$ 在那里是单位。因此 $X$ 上恰有一半的点约化为六边形的顶点，即那些使 $t$ 约化为 $i$ 或 $-i$ 的点。

![图 3.1：在 $D$ 上，三角形 $U^3=1$ 与 $U^3=-1$ 分别位于 $0$ 与 $\infty$ 上方，每个顶点处的分歧指数为二。在 $X$ 上，六个顶点都位于 $1$ 上方，分歧指数为一。](./img/beal-fig3-1-hexagon.png)

我们使用的高度不等式要求目标直线是有理的。共轭把每个顶点 $\omega$ 送到 $1/\omega$，它在差一个伸缩的意义下交换 $(1,\omega)$ 的两个分量。如同 [33, Section] 中 $\Q(\sqrt3)$ 上的十二次单位根的情形，我们选取一个矩阵，其两行也被共轭交换，这里差一个符号。置
 
$$
L(U)=(1,U)\begin{pmatrix}1&\zeta\\-1&-\zeta^2\end{pmatrix}
       =(1-U,\zeta-\zeta^2 U),\qquad P_U=[L(U)] .\qquad(3.2)
$$

行列式为 $\rho=\zeta-\zeta^2$，所以这是 $K=\Q(\zeta)$ 上的射影变换。由于 $\overline{P_U}=P_{1/\overline U}$，每个满足 $\omega^6=1$ 的 $P_\omega$ 都属于 $\mathbb P^1(K)$，并被共轭固定。我们把这六条有理直线称为*旗*。和上方每个点 $P_U$ 将依次充当*标记*，即被检验与各旗接近程度的点。对非有理标记，[31, Theorem] 让我们在每个有限位选取一面旗和一个非负权，且只有有限多个非零权。

**引理 3.1**　在以下两种情形中，本原和 $A=B+C$ 上方的每个标记 $P_U$ 都是非有理的。在 $D$ 上取 $A,B,C\in\Z$，其中 $|A|\le\min(|B|,|C|)$；在 $X$ 上任取 $A,B,C\in\mathcal E$。

**证明**　若 $P_U$ 是有理数，则逆变换给出 $U\in K$，共轭给出 $|U|=1$。在 $D$ 上有 $BC<0$，否则 $|A|=|B|+|C|$。于是 $r$ 是非零实数，这排除了 $|1+r|=|1-r|$。

在 $X$ 上有
 
$$
U^3+i=\frac{2i}{1-t}\ne0,\qquad
 t=\frac{U^3-i}{U^3+i}\in K(i).
$$

由于 $U^3/i$ 模为一，共轭把 $t$ 送到 $-t$。特别地 $t^4>0$。因 $i\notin K$，$K(i)$ 的、取反 $i$ 的 $K$-自同构固定 $U$ 并把 $t$ 送到 $1/t$。它固定 $t^4=-B/C$，从而 $t^4=t^{-4}$。正性给出 $t^4=1$，与 $A\ne0$ 矛盾。□

## 3.2　度量与局部接触

在包含 $K,i$ 及方程 (3.1) 中全部根的一个有限 Galois 扩张 $E/\Q$ 中工作。我们可以扩大 $E$ 使其包含齐次坐标。对每个有限位 $v\mid p$，固定一个到 $\C_p$ 中、诱导 $v$ 的嵌入，并写
 
$$
n_v=\frac{[E_v:\Q_p]}{[E:\Q]},\qquad
 \nu_v=-\log|\cdot|_v,\qquad \nu_v(0)=+\infty,\qquad
 \mathrm v=\frac{\nu_v}{\log p},\qquad \mathrm v(p)=1.
$$

用 $\langle\cdot\rangle_p$ 表示 $v\mid p$ 上以 $n_v$ 为权的平均，用 $\langle\cdot\rangle_\infty$ 表示 $E$ 在 $\C$ 中各嵌入上的均匀平均。

为在无交叉项的情况下计算高度，消除方程 (3.2) 两行之间的交叉项，选 $L_\infty\in\operatorname{SL}_2(\R)$ 使其 Gram 矩阵为
 
$$
L_\infty L_\infty^{\mathsf T}
    =\frac{2}{\sqrt3}\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
$$

这个正定矩阵的行列式为一。范数 $\|x\|_\infty=\|xL_\infty\|_2$ 使方程 (3.2) 中的两个系数行正交且等长 $3^{1/4}$。在有限位取 $\|x\|_v=\max_j |x_j|_v$。由乘积公式，高度
 
$$
h([x])=\big\langle\log\|x\|_\infty\big\rangle_\infty
                  +\sum_p\sum_{v\mid p}n_v\log\|x\|_v
$$

与表示该点的非零行无关。各旗在原始整坐标下有两种长度，因而有两个高度 $S_0,S_1$。代入方程 (3.2) 得
 
$$
\begin{array}{cccccc}
 & \omega & \qquad & \text{representatives in order} & \qquad &
 \text{height}\\ \hline
 \text{short}&1,\zeta,\zeta^2 &(0,1)&(1,-1)&(1,0)&
 S_0=\tfrac12\log(2/\sqrt3)\\
 \text{long}&-1,-\zeta,-\zeta^2 &(2,-1)&(1,1)&(1,-2)&
 S_1=S_0+\tfrac12\log 3 .
\end{array}
$$


在有限位，若一行的最小赋值为零，就称它为本原的。$P_U$ 与 $P_\omega$ 的*接触*是局部本原代表的行列式的赋值。把整旗行 $\alpha$ 补成 $\Z^2$ 的一组基 $\alpha,\beta$。若接触为正，则标记的一个本原行在 $\alpha$ 上的系数是单位，而在 $\beta$ 上的系数非单位。于是 $P_U=[\alpha+s\beta]$，其中 $\mathrm v(s)$ 等于接触。

为过渡到本原行，置
 
$$
e(U)=
 \begin{cases}
    \min\{1/2,\mathrm v(1-U)\} & p=3,\ \mathrm v(U)\ge0,\\
    0 & \text{otherwise}.
 \end{cases}
$$

$L(U)$ 的第二个分量为 $\zeta^2(1-U)+\rho$，所以该行的最小赋值是 $\min(0,\mathrm v(U))+e(U)$。由于 $\det(L(U),L(\omega))=\rho(\omega-U)$，接触为
 
$$
\mathrm v(U-\omega)-\min(0,\mathrm v(U))
        +\mathrm v(\rho)-e(U)-e(\omega).\qquad(3.3)
$$

把 $\tau=\mathrm v(U-\omega)$ 记为深度。对远离 $3$ 的整 $U$，接触等于 $\tau$。在 $3$ 处，满足 $\tau\ge1/2$ 的短旗给出 $e(U)=1/2$，接触为 $\tau-1/2$；满足 $\tau>0$ 的长旗给出 $e(U)=0$，接触为 $\tau+1/2$。

例如，令 $p>3$。在 $D$ 上，若 $\mathrm v(B)>0$，则 $U^3-1=2r/(1-r)$ 的赋值为 $\mathrm v(B)/2$。三个单位立方根在模约化后仍互异，所以每个标记都与一面短旗有上述接触。在 $X$ 上，若 $\mathrm v(A)>0$，约化为顶点的六个点保留完整的阶 $\mathrm v(A)$ 作为接触。确实，$1-t^4=A/C$ 在每个这样的点的约化处恰有一个消失因子，而分式线性变换和立方映射在那里都有单位导数。

## 3.3　平均高度

我们将对每个标记应用一次高度不等式并取平均。高度或局部贡献上的横线表示对方程 (3.1) 整个纤维的算术平均。在任一位处，我们对 $i,\zeta$ 和所有点使用同一个嵌入。于是这些点的像给出该嵌入数据的全部局部根，即使这些点分属若干 Galois 轨道。

在 $D$ 上置 $(m,z)=(2,r)$，在 $X$ 上置 $(m,z)=(4,t)$。为了对称处理 $U^3$ 的分子与分母，选 $\mu^3=1-z$ 并令 $\lambda=\mu U$。则 $\lambda^3=\epsilon(1+z)$，其中在 $D$ 上 $\epsilon=1$，在 $X$ 上 $\epsilon=i$。我们把标记表示为
 
$$
\mu L(U)=\mu(1,\zeta)-\lambda(1,\zeta^2).
$$


在 $2$ 处，$1+z$ 与 $1-z$ 都可以有正赋值，从而降低高度。为度量这个效应，置
 
$$
b_2=\min\{\mathrm v(1+z),\mathrm v(1-z)\}-\min\{0,\mathrm v(z)\}
 \qquad(v\mid 2).
$$

超度量不等式给出 $b_2\ge0$，而和 $2$ 与差 $2z$ 给出 $b_2\le1$。对每个奇素数，类似的表达式为零。结合 $3$ 处坐标变换带来的修正，这给出以下高度缩减量（以 $\log p$ 为单位）：
 
$$
\delta_v=
 \begin{cases}
   b_2/3 & p=2,\\
   e(U) & p=3,\\
   0 & p>3 .
 \end{cases}
$$


在无穷远处，正交性给出
 
$$
\|\mu L(U)\|_\infty^2
      =\sqrt3\bigl(|1+z|^{2/3}+|1-z|^{2/3}\bigr).
$$

对括号中的和取立方，出现一个关于该和线性、系数为 $3|1-z^2|^{2/3}$ 的项。此系数在 $z\mapsto-z$ 作用下不变。在 $X$ 上它会在 $z\mapsto iz$ 下改变，所以我们必须计入两对相反的 $z\mapsto iz$ 次根。

用归一化模长 $(a,b,c)=(|A|,|B|,|C|)/M$，置
 
$$
s=b+c,\qquad q=2(\sqrt b+\sqrt c),\qquad
 x_\pm=s\pm\sqrt{s^2-a^2}.
$$

我们将看到，在 $X$ 上 $c|1-z^2|^2$ 取 $x_+,x_-$ 的值，每一对对应一个值。对 $Q>0$ 与 $y\ge0$，令 $Z_Q(y)$ 为 $Z^3=3yZ+Q$ 的唯一正根。确实，$y=(Z^2-Q/Z)/3$ 在 $Z\ge Q^{1/3}$ 上从零递增到无穷。定义
 
$$
\begin{aligned}
R_D(a,b,c)&=\tfrac12\log Z_{2s}(a^{2/3}),\qquad(3.4)\\
R_X^*(a,b,c)&=\tfrac14\sum_{\pm}\log Z_q(x_\pm^{1/3}).\qquad(3.5)
\end{aligned}
$$


**引理 3.2**　对方程 (3.1) 中的本原和，在 $D$ 上取 $\mathcal R=R_D$，在 $X$ 上取 $\mathcal R=R_X^*$。平均高度为
 
$$
\overline{h(P_U)}
  =\frac{H}{3m}+\frac14\log3+\mathcal R(a,b,c)
   -\big\langle\overline{\delta_v}\big\rangle_2\log2
   -\big\langle\overline{\delta_v}\big\rangle_3\log3 .\qquad(3.6)
$$

在 $D$ 上，对每个标记，公式在去掉横线后成立。

**证明**　在有限位，$\mu L(U)$ 的最小赋值为
 
$$
\min\{\mathrm v(\mu),\mathrm v(\lambda)\}+e(U)
      =\tfrac13\min\{0,\mathrm v(z)\}+\delta_v .
$$

由于 $z^m=-B/C$ 与 $B,C$ 互素，这给出
 
$$
\log\|\mu L(U)\|_v
    =-\frac{1}{3m}\log |C|_v-\delta_v\log p.
$$

由乘积公式，因为 $C$ 的所有共轭模为 $|C|$，首项按权 $n_v$ 求和为 $L_C/(3m)$。

把 $L_C=H+\log c$ 与无穷处平方范数结合并提取 $H/(3m)+(\log3)/4$，剩下 $\tfrac12\log Y$ 的平均，其中
 
$$
Y=c^{2/(3m)}\bigl(|1+z|^{2/3}+|1-z|^{2/3}\bigr).
$$

取立方并利用 $|z|^m=b/c$ 得
 
$$
Y^3=2(b^{2/m}+c^{2/m})+3c^{4/(3m)}|1-z^2|^{2/3}Y .
$$

在 $D$ 上 $c|1-r^2|=a$，所以每个根给出 $Y=Z_{2s}(a^{2/3})$。

在 $X$ 上固定任一四次根 $t$。相反的两对 $\{t,-t\}$ 与 $\{it,-it\}$ 给出量 $c|1-z^2|^2$ 的两个值，即 $c|1-t^2|^2$ 与 $c|1+t^2|^2$。它们的和为 $2s$，积为 $c^2|1-t^4|^2=a^2$。因此计重数它们就是 $x_+,x_-$。每一对给出六个标记，故在每个嵌入处平均值恰为方程 (3.5)。□

对艾森斯坦界，我们取 $|A|=M$，并想在 $R_X^*(1,b,c)$ 中把 $b,c$ 换成 $1,1$。由于 $x_-$ 随 $b+c$ 增大而减小，我们改为把方程 (3.5) 的两个加项合在一起比较。

**引理 3.3**　在 $a,b,c>0$ 上，$a\le b+c$ 时，$R_D$ 与 $R_X^*$ 各自关于每个变量非减。对 $h>0$，它们满足
 
$$
R_D(ha,hb,hc)=R_D(a,b,c)+\tfrac16\log h,\qquad
 R_X^*(ha,hb,hc)=R_X^*(a,b,c)+\tfrac1{12}\log h .
$$

并且
 
$$
R_X^*(a,b,c)
 \le \tfrac12\log Z_q\bigl(\tfrac12\exp(2R_D(a,b,c))\bigr)
 \le \tfrac12\log Z_q(s^{1/3})=:R_X(b,c).\qquad(3.7)
$$

对 $a<b+c$，两个不等式都是严格的。

**证明**　代入三次式即得伸缩关系。函数 $Z_Q(y)$ 关于 $Q$ 与 $y$ 都递增。它关于 $y$ 是凹的，因为其反函数 $(Z^2-Q/Z)/3$ 在 $Z\ge Q^{1/3}$ 上递增且凸。这已经证明了 $R_D$ 的单调性。取立方得
 
$$
x_+^{1/3}+x_-^{1/3}=Z_{2s}(a^{2/3})=\exp(2R_D(a,b,c)).
$$

先对 $\log Z_q(y)$ 再对 $x^{1/3}$ 应用 Jensen 不等式，得方程 (3.7)。两个函数都严格凹，且恰在 $a=s$ 时 $x_+=x_-$。

对 $R_X^*$，固定 $q$ 并置 $\Phi(x)=\log Z_q(x^{1/3})$。在 $s$ 固定时，增大 $a$ 使 $x_+,x_-$ 在保持和不变的情况下靠得更近。$\Phi$ 的凹性使两个值之和增大。在 $a$ 固定时，增大 $s$ 使 $\log x_+,\log x_-$ 在保持和不变的情况下分开。现在 $u\mapsto\Phi(\exp u)$ 是凸的，因为
 
$$
x\Phi'(x)=\frac{Z^3-q}{3(2Z^3+q)},\qquad Z=Z_q(x^{1/3}),
$$

递增。因此和再次增大。增大 $b$ 或 $c$ 中的任一个都会增大 $s$ 与 $q$，如所需。□
