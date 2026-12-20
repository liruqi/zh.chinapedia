---
title: §6　向 Frobenius 图的限制
sidebar_position: 6
tags: [AI数学, OpenAI, Tate 猜想, 算术几何, 全译]
---

# §6　向 Frobenius 图的限制

令 $Y=\Delta^h$，其中 $h=q+1$。我们把对应行 $i$ 的因子称为*槽 $i$*。槽零为正，槽 $1,\ldots,q$ 为负。置
 $$
\mathcal L=\mathop{\boxtimes}\limits_{i=0}^q(L_i|_\Delta).
$$
这里的所有限制都使用点标。对参照丛，每个因子为 $L|_\Delta$，截面空间为 $V$。由引理 5.5，带荷输入在 $D^h$ 上失去所有截面。在固定的上链维数下，失去截面会增大以它们为核的映射的秩。为了得到秩的下降，我们使用下一个微分 $d^1:C^1\to C^2$。在对有限维空间的有界复形中，若 $H^{<0}=0$ 与 $h^j=\dim H^j$，则消去前面各微分的秩给出
 $$
\operatorname{rk} d^1=\sum_{j\le1}(-1)^{1-j}\dim C^j+h^0-h^1 .\qquad(6.1)
$$
$h^0$ 的下降可被 $h^1$ 的等量下降抵消。例如考虑
 $$
0\longrightarrow k\xrightarrow{d^0}k^2\xrightarrow{d^1}k^2,
 \qquad d^1(x,y)=(0,y).
$$
把 $d^0$ 从零改为 $u\mapsto(u,0)$ 会使 $h^0$ 与 $h^1$ 都从一变零，而 $d^1$ 不变。因此我们必须证明 $h^0-h^1$ 下降。第 7 节构造空间 $C^j$ 并控制它们的维数。

我们将在 $Y$ 上构造一个位于零次与一次次的固定复形 $\mathcal K=[\mathcal A\to\mathcal W]$（定义 6.5）。记 $h^j$ 为 $\mathcal K\otimes\mathcal L$ 的超上同调的维数。长正合序列给出
 $$
h^0-h^1=h^0(Y,\mathcal A\otimes\mathcal L)
   -h^0(Y,\mathcal W\otimes\mathcal L)
   -\dim\ker\big[H^1(Y,\mathcal A\otimes\mathcal L)
                \to H^1(Y,\mathcal W\otimes\mathcal L)\big].\qquad(6.2)
$$
我们在第一项中保持参照丛的优势，使第二项每单位秩几乎与输入无关，并使最后一项对参照丛消失。最后这一断言涉及层 $H^1$ 上的核。$H^0$ 上的余核仍可对一次超上同调有贡献。

我们用引理 5.4 的子丛计算限制到下述各图时在 $H^1$ 上的核。然后用一族线丛将它消去。

## 6.1　向乘积中各图的限制

**定义 6.1（对图与 Frobenius 图）**　令 $z=H_1\cap H_2$ 为交叉点。对 $\Delta=qD$ 与 $Y=\Delta^{q+1}$，由它们的坐标定义闭浸入 $\iota:\Delta\to Y$。
 $$
\begin{array}{c|ccc}
  & 0 & j & i\in\{1,\dots,q\}\setminus\{j\} \\ \hline
 \iota_j\quad (1\le j\le q)& \operatorname{id} & \operatorname{id} & z\\
 \iota_F & F_q & \operatorname{id} & \operatorname{id}
\end{array}
$$
我们称 $\iota_j$ 的像为*对图*，称 $\iota_F$ 的像为*Frobenius 图*。在第一行中，$z$ 表示常值映射。

在 Frobenius 图上，所有 $q$ 个负槽按恒等移动，而 $\Delta$ 上的 $F_q$ 经由 $D$ 分解，因为 $F_q^{-1}(D)=qD=\Delta$。每个图都有一个恒等坐标。对具有指定带符号行和 (5.1) 的阵列，对图上两个移动的荷相互抵消。在 Frobenius 图上，正行的荷 $b=\xi/(PR)$ 拉回为 $qb$。总荷在 $\mathbb{Z}/n\mathbb{Z}$ 中为 $qb+q(-b)=0$。因此 $\iota^*\mathcal L$ 延拓为 $X$ 上的普通丛 $M_\iota$。对 $\iota_j$，取 $L_0\otimes L_j$ 与其他因子在 $z$ 处的固定纤维的张量积。对 $\iota_F$，取 $F_q^*L_0\otimes\bigotimes_{j=1}^q L_j$。带点的 Frobenius 等同即使在加厚上也给出所示的限制。

选取固定的 $G$ 充分大，使引理 5.3 对这些中性乘积适用，且 $\mathcal O_X(GH)$ 整体生成。按第 5 节的约定，在这一选择*之后*取 $A$ 充分大，使下面用到的负扭曲在曲面上具有消失 $H^0$ 与 $H^1$。

**定义 6.2（到各图的普通限制）**　令 $\mathcal S$ 为 $H^0(X,\mathcal O_X(GH))$ 的一组基。对定义 6.1 中的 $q+1$ 个映射 $\iota$，置
 $$
\mathcal W=\bigoplus_{\iota}\bigoplus_{\sigma\in\mathcal S}
          \iota_*\mathcal O_\Delta(GH),
 \qquad
 \rho:\mathcal O_Y\longrightarrow\mathcal W,\qquad
 f\longmapsto(\sigma\cdot\iota^* f)_{\iota,\sigma}.
$$
我们称 $\rho$ 为*普通限制*，其中包括乘以所选截面 $\sigma$。

$M_\iota$ 上的一致界给出：作 $GH-\Delta$ 扭曲后，在零次与一次的上同调消失。因此限制把 $X$ 与 $\Delta$ 上的截面空间等同，给出
 $$
\frac{h^0(Y,\mathcal W\otimes\mathcal L)}{\operatorname{rk}\mathcal L}
  =|\mathcal S|\sum_{\iota}
       \frac{h^0(X,M_\iota(GH))}{\operatorname{rk} M_\iota}.
$$
由引理 5.3，对带荷阵列与参照丛，这些值相差 $O(s/R)$。

## 6.2　普通限制在一次上同调上的核

令 $I$ 为 $D$ 在 $\Delta$ 中的理想。对参照丛，核中的类来自 $H^1(\Delta,I)$。记 $\pi_i:Y\to\Delta$ 为投影。对 $\zeta\in H^1(\Delta,I)$，用它在 $H^1(\Delta,\mathcal O_\Delta)$ 中的像构造
 $$
\eta(\zeta)=\sum_{i=0}^q\epsilon_i\pi_i^*\zeta
       \in H^1(Y,\mathcal O_Y),\qquad
       \epsilon_0=1,\quad \epsilon_j=-1\quad(j>0).
$$
在对图上，移动的项相互抵消，其余项消失。在 $\iota_F$ 上，正项经由 $D$ 的限制而消失。这里余下的和是 $-q\zeta=0$，因为我们是在 $k$ 上相加上同调类，其中 $q=0$。

**引理 6.3**　对参照丛，$$
H^1(Y,\mathcal L)\xrightarrow{\rho}
 H^1(Y,\mathcal W\otimes\mathcal L)
$$ 的核由 $\eta(\zeta)\,v$ 张成，其中 $\zeta\in H^1(\Delta,I)$ 且 $v\in V^{\otimes h}$。

**证明**　前面的计算给出一个包含。反过来，使用 Künneth 与限制边界
 $$
\partial_L:H^1(\Delta,L|_\Delta)\xrightarrow{\sim}
                 H^2(X,L(-\Delta)),
$$
由于 $H^1(X,L)=H^2(X,L)=0$ 它是同构。因此核元素每个槽有一个分量，
 $$
a_i\in H^2(X,L(-\Delta))\otimes\bigotimes_{b\ne i}V_b,
 \qquad V_b=V.
$$
$V_b$ 的下标记录尚待进行的求值。

为配合这些坐标，记 $\operatorname{ev}_b$ 为槽 $b$ 中沿 $V_b\otimes\mathcal O_X\hookrightarrow L$ 的求值，上同调上也一样。把我们的任一求值与其余因子作张量积、作 $-\Delta$ 扭曲并取 $H^2$，都保持单射性。事实上，由引理 5.4，求值商有界，故所得商具有消失 $H^1$。同样的论证适用于目标为 $F_q^*L$ 的拉回求值，以及同时乘以所有 $\sigma$，只需使用固定子丛 $\mathcal O_X\hookrightarrow\mathcal O_X(GH)^{\oplus|\mathcal S|}$。只出现有界多个因子。特别地，我们可以在取限制边界*之后*再丢弃这些联合乘法。

在 $\iota_j$ 上，常值槽中的一次项消失。每个常值槽中截面的求值即使在 $z$ 处也是单射。在此图上应用边界，并利用它在乘以其他槽中截面下的自然性，得到
 $$
\operatorname{ev}_j(a_0)+\operatorname{ev}_0(a_j)=0
    \quad\text{in }H^2(X,(L\otimes L)(-\Delta))
                          \otimes\bigotimes_{b\ne 0,j}V_b .
$$
置 $U=V\otimes\mathcal{O}_X$ 与 $Q=L/U$。把该等式投影到槽零中的 $H^2(X,(Q\otimes L)(-\Delta))$，略去不变的截面因子。第二项消失。第一项是 $a_0$ 的投影在槽 $j$ 中的求值。此求值是单射，因为扭曲前其余核丛为 $Q\otimes Q$，且 $H^1(X,(Q\otimes Q)(-\Delta))=0$。因此 $a_0$ 的投影为零。由求值序列与 $H^1(X,Q(-\Delta))=0$，它有唯一提升
 $$
\lambda\in H^2(X,\mathcal O_X(-\Delta))\otimes V^{\otimes h},
 \qquad a_0=\operatorname{ev}_0(\lambda).
$$
把它代入每个对恒等式。槽零中求值与另一因子 $L$ 的单射性给出对每个 $j>0$ 有 $a_j=-\operatorname{ev}_j(\lambda)$。

在 $\iota_F$ 上取限制边界之后，所有负分量都贡献 $-\lambda$ 的同一求值，其中槽零中的截面沿 $F_q$ 拉回。它们的和为零。对正分量，分解 $\Delta\xrightarrow{F_q|_\Delta}D\hookrightarrow\Delta$ 给出下图。竖直箭头是限制边界，我们略去其他槽中 $V$ 的因子。
 ![式 (6.3) 的交换图](./img/tate-eq6-3.png)
左方形使用限制，右方形使用 $D$ 序列的平坦拉回。把下方复合映射作用于 $a_0=\operatorname{ev}_0(\lambda)$。由求值的自然性，这相当于对 $\lambda$ 的第一个因子作用带标量系数的同样两个箭头，然后在槽零中求值拉回的截面。因此该论证取的是*各分量*的边界，并不要求 $\lambda$ 本身从 $H^1(\Delta,\mathcal O_\Delta)$ 提升。

在其余槽中求值后结果为零，故由求值的单射性，变换后的 $\lambda$ 为零。(6.3) 的最后一条下方箭头带标量系数，它是单射。事实上，由光滑曲面上 Frobenius 的局部单项式基，单位 $\mathcal O_X\to F_{q,*}\mathcal O_X$ 有固定的局部自由余核。作 $-D$ 扭曲并应用负消失与投影公式。于是 $\lambda$ 经由
 $$
0\to\mathcal O_X(-\Delta)\to\mathcal O_X(-D)\to I\to0.
$$
的边界来自 $H^1(\Delta,I)\otimes V^{\otimes h}$。乘以截面与这些边界交换，故各分量 $a_i$ 恰为所述带符号类之和的各分量。□

## 6.3　用一族线丛消去核

为使类 $\eta(\zeta)v$ 成为上边缘，选取 $\eta(\zeta)$ 的一个 Čech 代表 $\theta$，并考虑一阶过渡
 $$
e_0\longmapsto e_0,\qquad
       e_1\longmapsto e_1+\theta e_0 .
$$
于是局部截面 $e_1v$ 的差为 $\theta e_0v$，至多差一个符号。但额外生成元可能引入新的一次上同调。我们用更高阶来消去这些新类，截断由 $\Delta$ 的加厚确定。

对每个 $1\le w<q$，选取
 $$
H^1(\Delta,I^w/I^{w+1})=H^1(D,\mathcal O_D(-wD)).
$$
的一组基。用 $x$ 索引这些基的并，记相应的权为 $w_x$。用两个仿射开集覆盖 $\Delta$，例如两个不交超平面截面的补集。在仿射重叠上把每个基上循环提升为 $I^{w_x}$ 的截面 $\zeta_x$。由于只有两个开集，这些就是 Čech 上循环。由 $I$ 的幂给出的滤链，它们的类张成 $H^1(\Delta,I)$。在权为 $w_x$ 的变量 $s_x$ 中，单位
 $$
g=1+\sum_x s_x\zeta_x
$$
在 $\Delta$ 上带参数定义了一个线丛，因为 $I^q=0$。在公共参数空间上取外积，在槽零使用此线丛、在每个负槽使用其逆。

**定义 6.4（有界权的分布）**　对多重指标 $\alpha=(\alpha_x)_x$，令 $e_\alpha$ 为提取多项式中 $s^\alpha=\prod_x s_x^{\alpha_x}$ 系数的*分布*。作用 $(s_xe_\alpha)(f)=e_\alpha(s_xf)$ 给出 $s_xe_\alpha=e_{\alpha-\mathbf u_x}$，其中 $\mathbf u_x$ 是单位多重指标，负指标给出零。这是分次幂约定，在任意特征下都没有重数因子。记 $w(\alpha)$ 为*分布权*，$J$ 为 $D^h$ 的理想。于是
 $$
w(\alpha)=\sum_x w_x\alpha_x,\qquad
 J=\sum_{i=0}^q\pi_i^*I\cdot\mathcal O_Y.
$$
在乘积卡上由有限和
 $$
\bigoplus_{w(\alpha)<q}
       \big(\mathcal O_Y/J^{q-w(\alpha)}\big)e_\alpha .
$$
定义 $\mathcal A$。若带符号乘积过渡为 $\sum_\gamma g_\gamma s^\gamma$，则按
 $$
e_\alpha\longmapsto
             \sum_{\gamma\le\alpha}g_\gamma e_{\alpha-\gamma}.
$$
粘合。

事实上 $g_\gamma\in J^{w(\gamma)}$，故 $J^{q-w(\alpha)}$ 中的系数映入所示直和项中的 $J^{q-w(\alpha-\gamma)}$。复合是系数的卷积，这给出上循环律。同样的计算保持*总权至少 $b$* 的滤链，它由所有 $\alpha$ 对应的 $J^{\max(0,b-w(\alpha))}e_\alpha$ 的像给出。步 $b=q$ 为零。常值分布给出映射 $\mathcal O_Y\to\mathcal A$。

在对图上，在两个移动槽使用相同卡，其余处在 $z$ 使用固定卡。由于两个移动因子抵消，分布上的过渡是恒等。在 Frobenius 图上，在负槽使用相同卡。由于 $I^q=0$，它们的过渡为 $g^{-q}=1$；而正过渡在 $D$ 上平凡。因此在这些标架中投影到 $e_0$ 的系数，给出每个图上到 $\mathcal O_\Delta$ 的映射。它尊重商，因为被丢弃的 $e_0$ 的系数属于 $J^q$，而后者在 $\mathcal{O}_\Delta$ 中的像在每个图上为零。

**定义 6.5（*限制复形*）**　对如定义 6.4 中的 $\mathcal A$，令 $\widetilde\rho:\mathcal A\to\mathcal W$ 的各分量为：在每个图上投影到 $e_0$ 的系数并按定义 6.2 乘以 $\sigma$。复形 $\mathcal K$ 在零次与一次为
 $[\mathcal A\xrightarrow{\widetilde\rho}\mathcal W]$

因此我们有
 $$
\mathcal O_Y\xrightarrow{e_0}\mathcal A
            \xrightarrow{\widetilde\rho}\mathcal W,
 \qquad \widetilde\rho\,e_0=\rho .
$$

**命题 6.6**　对参照系数 $\mathcal L=(L|_\Delta)^{\boxtimes h}$，上述映射诱导一个同构接一个单射：
 $$
\frac{H^1(Y,\mathcal L)}
      {\operatorname{span}\{\eta(\zeta)v:\zeta\in H^1(\Delta,I),\ v\in V^{\otimes h}\}}
  \xrightarrow[\sim]{e_0}
 H^1(Y,\mathcal A\otimes\mathcal L)
  \xrightarrow{\widetilde\rho}
 H^1(Y,\mathcal W\otimes\mathcal L).
$$

**证明**　由 $e_0$ 诱导的映射消去引理 6.3 的所有类。事实上，对 $v\in V^{\otimes h}$，由过渡中的线性项，局部截面 $e_{\mathbf u_x}v$ 的差为 $\eta(\zeta_x)e_0v$，至多差一公共符号。只需证明
 $$
H^1(Y,\mathcal L)\xrightarrow{e_0}H^1(Y,\mathcal A\otimes\mathcal L)
$$
是满射。事实上 $\widetilde\rho\,e_0=\rho$，故引理 6.3 用刚证明在 $e_0$ 下消失的张成空间界住 $e_0$ 的核。于是满射性给出两个断言。

**两个滤链。**　我们先固定总权 $b$，再按分布阶 $a$ 作滤链。我们所需的微分保持 $b$ 并把 $a$ 降低一。$s_x$ 中的线性项把*分布阶* $|\alpha|=\sum_x\alpha_x$ 降低一，并至少把理想阶增大 $w_x$。先转到固定的总权 $b<q$，恰好保留此项的领头法层。在此 $\mathcal A\otimes\mathcal L$ 的分次片上，令 $F_a$ 表示分布阶至多为 $a$ 的子层，其中 $F_{-1}=0$。记 $w_i$ 为槽 $i$ 中沿 $D$ 的阶。则 $G_a=F_a/F_{a-1}$ 是如下各项之和：
 $$
e_\alpha\mathop{\boxtimes}\limits_{i=0}^q (L(-w_iD)|_D),
 \qquad |\alpha|=a,\quad w(\alpha)+\sum_i w_i=b,\quad w_i\ge0 .\qquad(6.4)
$$
事实上，由在 $k$ 上张量滤过空间，$J$ 的幂的分次片是 $I$ 相应分次片的外积。分布过渡的对角部分是恒等。

在计算 $H^*(G_a)$ 时，Künneth 给出每个槽中的以下选择：
 $$
\begin{array}{ll}
 \text{degree zero:}& V\ \text{at weight zero only},\\
 \text{degree one:}& H^1(D,L(-wD)|_D)\ \text{at weight }0\le w<q .
 \end{array}
$$
这里用了引理 5.5 以及 $k$ 上仿射 Čech 复形的张量积。使用连接映射后接投影，
 $$
d:H^j(G_a)\xrightarrow{\partial}H^{j+1}(F_{a-1})
                      \longrightarrow H^{j+1}(G_{a-1}).
$$
只有过渡的线性项能恰好把阶降低一。因此 $d$ 是对 $i,x$ 求和：把 $e_\alpha$ 替换为 $e_{\alpha-\mathbf u_x}$，并在槽 $i$ 中与 $\epsilon_i[\zeta_x\bmod I^{w_x+1}]$ 作杯积，带张量复形的符号。我们证明对 $a>0$，序列
 $$
H^0(G_{a+1})\xrightarrow{d}H^1(G_a)\xrightarrow{d}H^2(G_{a-1})
$$
是正合的。由 $F_a$ 的长正合序列，复合为零。

**正阶的消去。**　在槽 $i$ 中，把 $V$ 与 $\epsilon_i[\zeta_x\bmod I^{w_x+1}]$ 作杯积的像称为*由 $x$ 索引的拷贝*。由 (5.4)，这些 $V$ 的拷贝在每个权 $w_x$ 处线性无关。在每个权处分裂出一个补空间，包括权零处的整个一次空间。对阶为 $a>0$ 的一次上循环，每个补分量都消失。事实上，对槽 $i$ 中补空间里的 $e_\alpha$ 处系数，选取 $x$，满足 $\alpha_x>0$ 与 $j\ne i$。在槽 $i$ 取此补空间、槽 $j$ 取拷贝 $x$ 的两槽分量中，$e_{\alpha-\mathbf u_x}$ 处的系数恰好读出原系数，至多差一个符号。

把拷贝 $x$ 中 $e_\alpha$ 处的剩余项按 $\beta=\alpha+\mathbf u_x$ 分组，于是 $|\beta|=a+1\ge2$ 与 $w(\beta)=b$。对每个 $\beta$，我们得到系数在 $W=V^{\otimes h}$ 中的图的增广上链：
 $$
W\longrightarrow W^{\{\mathrm{vertices}\}}\longrightarrow
 W^{\{\mathrm{edges}\}},\qquad
 v\longmapsto(v)_{i,x},\quad Z\longmapsto(Z_{j,y}-Z_{i,x}) .\qquad(6.5)
$$
顶点 $(i,x)$ 记录槽 $i$ 中 $e_{\beta-\mathbf u_x}$ 处带符号的杯拷贝 $x$。这里 $x$ 遍历 $\beta$ 的支集，$i$ 遍历全部 $h$ 个槽。第一个箭头在每个槽中与 $e_\beta v$ 作杯积。若 $\beta\ge\mathbf u_x+\mathbf u_y$，则对 $i<j$ 连接 $(i,x)$ 与 $(j,y)$，允许 $x=y$。

事实上，一条曲线上的相容 $H^2$ 消失。在两个一次槽 $i,j$ 中投影到 $e_{\beta-\mathbf u_x-\mathbf u_y}$ 处的拷贝 $x,y$ 上。该直和项决定边与 $\beta$。只有它的两个端点有贡献。在已占据的 $j$ 之前的 $i$ 处作杯积给出正号，在已占据的 $i$ 之后的 $j$ 处给出负号。在保留直和项的像中不可能出现补空间；而且即使对 $x=y$，系数也是 ±1，因为 $s_x e_{2\mathbf u_x}=e_{\mathbf u_x}$。

对满足 $2w_x<q$ 的 $\beta=2\mathbf u_x$，每对槽都给出一条边。其值即使在特征二下也是一个差。图 6.1 显示 $q=3$、$w_x=1$ 的情形。把它与权为一的第二指标 $y$ 的 $\beta=\mathbf u_x+\mathbf u_y$ 比较。现在顶点 $(0,x)$ 与 $(0,y)$ 之间没有边，但路径
 $$
(0,x)\longrightarrow(1,y)\longrightarrow(2,x)\longrightarrow(0,y)
$$
迫使它们的值相同。

![图 6.1：式 (6.1) 中四个槽的图。在 (a) 中每两个顶点相邻。在 (b) 中一条边必须同时改变槽与指标。高亮的路径展示如何改变指标并回到原槽。](./img/tate-fig6-1-cup-graph.png)

一般地，该图连通。对支集中的每个 $x$，选取满足 $\beta\ge\mathbf u_x+\mathbf u_y$ 的 $y$。第三个槽 $j$ 经由 $(j,y)$ 连接 $(i,x)$ 与 $(i',x)$。不同槽中指标不同的顶点彼此相邻。因此圈恰为常值函数，在特征二下亦然。它们恰为 (6.5) 中第一个箭头的像。这证明了对 $a>0$ 在 $H^1(G_a)$ 处的正合性。

**从分次片提升。**　在固定总权 $b$ 处，考虑 $H^1(F_a)$ 中满足 $a>0$ 的类。它在 $H^1(G_a)$ 中的像被 $d$ 消去，故对某个 $u\in H^0(G_{a+1})$ 等于 $d u$。在 $H^1(F_a)$ 中减去 $\partial u$。这不改变 $H^1(F_{a+1})$ 中的类，且差来自 $H^1(F_{a-1})$。从最大阶递降即证明 $H^1(F_0)$ 满射到权 $b$ 处的一次上同调。

还需穿过总权滤链提升。$H^1(F_0)$ 的一个生成元有一个槽在 $H^1(D,L(-bD)|_D)$ 中，其余为截面因子 $V$。一次因子提升到 $H^1(\Delta,I^b L|_\Delta)$，因为 $H^2(\Delta,I^{b+1}L|_\Delta)=0$。截面已提升到 $\Delta$。因此它们的外积乘以 $e_0$ 把生成元提升到总权至少 $b$ 的步。它在整个层中的像来自 $H^1(Y,\mathcal L)$。对 $b=0,\ldots,q-1$ 逐次减去这些提升即得满射性，如所需。□

**推论 6.7**　存在常数 $\eta>0$，使得对每个充分大的 $t$ 以及每个带荷阵列，
 $$
\left(\frac{h^0-h^1}{\operatorname{rk}\mathcal L}\right)_{\rm ref}
 \ \ge\
 \left(\frac{h^0-h^1}{\operatorname{rk}\mathcal L}\right)_{\rm charged}+\eta .
$$
这里 $h^j=\dim\mathbb H^j(Y,\mathcal K\otimes\mathcal L)$。

**证明**　在带荷情形，滤链 (6.4)（现在槽 $i$ 中为 $L_i$）给出 $H^0(Y,\mathcal A\otimes\mathcal L)=0$。正的 $w_i$ 排除该槽中的截面；而若所有 $w_i=0$，相反荷由引理 5.5 排除同时截面。对参照丛，$V^{\otimes h}$ 的 $e_0$ 像在总权零处即存活，给出至少 $(\dim V)^h$ 个截面。由 $\operatorname{rk} L=R^2$ 与 $\dim V\asymp R^2$，它们每单位秩的贡献有正下界。各图的每单位秩截面计数相差 $O(s/R)=o(1)$。在 (6.2) 中，由命题 6.6，参照丛的核项消失，而核项只能减小带荷值。因此若 $c>0$ 为上述下界，则每单位秩的差至少为 $c-O(s/R)$。因此对所有充分大的 $t$，可以取 $\eta=c/2$。□
