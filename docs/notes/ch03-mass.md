# ch03-mass 章节笔记

## 1. 标签

计划内的 sec 标签全部定义：sec:mass-def sec:velocity sec:accel sec:mass-meaning sec:hole sec:sigma sec:ellipsoid sec:cyclotron sec:peaks sec:si-ge sec:iii-v sec:eg-T。

另加：
- fml:mass-def 有效质量定义；fml:vg 群速度；fml:newton 晶体中电子运动方程；fml:mass-meaning 有效质量的意义
- rcp:mass-from-Ek 已知 E(k) 求禁带宽度和有效质量
- fml:hole 空穴性质；fml:sigma 电导率；fml:ellipsoid 等能面方程；fml:mass-avg 态密度有效质量与电导有效质量
- fml:cyclotron-iso / fml:cyclotron-aniso 回旋共振频率；rcp:peaks 数吸收峰
- fml:band-params Si/Ge/GaAs 能带参数；fml:varshni 禁带宽度温度关系
- ex:mass-discuss 讨论题：哪条带有效质量大；ex:mass-liu11 刘恩科习题 1-1；ex:sigma-si 本征硅电导率；ex:cyclotron-num 回旋频率数值；ex:peaks 吸收峰个数；ex:varshni 300 K 禁带宽度

本章引用的外章标签：sec:direct sec:bloch sec:split sec:kp sec:bz sec:drift sec:intrinsic sec:fermi sec:dos。

## 2. 术语表条目

有效质量 | 把晶格周期势的作用打包进质量，$1/m^*=\frac{1}{\hbar^2}\frac{d^2E}{dk^2}$〔E-k 曲线越弯越轻〕 | | sec:mass-def
负有效质量 | 价带顶附近电子的 $m^*<0$，外力推它反而减速 | | sec:mass-meaning
群速度 | 电子波包的平均速度 $v=\frac1\hbar\frac{dE}{dk}$ | | sec:velocity
准动量 | $\hbar k$，满足 $\hbar\dot k=F$，但不是真实动量 | | sec:accel
空穴 | 价带中的空状态，等效为带 $+q$、有效质量为正的粒子〔停车场里的空位在挪动〕 | | sec:hole
重空穴 | 价带顶两支简并带中曲率小（质量大）的一支 | | sec:si-ge
轻空穴 | 价带顶两支简并带中曲率大（质量小）的一支 | | sec:si-ge
电导率 | $\sigma=nq\mu_n+pq\mu_p$，两种载流子都贡献 | | sec:sigma
等能面 | k 空间里能量相同的点连成的曲面，各向同性是球，各向异性是椭球 | | sec:ellipsoid
纵向有效质量 | 沿椭球长轴（能谷所在晶轴）的有效质量 $m_l$ | | sec:ellipsoid
横向有效质量 | 垂直于长轴的有效质量 $m_t$ | | sec:ellipsoid
能谷 | 导带极小值所在的 k 点附近，硅 6 个，锗 4 个（8 个半谷） | | sec:si-ge
回旋共振 | 磁场中电子绕圈的频率 $\omega_c=qB/m^*$ 与交变场频率相等时强烈吸收，用来测有效质量 | | sec:cyclotron
吸收峰数目 | 磁场方向与各能谷长轴夹角余弦平方有几种不同值就有几个峰 | | sec:peaks
态密度有效质量 | 多能谷、各向异性时算态密度用的等效质量 $m_{dn}=s^{2/3}(m_lm_t^2)^{1/3}$ | | sec:ellipsoid
电导有效质量 | 算迁移率、电导用的等效质量 $3/m_c=1/m_l+2/m_t$ | | sec:ellipsoid
Varshni 公式 | $E_g(T)=E_g(0)-\alpha T^2/(T+\beta)$，升温禁带变窄 | | sec:eg-T
自旋轨道耦合裂距 | 价带第三支（分裂带）离价带顶的距离 | | sec:iii-v
直接带隙（本章用法） | GaAs、InSb 导带底与价带顶都在 Γ 点 | | sec:iii-v

## 3. 题干信号词

E(k)=…，求有效质量 / 速度 | 二阶导、一阶导 | sec:mass-def
两条 E-k 曲线，哪条有效质量大 | 看弯曲程度（开口宽的重） | sec:mass-meaning
价带顶电子、负有效质量 | 有效质量的意义、空穴 | sec:hole
磁场、微波吸收、共振频率 | 回旋共振 | sec:cyclotron
磁场沿 [111]/[110]/[100]，几个吸收峰 | 数 cos²θ | sec:peaks
纵向、横向有效质量，椭球 | 等能面 | sec:ellipsoid
Eg 随温度、Varshni、α、β | 禁带宽度温度关系 | sec:eg-T

## 4. 符号

$m^*,m_n^*,m_p^*$ | 有效质量（电子、空穴） | $m_0$
$m_l,m_t$ | 纵向、横向有效质量 | $m_0$
$(m_p)_h,(m_p)_l$ | 重空穴、轻空穴有效质量 | $m_0$
$m_{dn},m_c$ | 态密度有效质量、电导有效质量 | $m_0$
$v,v_g$ | 群速度 | cm/s
$\hbar k$ | 准动量 | J·s/m
$\omega_c$ | 回旋共振角频率 | rad/s
$B$ | 磁感应强度 | T
$\alpha,\beta,\gamma$ | 磁场相对椭球主轴的方向余弦 | 无
$\mu_n,\mu_p$ | 迁移率 | cm²/(V·s)
$\sigma$ | 电导率 | S/cm
$\alpha_V,\beta_V$（正文写 $\alpha,\beta$） | Varshni 参数 | eV/K，K

## 5. 课件笔误与疑点

- 课件 1-4 p23 写硅导带极小值在 L 点，与同课件 p21 和回旋共振分析矛盾；L 点是锗，硅在 ⟨100⟩ 方向约 0.85 处。已写进【易错】框。
- 课件 1-4 p22 的空穴有效质量（Si 重空穴 0.53m₀、Ge 重空穴 0.36m₀）与常见教材取值略有出入，正文按课件取值。
- 课件 1-2、1-3 里 k 有 $2\pi/\lambda$ 与 $1/\lambda$ 两种约定，本章统一用 $\hbar k$ 写法，并在正文提醒与 $h$、$\pm1/(2a)$ 写法不能混用。
