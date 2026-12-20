---
title: §13　从除子到 Birch–Swinnerton-Dyer 公式
sidebar_position: 13
tags: [AI数学, OpenAI, Tate 猜想, 算术几何, 全译]
---

# §13　从除子到 Birch–Swinnerton-Dyer 公式

我们回到第 1.2 节的整体函数域 $K=\mathbb{F}_q(B)$ 与阿贝尔簇 $A/K$。记 $k_0=\mathbb{F}_q$ 为常数域，$k=\overline{\mathbb{F}}_p$ 为其代数闭包。我们把 $A$ 嵌入一个 Jacobian，以由定理 1.1 推出 $\text{Ш}(A/K)$ 的有限性。然后我们用同一 Jacobian 计算 $L(A,s)$ 的首项系数。

## 13.1　Tate–Shafarevich 群的有限性

**引理 13.1**　若光滑射影曲面 $Y/\mathbb{F}_q$ 在一个素数 $\ell\ne p$ 处满足定理 1.1，则 $\operatorname{Br}(Y)$ 有限。

**证明**　在其完整常数域上对每个连通分量工作。事实上 Frobenius 传递地置换连通曲面的几何分量。到其中一个分量的限制把不变量与该处相应 Frobenius 幂的不变量等同。

对 Milne 的有限性定理 [50]，我们使用对所有特征都有效的证明 [53, Lemma 9.1]。对该文的更正见 [54, §8]。对 $r=1$，假设 $T'(Y,1,\ell)$ 恰为所述的满射性。结论涉及整个群 $H^2_{\text{ét}}(Y,\mathcal K_1)=H^2_{\text{ét}}(Y,\mathbb{G}_m)$，包括特征部分。该群的有限性除有理循环映射外还使用该引子的整论证。□

关于嵌入方法见 Milne [51, III, proof of Corollary 9.3]。关于到同源程度的归约见 Geisser [24, proof of Corollary 5.4]。我们将安排一个到 Jacobian 的闭浸入。于是商的有理点控制挠子上的核。在特征 $p$ 下，这还需要在切空间上检验嵌入的核。

**命题 13.2**　对整体函数域 $K$ 上的每个阿贝尔簇 $A$，群 $\text{Ш}(A/K)$ 有限。

**证明**　我们可以假设 $g=\dim A>0$。在 $X=A^\vee$ 中取过 $0$ 的光滑完全交曲线 $\Gamma$，它由充分高非常丰沛系统 $|H|$ 的 $g-1$ 个成员切出（另见 [23]）。Bertini 可逐次应用，因为 $K$ 无限，且过 $0$ 的系统在其他处分离一重射流并在 $0$ 张成余切空间。对 $g=1$，取 $\Gamma=X$。

对每个 $M\in\operatorname{Pic}^0(X_{\bar K})$ 与 $j\ge1$，对 $a<g$ 有 $H^a(X_{\bar K},M(-jH))=0$。由极化的满射性 [56, §8]，丛 $M^{-1}(jH)$ 是 $\mathcal{O}(jH)$ 的一个平移。事实上其核的约化连通部分在完备线性系上射影地作用。从这一固有群到仿射射影线性群的映射为常值，故平移固定嵌入的每一点。因此核有限，而维数相等给出满射性。现在使用 Serre 对偶与 Serre 消失。在 $M|_{\Gamma_{\bar K}}$ 的 Koszul 分解中商去零次中 $M$ 的拷贝。留在 $-j$ 次的项仅在总次数 $\ge g-j\ge1$ 中有贡献。限制在 $H^0$ 上是同构，在 $H^1$ 上是单射。取 $M=\mathcal{O}$ 给出几何连通性以及
 $$
A=\operatorname{Pic}^0_{X/K}\longrightarrow J=\operatorname{Jac}(\Gamma).
$$
在切空间上的单射性。几何核中的任何 $M$ 都有一个非零截面，其有效数值平凡除子必须为零。因此核只有一个几何点且切空间为零。作为群概形它是平凡的，给出闭浸入。

通过正规化 $\Gamma$ 的射影闭包并解所得的优秀曲面 [75, Tag 0BGP]，得到正则整射影模型 $\pi:Y\to B$。由 $B$ 局部环上的无挠性，该映射平坦；由 $B$ 的正规性与 $\Gamma$ 的几何整性，$\pi_*\mathcal{O}_Y=\mathcal{O}_B$。由 Stein 分解，几何纤维连通。因此 $H^0(Y,\mathcal{O}_Y)=\mathbb{F}_q$，且 $Y$ 几何连通。它在完美域 $\mathbb{F}_q$ 上光滑。由固有性，点 $0$ 延拓为截面。Artin–Grothendieck 比较 [74, Theorem 3.1], [29, §4, (4.41), (4.42), (4.45)] 给出
 $$
\text{Ш}(J/K)\simeq\operatorname{Br}(Y).
$$
事实上 $B$ 优秀且关于 $\operatorname{Br}(B)=0$ 完备，而截面使整体、局部与严格局部指数都为一。Hensel 化与完备化给出相同的局部条件 [29, Complément (4.9)]。由定理 1.1 与引理 13.1，此群有限。$H^1(K,A)\to H^1(K,J)$ 的核是 $(J/A)(K)$ 的像，故由 Mordell–Weil 有限生成，且因 $H^1(K,A)$ 是挠群而有限。事实上每个挠子在有限可分扩张上分裂，故其类被扩张次数消去。因此 $\text{Ш}(A/K)\to\text{Ш}(J/K)$ 有有限核。由于 $\text{Ш}(J/K)$ 有限，其像有限，故 $\text{Ш}(A/K)$ 有限。□

## 13.2　首项系数

当 $A=0$ 时，(1.1) 两边都等于一。假设 $A\ne0$。在 $p$ 之外的 Schneider 结果以及一般的条件定理见 Kato 与 Trihan [39, pp. 537, 541]。关于奇特征下处处良好约化的相应条件结果见 Bauer [5, Theorems 4.6–4.8]。利用命题 13.2，我们比较去掉 $(1-q^{1-s})^r$ 后该值的两种计算。随着常数域变化，Néron 模型 $\mathcal{A}$ 下的挠子群给出定义 13.4 的几何 Tate–Shafarevich 群。其 Tate 模给出一个 Frobenius 行列式。其连通分量贡献 $q$ 的一个幂。为计算此指数，我们把被 $p$ 的幂消去的挠子与平凡挠子的无穷小形变相比较。

记 $q=p^f$、$\bar B=B_k$ 与 $K'=k(B)$。记 $\gamma$ 为 $k_0$ 上 $k$ 的算术 Frobenius，$\Phi=\gamma^{-1}$ 为几何 Frobenius。

**定义 13.3（迹与 Lang–Néron 群）**　$A$ 的*$K/k_0$-迹*是 $k_0$ 上的阿贝尔簇 $T$，带同态 $\tau:T_K\to A$，具有如下泛性。对 $k_0$ 上每个阿贝尔簇 $C$ 与同态 $u:C_K\to A$，存在唯一同态 $h:C\to T$ 在 $k_0$ 上满足 $u=\tau\circ h_K$。在 $K'=k(B)$ 上的*Lang–Néron 群*是
 $$
M=A(K')/\tau(T(k)).
$$

由于 $K/k_0$ 正则，迹与到 $k$ 的常数扩张交换，且 $\tau$ 有无限小核 [15, Theorems 6.8 and 6.12]。因此我们把 $T(k)$ 认同为 $A(K')$ 的子群。群 $M$ 有限生成 [15, Theorem 7.1]。置 $b=\dim T$ 与 $\chi=\chi(B,\operatorname{Lie}\mathcal{A})$。令 $R=\det'(1-\Phi\mid M\otimes\mathbb{Q})$，其中行列式取在商去不动子空间所得商上。$\Phi$ 的某个幂固定有限生成元集，故 $R$ 为正，且把 $\Phi$ 替换为 $\gamma$ 时不变。

特征 $p$ 下概形的*完美化*是其在 Frobenius 下的逆向极限。在域上这相当于添加所有 $p$ 次幂根。

**定义 13.4（*几何 Tate–Shafarevich 群*）**　令 $\mathbf S=\mathbf H^1(B,\mathcal{A})$ 为 $k_0$ 上的 Suzuki 完美群，即 $L\mapsto H^1_{\text{ét}}(B_L,\mathcal{A}_L)$ 在 $k_0$ 上有限生成域的完美化的有限乘积的滤过并上的 étale 层化 [68, Propositions 2.7.8, 3.2.3 and Theorem 3.4.1]。置 $d=\dim\mathbf S^0$，并令 $D$ 为 $\mathbf S(k)$ 的最大可除子群。

我们只使用代数闭扩张 $L/k_0$。它们是有限生成域的完美化之并，且其 étale 覆盖分裂。因此 $\mathbf S(L)=H^1_{\text{ét}}(B_L,\mathcal{A}_L)$ 关于 $L$ 自然。完美化保持维数以及完美域上的点。由 Suzuki 定理，$\mathbf S^0$ 是光滑连通幂幺群的完美化。每个 $\mathbf S[n]$ 是有限型群的完美化。可除子群 étale 且具有有限 $n$-挠，而其商有有限多个分量。由于 $\mathbf S^0$ 具有有界的 $p$ 次幂指数，其单位分量仍有维数 $d$。

### 13.2.1　良好约化轨迹上的对偶

令 $U\subset B$ 为 $A$ 具有良好约化的开集。[68] 的命题 3.2.1 在那里对 $A[n]$ 的 $U$ 以及对任意 $n$ 的 $A^\vee[n]$ 使用定理 3.1.3。在后一证明的第 4 步，按高度一（被相对 Frobenius 消去）的群及其对偶给出的滤链适用于 $p$-准素部分。先用在 $\mathbb{Z}/n$ 中互补的幂等元分离 $p$-准素与与 $p$ 互素的直和项。

对与 $p$ 互素的 $m$ 消去的直和项 $N$，层 $N$ 与 $N^D=\underline{\operatorname{Hom}}(N,\mu_m)$ 是有限 étale。在代数闭常数域上使用曲线对偶 [52, Theorem 14.7]
 $$
H^i(U,N^D)\times H_c^{2-i}(U,N)
       \longrightarrow H_c^2(U,\mu_m)\simeq\mathbb{Z}/m .
$$
这给出 [68, Theorem 3.1.3] 中的配对并带下降。上同调层由基变换是有限 étale。在可分闭域（此处为完美）上检验，然后转到有限乘积与滤过并 [68, Propositions 2.7.5 and 2.7.8]。局部化在完备化后给出相同的紧支撑。事实上，如 [51, III, Lemma 8.1] 的证明，完备化保持 Hensel 离散赋值域的有限可分扩张。对任意剩余域，赋值的唯一延拓保证完备化保持次数。把此应用于 Galois 闭包给出全忠实性。反之，用原域上的多项式逼近完备化上的可分极小多项式，并应用 Krasner 引理。由 Kummer，延零到完备曲线后，[68, (3.1.1)] 中的迹是模 $m$ 的次数。由局部循环分解，有限 étale 群到 $\mathbb{Z}$ 中的导出内部对偶是其 Pontryagin 对偶平移 $[-1]$。再平移 $[-1]$ 使配对次数之和为二。

对非零的一般 $p$-群，若群非 étale，则取其相对 Frobenius 的核。由切空间判据它非零。否则取被 $p$ 消去的子群，其在可分扩张后对偶成为若干个 $\mu_p$ 的拷贝之积。对商的阶作归纳。为延拓高度一因子，在大小为 $a$ 的一般基中把其限制李代数运算写成 $x\mapsto Cx^{[p]}$，其中 $x^{[p]}$ 是把每个坐标取 $p$ 次幂所得。对满足 $(p-1)D_0$ 的有效除子 $D_0$（支配 $C$ 的极点），格 $\mathcal{O}(-D_0)^a$ 稳定，由 [51, III, B.4–5] 给出延拓。对对偶因子取对偶。把滤链展布到更小的开集上，现在即可进行同一证明的第 1–3 步。

### 13.2.2　首项系数的两个表达式

除 Frobenius 在 $M$ 上的作用外，我们还需要它在迹 $T$ 上以及定义 13.4 的可除子群 $D$ 上的作用。

**定义 13.5（*Frobenius 多项式*）**　对任意素数 $l$（包括 $p$），令
 $$
V_lD=(\varprojlim_m D[l^m])\otimes_{\mathbb{Z}_l}\mathbb{Q}_l,
$$
其过渡映射由乘以 $l$ 给出。固定 $\ell\ne p$ 并置
 $$
P_0(t)=\det(1-t\Phi\mid H^1_{\text{ét}}(T_k,\mathbb{Q}_\ell)),\qquad
 N(t)=\det(1-qt\Phi\mid V_\ell D).
$$

引理 13.7 计算 (1.1) 右端除以 $(\log q)^r$。在解析侧，引理 13.12 把 $N(t)$ 识别为 $t=q^{-s}$ 时 $L(A,s)$ 的分子的一部分。两个候选值为
 $$
\frac{q^{\chi+d}R\,\#D^\gamma}{\#T(k_0)^2}
 \qquad\text{and}\qquad
 \frac{q^b R\,N(1/q)}{\#T(k_0)^2}.
$$
因此我们需要的等式是
 $$
N(1/q)=q^{\chi+d-b}\#D^\gamma .\qquad(13.1)
$$
Tate 模将给出 $\#D^\gamma$。我们将在第 13.3 节通过在 $A$ 本身上形变挠子来计算 $d$，然后才转到 Jacobian 的直和项。第 13.5 节将完成比较。

**定义 13.6（Weil-étale 上同调及其微分）**　记 $\mathcal{B}$ 为 $A^\vee$ 的 Néron 模型，$\mathcal{B}^0$ 为其纤维逐为单位分量的开子群。对 $\mathcal U=\mathcal{A}$ 或 $\mathcal{B}^0$，*Weil-étale 群*为
 $$
W^i(\mathcal U)=H^i_W(B,\mathcal U)
   =H^i\bigl(\langle\gamma\rangle,R\Gamma_{\text{ét}}(\bar B,\mathcal U)\bigr).
$$
$W^*(\mathcal U)$ 上的*微分*是与无限循环 Weil 群的特征 $e:\langle\gamma\rangle\to\mathbb{Z}$ 作杯积，该特征把算术 Frobenius $\gamma$ 送到 $1$ [25, (5), (7)]。当 $(W^*(\mathcal U),e)$ 的上同调群有限且在有限多个次数之外消失时，其*逆 Euler 示性数*为
 $$
\prod_i\bigl(\#H^i(W^*(\mathcal U),e)\bigr)^{(-1)^{i+1}}.
$$

**引理 13.7**　(1.1) 的右端除以 $(\log q)^r$ 等于
 $$
\frac{q^{\chi+d} R\,\#D^\gamma}{\#T(k_0)^2}.
$$

**证明**　我们使用 Geisser 与 Suzuki 的算术计算 [25, §8]。我们先直接验证那里所需的有限性。对定义 13.6 的任一模型 $\mathcal U$，置 $H^i_{\mathcal U}=H^i_{\text{ét}}(\bar B,\mathcal U)$。则循环计算 [25, (5), (7)] 给出
 $$
0\longrightarrow (H^{i-1}_{\mathcal U})_\gamma
 \longrightarrow W^i(\mathcal U)\longrightarrow
 (H^i_{\mathcal U})^\gamma\longrightarrow0.
$$
杯积投影到不变量，并把它们送到下一余次的余不变量。由 [25, (6)]，$W^1(\mathcal U)$ 的挠部分为 $H^1_{\text{ét}}(B,\mathcal U)$，由命题 13.2 对 $A$ 与 $A^\vee$ 以及 [51, III, Proposition 9.2] 它有限。事实上，从连通模型到完整模型在算术一次上的像是局部平凡群。由分量序列，其核与余核有限。

在 $\mathbb{Q}$ 上，由 [25, (5), (7)]，映射 $e:W^0(\mathcal U)\to W^1(\mathcal U)$ 是同构。事实上几何 $H^1$ 是挠群，而几何截面与 $\mathbb{Q}$ 作张量积后由 Lang–Néron 具有有限 Frobenius 作用。转到具有连通纤维的开子群只以有限群改变这两个群。Poincaré 双扩张 $\mathcal P$ 延拓过 $\mathcal{A}\times_B\mathcal{B}^0$ [51, III, C.12]。它把 $W^1(\mathcal U)$ 与另一模型的 $W^0$ 配对到 $\mathbb{Z}$。在 $e$ 的像上，这至多差一个符号就是次数配对
 $\delta(x,y)=\deg(x,y)^*\mathcal P$
[25, (8)–(10) and Proposition 8.2]。事实上由循环计算、曲线的几何 Brauer 群消失以及其 Jacobian 上的 Lang 定理，$W^1(\mathbb{G}_m)=\operatorname{Pic}(B)$ 上的 $e$ 是到 $W^2(\mathbb{G}_m)=\mathbb{Z}$ 的次数。

为检验归一化，把 $\mathcal P$ 延拓为 $B$ 上某个射影紧化上的线丛。从拟射影乘积的某个紧化上的凝聚延拓出发。取该开模型在秩一商之射影化中的闭包，并使用其通用线丛。把它表为非常丰沛丛之差表明，$\delta(x,y)\log q$ 至多差有界误差是通用丛的一个 Weil 高度。事实上，一个截面把每个射影超平面丛拉回为次数等于局部高度贡献（带权 $\deg v$）之和的线丛。

把此应用于 $(nx,ny)$ 并除以 $n^2$。双扩张的双线性给出 $\delta(x,y)\log q$ 为典范双线性高度，其符号由 Poincaré 约定确定 [15, Remark 9.9 and Theorem 9.10]。其绝对行列式中不出现因子二。由于 $k_0$ 上的迹点有限 [15, Theorem 9.15 and Corollary 9.17]，该配对在自由商上非退化。同样的论证在每个有限常数扩张上都有效。因此 $W^1(\mathcal U)$ 模挠嵌入某个有限生成群的整对偶中。因此 $W^1(\mathcal U)$ 有限生成。

由 [25, (5)]，$H^1_{\text{ét}}(\bar B,\mathcal U)^\gamma$ 是 $W^1(\mathcal U)$ 的挠商，故有限。在 $H^1_{\text{ét}}(\bar B,\mathcal U)$ 的最大可除子群上，对每个素数 $l$，$l$-准素部分是若干个 $\mathbb{Q}_l/\mathbb{Z}_l$ 拷贝的有限和 [68, Theorem 3.4.1(2), (3)]。因此 $1-\gamma$ 在每个 Tate 格上以非零行列式矩阵作用，且在整除固定子群阶的素数之外行列式为单元。这一个固定子群的阶清除所有逆的分母。因此 $1-\gamma$ 在 Tate 格之积的有理化上可逆。

**整对偶。**　令 $C$ 与 $C_{\mathcal{B}^0}$ 分别为 $\mathcal{A}$ 与 $\mathcal{B}^0$ 的 Suzuki 几何上同调复形。记 $\mathrm{SD}$ 为到 $\mathbb{Z}$ 的导出内部对偶，并用下标 $\mathrm{div}$ 表示最大可除子群。对*完整有理 Tate 模* $V$，我们取所有素数处整 Tate 模之积，再与 $\mathbb{Q}$ 作张量积。我们直接使用 [68, Theorem 3.4.1(5)] 的三角形
 $$
C_{\mathcal{B}^0}^{\mathrm{SDSD}}\longrightarrow C^{\mathrm{SD}}
   \longrightarrow V\mathbf H^1(C_{\mathcal{B}^0})_{\rm div}
   \longrightarrow C_{\mathcal{B}^0}^{\mathrm{SDSD}}[1].
$$
记 $W$ 为由 $\gamma$ 生成的无限循环群下的导出不变量。把 $W$ 应用于最后一个模由前面关于 $\mathcal{B}^0$ 的计算给出零上同调。[68, Proposition 4.2.9] 的前两个比较给出
 $$
W(C_{\mathcal{B}^0})\ \simeq\ R\operatorname{Hom}_{\mathbb{Z}}(W(C),\mathbb{Z})[-1].
$$
这里转到双对偶时丢失的纤维来自截面群阿贝尔部分在乘法下的逆向极限。Lang 的同源在那个极限上可逆。对单对偶，平移是 $W(\mathbb{Z})=\mathbb{Z}\oplus\mathbb{Z}[-1]$ 到其一次项的投影 [69, (10.1)–(10.4)]。连同几何次数，它给出刚使用的配对。

为解释整解释，对两个模型几何 $H^1$ 都有有限余不变量。由 Tate 格计算可除部分没有余不变量，由 Lang 定理连通幂幺部分也没有。其余的分量群有限。由 [68, Theorem 3.4.1(6a,b)] 与下面的二次计算，几何 $H^2$ 有有限不变量和零余不变量。因此 $W^2$ 有限，更高群消失。到 pro-Zariski 位点的限制上，几何群给出其几何点的常值层。于是循环序列也给出常值 Weil 群 [69, (10.2)–(10.3)]。由于终对象的覆盖分裂，求值是正合的。对这些具有限生成上同调的有界复形，有限自由分解在求值后计算整对偶。两个复形在 $\mathbb{Z}$ 上都是完美的，故取对偶给出 [25, Proposition 7.1] 中的比较。这一论证不需要关于 $k_0$ 上二次整格的消失。

**算术值。**　现在 Geisser 与 Suzuki [25, proof of Proposition 8.3] 给出引理中的值为 $q^\chi$ 乘以定义 13.6 中 $(W^*(\mathcal{A}),e)$ 的逆 Euler 示性数。此计算先于他们对首项系数公式的使用。为看出指数抵消，令 $Y'=A^\vee(K)$、$Y'_0=\mathcal{B}^0(B)$，并令 $I$ 为自由商上的指数。则
 $$
[Y':Y'_0]=I\,\#Y'_{\rm tors}/\#(Y'_0)_{\rm tors}.
$$
对 Weil-étale 群的挠子群，同样的交错乘积为
 $$
\frac{\#\text{Ш}(A/K)\prod_v c_v}
      {I\,\#A(K)_{\rm tors}\,\#A^\vee(K)_{\rm tors}}
 \qquad\text{by [25, Proposition 8.1].}
$$
这里对偶簇的有限局部平凡群由对偶 [51, III, 9.4–9.5] 具有相等的阶。分量配对在完美剩余域上完美 [69, Theorem (7.2)]，且有限群在 Frobenius 下有不变量与余不变量同样多。由高度计算，完整群的总次数判别式为 $\operatorname{Reg}(A/K)/(\log q)^r$。限制到连通对偶截面将其乘以 $I$，抵消上面的分母。

置 $H^i=H^i_{\text{ét}}(\bar B,\mathcal{A})$，并令 $c_i:(H^i)^\gamma\to(H^i)_\gamma$ 为到余不变量的自然映射。由循环计算，微分为投影到 $(H^i)^\gamma$，接着 $c_i$ 并包含到下一余次。因此 $(W^*(\mathcal{A}),e)$ 在 $i$ 次的上同调是 $\ker c_i$ 被 $\operatorname{coker} c_{i-1}$ 的扩张（零次余核项为零）。其逆 Euler 示性数为
 $$
\prod_i\left(\frac{\#\operatorname{coker} c_i}{\#\ker c_i}\right)^{(-1)^i}.
$$
有限群贡献一，因为其不变量与余不变量阶相等。对具有有限不变量与余不变量的挠群，由 $1-\gamma$ 的核–余核序列，该比值在正合序列中可乘。

在零次，Lang 定理 [45, Theorem 1] 给出 $T(k)$ 上的零余不变量。因此 $H^0\to M$ 在余不变量上诱导同构，在不变量上诱导满射，其核为 $T(k_0)$。因此 $H^0$ 的比值为 $M$ 的比值除以 $\#T(k_0)$。对 $M$，余核为 $M/(M^\gamma+(1-\gamma)M)$，核为 $M^\gamma\cap(1-\gamma)M$。这些也是 $M/M^\gamma$ 上 $1-\gamma$ 的余核与核，后者经由 $[x]\mapsto(1-\gamma)x$。挠部分抵消，由自由商上的指数留下 $R$。

在一次，$D^\gamma$ 的有限性表明 $1-\gamma$ 在每个 $D$ 的准素部分上满射，故 $D_\gamma=0$。商中的连通幂幺群在完美化意义下分裂，故有 $q^d$ 个不动点，且由 Lang 定理余不变量为零。因此一次贡献 $\#D^\gamma q^d$。由 [68, Propositions 3.2.2, 3.2.4 and Theorem 3.4.1(6a)]，$H^2$ 的 Pontryagin 对偶是某个与 $A^\vee$ 的迹同源的阿贝尔簇的完整 Tate 模，把迹函子应用于极化即同源于 $T$。把 $1-\gamma$ 应用于几何点的可除群，Tate 模具有零不变量以及阶为 $\#T(k_0)$ 的余不变量。因此二次贡献 $1/\#T(k_0)$。所有更高群消失。三个因子相乘给出
 $$
q^\chi\cdot\frac{R}{\#T(k_0)}\cdot q^d\#D^\gamma
             \cdot\frac{1}{\#T(k_0)}
       =\frac{q^{\chi+d}R\,\#D^\gamma}{\#T(k_0)^2}.
$$
□

## 13.3　挠子的形变

关于相对 Jacobian 下的挠形变，比较 Artin 与 Mazur [3, IV, Lemma 2.4, proof in §3, pp. 127–128]。为直接处理 $A$ 的 Néron 模型，我们在一个良好纤维处刚化一个挠子。选取满足 $H^0(B,\operatorname{Lie}\mathcal{A}(-v))=0$ 的良好闭点 $v$。$k_0$ 上只有有限多个非零整体 Lie 截面，每个有有限多个零点。消失性在常数扩张后保持。我们在 $v$ 处施加一个截面以消去无穷小自同构。记 $W_v=\operatorname{Res}_{\kappa(v)/k_0}\mathcal{A}_v$ 与 $a=\dim W_v$。

**定义 13.8（带标架挠子）**　$\mathcal{A}$-挠子 $P$ 的一个*标架*是 $v$ 上的一个截面 $s$，其常数变换与 $P$ 相同。对剩余域为 $k_0$ 的局部 Artin $k_0$-代数 $S$，令 $G_v(S)$ 为 $B_S$ 上约化到平凡带标架挠子的带标架挠子的同构类群。我们不选取约化上的等同。记 $G(A)(S)$ 为无标架时相应的群。

置 $\mathcal V=(\operatorname{Lie}\mathcal{A})(-v)$。则 $G_v$ 是维数为 $-\chi(B,\mathcal V)=a-\chi$ 的光滑形式群。事实上，局部带标架平凡化由光滑性可提升过核为 $I$ 的小扩张，同时也在 $v$ 上规定截面。提升的改变是 $\mathcal V\otimes_{k_0} I$ 的截面。在 $S$ 上有固定等同时，因此阻碍位于 $H^2(B,\mathcal V)\otimes_{k_0} I=0$，而提升构成 $H^1(B,\mathcal V)\otimes_{k_0} I$ 下的挠子。$S$ 上每个带标架自同构都是沿 $k_0$ 上一个在 $v$ 消失的截面的拉回之平移。事实上由 $H^0(B,\mathcal V)=0$ 这由归纳成立。这样的平移可提升，故忘掉等同保持对提升的描述。把 $H^1(B,\mathcal V)$ 上的通用切向量在此向量空间中零的无穷小邻域上逐次提升。所得从形式圆盘的映射对小扩张归纳地表示 $G_v$，因为它在提升之差上诱导恒等。由凝聚基变换，这在常数扩张后也有效。

**引理 13.9**　对 $n=p^m$、$m\ge1$，Krull 维数满足 $\dim G_v[n]=\dim\mathbf S[n]$。特别地当 $m$ 大时维数为 $d$。

**证明**　在坏纤维处 $[n]$ 可以有正维核。我们保留倍数的平凡化。在 $k$ 上考虑三元组 $(P,s,\tau)$，其中 $\tau$ 是前推 $nP$ 的平凡化，并把 $ns$ 送到零。这样的 $\tau$ 给出满足 $y(z+x)=y(z)+nx$ 的映射 $y:P\to\mathcal{A}$。因此在添加 $s$ 之前，数对 $(P,\tau)$ 是 $[\mathcal{A}/\mathcal{A}]$ 在曲线上的截面，作用 $y\mapsto y+nx$ 由 $x$ 给出。该商有限型且拟分离。其几何稳定子仿射。事实上在连通纤维上，$n$ 的核映入一个核为仿射的阿贝尔商的有限子群，且只有有限多个分量。记 $\mathcal X$ 为 $\bar B$ 上的商。由于 $\bar B$ 在 $k$ 上固有且平坦，Hall 与 Rydh [31, Theorem 1.2(i),(ii)] 在
 $$
\operatorname{Hom}_{k}(\bar B,\mathcal X)\longrightarrow
 \operatorname{Hom}_{k}(\bar B,\bar B).
$$
两边给出局部有限型的代数栈。事实上两个目标都拟分离、有限表示且稳定子仿射。数对之栈是 $\operatorname{id}_{\bar B}$ 上的纤维，故自身是局部有限型的代数栈。添加 $s$ 是有限忠实平坦的，局部是阿贝尔簇 $W_v$ 上 $[n]$ 的基变换。任何三元组的自同构是到 $v$ 的整体截面限制映射核的 $n$-挠。由 Lie 消失，此核切空间为零。因此对角线非分歧，栈是 Deligne–Mumford 的。étale 卡在平凡三元组上方的点处的完备化分类带上约化上选定等同的形变。用带标架平移 $x$ 改变 $P$ 的等同，会以 $nx$ 改变 $nP$ 的等同。该平移由常数提升。若 $n(P,s)$ 平凡，我们可以用常数调整其平凡化，使其具有规定的约化。由 Lie 消失，它此后唯一。因此忘掉等同与 $\tau$ 把完备化与 $G_v[n]_{k}$ 等同。

在任意代数闭扩张 $L/k$ 上，忘掉 $s$ 与 $\tau$ 把同构类群映满到 $\mathbf S[n](L)$，因为由 $[n]$ 在 $W_v$ 上的满射性，平凡化的倍数容许相容标架。核的每个元素都来自 $k$。事实上当 $P$ 平凡时，利用 $P$ 的自同构，我们可以用 $n$ 乘以任一整体截面来改变 $\tau$。截面概形 $Q=\operatorname{Res}_{B/k_0}\mathcal{A}$ 局部有限型，且 $(Q^0)_{\rm red}$ 与 $T$ 同源 [68, Proposition 3.2.2]。因此我们可以在 $k$ 上取 $\tau$，因为每个分量有 $k$-点，且单位分量有可除的 $L$-点。于是 $s$ 落在 $k$ 上的有限纤维中。

因此三元组在同构意义下下降到中间代数闭域，当且仅当其像下降。对提升到 étale 卡亦然，因为下降对象上方的纤维在那个域上 étale。对局部有限型概形上的点，最小的这样的域是其剩余域在给定扩张中的相对代数闭包。对所有点与所有代数闭扩张 $L/k$ 取这些超越次数的上确界给出维数，它在完美化下不变。在栈的 étale 图集上，由三元组的平移，闭点处的完备局部环都与零处的一致。因此其维数为 $\dim G_v[n]$，证明了相等。当 $m$ 大时，$[n]$ 消去 $\mathbf S^0$，故 $\mathbf S[n]^0=\mathbf S^0$。由此 $\dim G_v[n]=\dim\mathbf S^0=d$。□

### 13.3.1　形式群中的曲线

回忆 $k_0=\mathbb{F}_q$ 与 $q=p^f$。置 $W=W(k_0)$ 为 $k_0$ 的 Witt 环。我们使用 Artin 与 Mazur 的协变约定 [3, I, §3 and II, Proposition 2.13]。

**定义 13.10（*有理典型曲线*）**　令 $G$ 为 $k_0$ 上的光滑交换形式群，或定义 13.8 的无标架函子 $G(A)$。$G$ 中的*曲线*是对 $j\ge1$ 的 $G(k_0[t]/(t^j))$ 中元素的相容系。在 $G$ 中的曲线上，对素数 $\ell\ne p$ 取（一减去 $\zeta^\ell=1$ 的代换 $t\mapsto\zeta t$ 的平均）之积。我们在有限 étale 扩张后对根求和，并如下所述在局部截面上下降该和。该积在每个截断处稳定，并定义*$p$-典型投影算子*。记 $C(G)$ 为将其 $p$ 取逆后的像，它是 $W[1/p]$ 上的向量空间。在 $C(G)$ 上，记 $V$ 为代换 $t\mapsto t^p$，并记 $F=pV^{-1}$。

算子 $V$ 与 $F$ 分别对逆 Witt Frobenius 与 Witt Frobenius 半线性，故它们的 $f$ 次幂是线性的。对有限维光滑形式群 $G$，$C(G)$ 是其 $p$-可除商的有理 Dieudonné 模。其核光滑且被 $p$ 的幂杀死[78, 4.11–4.14, 4.23, 5.36 及 VI, §1]。因此对大的 $m$，取 $v_q(q)=1$，
 $$
v_q\det(V^f\mid C(G))=\dim G-\dim G[p^m].\qquad(13.2)
$$
事实上 $p$-可除商有有限的 $p^m$-挠。于是对大的 $m$，$[p^m]$ 的约化核恰有到该商之映射的光滑核的维数。该商的整模 $L$ 是 $W$ 上的有限自由模，切空间为 $L/VL$。当 $pL\subset VL$ 时，$L/VL$ 在 $L/V^f L$ 中的 $f$ 扭给出 $\operatorname{length}_W(L/V^f L)=f\dim_{k_0}(L/VL)$。除以 $f$ 在左边给出 $v_q\det(V^f\mid C(G))$，右边是 $p$-可除商的维数。这就证明了 (13.2)。

忘掉标架给出正合列
 $$
0\longrightarrow C(\widehat{Q^0_{\rm red}})
 \longrightarrow C(\widehat W_v)\longrightarrow C(G_v)
 \longrightarrow C(G(A))\longrightarrow0 .\qquad(13.3)
$$
这里帽子表示在零处的完备化，$Q$ 是整体截面的概形。事实上，在取曲线之前有
 $$
0\longrightarrow\widehat Q(S)\longrightarrow\widehat W_v(S)
 \longrightarrow G_v(S)\longrightarrow G(A)(S)\longrightarrow0 .
$$
标架由光滑性提升。在平凡 torsor 上，把约化平移到零之后，它们相差 $\widehat W_v$ 的点。给出同构带标架构 torsor 的标架相差一个整体截面，后者同样可以取为约化为零。由 Lie 消失，在这类截面上限制映射是单射。对截断取逆向极限是正合的，因为 $k_0$ 上的有限性。$Q$ 中过零的曲线经由 $Q^0_{\rm red}$ 分解，因为 $k_0[[t]]$ 是约化的。

对无标架函子不需要可表性。它是 $B$ 上约化为零的截面层的 $H^1$，因为约化由常数分裂。该层由凝聚加群滤过，故可在 Zariski 拓扑中计算。定义 13.10 中的平均在局部截面上下降并与上边缘交换。在有限 étale 扩张后对根求和，并下降这个不变的和。除以 $\ell$ 在这些被 $p$ 杀死的群的逐次扩张上是唯一的，与分裂域的次数无关。对 $\ell\ge j$，一个平均模 $t^j$ 为零，因为其首个非零项的度数会被 $\ell$ 整除。因此乘积在每一层稳定。它保持 (13.3)，包括通过作用于局部提升而保持连接映射。于是最后一个模从前面的项继承 $W$-作用。这些映射保持 $V$ 与 Teichmüller 标量 $t\mapsto ct$。这些标量在 $\mathbb{Z}_p$ 上生成 $W$，且由每个截断处的有界指数，所有映射都是 $\mathbb{Z}_p$-线性的。光滑项上的关系 $FV=VF=p$ 使得在反转 $p$ 之后 $V$ 可逆，在最后的商上也一样。

(13.3) 中两个阿贝尔簇的完备化对 (13.2) 贡献 $b$ 与 $a$。将那个公式与引理 13.9 应用于 $G_v$ 给出
 $$
a-\chi-d=a-b+v_q\det(V^f\mid C(G(A))).\qquad(13.4)
$$
于是 $v_q\det(V^f\mid C(G(A)))=b-\chi-d$，与 $v$ 无关。

## 13.4　Frobenius 多项式

记 $N(t)=\prod_\alpha(1-\alpha t)$ 为定义 13.5 的多项式。由下面的引理 13.12，其倒根 $\alpha$ 是代数数。固定一个嵌入 $\overline{\mathbb{Q}}\hookrightarrow\overline{\mathbb{Q}}_p$，并记 $\lambda_\alpha=v_q(\alpha)$，其中 $v_q(q)=1$。我们将证明 (13.4) 中的赋值等于
 $$
h=\sum_{\lambda_\alpha<1}(1-\lambda_\alpha),
$$
其中每个倒根按重数计。我们在命题 13.2 的曲面上计算 $N(t)$，遵循 Kahn [36, Theorem 1 and §§3, 5]。

假设 Tate–Shafarevich 群在所有有限常数扩张上有限，Ulmer 用首项系数公式计算其 $p$-主部阶的增长速率[76, §4, Proposition/Definition 4.1, Proposition 4.2 and Remark 4.3(3)]。Lai、Longhi、Suzuki、Tan 与 Trihan 把 $d$ 与他们正规化的 Iwasawa $\mu$-不变量等同[44, Theorem 2.4.3]。经由 Ulmer 的计算，他们得到 $d=b-\chi-h$，假设在常数 $\mathbb{Z}_p$-扩张的每个有限层处有限[44, Corollary 2.5.1, (10), and Remark 2.5.5]。关于 Milne 与 Crew 的曲面公式见 [44, §3.4, (14)]。Lai 与其合作者对 Jacobian 以及处处半稳定的阿贝尔簇无条件证明了这一恒等式[44, Corollary 3.4.1 and Theorem 4.1.1]。命题 13.2 提供所有这些有限性假设。为避免使用首项系数公式，我们直接从 (13.4) 与下一个引理推出该恒等式。重要的是我们在 $A$ 自身上计算了 $d$。现在我们可以使用有理投影算子。在连通酉群上，其分母可能通过零来作用[44, §1.1.3]。

**定义 13.11（*模除子的上同调*）**　令 $Y$ 为 $k_0$ 上的光滑射影曲面，置 $\bar Y=Y_k$。对 $l\ne p$，令 $H_l(Y)$ 为 $H^2_{\text{ét}}(\bar Y,\mathbb{Q}_l)$ 除以循环映射 $\operatorname{Pic}(\bar Y)\otimes_{\mathbb{Z}}\mathbb{Q}_l(-1)\to H^2_{\text{ét}}(\bar Y,\mathbb{Q}_l)$ 的像的商。对 $l=p$，令 $H_p(Y)$ 为 $H^2_{\mathrm{cris}}(Y/W)[1/p]$ 除以如下子空间的商：该子空间由几何除子类的张成从 $W(k)[1/p]$ 下降到 $W[1/p]$ 得到。

**引理 13.12**　定义 13.5 的多项式 $N(t)=\prod_\alpha(1-\alpha t)$ 与 $\ell\ne p$ 无关，属于 $\mathbb{Z}[t]$，且在每个复嵌入处满足 $|\alpha|=q$。对 $t=q^{-s}$，我们有
 $$
L(A,s)=\frac{\det(1-qt\Phi\mid M\otimes\mathbb{Q})\,N(t)}
                    {P_0(t)P_0(qt)} .
$$
对 $\ell\ne p$，$N(z/q)=\det(1-z\Phi\mid V_\ell D)$。以上面定义的斜率 $\lambda_\alpha$ 并按重数计，
 $$
\det(1-z\Phi\mid V_pD)=
   \prod_{\lambda_\alpha=1}(1-z\alpha/q),\qquad
 \det(1-tF^f\mid C(G(A)))=
   \prod_{\lambda_\alpha<1}(1-t\alpha).
$$

**证明**　对 $\bar B$ 上的泛包含 $j$，Kummer 给出
 $$
0\longrightarrow M\otimes\mathbb{Q}_\ell\longrightarrow
 H^1(\bar B,j_* V_\ell A)\longrightarrow V_\ell D\longrightarrow0
 \qquad(\ell\ne p).
$$
事实上 $[\ell]$ 在 $\mathcal{A}^0$ 上 étale 满射。商 $\mathcal{A}/\mathcal{A}^0$ 有限且支撑在坏位处。在次数一上，我们保留来自该商整体截面的可能有限核。在每一层，$\mathcal{A}^0[\ell^m]$ 与 $\mathcal{A}[\ell^m]$ 之差被一个固定整数杀死。这些差异在取极限并张量 $\mathbb{Q}_\ell$ 后消失。事实上 Kummer 中的截面项是除以带约化映射的 $\ell^m$ 的商，一次挠项有转移 $[\ell]$，且有限层群有限，故逆向极限正合。迹点可除，Néron 性质给出 $\mathcal{A}[\ell^m]=j_* A[\ell^m]$。又 $\mathbf S(k)/D$ 具有有界指数。于是由极化 $V_\ell A\simeq H^1_{\text{ét}}(A_{\bar K},\mathbb{Q}_\ell)(1)$，曲线迹公式给出所显示的 $L$-函数，其中 $N(t)=\det(1-qt\Phi\mid V_\ell D)$。对 $j_*V_\ell A$，由 Lang–Néron 整体截面为 $V_\ell T$。在次数二上，我们可在良好约化的轨迹上使用紧支撑，因为省略的茎没有正上同调。Poincaré 对偶与极化在那里给出 $(V_\ell T)^\vee$。解扭将 Frobenius 乘以 $q$，并在分母中给出 $P_0(t)$ 与 $P_0(qt)$ [36, Lemma 2.2 and Corollary 5]。$j_*$ 的茎包含每个坏位处的惯性不变量。

### 13.4.1　曲面上的一个对应

使用带点曲线 $\Gamma$，其 Jacobian 为 $J$，正则模型 $\pi:Y\to B$ 取命题 13.2 中的。我们如定义 13.11 那样取模除子的上同调。对包含 $i:A\hookrightarrow J$ 与 $J$ 的极化 $\psi$，$i^\vee\psi i$ 是极化从而是同源。因此 $e=i(i^\vee\psi i)^{-1}i^\vee\psi$ 是到 $A$ 上的有理投影算子。用 $\Gamma\times_K\Gamma$ 上的有理除子 $Z$ 表示它，从第一因子拉回并推到第二因子。例如，清除分母 $n$，将 $J\times\Gamma$ 上的 Poincaré 线丛沿第一变量的 $x\mapsto ne[x-0]$ 拉回，然后将其类除以 $n$。轴上的刚性化表明对应上的核由来自两个因子的类构成。见 Weil, Chapter VI, Theorem 22，正如 [36, proof of Proposition 3.1(a)] 所引。

$Y\times_{k_0} Y$ 中的闭包 $\bar Z$ 作为 $H_l(Y)$ 上的投影算子作用[36, §3.1 及命题 3.1–3.2]。事实上 $B^3$ 中相邻的基对角在光滑开集上横截相交，故定义复合的加细交限制为一般曲线上的复合。在那里 $Z^2-Z$ 来自两个因子。在推到 $Y\times_{k_0} Y$ 之前，先在 $Y\times_B Y$ 中应用局部化。于是与因子类闭包之差支撑在闭纤维上。所有这些项都支撑在一侧的曲线上。对输出侧的支撑，经由曲线的正规化，像落在除子中。对输入侧，在除子的正交补上使用转置与对偶。于是 $\bar Z_*^2-\bar Z_*$ 在 $H_l(Y)$ 上为零。

为比较迹，选取除子 $D_i$ 表示 $k_0$ 的某个有限扩张上几何 Néron–Severi 群的有理基，并记 $G=(D_i\cdot D_j)$。对 $\sum_{ij}(G^{-1})_{ij}D_i\times D_j$ 的共轭取平均。这个 $k_0$ 上的对应投影到整个几何除子张成上。由 Katz 与 Messing [41, Theorems 1 and 2(1)]，二次投影算子是 Frobenius 拉回的有理多项式。事实上不同次数的特征多项式由权互素，因此我们规定二次处留数为 1、别处为零，并保留重数。减去除子投影算子得到 $P$。若 $u$ 记 $q$ 次幂 Frobenius 的转置图，则对 $j\ge0$，将 $P\bar ZP u^j$ 与对角相交。

这里 $\bar Z$ 不必光滑。两个理论中的有理循环映射都保持真前推、乘积与次数。对晶体类见 Gros [27, II, §§4.1–4.2, 尤其 4.2.3, 4.2.12, 4.2.33 与 4.2.39]；为真交在代数闭常数上移动循环。于是由投影公式，复合计算出复合作用。由 Künneth 与对偶，与对角配对用单位矩阵收缩每个矩阵，并给出交错迹。只有次数二以正号存活。在那里 $P\bar ZP$ 作为与 $u$ 交换的投影算子作用，因此结果是 $u^j$ 在其像上的迹。取 $j=0$ 给出公共维数，取 $j>0$ 给出两个理论中所有幂和。因此 Newton 恒等式在两个理论中对此像上的 $\det(1-tu)$ 给出相同的有理系数。倒根是权二的代数整数，因为它们出现在 $H^2(Y)$ 中。故公共多项式属于 $\mathbb{Z}[t]$。

我们验证同一个投影算子在所需两个群上都作用。先在 $k$ 上工作。对 $\mathbb{G}_m$ 的 Leray 给出 [29, (4.39)–(4.40)]、[36, Lemma 2.4(b), (2.5)] 中的相对 Picard 计算。这里由 Artin 定理 $R^2\pi_*\mathbb{G}_m=0$ [29, Théorème (3.1), Corollaire (3.2) and equation (4.1)]。截面分裂来自底部的拉回，故映入其 $H^3$ 的微分为零。在严格局部 trait 上，一般线丛通过在正则模型中去除子闭包来延拓。核由支撑在有限多个点上的垂直类组成，具有零高次上同调。截面整性地分裂次数，故一般 Picard 层的真像为 $\mathcal J\oplus\mathbb{Z}$，其中 $\mathcal J$ 是 $J$ 的 Néron 模型。因为 $H^1(\bar B,\mathbb{Z})$ 单射到 $H^1(K',\mathbb{Z})=0$，我们得到 $\operatorname{Br}(\bar Y)\simeq H^1(\bar B,\mathcal J)$。

在下面的第二个同构中，$F$ 是 $H_p(Y)$ 上的晶体 Frobenius，半线性延拓到 $W(k)[1/p]$。在这些代数闭常数上，Kummer 序列给出
 $$
H_\ell(Y)(1)\simeq V_\ell\operatorname{Br}(\bar Y),\qquad
 (H_p(Y)\otimes_{W[1/p]}W(k)[1/p])^{F=p}\simeq V_p\operatorname{Br}(\bar Y).
$$
在 $p$ 处使用平坦 Kummer 与对数 de Rham–Witt 上同调[33, II, (5.5.3), (5.8.5)]，如 [36, Proposition 5.3, steps 1–2]。两个等同都保持拉回。事实上非常丰沛丛的 Kummer 类来自超平面，这类类的差张成除子空间。交矩阵对除子基给出独立性。除子投影算子在取 $F=p$ 之前分裂出该子空间。在几何基中 $F$ 以 $p$ 乘以系数上的 Witt Frobenius 作用。

对形式 torsor，取局部 Artin $k_0$-代数 $S$，剩余域 $k_0$，极大理想 $\mathfrak m$。Leray 给出
 $$
G(J)(S)=H^2(Y,1+\mathfrak m\mathcal{O}_{Y_S}).
$$
事实上由加性层的滤过与相对维数一，次数一以上的高次直接像消失。第一个直接像是约化为零的相对线丛层。截面在每个位处给出重数一的分量，从而在次数零处给出上同调平坦性[64, (8.1.4), (8.2.1)(ii)–(iv)]。截面把相对 Picard 类与模拉回的线丛等同。于是由 Raynaud 定理 $\operatorname{Pic}^0_{Y/B}=\mathcal J^0$ [9, 9.5/4(b) and Remark 5]。在底部的仿射开集上无穷小 Picard 群消失，给出 Zariski 站点上所声称的等同。它保持第一个直接像上的平均，因为在添加单位根之后逐项成立，且相对 Picard 截面满足下降。取典型曲线得到
 $$
C(G(J))=H^2(Y,W\mathcal{O}_Y)[1/p]=H_p(Y)_{<1}
$$
由 Artin 与 Mazur [3, II, Proposition 2.13 and Corollary 4.3] 以及 Illusie [33, II, (3.5.3)]。这里下标 $<1$ 表示斜率小于一的等斜分量之和。事实上主单位曲线给出大 Witt 向量，其典型因子给出 $W\mathcal{O}_Y$。在每个截断处仿射上的高次上同调消失，且 $Y$ 上的上同调有限，故极限计算 Witt 上同调。由于除子类的斜率为一，取模除子的上同调不改变斜率小于一的部分。

### 13.4.2　对应在 torsor 上的作用

在 $A$ 上计算了 $d$ 之后，我们可以在同源意义下工作。为从 $J$ 过渡到 Brauer 群上以及取相应有理模后的形式 torsor 上的 $A$，我们需要对 $J$ 的自同态等变。Kahn 在 [37, p. 120] 的 Théorème 8.6 之后关于 (8.6) 的讨论中指出了这一困难。另见 [44, Remark A.4(4)]。我们验证从 [36, Proposition 3.1(b), (5.4)] 及其形式 torsor 类比所需的相容性。

一次处理 $Z$ 的一个整分量，记其在 $J$ 上的作用为 $z$。位于第二条曲线上一点上方的分量，在线丛上按次数作用，在上同调上映入除子，故在所指的群上按零作用。否则该分量（仍记作 $Z$）在第二条曲线上有限平坦。用该因子的函数域 $K(\Gamma)=k_0(Y)$ 的有限扩张分裂其一般纤维。在该扩张中正规化 $Y$ 的分辨以及由此得到的有理映射给出光滑射影曲面 $X$、一般有限的 $g:X\to Y$，以及 $B$ 上的映射 $a_i:X\to Y$。令 $\eta$ 为 $B$ 的一般点，令 $m_i$ 为第 $i$ 个分裂点的长度。在一般纤维上，对每个 $i$ 有图表
 ![式 (13.5) 前的交换图](./img/tate-eq13-5.png)
第二个投影对所有 $i$ 都相同。因此沿 $g$ 拉回对应，在模除子的商上给出
 $$
g^* \bar Z_*=\sum_i m_i a_i^* .\qquad(13.5)
$$
事实上这些循环在 $X$ 的一般点处一致。位于 $X$ 中曲线上方的项，通过从正规化的次数零部分前推而映入除子。位于点上的项给出零。

在一般纤维上，$g$ 是正则曲线之间的有限平坦映射。源不必在 $K$ 上光滑。我们在那里使用完整 Picard 群。在线丛上 $Z_*$ 是拉回再取范。在带点曲线的次数零类上，这给出 $z$。事实上在几何点上，通过取乘法的行列式的赋值可以看出，范按剩余次数前推除子。在这些点上的吻合给出光滑 Jacobian 上态射的相等。因此下面的恒等式（按加法写）也计算了 $S$ 上无穷小点处的作用。
 $$
g_\eta^* Z_*L=\sum_i m_i a_{i,\eta}^* L ,
$$
其中 $\eta$ 表示限制到一般纤维。由真性，分裂点延拓为拉回覆盖的截面。在其有限代数上，范是这些截面处取值之积，指数为 $m_i$。这是向量丛上的多项式恒等式，故可在一般点检验，那里由合成列得到。它适用于转移函数，因为有限覆盖上的线丛在其底部上局部平凡，依据半局部环上的自由基性质。

对 Brauer 类，限制到 $K'$ 上的一般曲线，并取 Leray 边映射到其 Picard 群的 Galois 上同调。这是上面的 Artin–Grothendieck 映射后接来自 Néron 性质的单射 $H^1(\bar B,\mathcal J)\to H^1(K',J)$ [29, (4.44)]。截面分裂次数，且 $H^1(K',\mathbb{Z})=0$。该边映射也适用于到 $X$ 的拉回，因为来自 $Y$ 的类在可分闭包上的一般曲线上消失[29, Corollaire (3.2) and equation (4.1)]。记 $b_Y$ 为从上同调经由 Kummer 与该边映射到有理 Tate 模上的复合，视情况使用扭或 $F=p$。记 $b_X$ 为拉回上的相应映射。由拉回的自然性与 (13.5) 以及范的恒等式，
 $$
\begin{aligned}
 g_\eta^* b_Y(\bar Z_* x)
   &= b_X(g^*\bar Z_*x)=\sum_i m_i b_X(a_i^*x)\\
   &= \sum_i m_i a_{i,\eta}^* b_Y(x)=g_\eta^* z_* b_Y(x).
 \end{aligned}
$$
目标使用可分闭包上的完整 Picard 群。在有理 Tate 模上，由于与范复合乘以次数（包括其不可分部分），我们可以消去 $g_\eta^*$。于是 $b_Y$ 缠绕 $\bar Z_*$ 与 $z_*$。因为 $b_Y$ 是单射，这决定了有理 Tate 模上的作用。

对主单位，将 $H^2$ 计算为第一个直接像的 $H^1$ 的 Leray 计算，由同样的凝聚滤过也适用于 $X\to B$。清除分母，并在 Zariski 站点上比较第一个直接像上的 $g^*\circ z$ 与 $\sum_i m_i a_i^*$。一般映射由范的恒等式一致，因为带约化的线丛会延拓出去。一般点处的一致在 $H^1$ 上足够，因为一般消失的截面子层是松的。每个这样的截面有有限闭支撑并以零延拓。因此线丛恒等式在 $g^*$ 之后给出形式曲线上的相容性。由次数公式，拉回在有理晶体上同调上是单射的。

于是 $\bar Z_*$ 在 Tate 模与 $J$ 的有理典型曲线上都如 $e$ 作用。由 Néron 性质，两种构造对阿贝尔簇都是加性的，故取像给出 $A$ 的相应空间。因此 $N$ 是晶体像上的多项式，斜率小于一的部分如所断言。置 $U=F^f$ 为原晶体像上的映射。延拓到 $W(k)[1/p]$ 后，满足 $F=p$ 的向量由 Dieudonné–Manin 理论恰好张成斜率一的部分。在满足 $F=p$ 的向量上，$U\otimes\gamma$ 以 $q$ 作用，故 $1\otimes\Phi=(U/q)\otimes1$，给出余下的公式。□

## 13.5　Birch 与 Swinnerton-Dyer 公式的证明

**证明（定理 1.2 的证明）**　我们回到 (13.1)。在引理 13.12 的记号下，$h=\sum_{\lambda_\alpha<1}(1-\lambda_\alpha)$。$M$ 的生成元提升到定义在常数的有限扩张上的点。因此 $\Phi$ 在 $M$ 上有有限阶，且 $\det(1-qt\Phi\mid M\otimes\mathbb{Q})$ 的倒根是 $q$ 乘以单位根，全都具有斜率一。因为 $V^f=q(F^f)^{-1}$，引理 13.12 与 (13.4) 给出 $\chi+d=b-h$。特别地 $h$ 是整的，正如 [44, Proposition A.3] 也证明的。对每个素数 $l$，由 $D^\gamma$ 的有限性，$1-\gamma$ 在 $V_lD$ 上可逆。由 Tate 格、其有理化与可除 $l$-主群的短正合列，其行列式的 $l$-赋值为 $v_l(\#D^\gamma)$。反转 $\gamma$ 不改变此赋值。对 $\ell\ne p$，我们有 $N(1/q)=\det(1-\Phi\mid V_\ell D)$。于是 $N(1/q)$ 非零，且在 $p$ 之外与 $\#D^\gamma$ 有相同的赋值。在 $p$ 处，$\det(1-\Phi\mid V_pD)$ 解释了斜率一的因子。每个余下的因子 $1-\alpha/q$ 对 $\lambda_\alpha<1$ 有 $\lambda_\alpha-1$ 的 $v_q$-赋值，对 $\lambda_\alpha>1$ 为零。因此
 $$
v_q(N(1/q))=v_q(\#D^\gamma)-h .
$$
纯性与 $N(1/q)\ne0$ 通过共轭配对蕴含正性。于是 $N(1/q)=q^{-h}\#D^\gamma$，证明了 (13.1)。

$M$ 的不变秩由 Lang 定理等于 $r$。又由对偶性 $P_0(1)=\#T(k_0)$ 与 $P_0(1/q)=q^{-b}\#T(k_0)$。因此阶为 $r$，
 $$
\lim_{s\to1}\frac{L(A,s)}{(1-q^{1-s})^r}
   =\frac{q^b R N(1/q)}{\#T(k_0)^2}
   =\frac{q^{\chi+d} R\,\#D^\gamma}{\#T(k_0)^2}.
$$
由引理 13.7 与 $1-q^{1-s}\sim(s-1)\log q$，这恰是 (1.1)。□
