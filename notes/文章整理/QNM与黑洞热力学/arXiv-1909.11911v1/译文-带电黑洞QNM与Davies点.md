---
title: "渐近平直与 de Sitter 时空中带电黑洞的零测地线、准正规模与热力学相变"
folder: "文章整理/QNM与黑洞热力学/arXiv-1909.11911v1"
---

> **原文版本**：Shao-Wen Wei、Yu-Xiao Liu，*Null geodesics, quasinormal modes, and thermodynamic phase transition for charged black holes in asymptotically flat and dS spacetimes*，arXiv:1909.11911v1 [gr-qc]，2019-09-26 提交。期刊为 *Chinese Physics C* **44**, 115103 (2020)。[arXiv](https://arxiv.org/abs/1909.11911v1) · [DOI](https://doi.org/10.1088/1674-1137/abae54)
>
> **作者单位**：Shao-Wen Wei[^wei]、Yu-Xiao Liu[^liu] 同属中国兰州大学理论物理研究所与引力研究中心，兰州 730000。Shao-Wen Wei 同时隶属加拿大滑铁卢大学物理与天文学系，安大略省滑铁卢 N2L 3G1。
>
> **本地材料**：[官方 PDF](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/1909.11911v1.pdf)、[LaTeXML HTML](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/1909.11911v1.html)、[TeX 主文件](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/TeX/DavPBH.tex)及同目录的矢量图源。原文 10 幅图的 20 个图件位于 `Figs/`。

[^wei]: `weishw@lzu.edu.cn`。
[^liu]: `liuyx@lzu.edu.cn`。

## 摘要

数值研究表明，黑洞的准正规模与 Davies 点之间存在联系。本文对渐近平直和 de Sitter（dS）时空中的带电 Reissner–Nordström 黑洞解析地研究这一关系。在 eikonal 极限下，从零测地线得到光子球的角速度 $\Omega$ 和 Lyapunov 指数 $\lambda$，它们分别对应准正规模频率的实部和虚部。无论是渐近平直还是 dS 时空，复准正规模平面上都能观察到类螺旋形轨迹，但轨迹起点与 Davies 点并不重合。我们发现了一个新关系：Davies 点恰好对应温度 $T$ 在 $T$–$\Omega$ 与 $T$–$\lambda$ 平面上的极大值。在更高维的渐近平直时空中，即使没有类螺旋形轨迹，这一关系依然成立。由此，我们给出了黑洞热力学与动力学之间的一种新关系，可以用准正规模检验黑洞的热力学性质。

**关键词**　黑洞，相变，光子球

**PACS**　04.70.-s, 04.70.Bw, 04.70.Dy, 97.60.Lf

## I 引言

近年来，LIGO–Virgo 合作组直接探测到引力波，标志着天文观测进入了一个新时期 [1]。引力波数据可以用来确定黑洞的质量、自旋等参数。随着探测精度提高，有望揭示黑洞及引力理论的更多细节。

众所周知，黑洞并合末期的振铃可以用准正规模（QNM）很好地描述。这些模由复频率表征，可视为给定时空中的黑洞扰动。要用引力波探测黑洞的特征性质，首先需要知道哪些量与引力波或 QNM 直接相关。

另一方面，自黑洞热力学四定律被发现以来 [2–5]，黑洞热力学始终是黑洞物理中最受关注的课题之一。Schwarzschild 黑洞只有热容为负的一个热力学相，表明孤立黑洞在热力学上不稳定。不过，当黑洞获得电荷、自旋等其他毛发时，除负热容相外还会出现正热容相。跨越这两个黑洞相时，热容变号。更值得注意的是，两相相接处热容趋于无穷。这一行为可能表明黑洞体系在热力学不稳定相与稳定相之间发生相变。Davies [6–8] 发现，这种二阶热力学相变恰在热容的奇点处发生。

因此，研究相变与 QNM 的关系是从黑洞动力学理解黑洞热力学的第一步。文献 [9–12] 已研究这一问题。随后，Jing 和 Pan [13] 提出了一种明确的关系：对于超过某一临界值的给定量子数，接近 Davies 点时，Reissner–Nordström（RN）黑洞的 QNM 开始在复频率平面上呈类螺旋形。作者发现，QNM 频率的实部和虚部都是黑洞电荷的振荡函数。然而，Berti 和 Cardoso [14] 认为这一结果可能只是数值上的巧合，因为它无法推广到其他黑洞背景。He 等人 [15] 把研究应用于具有压扁视界的带电 Kaluza–Klein 黑洞，发现这里也有类螺旋形轨迹，起点与 Davies 点的偏差在 8% 以内，有些情形下甚至更小。这些结果表明，黑洞热力学与动力学的关系可能并非平凡。其他研究见文献 [16–18]。

由于 QNM 较为复杂，目前只有数值结果，仍缺少对上述关系的解析检验。按照光环与 QNM 的对应关系 [19]，球对称时空的 QNM 可以用光子球半径参数化，定常时空的 QNM 则可以用光环半径参数化。这种方法只在量子数较大的 eikonal 极限下有效。有趣的是，这自然满足文献 [13] 中量子数必须超过某些临界值的要求。因此可以借助光环与 QNM 的对应关系解析检验文献 [13] 提出的关系，这也是本文的主要目的。数年前，人们还用这一对应关系在渐近平直的有自旋和无自旋黑洞中建立了 QNM 与黑洞引力透镜之间的普适联系 [20, 21]。

我们已经研究了 AdS 时空中带电或旋转黑洞的光子球（光环）与 van der Waals 型相变 [22] 之间的关系 [23, 24]。对于带电 AdS 黑洞，当压强、温度低于临界值时，光子球半径和最小碰撞参数呈非单调变化。参数越过临界值时，这种行为消失 [23]。这表明非单调性可以反映小／大黑洞相变。相变发生时，光子球半径和最小碰撞参数发生突变，这些改变量可以作为描写小／大黑洞相变的序参量。更有意思的是，接近临界点时，两者的改变量都有普适的临界指数 $1/2$，且该指数与时空维数无关 [23]。这一研究还推广到了旋转 Kerr–AdS 黑洞 [24] 和 Born–Infeld–AdS 黑洞 [25]。此外，还考察了一个新问题，发现光环半径或角动量极值点对应的温度和压强恰与热力学的亚稳曲线一致。这些研究证实，在 AdS 时空中，零测地线与小／大黑洞相变存在联系。相变与类时测地线的对应见文献 [26]。

由于光子球的角速度和 Lyapunov 指数分别对应 QNM 频率的实部和虚部，本文主要考察静态球对称时空中角速度、Lyapunov 指数与 Davies 相变点的关系。我们希望这一研究能提供一种借助引力波观测检验黑洞热力学的途径。

本文结构如下。第 II 节简要回顾静态球对称时空中的黑洞零测地线与光子球。第 III 节计算四维带电 RN 黑洞的 Davies 点，并由零测地线确定光子球。随后解析得到角速度和 Lyapunov 指数，进一步检验文献 [13] 提出的 QNM 与 Davies 点的关系。遗憾的是，该关系并不严格成立。不过，我们提出了 Davies 点与温度极大值之间一个新的精确关系。第 IV 节将研究扩展到更高维时空。出人意料的是，更高维时空中没有类螺旋形轨迹，但我们的新关系依然有效。第 V 节将研究应用于 dS 时空中的带电 RN 黑洞，得到若干新结果。第 VI 节给出结论。

## II 零测地线与光子球

在 $d(\geq 4)$ 维静态球对称时空中，黑洞可以用下列度规描述，

$$
ds^{2} =-f(r)dt^{2}+\frac{1}{f(r)}dr^{2}+r^{2}d\Omega_{(d-2)}^{2}, \tag{1}
$$

其中 $d\Omega_{(d-2)}^{2}$ 是单位 $(d-2)$ 维球面 $S^{(d-2)}$ 上的线元。常用的角坐标为 $\theta_{i}\in[0,\;\pi]$ $(i=1,\cdots,d-3)$ 和 $\phi\in[0,\;2\pi]$。度规函数 $f(r)$ 依赖径向坐标 $r$ 和黑洞的其他参数，如质量与电荷。

接下来考察黑洞背景中自由光子的运动。由于所研究的时空具有球对称性，不失一般性，可以将运动限制在赤道超平面上（对 $i=1,\cdots,d-3$ 取 $\theta_{i}=\frac{\pi}{2}$）。光子的 Lagrangian 为

$$
2\mathcal{L}=-f(r)\dot{t}^{2}+\dot{r}^{2}/f(r)+r^{2}\dot{\phi}^{2}. \tag{2}
$$

符号上方的点表示对仿射参数求普通导数。利用这个 Lagrangian，定义为 $p_{\mu}=\frac{\partial\mathcal{L}}{\partial\dot{x}^{\mu}}=g_{\mu\nu}\dot{x}^{\nu}$ 的广义动量可以写成

$$
p_{t} =-f(r)\dot{t}\equiv-E, \tag{3}
$$

$$
p_{\phi} =r^{2}\dot{\phi}\equiv l, \tag{4}
$$

$$
p_{r} =\dot{r}/f(r). \tag{5}
$$

该时空有两个 Killing 矢量场 $\partial_{t}$ 与 $\partial_{\phi}$。因此每条测地线都有两个守恒量 $E$ 和 $l$，分别是光子的能量和轨道角动量。从式 (3)、(4) 容易得到 $t$ 与 $\phi$ 方向的运动方程，

$$
\dot{t} =\frac{E}{f(r)}, \tag{6}
$$

$$
\dot{\phi} =\frac{l}{r^{2}}. \tag{7}
$$

该系统的 Hamiltonian 为

$$
\begin{aligned}
2\mathcal{H} &=2(p_{\mu}\dot{x}^{\mu}-\mathcal{L}) \\
= &-f(r)\dot{t}^{2}+\dot{r}^{2}/f(r)+r^{2}\dot{\phi}^{2} \\
= &-E\dot{t}+l\dot{\phi}+\dot{r}^{2}/f(r)=0.
\end{aligned} \tag{8}
$$

利用 $t$ 和 $\phi$ 方向的运动方程，容易得到径向 $r$ 的运动方程，

$$
\dot{r}^{2}+V_{\mathrm{eff}}=0, \tag{9}
$$

其中有效势为

$$
V_{\mathrm{eff}}=\frac{l^{2}}{r^{2}}f(r)-E^{2}. \tag{10}
$$

由于 $\dot{r}^{2}>0$，光子只允许出现在有效势为负的区域。光子从无穷远入射时，若角动量较小，就会落入黑洞。角动量较大时，光子遇到由 $V_{\mathrm{eff}}=0$ 确定的转向点后会返回无穷远。在两种情形之间存在一个临界情形，从无穷远入射的光子落入圆轨道，绕黑洞一圈又一圈地运行。不过，这种轨道是不稳定的。由于时空具有球对称性，这些圆轨道构成一个称为光子球的球面。确定光子球的条件为

$$
V_{\mathrm{eff}}=0,\quad\frac{\partial V_{\mathrm{eff}}}{\partial r}=0,\quad\frac{\partial^{2}V_{\mathrm{eff}}}{\partial r^{2}}<0. \tag{11}
$$

前两个条件确定光子球半径 $r_{\mathrm{ps}}$ 和临界角动量 $l_{\mathrm{ps}}$。第三个条件保证光子球不稳定。

将有效势 (10) 代入第二个条件，得到半径 $r_{\mathrm{ps}}$ 必须满足的方程，

$$
2f(r_{\mathrm{ps}})-r_{\mathrm{ps}}\partial_{r}f(r_{\mathrm{ps}})=0. \tag{12}
$$

给定度规函数 $f(r)$，求解上述方程即可得到 $r_{\mathrm{ps}}$。再由第一个条件可以得到临界角动量，

$$
u_{\mathrm{ps}}=\frac{l_{\mathrm{ps}}}{E}=\frac{r}{\sqrt{f(r)}}\bigg|_{r_{\mathrm{ps}}}. \tag{13}
$$

第三个条件还与黑洞 QNM 密切相关。不失一般性，以下取 $E=1$。

现在转向 QNM。在 eikonal 极限（$l\gg 1$）下，可用光子球的性质计算 QNM 频率 $\omega_{\mathrm{Q}}$ [19, 27, 28]，

$$
\omega_{\mathrm{Q}}=l\Omega-i\left(n+\frac{1}{2}\right)|\lambda|, \tag{14}
$$

其中 $n$ 和 $l$ 分别是扰动的泛音序数与角动量。另两个量 $\Omega$ 和 $\lambda$ 分别是光子球的角速度与 Lyapunov 指数，可以借助零测地线表示为

$$
\Omega=\frac{\dot{\phi}}{\dot{t}}\bigg|_{r_{\mathrm{ps}}},\quad\lambda=\sqrt{-\frac{V_{\mathrm{eff}}^{\prime\prime}}{2\dot{t}^{2}}}\bigg|_{r_{\mathrm{ps}}}. \tag{15}
$$

注意，$V_{\mathrm{eff}}^{\prime\prime}<0$，因此根号下的量为正。在度规 (1) 的背景下，两者可以表示为

$$
\Omega=\frac{\sqrt{f_{\mathrm{ps}}}}{r_{\mathrm{ps}}}=\frac{1}{l_{\mathrm{ps}}},\quad\lambda=\sqrt{\frac{f_{\mathrm{ps}}(2f_{\mathrm{ps}}-r^{2}_{\mathrm{ps}}f_{\mathrm{ps}}^{\prime\prime})}{2r_{\mathrm{ps}}^{2}}}, \tag{16}
$$

这里使用了式 (12)。给定度规函数，容易求出 $\Omega$ 和 $\lambda$。以 Schwarzschild 黑洞为例，$r_{\mathrm{ps}}=3M$ 且 $l_{\mathrm{ps}}=3\sqrt{3}M$，从而得到 $\Omega=1/3\sqrt{3}M$ 和 $\lambda=1/3\sqrt{3}M$。虽然这个方法适用于较大的 $l$，但在一些 $l$ 较小的情形下仍然准确 [29, 30]。

按照文献 [19, 31]，我们简要回顾上述处理的适用性。众所周知，在 eikonal 极限下，背景 (1) 中的标量、电磁和引力扰动具有相同的行为，因此取标量扰动为例。它满足 Klein–Gordon 方程。分离变量后，径向分波函数 $\Phi_{l}(r)$ 满足 Regge–Wheeler 方程，

$$
\frac{d^{2}\Phi_{l}}{dr_{*}^{2}}-V_{l}\Phi_{l}=0, \tag{17}
$$

其中采用便于计算的龟坐标 $r_{*}$，其范围为 $-\infty$ 到 $+\infty$。势 $V_{l}(r)$ 为

$$
V_{l}(r)=\frac{l(l+d-3)}{r^{2}}f(r)+\frac{(d-2)(d-4)}{4r^{2}}f^{2}(r)+\frac{d-2}{2r}f(r)f^{\prime}(r)-\omega^{2}, \tag{18}
$$

其中 $\omega$ 为扰动频率，可对应于扰动粒子的能量 $E=\hbar\omega$。在 eikonal 极限 $l\gg 1$ 下，式 (18) 右端第二、三项可以忽略，且 $l(l+d-3)\approx l^{2}$，因此势简化为

$$
V_{l}(r)=\frac{l^{2}}{r^{2}}f(r)-\omega^{2}. \tag{19}
$$

可以看到，势 (10) 与 (19) 相同，对应的运动方程也相同。因此，可以采用零测地线方法求 QNM。值得注意的是，这种方法不能推广到渐近 AdS 时空。

## III 四维带电 Reissner–Nordström 黑洞

### III A 热力学与 Davies 点

四维带电 RN 黑洞解由度规 (1) 给出，其度规函数为

$$
f(r)=1-\frac{2M}{r}+\frac{Q^{2}}{r^{2}}. \tag{20}
$$

参数 $M$ 和 $Q$ 分别是黑洞质量与电荷。求解 $f(r)=0$ 即可得到黑洞外、内视界的位置，

$$
r_{\pm}=M\pm\sqrt{M^{2}-Q^{2}}. \tag{21}
$$

对应于事件视界的熵与温度为

$$
S =\pi(M+\sqrt{M^{2}-Q^{2}})^{2}, \tag{22}
$$

$$
T =\frac{M^{2}-Q^{2}+M\sqrt{M^{2}-Q^{2}}}{2\pi(M+\sqrt{M^{2}-Q^{2}})^{3}}. \tag{23}
$$

定电荷热容为

$$
C_{Q}=T\left(\frac{dS}{dT}\right)_{Q}=\frac{2S(S-\pi Q^{2})}{3\pi Q^{2}-S}=\frac{2\pi(M+\sqrt{M^{2}-Q^{2}})^{2}((M+\sqrt{M^{2}-Q^{2}})^{2}-Q^{2})}{3Q^{2}-(M+\sqrt{M^{2}-Q^{2}})^{2}}. \tag{24}
$$

图 1 给出了热容 $C_{Q}$。显然，电荷较小时 $C_{Q}$ 为负，与 Schwarzschild 黑洞一样，表明黑洞在热力学上不稳定。电荷较大时 $C_{Q}$ 转为正值，黑洞在热力学上稳定。两种情形之间，热容在以下位置发散，

$$
Q_{\mathrm{D}}=\frac{\sqrt{3}}{2}M\approx 0.8660M, \tag{25}
$$

这就是 Davies 点。Davies [6–8] 表明，该发散点标志着黑洞在热力学不稳定相与稳定相之间的相变。

![Heatcap_1](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/Heatcap_1.png)

*图 1　四维带电 RN 黑洞的热容 $C_{Q}$ 随 $Q$ 的变化。热容在 $Q_{\mathrm{D}}/M=\frac{\sqrt{3}}{2}$ 处发散。*

### III B 准正规模与 Davies 点

文献 [13] 中，Jing 和 Pan 利用 QNM 研究了 Davies 点。他们提出，黑洞经过这一相变点时，复 $\omega_{Q}$ 平面中的 QNM 轨迹开始呈现类螺旋形。当给定的泛音序数和角量子数超过临界值时，QNM 频率的实部和虚部都会成为黑洞电荷的振荡函数。这为热力学相变提供了一种动力学探针。然而，在文献 [19] 中，Cardoso 等人认为这一结果可能是数值上的巧合。尽管如此，文献 [15] 进一步证实了黑洞热力学性质与动力学性质之间的这种关系。下面我们对它进行详细的解析检验。

如文献 [13] 所示，该关系仅在泛音序数较大时成立。本文在 eikonal 极限 $n\sim l\gg 1$ 下工作，因此这一条件自然得到满足。对于带电黑洞，求解式 (12) 可得光子球半径，

$$
r_{\mathrm{ps}}=\frac{1}{2}\left(3M+\sqrt{9M^{2}-8Q^{2}}\right). \tag{26}
$$

对于 $Q=0$ 的 Schwarzschild 黑洞，有 $r_{\mathrm{ps}}=3M$。对极端带电黑洞 $Q=M$，光子球位于 $r=2M$。将 $r_{\mathrm{ps}}$ 代入式 (16)，得到光子球的角速度和 Lyapunov 指数，

$$
\Omega =\frac{1}{3M+\sqrt{9M^{2}-8Q^{2}}}\sqrt{2+\frac{M(\sqrt{9M^{2}-8Q^{2}}-3M)}{2Q^{2}}}, \tag{27}
$$

$$
\lambda =\frac{4\sqrt{\left(M(3M+\sqrt{9M^{2}-8Q^{2}})-2Q^{2}\right)\left(3M(3M+\sqrt{9M^{2}-8Q^{2}})-8Q^{2}\right)}}{M\left(3M+\sqrt{9M^{2}-8Q^{2}}\right)^{3}}. \tag{28}
$$

在小电荷极限下，有

$$
\Omega \sim\frac{1}{3\sqrt{3}M}+\frac{Q^{2}}{18\sqrt{3}M^{3}}+\mathcal{O}(Q^{4}), \tag{29}
$$

$$
\lambda \sim\frac{1}{3\sqrt{3}M}+\frac{Q^{2}}{54\sqrt{3}M^{3}}+\mathcal{O}(Q^{4}). \tag{30}
$$

文献 [19] 表明，越过 Davies 点时，复 $\omega_{Q}$ 平面上会出现类螺旋形轨迹。我们希望检验这一结果。在 $\Omega$–$\lambda$ 平面中显示这种行为较为方便，结果见图 2。显然，随着电荷 $Q$ 增大，$Q$ 达到某个值时会出现类螺旋形轨迹。为看得更清楚，图 3 给出了随电荷 $Q$ 变化的角速度 $\Omega$（上方红线）和 Lyapunov 指数 $\lambda$（下方蓝线）。有意思的是，$\Omega$ 是 $Q$ 的单调递增函数。而 $\lambda$ 起初随电荷缓慢上升，在某个 $Q$ 值处达到极大，之后下降。因此，$\Omega$ 和 $\lambda$ 都没有振荡，这与文献 [13] 不同。此外，$\Omega$–$\lambda$ 平面上的类螺旋形是 $\lambda$ 的非单调行为所致，其起点对应 $\lambda$ 的极大值。简单计算得

$$
Q_{\mathrm{S}}=\frac{\sqrt{51-3\sqrt{33}}}{8}M\approx 0.7264M. \tag{31}
$$

因此，类螺旋形的起点小于式 (25) 给出的 Davies 点。两者相差约 16%。

总之，对于带电 RN 黑洞，Davies 点与类螺旋形起点不同。因此，文献 [13] 提出的黑洞热力学与动力学之间的关系并不精确。不过，类螺旋形仍可反映热力学相变或 Davies 点的存在。我们还注意到，在所有带电 RN 黑洞中，电荷为式 (31) 中 $Q_{\mathrm{S}}$ 的黑洞具有最快的弛豫率 [32]。

![OmegaLambda_2](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/OmegaLambda_2.png)

*图 2　$\Omega$–$\lambda$ 平面中的角速度和 Lyapunov 指数。黑色箭头指向电荷 $Q$ 增大的方向。*

![LOQ_3](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/LOQ_3.png)

*图 3　角速度 $\Omega$（上方红线）与 Lyapunov 指数 $\lambda$（下方蓝线）随电荷 $Q$ 的变化。*

### III C 新关系

如上所示，文献 [13] 给出的关系是近似的。这里考察是否存在一种新的精确关系。

在近期的工作 [23, 24] 中，我们发现了 AdS 黑洞的零测地线与液–气型热力学相变之间的联系。受此启发，我们希望把这一方法应用于带电 RN 黑洞，以探测零测地线与 Davies 点的关系。

由式 (26)，可以用光子球半径表示黑洞质量，

$$
M=\frac{2Q^{2}+r_{\mathrm{ps}}^{2}}{3r_{\mathrm{ps}}}. \tag{32}
$$

把它代入式 (23)，温度可以写为

$$
T=\frac{3r_{\mathrm{ps}}\sqrt{(r_{\mathrm{ps}}^{2}-Q^{2})(r_{\mathrm{ps}}^{2}-4Q^{2})}\left(\sqrt{(r_{\mathrm{ps}}^{2}-Q^{2})(r_{\mathrm{ps}}^{2}-4Q^{2})}+(2Q^{2}+r_{\mathrm{ps}}^{2})\right)}{2\pi\left(8Q^{4}-Q^{2}r_{\mathrm{ps}}^{2}+2r_{\mathrm{ps}}^{4}+2(2Q^{2}+r_{\mathrm{ps}}^{2})\sqrt{(r_{\mathrm{ps}}^{2}-Q^{2})(r_{\mathrm{ps}}^{2}-4Q^{2})}\right)^{3/2}}. \tag{33}
$$

用 $r_{\mathrm{ps}}$ 和 $Q$ 表示的角速度与 Lyapunov 指数为

$$
\Omega =\frac{\sqrt{r_{\mathrm{ps}}^{2}-Q^{2}}}{\sqrt{3}r_{\mathrm{ps}}^{2}}, \tag{34}
$$

$$
\lambda =\frac{\sqrt{(r_{\mathrm{ps}}^{2}-Q^{2})(r_{\mathrm{ps}}^{2}-2Q^{2})}}{\sqrt{3}r_{\mathrm{ps}}^{3}}. \tag{35}
$$

在图 4 中，我们分别把温度 $T$ 画成 $\Omega$ 和 $\lambda$ 的函数。图 4(a)、(b) 显示，温度在两种情形下有类似的行为。温度起初随 $\Omega$ 或 $\lambda$ 增加，达到极大值后便下降。因而温度极大值将两个不同的黑洞相分开。在温度极大处，各参数为

$$
T_{\mathrm{M}}=\frac{1}{6\sqrt{3}\pi Q},\quad\Omega_{\mathrm{M}}=\frac{1}{2Q}\sqrt{\frac{2\sqrt{3}}{3}-1},\quad\lambda_{\mathrm{M}}=\frac{1}{2Q}\sqrt{3-\frac{5}{\sqrt{3}}}. \tag{36}
$$

相应的光子球半径是

$$
r_{\mathrm{psM}}=(1+\sqrt{3})Q. \tag{37}
$$

最后利用式 (26)，得到温度极大值对应的点，

$$
Q_{\mathrm{M}}=\frac{\sqrt{3}}{2}M. \tag{38}
$$

显然，该点与热容发散的 Davies 点 (25) 完全重合。

![TOmega_4a](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/TOmega_4a.png)

![Tlambda_4b](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/Tlambda_4b.png)

*图 4　四维带电 RN 黑洞的 (a) $T$ 随 $\Omega$ 的变化和 (b) $T$ 随 $\lambda$ 的变化。*

总之，我们发现黑洞热力学与动力学之间存在一个新关系。相变点，即 Davies 点，恰好位于 $T$–$\Omega$ 或 $T$–$\lambda$ 平面上温度的极大处。这可能为精确探测 Davies 点提供一种新的动力学方法。

## IV 更高维的带电 Reissner–Nordström 黑洞

对于 $d$ 维带电黑洞，线元与式 (1) 同形，度规函数由下式给出，

$$
f(r)=1-\frac{m}{r^{d-3}}+\frac{q^{2}}{r^{2(d-3)}}. \tag{39}
$$

参数 $m$ 和 $q$ 与黑洞质量 $M$ 和电荷 $Q$ 的关系为

$$
m =\frac{16\pi M}{(d-2)A_{d-2}},\quad \tag{40}
$$

$$
q =\frac{8\pi Q}{\sqrt{2(d-2)(d-3)A_{d-2}}}, \tag{41}
$$

其中 $A_{d-2}=2\pi^{(d-1)/2}/\Gamma\left((d-1)/2\right)$ 是单位 ($d-2$) 维球面的面积。视界位于 $f(r)=0$ 的根处，

$$
r_{\pm}^{d-3}=\frac{1}{2}\left(m\pm\sqrt{m^{2}-4q^{2}}\right). \tag{42}
$$

与四维情形类似，更高维黑洞在 $q/m<\frac{1}{2}$ 时有两个视界，在 $q/m=\frac{1}{2}$ 时有一个视界，在 $q/m>\frac{1}{2}$ 时没有视界。外视界对应的温度与熵为

$$
T =\frac{(d-3)(r_{+}^{2d}-q^{2}r_{+}^{6})}{4\pi r_{+}^{2d+1}}, \tag{43}
$$

$$
S =\frac{A_{d-2}r_{+}^{d-2}}{4}. \tag{44}
$$

电荷 $Q$ 固定时，热容为

$$
C_{Q}=\frac{A_{d-2}(d-2)(r_{+}^{2d}-q^{2}r_{+}^{6})}{4(2d-5)q^{2}r_{+}^{8-d}-4r_{+}^{d+2}}. \tag{45}
$$

这一热容的行为与四维黑洞类似。电荷较小时，$C_{Q}$ 为负，电荷较大时，$C_{Q}$ 变为正值。此外，$C_{Q}$ 在下列位置发散，

$$
q^{2}=\frac{r_{+}^{2(d-3)}}{2d-5}. \tag{46}
$$

表 I 列出了 $d=5$ 至 $10$ 的 Davies 点。

求解式 (12) 可得光子球半径，

$$
r_{\mathrm{ps}}^{d-3}=\frac{4\pi}{(d-2)A_{d-2}}\left((d-1)M+\sqrt{(d-1)^{2}M^{2}-\frac{2(d-2)^{2}Q^{2}}{d-3}}\right). \tag{47}
$$

此外，角速度和 Lyapunov 指数为

$$
\Omega^{2} =\frac{1+q^{2}r_{\mathrm{ps}}^{6-2d}-mr_{\mathrm{ps}}^{3-d}}{r_{\mathrm{ps}}^{2}}, \tag{48}
$$

$$
\lambda^{2} =\frac{(q^{2}r_{\mathrm{ps}}^{6}+r_{\mathrm{ps}}^{2d}-mr_{\mathrm{ps}}^{d+3})(2r_{\mathrm{ps}}^{2d}-2(d-2)(2d-7)q^{2}r_{\mathrm{ps}}^{6}+(d-1)(d-4)mr_{\mathrm{ps}}^{d+3})}{2r_{\mathrm{ps}}^{2(2d+1)}}. \tag{49}
$$

图 5 分别给出了时空维数 $d=5$ 至 $10$ 时 $\Omega$–$\lambda$ 平面内的角速度与 Lyapunov 指数。与 $d=4$ 不同，更高维黑洞没有类螺旋形轨迹，角速度 $\Omega$ 是 $\lambda$ 的单调递减函数。为了进一步理解这一结果，图 6 给出了角速度和 Lyapunov 指数随黑洞电荷的变化。显然，随着电荷 $Q$ 增大，$\Omega$ 增大而 $\lambda$ 减小。两者都是电荷 $Q$ 的单调函数，因此更高维带电黑洞没有类螺旋形轨迹。另一方面，文献 [15] 发现，对具有压扁视界的五维带电 Kaluza–Klein 黑洞，QNM 在 Davies 点附近呈类螺旋形。这可能是非零 Kaluza–Klein 参数所致。

![omelamba5_5a](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/omelamba5_5a.png)

![omelambb6_5b](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/omelambb6_5b.png)

![omelambc7_5c](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/omelambc7_5c.png)

![omelambd8_5d](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/omelambd8_5d.png)

![omelambe9_5e](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/omelambe9_5e.png)

![omelambf10_5f](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/omelambf10_5f.png)

*图 5　$\Omega$–$\lambda$ 平面内的角速度 $\Omega$ 与 Lyapunov 指数 $\lambda$。黑洞电荷 $Q$ 从右下向左上增大。对 $d=$5 至 10，电荷上限分别为 1、$\frac{2}{\sqrt{3}}$、$\sqrt{\frac{3}{2}}$、$2\sqrt{\frac{2}{5}}$、$\sqrt{\frac{5}{3}}$、$2\sqrt{\frac{3}{7}}$ 和 $\frac{\sqrt{7}}{2}$。(a) $d=5$。(b) $d=6$。(c) $d=7$。(d) $d=8$。(e) $d=9$。(f) $d=10$。*

![VelocityQ_6a](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/VelocityQ_6a.png)

![LambdaQ_6b](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/LambdaQ_6b.png)

*图 6　角速度与 Lyapunov 指数随黑洞电荷的变化。各曲线从下到上对应时空维数 $d=5$ 至 $10$。(a) $\Omega$ 随 $Q$ 的变化。(b) $\lambda$ 随 $Q$ 的变化。*

![TQ_7a](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/TQ_7a.png)

![TLambda_7b](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/TLambda_7b.png)

*图 7　(a) $T$ 随 $\Omega$ 的变化。(b) $T$ 随 $\lambda$ 的变化。各曲线从下到上对应时空维数 $d=5$ 至 $10$。*

上一节给出了四维时空中黑洞热力学与动力学之间的一个新关系。温度在 $T$–$\Omega$ 或 $T$–$\lambda$ 平面上有极大值，且极大点对应 Davies 点。这里我们考察这一性质在更高维时空中是否成立。为此，图 7 分别给出温度 $T$ 随 $\Omega$ 和 $\lambda$ 的变化。有趣的是，与四维情形类似，对 $d=5$ 至 $10$，两幅图中的温度都出现了极大值。由这些温度极大值可得对应的电荷 $Q_{\mathrm{M}}$。表 I 列出了 $d=5$ 至 $10$ 的温度极大值对应的参数。从表中清楚可见，对 $d=5$ 至 $10$，Davies 点与 $Q_{\mathrm{M}}$ 完全重合。因此，上文提出的关系对更高维黑洞也成立。

|  | $d$=5 | $d$=6 | $d$=7 | $d$=8 | $d$=9 | $d$=10 |
| --- | --- | --- | --- | --- | --- | --- |
| $Q_{\mathrm{D}}/M$ | 0.8607 | 0.8101 | 0.7589 | 0.7136 | 0.6744 | 0.6404 |
| $Q_{\mathrm{M}}$/M | 0.8607 | 0.8101 | 0.7589 | 0.7136 | 0.6744 | 0.6404 |
| $r_{\mathrm{psM}}/Q^{\frac{1}{d-3}}$ | 1.3189 | 1.1085 | 1.0497 | 1.0361 | 1.0410 | 1.0547 |
| $T_{\mathrm{M}}Q^{\frac{1}{d-3}}$ | 0.1404 | 0.2552 | 0.3593 | 0.4528 | 0.5373 | 0.6146 |
| $\Omega_{\mathrm{M}}Q^{\frac{1}{d-3}}$ | 0.5240 | 0.6916 | 0.7735 | 0.8130 | 0.8301 | 0.8349 |
| $\lambda_{\mathrm{M}}Q^{\frac{1}{d-3}}$ | 0.6897 | 1.1478 | 1.5033 | 1.7806 | 2.0017 | 2.1820 |

*表 I　更高维带电 RN 黑洞的 Davies 点，以及温度 $T_{\mathrm{M}}$ 取极大值时对应的参数。*

## V 带电 Reissner–Nordström–de Sitter 黑洞

近年来，dS 时空中的强宇宙监督受到广泛关注 [33–42]。许多工作通过计算不同类型扰动的 QNM，表明带电 RN–dS 黑洞可能违反强宇宙监督。特别是，文献 [33] 将带电 RN–dS 黑洞的 QNM 分为三个族，即光子球模、dS 模和近极端模。因此，值得计算光子球模所对应的角速度和 Lyapunov 指数，检验上一节给出的关系。

这里仅考虑四维时空。带电 RN–dS 黑洞解同样由度规 (1) 描述，其度规函数为

$$
f(r)=1-\frac{2M}{r}+\frac{Q^{2}}{r^{2}}-\frac{\Lambda}{3}r^{2}. \tag{50}
$$

其中 $\Lambda$ 是宇宙学常数，在 dS 时空中取正值。此时事件视界之外还有一个宇宙学视界，两者都可通过求解 $f(r)=0$ 得到。此外，质量 $M$ 可以用事件视界的半径 $r_{+}$ 表示，

$$
M=\frac{3Q^{2}+3r_{+}^{2}-r_{+}^{4}\Lambda}{6r_{+}}. \tag{51}
$$

事件视界所对应的黑洞熵仍为其面积的四分之一，即 $S=A/4=\pi r_{+}^{2}$。因此，质量还可写成

$$
M=\frac{3\pi^{2}Q^{2}+3\pi S-S^{2}\Lambda}{6\pi^{3/2}S^{1/2}}. \tag{52}
$$

类似地，事件视界的温度为

$$
T=\frac{-\pi^{2}Q^{2}+\pi S-S^{2}\Lambda}{4(\pi S)^{3/2}}. \tag{53}
$$

固定电荷 $Q$ 与宇宙学常数 $\Lambda$ 时，热容为

$$
C_{Q,\Lambda}=\frac{2S(\pi^{2}Q^{2}-\pi S+S^{2}\Lambda)}{-3\pi^{2}Q^{2}+\pi S+S^{2}\Lambda}. \tag{54}
$$

注意，$C_{Q,\Lambda}$ 在 $T=0$ 时恰好为零，对应极端黑洞。这个热容在分母为零时发散，即

$$
S=\frac{\pi(\sqrt{1+12Q^{2}\Lambda}-1)}{2\Lambda}. \tag{55}
$$

这正是 Davies 点。把该条件代入式 (52)，可得 Davies 点的另一种形式，

$$
\Lambda M^{2}=\frac{2}{9}\left(\sqrt{12Q^{2}\Lambda+1}-1\right), \tag{56}
$$

或写成

$$
\left(\frac{Q_{\mathrm{D}}}{M}\right)^{2}=\frac{3}{4}+\frac{27}{16}\Lambda M^{2}. \tag{57}
$$

显然，当宇宙学常数 $\Lambda\rightarrow 0$ 时，结果退化为式 (25) 的 RN 黑洞情形。值得注意的是，此处的 Davies 点表达式 (57) 与文献 [8] 的写法有别。该文对应方程右端第二项的系数为 $\frac{81}{16}$，此处为 $\frac{27}{16}$。这是因为 Davies 作了变换 $\Lambda\rightarrow 3\Lambda$，因此两个结果一致。

现在考察带电 dS 黑洞的零测地线。求解式 (12) 得到光子球半径，

$$
r_{\mathrm{ps}}=\frac{1}{2}\left(3M+\sqrt{9M^{2}-8Q^{2}}\right). \tag{58}
$$

有趣的是，这恰好与无宇宙学常数的渐近平直情形的式 (26) 同形。原因容易理解。由式 (10) 可见，宇宙学常数 $\Lambda$ 项只给有效势贡献一个常数项。光子球由求解 $\partial_{r}V_{\mathrm{eff}}=0$ 得到。求导后，度规函数 $f(r)$ 中 $\Lambda$ 的影响消失，所以得到与渐近平直情形同形的光子球半径。不过，应当注意这里的质量 $M$ 确实依赖宇宙学常数，见式 (52)。

利用式 (58)，可以进一步得到角速度和 Lyapunov 指数，

$$
\Omega =\frac{\sqrt{-9M^{2}\left(4\Lambda Q^{2}+1\right)+3M\sqrt{9M^{2}-8Q^{2}}\left(1-4\Lambda Q^{2}\right)+4Q^{2}\left(4\Lambda Q^{2}+3\right)}}{\sqrt{6}Q\left(\sqrt{9M^{2}-8Q^{2}}+3M\right)}, \tag{59}
$$

$$
\begin{aligned}
\lambda &=\frac{4\sqrt{8Q^{2}-3M\left(\sqrt{9M^{2}-8Q^{2}}+3M\right)}}{\sqrt{3}\left(\sqrt{9M^{2}-8Q^{2}}+3M\right)^{3}}\\
 &\times\sqrt{81\Lambda M^{4}-9M^{2}\left(8\Lambda Q^{2}+1\right)+3M\sqrt{9M^{2}-8Q^{2}}\left(9\Lambda M^{2}-4\Lambda Q^{2}-1\right)+8\Lambda Q^{4}+6Q^{2}}.
\end{aligned} \tag{60}
$$

图 8 给出了 $\Lambda M^{2}=0.01,0.05,0.1$ 时 $\Omega$–$\lambda$ 平面内角速度和 Lyapunov 指数的变化。固定 $\Lambda M^{2}$ 时，平面内显然存在类螺旋形轨迹，与渐近平直情形类似。这种形状仍由 $\lambda$ 的非单调性造成，$\Omega$ 则保持单调。图 9 更清楚地展示了这些行为。当 $\Lambda M^{2}=0.01,0.05,0.1$ 时，类螺旋形轨迹起点的电荷 $Q_{\mathrm{S}}/M$ 分别为 0.7684、0.8862、0.9716，对应的 Davies 点 $Q_{\mathrm{D}}/M$ 分别为 0.8757、0.9134、0.9585。因此，类螺旋形轨迹的起点与 Davies 点不重合。

![OmeLamds_8](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/OmeLamds_8.png)

*图 8　带电 RN–dS 黑洞在 $\Lambda M^{2}=0.01$（实线）、0.05（虚线）、0.1（点线）时，$\Omega$–$\lambda$ 平面内的角速度和 Lyapunov 指数。*

![OQds_9a](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/OQds_9a.png)

![LQds_9b](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/LQds_9b.png)

*图 9　角速度和 Lyapunov 指数随黑洞电荷的变化。曲线由上至下分别对应 $\Lambda M^{2}=0.01,0.05,0.1$。*

![Tome_10a](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/Tome_10a.png)

![TLam_10b](/notes/文章整理/QNM与黑洞热力学/arXiv-1909.11911v1/Figs/TLam_10b.png)

*图 10　温度 $T$ 随 $\Omega$ 和 $\lambda$ 的变化。曲线由上至下分别对应 $\Lambda Q^{2}=0.01,0.05,0.1$。(a) $T$–$\Omega$。(b) $T$–$\lambda$。*

图 10 分别给出了温度随 $\Omega$ 和 $\lambda$ 的变化。每个固定的 $\Lambda Q^{2}$ 都对应一个局部极大值。随着 $\Lambda Q^{2}$ 增大，极大值降低，极大点移向较小的 $\Omega$ 或 $\lambda$。温度极大处的各参数值列于表 II。显然，Davies 点与类螺旋形轨迹的起点并不重合。$\Lambda$ 较小时，$Q_{\mathrm{S}}$ 小于 $Q_{\mathrm{D}}$。不过，随着 $\Lambda$ 增大，$Q_{\mathrm{S}}$ 比 $Q_{\mathrm{D}}$ 增长得更快。例如，对 $\Lambda Q^{2}=0.1$，$Q_{\mathrm{S}}$ 将大于 $Q_{\mathrm{D}}$。另一方面，极大值对应的电荷 $Q_{\mathrm{M}}$ 与式 (57) 给出的 Davies 点 $Q_{\mathrm{D}}$ 完全重合。这进一步证实了第 III C 节给出的黑洞热力学与动力学之间的新关系。总之，这一猜想对渐近平直时空和渐近 dS 时空均适用。

|  | $\Lambda Q^{2}$=0.01 | $\Lambda Q^{2}$=0.05 | $\Lambda Q^{2}$=0.1 |
| --- | --- | --- | --- |
| $Q_{\mathrm{D}}/M$ | 0.8786 | 0.9216 | 0.9650 |
| $Q_{\mathrm{S}}$/M | 0.7906 | 0.9085 | 0.9774 |
| $Q_{\mathrm{M}}$/M | 0.8786 | 0.9216 | 0.9650 |
| $r_{\mathrm{psM}}/Q$ | 2.6639 | 2.4333 | 2.1996 |
| $T_{\mathrm{M}}Q$ | 0.0293 | 0.0240 | 0.0176 |
| $\Omega_{\mathrm{M}}Q$ | 0.1924 | 0.1736 | 0.1460 |
| $\lambda_{\mathrm{M}}Q$ | 0.1631 | 0.1412 | 0.1118 |

*表 II　带电 RN–dS 黑洞的 Davies 点与类螺旋形轨迹起点所对应的电荷。其他参数值对应温度 $T_{\mathrm{M}}$ 的极大值。*

## VI 结论与讨论

本文考察了 QNM 类螺旋形轨迹与 Davies 点的关系。在 Davies 点处，黑洞在热力学稳定相与不稳定相之间发生相变。

首先，我们简要回顾了 QNM 与光子球的联系。在 eikonal 极限下，这一联系被认为非常准确，让我们可以从光子球出发求黑洞的 QNM。然后，利用黑洞光子球的参数来表示分别对应 QNM 实部和虚部的角速度和 Lyapunov 指数。对四维或更高维的带电 RN 与 RN–dS 黑洞，这一分析可以解析地或精确地进行，因此能够精确地检验我们预期的关系。

对四维带电 RN 黑洞，$\Omega$–$\lambda$ 平面上有简单的类螺旋形轨迹。这是因为黑洞电荷 $Q$ 变化时，Lyapunov 指数 $\lambda$ 有极大值，而角速度 $\Omega$ 则随黑洞电荷单调增大。这与文献 [13] 的数值结果很不一样。该文中 $\Omega$ 和 $\lambda$ 都是电荷的非单调函数，由此在 $\Omega$–$\lambda$ 平面上产生明显的类螺旋形。该文作者认为 Davies 点与类螺旋形的起点有关，数值结果显示两者非常接近，暗示存在对应关系。我们也对这一问题进行了详细的解析检验。结果表明，类螺旋形的起点为 $Q_{\mathrm{S}}=\frac{\sqrt{51-3\sqrt{33}}}{8}M\approx 0.7264M$，与 Davies 点 $Q_{\mathrm{D}}=\frac{\sqrt{3}}{2}\approx 0.8660M$ 相差约 16%。因此，两点并不完全重合。不过，我们进一步研究了黑洞温度随角速度和 Lyapunov 指数的变化，两幅图中的温度都明显具有局部极大值。更有意思的是，解析结果显示这一极大点恰好与 Davies 点重合。这显示 Davies 点与 $T$–$\Omega$ 和 $T$–$\lambda$ 平面上的温度极大值存在关联。由于 $\Omega$ 和 $\lambda$ 都与黑洞 QNM 对应，这可能给出黑洞热力学与动力学之间的精确对应。

我们还将研究推广到更高维时空。与四维不同，一个有意思的结果是 $\Omega$–$\lambda$ 平面上没有类螺旋形轨迹，因而 Davies 点与类螺旋形之间的联系完全消失。所幸，我们提出的 Davies 点与 $T$–$\Omega$、$T$–$\lambda$ 平面上温度极大值的关系，对更高维带电黑洞仍然成立。

此外，将研究应用于 dS 时空中的带电 RN 黑洞，得到的结果与渐近平直时空类似。我们发现，Davies 点、类螺旋形起点以及 $T$–$\Omega$ 和 $T$–$\lambda$ 平面中的温度极大值都随宇宙学常数增大而增大。正如预期，Davies 点与类螺旋形的起点并不重合。Davies 点则恰好与温度极大点重合，进一步证实了这个新关系在 dS 时空中也成立。

在结束前，我们还想作几点说明。第一，至少在 eikonal 极限下，Davies 点与 QNM 类螺旋形轨迹之间没有精确的联系。第二，Davies 点与 $T$–$\Omega$、$T$–$\lambda$ 平面上温度的极大值之间存在非平凡而精确的关系。黑洞热力学与动力学之间其他可能的关系也值得探索。随着 LIGO 与 Virgo 合作组进一步直接探测引力波，或许能借助这些关系检验黑洞热力学。

## 致谢

感谢 Qiyuan Pan 教授和 Robert B. Mann 教授的有益讨论。本研究得到国家自然科学基金（项目编号 11675064、11875151、11522541）的资助。S.-W. Wei 还得到国家留学基金委奖学金（CSC，201806185016）的资助，赴滑铁卢大学访问。

## 参考文献

- [1] B. P. Abbott et al (Virgo, LIGO Scientific), Observation of gravitational waves from a binary black hole merger, Phys. Rev. Lett. 116, 061102 (2016), [arXiv:1602.03837 [gr-qc]].
- [2] S. W. Hawking, Particle creation by black holes, Commun. Math. Phys. 43, 199 (1975).
- [3] J. Bekenstein, Black holes and the second law, Lett. Nuovo Cim. 4, 737 (1972).
- [4] J. D. Bekenstein, Black holes and entropy, Phys. Rev. D 7, 2333 (1973).
- [5] J. M. Bardeen, B. Carter, and S. Hawking, The four laws of black hole mechanics, Commun. Math. Phys. 31, 161 (1973).
- [6] P. C. W. Davies, The thermodynamic theory of black holes, Proc. Roy. Soc. Lond. A 353, 499 (1977).
- [7] P. C. W. Davies, Thermodynamics of black holes, Rep. Prog. Phys. 41, 1313 (1978).
- [8] P. C. W. Davies, Thermodynamic phase transitions of Kerr-Newman black holes in de Sitter space, Class. Quant. Grav. 6, 1909 (1989).
- [9] G. Koutsoumbas, S. Musiri, E. Papantonopoulos, and G. Siopsis, Quasi-normal modes of electromagnetic perturbations of four-dimensional topological black holes with scalar hair, J. High Energy Phys. 0610, 006 (2006), [arXiv:hep-th/0606096].
- [10] G. Koutsoumbas, E. Papantonopoulos, and G. Siopsis, phase transitions in charged topological-AdS black holes, J. High Energy Phys. 0805, 107 (2008), [arXiv:0801.4921 [hep-th]].
- [11] J. Shen, B. Wang, C. Y. Lin, R. G. Cai, and R. K. Su, The phase transition and the quasi-normal modes of black holes, J. High Energy Phys. 0707, 037 (2007), [arXiv:hep-th/0703102].
- [12] X. P. Rao, B. Wang, and G. H. Yang, Quasinormal modes and phase transition of black holes, Phys. Lett. B 649, 472 (2007), [arXiv:0712.0645 [gr-qc]].
- [13] J. Jing and Q. Pan, Quasinormal modes and second order thermodynamic phase transition for Reissner-Nordström black hole, Phys. Lett. B 660, 13 (2008), [arXiv:0802.0043 [gr-qc]].
- [14] E. Berti and V. Cardoso, Quasinormal modes and thermodynamic phase transitions, Phys. Rev. D 77, 087501 (2008), [arXiv:0802.1889 [hep-th]].
- [15] X. He, S.-Chen, B. Wang, R.-G. Cai, and C.-Y. Lin, Quasinormal modes in the background of charged Kaluza-Klein black hole with squashed horizons, Phys. Lett. B 665, 392 (2008), [arXiv:0802.2449 [hep-th]].
- [16] X. He, B. Wang, and S. Chen, Quasinormal modes of charged squashed Kaluza-Klein black holes in the G?del Universe, Phys. Rev. D 79, 084005 (2009), [arXiv:0811.2322 [gr-qc]].
- [17] K. Lin, J. Li, and N. Yang, Dynamical behavior and nonminimal derivative coupling scalar field of Reissner-Nordstroem black hole with a global monopole, Gen. Rel. Grav. 43 (2011).
- [18] Q.-Y. Pan and R.-K. Su, Quasinormal Modes of Phantom Scalar Perturbation in Background of Reissner-Nordstrom Black Hole, Commun. Theor. Phys. 55, 221 (2011).
- [19] V. Cardoso, A. S. Miranda, E. Berti, H. Witek, and V. T. Zanchin, Geodesic stability, Lyapunov exponents and quasinormal modes, Phys. Rev. D 79, 064016 (2009), [arXiv:0812.1806 [hep-th]].
- [20] I. Z. Stefanov, S. S. Yazadjiev, and G. G. Gyulchev, Connection between black-hole quasinormal modes and lensing in the strong deflection limit, Phys. Rev. Lett. 104, 251103 (2010), [arXiv:1003.1609 [gr-qc]].
- [21] S.-W. Wei and Y.-X. Liu, Establishing a universal relation between gravitational waves and black hole lensing, Phys. Rev. D 89, 047502 (2014), [arXiv:1309.6375 [gr-qc]].
- [22] D. Kubiznak and R. B. Mann, $P$-$V$ criticality of charged AdS black holes, J. High Energy Phys. 1207, 033 (2012), [arXiv:1205.0559 [hep-th]].
- [23] S.-W. Wei and Y.-X. Liu, Photon orbits and thermodynamic phase transition of $d$-dimensional charged AdS black holes, Phys. Rev. D 97, 104027 (2018), [arXiv:1711.01522 [gr-qc]].
- [24] S.-W. Wei, Y.-X. Liu, and Y.-Q. Wang, Probing the relationship between the null geodesics and thermodynamic phase transition for rotating Kerr-AdS black holes, Phys. Rev. D 99, 044013 (2019), [arXiv:1807.03455 [gr-qc]].
- [25] Y.-M. Xu, H.-M. Wang, Y.-X. Liu, and S.-W. Wei, Photon sphere and reentrant phase transition of charged Born-Infeld-AdS black holes, [arXiv:1906.03334 [gr-qc]].
- [26] C. Bhamidipati and S. Mohapatra, Circular geodesics and phase transitions of charged black holes in AdS, Phys. Lett. B 791, 367 (2019), [arXiv:1805.05088 [hep-th]].
- [27] C. J. Goebel, Comments on the “vibrations” of a black hole, Astrophys. J. 172, L95 (1972).
- [28] B. Mashhoon, Stability of charged rotating black holes in the eikonal approximation, Phys. Rev. D 31, 290 (1985).
- [29] S. Iyer, Black-hole normal modes: A WKB approach. II. Schwarzschild black holes, Phys. Rev. D 35, 3632 (1987).
- [30] E. Berti and K. D. Kokkotas, Quasinormal modes of Kerr-Newman black holes: coupling of electromagnetic and gravitational perturbations, Phys. Rev. D 71, 124008 (2005), [arXiv:gr-qc/0502065].
- [31] Y. Decanini, A. Folacci, and B. Raffaelli, Unstable circular null geodesics of static spherically symmetric black holes, Regge poles and quasinormal frequencies, Phys. Rev. D 81, 104039 (2010), [arXiv:1002.0121 [gr-qc]].
- [32] S. Hod, The Reissner-Nordström black hole with the fastest relaxation rate, Eur. Phys. J. C 78, 935 (2018), [arXiv:1812.01014 [gr-qc]].
- [33] V. Cardoso, J. L. Costa, K. Destounis, P. Hintz, and A. Jansen, Quasinormal modes and strong cosmic censorship, Phys. Rev. Lett. 120, 031103 (2018), [arXiv:1711.10502 [gr-qc]].
- [34] S. Hod, Strong cosmic censorship in charged black-hole spacetimes: As strong as ever, Nucl.Phys. B 941, 636 (2019), [arXiv:1801.07261 [gr-qc]].
- [35] O. J. C. Dias, H. S. Reall, and J. E. Santos, Strong cosmic censorship: taking the rough with the smooth, J. High Energy Phys. 1810, 001 (2018), [arXiv:1808.02895 [gr-qc]].
- [36] V. Cardoso, J. L. Costa, K. Destounis, P. Hintz, and A. Jansen, Strong cosmic censorship in charged black-hole spacetimes: still subtle, Phys. Rev. D 98, 104007 (2018), [arXiv:1808.03631 [gr-qc]].
- [37] Y. Mo, Y. Tian, B. Wang, H. Zhang, and Z. Zhong, Strong cosmic censorship for the massless charged scalar field in the Reissner-Nordstrom-de Sitter spacetime, Phys. Rev. D 98, 124025 (2018), [arXiv:1808.03635 [gr-qc]].
- [38] O. J. C. Dias, H. S. Reall, and J. E. Santos, Strong cosmic censorship for charged de Sitter black holes with a charged scalar field, Class. Quant. Grav. 36, 045005 (2019), [arXiv:1808.04832 [gr-qc]].
- [39] R. Luna, M. Zilhao, V. Cardoso, J. L. Costa, and J. Natario, Strong cosmic censorship: The nonlinear story, Phys. Rev. D 99, 064014 (2019), [arXiv:1810.00886 [gr-qc]].
- [40] B. Ge, J. Jiang, B. Wang, H. Zhang, and Z. Zhong, Strong cosmic censorship for the massless Dirac field in the Reissner-Nordstrom-de Sitter spacetime, J. High Energ. Phys. 1901, 123 (2019), [arXiv:1810.12128 [gr-qc]].
- [41] K. Destounis, Charged Fermions and Strong Cosmic Censorship, Phys. Lett. B 795, 211 (2019), [arXiv:1811.10629 [gr-qc]].
- [42] H. Liu, Z. Tang, K. Destounis, B. Wang, E. Papantonopoulos, and H. Zhang, Strong Cosmic Censorship in higher-dimensional Reissner-Nordström-de Sitter spacetime, J. High Energ. Phys. 1903, 187 (2019), [arXiv:1902.01865 [gr-qc]].

## 校勘注

- 第 III B 节关于螺旋起点及「数值巧合」的两处文字引作 [19]。第 I 节将前者归于 Jing–Pan [13]，后者归于 Berti–Cardoso [14]。[19] 是本文引用的光环与 QNM 对应论文。译文保留各处原编号。
- 式 (28) 分母印有因子 $M$。按式 (16) 代入式 (20)、(26) 推导，分母里没有该因子。去掉它后，$Q\to0$ 的结果才与式 (30) 的首项 $1/(3\sqrt{3}M)$ 一致。第 VI 节 Davies 点的精确式漏印了 $M$，式 (25) 给出 $Q_{\mathrm D}=(\sqrt{3}/2)M$。
- 式 (41) 按原文保留根号内的 $A_{d-2}$。若要求式 (39) 在 $d=4$ 时回到式 (20) 的电荷归一化，并用式 (12) 推出式 (47)，分母应写作 $A_{d-2}\sqrt{2(d-2)(d-3)}$。
- 图 5 图注给 $d=5$ 至 $10$ 列出了七个电荷上限。开头的 $1$ 对应 $d=4$。其余六个值才对应图中六个维数，可由式 (40)–(42) 中的极端条件 $m=2q$ 和上面的电荷归一化核验。
- 第 V 节在图 8、9 采用 $\Lambda M^2$，在图 10 和表 II 采用 $\Lambda Q^2$。两处报告的 $Q_{\mathrm D}/M$ 与 $Q_{\mathrm S}/M$ 分别对应两种参数约束。第 VI 节称温度极大值随宇宙学常数增大，第 V 节图 10 与表 II 则给出 $T_{\mathrm M}Q$ 随 $\Lambda Q^2$ 增大而降低。
