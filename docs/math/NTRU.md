---
title: NTRU
---

**NTRU** 是一个使用[基于格的密码学](https://en.wikipedia.org/wiki/Lattice-based_cryptography)来加密与解密数据的开源公钥密码系统。它由两个算法组成：用于加密的 **NTRUEncrypt** 与用于数字签名的 **NTRUSign**。与其他流行的公钥密码系统不同，它能抵抗使用 [Shor 算法](https://en.wikipedia.org/wiki/Shor%27s_algorithm)的攻击。NTRUEncrypt 曾受专利保护，但于 2017 年进入公有领域；NTRUSign 受专利保护，但 GPL 下的软件可以使用。

## 历史

该系统最初的版本称为 NTRU，由数学家 Jeffrey Hoffstein、Jill Pipher 与 Joseph H. Silverman 于 1996 年开发。同年，NTRU 的开发者与 Daniel Lieman 一起创办了 NTRU Cryptosystems 公司，并获得该密码系统的专利。「NTRU」这一名称是为公司所选、随后也用于该系统，最初源自谐音「Number Theorists 'R' Us」（数论学家在我们这儿），或解作「Number Theory Research Unit」（数论研究组）。2009 年，公司被软件安全公司 Security Innovation 收购。2013 年，Damien Stehlé 与 Ron Steinfeld 构造了 NTRU 的可证明安全版本，正由欧盟委员会资助的后量子密码研究组研究。

2016 年 5 月，Daniel Bernstein、Chitchanok Chuengsatiansup、Tanja Lange 与 Christine van Vredendaal 发布了 **NTRU Prime**，通过消除他们认为令人担忧的代数结构，增加了对 NTRU 潜在攻击的防御。然而经过二十多年的审视，至今尚未找到利用原版 NTRU 代数结构的具体攻击途径。

NTRU 成为 NIST 后量子密码标准化项目第三轮的决选者，NTRU Prime 则成为候补方案。

## 性能

在同等密码强度下，NTRU 执行昂贵的私钥操作远快于 RSA。RSA 私钥操作的时间随密钥规模的三次方增长，而 NTRU 操作的时间随其二次方增长。

2010 年，鲁汶大学电子工程系指出：「使用现代 GTX280 GPU，在 256 比特安全级别下可达每秒 20 万次加密的吞吐量。与对称密码相比（这不是很常见的比较），这仅比近期的 AES 实现慢约 20 倍。」

## 对量子计算攻击的抵抗

与 RSA 和椭圆曲线密码不同，NTRU 尚不知道会被量子计算机攻破。美国国家标准与技术研究院在 2009 年的一份综述中写道：「对于公钥加密与签名，都存在不会受 Shor 算法影响的可行替代方案」，并且「在已开发的各种基于格的密码方案中，NTRU 系列密码算法似乎是最实用的」。欧盟的 PQCRYPTO 项目（Horizon 2020 ICT-645622）正在评估 Stehlé–Steinfeld 的可证明安全版本 NTRU（而非原版 NTRU 算法本身）作为潜在的欧洲标准；不过 Stehlé–Steinfeld 版本「比原方案效率低得多」。

这一评价与近年格密码研究的图景一致：NTRU 的安全性可归结为特定结构化格上的最短向量问题，其结构与[格问题](./格问题.md)中的模格问题密切相关，因而对格问题的算法进展（包括量子算法）敏感，见[ML-KEM](./ML-KEM.md)。

## 标准化

2008 年发布的 [IEEE Std 1363.1](https://en.wikipedia.org/wiki/IEEE_1363) 标准规定了基于格的公钥密码，特别是 NTRUEncrypt。X9.98 标准把基于格的公钥密码（特别是 NTRUEncrypt）纳入金融服务业 X9 标准系列。欧盟委员会的 PQCRYPTO 项目正在考虑把 Stehlé–Steinfeld 的可证明安全版本 NTRU 标准化。

在 NIST 的后量子标准化中，NTRU 在第三轮成为决选者，但最终密钥封装机制的标准化名额给了 [ML-KEM](./ML-KEM.md)（原 Kyber）；NTRU 曾作为后备选项被提及。

## 实现

最初 NTRU 只以专有的付费库形式提供，开源作者曾受到法律行动的威胁。直到 2011 年才出现首个开源实现；2013 年，Security Innovation 豁免开源项目获取专利许可的要求，并以 GPL v2 发布了 NTRU 的参考实现。

实现情况：

- OpenSSH 自 2022 年 8 月起（版本 9.0）默认使用 NTRU Prime 与 X25519 ECDH 密钥交换的组合；
- 采用 GPL 许可的参考实现；
- 若干第三方库（如 liboqs）提供 NTRU 与 NTRU Prime 的实现。

## 参见

- [ML-KEM](./ML-KEM.md)
- [格问题](./格问题.md)
- [容错学习问题](./容错学习问题.md)
- [短整数解问题](./短整数解问题.md)
- [格子](./格子.md)

## 延伸阅读

* Hoffstein, Jeffrey; Pipher, Jill; Silverman, Joseph H. (1998). "NTRU: A ring-based public key cryptosystem". *Algorithmic Number Theory (ANTS III)*: 267–288.
* Bernstein, Daniel J.; Chuengsatiansup, Chitchanok; Lange, Tanja; van Vredendaal, Christine (2017). "NTRU Prime: reducing attack surface at low cost". *Selected Areas in Cryptography*: 235–260.
* Stehlé, Damien; Steinfeld, Ron (2013). "Making NTRUEncrypt and NTRUSign as secure as standard worst-case problems over ideal lattices". *EUROCRYPT 2013*.
