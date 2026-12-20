---
title: 术语对照表
sidebar_position: 18
tags: [AI数学, OpenAI, BSD 秩猜想, 术语表]
---

# 术语对照表

本表收录本译本（目前为第 1、2、16 章）中使用的核心译名。有公认中文译名的照用；暂未定译的专名保留英文，并在正文首次出现处以斜体标出。

## 一、秩、$L$-函数与猜想（§1）

- **代数秩（algebraic rank）**　$E(\mathbb{Q})$ 的秩，记为 $r_{\mathrm{alg}}$。Mordell–Weil 定理给出 $E(\mathbb{Q})\simeq E(\mathbb{Q})_{\mathrm{tors}}\oplus\mathbb{Z}^{r_{\mathrm{alg}}}$。§1。
- **解析秩（analytic rank）**　$L(E,s)$ 在 $s=1$ 处的零点阶数，记为 $r_{\mathrm{an}}=\operatorname{ord}_{s=1}L(E,s)$。§1。
- **Birch–Swinnerton-Dyer 秩猜想**　对每条 $\mathbb{Q}$ 上的椭圆曲线，$r_{\mathrm{alg}}=r_{\mathrm{an}}$；本文定理 1.1 证明之。§1。
- **Euler 乘积与 Hasse–Weil $L$-函数**　好素数处局部因子 $(1-a_p p^{-s}+p^{1-2s})^{-1}$、坏素数处 $(1-a_p p^{-s})^{-1}$，其中 $a_p=p+1-\#E(\mathbb{F}_p)$；完备化 $L$-函数 $\Lambda(E,s)=(\sqrt N/2\pi)^s\Gamma(s)L(E,s)$ 满足函数方程。§1.1。
- **倒数 Euler 因子**　$s=1$ 处好素数给出 $\#E(\mathbb{F}_p)/p$，坏素数给出 $1-a_p/p$（$a_p\in\{1,-1,0\}$）。§1.1。
- **Taylor 系数 $c_j$**　$L(E,s)=\sum_{j\ge0}c_j(s-1)^j$ 的系数；秩猜想预测 $c_{r_{\mathrm{alg}}}$ 是第一个非零系数。§1。
- **Tate–Shafarevich 群 $\text{Ш}(E/\mathbb{Q})$**　局部处处平凡的主齐性类群；低秩时其有限性随 Gross–Zagier–Kolyvagin 定理得到。§1.2。
- **Selmer 群与 $\ell$-余秩 $s_\ell$**　$s_\ell$ 是完整 $\ell^\infty$-Selmer 群的 $\mathbb{Z}_\ell$-余秩，满足 $s_\ell=r_{\mathrm{alg}}+\operatorname{corank}_{\mathbb{Z}_\ell}\text{Ш}(E/\mathbb{Q})[\ell^\infty]$。§1.2。
- **Kummer 序列**　把有理点与 Selmer 群、$\text{Ш}$ 联系起来的正合列；也用于把截面条件与同余条件对应。§1.2、§1.3.1。
- **Euler 系统**　Kolyvagin、Kato 等用以由特殊值导出上界与消去性的相容上同调类族。§1.2。
- **Heegner 点**　虚二次域上由 Gross–Zagier 公式联系到 $L'(E/K,1)$ 的代数点。§1.2。
- **二次扭曲与符号分量**　按二次特征扭曲 $E$ 以控制中心零点与导数；§1.2，第 16 章。
- **奇偶性定理**　T. Dokchitser 与 V. Dokchitser 的 $r_{\mathrm{alg}}\equiv r_{\mathrm{an}}\pmod 2$ 结果。§1.2。

## 二、截面、求值与合成相交（§1.3）

- **合成相交理论（synthetic intersection theory）**　在算术曲面上用截面丛的求值映射与共同商模拟几何相交；本文取自文献 [36]。§1.3。
- **截面丛（bundle of sections）与值丛**　线丛的全局截面在算术类比中的丛；对度量的每个频率区间有求值映射到值丛。§1.3.1。
- **求值映射（evaluation map）**　从截面丛到频率区间上值丛的映射；其核对应沿图的消失。§1.3.1。
- **公共商（common quotient）**　两个同源求值映射在模 $p$ 处的共同商，其长度度量两个条件的重合。§1.3.1、定义 1.6。
- **核与余核的长度**　余核在固定点处长度为 1，总长度给出点计数；核的宽度给出维数损失。§1.3.1。
- **三角权重（triangular weight）**　区间 $I$ 与其平移的交的长度 $(L-|u|)_+$；其图在 $[-L,L]$ 上为三角形。§1.3.1。
- **频率与平移**　图 $\Gamma_i$ 在第一个因子上的次数；有理情形下频率为任意正实数 $s=e^x$。§1.3.1。
- **相位（phase）**　附在频率上的单位四元数 $\gamma$（复乘情形取圆的正规化子）；Frobenius 步进右乘相位。§1.3.3。
- **混合次数（mixed degree）**　$\int e^{x/2}\gamma P\,d\kappa$，控制两变量的耦合；$P$ 为归一化消失阶数。§1.3.3。
- **宽度（width）**　归一化的维数；极限维数给出 $w_1w_2-r|q|^2$。§1.3.3。

## 三、高度、格与旗（§1.3、第 3–15 章）

- **典范高度与高度配对**　$\langle P,Q\rangle_{\widehat h}=\frac12(\widehat h(P+Q)-\widehat h(P)-\widehat h(Q))$；有理点模挠构成 Mordell–Weil 格。§1.3。
- **算术高度**　子空间 $W$ 的算术高度 $-\deg W=\log\operatorname{covol}_{W_{\mathbb R}}(W\cap\mathbb{Z}^n)$；平面三次曲线中 $W_Q$ 的高度为 $\frac12\log(x^2+y^2+z^2)$。§1.3.2。
- **旗（flag）与旗的高度**　截面空间中按消失阶数滤出的降链；对最终为零的旗累加 $-\deg W_i$ 并除以 $\dim V$。§1.3.2。
- **斜率（slope）**　算术次数除以秩；在辅助变量的二次型表示中等于在实向量上取最小值后取相反数。§1.3.3。
- **Gram 矩阵与独立平移方向**　同时变化两个混合次数测出内积；由二阶矩估计证明 $r$ 个方向独立。§1.3.3。
- **打包定理（packing theorem）**　在挠点上比较平移之和，使多个平移测试同时成立；取自文献 [34, Theorem 4.4]。§1.3.3。
- **厚化与柔化（thickening / softening）**　沿子空间或除子取高阶邻域；用于把零点条件转成斜率估计。§1.3.3。

## 四、BSD 公式与同余数（第 16 章）

- **首项系数与 BSD 公式**　$L(E,s)$ 在 $s=1$ 处的首个非零 Taylor 系数由周期、调节器、Tamagawa 数、挠子群与 $\text{Ш}$ 决定；本文不一般地确定它。§1。
- **同余数（congruent number）与 Tunnell 准则**　整数 $n$ 为同余数当且仅当某两个无穷乘积系数满足特定等式；其必要性由 Coates–Wiles 推出，充分性在秩猜想下由定理 1.3 推出。§1、§16.4。
- **停止规则（stopping rule）**　同时搜索独立点（秩下界）与非零 Taylor 系数（秩上界），由定理 1.1 两界最终相遇，故无需数值验证导数消失。§1、§16.5。

## 五、秩公式的应用（§16）

- **素数幂和（prime-power sum）**　对好素数 $p$ 令 $A(p^j)=p^j+1-\#E(\mathbb{F}_{p^j})$、$b(p^j)=p^{-j/2}A(p^j)$；推论 16.1 给出加权和 $\sum_{p^j<e^T}A(p^j)p^{-j}\log p\,(T-j\log p)$ 的二次主项，其二次系数为 $r_{\mathrm{alg}}/2$。§16.1。
- **符号分量与多重二次扩张（multiquadratic）**　对特征 $\chi:G\to\{\pm1\}$，扭曲 $E^\chi$ 的 Mordell–Weil 秩等于 $L(E^\chi,s)$ 在 $s=1$ 的消失阶；当 $G$ 多重二次时按特征分解（推论 16.3）。§16.2。
- **有理 Tate 模（rational Tate module）**　$V_\ell(S)=(\varprojlim_j S[\ell^j])\otimes_{\mathbb{Z}_\ell}\mathbb{Q}_\ell$；其 $\mathbb{Q}_\ell$-维数即 $\mathbb{Z}_\ell$-余秩（定义 16.4、推论 16.5）。§16.3。
- **同余数的 Tunnell 公式**　Tunnell 的 $L(E_n,1)$ 中心值公式化归为两个计数 $R_8,R_{32}$ 的等式；定理 1.2 给出必要性，定理 1.3 给出充分性（推论 16.7）。§16.4。
- **模挠的基与高度配对计算**　由定理 1.1，非零 $j$ 阶导数给出秩上界、独立的 $j$ 元组给出秩下界；通过区间界定导数、高度配对行列式并枚举陪集代表元，得到计算 Mordell–Weil 群模挠基的终止算法（推论 16.9）。§16.5。

## 六、素数和、速度律与平均（§2）

- **速度律（velocity law）与 Frobenius 递推**　在每个素数 $p$ 处，速度 $U_p$ 在陪集 $t+\ell_p\mathbb{Z}$ 上满足 $U_p(x-\ell_p)+U_p(x+\ell_p)=2\cos\theta_p\,U_p(x)$，其中 $a_p=2\sqrt p\cos\theta_p$；迭代得 $U_p(x-j\ell_p)+U_p(x+j\ell_p)=2\cos(j\theta_p)U_p(x)$。§2.1、定义 2.3、例 2.4。
- **区间、单元格、槽与切点**　主区间 $I=[b_0,b_0+L)$ 划分为长度 $\delta$ 的单元格，每格被切点 $\xi$ 分成两个槽；平移副本 $I'=I-d$（$d=2\log P$）给出匹配槽。素数滞后 $y=j\log p$、步长 $\ell_p=\log p$。§2.1、定义 2.5、图 3。
- **轮廓、布局与裁剪半径**　标量轮廓 $g$、轮廓 $f,g$ 与裁剪半径 $c$ 连同区间、切点构成布局；在平移副本上保持 $b,c$ 不变并将 $f,g$ 除以 $P$。§2.1.2、定义 2.6。
- **布局的得分**　$\mathcal Q=-X/2$，其中 $X$ 为滞后两端的相关和；含 $g$ 的部分称标量部分，其余相关称角部分。§2.1.2、定义 2.7。
- **联合律与成对律（joint law / pair law）**　滤过的得分 $(X,Y)$ 由 $\Pr(X\ge u,Y\ge v)=\dim(F^uV\cap G^vV)/\dim V$ 在上矩形上确定；§2 不假设成对律来自联合律（例 2.2）。§2、定义 2.1。
- **高斯相关性（Gaussian correlation）**　$C_{\psi,\phi}(\vartheta)=\mathbb E[\psi(A)\phi(A\cos\vartheta+D\sin\vartheta)]$；在非零迹素数处无需平均即得，在迹为零时对原点平均后由引理 2.13 给出。§2.3、定义 2.9、引理 2.10。
- **随机原点与奇截断函数**　在满足 $a_p=0$、$\ell_p\le d+L$ 的素数处取独立均匀 $\epsilon_p\in\{0,1\}$，令 $b_0=\sum\epsilon_p\ell_p$；奇截断函数 $[v]_c=\max(-c,\min(c,v))$，切点平均把两端换成同一混合。§2.3–2.4、定义 2.12。
- **标量与高斯和、均值估计**　$\mathcal S(h)$ 为标量和、$\mathcal T_\psi$ 为高斯和；对切点与原点平均后得命题 2.16，结合定理 2.8 的一致下界证明定理 1.2（$2r_{\mathrm{alg}}-r_{\mathrm{alg}}=r_{\mathrm{alg}}$）。§2.4–2.5、定义 2.14、命题 2.16。
