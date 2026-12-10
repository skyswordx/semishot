# ch02-band 章节笔记

## 1. 标签
- ch:band 第 2 章
- sec:split 能级分裂；ex:spacing 能级间距与动能增量估算（课件讨论题 1-2 p10、p16）
- sec:si-band 硅 4N+4N
- sec:classify 导体半导体绝缘体；fml:band-defs 导带价带禁带定义
- sec:qm-steps 五步法；rcp:qm-steps
- sec:free-e 自由电子；fml:free-e（含 k 两种约定的易错框）
- sec:well 无限深势阱与氢原子；fml:well；ex:well1nm 1 nm 势阱补充例
- sec:bloch 单电子近似与布洛赫定理；fml:bloch
- sec:kp 克龙尼克-潘纳模型；fml:kp；rcp:kp-gap；ex:kp-gap 课件例题 P'=8, a=4.5 Å
- sec:bz 布里渊区；fml:bz 能带四条性质
- sec:band-assume 三个近似
- sec:direct 直接与间接带隙
- sec:band-tune 应力、尺寸、超晶格

## 2. 术语表
能带 | 原子能级分裂成的 $N$ 个准连续能级〔一亿人做操，动作排成密谱〕 | | sec:split
能级分裂 | 原子靠近后一个能级变成 $N$ 个 | | sec:split
共有化运动 | 外层电子不属于某个原子，在整个晶体里运动 | | sec:bloch
准连续 | 能级间距约 $10^{-20}\,\mathrm{eV}$，可当连续 | | ex:spacing
满带、空带、半满带 | 被电子占满、全空、部分占据的带；只有不满的带导电 | | sec:split
成键态、反键态 | 轨道同号、异号叠加；分别连成价带、导带 | | sec:split
价带 | $T=0$ 时填满的最高能带，顶为 $E_v$ | | sec:classify
导带 | $T=0$ 时全空的最低能带，底为 $E_c$ | | sec:classify
禁带（带隙） | $E_v$ 到 $E_c$ 之间没有状态的范围，宽 $E_g$ | | sec:classify
sp3 杂化 | 3s3p 的 $8N$ 个状态重分成上下各 $4N$ | | sec:si-band
薛定谔方程 | 电子波函数满足的方程 | | sec:qm-steps
波函数 $\psi$ | $|\psi|^2$ 是找到电子的概率密度 | | sec:qm-steps
波矢 $k$ | $2\pi/\lambda$，标记运动状态；$p=\hbar k$ | | sec:free-e
自由电子 | $V=0$，$E=\hbar^2k^2/2m_0$ | | sec:free-e
无限深势阱 | 关在盒子里，$E_n=n^2h^2/8m_0a^2$〔琴弦〕 | | sec:well
单电子近似 | 一个电子在其余电子的平均周期势里运动 | | sec:bloch
布洛赫定理 | $\psi_k=u_k(x)e^{ikx}$，$u_k$ 与晶格同周期 | | sec:bloch
近自由电子模型、紧束缚模型 | 从自由电子或孤立原子出发的两种近似 | | sec:well
克龙尼克-潘纳模型 | 方势垒周期势；$P'\sin\alpha a/\alpha a+\cos\alpha a=\cos ka$ | | sec:kp
布里渊区 | 禁带所在的 $k=n\pi/a$ 把 $k$ 轴分成的区 | | sec:bz
简约布里渊区 | 把各能带平移进 $-\pi/a<k\le\pi/a$ 画 | | sec:bz
布拉格反射 | $k=n\pi/a$ 时电子波被晶格反射成驻波，开出禁带 | | sec:bz
绝热近似 | 算电子时原子核不动 | | sec:band-assume
直接带隙 | 导带底与价带顶在同一 $k$，GaAs；发光强 | | sec:direct
间接带隙 | 不在同一 $k$，Si、Ge；跃迁需要声子 | | sec:direct
声子 | 晶格振动的能量子，能量小动量大 | | sec:direct
超晶格 | 两种材料周期交替生长，人为大周期 | | sec:band-tune
量子点 | 纳米尺寸晶体，能级重新分立 | | sec:band-tune

## 3. 信号词
允带宽度、$10^{20}$ 个原子、能级间距 | 准连续估算 | ex:spacing
无限深势阱、宽度 $a$ | 势阱能级 | sec:well
$P'$、$\alpha a$、$ka=\pi$ 处禁带宽度 | KP 图解 | sec:kp
周期势、布洛赫函数 | 布洛赫定理 | sec:bloch
每个能带容纳多少电子、原胞数 $N$ | 布里渊区状态数 | sec:bz
直接、间接、发光、声子 | 带隙类型 | sec:direct

## 4. 符号
$\psi$ | 波函数 |
$V(x)$ | 势能 | eV 或 J
$\hbar$ | 约化普朗克常数 $h/2\pi$ | J s
$k$ | 波矢（本书 $2\pi/\lambda$） | cm⁻¹ 或 m⁻¹
$u_k(x)$ | 布洛赫函数的周期部分 |
$P'$ | KP 模型势垒强度 $m_0V_0ba/\hbar^2$ | 无量纲
$\alpha$ | $\sqrt{2m_0E}/\hbar$ | m⁻¹
$N$ | 晶体原胞数 |

## 5. 课件疑点
- 课件 k 有两种约定（1-2 p24 用 2π/λ；p41–43、p30、p67 用 1/λ，e^{i2πkx}，边界 n/2a），已写易错框，本书统一 2π/λ。
- 1-2 p14 说 1.1 eV 对应可见光，实为约 1.1 μm 近红外，已写易错框。
- 1-2 p63 例题结果 3.12 eV（除以 1.6e-19），用 1.602e-19 为 3.11 eV；tests/test_band.py 核对。
