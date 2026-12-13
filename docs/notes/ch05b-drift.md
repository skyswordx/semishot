# ch05b-drift 章节笔记

## 1. 标签

章：ch:drift（第 6 章 载流子的漂移、散射与霍尔效应，依据课件 4-1、4-2、6-H）。

sec 标签：sec:ohm sec:mobility sec:conductivity sec:scatter-concept sec:tau sec:mc sec:scatter-mech sec:ion-scatter sec:lattice-scatter sec:other-scatter sec:mu-NT sec:rho-NT sec:rho-T sec:hot sec:hall sec:hall-coef sec:hall-angle sec:hall-meas sec:hall-two。

另加：
- fml:ohm 欧姆定律微分形式；fml:drift 漂移速度与迁移率；fml:sigma-np 电导率与电阻率（n 型、p 型、本征）
- fml:tau-mu 迁移率与平均自由时间；fml:mc 电导迁移率与电导有效质量
- fml:ion-scatter 电离杂质散射；fml:lattice-scatter 晶格振动散射；fml:scatter-T 三种散射的温度关系表；fml:matthiessen 多种散射时的迁移率
- fml:rho-T 杂质半导体电阻率随温度的三段
- fml:hall-coef 单一载流子霍尔系数；fml:hall-angle 霍尔角；fml:hall-volt 霍尔电压与霍尔迁移率；fml:hall-two 两种载流子的霍尔系数
- rcp:mu 判断迁移率随温度、杂质浓度变化；rcp:rho-T 分析电阻率随温度变化；rcp:hall 霍尔效应测量题
- ex:rho（由第 7 章移来，编号不变）ex:drift-comp ex:mc ex:mu-T ex:comp-mu ex:rho-intr ex:ni-double ex:hot ex:hall-kj ex:hall-rev ex:hall-angle ex:hall-two
- tab:mu300 300 K 迁移率表；fig:mu-N 迁移率与杂质浓度图

本章引用的外章标签：ch:mass sec:accel sec:ellipsoid fml:mass-avg（ch03）；ch:crystal（ch01）；ch:stat sec:compensated sec:imp-occ sec:intrinsic sec:n-regions（ch05）；sec:eg-T（ch03）；ch:noneq sec:lifetime（ch06）；tab:consts（附录）。

第 7 章（ch06-noneq）的 sec:drift 保留为一节简短回顾，指向本章；其他章对 sec:drift 的引用仍然有效。

## 2. 术语表条目

漂移 | 电场推动下的定向运动，$\bar v_d=\mu\mathcal E$ | | sec:mobility
漂移速度 | 载流子在热运动之外沿电场力方向的平均速度 | | sec:mobility
迁移率 | 单位电场下的平均漂移速度，$\mu=q\tau/m^*$，单位 $\mathrm{cm^2/(V\cdot s)}$ | | sec:mobility
电导率 | $\sigma=nq\mu_n+pq\mu_p$，单位 S/cm | | sec:conductivity
电阻率 | $\rho=1/\sigma$，单位 $\Omega\cdot\mathrm{cm}$ | | sec:conductivity
欧姆定律微分形式 | $J=\sigma\mathcal E$，对每一点都成立 | | sec:ohm
散射 | 周期势场被杂质、晶格振动等破坏，载流子从 $k$ 态跳到 $k'$ 态 | | sec:scatter-concept
布洛赫振荡 | 无散射时电子在外力下速度周期变化，因散射实际难以发生 | | sec:scatter-concept
散射几率 | 单位时间内一个载流子受到散射的次数 $P$ | | sec:tau
平均自由时间 | 两次散射之间的平均时间，$\tau=1/P$，也叫弛豫时间 | | sec:tau
平均自由程 | 两次散射之间自由运动的平均路程，硅中约几十纳米 | | sec:tau
电导有效质量 | 多能谷时算迁移率用的平均质量，$1/m_c=\frac13(1/m_l+2/m_t)$ | | sec:mc
电导迁移率 | 各能谷迁移率的平均 $\mu_c=q\tau/m_c$ | | sec:mc
电离杂质散射 | 载流子被电离杂质的库仑场散射，$\mu_i\propto T^{3/2}/N_i$ | | sec:ion-scatter
晶格散射 | 载流子被晶格振动（声子）散射，声学波 $\mu_s\propto T^{-3/2}$ | | sec:lattice-scatter
格波 | 晶格中原子振动形成的、有固定位相关系的波 | | sec:lattice-scatter
声学波 | 原胞整体同向振动的格波，频率低，长声学波散射是弹性的 | | sec:lattice-scatter
光学波 | 原胞内原子反向振动的格波，频率高，长光学波散射是非弹性的 | | sec:lattice-scatter
声子 | 格波的能量量子 $\hbar\omega$，准粒子，有能量也有动量 | | sec:lattice-scatter
谷间散射 | 电子从一个能谷散射到另一个等同能谷，需短波声子，非弹性 | | sec:other-scatter
中性杂质散射 | 重掺杂、低温时未电离的杂质引起的散射 | | sec:other-scatter
位错散射 | 位错线带电，周围的圆柱形空间电荷区散射载流子 | | sec:other-scatter
合金散射 | 混合晶体中原子无序排列引起的散射 | | sec:other-scatter
饱和区 | 杂质全电离、本征激发不显著的温区，电阻率随温度升高而上升 | | sec:rho-T
四探针法 | 测电阻率的常用方法，可由电阻率查出杂质浓度 | | sec:rho-NT
热载流子 | 强电场下平均动能明显高于热平衡值的载流子 | | sec:hot
饱和漂移速度 | 强电场下漂移速度趋于的极限，约 $10^7\,\mathrm{cm/s}$ | | sec:hot
霍尔效应 | 电流和磁场垂直时，横向产生电场和电压的效应 | | sec:hall
霍尔系数 | $R_H=\mathcal E_y/(J_xB_z)$，p 型 $1/(pq)$，n 型 $-1/(nq)$ | | sec:hall-coef
霍尔电压 | $V_H=R_HI_xB_z/d$，正负与 $R_H$ 相同，反映导电类型 | | sec:hall-meas
霍尔角 | 总电场与电流的夹角，$\tan\theta=\pm\mu B$ | | sec:hall-angle
霍尔迁移率 | $\mu_H=\lvert R_H\rvert\sigma$，与电导迁移率差一个霍尔因子 | | sec:hall-meas

## 3. 题干信号词

迁移率、电导率、电阻率、漂移电流 | 电导率公式 | sec:conductivity
平均自由时间、弛豫时间、散射几率 | $\tau=1/P$，$\mu=q\tau/m^*$ | sec:tau
纵向、横向有效质量，电导有效质量 | 电导有效质量 | sec:mc
电离杂质散射、晶格散射、声学波、光学波、声子 | 散射机构 | sec:scatter-mech
迁移率随温度、随杂质浓度、补偿 | 多种散射与 $N_i=N_D+N_A$ | sec:mu-NT
电阻率随温度、AB BC CD 段、最高工作温度 | 三段分析 | sec:rho-T
强电场、速度饱和、热载流子 | 强电场效应 | sec:hot
霍尔电压、霍尔系数、磁场、判断导电类型 | 霍尔测量题 | sec:hall-meas
霍尔系数变号、两种载流子 | 两种载流子的霍尔系数 | sec:hall-two

## 4. 符号

$\bar v_d$ | 平均漂移速度 | cm/s
$\mu,\mu_n,\mu_p$ | 迁移率 | $\mathrm{cm^2/(V\cdot s)}$
$\sigma,\rho$ | 电导率、电阻率 | S/cm，$\Omega\cdot$cm
$\mathcal E$ | 电场强度（花体，和能量 $E$ 区分） | V/cm
$P$ | 散射几率 | $\mathrm{s^{-1}}$
$\tau$ | 平均自由时间（第 7 章写作 $\tau_m$） | s
$N(t)$ | 到 $t$ 时刻未受散射的电子数 | 
$m_l,m_t$ | 纵向、横向有效质量 | $m_0$
$m_{\mathrm c},\mu_c$ | 电导有效质量、电导迁移率 | $m_0$，$\mathrm{cm^2/(V\cdot s)}$
$N_i$ | 电离杂质浓度（补偿时 $N_D+N_A$） | $\mathrm{cm^{-3}}$
$P_i,P_s,P_o$ | 电离杂质、声学波、光学波散射几率 | $\mathrm{s^{-1}}$
$\omega_a,\bm q$ | 格波频率、波矢 | $\mathrm{s^{-1}}$，$\mathrm{m^{-1}}$
$u$ | 声速 | m/s
$A,B$ | 迁移率公式中的比例系数 | 
$\bar v_T$ | 热运动平均速度，室温约 $10^7$ | cm/s
$B_z$ | 磁感应强度 | T
$R_H$ | 霍尔系数 | $\mathrm{m^3/C}$
$V_H$ | 霍尔电压 | V
$\theta$ | 霍尔角 | 
$\mu_H$ | 霍尔迁移率 | $\mathrm{m^2/(V\cdot s)}$
$A=\mu_H/\mu$ | 霍尔因子（晶格散射 1.18，电离杂质散射 1.93） | 
$b$ | $\mu_n/\mu_p$ | 
$l,W,d$ | 霍尔样品的长、宽、厚 | m

## 5. 课件疑点

- \[4-1 p10\] 与 \[4-2 p8\]：GaAs 空穴迁移率一处写 100～300，一处写 400；硅空穴迁移率课件写 500，本书第 7 章和刘恩科常用 480。正文列出两者，易错框提醒以题目为准。
- \[4-2 p12\]：本征 GaAs 电阻率写 200 Ω·cm，按 $\rho_i=1/[n_iq(\mu_n+\mu_p)]$ 和 $n_i\approx1.1\times10^7$ 算得 $6.8\times10^7$ Ω·cm；正文保留原数并在易错框给出算式。
- \[4-2 p6\] 与 \[4-2 p10\]：迁移率出现峰值的掺杂条件一处标 $N_i>10^{18}$，一处写 $>10^{19}$，正文都列出。
- \[4-1 p43\]：位错散射的文字写成带正电空间电荷区（即缺正电而带负电），自相矛盾；正文按 n 型材料写成位错线俘获电子带负电、周围是电离施主构成的带正电圆柱形空间电荷区。
- \[6-H p12\]：用 $b$ 写的霍尔系数分母印成 $p+nb^2$，应为 $(p+nb)^2$。
- \[6-H p14\]：图注写本征时 $\mu_p>\mu_n$，应为 $\mu_n>\mu_p$。
- \[6-H p9\]：pdftotext 导出的文字层里 $V_H$ 没有负号，幻灯片上是 $-6.25$ mV，正文按幻灯片。
- 总复习课件 p56（霍尔例题）：浓度写成 $6.2\times10^{20}\,\mathrm{m^{-3}}$，应为 $6.25\times10^{21}\,\mathrm{m^{-3}}$；正文按后者并加易错框。总复习课件还没有 sources.md 编号，正文两道总复习例题只在标题里写页码，没有用 \kj。
- \[4-2 p15\]：Si 每升 8 ℃、Ge 每升 12 ℃ $n_i$ 翻倍，按室温 $E_g$ 当常数算是 9 K、14 K，计入 $E_g$ 随温度变窄（用线性外推的 1.21、0.785 eV）得 8.4 K、12.5 K，正文例题说明了这一点。
- GaAs 漂移速度曲线的峰（负微分迁移率）课件只给了图，正文按刘恩科第 4 章耿氏效应补了两句，注明是补充。
