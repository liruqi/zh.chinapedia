---
title: Anthropic 数学成果（2025.12–2026.12）
sidebar_position: 1
tags: [AI数学, Anthropic, Claude, Lean]
---

# Anthropic 数学成果（2025.12–2026.12）

近一年来，Anthropic 在数学领域形成了鲜明的技术特色：围绕 **Claude** 系列内部研究模型，一方面由专业数学家（如 Levent Alpöge）引导进行深度定理发现，另一方面依托多智能体框架与 **Lean 4** 证明助手推进大规模、零 `sorry` 占位符的端到端机器形式化。

## 近一年成果总表

| 时间 | 成果 / 事件 | 核心结论与方法 | 核验状态 | 论文 / 代码 / 站内链接 |
| --- | --- | --- | --- | --- |
| 2026-07-19 | **雅可比猜想三维反例** | Anthropic 数学家 Levent Alpöge 与 Akhil Mathew 借助内部模型（Claude Fable）给出三维显式多项式映射，否证 1939 年提出的雅可比猜想 | 公开反例构造并引发数学界关注 | 报道分析：[The Conversation](https://theconversation.com/hello-there-the-jacobian-conjecture-is-false-thanx-why-a-tiny-social-media-post-has-mathematicians-rethinking-ai-283883) |
| 2026-08-10 | **黎曼 $\zeta$ 函数临界线零点比例下界提升** | Jarred Sumner 驱动未发布“研究版 Claude”（60 个智能体、650 个想法、3100 万词元），将[黎曼 $\zeta$ 函数](../../../math/黎曼ζ函数.md)临界线零点比例下界从 41.6% 提升至 67.2% | Anthropic 官方披露实验记录 | 官方研究文章：[anthropic.com/research/riemann-zeta](https://www.anthropic.com/research/riemann-zeta) |
| 2026-09-04 | **费马大定理全 Lean 4 形式化** | 借助与哥伦比亚大学研究者合作的 *Prove2Me* 平台及多智能体 Claude，11 天内生成约 1300 万行 Lean 4 代码、证明约 29,511 个中间定理，完整形式化怀尔斯–泰勒证明 | 在 Lean 4.33.1 / Mathlib v4.33.0 下通过编译，零 `sorry`，仅依赖标准公理 | 代码仓库：[anthropics/fermats-last-theorem](https://github.com/anthropics/fermats-last-theorem)；站内：[费马大定理](../../../math/费马大定理.md) |
| 2026-11-20 ~ 11-25 | **黎曼猜想与广义黎曼猜想（GRH）形式化证明** | Levent Alpöge 借助内部 Claude 构造出古典[黎曼猜想](../../../math/黎曼猜想.md)及狄利克雷 $L$ 函数[广义黎曼猜想](../../../math/广义黎曼猜想.md)的形式化证明（初版约 1700 万行 Lean 代码）；随后 Luke Sernau 推出 30 万行可读版与 7.6 万行紧凑版 | 11 月 21 日获 Lean FRO 与 Mathlib 计划官方确认；Andrew Sutherland 与 Michael Rubinstein 完成独立沙箱与“偏执模式”核验 | 站内详述：[阿尔波格对黎曼猜想的证明](../../../math/阿尔波格对黎曼猜想的证明.md)；说明文稿：[alpo.ge/remark.pdf](https://alpo.ge/remark.pdf)；精简源码：[lsernau/grh-lean](https://github.com/lsernau/grh-lean)；社区重构：[leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) |

## 延伸核验与解读资源（黎曼猜想 / GRH）

* Lean 社区核验公告：[Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
* Andrew Sutherland 核验文件：[math.mit.edu/~drew/grh/](https://math.mit.edu/~drew/grh/) 与缩短版 [math.mit.edu/~drew/shortgrh/](https://math.mit.edu/~drew/shortgrh/)
* Michael Rubinstein 核验看板与证明纲要：[mrubinst.github.io/grh-lean-verification/](https://mrubinst.github.io/grh-lean-verification/) / [alpoge_claude_grh](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
* 外部基准测试：Claude 系列模型（如 Claude Fable 5 / Opus 等）在 Epoch AI 的研究级基准 FrontierMath 与国际数学奥林匹克（IMO）风格的自主代理测试中亦居前列；2026 年底 Anthropic 同时针对密码学相关高阶数学推理增设了安全护栏限制。

## 形式化数学仓库的论文译本

Anthropic 另有一个公开仓库 [anthropics/formal-math](https://github.com/anthropics/formal-math)，收录六个 Lean 4 工程；其中四个附带 Claude 撰写的原始论文（`eth`、`vp-vnp`、`isp-hilbert-spaces` 与 `lattices` 下的四篇），共七篇已全文译出并归入[形式化数学仓库 formal-math](./formal-math/index.md)：

* [不变子空间问题的反例（$\ell^2$ 上）](./formal-math/isp-hilbert-spaces.md)
* [3-SAT 的 $2^{o(n)}$ 时间算法（否证 ETH）](./formal-math/eth.md)
* [任意域上 $VP \ne VNP$](./formal-math/vp-vnp.md)
* [整数格与模格上的银河级拟多项式量子算法](./formal-math/lattices-01-quantum-algorithms.md)
* [近似 search SVP 归约到 SIS、SIVP，量子归约到 LWE 与 GapSVP](./formal-math/lattices-02-search-svp-sis-lwe.md)
* [对偶攻击的逆命题，以及小噪声率下 SIVP 与 LWE 的量子等价](./formal-math/lattices-03-dual-attack-converse.md)
* [由 $\tilde O(n)$ 内 GapSVP 出发的公钥加密（经典归约）](./formal-math/lattices-04-pke-from-gapsvp.md)

## 后续分篇规划

随更多可读化分析与后续论文发表，可按需从本总览拆分为独立词条：

* `jacobian-conjecture.md`
* `fermat-last-theorem-lean.md`
* `riemann-hypothesis-lean.md`（侧重 AI 协作与 Lean 工程重构视角，数学细节互链 `docs/math/阿尔波格对黎曼猜想的证明.md`）
