# ch05-stat 章节笔记

## 标签
- 节：sec:dos 三维态密度；sec:dos-dim 一维二维态密度；sec:fermi 费米能级与费米分布；sec:boltz 玻尔兹曼近似；sec:n0p0 $n_0,p_0$ 与 $N_c,N_v$；sec:np 浓度积；sec:intrinsic 本征载流子浓度；sec:Ei 本征费米能级；sec:imp-occ 杂质能级占据几率；sec:neutral 电中性条件；sec:n-regions n 型四温区；sec:EF-doping 费米能级与掺杂；sec:compensated 补偿半导体；sec:degenerate 简并与费米积分；sec:degen-criterion 简并判据与临界浓度
- 例：ex:mdn 状态密度有效质量；ex:dos-kT 课件 3-1 p16；ex:dos-1eV 课件 3-1 p17；ex:fermi1 课件 p35；ex:fermi2 课件 p36、p37；ex:given-EF 课件 3-2 p16；ex:gaas-ni 课件 3-2 p15；ex:Ei-si 课件 3-2 p14；ex:nsi-300 室温掺磷硅；ex:upper-T 强电离区上限温度 566 K；ex:comp-si 补偿硅
- 公式框：fml:dos3d fml:fermi fml:boltz fml:n0p0 fml:np fml:ni fml:Ei fml:impocc fml:neutral fml:regions fml:strong fml:degen fml:degencrit
- 套路框：rcp:dos（态密度四步法）rcp:n0deriv（推导 n0）rcp:ntype（已知掺杂求 n0、p0、EF）

## 术语表条目
态密度 | 单位能量间隔内的状态数 $g(E)=dZ/dE$〔座位数〕 |  | sec:dos
k 空间 | 以波矢分量为坐标的空间，每个允许的 $k$ 占 $(2\pi)^3/V$ |  | sec:dos
状态密度有效质量 | 多能谷、多价带时把态密度凑成单球形式的等效质量，Si $m_{dn}=1.08m_0$ |  | sec:dos
费米能级 | 电子系统的化学势；占据几率正好 1/2 的能量；平衡时处处相同 |  | sec:fermi
费米分布函数 | 能量 $E$ 的状态有电子的几率 $1/(1+e^{(E-E_F)/k_0T})$〔上座率〕 |  | sec:fermi
玻尔兹曼近似 | $E-E_F\gg k_0T$ 时把费米分布换成 $e^{-(E-E_F)/k_0T}$ |  | sec:boltz
非简并 | 可以用玻尔兹曼近似的情形，$E_c-E_F>2k_0T$ |  | sec:boltz
有效状态密度 $N_c,N_v$ | 把整个能带压到带边上的等效状态数，硅约 $10^{19}\,\mathrm{cm^{-3}}$ |  | sec:n0p0
浓度积 | $n_0p_0=n_i^2$，与掺杂无关〔跷跷板〕 |  | sec:np
本征半导体 | 不掺杂、无缺陷，$n_0=p_0=n_i$ |  | sec:intrinsic
本征载流子浓度 $n_i$ | $\sqrt{N_cN_v}e^{-E_g/2k_0T}$，Si 室温 $1.5\times10^{10}$ |  | sec:intrinsic
本征费米能级 $E_i$ | 本征时的 $E_F$，在禁带中线附近 |  | sec:Ei
电离施主浓度 $n_D^+$ | 已经把电子交出去的施主，$N_D/(1+2e^{(E_F-E_D)/k_0T})$ |  | sec:imp-occ
简并因子 $g_D$、$g_A$ | 杂质能级只能放一个电子但自旋两选一，$g_D=2$、$g_A=4$ |  | sec:imp-occ
电中性条件 | $n_0+p_A^-=p_0+n_D^+$，定出 $E_F$ 的方程 |  | sec:neutral
弱电离区 | 低温，只有少数杂质电离，$n_0\propto e^{-\Delta E_D/2k_0T}$ |  | sec:n-regions
强电离区（饱和区） | 杂质全电离、本征激发可忽略，$n_0=N_D$，器件工作区 |  | sec:n-regions
过渡区 | 杂质全电离，本征激发开始和掺杂可比 |  | sec:n-regions
本征激发区 | 高温，$n_i\gg N_D$，掺杂失去控制 |  | sec:n-regions
多数载流子、少数载流子 | n 型中电子多、空穴少；p 型反之 |  | sec:EF-doping
补偿半导体 | 同时含施主和受主，有效掺杂 $N_D-N_A$ |  | sec:compensated
简并半导体 | $E_F$ 接近或进入能带，必须用费米积分 |  | sec:degenerate
费米积分 $F_{1/2}$ | 简并时代替指数的积分，查表 |  | sec:degenerate
简并判据 | $E_c-E_F>2k_0T$ 非简并，$0\sim2k_0T$ 弱简并，$E_F\ge E_c$ 简并 |  | sec:degen-criterion

## 题干信号词
态密度、状态数、k 空间、单位能量间隔 | 态密度推导 | sec:dos
量子阱、二维、一维、量子线 | 低维态密度 | sec:dos-dim
占据几率、$E_F+k_0T$ 处 | 费米分布 | sec:fermi
费米能级比导带低多少 eV，求浓度 | $n_0=N_c e^{-(E_c-E_F)/k_0T}$ | sec:n0p0
本征载流子浓度、升温到多少 K | $n_i(T)$ | sec:intrinsic
本征费米能级偏离禁带中央 | $E_i$ | sec:Ei
掺杂浓度、室温、求 $n_0,p_0,E_F$ | 强电离区 | sec:n-regions
低温、冻结、弱电离、电离能测量 | 弱电离区 | sec:n-regions
高温、本征激发、极限工作温度 | 过渡区、本征区 | sec:n-regions
同时含施主和受主求载流子浓度 | 补偿半导体 | sec:compensated
重掺杂、简并、费米能级进入导带 | 简并 | sec:degen-criterion

## 符号
$g(E)$, $g_c$, $g_v$ | 态密度 | J^-1（单位体积再除 V）
$f(E)$ | 费米分布函数 | 无量纲
$E_F$, $E_i$ | 费米能级、本征费米能级 | eV
$k_0T$ | 热能，300 K 为 0.0259 eV | eV
$N_c$, $N_v$ | 导带、价带有效状态密度 | cm^-3
$m_{dn}$, $m_{dp}$ | 电子、空穴状态密度有效质量 | $m_0$
$n_0$, $p_0$ | 平衡电子、空穴浓度 | cm^-3
$n_i$ | 本征载流子浓度 | cm^-3
$n_D$, $n_D^+$ | 未电离、已电离施主浓度 | cm^-3
$p_A$, $p_A^-$ | 未电离、已电离受主浓度 | cm^-3
$g_D$, $g_A$ | 施主、受主能级的简并因子（2、4） | 无量纲
$D_-$ | 未电离施主所占比例 | 无量纲
$F_{1/2}(\xi)$ | 费米积分，$\xi=(E_F-E_c)/k_0T$ | 无量纲

## 课件疑点
- 3-3 p48 费米积分表里 $\xi=-4,-3,-2$ 的玻尔兹曼相对误差（0.014、0.026、0.043）与数值积分（0.0065、0.017、0.047）略有出入，已在表下说明，不影响结论。
- 3-2 p13 本征材料的杂质含量上限写成 Ge $10^9$、Si $10^{12}$、GaAs $10^{15}\,\mathrm{cm^{-3}}$，按浓度读和 $n_i$ 矛盾；正文按杂质原子占全部原子的比例 $10^{-9}$、$10^{-12}$、$10^{-15}$ 来写（$n_i$ 除以原子密度分别约 $5\times10^{-10}$、$3\times10^{-13}$、$2.5\times10^{-16}$），并在易错框里说明课件原文。
- Si 的 $N_v$ 在参数表是 $1.1\times10^{19}$，例题用 $1.04\times10^{19}$；$m_{dp}$ 表里 $0.59m_0$，例题（3-2 p14）用 $0.56m_0$。正文保留课件例题的 0.56，并注明用 0.59 得 $-11.7\,\mathrm{meV}$，结论不变。
