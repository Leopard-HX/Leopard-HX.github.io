---
title: "Euler–Heisenberg 黑洞的复相结构与 Widom 线"
folder: "文章整理/黑洞相变动力学/arXiv-2606.30233v1"
---

<style>
p:has(> span[id^="^fig-"] + img) { font-size: 0; }
p > span[id^="^fig-"] + img { font-size: 1rem; }
p:has(> span[id^="^ref-"]) { font-size: 0; margin-block: 1rem; }
p > span[id^="^ref-"] { display: block; font-size: 1rem; scroll-margin-top: 5rem; overflow-wrap: anywhere; }
</style>

> **译本依据**　Mozib Bin Awal¹˒ᵃ、Prabwal Phukon¹˒²˒ᵇ，*Complex phase structure and Widom line for Euler–Heisenberg black holes*，*The European Physical Journal C* **86**，1146（2026），理论物理研究论文。2026 年 7 月 23 日收稿，9 月 12 日接受，10 月 7 日在线发表。© 作者 2026。[Springer 正式版](https://link.springer.com/article/10.1140/epjc/s10052-026-16405-5) · [期刊 PDF](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf) · [本地英文正文](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.html)
>
> ¹ Dibrugarh University 物理系，Dibrugarh，Assam 786004，印度。
>
> ² Dibrugarh University 大气研究中心理论物理部，Dibrugarh，Assam 786004，印度。
>
> ᵃ 电子邮件　[rs_mozibbinawal@dibru.ac.in](mailto:rs_mozibbinawal@dibru.ac.in)
>
> ᵇ 电子邮件　[prabwal@dibru.ac.in](mailto:prabwal@dibru.ac.in)（通讯作者）
>
> **版本说明**　正文、式（1）至（18）、[**图 1**](#^fig-1) 至[**图 11**](#^fig-11) 及参考文献编号均依期刊版。各图从期刊 PDF 裁出，斜体为原图注中译，其后的「读图」和文末「校勘注」为译者补充。英文预印本为 [arXiv:2606.30233v1](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/2606.30233v1.pdf)。参数反算及热容检验见[独立解读](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/解读-Euler–Heisenberg黑洞的临界点与Widom线/)。

## 摘要

&emsp;&emsp;我们在 Lee–Yang 相变理论框架下研究 Euler–Heisenberg AdS 黑洞的超临界热力学。我们表明，系统有两个不同的临界点，与一种四相热力学结构相联系。我们还找到了这两种临界行为合并时所形成的简并高阶临界点。将热力学描述拓展到复数域后，我们确定了 Lee–Yang 奇点的分布，构造了相应的复相图。我们发现，在简并临界点处，尽管没有通常的共存曲线，仍会出现一条定义明确的 Widom 线，在超临界区起到有效稳定性边界的作用。在具有两个临界点的情形下，复相图呈现两条不同的 Widom 线，一条与共存曲线相关，另一条完全源自复奇点结构。我们进一步表明，对于只有一个临界点和没有临界行为的系统，Lee–Yang 方法都能一致地再现预期的相结构。我们的结果揭示了丰富的超临界相结构，并为认识 Widom 线的起源及物理解释提供了新的视角。

## 1 引言

&emsp;&emsp;自 20 世纪 70 年代 Bekenstein、Hawking 等人开创黑洞热力学以来 [\[1–5\]](#^ref-1)，这一学科始终是理论物理中最活跃、最引人入胜的研究领域之一。人们认识到黑洞具有温度和熵等热力学性质，由此在引力、量子理论和统计力学之间建立了深刻的联系。随着这一进展，关于黑洞热力学行为及其与通常热力学系统之间对应关系的若干基本问题也自然浮现出来。其中一个特别引人关注的问题是，黑洞能否发生类似于普通热力学物质中所观测到的相变。Davies [\[6\]](#^ref-6) 和 Hut [\[7\]](#^ref-7) 早期就沿这个方向研究了黑洞时空中的热力学不稳定性及类似相变的现象。随后，Maldacena 提出的 AdS/CFT 对应提供了一个强有力的框架，把渐近反 de Sitter（AdS）时空中的引力理论与共形场论及其边界联系起来 [\[8\]](#^ref-8)。由于可以用对偶场论的相结构来解释 AdS 黑洞的热行为，这一对应极大地激发了人们对 AdS 黑洞热力学的兴趣。

&emsp;&emsp;大致在同一时期，黑洞热力学开始出现一种新观点，即把宇宙学常数 $\Lambda$ 提升为热力学变量，并将其认作系统的压强。将这一压强项纳入黑洞热力学第一定律，便形成了扩展相空间热力学，通常也称为黑洞化学。这一框架丰富了黑洞的热力学描述，还揭示了黑洞与经典热力学系统之间的惊人相似性，其中包括著名的 van der Waals 液–气相变 [\[9–19\]](#^ref-9)。

&emsp;&emsp;多年来，黑洞热力学研究主要关注临界点以下的现象，在那里可以观察到普适的临界行为和各种热力学相变。大多数已知相变都在这个区域内终止。然而，要全面理解黑洞热力学，还须将分析拓展到超临界区。对于普通热力学系统，人们已对水和二氧化碳等物质做了大量研究，揭示出临界点以外的多种有趣性质。对于 van der Waals 流体这类只有一个临界点的系统，通常用 Widom 线把超临界区划分为类液区和类气区。这条线从临界点出发，通常通过比热等热力学响应函数的极值来确定，被视为临界行为向超临界区的平滑延续 [\[20–29\]](#^ref-20)。另一方面，具有多个临界点或三相点的系统可能表现出丰富得多的超临界结构，包括多条 Widom 线和若干不同的交叉区域 [\[24\]](#^ref-24)。

&emsp;&emsp;近来，黑洞系统的超临界性质日益受到关注。在这方面，Lee–Yang 相变理论提供了一个从统计力学角度研究临界现象的有力框架 [\[30, 31\]](#^ref-30)。该理论的核心思想是，相变的信息蕴含在配分函数零点在复平面上的分布中，这些零点对应于 Gibbs 自由能的奇点。早期研究考察了临界点以上 AdS 黑洞的热力学几何性质 [\[32\]](#^ref-32)，后续工作则探讨了多种黑洞背景中的超临界行为及相关动力学特征 [\[33–35\]](#^ref-33)。最近，人们用 Lee–Yang 方法构造了带电 AdS 黑洞的复相图，由此找到了把超临界区分为类小黑洞相和类大黑洞相的 Widom 线 [\[34\]](#^ref-34)。在这些进展之后，一些研究将 Lee–Yang 框架推广到热力学相结构更复杂的黑洞系统。特别是，文献 [\[36\]](#^ref-36) 研究了五维和六维带电 Gauss–Bonnet AdS 黑洞的超临界行为和复相图，表明多条 Widom 线的出现与三相点结构的存在密切相关。随后，文献 [\[37\]](#^ref-37) 探讨了 Born–Infeld AdS 黑洞的复相图及超临界交叉现象，表明即使存在非线性电动力学效应和重入相变，Lee–Yang 方法仍然适用。更近一些，文献 [\[38\]](#^ref-38) 的作者分析了带非对易修正的黑洞时空中的 Widom 线和超临界交叉行为。有趣的是，他们报告发现了与平均场普适类相符的标度行为，为引力热力学系统中超临界现象的普适性提供了进一步证据。

&emsp;&emsp;本文研究 Euler–Heisenberg AdS 黑洞的复相结构和超临界行为。这类黑洞解来自引力与非线性电动力学的耦合。近年来，Euler–Heisenberg AdS 黑洞的热力学已引起广泛关注 [\[39\]](#^ref-39)。这类系统的一个主要特征是相结构依赖于 Euler–Heisenberg 参数 $a$。不同的 $a$ 取值范围会导致不同的热力学行为。当 $a<0$ 时，黑洞在小黑洞相和大黑洞相之间发生标准的一级相变，十分类似于 van der Waals 液–气相变。在 $0\le a\le \frac{32}{7}Q^2$ 区间内，系统出现重入相变。然而，当该参数足够大，即 $a>\frac{32}{7}Q^2$ 时，相变消失，只剩下一个热力学相 [\[40\]](#^ref-40)。我们之所以选择 Euler–Heisenberg AdS 黑洞，既是由于其非线性电磁结构，也因为它具有丰富的热力学行为。Euler–Heisenberg 参数 $a$ 改变了黑洞状态方程，带来性质迥异的多种热力学情形，包括通常的一级相变、重入行为、多个临界点以及无临界行为。特别是，系统具有两个不同的临界点，二者随后会合并为一个简并临界点。这使它适合用来考察复热力学奇点在不同临界情形之间如何演化。当实数域中的热力学相结构发生质变时，这个系统为研究 Lee–Yang 奇点结构及相关的超临界行为提供了自然的背景。

&emsp;&emsp;本文其余部分安排如下。第 2 节回顾 Euler–Heisenberg AdS 黑洞的热力学性质和临界行为。第 3 节运用 Lee–Yang 方法构造复相图，考察简并临界点、两个临界点、单个临界点及无临界行为这几种情形下相应的 Widom 线结构。最后，第 4 节总结我们的主要发现并讨论其物理意义。

## 2 Euler–Heisenberg AdS 黑洞

&emsp;&emsp;我们从 Euler–Heisenberg 黑洞的作用量出发，其形式为 [\[41–43\]](#^ref-41)

$$
S=\frac{1}{4\pi}\int_{M^4}d^4x\,\sqrt{-g}
\left[\frac14(R-2\Lambda)-\mathcal L(F,G)\right].
\tag{1}
$$

&emsp;&emsp;在上述作用量中，$g$ 表示度规张量的行列式，$R$ 是 Ricci 标量。$\mathcal L(F,G)$ 表示非线性电动力学的 Lagrange 量，用电磁不变量 $F=\frac14 F_{\mu\nu}F^{\mu\nu}$ 和 $G=\frac14 F_{\mu\nu}\,{}^{*}F^{\mu\nu}$ 表示，其中 $F_{\mu\nu}$ 为电磁场强。在 Euler–Heisenberg 电动力学中，Lagrange 密度具有如下形式

$$
\mathcal L(F,G)=-F+\frac{a}{2}F^2+\frac{7a}{8}G^2,
\tag{2}
$$

&emsp;&emsp;其中 $a$ 决定非线性贡献的强度，称为 Euler–Heisenberg 参数。这一黑洞系统的线元为

$$
ds^2=f(r)dt^2+\frac{dr^2}{f(r)}+r^2(d\theta^2+\sin^2\theta\,d\phi^2),
\tag{3}
$$

&emsp;&emsp;相应的 lapse 函数为

$$
f(r)=1-\frac{2M}{r}+\frac{Q^2}{r^2}+\frac{r^2}{l^2}-\frac{aQ^4}{20r^6}.
\tag{4}
$$

&emsp;&emsp;利用上述信息，就可以很容易地确定所需的热力学量。用视界半径 $r_+$ 表示，质量和温度分别为

$$
M=\frac{r_+}{2}+\frac{Q^2}{2r_+}+\frac43\pi P r_+^3-\frac{aQ^4}{40r_+^5},
\tag{5}
$$

$$
T=\frac{aQ^4+32\pi P r_+^8-4Q^2r_+^4+4r_+^6}{16\pi r_+^7}.
\tag{6}
$$

&emsp;&emsp;再利用关系式 $F=M-TS$，可得 Gibbs 自由能的表达式

$$
F=\frac{3Q^2}{4r_+}+\frac{r_+}{4}-\frac{7aQ^4}{80r_+^5}-\frac23\pi P r_+^3,
\tag{7}
$$

&emsp;&emsp;这里用到了熵 $S=\pi r_+^2$。最后，还可以利用 $C_P=T\left(\frac{\partial S}{\partial T}\right)_P$ 计算热容 $C_P$，结果为

$$
C_P=\frac{2\pi r_+^2\left(aQ^4+4\left(8\pi P r_+^8-Q^2r_+^4+r_+^6\right)\right)}
{-7aQ^4+32\pi P r_+^8+12Q^2r_+^4-4r_+^6}.
\tag{8}
$$

<span id="^fig-1" style="display:block;scroll-margin-top:5rem"></span>
![图 1 温度、自由能和热容的四个分支](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig01.png) ^fig-1

<span style="display:block;text-align:center"><strong>图 1</strong>　*四相情形下 Euler–Heisenberg AdS 黑洞的热力学行为。（a）Hawking 温度随视界半径的变化。（b）Gibbs 自由能随温度的变化。（c）比热随视界半径的变化。不同黑洞分支沿用（b）的配色。*</span>

> **读图**　（a）横轴 $r_+$ 从 0 到 3，纵轴 $T$ 从 0.10 到 0.16。蓝实线从左侧陡降，在 $r_+\approx0.53$ 处先到达一个浅谷，在约 0.62 处略微回升至峰顶，随后在约 1.2 处降至 $T\approx0.108$，再向右上升。前两个极值的温差很小。沿半径从小到大看，斜率按负、正、负、正变化，得到四个单调段。全篇图中的数值均按原图刻度读取，各轴未另标物理单位或约化变量。
>
> （b）横轴是 $T$，纵轴是式（7）的 $F$。蓝、红、绿、黄实线依次表示最小、小、中间和大黑洞。沿竖线读同温的解，例如 $T\approx0.027$ 附近，黄色陡支与红色缓支相交于 $F\approx0.64$。等温下两支自由能相等是寻找共存点的第一步，还需核对这两支的局域稳定性。由 $dF/dT=-S$，半径越大，曲线下降得越陡。
>
> （c）横轴改回 $r_+$，纵轴为 $C_P$，灰色横线为零。主图的纵轴刻度达数千，右下插图把 $0\le r_+\le1$、$-20\le C_P\le20$ 放大。蓝支在零下方，约 0.32 处接正的红支，约 0.6 处转入负的绿支，主图约 7 附近由绿支转到正的黄支。式（8）意味着正温下 $C_P$ 与 $dT/dr_+$ 同号。由此读出红、黄两支局域稳定。三个面板的刻度提示绘图参数可能有别，例如（a）最后一个极小值的位置与（c）最右发散点相差很大，图注没有逐幅列出参数。[期刊第 4 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=4)

&emsp;&emsp;有趣的是，对 Euler–Heisenberg AdS 黑洞求解临界条件会得到两组不同的临界参数。相应的临界值由下式给出

$$
\frac{\partial T}{\partial r_+}=0,\qquad
\frac{\partial^2T}{\partial r_+^2}=0.
\tag{9}
$$

&emsp;&emsp;有趣的是，对 Euler–Heisenberg 黑洞求解上述方程后，我们发现有两组临界值。所得临界值为

$$
r_{+c1}=0.58989,\quad Q_{c1}=0.41467,\quad T_{c1}=0.07888
\tag{10}
$$

&emsp;&emsp;和

$$
r_{+c2}=4.45590,\quad Q_{c2}=1.82270,\quad T_{c2}=0.02378,
\tag{11}
$$

&emsp;&emsp;在这一分析中，压强始终固定为 $P=0.001$。低于临界值时，Euler–Heisenberg 黑洞的热力学行为极为丰富，表现出四种不同的黑洞相。从[**图 1a**](#^fig-1) 所示 Hawking 温度随视界半径的变化即可看出这一特征。温度曲线具有三个极值，将参数空间分为四个独立的分支，分别对应不同的黑洞相。[**图 1b**](#^fig-1) 的 Gibbs 自由能–温度图进一步展示了这四个相。按照本文采用的术语，这些分支依次称为最小黑洞（Smallest Black Hole，SmBH）、小黑洞（Small Black Hole，SBH）、中间黑洞（Intermediate Black Hole，IBH）和大黑洞（Large Black Hole，LBH）相，图中以不同颜色区分。[**图 1c**](#^fig-1) 画出了比热随视界半径的变化，由此可以进一步了解这些相的局域热力学稳定性。比热有三处发散，标志着相邻分支之间的边界。与通常情形一样，比热为正的相在局域热力学上稳定，比热为负的相则不稳定。

&emsp;&emsp;两个不同临界点的存在自然引出这样一个问题，即适当选取热力学参数能否使这两个临界点合并。为考察这种可能性，我们施加更强的条件

$$
\left(\frac{\partial T}{\partial r_+}\right)=
\left(\frac{\partial^2 T}{\partial r_+^2}\right)=
\left(\frac{\partial^3 T}{\partial r_+^3}\right)=0,
\tag{12}
$$

&emsp;&emsp;它要求 Hawking 温度对视界半径的前三阶导数同时为零。求解这些方程得到唯一一组数值 $(r_{+d}=0.29580,\ Q_d=0.14790,\ P_d=0.17052)$，表明两个普通临界点合并成了一个简并临界点。跟踪式（9）的解随压强的变化，就能直观地看到两个临界点的合并过程，如[**图 2**](#^fig-2) 所示。随着压强增大，起初彼此分离的两个临界点不断靠近，最终合并为一点，[**图 2a、b**](#^fig-2) 中用黑点标出。这个点就是简并临界点 $(r_{+d},Q_d,P_d)$，两个普通临界点在这里失去各自的独立性，合并为一个高阶临界点。

<span id="^fig-2" style="display:block;scroll-margin-top:5rem"></span>
![图 2 两支临界半径与临界电荷随压强的变化](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig02.png) ^fig-2

<span style="display:block;text-align:center"><strong>图 2</strong>　*两个不同的临界点在简并临界点处合并。*</span>

> **读图**　两幅图的横轴均为压强 $P$，范围 0 至 0.20。（a）纵轴是临界半径 $r_c$。蓝实线 $r_{c1}$ 在 0.3 附近缓慢变化，红实线 $r_{c2}$ 从上方进入视窗，在 $P\approx0.10$ 时降至约 0.43。两线在右端黑点相接。（b）纵轴是临界电荷 $Q_c$，蓝实线 $Q_{c1}$ 从约 0.21 下降，红实线 $Q_{c2}$ 下降得更快。取同一条竖线 $P\approx0.10$，两支电荷约为 0.17 和 0.19。
>
> 两个黑点给出同一个解的不同坐标。由两图合读 $P_d\approx0.171$、$r_{+d}\approx0.296$、$Q_d\approx0.148$，可见 $r_{+d}\approx2Q_d$。这正是式（12）的解析条件。按式（6）反算，黑点对应 $a\approx0.1$，式（10）、（11）的示例对应 $a\approx0.4$。详见[参数复算](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/解读-Euler–Heisenberg黑洞的临界点与Widom线/#两个临界点怎样合并)。

&emsp;&emsp;在这一特殊点，温度曲线出现一个高阶驻拐点，标志着系统的相结构发生质变。在通常情形下，四相区域由两个不同的临界点限定，而简并点标志着这两种临界行为变得无法区分的阈值。[**图 3b**](#^fig-3) 给出了简并临界点处的 Gibbs 自由能。可以看到，与多个黑洞相相联系的独立自由能分支合并成一种较简单的结构，反映出两种临界行为之间的差别已经消失。这一行为有力地表明，简并点是两种临界行为合并之处，代表着 Euler–Heisenberg 黑洞热力学中的一种高阶临界现象。

<span id="^fig-3" style="display:block;scroll-margin-top:5rem"></span>
![图 3 简并临界参数下的热容和自由能](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig03.png) ^fig-3

<span style="display:block;text-align:center"><strong>图 3</strong>　*简并临界点处 Euler–Heisenberg AdS 黑洞的两个相。（a）比热。（b）自由能随温度的变化。*</span>

> **读图**　（a）蓝实线给出 $C_P(r_+)$，灰横线是 $C_P=0$。靠近 $r_+\approx0.296$，左支向负无穷下降，右支从正无穷降下，在 $r_+\approx0.65$ 处达到约 8 的低谷后上升。发散附近的竖直蓝痕要结合式（8）读成极点。小半径侧局域不稳定，大半径侧局域稳定。
>
> （b）横轴为 $T$，纵轴为 $F$，灰横线是 $F=0$。两条实线从约 $(0.307,0.12)$ 处分开，红线下降较陡，蓝线下降较缓。按斜率 $-S=-\pi r_+^2$，陡的红线对应较大半径，缓的蓝线对应较小半径。图中没有延续[**图 1**](#^fig-1) 的四色图例。两条线的共同端点对应同一半径，因而无法在此选出两个不同的稳定半径来满足共存条件。[期刊第 5 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=5)

&emsp;&emsp;热容随视界半径的变化见[**图 3a**](#^fig-3)。图中两支有一支比热为负，表明它是不稳定支，另一支比热为正，是稳定支。

## 3 复相图与 Widom 线

### 3.1 两个临界点和简并临界点的情形

&emsp;&emsp;现在我们通过研究复数域中的热力学结构，将对 Euler–Heisenberg AdS 黑洞的分析拓展到超临界区。为此，我们采用 Lee–Yang 相变理论，它提供了一个通过复平面上奇点的分布来理解临界现象的有力框架。

&emsp;&emsp;Lee–Yang 理论的核心思想是，系统的热力学性质蕴含在其配分函数的零点中。在热力学极限下，当这些复零点趋近实轴并最终在实轴上聚集时，就会发生相变，使热力学势表现出非解析行为。在黑洞热力学的 Euclidean 表述中，配分函数与 Euclidean 作用量的关系为

$$
Z\sim e^{-I_E},
\tag{13}
$$

&emsp;&emsp;而 Gibbs 自由能为

$$
G=T I_E.
\tag{14}
$$

&emsp;&emsp;结合这些关系可得

$$
G=-T\ln Z
\tag{15}
$$

&emsp;&emsp;这表明配分函数的零点对应于 Gibbs 自由能的奇点。

&emsp;&emsp;对于 Euler–Heisenberg 黑洞，这类奇点表现为比热的发散。由于比热与 Gibbs 自由能的二阶导数成正比，比热的发散位置就确定了系统的 Lee–Yang 奇点。因此，确定 Lee–Yang 零点的问题归结为求解比热分母为零的条件。在临界区，这些奇点位于实轴上，一旦系统进入超临界区，它们通常就会移入复平面。

&emsp;&emsp;需要强调的是，我们并未假定视界半径在物理上取复数值。向复平面的拓展应视为对热力学函数的解析延拓，是探查系统内在奇点结构的一种数学工具。在这一框架中，越过临界点后一级相变的消失，与相应奇点从实轴移开相关。随后可以将这些复奇点的轨迹投影到物理热力学平面上，由此自然地定义 Widom 线及相关的超临界交叉。与 Reissner–Nordström AdS 黑洞不同，Euler–Heisenberg 系统有两个不同的临界点，而后它们在双重临界点处合并。因此，很自然要研究相应的 Lee–Yang 奇点在超临界区如何演化，以及由此得到的 Widom 线结构能否反映该系统更丰富的热力学图景。

<span id="^fig-4" style="display:block;scroll-margin-top:5rem"></span>
![图 4 两个临界点与合并时的复半径根轨迹](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig04.png) ^fig-4

<span style="display:block;text-align:center"><strong>图 4</strong>　*Lee–Yang 奇点在复视界半径平面上的分布。（a）存在两个不同临界点的情形。（b）两种临界行为合并时，简并点处的奇点分布。*</span>

> **读图**　两幅散点图横轴均为 $\mathrm{Re}\,r$，纵轴为 $\mathrm{Im}\,r$，细灰线标出两条坐标轴。颜色区分求得的根轨迹，图中没有把色彩映射到温度或压强的色标。式（8）的分母只含 $r$ 的偶次幂且系数为实数，所以 $r,-r,\bar r,-\bar r$ 成组出现。负实部一侧可用来核对对称性，物理半径取正实数。
>
> （a）主图横向约 $-6$ 至 6，纵向约 $-1$ 至 1。在右侧约 4.46 处，棕色上支与紫色下支趋近实轴，左侧有橙、红色镜像。右上插图把原点附近放大到横向 $\pm1$、纵向 $\pm0.2$，可看清紫色上弧、青色下弧与正实轴相接的位置约为 0.59。负实部对应绿、橙两弧，虚轴附近有品红和蓝色点列。两处正实轴汇合位置对应式（10）、（11）的半径。
>
> （b）横向缩至约 $\pm0.5$，纵向缩至 $\pm0.2$。右侧外层棕、紫两弧和内层紫、青两弧靠向同一处 $r\approx0.296$，左侧为橙、红、绿等镜像轨迹。处在实轴上的一段点列代表随参数变化的实根。判定合并需看几支根如何在同一参数值相遇，再核对式（12）。[期刊第 6 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=6)

<span id="^fig-5" style="display:block;scroll-margin-top:5rem"></span>
![图 5 简并临界点的三维复相图及实投影](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig05.png) ^fig-5

<span style="display:block;text-align:center"><strong>图 5</strong>　*简并临界点处 Euler–Heisenberg AdS 黑洞的复相图。左图给出完整的三维相结构，右图给出它在 $P$–$T$ 平面上的投影。*</span>

> **读图**　左图底面的两个坐标为 $\mathrm{Re}(T)$ 和 $P$，高度是 $\mathrm{Im}(T)$。图例中蓝色 A、浅蓝色 C 实线为位于底面上的旋节支，红点为简并临界点。绿色实线从红点升起，在 $P\approx0.8$ 时高度约 0.17。保持底面坐标，沿竖直方向投影便得到橙色虚线。这里取的是先代入复半径算出的温度实部 $\mathrm{Re}\,T(r)$。
>
> 右图横轴 $T$、纵轴 $P$。放大框显示蓝线与橙虚线在红点 $(T_d,P_d)\approx(0.307,0.171)$ 相接，灰色方框和引线标明放大位置。主图中橙虚线在 $P\approx0.8$ 时到达 $T\approx0.61$。图例中的红色只标临界点。对照[**图 3**](#^fig-3)，红点处只有一个稳定分支，缺少画出一级共存线所需的另一稳定支。[期刊第 6 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=6)

&emsp;&emsp;[**图 4**](#^fig-4) 展示了 Lee–Yang 奇点在复视界半径平面上的演化。左图对应于存在两个不同临界点的参数区域。此时，奇点组成两族独立的轨迹，每一族各与一个临界点相联系。位于实轴上的点对应旋节边界，其余奇点则成复共轭对出现，进入超临界区时便远离实轴。Lee–Yang 奇点的轨迹恰好在临界点处（0.58989 和 4.45590）与实轴相交。插图突出展示了原点附近复杂的奇点结构，在那里仍能清楚地区分这两个分支。

&emsp;&emsp;如右图所示，随着系统趋近临界点合并之处，奇点结构的拓扑发生了显著变化。原来彼此独立的两族 Lee–Yang 奇点逐渐靠近，最终合并成一个整体。特别值得注意的是，从正、负虚轴伸出的分支在同一点与实轴相交，标志着两种临界结构的合并。交点同样恰好是简并临界点（0.29580）。这种行为提示形成了一个高阶临界构型，标志着相结构从具有两个临界点过渡到具有单个简并临界点。

&emsp;&emsp;[**图 5**](#^fig-5) 给出了 Euler–Heisenberg 黑洞完整的复相图，其中所有参数都固定为它们在简并临界点处的相应数值。将热力学相结构拓展到复数域，揭示出通常的实数相图中看不到的若干特征。特别是，出现了两条额外的交叉曲线，即复线和 Widom 线，分别用[**图 5**](#^fig-5) 中的绿色和橙色曲线表示。这些线源于 Gibbs 自由能的复奇点结构，刻画热力学系统越过临界区后的演化。因此，复相图能更完整地描述相结构，既包含实平面上的常规临界行为，也包含蕴藏在复数域中的超临界交叉现象。

&emsp;&emsp;我们由比热发散条件求得 Gibbs 自由能的复奇点，再由这些奇点构造复相线。按照 Lee–Yang 的处理方法，我们关注复视界半径平面第一象限内的奇点，并用状态方程确定其相应的热力学坐标。所得轨迹定义了[**图 5**](#^fig-5) 中的复相线。与通常的相边界不同，这条线处于复化的热力学空间中，包含临界区以外系统解析结构的信息。将复相线投影到实热力学平面上，便可得到与物理相关的信息。这一投影定义了 Widom 线，它延伸到超临界区，刻画临界点以外的热力学交叉。从这个意义上说，可以把 Widom 线看作内在复奇点结构在实平面上的表现，它在不同超临界区域之间给出了一条自然的边界，其间不涉及任何热力学奇性。

&emsp;&emsp;现在更详细地考察 Euler–Heisenberg AdS 黑洞的相结构。[**图 5**](#^fig-5) 中浅蓝色和深蓝色曲线表示两条旋节线，由 Gibbs 自由能的正实奇点的轨迹得到。这些奇点对应比热的发散点，标志着不同热力学分支之间的边界。

&emsp;&emsp;这幅相图的一个显著特征是没有共存线终止于简并临界点。这一行为与上一节讨论的热力学结构一致。如[**图 3**](#^fig-3) 所示，在简并临界点处，系统只由两个分支构成，一个分支比热为正，局域稳定，另一个分支比热为负，不稳定。由于一级相变要求两个 Gibbs 自由能相等的稳定相共存，因而在这一情形下不会出现通常的共存曲线。

&emsp;&emsp;因此，这里的 Widom 线有别于标准类 van der Waals 黑洞系统中 Widom 线的物理解释。在那些系统中，Widom 线通常被视为共存曲线向超临界区的延续，因而分隔类小黑洞相和类大黑洞相。相较之下，对于 Euler–Heisenberg 黑洞，无法将这条 Widom 线与一级共存边界的延续联系起来。应当将它看作源于 Gibbs 自由能内在复奇点结构的交叉线。它分隔不同的超临界区域，与常规的 SBH/LBH 相变没有直接联系。

<span id="^fig-6" style="display:block;scroll-margin-top:5rem"></span>
![图 6 Widom 线和热容发散线的间距](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig06.png) ^fig-6

<span style="display:block;text-align:center"><strong>图 6</strong>　*Euler–Heisenberg AdS 黑洞的 Widom 线与旋节线（$C_P=\infty$）的比较。两条曲线几乎重合，表明在超临界区 Widom 线能有效地追踪旋节边界。*</span>

> **读图**　横轴 $T$ 由 0 至 1.2，纵轴 $P$ 的主刻度间隔为 0.5。黑点约为 $(0.307,0.171)$。蓝实线表示式（8）在实半径上的发散条件，橙色虚线是[**图 5**](#^fig-5) 中绿色复相线的投影。从黑点向右上看，蓝线居左上，橙线居右下。取水平线 $P=1$，先后与两线交于 $T\approx0.65$ 和 $0.69$，可见两线有可分辨的间距。
>
> 图上左上侧写有 $C_P>0$，右下侧写有 $C_P<0$。这是作者给出的稳定性解释。定压横切时还要说明取哪个半径解。在按简并点反算的参数下，$P=0.5$ 时蓝线给出最低温度约 0.454，橙线给出约 0.482。在 $T=0.47$ 和 0.49 处各有两个正半径，热容一负一正。图中两线靠近的几何事实与分支上的热容变号需分别核验。[分支复算](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/解读-Euler–Heisenberg黑洞的临界点与Widom线/#投影两侧的热容符号)

&emsp;&emsp;值得注意的是，虽然 Euler–Heisenberg AdS 黑洞在实热力学参数空间中并未表现出通常的共存曲线，复化后的分析却揭示了一条从临界点发出的、定义明确的 Lee–Yang 零点分支。我们发现，如[**图 6**](#^fig-6) 所示，这个复分支在实 $(T,P)$ 平面上的投影与比热发散条件所确定的轨迹几乎重合。这种显著的一致性表明，Lee–Yang 分支代表旋节结构越过临界点后的复延拓。进一步在投影曲线两侧显式计算比热，可以看到比热改变了符号，一侧 $C_P>0$，另一侧 $C_P<0$（[**图 6**](#^fig-6)）。因此，尽管缺少通常的一级共存线，投影后的 Lee–Yang 分支仍起到有效稳定性边界的作用，将参数空间中热力学稳定和不稳定的区域分开。这些结果提示，Euler–Heisenberg AdS 黑洞内在的临界结构持续存在于复热力学流形中，并通过一条复旋节边界表现出来，这条边界的实投影保留了直接的热力学意义。

<span id="^fig-7" style="display:block;scroll-margin-top:5rem"></span>
![图 7 两临界点下的复温度、电荷及两条 Widom 线](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig07.png) ^fig-7

<span style="display:block;text-align:center"><strong>图 7</strong>　*具有两个临界点时 Euler–Heisenberg AdS 黑洞的复相图。左图给出完整的三维相结构，右图给出它在 $P$–$T$ 平面上的投影。*</span>

> **读图**　左图底面实际标作 $\mathrm{Re}(T)$、$Q$，竖轴为 $\mathrm{Im}(T)$。黑、蓝、灰实线是旋节支 A、B、C，红实线图例为「Coex IBH-LBH」。深绿和浅绿实线分别标为第 1、2 条复相线，沿高度方向投到底面后得到青色和品红色实线。两个黑点分别是两组曲线在实平面上的汇合处。
>
> 右图实际标题为「Real Projection (Q-T plane)」，横轴 $T$、纵轴 $Q$。沿黑色点状辅助线读数，左上 CP1 约在 $(0.053,0.82)$，右下 CP2 约在 $(0.159,0.21)$。右上插图放大灰框内的区域。红线在 CP1 截止，青线从该点近乎竖直向上延伸至 $Q\approx2$。从 CP1 沿灰、蓝曲线向右下走到 CP2，可见品红线继续向右下延伸，到 $T\approx0.5$ 时 $Q$ 已降至约 0.05。CP2 处看不到红色共存支。图中点号、相名及坐标与正文的差别见[校勘注](#校勘注)。[期刊第 8 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=8)

&emsp;&emsp;在通常的热力学图景中，Widom 线被理解为从临界点延伸到超临界区的一条交叉线。它并非真正的相边界，跨过它通常也不意味着出现热力学奇性。在简并临界点处，热力学结构与常规的类 van der Waals 情形有所不同。如[**图 3**](#^fig-3) 所示，只剩下两个热力学分支，一个局域稳定，$C_P>0$，另一个局域不稳定，$C_P<0$。因此，找不到两个 Gibbs 自由能相等的局域稳定相，常规的一级共存曲线也就无法终止于简并临界点。

&emsp;&emsp;尽管如此，在我们研究的情形中，可以观察到复 Lee–Yang 奇点结构产生了一个定义明确的分支，它在实 $(T,P)$ 平面上的投影给出一条类似 Widom 线的交叉线。[**图 6**](#^fig-6) 显示，这条投影线靠近由 $C_P\to\pm\infty$ 定义的旋节轨迹。此外，比热在跨越投影线时改变符号，一侧 $C_P>0$，另一侧 $C_P<0$。因此，两侧分别对应局域稳定和局域不稳定的热力学区域。

&emsp;&emsp;由此可见，必须将这条线与通常的相边界区分开来。投影后的 Lee–Yang 线并不代表一级相变，也不分隔两个共存的稳定相。应当把它理解为一条广义 Widom 线，其起源在于 Gibbs 自由能的复奇点结构。由于经过解析延拓的旋节结构在实参数空间中保留了直接的热力学特征，它的投影起到有效稳定性边界的作用。

&emsp;&emsp;接下来我们研究有两个临界点时的复相图。这一情形下 Lee–Yang 奇点在复平面上的分布见[**图 4a**](#^fig-4)，相应的 Gibbs 自由能和比热曲线见[**图 1**](#^fig-1)。如前所述，比热表现出四个不同的热力学分支，其中两个热容为正，局域稳定，另两个热容为负，不稳定。[**图 7**](#^fig-7) 给出了所得复相图。可以看到，一条以红色表示的常规共存线终止于第一个临界点（CP1）。这条共存曲线分隔小黑洞相和大黑洞相，并伴有一条延伸到超临界区的 Widom 线（青色）。将相应的复相线（三维图中的深绿色曲线）投影到实热力学平面上，就得到了这条 Widom 线。与其他 AdS 黑洞系统类似，这条交叉线将超临界区分为类小黑洞区和类大黑洞区。

&emsp;&emsp;此外，相图中还有三条旋节曲线，以黑色、蓝色和灰色表示。它们由 Gibbs 自由能的正实奇点的轨迹确定，代表比热发生发散的边界。这些曲线共同勾勒出系统的各个稳定和不稳定热力学分支。

&emsp;&emsp;在第二个临界点（CP2）处出现了一个特别有趣的特征。与 CP1 不同，没有共存线终止于该临界点，表明这里不存在常规的一级相变。尽管如此，复奇点结构仍产生了一条定义明确的复相线（三维图中的浅绿色线），它在实热力学平面上的投影生成了第二条 Widom 线，以品红色表示。这一观察表明，Widom 线的存在未必与共存曲线的延续相联系。它源于 Gibbs 自由能内在的复奇点结构。因此，品红色 Widom 线应解释为分隔不同热力学区域的交叉边界。与前面讨论过的简并临界点情形类似，尽管没有相应的共存线，它仍在热力学行为不同的区域之间起到有效稳定性边界的作用。

&emsp;&emsp;同一个黑洞系统中出现两种性质不同的 Widom 线结构，凸显出 Euler–Heisenberg 相图的丰富性。第一条 Widom 线保留了通常的解释，即一级相变向超临界区的延续。第二条则完全源于复奇点结构，因而代表一种全新的热力学交叉。

### 3.2 单个临界点和无临界行为的情形

&emsp;&emsp;为进一步说明我们分析的一致性，我们还考察了另外两种热力学情形下的复相结构。一种是 Euler–Heisenberg AdS 黑洞具有单个临界点（有别于简并临界点），另一种是没有临界行为。先考虑单个临界点的情形，相应的 $v$ 奇点分布见[**图 8**](#^fig-8)。总体解释沿用前面的讨论。位于实轴上的奇点对应旋节边界，其余奇点成复共轭对出现，在超临界区中远离实轴。这种构型的一个特征是，Lee–Yang 奇点的轨迹仅在一处与实轴相交，对应系统唯一的临界点。因此，所得复相图再现了单个临界点伴有一条 Widom 线的常规图景，说明当前方法能够一致地刻画简单和更复杂的热力学相结构。

<span id="^fig-8" style="display:block;scroll-margin-top:5rem"></span>
![图 8 单个临界点情形的复半径根轨迹](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig08.png) ^fig-8

<span style="display:block;text-align:center"><strong>图 8</strong>　*单个临界点情形下 Lee–Yang 奇点在复视界半径平面上的分布。*</span>

> **读图**　横轴 $\mathrm{Re}\,r$ 从 $-1.5$ 到 $1.5$，纵轴 $\mathrm{Im}\,r$ 约为 $-0.5$ 至 $0.5$，灰线标出实轴和虚轴。全部根用红点表示。右半平面的上下弧线关于实轴对称，在 $\mathrm{Re}\,r\approx0.73$ 处达到约 $\pm0.44$ 的高度，向右收拢至实轴约 $1.2$ 处，左侧有负半径镜像。接近虚轴的短点列和实轴上约 $0.35$ 处的短段也在图中。
>
> 文中所谓“一处”应在正实半径范围内看共轭弧的汇合。实轴上其余孤段只表示在扫描中出现过实根，是否发生临界合并还需式（9）的二阶条件。[**图 9**](#^fig-9) 的红点是在温度、压强坐标中表示这类汇合的方式。[期刊第 9 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=9)

<span id="^fig-9" style="display:block;scroll-margin-top:5rem"></span>
![图 9 单临界点情形的三维复相图及实投影](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig09.png) ^fig-9

<span style="display:block;text-align:center"><strong>图 9</strong>　*单个临界点处 Euler–Heisenberg AdS 黑洞的复相图。左图给出完整的三维相结构，右图给出它在 $P$–$T$ 平面上的投影。*</span>

> **读图**　左图底面为 $\mathrm{Re}(T)$ 和 $P$，纵向为 $\mathrm{Im}(T)$。图例中旋节 A、B、C 用三种蓝色实线标出，红实线表示共存，红点标出临界点。绿实线从红点向上弯曲，到 $P\approx0.12$ 时 $\mathrm{Im}(T)$ 约 0.04，对应的底面投影为橙色虚线。
>
> 右图横轴 $T$、纵轴 $P$。红点在 $(0.144,0.037)$ 附近，红线的上段沿两条蓝色旋节支之间的狭窄区域抵达它。再往右上，橙色虚线延至约 $(0.24,0.12)$。左下还可见一条较陡的蓝支和一段在约 $(0.08,0.009)$ 处折回、向右下延伸的红线。在这段上，随 $T$ 增加 $P$ 反而减小。按式（17）及两相熵、体积随半径的单调性，这段的共存解释需要额外核验，见[校勘注](#校勘注)。[期刊第 10 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=10)

<span id="^fig-10" style="display:block;scroll-margin-top:5rem"></span>
![图 10 单临界点的温度和比热剖面](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig10.png) ^fig-10

<span style="display:block;text-align:center"><strong>图 10</strong>　*只有一个临界点时 Euler–Heisenberg 黑洞的（a）温度曲线和（b）比热曲线。*</span>

> **读图**　（a）横轴 $r_+$ 从 0 到约 1.9，纵轴 $T$ 由 0.08 至 0.20。红实线在 $r_+\approx0.29$ 处降至 $T\approx0.096$，随后升高，在 $r_+\approx0.7$ 至 0.9、$T\approx0.146$ 处几乎水平，最右端升至约 0.18。按当前图的分辨率，平台上的斜率符号很难辨明。
>
> （b）横轴 $r_+$ 延至约 4，纵轴 $C_P$ 主刻度间隔为 50。绿色支在 $r_+\approx1.2$ 附近陡升出图，黄色支从上方进入，在 $r_+\approx2.4$ 处降至约 100 后回升。右上插图把蓝支放大到 $0.20\le r_+\le0.50$，灰横线为零，约 0.37 处可见由正发散转为负发散。主图负值区域很窄，插图中可见的变号不能直接从主图读出。图上未给颜色图例或两幅图各自的 $P,Q,a$，故以下正文的相名按作者原述保留。[期刊第 10 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=10)

&emsp;&emsp;相应的复相图见[**图 9**](#^fig-9)，红点标出了临界点。唯一一条共存曲线以红色表示，终止于临界点，分隔中间黑洞（IBH）相和大黑洞（LBH）相。这一相结构与[**图 10**](#^fig-10) 所示的热力学行为相符。具体来说，[**图 10a**](#^fig-10) 的 Hawking 温度曲线有两个极值，而[**图 10b**](#^fig-10) 的比热曲线有两个热容为正的局域稳定分支，分别对应 IBH 和 LBH 相，二者之间隔着一个热容为负的不稳定分支。

&emsp;&emsp;[**图 9**](#^fig-9) 中的红色曲线表示中间黑洞（IBH）相和大黑洞（LBH）相之间的共存线。它由两个局域稳定分支的 Gibbs 自由能相等这一条件确定，

$$
G_{\mathrm{IBH}}(T,P)=G_{\mathrm{LBH}}(T,P).
\tag{16}
$$

&emsp;&emsp;共存曲线在 $(T,P)$ 平面上通常是非线性的，因为两相的熵和热力学体积沿共存线变化。具体而言，其斜率满足 Clapeyron 关系

$$
\frac{dP}{dT}=\frac{\Delta S}{\Delta V},
\tag{17}
$$

&emsp;&emsp;其中

$$
\Delta S=S_{\mathrm{LBH}}-S_{\mathrm{IBH}},\qquad
\Delta V=V_{\mathrm{LBH}}-V_{\mathrm{IBH}}.
\tag{18}
$$

&emsp;&emsp;它们是两个共存相之间的熵差和热力学体积差。由于这些量沿共存曲线连续变化，斜率并非常数，共存曲线因而弯曲。在本系统中，非线性 Euler–Heisenberg 贡献进一步改变了状态方程，也对这一非平凡的曲率有所贡献。因此，[**图 9**](#^fig-9) 中红线的弯曲确实源自 Euler–Heisenberg AdS 黑洞的非线性热力学结构。

&emsp;&emsp;按照前面几种情形采用的步骤，我们由复热力学空间中 Lee–Yang 奇点的轨迹构造复相线。所得复相线在三维图中用绿色曲线表示，将它投影到实热力学平面上便得到 Widom 线（橙色虚线）。正如预期，Widom 线从临界点出发，延伸到超临界区，分隔类中间黑洞和类大黑洞的热力学区域。由 Gibbs 自由能正实奇点的轨迹得到的旋节边界，用浅蓝色、天蓝色和宝蓝色曲线表示。

<span id="^fig-11" style="display:block;scroll-margin-top:5rem"></span>
![图 11 无临界行为时的复半径根轨迹](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/Figs/Fig11.png) ^fig-11

<span style="display:block;text-align:center"><strong>图 11</strong>　*没有临界点时 Lee–Yang 奇点在复视界半径平面上的分布。*</span>

> **读图**　横轴 $\mathrm{Re}\,r$、纵轴 $\mathrm{Im}\,r$ 的主刻度均从 $-1$ 到 1，灰线为两条坐标轴。红点沿四条斜弧和坐标轴排列。沿右上弧由约 $(1,1)$ 向左下追踪，靠近 $(0.2,0.05)$ 后弧线变平，并与右下方的共轭弧保持间隙。左半平面有镜像，虚轴附近另有一串接近竖直的红点。
>
> 与[**图 8**](#^fig-8) 相比，图中看不到一对离轴弧在有限的正半径处汇入实根的形状。实轴本身仍有红色点列，例如 $\mathrm{Re}\,r\approx0.5$ 附近。判断无临界点要检验是否缺少相遇的重根，单个实根仍可使式（8）的分母为零。原点处 $r=0$ 还超出了式（6）的定义域。[期刊第 10 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=10)

&emsp;&emsp;最后，我们考虑 Euler–Heisenberg AdS 黑洞没有临界行为的情形。为此，选取的压强和电荷均大于相应的简并临界值。所得 Lee–Yang 奇点在复视界半径平面上的分布见[**图 11**](#^fig-11)。

&emsp;&emsp;[**图 11**](#^fig-11) 的物理意义可以从 Lee–Yang 构造来理解。在 Euclidean 表述中，$Z\sim e^{-I_E}$ 且 $G=-T\ln Z$。因此，在 Lee–Yang 描述中，热力学相变与配分函数零点趋近实热力学参数空间有关。当这样的奇点到达实轴时，Gibbs 自由能可能变得非解析，从而产生临界行为。然而，在当前没有临界行为的情形下，复共轭的 Lee–Yang 轨迹在整个演化过程中始终与实轴分离。因此没有生成实轴奇点，Gibbs 自由能在物理热力学区域内保持解析。这些轨迹与实轴没有交点，因而从物理上解释了为什么在这个区域内没有临界点。[**图 11**](#^fig-11) 由此检验了复平面构造的一致性。Lee–Yang 奇点趋近实轴，预示着可能出现临界行为，而它们始终与实轴保持分离，则对应于没有临界行为的平滑热力学图景。

&emsp;&emsp;与前述情形不同，复共轭轨迹在整个演化过程中始终与实轴分离，在任何有限点都不与之相交。因此没有产生临界点，这与该参数区域内不存在热力学临界行为相符。这一行为进一步说明，Lee–Yang 奇点趋近实轴是临界现象的一个特征信号，而它们未能趋近实轴则对应于没有相变的平滑热力学图景。

## 4 结论与讨论

&emsp;&emsp;本文运用 Lee–Yang 相变理论研究了 Euler–Heisenberg AdS 黑洞的超临界热力学。我们首先表明，系统具有两个不同的临界点，与由最小、小、中间和大黑洞分支构成的四相热力学结构相关。进一步要求 Hawking 温度的前三阶导数同时为零，我们找到了一个简并临界点，两个普通临界点在这里合并为一个高阶临界构型。

&emsp;&emsp;为了探索超临界区，我们将热力学描述解析延拓到复数域，并构造了相应的 Lee–Yang 奇点分布。由这些奇点出发，我们得到了完整的复相图，确定了相应的复相线及其实投影，即 Widom 线。我们的分析表明，复奇点结构忠实地刻画了越过临界点后热力学相结构的演化。

&emsp;&emsp;对于简并临界点，我们发现没有通常的共存曲线终止于该临界点。尽管如此，复奇点结构仍产生了一条定义明确的 Widom 线，其投影将超临界区中热力学稳定和不稳定的区域分开。这表明，即使没有一级共存曲线，也可以存在具有物理意义的 Widom 线。

&emsp;&emsp;在两个临界点的情形下，情况更加丰富。一个临界点表现出通常的情形，即 Widom 线是共存曲线向超临界区的延续。第二个临界点尽管没有相应的共存边界，却仅通过复奇点结构的投影产生了一条不同的 Widom 线。这两种性质不同的 Widom 线结构共存于同一热力学系统中，揭示出超临界交叉的几何起源未必唯一。

&emsp;&emsp;最后，我们考察了 Euler–Heisenberg 黑洞具有单个临界点以及没有临界行为的两种极限情形。在这两种情况下，Lee–Yang 奇点分布都正确地再现了预期的热力学行为。前一种情形出现单条 Widom 线，后一种情形完全没有临界特征，这两点有力地检验了当前框架的一致性。

&emsp;&emsp;总体而言，我们的结果确立了复相图作为探索超临界区黑洞热力学的有力工具的地位。特别是，没有共存曲线相伴却出现了 Widom 线，这提示即使缺少常规的相变信号，复奇点仍可能蕴含具有物理意义的交叉现象。我们期望这些发现有助于进一步理解 Lee–Yang 奇点在黑洞热力学中的作用，并推动人们对具有更复杂、更丰富或更精细相结构的其他黑洞系统开展类似研究。

&emsp;&emsp;**经费**　本研究未获得经费资助。

&emsp;&emsp;**数据可用性声明**　本稿没有关联数据。［作者说明　本研究期间没有生成或分析任何数据集，数据共享不适用于本文。］

&emsp;&emsp;**代码可用性声明**　本稿没有关联代码或软件。［作者说明　本研究期间没有生成或分析任何代码或软件，代码或软件共享不适用于本文。］

&emsp;&emsp;**开放获取**　本文采用 Creative Commons 署名 4.0 国际许可协议。只要恰当注明原作者和来源、提供 Creative Commons 许可协议的链接并说明是否作了修改，即可在任何媒介或格式中使用、共享、改编、分发和复制本文。除非材料的署名说明中另有注明，本文中的图片或其他第三方材料均包含在本文的 Creative Commons 许可范围内。如果某项材料未包含在本文的 Creative Commons 许可范围内，且预期用途不为法定规定所允许或超出了允许的范围，则须直接取得著作权人的许可。协议全文见 [Creative Commons BY 4.0](https://creativecommons.org/licenses/by/4.0/)。

&emsp;&emsp;由 SCOAP³ 资助。

## 参考文献

<span id="^ref-1">[1] S.W. Hawking, Gravitational radiation from colliding black holes. Phys. Rev. Lett. **26**, 1344–1346 (1971). [https://doi.org/10.1103/PhysRevLett.26.1344](https://doi.org/10.1103/PhysRevLett.26.1344)</span> ^ref-1

<span id="^ref-2">[2] J. Bekenstein, Bekenstein–Hawking entropy. Scholarpedia **3**(10), 7375 (2008). [https://doi.org/10.4249/scholarpedia.7375](https://doi.org/10.4249/scholarpedia.7375)</span> ^ref-2

<span id="^ref-3">[3] S.W. Hawking, Black hole explosions. Nature **248**, 30–31 (1974). [https://doi.org/10.1038/248030a0](https://doi.org/10.1038/248030a0)</span> ^ref-3

<span id="^ref-4">[4] S.W. Hawking, Particle creation by black holes. Commun. Math. Phys. **43**, 199–220 (1976). [https://doi.org/10.1007/BF02345020](https://doi.org/10.1007/BF02345020). (**Erratum: Commun. Math. Phys. 46, 206 (1975)**)</span> ^ref-4

<span id="^ref-5">[5] J.M. Bardeen, B. Carter, S.W. Hawking, The four laws of black hole mechanics. Commun. Math. Phys. **31**, 161–170 (1973). [https://doi.org/10.1007/BF01645742](https://doi.org/10.1007/BF01645742)</span> ^ref-5

<span id="^ref-6">[6] P.C.W. Davies, Thermodynamics of black holes. Proc. R. Soc. Lond. A **353**, 499–521 (1977). [https://doi.org/10.1098/rspa.1977.0047](https://doi.org/10.1098/rspa.1977.0047)</span> ^ref-6

<span id="^ref-7">[7] P. Hut, Charged black holes and phase transitions. Mon. Not. R. Astron. Soc. **180**, 379–389 (1977)</span> ^ref-7

<span id="^ref-8">[8] J.M. Maldacena, The Large N limit of superconformal field theories and supergravity. Adv. Theor. Math. Phys. **2**, 231–252 (1998). [https://doi.org/10.4310/ATMP.1998.v2.n2.a1](https://doi.org/10.4310/ATMP.1998.v2.n2.a1). [arXiv:hep-th/9711200](https://arxiv.org/abs/hep-th/9711200) [hep-th]</span> ^ref-8

<span id="^ref-9">[9] D. Kubiznak, R.B. Mann, P-V criticality of charged AdS black holes. JHEP **07**, 033 (2012). [https://doi.org/10.1007/JHEP07(2012)033](https://doi.org/10.1007/JHEP07(2012)033). [arXiv:1205.0559](https://arxiv.org/abs/1205.0559) [hep-th]</span> ^ref-9

<span id="^ref-10">[10] S.W. Hawking, D.N. Page, Thermodynamics of black holes in anti-De Sitter space. Commun. Math. Phys. **87**, 577 (1983). [https://doi.org/10.1007/BF01208266](https://doi.org/10.1007/BF01208266)</span> ^ref-10

<span id="^ref-11">[11] R.G. Cai, L.M. Cao, L. Li, R.Q. Yang, P-V criticality in the extended phase space of Gauss–Bonnet black holes in AdS space. JHEP **09**, 005 (2013). [https://doi.org/10.1007/JHEP09(2013)005](https://doi.org/10.1007/JHEP09(2013)005). [arXiv:1306.6233](https://arxiv.org/abs/1306.6233) [gr-qc]</span> ^ref-11

<span id="^ref-12">[12] D. Kastor, S. Ray, J. Traschen, Enthalpy and the mechanics of AdS black holes. Class. Quant. Gravity **26**, 195011 (2009). [https://doi.org/10.1088/0264-9381/26/19/195011](https://doi.org/10.1088/0264-9381/26/19/195011). [arXiv:0904.2765](https://arxiv.org/abs/0904.2765) [hep-th]</span> ^ref-12

<span id="^ref-13">[13] B.P. Dolan, The cosmological constant and the black hole equation of state. Class. Quant. Gravity **28**, 125020 (2011). [https://doi.org/10.1088/0264-9381/28/12/125020](https://doi.org/10.1088/0264-9381/28/12/125020). [arXiv:1008.5023](https://arxiv.org/abs/1008.5023) [gr-qc]</span> ^ref-13

<span id="^ref-14">[14] B.P. Dolan, Pressure and volume in the first law of black hole thermodynamics. Class. Quant. Gravity **28**, 235017 (2011). [https://doi.org/10.1088/0264-9381/28/23/235017](https://doi.org/10.1088/0264-9381/28/23/235017). [arXiv:1106.6260](https://arxiv.org/abs/1106.6260) [gr-qc]</span> ^ref-14

<span id="^ref-15">[15] B.P. Dolan, Compressibility of rotating black holes. Phys. Rev. D **84**, 127503 (2011). [https://doi.org/10.1103/PhysRevD.84.127503](https://doi.org/10.1103/PhysRevD.84.127503). [arXiv:1109.0198](https://arxiv.org/abs/1109.0198) [gr-qc]</span> ^ref-15

<span id="^ref-16">[16] D. Kubiznak, R.B. Mann, M. Teo, Black hole chemistry: thermodynamics with Lambda. Class. Quant. Gravity **34**(6), 063001 (2017). [https://doi.org/10.1088/1361-6382/aa5c69](https://doi.org/10.1088/1361-6382/aa5c69). [arXiv:1608.06147](https://arxiv.org/abs/1608.06147) [hep-th]</span> ^ref-16

<span id="^ref-17">[17] W. Xu, H. Xu, L. Zhao, Gauss-Bonnet coupling constant as a free thermodynamical variable and the associated criticality. Eur. Phys. J. C **74**, 2970 (2014). [https://doi.org/10.1140/epjc/s10052-014-2970-8](https://doi.org/10.1140/epjc/s10052-014-2970-8). [arXiv:1311.3053](https://arxiv.org/abs/1311.3053) [gr-qc]</span> ^ref-17

<span id="^ref-18">[18] W. Xu, L. Zhao, Critical phenomena of static charged AdS black holes in conformal gravity. Phys. Lett. B **736**, 214–220 (2014). [https://doi.org/10.1016/j.physletb.2014.07.019](https://doi.org/10.1016/j.physletb.2014.07.019). [arXiv:1405.7665](https://arxiv.org/abs/1405.7665) [gr-qc]</span> ^ref-18

<span id="^ref-19">[19] M. Zhang, D.C. Zou, R.H. Yue, Reentrant phase transitions and triple points of topological AdS black holes in Born–Infeld-massive gravity. Adv. High Energy Phys. **2017**, 3819246 (2017). [https://doi.org/10.1155/2017/3819246](https://doi.org/10.1155/2017/3819246). [arXiv:1707.04101](https://arxiv.org/abs/1707.04101) [hep-th]</span> ^ref-19

<span id="^ref-20">[20] G.G. Simeoni, T. Bryk, F.A. Gorelli, M. Krisch, G. Ruocco, M. Santoro et al., The Widom line as the crossover between liquid-like and gas-like behaviour in supercritical fluids. Nat. Phys. **6**, 503–507 (2010). [https://doi.org/10.1038/nphys1683](https://doi.org/10.1038/nphys1683)</span> ^ref-20

<span id="^ref-21">[21] D. Corradini, M. Rovere, P. Gallo, The Widom line and dynamical crossover in supercritical water: popular water models versus experiments. J. Chem. Phys. **143**, 114502 (2015). [https://doi.org/10.1063/1.4930542](https://doi.org/10.1063/1.4930542)</span> ^ref-21

<span id="^ref-22">[22] K. Nishikawa, I. Tanaka, Correlation lengths and density fluctuations in supercritical states of carbon dioxide. Chem. Phys. Lett. **244**, 149–152 (1995). [https://doi.org/10.1016/0009-2614(95)00818-O](https://doi.org/10.1016/0009-2614(95)00818-O)</span> ^ref-22

<span id="^ref-23">[23] E.A. Ploetz, P.E. Smith, Gas or liquid? The supercritical behavior of pure fluids. J. Phys. Chem. B **123**, 6554–6563 (2019). [https://doi.org/10.1021/acs.jpcb.9b04058](https://doi.org/10.1021/acs.jpcb.9b04058)</span> ^ref-23

<span id="^ref-24">[24] X. Li, Y. Jin, Thermodynamic crossovers in supercritical fluids. Proc. Natl. Acad. Sci. **121**, e2400313121 (2024). [https://doi.org/10.1073/pnas.2400313121](https://doi.org/10.1073/pnas.2400313121)</span> ^ref-24

<span id="^ref-25">[25] G.O. Jones, P.A. Walker, Specific heats of fluid argon near the critical point. Proc. Phys. Soc. Lond. Sect. B **69**, 1348 (1956). [https://doi.org/10.1088/0370-1301/69/12/125](https://doi.org/10.1088/0370-1301/69/12/125)</span> ^ref-25

<span id="^ref-26">[26] L. Xu, P. Kumar, S.V. Buldyrev, S.-H. Chen, P.H. Poole, F. Sciortino et al., Relation between the Widom line and the dynamic crossover in systems with a liquid–liquid phase transition. Proc. Natl. Acad. Sci. **102**, 16558–16562 (2005). [https://doi.org/10.1073/pnas.0507870102](https://doi.org/10.1073/pnas.0507870102)</span> ^ref-26

<span id="^ref-27">[27] G. Ruppeiner, A. Sahay, T. Sarkar, G. Sengupta, Thermodynamic geometry, phase transitions, and the Widom line. Phys. Rev. E **86**, 052103 (2012). [https://doi.org/10.1103/PhysRevE.86.052103](https://doi.org/10.1103/PhysRevE.86.052103)</span> ^ref-27

<span id="^ref-28">[28] J. Luo, L. Xu, E. Lascaris, H.E. Stanley, S.V. Buldyrev, Behavior of the Widom line in critical phenomena. Phys. Rev. Lett. **112**, 135701 (2014). [https://doi.org/10.1103/PhysRevLett.112.135701](https://doi.org/10.1103/PhysRevLett.112.135701)</span> ^ref-28

<span id="^ref-29">[29] D.T. Banuti, M. Raju, M. Ihme, Similarity law for Widom lines and coexistence lines. Phys. Rev. E **95**, 052120 (2017). [https://doi.org/10.1103/PhysRevE.95.052120](https://doi.org/10.1103/PhysRevE.95.052120)</span> ^ref-29

<span id="^ref-30">[30] C.-N. Yang, T.D. Lee, Statistical theory of equations of state and phase transitions. 1. Theory of condensation. Phys. Rev. **87**, 404–409 (1952). [https://doi.org/10.1103/PhysRev.87.404](https://doi.org/10.1103/PhysRev.87.404)</span> ^ref-30

<span id="^ref-31">[31] T.D. Lee, C.-N. Yang, Statistical theory of equations of state and phase transitions. 2. Lattice gas and Ising model. Phys. Rev. **87**, 410–419 (1952). [https://doi.org/10.1103/PhysRev.87.410](https://doi.org/10.1103/PhysRev.87.410)</span> ^ref-31

<span id="^ref-32">[32] A. Sahay, R. Jha, Geometry of criticality, supercriticality and Hawking-Page transitions in Gauss–Bonnet–AdS black holes. Phys. Rev. D **96**, 126017 (2017). [https://doi.org/10.1103/PhysRevD.96.126017](https://doi.org/10.1103/PhysRevD.96.126017). [arxiv: 1707.03629](https://arxiv.org/abs/1707.03629)</span> ^ref-32

<span id="^ref-33">[33] Z.-Q. Zhao, Z.-Y. Nie, J.-F. Zhang, X. Zhang, The universal crossover from thermodynamics and dynamics of supercritical RN-AdS black hole, [arXiv:2504.04995](https://arxiv.org/abs/2504.04995)</span> ^ref-33

<span id="^ref-34">[34] Z.-M. Xu, R.B. Mann, Thermodynamic supercriticality and complex phase diagram for the AdS black hole, [arXiv:2504.05708](https://arxiv.org/abs/2504.05708)</span> ^ref-34

<span id="^ref-35">[35] S. Wang, X. Li, Y. Jin, L. Li, Analogous supercritical crossovers in black holes and water, [arXiv:2506.10808](https://arxiv.org/abs/2506.10808)</span> ^ref-35

<span id="^ref-36">[36] Z.Y. Li, X.R. Chen, B. Wu, Z.M. Xu, Thermodynamic supercriticality and complex phase diagram for charged Gauss–Bonnet AdS black holes. Phys. Lett. B **876**, 140438 (2026). [https://doi.org/10.1016/j.physletb.2026.140438](https://doi.org/10.1016/j.physletb.2026.140438). [arXiv:2511.10357](https://arxiv.org/abs/2511.10357)</span> ^ref-36

<span id="^ref-37">[37] F. Guo, Z.M. Xu, Complex plane phase diagram and Widom line for the Born–Infeld black holes with reentrant phase transition. Eur. Phys. J. C **86**(5), 524 (2026). [https://doi.org/10.1140/epjc/s10052-026-15792-z](https://doi.org/10.1140/epjc/s10052-026-15792-z). [arXiv:2602.09770](https://arxiv.org/abs/2602.09770) [hep-th]</span> ^ref-37

<span id="^ref-38">[38] A. Anand, S. Wang, Perturbative study of supercritical crossover in noncommutative-corrected spacetime, [arXiv:2606.09443](https://arxiv.org/abs/2606.09443) [hep-th]</span> ^ref-38

<span id="^ref-39">[39] D. Magos, N. Bretón, Thermodynamics of the Euler–Heisenberg–AdS black hole. Phys. Rev. D **102**(8), 084011 (2020). [https://doi.org/10.1103/PhysRevD.102.084011](https://doi.org/10.1103/PhysRevD.102.084011). [arXiv:2009.05904](https://arxiv.org/abs/2009.05904) [gr-qc]</span> ^ref-39

<span id="^ref-40">[40] X. Ye, Z.Q. Chen, M.D. Li, S.W. Wei, QED effects on phase transition and Ruppeiner geometry of Euler–Heisenberg–AdS black holes. Chin. Phys. C **46**(11), 115102 (2022). [https://doi.org/10.1088/1674-1137/ac814d](https://doi.org/10.1088/1674-1137/ac814d). [arXiv:2202.09053](https://arxiv.org/abs/2202.09053) [gr-qc]</span> ^ref-40

<span id="^ref-41">[41] J. Plebanski, Lectures on non linear electrodynamics, RX-476</span> ^ref-41

<span id="^ref-42">[42] N.J. Gogoi, P. Phukon, Thermodynamic topology of 4D Euler–Heisenberg-AdS black hole in different ensembles. Phys. Dark Univ. **44**, 101456 (2024). [https://doi.org/10.1016/j.dark.2024.101456](https://doi.org/10.1016/j.dark.2024.101456). [arXiv:2312.13577](https://arxiv.org/abs/2312.13577) [hep-th]</span> ^ref-42

<span id="^ref-43">[43] I.H. Salazar, A. Garcia, J. Plebanski, Duality rotations and type $D$ solutions to Einstein equations with nonlinear electromagnetic sources. J. Math. Phys. **28**, 2171–2181 (1987). [https://doi.org/10.1063/1.527430](https://doi.org/10.1063/1.527430)</span> ^ref-43

## 校勘注

&emsp;&emsp;以下按期刊 PDF 页次列出译者核对结果。正文保留原文的物理判断和数值。

1. **第 2 页，引言的区间端点。** 原文把 $0\le a\le32Q^2/7$ 写作重入区间。将 $a=0$ 代回式（6）即回到带电 AdS 情形，$a=32Q^2/7$ 则对应式（12）的简并条件。判断重入还要追踪稳定支自由能的全局极小值随控制参量的变化。这里保留引言的不等号。[引言](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=2)
2. **第 3 页，式（3）、（7）及第 5 页式（14）。** 式（3）时间项与径向项均取正号，期刊 PDF 和 HTML 一致，若作 Lorentzian 时空理解，需另核度规号差。作用量中的 $F,G$ 是电磁不变量，式（7）用 $F$ 记 Gibbs 自由能，第 3 节改用 $G$，两种记号均按原处保留。文中 specific heat 与 heat capacity 都指式（8）的 $C_P$。[式（3）至（8）](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=3) · [式（13）至（15）](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=5)
3. **第 3 至 4 页，式（9）至（12）、[**图 1**](#^fig-1) 和[**图 2**](#^fig-2)。** 式（9）前后两次引入两组临界值，译文照录。式（12）后简并点坐标间的重复逗号已排成单逗号。文中明列 $P=0.001$，未列这几组数值各自的 $a$。按式（6）反算，两组普通临界值与合并点用到的 $a$ 有别。原文称简并点为“高阶驻拐点”，但在固定 $P_d,Q_d,a$ 的截面上，式（6）的首个非零导数是正的四阶导数，温度在这里取平坦极小值。[解析核对](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/解读-Euler–Heisenberg黑洞的临界点与Widom线/#简并点附近的温度曲线)
4. **第 6 至 7 页，[**图 5**](#^fig-5)、[**图 6**](#^fig-6)。** [**图 5**](#^fig-5) 前后文字称所有参数均固定在简并值，而图上 $P$ 在变化。解读固定 $a,Q_d$，扫描 $P$。[**图 6**](#^fig-6) 的两条线有间距，原文未交代比较两侧 $C_P$ 时选取实半径解的规则。相关限定及具体反例见[热容符号的独立检验](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/解读-Euler–Heisenberg黑洞的临界点与Widom线/#投影两侧的热容符号)。
5. **第 8 页，[**图 7**](#^fig-7)。** 图注写 $P$–$T$，图内两幅的第二个底面坐标均为 $Q$。图例把红线标作 IBH–LBH，正文写小黑洞与大黑洞。图中 CP1 的电荷较大，CP2 较小，式（10）、（11）下标 1、2 的电荷次序相反，数值也不同。读图时按图内标签定位。[期刊第 8 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=8)
6. **第 9 至 10 页，第 3.2 节和[**图 8**](#^fig-8) 至[**图 10**](#^fig-10)。** 首段印作 “distribution of v singularities”，上下文没有定义这里的 $v$，[**图 8**](#^fig-8) 图注称 Lee–Yang 奇点。[**图 9**](#^fig-9) 左下红色折回段的斜率为负。由式（5）在固定 $S,Q,a$ 下求得 $V=4\pi r_+^3/3$，故对任意两个不同正半径，式（17）给出正斜率。[**图 10a**](#^fig-10) 的平台与[**图 10b**](#^fig-10) 的发散位置也难以一一对应。正文照录原解释，图注下记录可读出的特征。[第 3.2 节](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=9) · [期刊第 10 页](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/EPJC-86-1146.pdf#page=10)
7. **第 10 至 11 页，[**图 11**](#^fig-11) 与结论。** 原文的“没有生成实轴奇点”若仅指离轴共轭支没有并入正实轴，符合图中轨迹。若理解为式（8）分母没有正实根，则与图中的实轴点列及分母在 $r_+\to0^+$、$r_+\to\infty$ 时的符号相冲突。区分单根、重根和配分函数零点的依据见[独立解读](/notes/文章整理/黑洞相变动力学/arXiv-2606.30233v1/解读-Euler–Heisenberg黑洞的临界点与Widom线/#从热容奇点到配分函数零点)。
