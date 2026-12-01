---
title: "洛伦兹对称性破缺的大质量引力中带电 AdS 黑洞的准正规模与 van der Waals 型相变"
folder: "文章整理/QNM与黑洞热力学/arXiv-1712.01545v2"
---

> **原文版本**：Bin Liang、Shao-Wen Wei、Yu-Xiao Liu，*Quasinormal Modes and Van der Waals like phase transition of charged AdS black holes in Lorentz symmetry breaking massive gravity*，arXiv:1712.01545v2 [gr-qc]，2019-06-07 修订。期刊为 *International Journal of Modern Physics D* **28**, 1950113 (2019)。[arXiv](https://arxiv.org/abs/1712.01545v2) · [DOI](https://doi.org/10.1142/S021827181950113X)
>
> **作者单位**：中国兰州大学理论物理研究所、兰州大学引力物理中心，兰州 730000。作者依原文次序为 Bin Liang[^liang]、Shao-Wen Wei[^wei]、Yu-Xiao Liu[^liu]。
>
> **本地材料**：[官方 PDF](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/1712.01545v2.pdf)、[LaTeXML HTML](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/1712.01545v2.html)、[TeX 主文件](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/TeX/Massivetheory.tex)及同目录的图源。原文 10 幅图的 23 个图件位于 `Figs/`。

[^liang]: `liangb2016@lzu.edu.cn`。
[^wei]: `weishw@lzu.edu.cn`，通讯作者。
[^liu]: `liuyx@lzu.edu.cn`，通讯作者。

## 摘要

我们利用无质量标量扰动的准正规模，研究洛伦兹对称性破缺的大质量引力中的小／大黑洞相变。本文主要关注两个问题：（i）复频率 $\omega$ 平面上准正规模频率轨迹的斜率变号。（ii）等压或等温过程中准正规模频率虚部的行为。就第一个问题而言，当温度或压强固定在较低值时，可以通过斜率变号探测相变。把温度或压强提高到临界点附近的某些值时，轨迹上会出现转折点，这表明该方法可能不适合探测此时的相变。特别是，在临界点上，小黑洞和大黑洞的准正规模频率呈现相同的变化趋势。就第二个问题而言，只有发生小／大黑洞相变时，才观察到非单调行为。因此，可以利用准正规模的这一性质探测相变。

**关键词**　黑洞，相变，准正规模

**PACS**　04.70.Dy, 04.50.Kd, 04.25.D-

## I 引言

Hawking 和 Page 的开创性工作 [1] 展示了大 Schwarzschild–AdS 黑洞与热 AdS 时空之间的热力学相变，黑洞热力学由此成为一个持续受到关注的课题。后来，人们在旋转和带电 AdS 黑洞的正则系综中发现了小黑洞与大黑洞之间的一阶相变 [2–4]。

考虑到 AdS/CFT 对应，近年来的黑洞热力学研究已推广到扩展相空间 [5, 6]，其中宇宙学常数被视为热力学压强。在这种情形下，AdS 黑洞的质量对应焓，而非内能 [7]。文献 [8] 还发现，四维 Reissner–Nordström（RN）AdS 黑洞具有小／大黑洞热力学相变，与正则系综中 van der Waals（vdW）流体的液–气相变极为相似，且两者具有相同的临界指数。此后又发现了 AdS 黑洞更多的相结构，例如重入相变与三相点 [9–29]。

另一方面，准正规模（QNM）对应黑洞周围几何中的动力学扰动 [30–32]。由于 QNM 依赖描述黑洞毛发的参数，自然可以用它探测黑洞热力学相变。在文献 [33] 中，Liu、Zou 和 Wang 发现，一阶相变点附近的小黑洞和大黑洞，其 QNM 频率轨迹的斜率有显著变化。相关研究也推广到了其他 AdS 黑洞 [34–38]。这些结果表明，QNM 可以作为黑洞一阶相变的动力学探针。文献 [39–51] 中还有进一步研究。值得注意的是，QNM 与对偶共形场论中扰动的衰减存在对应关系。文献 [52] 通过数值计算首次研究了这一关系，发现 CFT 趋于热平衡的时间尺度就是最低 QNM 频率虚部绝对值的倒数，且该虚部随温度近似线性变化。

本文研究洛伦兹对称性破缺（LSB）的大质量引力中带电 AdS 黑洞的 QNM 与相变，并给出若干新结果。随时空变化的标量场凝聚使该理论的对称性破缺。有趣的是，标量扇区存在两个传播自由度。尽管在极大对称时空中存在某些类鬼不稳定性，在 FRW 背景中却可以避免。固定温度或压强较低时，我们发现 QNM 频率轨迹的斜率在相变点改变。逼近临界点后，这一性质不再成立。不过，我们发现 $\omega_{i}-T$ 图（或 $\omega_{i}-P$ 图）中存在非单调行为，这为探测相变提供了另一种途径。

本文结构如下。第 II 节简要回顾 LSB 大质量引力中带电 AdS 黑洞的相变。第 III 节分别在等压和等温过程中数值计算相变点附近的黑洞 QNM 频率。第 IV 节研究 QNM 频率虚部的非单调行为。最后一节给出结论与讨论。

## II 相变与热力学

Fierz 和 Pauli 于 1939 年首次发展了大质量引力理论 [53]。本文考虑 LSB 大质量引力，理论细节见文献 [54, 55]。

文献 [56] 系统研究了 LSB 大质量引力，其作用量为

$$
{S}=\int{d^{4}x\sqrt{-g}\left[-{M_{pl}}^{2}{\mathcal{R}}+\Omega^{4}{\mathcal{F}}(X,W^{ij})\right]}, \tag{1}
$$

其中 $M_{pl}$ 是 Planck 质量，$\mathcal{R}$ 是时空几何的标量曲率，$\mathcal{F}$ 是 $X$ 和 $W^{ij}$ 的函数，

$$
{X} =\frac{\partial^{\mu}\Phi^{0}\partial_{\mu}\Phi^{0}}{\Omega^{4}}, \tag{2}
$$

$$
{W^{ij}} =\frac{\partial^{\mu}\Phi^{i}\partial_{\mu}\Phi^{j}}{\Omega^{4}}-\frac{\partial^{\mu}\Phi^{i}\partial_{\mu}\Phi^{0}\partial^{\nu}\Phi^{j}\partial_{\nu}\Phi^{0}}{\Omega^{4}}. \tag{3}
$$

参数 $\Omega$ 具有质量量纲。标量场 $\Phi^{0},\Phi^{i}$ 为 Goldstone 场，它们自发破缺洛伦兹对称性，使引力子获得质量。如文献 [57] 所述，对一般的函数 $\mathcal{F}$ 无法求得解析解。不过，采用文献 [57] 引入的特定函数 $\mathcal{F}$，可以得到该理论中带电 AdS 黑洞的静态球对称度规解，

$$
ds^{2}=-f(r)dt^{2}+\frac{1}{f(r)}dr^{2}+r^{2}(d\theta^{2}+\sin^{2}\theta d\varphi^{2}), \tag{4}
$$

其中度规函数为

$$
f(r)=1-\frac{2M}{r}-\gamma\frac{Q^{2}}{r^{\lambda}}-\frac{\Lambda r^{2}}{3}. \tag{5}
$$

当 $\lambda<1$ 时，ADM 质量会发散，因此必须排除这种情形 [58]。我们取 $\lambda>1$。值得注意的是，当 $\gamma=1$ 时，度规解类似于具有单一视界的 Schwarzschild–AdS 黑洞，其相变是平凡的。当 $\gamma=-1$ 时，度规解与 RN–AdS 黑洞很相似，具有非平凡的小／大黑洞相变 [58]。本文关注非平凡相变，因此以下取 $\gamma=-1$。为简便起见，我们还采用几何单位 $G=\hbar=c=k_{B}=1$。渐近平直情形中的强引力透镜效应见文献 [59]。

这个黑洞的温度可以算得

$$
T=\frac{f^{\prime}(r_{h})}{4\pi}=\frac{1}{4\pi}\left(\frac{2M}{r_{h}^{2}}+\frac{\gamma Q^{2}\lambda}{r_{h}^{\lambda+1}}-\frac{2\Lambda r_{h}}{3}\right), \tag{6}
$$

其中 $r_{h}$ 为外事件视界半径，$M$ 为黑洞质量。利用 $f(r_{h})=0$ 可得质量

$$
M=\frac{r_{h}}{2}-\frac{\gamma Q^{2}}{2r_{h}^{\lambda-1}}-\frac{\Lambda r_{h}^{3}}{6}. \tag{7}
$$

在扩展相空间中，宇宙学常数对应热力学压强，

$$
\Lambda=-8\pi P. \tag{8}
$$

为了与 vdW 流体的方程比较，我们将黑洞流体的比体积 $v$ 与视界半径按下式联系起来 [8]，

$$
v=2r_{h}. \tag{9}
$$

代入式 (6)–(9)，可得黑洞的状态方程

$$
P=-\frac{1}{2\pi v^{2}}+\frac{T}{v}+\frac{Q^{2}(\lambda-1)2^{\lambda}}{2\pi v^{2+\lambda}}. \tag{10}
$$

临界点由以下条件确定，

$$
\frac{\partial P}{\partial v}\Big|_{T=T_{c},v=v_{c}}=\frac{\partial^{2}P}{\partial v^{2}}\Big|_{T=T_{c},v=v_{c}}=0, \tag{11}
$$

从而得到 [58]

$$
\begin{aligned}
v_{c} &=\big[Q^{2}(\lambda^{2}-1)(\lambda+2)2^{\lambda-1}\big]^{\frac{1}{\lambda}}, \\
T_{c} &=\frac{\lambda}{\pi(\lambda+1)}\big[Q^{2}(\lambda^{2}-1)(\lambda+2)2^{\lambda-1}\big]^{\frac{-1}{\lambda}}, \\
P_{c} &=\frac{\lambda}{2\pi(\lambda+2)}\big[Q^{2}(\lambda^{2}-1)(\lambda+2)2^{\lambda-1}\big]^{\frac{-2}{\lambda}}.
\end{aligned} \tag{12}
$$

注意，当 $\lambda=2$ 时，上述临界点恰好与 RN–AdS 黑洞的临界点相同 [8]。引力子质量显著改变这一行为，非零的引力子质量允许在 $\lambda\neq 2$ 时出现临界行为。表 I 列出了黑洞电荷 $Q=1$ 时，$\lambda=2$ 附近不同 $\lambda$ 取值对临界压强和临界温度的影响。

| $\lambda$ | 1.8 | 1.9 | 2.0 | 2.1 | 2.2 |
| --- | --- | --- | --- | --- | --- |
| $P_{c}$ $(10^{-3})$ | 3.77 | 3.50 | 3.32 | 3.20 | 3.12 |
| $T_{c}$ $(10^{-2})$ | 4.58 | 4.43 | 4.33 | 4.27 | 4.24 |

*表 I　不同 $\lambda$ 所对应的 $P_{c}$ 与 $T_{c}$。黑洞电荷取 $Q=1$。*

黑洞的全局稳定性可以通过考察相应的 Gibbs 自由能确定。在扩展相空间中，$M$ 解释为焓而非内能。因此代入式 (7) 后，对应的 Gibbs 自由能为

$$
G(Q,P)=M-TS=\frac{r_{h}}{4}-\frac{\gamma Q^{2}(1+\lambda)}{4r_{h}^{\lambda-1}}-\frac{2\pi Pr_{h}^{3}}{3}. \tag{13}
$$

利用式 (10)，可将 Gibbs 自由能表示为 $r_{h}$、$T$ 和 $Q$ 的函数，

$$
G(Q,T)=M-TS=\frac{1}{6}\left[2r_{h}-2\pi r_{h}^{2}T-Q^{2}r_{h}^{1-\lambda}\gamma(2+\lambda)\right]. \tag{14}
$$

文献 [58] 表明，这一 AdS 黑洞具有 vdW 型相变。低于式 (12) 给出的临界点时，Gibbs 自由能 (14) 呈燕尾形，表明存在一阶相变。随着温度或压强升高，燕尾逐渐缩小，恰好在二阶临界点消失，并且在临界点以上不再出现。

## III 准正规模频率

本节研究大质量引力黑洞的 QNM 与相变。

在宇宙学常数 $\Lambda$ 为零的渐近平直时空中，文献 [60, 61] 研究了标量扰动与 Dirac 场扰动的 QNM，并用六阶 WKB 方法计算了不同 $\lambda$ 对应的 QNM。此外，采用 Pöschl–Teller 势近似可以解析地求得 QNM。文献 [60, 61] 由此得到了大质量引力黑洞的解析 QNM。

这里我们要计算渐近 AdS 时空中大质量引力黑洞的无质量标量场扰动 QNM。对于宇宙学常数非零的情形，目前没有解析结果，因此我们采用打靶法求 QNM，然后考察 QNM 与热力学相变之间的关系。

这里只考虑扰动的径向部分 $\Phi(r,t)=\phi(r)e^{-i\omega t}$，它满足 Klein–Gordon 方程，

$$
\frac{1}{\sqrt{-g}}\partial_{\mu}\left(\sqrt{-g}g^{\mu\nu}\partial_{\nu}\Phi(r,t)\right)=0. \tag{15}
$$

将度规 (4) 和扰动 $\Phi(r,t)$ 的分解代入式 (15)，得到

$$
\phi^{\prime\prime}(r)+\left(\frac{f^{\prime}(r)}{f(r)}+\frac{2}{r}\right)\phi^{\prime}(r)+\frac{\omega^{2}\phi(r)}{f(r)^{2}}=0, \tag{16}
$$

其中 QNM 频率为 $\omega=\omega_{r}+i\omega_{i}$，$\omega_{r}$ 和 $\omega_{i}$ 分别对应振荡频率与衰减时间。这个黑洞体系需要在视界与空间无穷远处分别施加边界条件。将 $\phi(r)$ 写为 $\varphi(r)\exp[-i\int\frac{\omega}{f(r)}dr]$，其中 $\exp[-i\int\frac{\omega}{f(r)}dr]$ 在近视界处渐近于入射波。于是式 (16) 化为

$$
\varphi^{\prime\prime}(r)+\varphi^{\prime}(r)\left[\frac{f^{\prime}(r)}{f(r)}-\frac{2i\omega}{f(r)}+\frac{2}{r}\right]-\frac{2i\omega}{rf(r)}\varphi(r)=0. \tag{17}
$$

不失一般性，令 $r\rightarrow r_{h}$ 时 $\varphi(r)=1$。当 $r\rightarrow\infty$ 时，AdS 边界上的有效势趋于无穷，故取 $\varphi(r\rightarrow\infty)=0$。施加这些边界条件后，可以用打靶法数值求解式 (17)，得到 QNM 频率。

我们将研究带电 AdS 黑洞相变的信号能否反映在无质量标量扰动的 QNM 行为中。以下分别考察等压和等温两种过程。数值计算统一取 $Q=1$ 和 $\gamma=-1$。

### III A 等压相变

首先固定压强研究热力学相变。图 1 给出了 $P<P_{c}$ 时温度 $T$ 的曲线。温度呈非单调变化，表明存在一阶小／大黑洞相变。图 1 还给出了 $G-T$ 图，其中的燕尾也反映了一阶小／大黑洞相变。曲线交点代表小黑洞与大黑洞共存。求解 $\partial_{r_{h}}T=\partial_{r_{h},r_{h}}T=0$ 可得临界压强 $P_{c}$。

![Trh_1a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Trh_1a.png)

![GT_1b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/GT_1b.png)

*图 1　$P<P_{c}$ 时的 (a) $T$–$r_{h}$ 图和 (b) $G-T$ 图。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。*

表 II 进一步列出一阶相变附近小黑洞和大黑洞的无质量标量扰动频率。对 $\lambda=1.8, 2.0, 2.2$，我们取固定压强 $P=0.0015$。由表 I 可知，所选压强低于临界值，因此存在一阶小／大黑洞相变。当 $\lambda=2.0$ 时，结果与 RN–AdS 黑洞完全相同。当 $\lambda\neq 2.0$ 时，结果偏离 RN–AdS 情形。在小黑洞相中，视界半径越小，温度越低。QNM 频率虚部的绝对值减小，而实部变化很小。在大黑洞相中，半径随温度升高而增大。由于 AdS 边界的反射，振荡增强。由于较大的黑洞吸收更强，扰动衰减也更快 [33]。图 2 给出了固定压强 $P=0.0015$ 时小黑洞和大黑洞的 QNM，箭头指向半径增大的方向。可以清楚地看到，小黑洞相的斜率为正，而大黑洞相的斜率变为负。这表明，在 LSB 大质量引力中，可以用斜率变号探测热力学相变。

![QNMsmall_2a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/QNMsmall_2a.png)

![QNMlarge_2b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/QNMlarge_2b.png)

*图 2　$P=0.0015$ 时复 $\omega$ 平面内的 QNM 频率。(a) 小黑洞。(b) 大黑洞。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。实心点表示相变点，箭头指向黑洞视界半径增大的方向。$\lambda=1.8,2.0,2.2$ 对应的临界压强 $P_{c}$ 分别为 0.00377、0.00332 和 0.00312，因此所取 $P=0.0015$ 低于临界值。*

接下来将固定压强提高到 $P=0.0025$，它仍低于临界压强。此时 QNM 频率出现了不同的行为。图 3 给出了频率，可以在复 $\omega$ 平面上看到转折点。因此，小黑洞相的频率轨迹斜率不再有固定符号。看来当压强较高、接近临界压强时，这一方法不适合探测黑洞相变。文献 [34] 也曾观察到这一结果。

![QNMcs_3a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/QNMcs_3a.png)

![QNMcl_3b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/QNMcl_3b.png)

*图 3　$P=0.0025$ 时复 $\omega$ 平面内的 QNM 频率。该压强仍低于 $\lambda=1.8,2.0,2.2$ 各自的临界值。(a) 小黑洞。(b) 大黑洞。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。实心点表示相变点，箭头指向黑洞视界半径增大的方向。*

![QNMLS_4](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/QNMLS_4.png)

*图 4　$P=P_{c}$ 时，大黑洞（虚线）和小黑洞（实线）的 QNM 频率在复 $\omega$ 平面内的行为。三条曲线分别对应 $\lambda=1.8$（绿色）、$\lambda=2.0$（红色）和 $\lambda=2.2$（蓝色）。箭头指向黑洞视界半径增大的方向。$\lambda=1.8,2.0,2.2$ 对应的临界压强 $P_{c}$ 分别为 0.00377、0.00332 和 0.00312。*

此外，在临界压强 $P=P_{c}$ 处发生二阶相变。对 $\lambda=1.8,2.0,2.2$，图 4 给出了小黑洞相和大黑洞相的 QNM 频率。随着黑洞视界半径增大，两相的 QNM 频率呈现相同的变化趋势。因此，斜率判据在临界点也有困难。

总之，只有固定压强较低时，斜率变号才是探测热力学相变的有效方法。

### III B 等温相变

对于等温过程，我们采用与上述等压过程类似的分析。图 5 给出了 $T<T_{c}$ 时压强 $P$ 与 Gibbs 自由能的变化。压强的非单调行为以及 Gibbs 自由能的燕尾，都表明 LSB 大质量引力中的黑洞在 $T<T_{c}$ 时存在一阶相变。

![Prh_5a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Prh_5a.png)

![GP_5b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/GP_5b.png)

*图 5　$T<T_{c}$ 时的 (a) $P-r_{h}$ 图和 (b) $G-P$ 图。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。*

表 III 进一步列出在固定温度 $T=0.03$ 下，一阶相变附近小黑洞相和大黑洞相的无质量标量扰动频率。该温度低于 $\lambda=1.8,2.0,2.2$ 各自的临界值。在小黑洞相中，视界半径减小时，QNM 振荡更快、衰减也更快，与等压过程很不一样。压强 $P$ 与半径变化对频率的影响方向相反，但最终 $P$ 的效应超过 $r_{h}$ 的效应，AdS 边界使振荡加快。在大黑洞相中，半径随压强增大而减小。随着压强增大，频率实部稍有增加，虚部绝对值则减小，这同样与较小黑洞的吸收有关。

![Complex_6a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Complex_6a.png)

![Complexlarge_6b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Complexlarge_6b.png)

*图 6　$T=0.03$ 时复 $\omega$ 平面内的 QNM 频率。(a) 小黑洞。(b) 大黑洞。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。实心点表示相变点，箭头指向黑洞视界半径增大的方向。$\lambda=1.8,2.0,2.2$ 对应的临界温度 $T_{c}$ 分别为 0.0458、0.0433 和 0.0424，因此 $T=0.03$ 低于临界温度。*

图 6 和图 7 分别给出了 $T=0.03$ 与 0.04 时的 QNM 频率。在较低温度 $T=0.03$ 时，小黑洞相的 QNM 频率轨迹斜率为负，而大黑洞相的斜率为正。与等压过程类似，这也表明存在小／大黑洞相变。因此，在较低的固定温度下，可以用斜率变号探测相变。在较高的固定温度 $T=0.04$ 下，情况发生变化。大黑洞相的轨迹在复 $\omega$ 平面上出现转折点（见图 7），此时斜率判据失效。

![Csmall_7a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Csmall_7a.png)

![Clarge_7b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Clarge_7b.png)

*图 7　$T=0.04$ 时复 $\omega$ 平面内的 QNM 频率。该温度仍低于 $\lambda=1.8,2.0,2.2$ 各自的临界温度。(a) 小黑洞。(b) 大黑洞。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。实心点表示相变点，箭头指向黑洞视界半径增大的方向。*

在临界点 $T=T_{c}$（数值见表 I），两相的 QNM 频率随黑洞视界半径增大而呈现相同的变化趋势，与图 4 所示相同。因此，对等温过程而言，只有固定温度比临界温度低得多时，斜率变号判据才有效。

## IV 准正规模的振荡行为

如上所示，只有固定压强或温度较低时，斜率变号才能准确探测黑洞相变。当压强或温度较高并十分接近临界点时，这一方法存在问题。因此，我们进一步考察固定压强或温度较高时 QNM 频率的详细行为。

图 8 分别给出了 QNM 频率虚部随温度和压强的变化。各个参数 $\lambda$ 都出现了类似于 vdW 流体的非单调行为。图 9 给出了临界点处 $\omega_{i}$ 的行为。可以看到，对不同 $\lambda$，非单调行为恰好消失。在等压过程中，$\omega_{i}$ 随温度 $T$ 单调下降。在等温过程中，虚部随压强 $P$ 单调上升。临界点以上的行为见图 10，其中非单调行为完全消失。综合这些情形，我们认为 $\omega_{i}$ 的非单调行为可以揭示 LSB 大质量引力中黑洞的一阶热力学相变。因此，$\omega_{i}$ 的非单调行为为探测黑洞相变提供了另一种途径。

![WT_8a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/WT_8a.png)

![WP_8b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/WP_8b.png)

*图 8　QNM 频率的非单调行为。(a) $P=0.0025$ 时的 $\omega_{i}-T$ 图。(b) $T=0.04$ 时的 $\omega_{i}-P$ 图。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。所取压强与温度低于各自的临界值。*

![Non_9a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Non_9a.png)

![Mon_9b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Mon_9b.png)

![Aon_9c](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Aon_9c.png)

![Bon_9d](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Bon_9d.png)

![Con_9e](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Con_9e.png)

![Don_9f](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Don_9f.png)

*图 9　临界点处，$\omega_{i}-T$ 图（上排三幅）及 $\omega_{i}-P$ 图（下排三幅）中 QNM 频率的非单调行为。曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。临界值见表 I。*

![Diagram_10a](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Diagram_10a.png)

![Biagram_10b](/notes/文章整理/QNM与黑洞热力学/arXiv-1712.01545v2/Figs/Biagram_10b.png)

*图 10　临界点以上的 QNM 频率。(a) $\omega_{i}-T$ 图。(b) $\omega_{i}-P$ 图。三条曲线分别对应 $\lambda=1.8$（绿色点线）、$\lambda=2.0$（红色实线）和 $\lambda=2.2$（蓝色点划线）。临界值见表 I。*

## V 结论与讨论

本文计算了 LSB 大质量引力中黑洞周围无质量标量扰动的 QNM 频率，考察了 QNM 频率与热力学相变的关系。当 $\gamma=-1$ 时，黑洞体系呈现 vdW 型小／大黑洞相变。在较低的固定温度或压强下，等压与等温过程中的小／大黑洞相之间都出现 QNM 频率轨迹斜率的变化。这表明可以用斜率变号探测黑洞相变。但是，当温度或压强升至临界点附近的某些值时，复 $\omega$ 平面上会出现转折点，此时该方法失效。此外，临界点处发生二阶相变，小黑洞与大黑洞的 QNM 频率呈相似的变化趋势。这说明斜率变号不适用于探测二阶相变。

我们还研究了等压和等温过程中 QNM 频率虚部的变化。固定温度或压强低于临界值时，虚部明显呈现与 vdW 流体相似的非单调行为（图 8）。当温度或压强增至其临界值时，非单调行为消失（图 9）。进一步升高温度或压强后，这一行为完全消失。因此，出现非单调行为可能意味着存在一阶相变。这也提供了一种通过 QNM 探测黑洞热力学相变的方法。

| $\lambda=2.2$ $T(10^{-2})$ | $r_{h}$ | $\omega_{r}$ | $\omega_{i}$ | $\lambda=2.0$ $T(10^{-2})$ | $r_{h}$ | $\omega_{r}$ | $\omega_{i}$ | $\lambda=1.8$ $T(10^{-2})$ | $r_{h}$ | $\omega_{r}$ | $\omega_{i}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.38 | 1.299 | 0.26295 | -0.04637 | 2.40 | 1.201 | 0.26265 | -0.04268 | 2.31 | 1.046 | 0.26385 | -0.03649 |
| 2.64 | 1.349 | 0.26274 | -0.04699 | 2.64 | 1.245 | 0.26248 | -0.04320 | 2.58 | 1.083 | 0.26369 | -0.03689 |
| 2.85 | 1.399 | 0.26255 | -0.04769 | 2.84 | 1.289 | 0.26232 | -0.04379 | 2.81 | 1.121 | 0.26353 | -0.03735 |
| 3.01 | 1.449 | 0.26240 | -0.04849 | 3.01 | 1.333 | 0.26218 | -0.04446 | 3.00 | 1.158 | 0.26340 | -0.03787 |
| 3.14 | 1.499 | 0.26226 | -0.04939 | 3.14 | 1.376 | 0.26206 | -0.04522 | 3.15 | 1.196 | 0.26327 | -0.03845 |
| — | — | — | — | — | — | — | — | — | — | — | — |
| 3.14 | 6.441 | 0.30953 | -0.37483 | 3.14 | 6.481 | 0.30930 | -0.37489 | 3.15 | 6.607 | 0.31069 | -0.37631 |
| 3.29 | 7.441 | 0.32353 | -0.39272 | 3.26 | 7.281 | 0.32097 | -0.38902 | 3.34 | 7.807 | 0.32945 | -0.39957 |
| 3.46 | 8.441 | 0.34221 | -0.41482 | 3.39 | 8.081 | 0.33496 | -0.40601 | 3.57 | 9.007 | 0.35322 | -0.42776 |
| 3.67 | 9.441 | 0.36288 | -0.43940 | 3.55 | 8.881 | 0.35098 | -0.42491 | 3.83 | 10.207 | 0.38077 | -0.45944 |
| 3.89 | 10.441 | 0.38649 | -0.46628 | 3.72 | 9.681 | 0.36877 | -0.44568 | 4.11 | 11.407 | 0.41055 | -0.49365 |

*表 II　固定压强 $P=0.0015$ 时无质量标量扰动的 QNM 频率。所取压强低于 $\lambda=1.8,2.0,2.2$ 各自的临界压强。横线以上是小黑洞相，横线以下是大黑洞相。*

| $\lambda=2.2$ $P(10^{-3})$ | $r_{h}$ | $\omega_{r}$ | $\omega_{i}$ | $\lambda=2.0$ $P(10^{-3})$ | $r_{h}$ | $\omega_{r}$ | $\omega_{i}$ | $\lambda=1.8$ $P(10^{-3})$ | $r_{h}$ | $\omega_{r}$ | $\omega_{i}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2.24 | 1.385 | 0.31094 | -0.07877 | 2.48 | 1.267 | 0.32379 | -0.08272 | 3.15 | 1.092 | 0.35761 | -0.09624 |
| 1.98 | 1.404 | 0.29495 | -0.06799 | 2.15 | 1.286 | 0.30464 | -0.06960 | 2.61 | 1.111 | 0.33061 | -0.07690 |
| 1.74 | 1.423 | 0.27961 | -0.05837 | 1.85 | 1.305 | 0.28612 | -0.05794 | 2.13 | 1.130 | 0.30408 | -0.05988 |
| 1.53 | 1.442 | 0.26489 | -0.04980 | 1.58 | 1.324 | 0.26817 | -0.04763 | 1.71 | 1.148 | 0.27773 | -0.04504 |
| 1.35 | 1.460 | 0.25073 | -0.04221 | 1.35 | 1.342 | 0.25068 | -0.03857 | 1.34 | 1.167 | 0.25121 | -0.03229 |
| — | — | — | — | — | — | — | — | — | — | — | — |
| 1.35 | 6.979 | 0.26815 | -0.21002 | 1.35 | 7.014 | 0.26821 | -0.21126 | 1.34 | 7.170 | 0.26817 | -0.21447 |
| 1.30 | 7.479 | 0.26788 | -0.21826 | 1.30 | 7.514 | 0.26790 | -0.21935 | 1.29 | 7.670 | 0.26778 | -0.22217 |
| 1.26 | 7.979 | 0.26741 | -0.22551 | 1.26 | 8.014 | 0.26740 | -0.22646 | 1.25 | 8.170 | 0.26723 | -0.22896 |
| 1.22 | 8.479 | 0.26682 | -0.23192 | 1.22 | 8.514 | 0.26679 | -0.23277 | 1.21 | 8.670 | 0.26658 | -0.23500 |
| 1.18 | 8.979 | 0.26615 | -0.23763 | 1.18 | 9.014 | 0.26611 | -0.23839 | 1.17 | 9.170 | 0.26588 | -0.24039 |

*表 III　固定温度 $T=0.03$ 时无质量标量扰动的 QNM 频率。所取温度低于 $\lambda=1.8,2.0,2.2$ 各自的临界温度。横线以上是小黑洞相，横线以下是大黑洞相。*

## 致谢

感谢 Kai Lin 博士的有益讨论。本研究得到国家自然科学基金（项目编号 11675064、11522541、11375075、11205074）和中央高校基本科研业务费专项资金（项目编号 lzujbky-2016-115）的资助。

## 参考文献

- [1] S. W. Hawking and D. N. Page, Thermodynamics of Black Holes in anti-De Sitter Space, Commun. Math. Phys. 87 577 (1983).
- [2] A. Chamblin, R. Emparan, C. V. Johnson, and R. C. Myers, Holography, thermodynamics and fluctuations of charged AdS black holes, Phys. Rev. D 60, 104026 (1999), [arXiv:9904197[hep-th]].
- [3] A. Chamblin, R. Emparan, C. V. Johnson, and R. C. Myers, Charged AdS black holes and catastrophic holography, Phys. Rev. D 60, 064018 (1999), [arXiv:9902170[hep-th]].
- [4] M. M. Caldarelli, G. Cognola, and D. Klemm, Thermodynamics of Kerr-Newman-AdS black holes and conformal field theories, Class. Quant. Grav. 17, 399420 (2000), [arXiv:9908022[hep-th]].
- [5] B. P. Dolan, The cosmological constant and the black hole equation of state, Class. Quant. Grav. 28, 125020 (2011), [arXiv:1008.5023[hep-th]].
- [6] B. P. Dolan, D. Kastor, D. Kubiznak, R. B. Mann, and J. Traschen, Thermodynamic Volumes and Isoperimetric Inequalities for de Sitter Black Holes, Phys. Rev. D 87, 104017 (2013), [arXiv:1301.5926[hep-th]].
- [7] D. Kastor, S. Ray, and J. Traschen, Enthalpy and the Mechanics of AdS Black Holes, Class. Quant. Grav. 26, 195011 (2009), [arXiv:0904.2765[hep-th]].
- [8] D. Kubiznak and R. B. Mann, P-V criticality of charged AdS black holes, JHEP 07, 033 (2012), [arXiv:1205.0559[hep-th]].
- [9] S. Gunasekaran, R. B. Mann, and D. Kubiznak, Extended phase space thermodynamics for charged and rotating black holes and Born-Infeld vacuum polarization, JHEP 11, 110 (2012), [arXiv:1208.6251[hep-th]].
- [10] S. H. Hendi and M. H. Vahidinia, Extended phase space thermodynamics and P-V criticality of black holes with a nonlinear source, Phys. Rev. D 88, 084045 (2013), [arXiv:1212.6128[hep-th]].
- [11] N. Altamirano, D. Kubiznak, and R. B. Mann, Reentrant phase transitions in rotating antide Sitter black holes, Phys. Rev. D 88, 101502 (2013), [arXiv:1306.5756[hep-th]].
- [12] N. Altamirano, D. Kubizk, R. B. Mann, and Z. Sherkatghanad, Kerr-AdS analogue of triple point and solid/liquid/gas phase transition, Class. Quant. Grav. 31, 042001 (2014), [arXiv:1308.2672[hep-th]].
- [13] R. Zhao, H.-H. Zhao, M.-S. Ma, and L.-C. Zhang, On the critical phenomena and thermodynamics of charged topological dilaton AdS black holes, Eur. Phys. J. C 73, 2645 (2013), [arXiv:1305.3725[hep-th]].
- [14] D.-C. Zou, S.-J. Zhang, and B. Wang, Critical behavior of Born-Infeld AdS black holes in the extended phase space thermodynamics, Phys. Rev. D 89, 044002 (2014), [arXiv:1311.7299[hep-th]].
- [15] R.-G. Cai, L.-M. Cao, L. Li, and R.-Q. Yang, P-V criticality in the extended phase space of Gauss-Bonnet black holes in AdS space, JHEP 09, 005 (2013), [arXiv:1306.6233[hep-th]].
- [16] S.-W. Wei and Y.-X. Liu, Triple points and phase diagrams in the extended phase space of charged Gauss-Bonnet black holes in AdS space, Phys. Rev. D 90, 044057 (2014), [arXiv:1402.2837[hep-th]].
- [17] J.-X. Mo and W.-B. Liu, P-V criticality of topological black holes in Lovelock-Born-Infeld gravity, Eur. Phys. J. C 74, 2836 (2014), [arXiv:1401.0785[hep-th]].
- [18] R. A. Hennigar, W. G. Brenna, and R. B. Mann, P-v criticality in quasitopological gravity, JHEP 07, 077 (2015), [arXiv:1505.05517[hep-th]].
- [19] S.-W. Wei and Y.-X. Liu, Insight into the Microscopic Structure of an AdS Black Hole from Thermodynamical Phase Transition, Phys. Rev. Lett. 115, 111302 (2015), [arXiv:1502.00386[hep-th]].
- [20] X.-X. Zeng and L.-F. Li, Van der Waals phase transition in the framework of holography, Phys. Lett. B 764, 100108 (2017), [arXiv:1512.08855[hep-th]].
- [21] A. M. Frassino, D. Kubiznak, R. B. Mann, and F. Simovic, Multiple Reentrant Phase Transitions and Triple Points in Lovelock Thermodynamics, JHEP 09, 080 (2014), [arXiv:1406.7015[hep-th]].
- [22] W. Xu and L. Zhao, Critical phenomena of static charged AdS black holes in conformal gravity, Phys. Lett. B 736, 214220 (2014), [arXiv:1405.7665[hep-th]].
- [23] H. Xu, W. Xu, and L. Zhao, Extended phase space thermodynamics for third order Lovelock black holes in diverse dimensions, Eur. Phys. J. C 74, 3074 (2014), [arXiv:1405.4143[hep-th]].
- [24] S. H. Hendi, B. Eslam Panah, S. Panahiyan, and M. S. Talezadeh, Geometrical thermodynamics and P-V criticality of black holes with power-law Maxwell field, Eur. Phys. J. C 77, 133 (2017), [arXiv:1612.00721[hep-th]].
- [25] P. Cheng, S.-W. Wei, and Y.-X. Liu, Critical phenomena in the extended phase space of Kerr-Newman-AdS black holes, Phys. Rev. D 94, 024025 (2016), [arXiv:1603.08694[hep-th]].
- [26] S.-W. Wei, P. Cheng and Y.-X. Liu, Analytical and exact critical phenomena of d-dimensional singly spinning Kerr-AdS black holes, Phys. Rev. D 93, 084015 (2016), [arXiv:1510.00085[hep-th]].
- [27] X.-X. Zeng and L.-F. Li, Holographic Phase Transition Probed by Nonlocal Observables, Adv. High Energy Phys. 2016, 6153435 (2016), [arXiv:1609.06535[hep-th]].
- [28] B. R. Majhi and S. Samanta, P-V criticality of AdS black holes in a general framework, Phys. Lett. B 773, 203 (2017), [arXiv:1609.06224[gr-qc]]; K. Bhattacharya and B. R. Majhi, Thermogeometric description of the van der Waals like phase transition in AdS black holes, Phys. Rev. D 95, 104024 (2017), [arXiv:1702.07174[gr-qc]]; K. Bhattacharya and B. R. Majhi, and S. Samanta, Van der Waals criticality in AdS black holes: a phenomenological study, Phys. Rev. D 96, 084037 (2017), [arXiv:1709.02650[gr-qc]].
- [29] S. H. Hendi, R. B. Mann, S. Panahiyan, and B. E. Panah, van der Waals like behaviour of topological AdS black holes in massive gravity, Phys. Rev. D 95, 021501 (2017), [arXiv:1702.00432[gr-qc]]; S. H. Hendi, B. E. Panah, and S. Panahiyan, Einstein-Born-Infeld-Massive Gravity: adS-Black Hole Solutions and their Thermodynamical properties, JHEP 1511, 157 (2015), [arXiv:1508.01311[hep-th]].
- [30] H.P. Nollert, Quasinormal modes: the characteristic sound of black holes and neutron stars, Class. Quant. Grav. 16, 159216 (1999).
- [31] K. D. Kokkotas and B. G. Schmidt, Quasinormal modes of stars and black holes, Living Rev. Rel. 2, 2 (1999), [arXiv:9909058[hep-th]].
- [32] R. A. Konoplya and A. Zhidenko, Quasinormal modes of black holes: From astrophysics to string theory, Rev. Mod. Phys. 83, 793836 (2011), [arXiv:1102.4014[hep-th]].
- [33] Y. Liu, D.-C. Zou, and B. Wang, Signature of the Van der Waals like small-large charged AdS black hole phase transition in quasinormal modes, JHEP 09, 179 (2014), [arXiv:1405.2644[hep-th]].
- [34] S. Mahapatra, Thermodynamics, Phase Transition and Quasinormal modes with Weyl corrections, JHEP 04, 142 (2016), [arXiv:1602.03007[hep-th]].
- [35] M. Chabab, H. El Moumni, S. Iraoui, and K. Masmar, Behavior of quasinormal modes and high dimension RNAdS black hole phase transition, Eur. Phys. J. C 76, 676 (2016), [arXiv:1606.08524[hep-th]].
- [36] D.-C. Zou, Y. Liu, and R.-H. Yue, Behavior of quasinormal modes and Van der Waals-like phase transition of charged AdS black holes in massive gravity, Eur. Phys. J. C 77, 365 (2017), [arXiv:1702.08118[hep-th]].
- [37] P. Prasia and V. C. Kuriakose, Quasinormal Modes and Thermodynamics of Linearly Charged BTZ Black holes in Massive Gravity in (Anti)de Sitter Space Time, Eur. Phys. J. C 77, 27 (2017), [arXiv:1608.05299[gr-qc]].
- [38] A.-C Li, H.-Q. Shi, and D.-F. Zeng, Phase Structure and QNMs of A Charged AdS Dilaton Black Hole, Phys. Rev. D 97, 026014 (2018), [arXiv:1711.04613[hep-th]].
- [39] G. Koutsoumbas, S. Musiri, E. Papantonopoulos, and G. Siopsis, Quasi-normal Modes of Electromagnetic Perturbations of Four-Dimensional Topological Black Holes with Scalar Hair, JHEP 10, 006 (2006), [arXiv:0606096[hep-th]].
- [40] J. Shen, B. Wang, C.-Y. Lin, R.-G. Cai, and R.-K. Su, The phase transition and the Quasi-Normal Modes of black Holes, JHEP 07, 037 (2007), [arXiv:0703102[hep-th]].
- [41] X.-P. Rao, B. Wang, and G.-H. Yang, Quasinormal modes and phase transition of black holes, Phys. Lett. B 649, 472477 (2007), [arXiv:0712.0645[hep-th]].
- [42] E. Berti and V. Cardoso, Quasinormal modes and thermodynamic phase transitions, Phys. Rev. D 77, 087501 (2008), [arXiv:0802.1889[hep-th]].
- [43] X. He, B. Wang, S. Chen, R.-G. Cai, and C.-Y. Lin, Quasinormal modes in the background of charged Kaluza-Klein black hole with squashed horizons, Phys. Lett. B 665, 392400 (2008), [arXiv:0802.2449[hep-th]].
- [44] A. S. Miranda, J. Morgan, and V. T. Zanchin, Quasinormal modes of plane-symmetric black holes according to the AdS/CFT correspondence, JHEP 11, 030 (2008), [arXiv:0809.0297[hep-th]].
- [45] R.-G. Cai, X. He, H.-F. Li, and H.-Q. Zhang, Phase transitions in AdS soliton spacetime through marginally stable modes, Phys. Rev. D 84, 046001 (2011), [arXiv:1105.5000[hep-th]].
- [46] D.-C. Zou, Y. Liu, C.-Y. Zhang, and B. Wang, Dynamical probe of thermodynamical properties in three-dimensional hairy AdS black holes, Euro. phys. Lett. 116, 40005 (2016), [arXiv:1411.6740[hep-th]].
- [47] R. A. Konoplya, Decay of charged scalar field around a black hole: Quasinormal modes of R-N, R-N-AdS black hole, Phys. Rev. D 66, 084007 (2002) [arXiv:gr-qc/0207028].
- [48] R. A. Konoplya, On quasinormal modes of small Schwarzschild-anti-de Sitter black hole, Phys. Rev. D 66, 044009 (2002) [arXiv:hep-th/0205142].
- [49] V. Cardoso and J. P. S. Lemos, Quasi-Normal Modes of Schwarzschild Anti-De Sitter Black Holes: Electromagnetic and Gravitational Perturbations, Phys. Rev. D 64, 084017 (2001), [arXiv:gr-qc/0105103].
- [50] V. Cardoso, R. Konoplya, and J. P. S. Lemos, Quasinormal frequencies of Schwarzschild black holes in anti-de Sitter spacetimes: A complete study on the asymptotic behavior, Phys. Rev. D 68, 044024 (2003), [arXiv:gr-qc/0105103].
- [51] S. Chakraborty, K. Chakravarti, S. Bose, and S. SenGupta, Signatures of extra dimensions in gravitational waves from black hole quasi-normal modes, Phys. Rev. D 97, 104053 (2018), [arXiv:1710.05188[gr-qc]].
- [52] G. T. Horowitz and V. E. Hubeny, Quasinormal modes of AdS black holes and the approach to thermal equilibrium, Phys. Rev. D 62, 024027 (2000), [arXiv:9909056[hep-th]].
- [53] M. Fierz and W. Pauli, On relativistic wave equations for particles of arbitrary spin in an electromagnetic field, Proc. Roy. Soc. Lond. A 173, 211232 (1939).
- [54] S. L. Dubovsky, Phases of massive gravity, JHEP 10, 076 (2004), [arXiv:0409124[hep-th]].
- [55] V. A. Rubakov and P. G. Tinyakov, Infrared-modified gravities and massive gravitons, Phys. Usp. 51, 759792 (2008), [arXiv:0802.4379[hep-th]].
- [56] D. Blas, D. Comelli, F. Nesti, and L. Pilo, Lorentz Breaking Massive Gravity in Curved Space, Phys. Rev. D 80, 044025 (2009), [arXiv:0905.1699[hep-th]].
- [57] M. V. Bebronne and P. G. Tinyakov, Black hole solutions in massive gravity, JHEP 04, 100 (2009), [arXiv:0902.3899[hep-th]]
- [58] S. Fernando, $P$-$V$ criticality in AdS black holes of massive gravity, Phys. Rev. D 94, 124049 (2016), [arXiv:1611.05329[hep-th]].
- [59] R. Zhang, J. Jing, and S. Chen, Strong gravitational lensing for black holes with scalar charge in massive gravity, Phys. Rev. D 95, 064054 (2017).
- [60] S. Fernando and T. Clark, Black holes in massive gravity: Quasi-normal modes of scalar perturbations, Gen. Rel. Grav. 46, 1834 (2014), [arXiv:1411.6537 [gr-qc]].
- [61] S. Fernando, Black holes in massive gravity: quasinormal modes of Dirac field perturbations, Mod. Phys. Lett. A 30, 1550147 (2015), [arXiv:1506.03005 [gr-qc]].

## 校勘注

- 第 III 节式 (16) 前后仅保留径向依赖，对应球对称标量扰动。原文将 $\omega_i$ 与「衰减时间」对应。由其采用的时间因子 $e^{-i\omega t}$ 可见，衰减率为 $-\omega_i$，衰减时间为 $1/|\omega_i|$。
- 图 9 原图注写作「非单调行为」，第 IV 节正文称这种行为在临界点消失，图中的各临界曲线也只显示单调段。译文保留了原图注的用词。
