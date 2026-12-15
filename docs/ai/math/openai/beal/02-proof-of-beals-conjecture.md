---
title: §2　比尔猜想的证明
sidebar_position: 2
tags: [AI数学, OpenAI, 比尔猜想, 费马大定理, 数论, 全译]
---

# §2　比尔猜想的证明

本节通篇假设定理 1.2 与定理 1.3 成立。它们在 3–7 节中的证明与这里的论证无关。

## 2.1　至多一个指数等于三

若一项的指数至少为四，则即使它同时也是立方数，它也是 $4$-满的，例如 $2^{12}=16^3$。若定理 1.1 中的幂构成一个本原和，且 $i,j,k$ 中至多一个等于三，则定理 1.2 给出 $z^k<2^{57}$。

对具有双曲签名的本原解，Sikora [36, §2, p. 2] 报告了当最小指数为三、四、五时对 $z^k$ 低于 $2^{80},2^{100},2^{113}$ 直至 $113$ 的搜索。Ratcliffe 与 Grechuk [35, preprint, Proposition 1.3 and Table 1.2] 在略去其表 1.1 中的签名后搜索到 $2^{100}$。界 $2^{57}$ 让我们可以直接枚举幂值，而不必预先排除任何签名。

**引理 2.1（有限计算）**　不存在正整数 $x,y,z$、整数指数 $i,j,k\ge3$（其中至多一个等于三）构成的本原和 $x^i+y^j=z^k<2^{57}$。

**证明**　置 $N=2^{57}$。令 $S$ 由幂 $b^e<N$（整数 $b\ge1$、$e\ge4$）组成，并令 $T$ 为它与 $N$ 以下正立方数的并集。三个值中至少有两个属于 $S$。选取两个这样的值 $u\le v$。若它们是两个加项，第三个值就是 $u+v$；否则其中一个是 $v=z^k$，第三个值为 $v-u$。两种情形下第三个值都属于 $T$。反过来，每个这样的归属都给出指定类型的和，且当且仅当 $\gcd(u,v)=1$ 时它本原。

我们对每次成功的归属检验计一次命中，因此同一个恒等式可以贡献多次命中。每个计数从零开始。

$$
\begin{array}{l}
S\gets\{1\}\\
\mathbf{for}\ b=2,3,\ldots\ \text{while } b^4<N\\
\quad p\gets b^4\\
\quad \mathbf{repeat}\\
\qquad \text{把 } p \text{ 插入 } S\\
\qquad \mathbf{if}\ p>\lfloor(N-1)/b\rfloor\ \mathbf{break}\\
\qquad p\gets bp\\
T\gets S\cup\{b^3:1\le b<2^{19}\}\\
\mathbf{for}\ u,v\in S\ \text{with } u\le v\\
\quad \mathbf{for}\ w=u+v,\,v-u\\
\qquad \mathbf{if}\ w\in T\text{，在其行中计一次命中；}\\
\qquad\quad \text{若 }\gcd(u,v)=1\text{ 则计一次本原命中。}
\end{array}
$$

我们得到 $|S|=23\,299$、$|T|=546\,773$ 与 $271\,433\,350$ 对（包括对角线）。计数为
 
$$
\begin{array}{crr}
 w &\text{hits}&\text{primitive hits}\\ \hline
 u+v &167&0\\
 v-u &258&0
\end{array}
$$

所有运算都在无符号 $64$ 位算术内完成。第一个未通过的检验是四次幂检验，它满足 $b\le 2^{15}$；循环内部的乘积受除法检验保护，并且 $u+v<2^{58}$。□

## 2.2　两立方之和的三个因子

设定理 1.1 中的幂构成一个本原和，且至少有两个指数等于三。若选出的两个立方数中有一个在右端，则把另一个底数取反移到右端，然后交换两边。重标号后有 $x^3+y^3=z^k$，其中 $z>0$。在分解
 
$$
x^3+y^3=(x+y)(x+\zeta y)(x+\zeta^2y),
$$

中，分别把后两个因子乘以 $\zeta$ 与 $\zeta^2$，如 Gauss [20, p. 389] 所做。这保持乘积不变，并使三个因子之和为零。去掉它们位于 $3$ 上方的公因子（若存在），就可以在 $k\ge4$ 时应用定理 1.3。

**引理 2.2**　设 $x,y,z$ 是两两互素的非零整数，满足 $z>0$、$x^3+y^3=z^k$，其中 $k\ge3$ 为整数。置
 
$$
S=x+y,\qquad \beta=\zeta x+\zeta^2y,\qquad
 Q=\beta\bar\beta=x^2-xy+y^2,\qquad j=\mathbf1_{3\mid S}.
$$

则 $S>0$、$v_3(Q)=j$，且 $Q/3^j$ 与 $6S$ 互素。三项
 
$$
\frac S{\rho^j},\qquad \frac\beta{\rho^j},\qquad
 \frac{\bar\beta}{\rho^j}
$$

在 $\mathcal E$ 中构成一个本原和。在 $(\rho)$ 之外，这个和中所有素理想阶都是 $k$ 的倍数。最后两项在 $(\rho)$ 处的阶为零。若 $k\ge4$，则三项都是 $4$-满的；记 $M$ 为它们的最大模，则有
 
$$
7^k\le Q/3^j\le M^2<e^{75.08},\qquad k\le38.
$$


**证明**　有 $SQ=z^k$，其中 $Q>0$，故 $S>0$。由于 $S+\beta+\bar\beta=0$，同时整除其中两项的素理想整除全部三项，因此也整除 $\rho y=\zeta S-\beta$。又因 $\gcd(S,y)=1$，它必须整除 $\rho$。

有 $\rho^2=-3$、$\mathcal E/(\rho)=\F_3$，其中 $\zeta\equiv1\bmod\rho$。于是 $v_\rho(S)=2v_3(S)$，且三个式子模 $\rho$ 都约化为 $S$。若 $3\mid S$，则 $3\nmid y$，所以 $\beta=\zeta S-\rho y$ 的两个加项的阶至少为二，且恰有一个等于二。由此 $v_\rho(\beta)=v_\rho(\bar\beta)=j$、$v_3(Q)=j$。于是把三个式子都除以 $\rho^j$ 就得到一个本原和。在每个其余素理想处，正阶都等于 $z^k$ 的阶，因为只有一个因子贡献。还有 $\gcd(x,y)=1$，这使 $Q$ 为奇数，且 $S$ 与 $xy$ 互素。因此 $Q=S^2-3xy$ 给出 $\gcd(Q/3^j,6S)=1$。

现设 $k\ge4$。若 $j=1$，则 $v_3(S)=kv_3(z)-1$ 且 $v_\rho(S/\rho)=2kv_3(z)-3\ge2k-3$。于是三项都是 $4$-满的。定理 1.3 给出
 
$$
Q/3^j=|\beta/\rho^j|^2\le M^2<e^{75.08}.
$$


为得到下界，先注意 $z^k\ge16$。确实，两个非零带符号立方数不能和为 1，因为相邻正立方数至少相差七。若 $Q/3^j=1$，恒等式 $4Q-S^2=3(x-y)^2$ 将给出 $SQ\le2Q^{3/2}\le6\sqrt3<16$。对每个素数 $\ell\mid Q/3^j$，我们有 $v_\ell(Q/3^j)=kv_\ell(z)\ge k$，因为 $\ell\nmid3S$。由互素性还有 $\ell\nmid y$。由 $\ell\mid x^3+y^3$ 与 $\ell\nmid S$，剩余 $-x/y$ 模 $\ell$ 的阶为三。因此 $3\mid\ell-1$ 且 $\ell\ge7$。这给出 $Q/3^j\ge7^k$，于是由 $75.08<39\log7$ 得 $k\le38$。□

对引理 2.2 中的每个 $k\ge3$，我们可以差一个单位地提取 $\beta/\rho^j$ 的一个 $k$ 次根。确实，$\mathcal E$ 关于范数 $N(u+v\zeta)=u^2-uv+v^2$ 是欧氏的，因为把商的两个坐标取整所得的误差平方模至多为 $3/4$。解 $N=1$ 得到六个单位 $\pm1,\pm\zeta,\pm\zeta^2$。$\beta/\rho^j$ 的每个素理想阶都是 $k$ 的倍数，所以唯一分解给出
 
$$
\frac{\beta}{\rho^j}=\epsilon\alpha^k,\qquad
 \alpha\in\mathcal E,\quad \epsilon\in\mathcal E^\times.\qquad(2.1)
$$


## 2.3　三个立方数的下降

Euler 提出了向较小整数立方三元组的下降 [14, Part II, Chapter XV, Article 243]。我们使用 Gauss 的模 $3$ 同余 [20, pp. 389–390]，在 $k=3$ 时吸收方程 (2.1) 中的单位。所得立方根在基 $1,\zeta$ 下的坐标 $u,v$ 本身将是立方数，$u-v$ 也将如此。

**引理 2.3**　$\Z$ 中三个非零立方数不能和为零。

**证明**　反设不然，并选取使 $|xyz|$ 最小的解，其中 $x,y,z$ 为底数。它们两两互素，因为同时整除两个的素数整除全部三个，因而可以约去。立方数模 $9$ 只能是 $0,\pm1$，所以恰有一个底数被 $3$ 整除。置换各项并调整符号，可写 $x^3+y^3=z^3$，其中 $z>0$、$3\mid z$。

由于 $S=x+y\equiv x^3+y^3\equiv0\pmod3$，引理 2.2 给出 $v_3(Q)=1$。由 $SQ=z^3$ 得 $v_3(S)=3v_3(z)-1\ge2$。方程 (2.1) 给出 $\beta/\rho=\epsilon\alpha^3$。

六个单位中是立方数的只有 $\pm1$。要看出 $\epsilon$ 是其中之一，利用 $9\mid S$ 与 $3\nmid y$ 得到 $\beta/\rho=\zeta S/\rho-y\equiv\pm1\pmod{3\mathcal E}$。$\mathcal E$ 中的每个立方数模 $3\mathcal E$ 约化为 $0$ 或 $\pm1$，因为 $(u+v\zeta)^3\equiv u+v$。因此 $\epsilon\equiv\pm1\pmod{3\mathcal E}$。在六个单位中，只有 $\pm1$ 具有这些剩余，所以可以把符号吸收进 $\alpha$，并写 $\beta=\rho\alpha^3$。

写 $\alpha=u+v\zeta$。$\alpha^3$ 中 $\zeta$ 的系数为 $3uv(u-v)$。由于 $\bar\rho=-\rho$，迹与范数给出
 
$$
\begin{aligned}
S&=-(\beta+\bar\beta)=-\rho(\alpha^3-\bar\alpha^3)=9uv(u-v),\\
z^3&=S\beta\bar\beta=(3N(\alpha))^3uv(u-v).
\end{aligned}
$$

整数 $u,v$ 互素，因为公素数将整除 $\beta=-y+(x-y)\zeta$，从而同时整除 $x$ 与 $y$。因此 $u,v,u-v$ 非零且两两互素。它们的乘积是有理立方数，所以每个因子中的每个素数阶都是三的倍数。写 $u=d^3$、$v=e^3$、$u-v=f^3$（带符号整数），即得
 
$$
d^3-e^3-f^3=0,\qquad |def|=\frac{z}{3N(\alpha)}\le\frac z3<|xyz|,
$$

与最小性矛盾。□

## 2.4　根的迹

对 $k\ge4$，引理 2.2 中的界 $k\le38$ 把方程放进 Chen 与 Siksek [9, Theorem 2] 的范围。对素数 $k=p\ge7$，我们也可以直接从因子的界出发论证。$\beta/\rho^j$ 在 $\mathcal E$ 中的 $p$ 次根模小于 $232$。取迹之前先恢复 $\rho^j$，就得到 $S=x+y$ 的一个小因子，我们将证明商是一个 $p$ 次幂。对 $j=1$，同样的开根差一个单位地出现在 [9, §6, Equation (10)] 中，那里的线性因子是 $x+\zeta y=\zeta^2\beta$。

**引理 2.4**　对每个素数 $p\ge7$，不存在两两互素的非零整数 $x,y,z$，满足 $z>0$ 与 $x^3+y^3=z^p$。

**证明**　设这样的解存在，沿用引理 2.2 的记号。由于 $p$ 与六互素，取 $p$ 次幂置换 $\mathcal E$ 的六个单位。吸收方程 (2.1) 中的单位，写
 
$$
\beta=\rho^j\alpha^p,\qquad
 \alpha=(a+\rho d)/2,\qquad v=\alpha\bar\alpha=(a^2+3d^2)/4
$$

其中 $a,d$ 是同奇偶性的整数。由于 $v^p=Q/3^j$，引理给出 $v\ge7$ 与 $\gcd(v,6S)=1$。又 $SQ=z^p$ 给出 $3^j S=(z/v)^p$，所以 $z/v$ 是正整数。

为分解 $S=-\operatorname{Tr}_{K/\Q}(\beta)$，置 $\gamma=(-1)^{j+1}\bar\alpha$。由于 $\bar\rho=-\rho$ 且 $p$ 为奇数，这一符号选择给出
 
$$
S=-\rho^j(\alpha^p-\gamma^p)=TB,\qquad
 B=\sum_{i=0}^{p-1}\alpha^{p-1-i}\gamma^i ,
$$

其中
 
$$
T=-\rho^j(\alpha-\gamma)=-\operatorname{Tr}_{K/\Q}(\rho^j\alpha)
   =\begin{cases}-a&j=0,\\3d&j=1.\end{cases}
$$

因 $S>0$，有 $T\ne0$ 与 $B=S/T\in\Q\cap\mathcal E=\Z$。定理 1.3 用 $M<2^{55}$ 同时界住 $|S/\rho^j|$ 与 $|\alpha|^p$，所以
 
$$
|S|<3^{j/2}2^{55},\qquad |T|\le 2\cdot3^{j/2}|\alpha|
 <2\cdot3^{j/2}2^{55/p}<804.\qquad(2.2)
$$


我们断言 $T$ 与 $B$ 互素。设 $\ell$ 是整除 $T$ 的有理素数。在 $\ell$ 上方的每个素理想处都有 $\alpha\equiv\gamma$，因为当 $\ell\ne3$ 时 $\rho$ 在那里是单位。若 $\ell=3$，则 $3\mid S$，故 $j=1$ 且 $\alpha\equiv\bar\alpha=\gamma\bmod\rho$。于是 $B\equiv p\gamma^{p-1}$ 在这些素数处成立，其中 $\gamma$ 在那里是单位，因为 $\gamma\bar\gamma=v$ 与 $S$ 互素。特别地，若 $\ell\ne p$ 则 $\ell\nmid B$。

事实上 $p\nmid S$。否则，由于 $\rho$ 模 $p$ 可逆，有 $\alpha^p\equiv\gamma^p\pmod{p\mathcal E}$，其中 Frobenius 在 $\mathcal E/p\mathcal E$ 上是单射；而因 $p$ 非分歧，$\mathcal E/p\mathcal E$ 是域的乘积。于是 $h=\alpha-\gamma\in p\mathcal E$ 且 $p\mid T$。展开给出
 
$$
B=\frac{(\gamma+h)^p-\gamma^p}{h}
 \equiv p\gamma^{p-1}+\binom p2\gamma^{p-2}h
 \equiv p\gamma^{p-1}\pmod{p^2\mathcal E}.
$$

最后一个同余利用 $p\mid\binom p2$。因 $\gamma$ 模 $p$ 是单位，有 $v_p(B)=1$。但 $3^jS$ 是 $p$ 次幂，所以 $p^{p-1}\mid T$，与方程 (2.2) 矛盾。

因此 $\gcd(T,B)=1$，所以整除 $T$ 的每个素数在那里都以它在 $S$ 中的完整阶出现。由于当 $j=1$ 时 $3\mid T$，$3^jS=(3^jT)B$ 的因子也互素。因此它们作为 $\Z$ 中的元素都是 $p$ 次幂，因为 $p$ 为奇数。当 $j=1$ 时，这迫使 $3^{p-1}\mid T$。界 $|T|<804$ 只留下
 
$$
\begin{array}{ccc}
 p & j & |T|\\ \hline
 \ge11 &0&1\\
 7 &0&1,\ 128\\
 7 &1&729 .
 \end{array}
$$

写 $B=t^p$，其中 $t\in\Z$。我们将把 $t$ 的同余与界 $|t|^p=|S|/|T|<3^{j/2}2^{55}/|T|$ 结合起来。
首先，$3\mid S$ 蕴含 $3\mid T$，故 $3\nmid t$。又 $t$ 为奇数。确实，若 $2\mid S$，则在 $\mathcal E/2\mathcal E=\F_4$ 中 $\alpha^p=\gamma^p$。由于 $\F_4^\times$ 的阶为三，这在那里给出 $\alpha=\gamma$，从而 $2\mid T$。

对 $j=0$，模 $p$ 约化给出 $S\equiv T^p\equiv T$；模 $\rho$ 时，由于 $p$ 为奇数且 $\mathcal E/(\rho)=\F_3$，有 $S\equiv T$。因此 $S\equiv T\pmod{3p}$。约去与 $3p$ 互素的 $T$，得到 $1\equiv B=t^p\equiv t\pmod{3p}$。由奇性 $t\equiv1\pmod{6p}$。对 $p\ge11$，表中给出 $j=0$ 与 $|T|=1$，所以 $|t|<2^{55/11}=32$ 迫使 $t=1$。

然而 $|T|=1$ 排除所考察的每个 $p$ 对应的 $t=1$。确实，$a=\pm1$，故 $w=\alpha/a\in\mathcal E$ 满足 $w+\bar w=1$、$w\bar w=v$ 与 $B=w^p+\bar w^p$。在 $(w+\bar w)^p$ 中，所有混合项都被 $pv^2$ 整除，可能例外的是含 $w$ 或 $\bar w$ 一次幂的两项。因此
 
$$
B\equiv1-pv(w^{p-2}+\bar w^{p-2})\equiv1-pv\pmod{pv^2},
$$

其中第二个同余来自模 $v$ 展开 $(w+\bar w)^{p-2}=1$。由于 $v>1$，这就排除了 $B=1$。

*指数七.* 展开几何和，得
 
$$
B=
 \begin{cases}
 a^6-7v(a^2-v)^2&j=0,\\
 a^6-5a^4v+6a^2v^2-v^3&j=1 .
 \end{cases}
$$

我们使用 $t^7\equiv t$ 模 $7$、$8$ 与 $9$，因为 $t$ 与 $6$ 互素。

对 $j=0$，有 $3\nmid a$ 与 $3\mid a^2-v$，故 $B\equiv a^6\equiv1\bmod9$。结合 $t\equiv1\bmod42$，这给出 $t\equiv1\bmod126$。若 $|T|=1$，则 $v$ 的奇性给出 $B\equiv1\bmod4$。于是 $t\equiv1\bmod252$ 且 $|t|<2^{55/7}<232$，迫使被排除的值 $1$。

若 $|T|=128$，则
$|t|<2^{48/7}<116$ 且 $t\equiv1\bmod126$ 再次迫使 $1$。但 $v=64^2+3(d/2)^2$ 为奇数，所以 $d/2$ 为奇数且 $v\equiv3\bmod8$。因此 $B\equiv3\bmod8$，与 $t=1$ 矛盾。

对 $j=1$，$|T|=729$ 给出 $|d|=243$。模 $7$ 有 $B\equiv(\alpha-\bar\alpha)^6=(-3)^3d^6\equiv1$。模 $9$ 有 $\alpha\equiv\bar\alpha\equiv a/2$，故由 $3\nmid v$ 得 $B\equiv7(a/2)^6\equiv7$。于是 $t\equiv43\bmod126$。现在 $|t|^7<\sqrt3\,2^{55}/729<108^7$，只剩下 $t=-83$ 或 $43$。

最后把模 $13$ 的七个平方剩余代入 $a^2$ 以及 $B$ 的公式。
 
$$
\begin{array}{crrrrrrr}
 a^2 &0&1&3&4&9&10&12\\ \hline
 B &1&12&1&12&8&3&9
 \end{array}
$$

但模 $13$ 时 $(-83)^7\equiv5$ 与 $43^7\equiv4$，且这两个剩余都不出现在 $B$ 的行中。□

## 2.5　结论

**证明（定理 1.1 的证明）**　假设没有素数同时整除三个底数。同时整除两个底数的素数会整除第三个，故 $x^i+y^j-z^k=0$ 是由 $3$-满整数构成的本原和。若 $i,j,k$ 中至多一个等于三，则至少两项是 $4$-满的。定理 1.2 给出 $M<2^{57}$，与引理 2.1 矛盾。

否则选两个立方数。若其中一个在右端，把另一个底数取反移到右端。必要时交换两边并重新标号，得到 $x^3+y^3=z^k$，其中 $x,y,z$、$z>0$、$k\ge3$ 是两两互素的非零整数。若 $k$ 有奇素因子，选其奇素因子 $d$；否则 $k$ 是二的幂且被四整除，取 $d=4$。把 $z^k$ 换成 $(z^{k/d})^d$ 保持互素性。

对 $d=3$，引理 2.3 给出矛盾；对 $d\ge7$，引理 2.4 给出矛盾。对 $d=4,5$，Bruin [5, Theorems 1 and 2, p. 170] 排除了这类互素非零整数解，并允许立方底数取任一符号。□

对费马大定理，把 $x^n+y^n=z^n$ 中的底数除以它们的最大公因数。引理 2.3 排除了 $n=3$ 时所得的本原解。对 $n\ge4$，定理 1.2 对约化底数给出 $z^n<2^{57}$，而引理 2.1 排除了这个范围。
