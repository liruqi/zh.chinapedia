---
title: 译本说明
sidebar_position: 0
tags: [AI数学, OpenAI, Tate 猜想, 算术几何, 全译]
---

# 正特征除子的 Tate 猜想（全译本）

本目录是 OpenAI `math` 仓库预印本 **The Tate conjecture for divisors in positive characteristic**（正特征下除子的 Tate 猜想，2026 年 12 月 19 日版）的完整中文翻译，共 14 节正文与参考文献，按原文编号分为 15 页。

## 原文

- 仓库：`openai/math`
- 路径：`preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf`
- 在线：[paper.pdf（GitHub）](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf)
- 规模：79 页（含 11 幅插图、4 处交换图式与参考文献）。

该目录下有 LaTeX 源码 `build/main.tex`（含参考文献）与 `paper.pdf`。本译本由 PDF 抽取文本与 `main.tex` 对照逐节翻译；11 幅插图与 4 处交换图式（式 (6.3)、(7.3)、(11.1) 与 (13.5) 前图）从原 PDF 以 300 dpi 裁出。

## 摘要

我们证明正特征有限生成域上光滑射影簇的除子 Tate 猜想。在有限域上，结论对每个可逆素数整系数成立。由此对整体函数域上所有阿贝尔簇推出完整的 Birch–Swinnerton-Dyer 公式与 Tate–Shafarevich 群的有限性。

## 主要结论

- **主定理（除子 Tate 猜想）**：设 $Y$ 是特征 $p>0$ 的有限生成域 $K$ 上任意维数的光滑射影簇。对每个素数 $\ell\ne p$，除子循环映射
  $c_1\colon\operatorname{Pic}(Y)\otimes_{\mathbb Z}\mathbb Q_\ell\to H^2_{\text{ét}}(Y_{\bar K},\mathbb Q_\ell(1))^{\operatorname{Gal}(\bar K/K)}$
  满射。若 $K$ 有限，则把 $\mathbb Q_\ell$ 换成 $\mathbb Z_\ell$ 后仍满射。
- **定理 1.1（有限域上的曲面）**：设 $S$ 是有限域 $k_0$ 上的光滑射影曲面。对每个在 $k_0$ 中可逆的素数 $\ell$，循环映射 $c_1$ 把 $\operatorname{Pic}(S)\otimes\mathbb Z_\ell$ 满射到几何 Frobenius 不变元上，并且 $-\operatorname{ord}_{s=1}\zeta(S,s)=\rho_S$。
- **定理 1.2（Birch–Swinnerton-Dyer）**：对整体函数域 $K$ 上的每个阿贝尔簇 $A$，群 $\text{Ш}(A/K)$ 有限（包括其特征 $p$ 主成分），$\operatorname{ord}_{s=1}L(A,s)=\operatorname{rk}A(K)$，且首项系数满足 (1.1) 的完整公式。
- **推论 14.1**：对有限生成域上任意光滑射影簇给出除子类的满射性；对纯维数 $d$ 的射影簇，同样结论对一环与相应扭成立。在有限域上除子断言整系数成立。
- **证明架构**：证明使用[算术张量几何](../atg/index.md)的框架。从假想的非代数 Tate 类出发构造高阶 Brauer 类；后者迫使某些截面空间消失，转化为上同调复形微分的秩下降；张量幂把秩下降放大成几乎满维的核；由此得到通信代价过低的交换协议，与通信复杂性下界矛盾。
- **有限域与整系数**：第 1 节给出从曲面到一般维数及整体函数域的约化路线；第 14 节处理有限域上的整系数断言，并给出 Artin–Tate 公式与 Milne 条件 (T) 的讨论。

## 译本约定

1. **分页**：按原文节号分页（§1–§14 加参考文献），侧边栏按 1–15 顺序编号。
2. **公式编号**：保留原文编号，写在行间公式末尾，形如 `$$… \qquad(3.4)$$`；公式按 `main.tex` 逐式核对复原。
3. **图与交换图式**：11 幅插图（图 1.1–1.4、2.1–2.3、3.1、6.1、8.1、9.1）从 `paper.pdf` 高分辨率裁出为 PNG，图题译成中文后放在图下；式 (6.3)、(7.3)、(11.1) 与 (13.5) 前的交换图式用原稿排版图裁出，正文公式仍用 KaTeX 排印。
4. **术语**：有公认中文译名的照用；自创术语保留英文原名，首次出现处给简短中文说明。详见[术语对照表](./glossary.md)。
5. **交叉引用**：页内引用沿用原文节号（「见 4.1 节」），不改为站内链接。
6. **参考文献**：按著录惯例保留原文形式，仅整理抽取打散的换行、重音与链接；MathSciNet 式引用编号与正文一致。

## 与其他页面的关系

本目录属于族 386（Tate 猜想与 Tate–Shafarevich 群，2026 年 12 月 19 日新增四篇）。同族另三篇本目录尚未译出：

- *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb Q$*
- *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*
- *The Riemann hypothesis for elliptic curves over $\mathbb Q$ and their symmetric powers*

本证明依赖 382 族的 [算术张量几何](../atg/index.md) 与 384 族的 [戴德金 ζ 函数的扩展黎曼猜想](../erh/index.md)；族条目见[数论族目录](../catalog-01-number-theory.md)。

## 阅读建议

- 只关心结论：读 §1（主定理、定理 1.1、定理 1.2），再看 §14（有限域上的整系数断言与一环情形）。
- 想理解证明结构：§1.3 给出四步综述；§2 用矩阵秩检测和，§3 在两条曲线交处构造过渡矩阵，§4–§6 处理扭曲丛与截面，§7 构造秩检验的方阵，§8–§11 建立半稳定模型与标架恢复，§12 插值并取整除子系数。
- 想找与站点其他条目的接口：§4 的一致估计用扭曲丛，§6 的 Frobenius 图限制是核心机器，§13 把曲面除子公式接到 Birch–Swinnerton-Dyer 首项系数。

## 声明

本译本是独立的中文翻译，非原作者授权版本；一切数学内容以英文原文为准。译注仅说明复原依据或补充背景，不改变原文论断。若发现误译，请以原文核对。
