---
title: 译本说明
sidebar_position: 0
tags: [AI数学, OpenAI, BSD 秩猜想, 算术几何, 分章翻译]
---

# $\mathbb{Q}$ 上椭圆曲线的 Birch–Swinnerton-Dyer 猜想（分章译本）

原文 *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$*（OpenAI，2026-12-19，族 386），原稿 896 页、16 章、68 条参考文献。本译本**按章推进**：每译完一章即补入本站，并在本页更新进度。

## 已完成章节

- [第 1 章　引言](01-introduction.md)：Euler 乘积、低秩情形的已知结果，以及证明概览——秩猜想、定理 1.1–1.3、例 1.4–1.5、定义 1.6、图 1–2。
- [第 2 章　解析秩作为素数和的极限](02-analytic-rank-as-limit-of-prime-sums.md)：速度律与 Frobenius 递推、区间与布局、得分的一致下界（定理 2.8）、切点与原点平均、证明定理 1.2；图 3。
- [第 3 章　高度变化的两个估计](03-two-estimates-for-the-change-in-height.md)：行与列的估计（命题 3.1）、挠点网格上的转移矩阵与射流、分点域上的均匀性、素数二处的贡献、旗上的矩阵运算、公共区间上的统一次数界（定理 3.40、定理 3.75、定理 3.80、定理 3.82）、截面值之间的同余。
- [第 4 章　典范高度与旗的平移](04-the-canonical-height-and-translation-of-flags.md)：标记、剪切与旁观者，主槽与锚旗的返回（定义 4.5–4.6），插值能量与稀疏求值（定理 4.25），高斯旗与协方差的变化（定理 4.45），整数标架（定理 4.63），平移下的旗位移（定理 4.74–4.75），局部商上极小值的保持（定理 4.101），提升网格上的晶体插值（定理 4.113），厚交上的乘子界（定理 4.118），Frobenius 剪切对距离的影响（定理 4.121）。
- [第 5 章　截面公共空间上的平移旗](05-translated-flags-on-a-common-space-of-sections.md)：随宽度变化的滤过与公共商（引理 5.3），临界代表、箭头的特化与由高切点决定的低格（定义 5.2–5.9），远端池上的转移（命题 5.12），提升的代价（命题 5.14），惩罚位移的 Moreau 包络（命题 5.16），谱检验的幂与变分判据（定理 5.18），水平插入的数据（定义 5.19），截面束给出的高度界（命题 5.20），插入数据的选择（命题 5.21）与在同一截面空间上实现所有平移（定理 4.16 的证明）。
- [第 6 章　在一个素数处比较平移旗](06-comparing-translated-flags-at-a-prime.md)：小 Frobenius 角度的辅助素数（定理 6.2），深切点、普通槽与薄槽，寄存器与扇区、匹配频带上的公共矩形分级（定义 6.5–6.7），局部运动与从远端频率的转移（定理 6.8、命题 6.10），打包平移、粗化标记、数字商上的相消与规范变换（定义 6.9–6.16），初始切点的精确相容性（命题 6.17），与素数无关的插值与跨素数的旗选择（定义 6.18–6.25），可达旗、图检验、系数掩码、朴素码与得分阶梯（定义 6.26–6.32），低频带上的特化、极限旗空间、平坦族、联合速度律与均匀层拼接（定义 6.35–6.48），截断速度与排序更新（定义 6.51–6.55），壳弧上的长条、积切点与层（定义 6.56–6.60），以及公共商上的 Frobenius 递推（命题 6.39、推论 6.44）。
- [第 7 章　Mordell–Weil 秩的上界](07-the-upper-bound-for-the-mordell-weil-rank.md)：比较截面旗上的局部滤过、惩罚高度、全局带与锚，远端素数处的特化（馈入、命中、结点），配对与校正次数、平衡对（定义 7.1–7.6），特化到公共商（命题 7.7），松弛高度与校准（定义 7.8、命题 7.9），公共插入、均匀偏移的惩罚与插值定理（定义 7.10–7.11、定理 7.12、引理 7.13），旗的定向距离、阈值扫描、全局响应与重采样、擦除（定义 7.14–7.23），极限旗与松弛高度、Moreau 包络与标定（定义 7.24–7.31、推论 7.32），点矩阵插入与点插入定理（定义 7.28、定理 7.29），标量除子界、邻近步、Freyd 范畴与心部、扭曲与约化、分点包与插值记录（定义 7.33–7.45），距离的一阶变分、有界交换、匹配数字矩形、稳定性判据与公共商替换（定义 7.46–7.53、命题 7.51–7.52）；图 5–6。
- [第 16 章　秩公式的应用](16-applications-of-the-rank-formula.md)：素数幂和、二次扭曲与符号分量、Selmer 余秩、同余数的 Tunnell 检验，以及 Mordell–Weil 群的计算（推论 16.9 的终止算法）。

## 待译章节

第 8–15 章尚待翻译；各章标题与中译名见下表。

| 章 | 英文原题 | 中译题名 |
|---|---|---|
| 8 | The order of vanishing in a count of sections | 截面计数中的消失阶数 |
| 9 | Recovering degrees by varying the vanishing conditions | 通过改变消失条件恢复次数 |
| 10 | Counting independent translations on an auxiliary elliptic curve | 在辅助椭圆曲线上计数独立平移 |
| 11 | Translation of vanishing conditions on the elliptic curve | 椭圆曲线上消失条件的平移 |
| 12 | A basis compatible with Frobenius | 与 Frobenius 相容的基 |
| 13 | The cost of translating several variables together | 同时平移多个变量的代价 |
| 14 | Local conditions for recovering a point | 恢复一个点的局部条件 |
| 15 | Construction of independent rational points | 独立有理点的构造 |

## 主定理

**定理 1.1（Birch–Swinnerton-Dyer 秩猜想）**　对每条 $\mathbb{Q}$ 上的椭圆曲线 $E$，有
$$
\operatorname{rank} E(\mathbb{Q})=\operatorname{ord}_{s=1}L(E,s).
$$

证明分成两个独立的不等式：

- **定理 1.2（由点得消失）**　若 $E(\mathbb{Q})$ 含 $m$ 个模挠独立的有理点，则 $L(E,s)$ 的 Taylor 展开中 $c_0=\cdots=c_{m-1}=0$，故代数秩不超过解析秩。
- **定理 1.3（由消失得点）**　若 $c_0=\cdots=c_{m-1}=0$，则 $E(\mathbb{Q})$ 含 $m$ 个模挠独立的有理点，故解析秩不超过代数秩。

各章分工：第 2–7 章证明定理 1.2（第一部分：从有理点到中心消失）；第 8–15 章证明定理 1.3（第二部分：从中心零点到有理点）；第 16 章给出秩公式的应用。

## 记号与阅读提示

- $r_{\mathrm{alg}}$ 为代数秩，$r_{\mathrm{an}}=\operatorname{ord}_{s=1}L(E,s)$ 为解析秩；$\text{Ш}(E/\mathbb{Q})$ 为 Tate–Shafarevich 群；$s_\ell$ 为完整 $\ell^\infty$-Selmer 群的 $\mathbb{Z}_\ell$-余秩。
- 引用编号 $[n]$ 对应原稿参考文献序号；随参考文献表译出后可在该页查询。文中保留原稿的英文人名、定理名与引用说明。
- 术语对照见[术语表](glossary.md)。族 386 中另一篇已出全译的手稿见 [Tate 猜想译本](../tate/index.md)。
- 译文按原稿小节编号（如 1.3.1、16.2）与定理、例、定义编号逐一对应；公式、图号与交叉引用保持原编号。
