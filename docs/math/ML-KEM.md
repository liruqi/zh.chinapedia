---
title: ML-KEM
---

**ML-KEM**（Module-Lattice-Based Key-Encapsulation Mechanism，基于模格的密钥封装机制），原名 **Kyber**，是一个设计为抵抗未来强大量子计算机密码分析攻击的[密钥封装机制](https://en.wikipedia.org/wiki/Key_encapsulation_mechanism)（KEM），于 2024 年标准化。它用于在两个通信方之间建立共享秘密，使传输系统中的 IND-CCA2 攻击者无法解密。该非对称密码系统以[容错学习问题](./容错学习问题.md)的格问题变体作为基本陷门函数。它在 NIST 的后量子密码（PQC）标准竞赛中获胜，随后被标准化为 [FIPS 203](https://en.wikipedia.org/wiki/FIPS_203)。

## 性质

该系统基于**模容错学习问题**（Module-LWE，M-LWE）与[分圆域](./分圆域.md)环。2019 年，从环 LWE 问题到 MLWE 的紧的形式化安全性归约得以建立。与竞争的后量子方法相比，它具有基于格方法的典型优势，例如在运行时间以及密文与密钥材料规模方面。

已定义不同安全级别的变体：**ML-KEM-512**（NIST 安全级别 1）、**ML-KEM-768**（安全级别 3）与 **ML-KEM-1024**（安全级别 5）。在 ML-KEM-768 级别，私钥为 2400 字节、公钥 1184 字节、密文 1088 字节；对 ML-KEM-1024，相应数值为私钥 3168 字节、公钥 1568 字节、密文 1568 字节。

在相应优化的实现下，4 KB 内存足以完成密码操作。对使用 liboqs 的聊天加密场景，用 ML-KEM 替代使用 Curve25519 的极高效但非抗量子 ECDH 密钥交换，运行时间约增加 2.3 倍（范围 1.5–7），能耗估计增加 2.3 倍（1.4–3.1），数据开销约增加 70 倍（48–92）。内部哈希操作占运行时间的大部分，因而可能从相应的硬件加速中大为受益。

## 历史

标准化之前，ML-KEM 以 Kyber 之名闻名。Kyber 源自 Oded Regev 于 2005 年发表的方法，由来自欧洲与北美的开发者开发，他们受雇于各政府大学、研究机构或私营公司，经费来自欧盟委员会、瑞士、荷兰与德国。他们还开发了相关且互补的签名方案 **Dilithium**（后标准化为 ML-DSA），作为其「代数格密码套件」（CRYSTALS）的另一组件。与其他后量子 KEM 方法一样，Kyber 在内部大量使用哈希；在 Kyber 的情形中，使用 [Keccak](https://en.wikipedia.org/wiki/SHA-3)（SHA-3/SHAKE）的变体来生成伪随机数等。

2017 年，该方法提交给美国国家标准与技术研究院（NIST）的公开评选，以选出首个抗量子密码原语标准（NISTPQC）。它是首个被选中标准化的密钥封装机制（也是 NIST 标准化第三轮结束时唯一的一个）。公布该决定的报告的一条脚注指出，它以执行各项专利相关协议为条件，NTRU 是后备选项。2025 年，在标准化的第四轮中，HQC 方案被选为后备标准。

在评选过程的第二阶段，算法的若干参数被调整，公钥压缩被取消。最近 NIST 特别关注了那些对运行时间作掩码实现（以防侧信道攻击，SCA）的运行时间与复杂性代价。

2026 年 11 月有报道称，人工智能公司 Anthropic 开发了一种量子算法，利用模 LWE 的结构改进了攻击模 LWE 方案的渐近复杂性，优于此前已知的最好算法。但这只在参数极大时才是改进；就 ML-KEM 的参数而言，该攻击估计需要超过 $2^{100}$ 次操作，远多于现有最好的密码分析攻击。相关论文的中译见 [formal-math 总览](../ai/math/anthropic/formal-math/lattices-01-quantum-algorithms.md)。

### 演进

Kyber 在 NIST 标准化过程中经历多次变化。第二轮提交（Kyber v2）中改变的特征包括：

- 取消公钥压缩（因 NIST 对安全性证明的意见）；
- 参数 $q$ 从 $7681$ 降为 $3329$；
- 密文压缩参数改变；
- 数论变换（NTT）的定义按 NTRU 的做法改变，以便更快地作多项式乘法；
- 噪声参数降为 $\eta = 2$，以便更快采样噪声；
- 公钥表示改为 NTT 域，以省去 NTT 运算。

第三轮提交进一步调整：修改 Fujisaki–Okamoto 变换（FO 变换）的用法；为级别 1 参数集提高噪声水平并降低密文压缩；改进采样算法。

在 FIPS 203 初始公开草案（IPD）中又作了更多改变：共享秘密密钥长度固定为 256 比特；采用不同的 FO 变换变体；使用 NIST 批准的随机数生成，并移除此前用于防范随机数生成缺陷的操作；显式的输入检查。

自初始公开草案以来的改变包括：在密钥生成中加入域分离；修正 FIPS 203 IPD 中无意造成的索引不匹配。

## 安全性

ML-KEM 的安全性建立在其底层模格问题（M-LWE 与 M-SIS）在量子算法下的困难性之上：若这两个问题在相应参数下没有亚指数算法，则 ML-KEM 的 IND-CCA2 安全性成立。需要强调的是，这类归约只保证「若格问题困难则方案安全」，而近期关于格问题的量子算法进展（包括上述利用模 LWE 结构的算法）只在大参数区间优于已知算法，尚未触及 ML-KEM 的实际参数；这也正是相关论文把「对 ML-KEM 参数不实用」作为明确结论的原因，见[格问题](./格问题.md)与[短整数解问题](./短整数解问题.md)。

## 参见

- [容错学习问题](./容错学习问题.md)
- [短整数解问题](./短整数解问题.md)
- [格问题](./格问题.md)
- [NTRU](./NTRU.md)
- [量子比特](./量子比特.md)

## 延伸阅读

* NIST (2024). *FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard*. U.S. Department of Commerce.
* Avanzi, Roberto; Bos, Joppe; Ducas, Léo; et al. (2021). "CRYSTALS-Kyber: Algorithm Specifications and Supporting Documentation".
* Bos, Joppe; Ducas, Léo; Kiltz, Eike; et al. (2018). "CRYSTALS-Kyber: A CCA-secure module-lattice-based KEM". *IEEE European Symposium on Security and Privacy*: 353–367.
