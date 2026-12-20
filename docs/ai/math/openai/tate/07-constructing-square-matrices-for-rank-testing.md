---
title: §7　为秩检验构造方阵
sidebar_position: 7
tags: [AI数学, OpenAI, Tate 猜想, 算术几何, 全译]
---

# §7　为秩检验构造方阵

推论 6.7 比较上同调。第 2 节意义下的检验必须用标架过渡系数中的固定配方来比较方阵的秩。首先我们找一个秩随 $h^0-h^1$ 增长的微分。然后我们用标架坐标表示该微分的一个限制。方子矩阵的选取完全在参照复形中进行，早于任何符号的指定。对在标架坐标中不存在的指标，我们用零填补。

## 7.1　两条分支上的一个微分

回忆 $\mathcal K=[\mathcal A\to\mathcal W]$ 在 $\Delta^h$ 上固定，而 $\mathcal L=\boxtimes_{i=0}^q (L_i|_\Delta)$ 随阵列变化。置
 $$
d_* = RqA\le d,\qquad
 f=F_R|_{d_*H}\colon d_*H\longrightarrow\Delta,\qquad
 \pi=f^{\times h}.
$$
把标架限制到 $d_*H_i$。在角处，由于 $d_*\le d$，这消去 $x^{d_*}$ 或 $y^{d_*}$ 的所有倍数。作为 $F_R^{-1}(\Delta)=d_*H$ 的概形论对象，由基变换，$f$ 是次数为 $R^2$ 的有限平坦映射。在点标中，$L_i|_\Delta=f_*(\mathcal{V}_i(rH)|_{d_*H})$。乘积上的有限前推与外积交换，这在仿射开集上可见。因此投影公式把 $\Delta^h$ 上 $\mathcal K\otimes\mathcal L$ 的超上同调等同于 $(d_*H)^h$ 上
 $$
\pi^*\mathcal K\otimes\boxtimes_{i=0}^q
             \bigl(\mathcal{V}_i(rH)|_{d_*H}\bigr).
$$
的超上同调。

为了用分支上的普通截面计算，我们先把 $\mathcal K$ 替换为丰沛线丛 $\mathcal H=\boxtimes_{i=0}^q\mathcal O_\Delta(H)$ 的正幂之和构成的一个复形。图的层未必有有限的局部自由分解。我们利用 $\Delta^h$ 是 $X^h$ 中的射影局部完全交，由各单独因子中的 Cartier 方程切出。它是 Gorenstein 的，故
$\mathbb D=\mathbf R\mathcal H\!om(-,\mathcal O_{\Delta^h})$
给出有界凝聚复形上的双对偶 [75, Tags 0BVA, 0FVV, 0BFQ and 0A89]。

用凝聚层的有界复形 $T^\bullet$ 表示 $\mathbb D\mathcal K$ [75, Tag 0FDB]。用 $\mathcal H$ 的负幂之和从上构造一个分解 $\phi:Q^\bullet\to T^\bullet$。取 $Q^j=0$ 在 $T^\bullet$ 的末项之上。在 $j$ 中递降，选取形如 $Q^j$ 的有限和满射到
 $$
\{(a,b)\in T^j\oplus Q^{j+1} :
              d_T a=\phi^{j+1}b,\ d_Q b=0\}.
$$
由丰沛扭曲后的生成性，这是可能的。投影给出 $\phi^j$ 与 $d_Q^j$，而满射性说明 $\phi$ 的锥的每个循环局部都是边界。逐项对 $Q^\bullet$ 取对偶计算导出对偶，这可在仿射情形检验。所得的有下界复形表示 $\mathcal K$。保留其到二次的项，称该商为 $\mathcal P^\bullet$。被丢弃的子复形从三次开始，故即使在平坦拉回并与我们的丛作张量积之后，这仍在至多一次上保持超上同调。

记 $Y_j=d_*H_j$ 为 $j=1,2$，并记 $Z=Z_{d_*}=Y_1\cap Y_2=\operatorname{Spec} k[x,y]/(x^{d_*},y^{d_*})$。$\mathcal P^\bullet$ 中的每个直和项 $\mathcal H^e$ 现在对每个槽给出一个丛：
 $$
B_{i,e}=\mathcal{V}_i((r+Re)H)|_{d_*H}.
$$
对这些丛使用正合序列
 $$
0\to B_{i,e}\to B_{i,e}|_{Y_1}\oplus B_{i,e}|_{Y_2}
   \xrightarrow{\ \partial\ } B_{i,e}|_Z\to 0,
 \qquad \partial(u,v)=u|_Z-v|_Z.\qquad(7.1)
$$
正合性由交叉处的 $(x^{d_*})\cap(y^{d_*})=(x^{d_*}y^{d_*})$ 得到。取零次与一次的最后两项，在槽上取外积，并按槽的次数与 $\mathcal P^\bullet$ 中直和项的次数作全化，带通常的张量符号。来自 $\mathcal P^\bullet$ 的微分由限制到各片上的同样线丛映射作用。记 $\mathcal{V}=(\mathcal{V}_0,\ldots,\mathcal{V}_q)$ 为行乘积的表，$C^\bullet(\mathcal{V})$ 为取整体截面后所得的复形。

置 $b_i=\operatorname{rk} \mathcal{V}_i$ 与 $\mu_{ij}=\deg(\mathcal{V}_i|_{H_j})/b_i$。由引理 5.3，$\mathcal{V}_i|_{H_j}$ 及其对偶在作 $O(s)H$ 扭曲后都是生成的，故 $|\mu_{ij}|=O(s)$。$B_{i,e}$ 在 $Y_j$ 上的各层为
 $$
\mathcal{V}_i|_{H_j}\otimes\mathcal O_{H_j}((r+Re)H-vH_j),
 \qquad 0\le v<d_* .
$$
由于 $H\cdot H_j=1$、$H_j^2=0$ 与 $s=o(R)$，当 $t$ 大时，每一项都是次数大于 $2g(H_j)-2$ 的线丛之和的商。因此高阶上同调消失。角是有限的，而 Künneth 现在表明 $C^\bullet(\mathcal{V})$ 计算到一次所需的超上同调。Riemann–Roch 给出
 $$
\frac{h^0(Y_j,B_{i,e}|_{Y_j})}{b_i}
    =d_*\bigl(r+Re+1-g(H_j)+\mu_{ij}\bigr),\qquad
 \frac{h^0(Z,B_{i,e}|_Z)}{b_i}=d_*^2 .
$$
对参照丛，我们有 $b_i=1$ 与 $\mu_{ij}=B=O(s)$。除以 $R^2$ 后，这些表达式有界，且变化量为 $O(s/R)$。取乘积并对固定有限个直和项求和，对由
 $$
U(\mathcal{V})=\operatorname{rk}\mathcal L=R^{2h}\prod_i b_i.
$$
归一化的每个项维数，同样成立。

令 $\Phi_{\mathcal{V}}$ 为微分 $C^1(\mathcal{V})\to C^2(\mathcal{V})$，令 $\Phi$ 为其参照对应物，并置 $N_{\rm ref}=\operatorname{rk}\Phi$。复形 $C^\bullet(\mathcal{V})$ 没有负次数上同调，因为 $\mathcal K$ 从零次开始。因此 (6.1)、推论 6.7 与维数估计给出固定的 $\eta,C>0$，使得对每个带荷阵列与所有大 $t$，
 $$
\frac{\operatorname{rk}\Phi_{\mathcal{V}}}{U(\mathcal{V})}+\eta
       \ \le\ \frac{N_{\rm ref}}{R^{2h}}\ \le\ C .\qquad(7.2)
$$
特别地 $N_{\rm ref}\ge\eta R^{2h}$，因为不断增大的 Brauer 阶保证带荷阵列的存在。在下面的标架坐标中，$M$ 是各格记忆的张量积。因此 $U(\mathcal{V})=R^{2h}\dim M$ 归一化整个复形，而所需的方阵边长为 $N_{\rm ref}\dim M$。

## 7.2　代入标架

**定义 7.1（带标架复形）**　对阵列 $\mathbf a$，记 $M_i=M_t^{\otimes(s+1)}$ 为行 $i$ 与 $M=\bigotimes_i M_i$ 中记忆的张量积。为从 $C^\bullet(\mathcal{V})$ 构造*带标架复形*，在 (7.1) 的每个槽中把分支上的 $\mathcal{V}_i|_{Y_j}$ 替换为
 $$
M_i\otimes\mathcal O_{Y_j}(-(s+1)D_0).
$$
在 $Z$ 上使用第二个标架作为基。我们在该标架中表示两者，从第一个限制减去第二个限制。对行 $i$，差映射为
 $$
(u,v)\longmapsto
  \left(\bigotimes_{l=1}^{s+1}
     (e_{a_{il},2}^{-1}e_{a_{il},1})|_Z\right) u|_Z-v|_Z .
$$
保留固定的线丛映射。记 $\Psi$ 为一次上的微分。

我们有 $\dim M_i=b_i$。$Y_j$ 上的替换经由定理 3.11 的各标架的张量积映入 $\mathcal{V}_i|_{Y_j}$。该映射是单射，因为它在交叉处可逆，且 $Y_j$ 只有一个伴随点，即 $H_j$ 的一般点。事实上它是光滑曲面上具有不可约支集的 Cartier 除子。被限制的系数恰为 (3.2) 中两个指数都低于 $d_*$ 的系数。该公式只使用正向过渡。由截面的左正合性与 $k$ 上张量积的正合性，这些映射与固定线丛映射给出 $C^\bullet(\mathcal{V})$ 的一个子复形。

带标架复形在 $j$ 次上的项是 $C_{\rm fr}^j\otimes M$，其中 $C_{\rm fr}^j$ 是固定标量空间。记 $C_{\rm ref}^j$ 为相应的参照项。除以 $R^{2h}$ 后，标量维数满足与参照维数相同的比较。事实上，标架定义域在公共扭曲之前在每条约化分支上加上次数为 $O(s)$ 的扭曲 $-(s+1)D_0$。微分 $\Psi$ 的秩至多为 $\operatorname{rk}\Phi_{\mathcal{V}}$。例如，记 $\sigma$ 为来自第一分支的标量限制，$m_f$ 为在 $Z$ 上乘以 $f$。在总复形的符号之下，槽 $i$ 贡献
 $$
\sum_{\substack{\alpha_l,\gamma_l\ge0\\
          \sum_l\alpha_l<d_*,\ \sum_l\gamma_l<d_*}}
  \left(\bigotimes_{l=1}^{s+1}u_{a_{il},\alpha_l,\gamma_l}\right)
       \otimes\left(m_{x^{\sum_l\alpha_l}y^{\sum_l\gamma_l}}\circ\sigma\right)
$$
并在其他记忆上取恒等。第二个限制在每个记忆上都使用恒等。所有其余映射都作用于标量坐标。因此 $\Psi$ 具有 (2.1) 的形式，其中的矩形标量矩阵与符号无关。

## 7.3　行与列的固定选取

对 $\mathbb{Z}/n\mathbb{Z}$ 中的零行和，丛 $\mathcal{V}_i$ 下降到 $X$，但即使全零阵列也未必给出参照线丛。我们通过在交叉处作展开来比较它们。把映射 (5.2) 限制到两条分支及其交。它在交叉处可逆，故在每个片段上单射。对每个零和阵列 $\mathbf a$，把标架与这些限制复合给出交换方形
 ![式 (7.3) 的交换图](./img/tate-eq7-3.png)
每个标量基向量给出一个块，即 $M$ 的一个拷贝。竖直映射依赖于符号。我们将对基排序，使每个竖直映射保持首个非零块的指标。这将使我们只需用 $\ker\Phi$ 选列、用 $\operatorname{im}\Phi$ 选行，一次对所有阵列有效。

在交叉处选取标量线丛的固定局部平凡化。按总次数对完备化的分支环与角环中存活的单项式排序，同次数按字典序打破平局。那里的展开能检测截面，因为完备化在茎上忠实，且片段的每个伴随点都特化到交叉处。选取标量截面空间的阶梯基，以其展开的首个单项式作索引。在任意片段上，乘以常数项可逆的级数矩阵不改变非零向量的首个单项式。因此上述嵌入保持首个非零块指标，而块承载记忆。由对角块可逆的三角性，该性质传递到以字典序索引的张量积，并传递到按固定直和项次序的直和。

于是带标架复形在一次与二次上的标量指标分别是相应参照指标的子集 $I'\subset I$ 与 $J'\subset J$。这一包含只需考虑全零阵列即可得到。空间 $C^j_{\rm fr}$ 只依赖于公共的标架定义域，故同样的指标 $I',J'$ 对每个阵列都适用。对子空间 $S$，记 $\operatorname{in}(S)$ 为其非零向量的首个非零指标之集。置
 $$
I_0=I\setminus\operatorname{in}(\ker\Phi),\qquad
 J_0=\operatorname{in}(\operatorname{im}\Phi).
$$
由消去法，二者基数都为 $N_{\rm ref}$。例如，对从左到右排序的行矩阵 $[\,1\ \ 1\,]$，核从第一列开始。尽管此处任一列都给出秩一，可逆下三角变换能消去第一列：
 $$
[\,1\ \ 1\,]\begin{pmatrix}1&0\\-1&1\end{pmatrix}=[\,0\ \ 1\,].
$$
我们保留第二列。一般地，使用 $\Psi$ 的 $I_0$ 个块列与 $J_0$ 个块行，对缺失指标插入零块。这给出 $k^{N_{\rm ref}}\otimes M$ 上的一个方阵检验，其对每个格如何读取的限制相同。这里由参照维数界有 $\dim W=N_{\rm ref}=O(R^{2h})$。

**证明（定理 5.1 证明的结论）**　对零行和，(7.3) 的交换性给出
 $$
\iota^1_{\mathbf a}(\ker\Psi)\subseteq(\ker\Phi)\otimes M,\qquad
 \iota^2_{\mathbf a}(\operatorname{im}\Psi)\subseteq(\operatorname{im}\Phi)\otimes M .
$$
$S\otimes M$ 的首块指标就是 $S$ 的首块指标：一方面作用一个在首块上非零的线性泛函，另一方面使用纯张量即可看出。因此没有核向量能从 $I_0$ 开始，且每个非零像向量从 $J_0$ 开始。限制到当前选定的列是单射的，而投影到选定的行在像上是单射的。所得秩恰为 $|I_0\cap I'|\dim M$。其分数损失由下式界住：
 $$
\frac{|I\setminus I'|}{N_{\rm ref}}
   =\frac{O(R^{2h}s/R)}{N_{\rm ref}}=O(s/R).
$$
对带荷阵列，该检验的秩至多为 $\operatorname{rk}\Phi_{\mathcal{V}}$。由于 $U(\mathcal{V})=R^{2h}\dim M$，方程 (7.2) 把其秩分数界为 $1-\eta/C$。这证明了两个断言。□

推论 2.14 的一致阈值所允许的加厚比我们在曲面定理证明中所需的更小。

**推论 7.2**　固定定理 3.11(i)–(iii) 的几何与一致界，以及 $t^{-1}\log\dim M_t$ 的一个上界。在 (ii) 中允许 $q$ 的任意幂 $P$，且在各层对所有符号公共。存在常数 $C_*>0$，使得对任意多项式有界的加厚序列 $d\ge C_*t^4$，取此 $P$ 时定理 3.11 的条件 (i)–(iv) 不能同时成立。在 (iv) 中，只需表长与块维数次指数增长，且每个符号的系数误差如定义 2.3(iii) 那样在一个相对余维至多 $\eta_t\le t^{-10}$ 的公共子空间上消失即可。特别地，可以允许逐个系数误差小于 $t$ 的任意负幂，且对所有系数与符号一致。

**证明**　在逐个误差版本中，在取闭包之前交 $d^2$ 个核。由于 $d$ 多项式有界，所得余维分数最终至多为 $t^{-10}$。回忆 $Q=(\mathbb{Z}/n)/H_t$。由于 $c\ell^t\le |Q|\le\ell^t$，当 $t$ 大时比值 $\log\dim M_t/\log|Q|$ 有固定上界。令 $\varepsilon>0$ 为推论 2.14 对此界与我们的特征所给的一致阈值。由定义 2.3，表长与最大模板维数的对数除以 $\log|Q|$ 趋于零。

取 $R$ 为 $q$ 的满足 $qAR\le d$ 的最大幂，于是 $R>d/(q^2A)$。选取 $s$ 为 $C_1t$ 与 $2C_1t$ 之间的二的幂，并置 $a=\lfloor(s+1)/h\rfloor$。定理 5.1 给出与 $C_1$ 及 $C_*$ 无关的带荷损失 $\delta\in(0,1)$。固定 $C_1$ 充分大，使 $-C_1\log(1-\delta)>h\log\ell$。于是 $s^2|Q|(1-\delta)^a\to0$。由公共核界，扰动项 $s^4\eta_t$ 为 $O(t^{-6})$。对零和余秩分数 $f=O(s/R)$，我们有
 $$
s^2 a f=O(s^4/R)=O(C_1^4/C_*),
$$
其中常数与 $C_*$ 无关。选取 $C_*$ 充分大，使对所有大 $t$ 该项小于 $\varepsilon/2$。于是三项之和低于 $\varepsilon$，与推论 2.14 矛盾。□

现在我们证明定理 3.11。为得到秩间隙，我们需要一个承载大阶 Brauer 类的曲面。为逼近矩阵，我们需要一个其上该类消失的曲面。我们在一个族中同时构造二者，并比较两个纤维上的标架变换。第 12.4 节结束定理 1.1 的证明。
