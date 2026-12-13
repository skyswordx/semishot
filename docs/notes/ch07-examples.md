# ch07-examples 章节笔记（已并入各章末本章习题精解）

原第 9 章综合例题（`tex/ch07-examples.tex`）已不再引入 `main.tex`：已被题库清单覆盖的 11 道例题已删除（其中更好的讲解并入对应 `tiku` 框），未被覆盖的 17 道例题已迁入对应章的 `tex/tiku-<章>.tex` 末尾 `\subsection{补充例题}` 并保留原 `ex7:*` 标签。

## 1. 保留与迁移标签

| 标签 | 内容 |
| --- | --- |
| ch:examples | 第 9 章 综合例题与答卷格式 |
| sec:ex-template | 答卷五步格式（含 rcp:answer） |
| sec:ex-crystal | 晶体结构例题 |
| sec:ex-band | 能带例题 |
| sec:ex-mass | 有效质量、回旋共振例题 |
| sec:ex-impurity | 杂质例题 |
| sec:ex-stat | 平衡统计例题 |
| sec:ex-noneq | 非平衡例题 |
| ex7:vol ex7:planes ex7:lines | 体、面、线密度（课件练习 1 到 3） |
| ex7:spacing | 能级间距与动能增量 |
| ex7:well | 1 nm 势阱能级 |
| ex7:kp | KP 求禁带宽度（P'=8，a=4.5 Å，得 3.12 eV） |
| ex7:liu11 | 一维晶格 E(k)（a=0.25 nm 变式） |
| ex7:cyc | 硅回旋共振峰数与频率 |
| ex7:hyd | 类氢模型 |
| ex7:dos ex7:dos1ev | 态密度积分 |
| ex7:fermi | 费米分布五问 |
| ex7:givenef ex7:gaasni ex7:ei | 已知 EF 求浓度、GaAs 的 ni、Ei 偏移 |
| ex7:strong ex7:incomplete ex7:freeze | 强电离检验、不完全电离、冻析 |
| ex7:intrinsicT ex7:degen | 进入本征区的温度、简并临界浓度 |
| ex7:photo ex7:qf ex7:time ex7:direct | 光电导、准费米能级、时间解、直接复合 |
| ex7:diff ex7:probe ex7:pulse ex7:field | 扩散、探针、脉冲漂移、自建电场 |

## 2. 术语表条目

冻析 | 低温下施主大多没电离，载流子被冻在杂质能级上〔天太冷人都不出门〕 | | ex7:freeze
海恩斯-肖克利实验 | 用光脉冲在电场中的漂移距离测少子迁移率 | | ex7:pulse
自建电场 | 掺杂不均匀时为抵消扩散电流而自发形成的电场，$\mathcal E=\frac{\kT}{q}\frac{1}{\lambda}$ | | tk:X-40-1

## 3. 题干信号词

晶格常数、每立方厘米原子数 | 原子体密度 | ex7:vol
(100)、(110)、(111) 面 | 面密度 | ex7:planes
$10^{20}$ 个原子、允带宽 1 eV | 能级间距估算 | ex7:spacing
$P'$、$ka=\pi$ 处禁带宽度 | KP 模型数值解 | ex7:kp
给出 $\Ec(k)$、$\Ev(k)$ 表达式 | 求禁带、有效质量、准动量 | ex7:liu11
磁场沿 [111]、吸收峰 | 回旋共振 | ex7:cyc
类氢、玻尔半径 | 浅能级电离能 | ex7:hyd
$\Ec$ 到 $\Ec+\kT$ 之间状态数 | 态密度积分 | ex7:dos
占据几率、费米能级位于何处 | 费米分布 | ex7:fermi
费米能级比导带低 0.25 eV | 已知 EF 求浓度 | ex7:givenef
300 K 与 450 K 的 $\nit$ | 本征浓度的温度依赖 | ex7:gaasni
掺杂很重、是否全部电离 | 不完全电离 | ex7:incomplete
50 K、低温 | 弱电离区 | ex7:freeze
多高温度本征激发占主导 | 本征区温度 | ex7:intrinsicT
附加电导率 | 光电导 | ex7:photo
撤去光照、衰减到 1% | 寿命指数衰减 | ex7:time
突然受到光照 | $g\tau(1-\ee^{-t/\tau})$ | ex7:time
复合几率 r、本征材料寿命 | 直接复合 | ex7:direct
扩散长度、样品很厚 | 厚样品稳态扩散 | ex7:diff
探针注入 | 球对称扩散 | ex7:probe
光脉冲、外电场 | 漂移加扩散的高斯包 | ex7:pulse
掺杂不均匀、热平衡 | 自建电场 | ex7:field

## 4. 符号

$P'$ | KP 模型的势垒强度参数 | 无量纲
$\alpha$ | $\sqrt{2m_0E}/\hbar$ | $\mathrm{m^{-1}}$
$f_c$，$\omega_c$ | 回旋共振频率、角频率 | Hz，rad/s
$g_L$ | 光生产生率 | $\mathrm{cm^{-3}s^{-1}}$
$N_p$ | 脉冲在单位截面上产生的空穴数 | $\mathrm{cm^{-2}}$
$\lambda$（ex7:field） | 掺杂指数分布的特征长度 | cm

## 5. 课件笔误与疑点

- 1-1 p20：Si 原子体密度写成 $5.25\times10^{22}$，按 $8/a^3$ 应为 $5.00\times10^{22}$；Si、Ge 两行单位写成 atom/cm²，应为 cm⁻³。
- 5-1 p45：Ge 的直接复合几率印成 $6.5\times10^{-4}$，应为 $6.5\times10^{-14}\,\mathrm{cm^3/s}$；Si 一行 $r=10^{-11}$ 与 $\tau=0.3\,\mathrm s$ 不符，按 $\nit=1.5\times10^{10}$ 算是 3.3 s。
- 3-2 的参数表与同页例题取值不同（Si 的 $\Nv$、$\mdp$，GaAs 的 $\Nc,\Nv,\Eg$），第 9 章各题按所引课件例题的取值，并在题干写明。
