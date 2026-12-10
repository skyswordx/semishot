# ch08-pn 章节笔记（正文第 7 章）

本章（正文第 7 章，文件名沿用 ch08-pn）依据课件 6-1（47 页）：p1 到 p5 是第 5 章总结；6.1 节 p6 到 p24（形成与杂质分布、空间电荷区、能带图、接触电势差、载流子分布）；课堂练习 p25 到 p33（异质结、界面量子阱、超晶格）；6.2 节 p35 到 p47（电场与电势分布、非平衡 pn 结、理想 pn 结模型开头）。课件讲到的内容标 \kj{6-1}{页}；结定律定量形式、肖克莱方程、偏离理想、电容、击穿、隧道二极管依据刘恩科《半导体物理学》第 7 版第 6 章补充，节标题注明补充。例题数值在 tests/test_pn.py 里核对。

## 1. 标签

| 标签 | 内容 |
| --- | --- |
| ch:pn | 第 7 章 pn 结 |
| sec:pn-form | pn 结的形成、杂质分布与空间电荷区（6-1 p7 到 p18） |
| sec:pn-band | pn 结的能带图，由 $J_n=0$ 推 $dE_F/dx=0$（p19 到 p20） |
| sec:pn-vd | 接触电势差（p21 到 p22） |
| sec:pn-carrier | pn 结的载流子分布（p23 到 p24） |
| sec:pn-hetero | 课堂练习：异质结、界面量子阱与超晶格（p25 到 p33） |
| sec:pn-depl | pn 结中的电场与电势分布（p35 到 p39） |
| sec:pn-bias | 非平衡 pn 结（p40 到 p47；结定律、中性区少子分布为补充） |
| sec:pn-iv | 理想 pn 结的电流电压方程（补充） |
| sec:pn-nonideal | 偏离理想的因素（补充） |
| sec:pn-cap | pn 结电容（补充） |
| sec:pn-break | pn 结击穿（补充） |
| sec:pn-tunnel | 隧道二极管（补充） |
| fml:pn-eq | 平衡 pn 结的能带 |
| fml:vd | 接触电势差 |
| fml:pn-carrier | 平衡 pn 结的载流子分布 |
| fml:hetero | 突变异质结的能带台阶与接触电势差 |
| fml:xd | 突变结势垒宽度与最大电场（含单边结、偏压） |
| fml:linear | 线性缓变结的势垒宽度 |
| fml:junction-law | 结定律 |
| fml:shockley | 肖克莱方程 |
| fml:gr | 势垒区产生电流与复合电流 |
| fml:ct | 势垒电容 |
| fml:cd | 扩散电容 |
| fml:vb | 击穿机理的判断 |
| rcp:pn-static | 求突变结的静电量 |
| rcp:pn-iv | 求理想二极管的电流 |
| ex:pn-vd ex:pn-est | 课件例题：硅和锗的接触电势差（p22）；势垒区载流子估算（p24） |
| ex:pn-hetero ex:pn-qw | 课堂练习一（异质结能带图，补数值 p-Ge/n-GaAs）、课堂练习二（调制掺杂与二维电子气） |
| ex:pn-depl ex:pn-js ex:pn-cap ex:pn-vb | 零偏势垒宽度、饱和电流与正向电流、反偏 10 V 与电容、雪崩击穿电压 |

本章引用的外章标签：sec:well（ch02）；sec:mass-def（ch03）；sec:drift（ch06）；sec:fermi sec:intrinsic sec:Ei sec:n-regions sec:degenerate（ch05）；sec:injection sec:small-inj sec:quasi-fermi sec:srh-cases sec:einstein sec:device-eqs fml:quasif fml:fick fml:diffeq fml:thick fml:einstein fml:srhU（ch06）；sec:compensation（ch04）；sec:eg-T（ch03）；sec:p-elec sec:p-qm（ch00b）；tab:consts（附录）。

## 2. 术语表条目

pn 结 | 同一块半导体里 p 型区和 n 型区的交界，二极管、晶体管、太阳能电池的基本单元 | | sec:pn-form
突变结 | 交界两侧各自均匀掺杂、杂质浓度在交界面上跳变的 pn 结，合金法做出 | | sec:pn-form
缓变结 | 扩散法做出、杂质浓度在结附近逐渐变化的 pn 结，用线性缓变结或突变结近似 | | sec:pn-form
线性缓变结 | 交界附近净杂质浓度随位置线性变化的 pn 结，$X_D\propto(V_D-V)^{1/3}$ | | sec:pn-form
单边突变结 | 一侧掺杂远重于另一侧（$\mathrm{p^+n}$、$\mathrm{n^+p}$），耗尽层几乎全在轻掺杂一侧 | | sec:pn-form
空间电荷区 | pn 结交界两侧由不能移动的电离杂质构成的带电层 | | sec:pn-form
势垒区 | 同 空间电荷区；能带在这里弯成一道坡，对多子是势垒 | | sec:pn-form
内建电场 | 空间电荷区里由 n 区指向 p 区的电场，阻止多子继续扩散 | | sec:pn-form
接触电势差 | 平衡 pn 结空间电荷区两端的电势差 $V_D=(k_0T/q)\ln(N_DN_A/n_i^2)$，也叫内建电势差 | | sec:pn-vd
内建电势 | 同 接触电势差 | | sec:pn-vd
势垒高度 | 平衡 pn 结的能带弯曲量 $qV_D$，等于接触前两边费米能级之差 | | sec:pn-vd
耗尽层 | 势垒区里载流子几乎被耗尽，只剩电离杂质，所以也叫耗尽层 | | sec:pn-carrier
耗尽层近似 | 势垒区内载流子浓度取零、空间电荷密度等于电离杂质浓度的近似 | | sec:pn-carrier
非平衡 pn 结 | 处于一定偏置状态下的 pn 结，p 接正为正向，反之为反向 | | sec:pn-bias
异质结 | 两种禁带宽度不同的半导体组成的结，能带图由电子亲和能、禁带宽度、功函数决定 | | sec:pn-hetero
电子亲和能 | 导带底到真空能级的能量差 $\chi$ | | sec:pn-hetero
导带阶 | 异质结交界处导带底的台阶 $\Delta E_c=\chi_1-\chi_2$ | | sec:pn-hetero
价带阶 | 异质结交界处价带顶的台阶 $\Delta E_v=(E_{g2}-E_{g1})-(\chi_1-\chi_2)$ | | sec:pn-hetero
量子阱 | 约束电子或空穴的运动、使其能量量子化的势场 | | sec:pn-hetero
调制掺杂 | 宽禁带重掺杂层与不掺杂层组成异质结，载流子转移到不掺杂层，杂质散射弱、迁移率高 | | sec:pn-hetero
二维电子气 | 被约束在界面薄层里、只能在平面内运动的电子 | | sec:pn-hetero
子带 | 量子阱中 $z$ 方向能量 $E_i$ 相同、平面波矢不同的电子态组成的带 | | sec:pn-hetero
超晶格 | 两种半导体薄层交替生长的一维周期结构，层厚小于电子平均自由程；分 I 型、II 型 | | sec:pn-hetero
结定律 | 势垒区边界上少子浓度为平衡值乘 $e^{qV/k_0T}$ | | sec:pn-bias
肖克莱方程 | 理想 pn 结的电流电压方程 $J=J_s(e^{qV/k_0T}-1)$ | | sec:pn-iv
理想 pn 结 | 小注入、突变耗尽层、势垒区无产生复合、玻尔兹曼边界条件四条假设下的 pn 结 | | sec:pn-iv
反向饱和电流 | 肖克莱方程里的 $J_s$，由中性区少子扩散到结边被扫走形成，正比于 $n_i^2$〔抽一口渗水很慢的井〕 | | sec:pn-iv
单向导电性 | 正偏呈低电阻、有较大正向扩散电流，反偏呈高电阻、反向漂移电流很小 | | sec:pn-bias
势垒区产生电流 | 反偏时势垒区里复合中心产生的电子空穴被扫出形成的电流，$J_G=qn_iX_D/(2\tau)$ | | sec:pn-nonideal
势垒区复合电流 | 正偏时注入载流子在势垒区里复合形成的电流，按 $e^{qV/2k_0T}$ 增长 | | sec:pn-nonideal
理想因子 | 正向电流写成 $J\propto e^{qV/(mk_0T)}$ 时的 $m$，扩散为主约 1，复合为主约 2 | | sec:pn-nonideal
串联电阻 | 中性区和电极接触的电阻，大电流时使电流电压曲线弯向电压轴 | | sec:pn-nonideal
势垒电容 | 耗尽层宽度随电压变化引起的电容，$C_T=A\varepsilon_r\varepsilon_0/X_D$ | | sec:pn-cap
扩散电容 | 正偏时中性区储存的注入少子随电压变化引起的电容，按 $e^{qV/k_0T}$ 增长 | | sec:pn-cap
电容电压法 | 由 $1/C_T^2$ 与电压的直线关系求轻掺杂一侧浓度和内建电势 | | sec:pn-cap
变容二极管 | 利用势垒电容随反偏电压变化做成的电调谐电容 | | sec:pn-cap
击穿 | 反偏电压达到 $V_B$ 时反向电流急剧增大的现象 | | sec:pn-break
雪崩击穿 | 强电场下载流子碰撞电离、成倍增殖造成的击穿，轻掺杂结，温度系数为正 | | sec:pn-break
碰撞电离 | 高能载流子撞击晶格，把价带电子打到导带，产生新的电子空穴对 | | sec:pn-break
临界电场 | 估算雪崩击穿用的最大电场阈值，硅约 $3\times10^5$ V/cm | | sec:pn-break
隧道击穿 | 重掺杂结势垒区很薄，价带电子直接隧穿到导带造成的击穿，也叫齐纳击穿，温度系数为负 | | sec:pn-break
齐纳击穿 | 同 隧道击穿 | | sec:pn-break
热击穿 | 反向电流发热使结温和电流互相推高、最终烧毁的击穿 | | sec:pn-break
隧道效应 | 电子以一定几率穿过经典上越不过的薄势垒 | | sec:pn-break
隧道二极管 | 两边都简并的 pn 结，正向特性有峰值、谷值和负阻区，也叫江崎二极管 | | sec:pn-tunnel
负阻区 | 隧道二极管从峰值到谷值、电流随电压增加而下降的一段 | | sec:pn-tunnel

## 3. 题干信号词

pn 结、突变结、接触电势差、内建电势、$N_A$ 和 $N_D$ 同时给出 | 接触电势差 | sec:pn-vd
势垒区某处载流子浓度、耗尽层近似 | 载流子分布 | sec:pn-carrier
异质结、电子亲和能、导带阶、价带阶、二维电子气、超晶格 | 异质结 | sec:pn-hetero
线性缓变结、杂质浓度梯度 | 线性缓变结 | sec:pn-depl
耗尽层宽度、空间电荷区宽度、最大电场、单边突变结、$\mathrm{p^+n}$ | 耗尽层 | sec:pn-depl
正偏、反偏、注入、边界少子浓度、准费米能级分布 | 结定律 | sec:pn-bias
反向饱和电流、二极管电流、肖克莱方程、扩散长度 | 理想电流电压方程 | sec:pn-iv
产生电流、复合电流、理想因子、大注入、串联电阻 | 偏离理想 | sec:pn-nonideal
势垒电容、扩散电容、$C$-$V$、$1/C^2$ | 电容 | sec:pn-cap
击穿电压、雪崩、齐纳、稳压管、临界电场 | 击穿 | sec:pn-break
负阻、峰值电流、谷值电流、两边简并 | 隧道二极管 | sec:pn-tunnel

## 4. 符号

$E_{Fn},E_{Fp}$ | 接触前 n 型、p 型材料各自的平衡费米能级（课件记号，下标；与准费米能级 $E_F^n,E_F^p$ 区分） | eV
$E_{cn}$ | n 区中性区的导带底 | eV
$\chi,W$ | 电子亲和能、功函数 | eV
$\Delta E_c,\Delta E_v$ | 异质结导带阶、价带阶 | eV
$V_{D1},V_{D2}$ | 异质结两侧各自承担的接触电势差 | V
$V_D$ | 接触电势差（内建电势差） | V
$V(x)$ | 静电势，p 区中性区取零 | V
$V$ | 外加电压，正偏为正 | V
$n_{n0},p_{p0}$ | n 区、p 区的平衡多子浓度 | $\mathrm{cm^{-3}}$
$n_{p0},p_{n0}$ | p 区、n 区的平衡少子浓度 | $\mathrm{cm^{-3}}$
$n_p(x),p_n(x)$ | p 区电子、n 区空穴（少子）浓度 | $\mathrm{cm^{-3}}$
$x_n,x_p$ | 耗尽层伸进 n 区、p 区的宽度（冶金结为 $x=0$） | cm
$X_D$ | 耗尽层总宽度 $x_n+x_p$ | cm
$\varepsilon_r,\varepsilon_0$ | 相对介电常数、真空介电常数 | 无量纲，F/cm
$\rho$ | 电荷密度 | $\mathrm{C/cm^3}$
$\mathcal E_m$ | 冶金结处的最大电场（课件写正体 $E_m$，带负号表示方向） | V/cm
$\alpha_j$ | 线性缓变结的杂质浓度梯度（课件也写 $a_j$、$\alpha$） | $\mathrm{cm^{-4}}$
$J_s,I_s$ | 反向饱和电流密度、电流 | $\mathrm{A/cm^2}$，A
$J_G,J_r$ | 势垒区产生电流、复合电流密度 | $\mathrm{A/cm^2}$
$m$ | 理想因子 | 无量纲
$R_s$ | 串联电阻 | Ω
$A$ | 结面积 | $\mathrm{cm^2}$
$C_T,C_D$ | 势垒电容、扩散电容 | F
$V_B$ | 击穿电压 | V
$\mathcal E_c$ | 雪崩击穿临界电场 | V/cm
$I_p,I_V,V_p,V_V$ | 隧道二极管的峰值、谷值电流和对应电压 | A，V

## 5. 来源说明

- 课件讲到的部分记号按课件：$qV_D=E_{Fn}-E_{Fp}$，$V_D=(k_0T/q)\ln(N_DN_A/n_i^2)$，$n(x)=n_{p0}e^{qV(x)/kT}$，电场课件写正体 $E$，正文改花体 $\mathcal E$。
- 课件与计算不符处（正文易错框）：p22 锗结 0.32 V（按 $n_i=2.4\times10^{13}$ 得 0.31 V）；p24 $p(x)\approx10^{-10}N_D$ 应为 $10^{-10}N_A$，$V_D=0.7$ eV 应为 V；p26 $qV_D=E_{F1}-E_{F2}$ 按图取正应为 $E_{F2}-E_{F1}$；p14 缓变结文字照搬突变结；p35 到 p38 标题写 p+-n 但推导是一般突变结。
- 补充部分记号按刘恩科：p 区在左、n 区在右，$-x_p\le x\le x_n$；$n_{p0}$、$p_{n0}$；$J_s=qD_nn_{p0}/L_n+qD_pp_{n0}/L_p$；$J_r=qn_iX_D/(2\tau)\,e^{qV/2k_0T}$；$C_D=(Aq^2/k_0T)(n_{p0}L_n+p_{n0}L_p)e^{qV/k_0T}$。
- 课件和教材都把接触前的两个费米能级写成 $E_{Fn}$、$E_{Fp}$（下标），本书准费米能级是上标 $E_F^n$、$E_F^p$，正文沿用课件记号并在易错框里区分。
- 雪崩击穿电压用临界电场估算（$\mathcal E_c=3\times10^5$ V/cm 为题设），不是教材的电离积分推导。
