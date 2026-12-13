# ch06-noneq 章节笔记

## 1. 标签

计划内的 sec 标签全部定义：sec:injection sec:small-inj sec:photocond sec:lifetime sec:gen-steady sec:quasi-fermi sec:rec-mech sec:direct-rec sec:srh sec:srh-cases sec:au-si sec:surface-rec sec:auger sec:trap sec:diffusion sec:diff-cases sec:drift sec:einstein sec:continuity sec:cont-examples sec:device-eqs。

另加：
- sec:recomb 复合理论总节
- fml:smallinj 小注入条件；fml:photocond 附加光电导；fml:lifetime 寿命与净复合率；fml:gtau 恒定光照建立过程
- fml:quasif 准费米能级公式；rcp:quasif 求准费米能级
- fml:direct 直接复合寿命；fml:srh4 间接复合四过程；fml:n1p1 $n_1,p_1$；fml:srhU 间接复合净复合率一般式；fml:srhsmall 小注入寿命；rcp:srh 间接复合题
- fml:surface 表面复合与边界条件；fml:auger 俄歇；fml:trap 陷阱积累的电子
- fml:fick 扩散流密度与扩散电流；fml:diffeq 扩散方程与扩散长度；fml:thick 厚样品；fml:thin 有限厚与薄样品；fml:probe 探针注入；rcp:diff 稳态扩散题
- fml:drift 漂移与电导率；fml:einstein 爱因斯坦关系；fml:jtotal 总电流；fml:jquasi 准费米能级写电流
- fml:continuity 连续性方程；rcp:cont 用连续性方程解题；fml:device 漂移扩散模型三组方程
- ex:smallinj ex:quasif ex:direct ex:ausi ex:diffthick ex:rho ex:einstein ex:cont1 ex:cont2 ex:cont3

本章引用的外章标签：sec:direct（ch02 直接与间接带隙）。

## 2. 术语表条目

非平衡载流子 | 外界作用下偏离平衡值的载流子浓度 $n=n_0+\Delta n$，$p=p_0+\Delta p$ | | sec:injection
过剩载流子 | 比平衡多出来的那一部分 $\Delta n=\Delta p$，成对产生 | | sec:injection
光注入 | 光子能量大于 $E_g$，把价带电子打上导带，成对产生电子空穴 | | sec:injection
电注入 | pn 结正偏时向对面注入少子 | | sec:injection
少子抽取 | pn 结反偏时少子被电场拉走，$\Delta p<0$ | | sec:injection
小注入 | 过剩浓度远小于多子浓度，多子几乎不变、少子变化巨大 | | sec:small-inj
大注入 | 过剩浓度接近或超过多子浓度 | | sec:small-inj
附加光电导 | 光照使电导率增加 $\Delta\sigma=\Delta p\,q(\mu_n+\mu_p)$ | | sec:photocond
光电导衰减法 | 脉冲光照后看样品电压衰减，读出寿命 | | sec:lifetime
寿命 | 过剩载流子的平均存活时间，按 $e^{-t/\tau}$ 衰减〔漏水桶的时间常数〕 | | sec:lifetime
少子寿命 | 小注入时寿命由少子决定，常这样称呼 | | sec:lifetime
净复合率 | 单位时间单位体积净复合掉的电子空穴对数，$U=\Delta p/\tau$ | | sec:lifetime
产生率 | 单位时间单位体积产生的电子空穴对数 | | sec:gen-steady
准费米能级 | 非平衡时导带电子、价带空穴各自的费米能级 $E_F^n$、$E_F^p$，间距衡量偏离平衡的程度 | | sec:quasi-fermi
直接复合 | 导带电子直接跳回价带与空穴复合，$U=r(np-n_i^2)$ | | sec:direct-rec
复合系数 | 直接复合中的 $r$，单位 $\mathrm{cm^3/s}$，只与温度有关 | | sec:direct-rec
间接复合 | 通过禁带中的复合中心分两步复合（SRH）〔河中间的踏脚石〕 | | sec:srh
复合中心 | 能俘获电子也能俘获空穴的深能级杂质或缺陷 | | sec:srh
SRH 复合 | 同 间接复合 | | sec:srh
俘获系数 | 复合中心俘获电子或空穴的能力 $r_n$、$r_p$，单位 $\mathrm{cm^3/s}$ | | sec:srh
有效复合中心 | 能级靠近禁带中线的深能级，$n_1$、$p_1$ 都小，复合最强 | | sec:srh-cases
掺金 | 硅中掺金引入复合中心，把寿命降到纳秒级，用于高速开关器件 | | sec:au-si
表面复合 | 表面态充当复合中心，作为扩散方程的边界条件 | | sec:surface-rec
表面复合速度 | $U_s=s\,(\Delta p)_s$ 中的 $s$，单位 cm/s | | sec:surface-rec
俄歇复合 | 复合放出的能量交给第三个载流子，窄禁带、高温、重掺杂时重要 | | sec:auger
辐射复合 | 复合时放出光子，直接带隙材料为主 | | sec:rec-mech
陷阱 | 只俘获一种载流子、使其暂时滞留的能级，拉长恢复时间 | | sec:trap
扩散 | 浓度不均匀时载流子由浓处流向稀处〔墨水在清水里散开〕 | | sec:diffusion
扩散系数 | 菲克定律 $S=-D\,\mathrm{d}n/\mathrm{d}x$ 中的 $D$，单位 $\mathrm{cm^2/s}$ | | sec:diffusion
扩散长度 | $L=\sqrt{D\tau}$，少子在寿命内扩散的平均距离 | | sec:diffusion
扩散速度 | $D/L$，厚样品中流密度与浓度之比 | | sec:diff-cases
漂移 | 电场推动下的定向运动，$v_d=\mu\mathcal E$ | | sec:drift
迁移率 | 单位电场下的漂移速度，$\mu=q\tau_m/m_c$ | | sec:drift
晶格散射 | 载流子被晶格振动（声子）散射，$\mu_L\propto T^{-3/2}$ | | sec:drift
电离杂质散射 | 载流子被电离杂质的库仑场散射，$\mu_I\propto T^{3/2}/N_I$ | | sec:drift
电阻率 | $\rho=1/\sigma$，单位 $\Omega\cdot\mathrm{cm}$ | | sec:drift
自建电场 | 掺杂不均匀时扩散造成电荷分离而产生的电场 | | sec:einstein
爱因斯坦关系 | $D/\mu=k_0T/q$，室温 0.0259 V，非简并适用 | | sec:einstein
丹倍效应 | 电子空穴扩散快慢不同而在样品中产生电场 | | sec:einstein
双极扩散 | 电子空穴在丹倍电场作用下以同一速度一起扩散 | | sec:einstein
连续性方程 | 浓度变化率 = 流入净数 − 复合 + 产生〔记账〕 | | sec:continuity
海恩斯-肖克利实验 | 看少子脉冲漂移和展宽，同时测出 $\mu_p$、$D_p$ | | sec:cont-examples
泊松方程 | 电荷决定电势：$\nabla\cdot(\varepsilon\nabla\psi)=-\rho$ | | sec:device-eqs
漂移扩散模型 | 输运、泊松、连续性三组方程联立，器件仿真的基础 | | sec:device-eqs

## 3. 题干信号词

光照、注入、撤去光照、衰减 | 寿命与指数衰减 | sec:lifetime
突然光照、持续光照、稳态值 | 建立过程 $g\tau(1-e^{-t/\tau})$ | sec:gen-steady
附加电导、光电导、电阻率变化 | 附加光电导 | sec:photocond
准费米能级、$E_{Fn}$、$E_{Fp}$、偏离平衡 | 准费米能级 | sec:quasi-fermi
复合系数 $r$、本征材料寿命 | 直接复合 | sec:direct-rec
复合中心、俘获系数、$N_t$、深能级、掺金 | 间接复合 | sec:srh
表面复合速度 $s$ | 表面复合边界条件 | sec:surface-rec
扩散长度、扩散电流、一面光照、样品很厚、薄片、探针 | 稳态扩散三种解 | sec:diff-cases
迁移率、电阻率、电导率 | 漂移 | sec:drift
扩散系数与迁移率、$k_0T/q$ | 爱因斯坦关系 | sec:einstein
光脉冲、外加电场、脉冲移动和展宽 | 连续性方程例 3 | sec:cont-examples

## 4. 符号

$\Delta n,\Delta p$ | 过剩载流子浓度 | $\mathrm{cm^{-3}}$
$\tau,\tau_n,\tau_p$ | 寿命（电子、空穴） | s
$P$ | 每个过剩载流子单位时间的复合几率 $1/\tau$ | $\mathrm{s^{-1}}$
$U$ | 净复合率 | $\mathrm{cm^{-3}s^{-1}}$
$g,g_L$ | 产生率 | $\mathrm{cm^{-3}s^{-1}}$
$r$ | 直接复合系数 | $\mathrm{cm^3s^{-1}}$
$E_F^n,E_F^p$ | 电子、空穴准费米能级 | eV
$N_t$ | 复合中心浓度 | $\mathrm{cm^{-3}}$
$E_t$ | 复合中心能级 | eV
$n_t$ | 复合中心上的电子浓度 | $\mathrm{cm^{-3}}$
$r_n,r_p$ | 电子、空穴俘获系数 | $\mathrm{cm^3s^{-1}}$
$s_-,s_+$ | 电子、空穴激发几率 | $\mathrm{s^{-1}}$
$n_1,p_1$ | 费米能级在 $E_t$ 时的电子、空穴浓度 | $\mathrm{cm^{-3}}$
$s$ | 表面复合速度 | cm/s
$S_n,S_p$ | 粒子流密度 | $\mathrm{cm^{-2}s^{-1}}$
$D_n,D_p$ | 扩散系数 | $\mathrm{cm^2/s}$
$L_n,L_p$ | 扩散长度 | cm
$\mu_n,\mu_p$ | 迁移率 | $\mathrm{cm^2/(V\cdot s)}$
$\tau_m$ | 平均自由时间 | s
$\sigma,\rho$ | 电导率、电阻率 | S/cm，$\Omega\cdot$cm
$J_n,J_p$ | 电流密度 | $\mathrm{A/cm^2}$
$\mathcal E$ | 电场强度（花体，和能量 $E$ 区分，与第零章一致） | V/cm
$\psi,\phi_n,\phi_p$ | 静电势、电子与空穴准费米势 | V
$N_p$ | 光脉冲单位面积产生的空穴数 | $\mathrm{cm^{-2}}$

## 5. 课件疑点

- \[5-1 p45\]：文字导出为 `Ge：r=6.5×10-4 cm3/s`，按 $\tau=0.3\,\mathrm s$ 反推应为 $6.5\times10^{-14}\,\mathrm{cm^3/s}$，正文按后者写。
- 课件第 5 章目录有 5.5 陷阱效应，但只有几页图片，正文按刘恩科补了简述。
- 漂移、散射与霍尔效应已按课件第 4 章和 6-H 独立成第 6 章（ch05b-drift），本章 sec:drift 保留为简短回顾并指向第 6 章；迁移率表是常用典型值。
- 课件里电场 $E$ 和能量 $E$ 同字母；正文第 6、7、8 章的电场统一写成花体 $\mathcal E$，与第零章一致。
