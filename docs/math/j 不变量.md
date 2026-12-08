---
title: j 不变量
---

在[数学](./数学.md)中，**$j$ 不变量**（英语：$j$-invariant，或 **$j$ 函数**）是[特殊线性群](https://en.wikipedia.org/wiki/Special_linear_group) $\operatorname{SL}(2,\mathbf{Z})$ 的权零[模函数](https://en.wikipedia.org/wiki/Modular_function)，定义在[复数](./复数（数学）.md)的[上半平面](https://en.wikipedia.org/wiki/Upper_half-plane)上。它是唯一在[尖点](https://en.wikipedia.org/wiki/Cusp_%28singularity%29)附近除一个单极点外[全纯](./全纯函数.md)的这类函数，并满足

$$j(e^{2\pi i/3})=0,\qquad j(i)=1728=12^3.$$

$j$ 的[有理函数](https://en.wikipedia.org/wiki/Rational_function)都是模函数，而且事实上给出全部权零模函数。历史上，$j$ 不变量是作为 $\mathbf{C}$ 上[椭圆曲线](https://en.wikipedia.org/wiki/Elliptic_curve)的参数化而被研究的，但它也与[魔群](https://en.wikipedia.org/wiki/Monster_group)的对称性有出人意料的联系（这一联系称为[魔群月光](https://en.wikipedia.org/wiki/Monstrous_moonshine)）。

## 定义

$j$ 不变量可定义为上半平面 $\mathcal{H}=\{\tau\in\mathbf{C}\mid\operatorname{Im}(\tau)>0\}$ 上的函数

$$j(\tau)=1728\frac{g_2(\tau)^3}{\Delta(\tau)}=1728\frac{g_2(\tau)^3}{g_2(\tau)^3-27g_3(\tau)^2}=1728\frac{g_2(\tau)^3}{(2\pi)^{12}\eta(\tau)^{24}},$$

第三个定义表明 $j(\tau)$ 可表为一个立方（因为 $1728=12^3$）。由于实轴处存在[自然边界](https://en.wikipedia.org/wiki/Natural_boundary)，该函数不能解析延拓到上半平面之外。

此处出现的函数是[模判别式](https://en.wikipedia.org/wiki/Modular_discriminant) $\Delta(\tau)=g_2(\tau)^3-27g_3(\tau)^2=(2\pi)^{12}\eta(\tau)^{24}$、[戴德金 η 函数](https://en.wikipedia.org/wiki/Dedekind_eta_function) $\eta(\tau)$，以及模不变量

$$g_2(\tau)=60G_4(\tau)=60\sum_{(m,n)\ne(0,0)}(m+n\tau)^{-4},$$

$$g_3(\tau)=140G_6(\tau)=140\sum_{(m,n)\ne(0,0)}(m+n\tau)^{-6},$$

其中 $G_4$、$G_6$ 是[傅里叶级数](https://en.wikipedia.org/wiki/Eisenstein_series#Fourier_series)

$$G_4(\tau)=\frac{\pi^4}{45}E_4(\tau),\qquad G_6(\tau)=\frac{2\pi^6}{945}E_6(\tau),$$

而 $E_4$、$E_6$ 是[艾森斯坦级数](https://en.wikipedia.org/wiki/Eisenstein_series#Identities_involving_Eisenstein_series)

$$E_4(\tau)=1+240\sum_{n=1}^\infty\frac{n^3q^n}{1-q^n},\qquad E_6(\tau)=1-504\sum_{n=1}^\infty\frac{n^5q^n}{1-q^n},$$

且 $q=e^{2\pi i\tau}$（[nome](https://en.wikipedia.org/wiki/Nome_%28mathematics%29) 的平方）。于是 $j$ 不变量可直接用艾森斯坦级数表为

$$j(\tau)=1728\frac{E_4(\tau)^3}{E_4(\tau)^3-E_6(\tau)^2},$$

除 $1728$ 之外没有别的数值因子。这也给出模判别式的第三种定义：

$$\Delta(\tau)=(2\pi)^{12}\frac{E_4(\tau)^3-E_6(\tau)^2}{1728}.$$

例如取 $\tau=2i$，则戴德金 η 函数有精确值

$$\eta(2i)=\frac{\Gamma\left(\tfrac14\right)}{2^{11/8}\pi^{3/4}},$$

由此得到的[超越数](https://en.wikipedia.org/wiki/Transcendental_number)为

$$g_2(2i)=\frac{11\,\Gamma\left(\tfrac14\right)^8}{2^8\pi^2},\qquad g_3(2i)=\frac{7\,\Gamma\left(\tfrac14\right)^{12}}{2^{12}\pi^3},$$

但 $j(2i)$ 却是[代数数](https://en.wikipedia.org/wiki/Algebraic_number)（事实上是[整数](https://en.wikipedia.org/wiki/Integer)）：

$$j(2i)=1728\frac{g_2(2i)^3}{g_2(2i)^3-27g_3(2i)^2}=66^3.$$

一般而言，这可这样理解：每个 $\tau$ 代表一个椭圆曲线的同构类。$\mathbf{C}$ 上每个椭圆曲线 $E$ 都是[复环面](https://en.wikipedia.org/wiki/Complex_torus)，因而可与一个秩 $2$ 的格（即 $\mathbf{C}$ 的二维格）等同。该格可被旋转与伸缩（这些运算保持同构类），从而由 $1$ 与 $\tau\in\mathcal{H}$ 生成。这个格对应于椭圆曲线 $y^2=4x^3-g_2(\tau)x-g_3(\tau)$（见[魏尔斯特拉斯椭圆函数](https://en.wikipedia.org/wiki/Weierstrass%27s_elliptic_functions#General_theory)）。

注意 $j$ 在 $\mathcal{H}$ 上处处有定义，因为模判别式非零——这是由于相应的三次多项式有不同的根。

## 基本区域

可以证明 $\Delta$ 是权为十二的[模形式](https://en.wikipedia.org/wiki/Modular_form)，$g_2$ 是权为四的模形式，故其三次幂的权也是十二。于是二者之商（从而 $j$）是权零的模函数，特别地是在 $\operatorname{SL}(2,\mathbf{Z})$ 作用下不变的[全纯函数](./全纯函数.md) $\mathcal{H}\to\mathbf{C}$。对其中心 $\{\pm I\}$ 作商即得[模群](./模群.md)，后者可等同于[射影特殊线性群](https://en.wikipedia.org/wiki/Projective_linear_group) $\operatorname{PSL}(2,\mathbf{Z})$。

通过适当选取该群中的变换

$$\tau\mapsto\frac{a\tau+b}{c\tau+d},\qquad ad-bc=1,$$

可把 $\tau$ 约化为给出同一 $j$ 值、且落在 $j$ 的[基本区域](https://en.wikipedia.org/wiki/Fundamental_domain)内的值。该区域由满足下列条件的 $\tau$ 构成：

$$|\tau|\ge1,\qquad-\tfrac12<\operatorname{Re}(\tau)\le\tfrac12,\qquad-\tfrac12<\operatorname{Re}(\tau)<0\Rightarrow|\tau|>1.$$

$j(\tau)$ 限制在该区域上时仍恰好一次取到[复数](./复数（数学）.md) $\mathbf{C}$ 中的每个值。换言之，对 $\mathbf{C}$ 中每个 $c$，存在唯一的 $\tau$ 在基本区域内使 $c=j(\tau)$：$j$ 把基本区域映满整个复平面。

此外，两个值 $\tau,\tau'\in\mathcal{H}$ 给出同一条椭圆曲线，当且仅当存在 $T\in\operatorname{PSL}(2,\mathbf{Z})$ 使 $\tau=T(\tau')$。这意味着 $j$ 给出从 $\mathbf{C}$ 上椭圆曲线之集到复平面的[双射](https://en.wikipedia.org/wiki/Bijection)。

作为[黎曼面](./黎曼球面.md)，基本区域的亏格为 $0$，每个（一级）模函数都是 $j$ 的有理函数；反之 $j$ 的每个有理函数都是模函数。换言之，模函数域就是 $\mathbf{C}(j)$。

## 类域论与 $j$

$j$ 不变量有许多值得注意的性质：

- 若 $\tau$ 是上半平面中使相应椭圆曲线具有[复乘](https://en.wikipedia.org/wiki/Complex_multiplication)的点（即 $\tau$ 是虚[二次域](https://en.wikipedia.org/wiki/Quadratic_field)中虚部为正的元素，从而 $j$ 有定义），则 $j(\tau)$ 是[代数整数](https://en.wikipedia.org/wiki/Algebraic_integer)。这些特殊值称为[奇异模](https://en.wikipedia.org/wiki/Singular_moduli)。
- [域扩张](https://en.wikipedia.org/wiki/Field_extension) $\mathbf{Q}(j(\tau),\tau)/\mathbf{Q}(\tau)$ 是阿贝尔扩张，即其[伽罗瓦群](./伽罗瓦群.md)是阿贝尔群。
- 设 $\Lambda$ 是 $\mathbf{C}$ 中由 $\{1,\tau\}$ 生成的格。容易看出，$\mathbf{Q}(\tau)$ 中在乘法下保持 $\Lambda$ 不变的全部元素构成一个有单位元的环，称为一个[序](https://en.wikipedia.org/wiki/Order_%28ring_theory%29)。以 $\{1,\tau'\}$ 为生成元、与同一序相关联的其它格，定义了 $j(\tau)$ 在 $\mathbf{Q}(\tau)$ 上的[代数共轭](https://en.wikipedia.org/wiki/Conjugate_element_%28field_theory%29) $j(\tau')$。按包含关系排序，$\mathbf{Q}(\tau)$ 中唯一的极大序就是 $\mathbf{Q}(\tau)$ 的代数整数环；以它为关联序的 $\tau$ 值给出 $\mathbf{Q}(\tau)$ 的[非分歧扩张](https://en.wikipedia.org/wiki/Unramified_extension)。

这些经典结果是复乘理论的起点。

## 超越性

1937 年，[施奈德](https://en.wikipedia.org/wiki/Theodor_Schneider)证明了上述结果：若 $\tau$ 是上半平面中的二次[无理数](https://en.wikipedia.org/wiki/Irrational_number)，则 $j(\tau)$ 是代数整数。此外他还证明：若 $\tau$ 是代数数但非虚二次，则 $j(\tau)$ 是超越数。

$j$ 函数还有许多其它超越性性质。[马勒](https://en.wikipedia.org/wiki/Kurt_Mahler)曾猜想一个特定的超越性结果，常称**马勒猜想**，它已作为涅斯捷连科（Yu. V. Nesterenko）与菲利蓬（Patrice Philippon）1990 年代结果的推论被证明。马勒猜想（今已证明）断言：若 $\tau$ 在上半平面，则 $e^{2\pi i\tau}$ 与 $j(\tau)$ 绝不可能同时为代数数。如今已知更强的结果：例如若 $e^{2\pi i\tau}$ 为代数数，则下列三个数代数无关，从而其中至少两个是超越数：

$$j(\tau),\quad\frac{j'(\tau)}{\pi},\quad\frac{j''(\tau)}{\pi^2}.$$

## $q$ 展开与月光

$j$ 的若干值得注意的性质与其 [$q$ 展开](https://en.wikipedia.org/wiki/Q-expansion)（[傅里叶级数](https://en.wikipedia.org/wiki/Fourier_series)展开）有关；把它写成关于 $q=e^{2\pi i\tau}$ 的[洛朗级数](./洛朗级数.md)，开头几项为

$$j(\tau)=q^{-1}+744+196884q+21493760q^2+864299970q^3+20245856256q^4+\cdots.$$

注意 $j$ 在尖点处有[单极点](https://en.wikipedia.org/wiki/Simple_pole)，故其 $q$ 展开中没有低于 $q^{-1}$ 的项。

所有傅里叶系数都是整数，由此产生若干[近似整数](https://en.wikipedia.org/wiki/Almost_integer)，最著名的是[拉马努金常数](https://en.wikipedia.org/wiki/Ramanujan%27s_constant)：

$$e^{\pi\sqrt{163}}\approx640320^3+744.$$

$q^n$ 系数的[渐近公式](https://en.wikipedia.org/wiki/Asymptotic_formula)为

$$\frac{e^{4\pi\sqrt{n}}}{\sqrt2\,n^{3/4}},$$

这可用[哈代–李特尔伍德圆法](https://en.wikipedia.org/wiki/Hardy%E2%80%93Littlewood_circle_method)证明。

### 月光

更引人注目的是：$q$ 的正幂次对应的傅里叶系数，是[魔群](https://en.wikipedia.org/wiki/Monster_group)的一个无限维[分次代数](https://en.wikipedia.org/wiki/Graded_algebra)表示——即[月光模](https://en.wikipedia.org/wiki/Moonshine_module)——之分次部分的维数。具体地说，$q^n$ 的系数是月光模 $n$ 次分量的维数；第一个例子是[格里斯代数](https://en.wikipedia.org/wiki/Griess_algebra)，其维数为 $196884$，对应于 $196884q$ 这一项。这一惊人的观察最早由[麦凯](https://en.wikipedia.org/wiki/John_McKay_%28mathematician%29)作出，成为[月光理论](https://en.wikipedia.org/wiki/Moonshine_theory)的起点。

对月光猜想的研究使[康威](https://en.wikipedia.org/wiki/John_Horton_Conway)与[诺顿](https://en.wikipedia.org/wiki/Simon_P._Norton)去考察亏格为零的模函数。若把它们规范化成

$$q^{-1}+O(q)$$

的形式，则[汤普森](https://en.wikipedia.org/wiki/John_G._Thompson)证明这样的函数（在某个有限级别上）只有有限多个；C. J. Cummins 后来证明恰有 $6486$ 个，其中 $616$ 个具有整数系数。

## 替代表达式

有

$$j(\tau)=\frac{256(1-x)^3}{x^2},$$

其中 $x=\lambda(1-\lambda)$，而 $\lambda$ 是[模 lambda 函数](https://en.wikipedia.org/wiki/Modular_lambda_function)

$$\lambda(\tau)=\frac{\theta_2(e^{\pi i\tau})^4}{\theta_3(e^{\pi i\tau})^4}=k(\tau)^2,$$

它是[雅可比 theta 函数](https://en.wikipedia.org/wiki/Theta_function) $\theta_m$ 之比，也是椭圆模数 $k(\tau)$ 的平方。当 $\lambda$ 被[交比](https://en.wikipedia.org/wiki/Cross-ratio)的六个值

$$\left\{\lambda,\ \frac{1}{1-\lambda},\ \frac{\lambda-1}{\lambda},\ \frac1\lambda,\ \frac{\lambda}{\lambda-1},\ 1-\lambda\right\}$$

中任何一个替代时，$j$ 的值不变。$j$ 的分支点在 $\{0,1,\infty\}$ 处，因此 $j$ 是一个[别利亚函数](https://en.wikipedia.org/wiki/Belyi_function)。

## 用 theta 函数表达

定义 [nome](https://en.wikipedia.org/wiki/Nome_%28mathematics%29) $q=e^{\pi i\tau}$ 与[雅可比 theta 函数](https://en.wikipedia.org/wiki/Theta_function)

$$\vartheta(0;\tau)=\vartheta_{00}(0;\tau)=1+2\sum_{n=1}^\infty\left(e^{\pi i\tau}\right)^{n^2}=\sum_{n=-\infty}^\infty q^{n^2},$$

由此可导出辅助 theta 函数。令

$$a=\theta_2(q)=\vartheta_{10}(0;\tau),\qquad b=\theta_3(q)=\vartheta_{00}(0;\tau),\qquad c=\theta_4(q)=\vartheta_{01}(0;\tau),$$

其中 $\vartheta_{ij}$ 与 $\theta_n$ 是两套记号，且 $a^4-b^4+c^4=0$。于是[模不变量](https://en.wikipedia.org/wiki/Weierstrass%27s_elliptic_functions#The_constants_e1.2C_e2_and_e3) $g_2$、$g_3$ 为

$$g_2(\tau)=\tfrac23\pi^4\left(a^8+b^8+c^8\right),$$

$$g_3(\tau)=\tfrac{4}{27}\pi^6\sqrt{\frac{\left(a^8+b^8+c^8\right)^3-54(abc)^8}{2}},$$

而模判别式为

$$\Delta=g_2^3-27g_3^2=(2\pi)^{12}\left(\tfrac12abc\right)^8=(2\pi)^{12}\eta(\tau)^{24},$$

$\eta(\tau)$ 为戴德金 η 函数。于是 $j(\tau)$ 可快速计算：

$$j(\tau)=1728\frac{g_2^3}{g_2^3-27g_3^2}=32\frac{\left(a^8+b^8+c^8\right)^3}{(abc)^8}.$$

## 代数定义

至此我们把 $j$ 看作一个复变量的函数。然而作为椭圆曲线同构类的不变量，它也可纯代数地定义。设

$$y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$$

是**任意域上**的平面椭圆曲线。则可逐次作变换，把上述方程化为标准形 $y^2=4x^3-g_2x-g_3$（注意此变换只在域的特征不等于 $2$ 或 $3$ 时可行）。所得系数为

$$
\begin{aligned}
b_2&=a_1^2+4a_2, & b_4&=a_1a_3+2a_4,\\
b_6&=a_3^2+4a_6, & b_8&=a_1^2a_6-a_1a_3a_4+a_2a_3^2+4a_2a_6-a_4^2,\\
c_4&=b_2^2-24b_4, & c_6&=-b_2^3+36b_2b_4-216b_6,
\end{aligned}
$$

其中 $g_2=c_4$、$g_3=c_6$；此外[判别式](./代数数域的判别式.md)为

$$\Delta=-b_2^2b_8+9b_2b_4b_6-8b_4^3-27b_6^2.$$

于是该椭圆曲线的 $j$ 不变量可定义为

$$j=\frac{c_4^3}{\Delta}.$$

当曲线所在域的特征不等于 $2$ 或 $3$ 时，它等于

$$j=1728\frac{c_4^3}{c_4^3-c_6^2}.$$

对短魏尔斯特拉斯椭圆曲线 $y^2=x^3+ax+b$，该式简化为

$$j=1728\frac{4a^3}{4a^3+27b^2};$$

对蒙哥马利椭圆曲线 $By^2=x^3+Ax^2+x$，则简化为

$$j=256\frac{(A^2-3)^3}{(A+2)(A-2)}.$$

## 逆函数

$j$ 不变量的[反函数](https://en.wikipedia.org/wiki/Inverse_function)可用[超几何函数](https://en.wikipedia.org/wiki/Hypergeometric_function) ${}_2F_1$ 表达（另见[皮卡–傅克斯方程](https://en.wikipedia.org/wiki/Picard%E2%80%93Fuchs_equation)）。具体地说，给定数 $N$，解方程 $j(\tau)=N$ 求 $\tau$ 至少有四种方法。

**方法 1**：对 $\lambda$ 解六次方程

$$j(\tau)=\frac{256\left(1-\lambda(1-\lambda)\right)^3}{\left(\lambda(1-\lambda)\right)^2}=\frac{256(1-x)^3}{x^2},$$

其中 $x=\lambda(1-\lambda)$，故该六次方程可按 $x$ 的三次方程求解。于是对 $\lambda$ 的六个值中任何一个有

$$\tau=i\frac{{}_2F_1\left(\tfrac12,\tfrac12,1;1-\lambda\right)}{{}_2F_1\left(\tfrac12,\tfrac12,1;\lambda\right)}=i\frac{M\!\left(1,\sqrt{1-\lambda}\right)}{M\!\left(1,\sqrt{\lambda}\right)},$$

$M$ 为[算术–几何平均](https://en.wikipedia.org/wiki/Arithmetic%E2%80%93geometric_mean)。

**方法 2**：对 $\gamma$ 解四次方程

$$j(\tau)=\frac{27(1+8\gamma)^3}{\gamma(1-\gamma)^3},$$

则对四个根中任何一个有

$$\tau=\frac{i}{\sqrt3}\frac{{}_2F_1\left(\tfrac13,\tfrac23,1;1-\gamma\right)}{{}_2F_1\left(\tfrac13,\tfrac23,1;\gamma\right)}.$$

**方法 3**：对 $\beta$ 解三次方程

$$j(\tau)=\frac{64(1+3\beta)^3}{\beta(1-\beta)^2},$$

则对三个根中任何一个有

$$\tau=\frac{i}{\sqrt2}\frac{{}_2F_1\left(\tfrac14,\tfrac34,1;1-\beta\right)}{{}_2F_1\left(\tfrac14,\tfrac34,1;\beta\right)}.$$

**方法 4**：对 $\alpha$ 解二次方程

$$j(\tau)=\frac{1728}{4\alpha(1-\alpha)},$$

则

$$\tau=i\frac{{}_2F_1\left(\tfrac16,\tfrac56,1;1-\alpha\right)}{{}_2F_1\left(\tfrac16,\tfrac56,1;\alpha\right)}.$$

一个根给出 $\tau$，另一个给出 $-1/\tau$；但由于 $j(\tau)=j(-1/\tau)$，取哪个 $\alpha$ 并无差别。后三种方法可见于拉马努金关于椭圆函数替代基的理论。

这种反演被用于椭圆函数周期的高精度计算，即使其比值趋于无界时亦然。一个相关结果是：虚轴上模为 $2$ 的幂的那些点处，$j$ 的值可用二次根式表达（从而允许[尺规作图](https://en.wikipedia.org/wiki/Compass_and_straightedge_constructions)）。后一结果并不显然，因为 $j$ 的二阶模方程是三次的。

## π 公式

[楚德诺夫斯基兄弟](https://en.wikipedia.org/wiki/Chudnovsky_algorithm)于 1987 年发现

$$\frac{1}{\pi}=\frac{12}{640320^{3/2}}\sum_{k=0}^\infty\frac{(6k)!\left(163\cdot3344418k+13591409\right)}{(3k)!(k!)^3(-640320)^{3k}},$$

其证明用到了

$$j\left(\frac{1+\sqrt{-163}}{2}\right)=-640320^3.$$

类似的公式见[拉马努金–佐藤级数](https://en.wikipedia.org/wiki/Ramanujan%E2%80%93Sato_series)。

## 不能分类其它域上的椭圆曲线

$j$ 不变量只对[复数](./复数（数学）.md)上（更一般地，[代数闭域](https://en.wikipedia.org/wiki/Algebraically_closed_field)上）椭圆曲线的同构类敏感。在其它域上存在 $j$ 不变量相同但彼此不同构的椭圆曲线。例如取由多项式

$$E_1:\ y^2=x^3-25x,\qquad E_2:\ y^2=x^3-4x$$

给出的椭圆曲线 $E_1,E_2$，二者的 $j$ 不变量都是 $1728$。$E_2$ 的有理点可算出为

$$E_2(\mathbf{Q})=\{\infty,(2,0),(-2,0),(0,0)\},$$

因为 $x^3-4x=x(x-2)(x+2)$；不存在 $y=a\ne0$ 的有理解——用[卡尔达诺公式](https://en.wikipedia.org/wiki/Cardano%27s_formula)可证此时 $x^3-4x-a^2$ 的解都是无理数。

另一方面，在点集

$$\{n(-4,6):n\in\mathbf{Z}\}$$

上，$E_1$ 的方程化为 $36n^2=-64n^3+100n$。除以 $4n$ 消去 $(0,0)$ 这个解后，由二次求根公式得有理解

$$n=\frac{-9\pm\sqrt{81-4\cdot16\cdot(-25)}}{2\cdot16}=\frac{-9\pm41}{32}.$$

若把这些曲线看作 $\mathbf{Q}(\sqrt{10})$ 上的曲线，则存在同构 $E_1(\mathbf{Q}(\sqrt{10}))\cong E_2(\mathbf{Q}(\sqrt{10}))$，由

$$(x,y)\mapsto(\mu^2x,\mu^3y),\qquad\mu=\frac{\sqrt{10}}{2}$$

给出。

## 参考文献

- Apostol, Tom M. (1990). *Modular Functions and Dirichlet Series in Number Theory*. Springer.
- Conway, John H.; Norton, Simon P. (1979). *Monstrous Moonshine*. Bulletin of the London Mathematical Society **11**(3), 308–339.
- Lang, Serge (1987). *Elliptic Functions*. Springer-Verlag.
- Silverman, Joseph H. (1986). *The Arithmetic of Elliptic Curves*. Springer-Verlag.
- Milne, Steven C. (2000). *Hankel Determinants of Eisenstein Series*. arXiv:math/0009130.
