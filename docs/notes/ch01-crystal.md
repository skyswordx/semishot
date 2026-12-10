# ch01-crystal 章节笔记

## 1. 标签
- ch:crystal 第 1 章
- sec:lattice 晶体、晶胞、原胞、三种立方；rcp:count-cell 数晶胞原子
- sec:miller 密勒指数；rcp:miller 截距写指数
- sec:density 体、面、线密度；fml:density 三种密度公式；rcp:density 算密度四步
- ex:bcc110 体心立方 (110) 面密度（课件例题）
- sec:bonds 化学键
- sec:diamond 金刚石、闪锌矿、纤锌矿；fml:diamond 金刚石结构数据
- ex:vol-density 练习题 1；ex:si-planes 练习题 2；ex:si-lines 练习题 3

## 2. 术语表
晶体 | 同一块积木在三个方向上无限重复〔瓷砖铺地〕 | | sec:lattice
单晶 | 整块材料原子按同一周期排列 | | sec:lattice
多晶 | 许多取向不同的小单晶拼成 | | sec:lattice
非晶 | 只有短程有序，没有长程周期 | | sec:lattice
晶胞 | 能重复出整个晶体的积木，常取立方体 | | sec:lattice
原胞 | 最小的晶胞，只含一个格点 | | sec:lattice
晶格常数 $a$ | 立方晶胞的边长；Si $5.43\,\textup{\AA}$ | | sec:lattice
简单立方、体心立方、面心立方 | 每晶胞 1、2、4 个原子 | | sec:lattice
密勒指数 | 截距取倒数化整得到 $(hkl)$；$[uvw]$ 表示方向 | | sec:miller
晶面族、晶向族 | $\{hkl\}$、$\langle uvw\rangle$，对称等价的一组 | | sec:miller
原子面密度 | 每平方厘米晶面上的原子数 | | sec:density
原子线密度 | 每厘米晶向上的原子数 | | sec:density
原子体密度 | 每立方厘米原子数；Si $5.0\times10^{22}$ | | sec:density
共价键 | 相邻原子共用一对电子；Si、Ge 的结合方式 | | sec:bonds
金刚石结构 | 两套面心立方沿体对角线错开 1/4；每晶胞 8 原子 | | sec:diamond
闪锌矿结构 | 两种原子的金刚石结构，GaAs | | sec:diamond
纤锌矿结构 | 六方结构，GaN、ZnO、部分 CdS | | sec:diamond
致密度 | 原子球体积占晶胞体积比例；金刚石 34% | | sec:diamond

## 3. 信号词
晶格常数、每立方厘米原子数 | 原子体密度 | sec:density
(100)/(110)/(111) 面、每平方厘米 | 面密度 | sec:density
<100>/<110>/<111> 方向、单位长度 | 线密度 | sec:density
截距 | 写密勒指数 | sec:miller

## 4. 符号
$a$ | 晶格常数 | Å 或 cm
$(hkl)$ | 晶面的密勒指数 |
$[uvw]$ | 晶向指数 |

## 5. 课件疑点
- 1-1 p20 练习题 1：硅原子体密度课件写 5.25e22、单位 atom/cm²；按其自己的式子应为 5.00e22 cm⁻³（已写入易错框，tests/test_crystal.py 核对）。
- 1-1 p19：钎锌矿应为纤锌矿；SeS、CrS、CrSe 应为 ZnSe、CdS、CdSe 一类。
