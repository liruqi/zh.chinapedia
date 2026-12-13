---
title: Kuperberg 筛
---

**Kuperberg 筛**（英语：Kuperberg's sieve）是求解**二面体隐藏子群问题**（dihedral hidden subgroup problem，DHSP）的量子算法，由 Kuperberg 于 2003 年给出。它把隐藏子群从二面体群中恢复出来的代价降到群阶的**亚指数**量级，即 $2^{O(\sqrt{\log N})}$，同时是格上若干归约链的终点：从格问题到[容错学习问题](./容错学习问题.md)，再到二面体陪集问题，最后落到这个算法上。

## 问题

设 $N$ 为正整数，二面体群

$$
D_N \;=\; \Z_N \rtimes \Z_2 \;=\; \left\{ (a, b) : a \in \Z_N,\ b \in \{0,1\} \right\},
$$

乘法为 $(a,b)(a',b') = (a + (-1)^b a',\, b + b')$。要恢复的隐藏子群有两类：

- **反射型**：$H = \{(0,0), (x,1)\}$，对某个 $x \in \Z_N$；
- **平凡型**：$H = \{(0,0)\}$，或 $N$ 为偶数时的 $\{(0,0),(N/2,1)\}$ 型小群。

给定一个黑箱 $f : D_N \to S$（$S$ 为某有限集），它在 $H$ 的陪集上取常值、在不同陪集上取不同值，目标是确定 $H$，等价于在反射型情形求出 $x$。

量子算法拿到的态是陪集态：对 $H = \{(0,0),(x,1)\}$，它形如

$$
\frac{1}{\sqrt2}\big(\lvert 0\rangle + \lvert x\rangle\big),
$$

$H$ 的两种元素对应两个分支。问题于是化为：给定若干个这样的「二面体陪集态」，求 $x$。这与 [Simon 问题](https://en.wikipedia.org/wiki/Simon%27s_problem) 只差一点：Simon 的隐藏子群活在 $(\Z_2)^n$ 中，用傅里叶变换一次就能解出；而这里的隐藏子群活在 $\Z_N$ 中，傅里叶变换后的相位携带 $x$ 的信息，但每次测量的信息量随 $N$ 增大而迅速变少。

## 算法思想

Kuperberg 的观察是：二面体群的第 $m$ 层傅里叶采样给出一个形如

$$
\sum_{j=0}^{2^{m}-1} e^{2\pi i j x / 2^{m}}\,\lvert j\rangle
$$

的态，即「以未知的 $x$ 为频率的 $\Z_{2^m}$ 上的平面波」。若有两个同频率的这样的态，一个在 $\Z_{2^m}$ 上、一个在 $\Z_{2^{m-1}}$ 上，就可以把它们**合并**：在适当的意义上做傅里叶变换与测量，得到一个新的、频率仍为 $x$ 的态，但其支撑群从 $\Z_{2^m}$ 降到 $\Z_{2^{m-1}}$。

每一步合并都要丢弃一比特关于 $x$ 的信息，因此单次合并有 $1/2$ 的失败概率；但可以并行准备大量态，用筛法式的批量合并摊掉失败。层数从 $m = \log N$ 降到 $1$ 时，$x$ 的所有比特被逐位确定。关键在于每层的代价：把 $2^m$ 个态两两合并需要 $2^m$ 次操作，而层数只有 $\log N$，总量在 $\exp(O(\sqrt{\log N}))$ 量级——因为真正昂贵的只有少数底层，上层可以靠筛选快速减半。

原始算法的空间开销与时间同阶。Regev 随后用排序与快速傅里叶变换代替逐对合并，把空间降到多项式：把全部态按某个可计算的指标排序，同指标的态批量合并，从而在不存储指数多中间态的情况下完成同样的筛选。

## 复杂性与边界

- 时间与空间的原始界：$\exp\big(O(\sqrt{\log N})\big)$。
- Regev 版本：时间同阶，空间为 $\mathrm{poly}(\log N)$。
- 已知下界：在标准假设下，该问题没有多项式时间的量子算法，否则若干格问题会随之破解。
- 与 Simon 问题的对比说明了难度的来源：$\Z_2^n$ 的傅里叶变换把隐藏子群完全暴露，而 $\Z_N$ 的傅里叶变换只暴露一个频率，需要 $N$ 个态才能凑出足够的信息，筛法正是把「需要 $N$ 个」压到「亚指数个」的手段。

这一复杂度此后长期未被改进到多项式，也没有被证明是最优；在「格问题是否量子可解」的问题上，它标志着当前技术能达到的边界。

## 在格密码中的位置

Kuperberg 筛之所以出现在格密码文献里，是因为存在一条从格问题通向二面体陪集问题的归约链。Regev 的归约把某些格问题（如带唯一最短向量的情形）化为 DHSP；LWE 的某些参数下也有到「外推二面体陪集问题」的归约。归约给出的态数通常是多项式个，而 Kuperberg 筛需要亚指数个态，这一数量差距正是当前格密码仍被认为后量子安全的依据之一。

在格算法一侧，筛法式的「合并态」技巧被移植到别的隐藏子群问题上：对幂零群、对 $\Z_{2^k}$ 上的隐藏平移，把态按线性代数批量合并的算法（如「Simon 遇 Kuperberg」型算法）都沿用了同一思路。近期关于格同构问题的量子算法中，从类状态提取隐藏子群生成元所用的「子群态转换」，其原型也被明确描述为 Kuperberg 筛中态合并的类比。

## 参考文献

- Kuperberg, Greg (2005). "A subexponential-time quantum algorithm for the dihedral hidden subgroup problem". *SIAM Journal on Computing* 35(1): 170–188.
- Regev, Oded (2004). "A subexponential time algorithm for the dihedral hidden subgroup problem with polynomial space". *Quantum Information and Computation* 4(4): 258–264.
- Childs, Andrew, and van Dam, Wim (2007). "Quantum algorithms for algebraic problems". *Reviews of Modern Physics* 82: 1–52.
- Imran, Muhammad, and Ivanyos, Gábor (2024). "Efficient quantum algorithms for some nonabelian group testing problems". 预印本.
