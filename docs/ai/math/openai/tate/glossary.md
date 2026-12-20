---
title: 术语对照表
sidebar_position: 16
tags: [AI数学, OpenAI, Tate 猜想, 算术几何, 术语表]
---

# 术语对照表

本表只收本文自创或仅在本文语境下使用的术语，以及需要说明用法区别的常见词。有公认中文译名的照用；对尚无公认中文译名的自创术语，正文保留英文原名，此处给出定义、作用与首次出现的节。

## 一、Tate 猜想与上同调对象（§1、§13）

- **除子 Tate 猜想（Tate conjecture for divisors）**　主定理：对特征 $p>0$ 有限生成域 $K$ 上的光滑射影簇 $Y$ 与素数 $\ell\ne p$，循环映射 $c_1\colon\operatorname{Pic}(Y)\otimes\mathbb Q_\ell\to H^2_{\text{ét}}(Y_{\bar K},\mathbb Q_\ell(1))^{\operatorname{Gal}(\bar K/K)}$ 满射；$K$ 有限时整系数版本成立。§1.1。
- **循环映射 $c_1$、Brauer 类**　Kummer 序列把线丛与 $H^2_{\text{ét}}(-,\mu_n)$ 联系起来；Tate 类若不在除子张成空间内，就在各层给出阶趋于无穷的 Brauer 类 $b_t$。§1.3、§2。
- **秩分数（rank fraction）**　矩阵秩除以其行数或列数。§2 用秩分数衡量局部秩下降；多个独立比较的秩分数相乘。
- **模板（template）与猜测（guess）**　在秩检验中预存的线性读数与待猜的标签；§2、§3 的交换协议把标签检验编码成矩阵秩检验。自创术语，正文保留英文。
- **记忆（memory）**　存于交换协议中的线性数据；记忆空间是协议双方共享的有限维向量空间。§3、§11。
- **带点类（pointed class）与带点丛（pointed bundle）**　在曲线与根栈上带一个截面（点标）的除子类或线丛；用以固定限制映射的零点。§10。
- **载子（carrier）**　把根栈上的带点类送到曲线上的线丛；在导出直像的 Hirzebruch–Riemann–Roch 计算中出现。§10、§11、§12。
- **根栈（root stack）**　沿除子取根所得的 Deligne–Mumford 栈；曲线上点的分支与残余 gerbe 由它记录。§3、§10。
- **扭曲 gerbe（twisted gerbe）与带标架 torsor**　在交叉处粘合两个分支的 torsor；标架是选定平凡化，忘掉标架给出正合列。§3、§13.3。
- **十字（cross）与角（corner）**　两条曲线 $H_1,H_2$ 的交；其局部环按 $(x,y)$ 展开，角指 $H_1\cap H_2$ 的邻域。§3、§5、§6。
- **字母（letters）**　在十字对角带分解中用于标记路径的有限字母表元素；§3、§6 的 Frobenius 图以字母为边标。§3。
- **Tate 模（Tate module）与典型曲线（typical curves）**　$T_\ell A$ 与局部形式群上的典型曲线分别用来把对应作用到 $H^1$ 与形式群；§13.3–§13.4。
- **Tate–Shafarevich 群 $\text{Ш}(A/K)$**　$H^1(K,A)\to\prod_v H^1(K_v,A)$ 的核；定理 1.2 证明其有限并给出首项系数中的大小。§1.2。
- **首项系数公式（leading coefficient formula）**　Birch–Swinnerton-Dyer 首项系数的显式乘积公式 (1.1)；§13.5 由曲面公式 (13.1) 推出。

## 二、有限域曲面与对应（§3、§8、§13）

- **半稳定模型（semistable model）**　曲线在有限域上的正则模型，其特殊纤维的奇点均为节点且分支光滑；§8 构造双覆盖与颤动的半稳定模型，供曲面上的对应使用。§8。
- **颤动（alteration）与严格局部 trait**　用分歧指数受控的正则模型替换原模型；引用 de Jong 的颤动定理构造光滑射影曲面 $X\to V$。§1.3、§8。
- **过渡矩阵（transition matrix）**　两条曲线的交处，由两套标架与截面展开得到的矩阵，控制截面沿分支相容的条件。§3。
- **Frobenius 图（Frobenius graph）与对图（opposite graph）**　以槽与字母指标为顶点、按 Frobenius 作用连边的图；§6 将上同调类限制到该图上。§6。
- **杯图（cup graph）**　由四个槽的杯积关系给出的图；图 6.1 显示四个槽的连通结构。§6。
- **Kummer 序列与 Kummer 类**　$1\to\mu_n\to\mathbb G_m\xrightarrow n\mathbb G_m\to1$ 的长正合列；Kummer 类用于检测除子与挠元，也是 §13 整系数论证的输入。§1.3、§13.4。
- **Néron 模型、Lang–Néron 群与 Néron 性质**　阿贝尔簇的 Néron 模型；Lang–Néron 给出有理点有限生成，Néron 性质描述有理映射的延拓。§13.3–§13.4。
- **Néron–Severi 群与几何除子张成**　$\operatorname{NS}(\bar S)$ 以及由几何除子类张成的子空间；Tate 猜想断言 Frobenius 不变元落在其有理张成内。§1、§13.4。
- **Hermitian 曲面 $W_r$**　§3 中作为 $p$-进上同调与周期比较的辅助曲面；其除子类用于构造 $V$ 上的扭曲层。§3。
- **Frobenius 多项式与倒根**　$P(T)$ 定义于 §13 的定义 13.5；倒根是代数数，§13.4 计算其斜率与重数。§13.4。

## 三、矩阵秩、扭曲丛与插值（§2、§4、§7、§12）

- **扭曲丛（twisted bundle）**　把线丛沿若干分支用多项式权扭曲后得到的丛；§4 用一致估计控制其截面与上同调维数。§4。
- **射流（jet）与长度为 $j$ 的射流**　$A=k[\tau]/(\tau^j)$ 上的射流；§11 用分支交处的长射流比较截面。§11。
- **带标架复形（framed complex）**　在固定标架下定义的子复形 $C^\bullet_{\mathrm{fr}}$，其项由记忆空间张成，微分 $\Psi$ 的秩控制秩检验的规模。§7.2。
- **参照线丛（reference bundle）与中心方块**　零和阵列对应的参照线丛及加厚交叉处的中心方块；§7.3、§11.1 以中心值匹配截面。§7.3、§11.1。
- **首个非零指标（first nonzero index）**　按选定基展开后首个非零系数对应的指标；用于把块矩阵的三角变换与 Gauss 消去对齐。§7.3。
- **极点界（pole bound）**　在固定有效除子 $C$ 与固定极点参数下，截面空间作为 $A$ 上的自由模的秩与维数上界；§11.2 的引理 11.2 给出。§11.2。
- **插值与取整（interpolation and rounding）**　在指定点上插值截面数据，再对除子系数取整以得到全局线丛；§12 给出误差与分支项。§12。
- **中心值（central value）**　截面在 $M=V/(X',Y')V$ 中的像；§11.1 定义。§11.1。
- **随机化与抽样网格（sampling grid）**　从大量插值点中抽样以估计误差并选取参数；§12.3–§12.4 把它用于取整。§12。

## 四、说明

- **术语译法**：一般代数几何与数论术语（光滑射影簇、上同调、除子、线丛、étale 上同调、Frobenius、Hodge 结构、半稳定模型、Néron 模型、Jacobi 簇等）按通行译名，不逐条列出。
- **符号**：$\ell$ 为取定的素数（$\ell\ne p$），$\bar K$ 为 $K$ 的可分闭包，$q$ 为常数域大小，$\operatorname{rk}$、$\operatorname{Pic}$、$\operatorname{Br}$、$\operatorname{NS}$ 等按正文记号。
- **首次出现节**均按原文编号，与译本分页一致。
