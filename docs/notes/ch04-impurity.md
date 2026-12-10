# ch04-impurity 章节笔记

## 标签
- sec:sub-int 替位式与间隙式杂质；sec:donor 施主；sec:acceptor 受主；sec:hydrogenic 类氢模型电离能；sec:compensation 补偿；sec:deep 深能级；sec:gaas-imp GaAs 中的杂质；sec:defects 点缺陷与位错
- ex:hydrogenic-si 硅中施主电离能与轨道半径；ex:compensation 补偿后的类型判断；ex:why-same 课件讨论题：不同杂质电离能为何接近
- 公式、套路框的 label 见 tex 文件里 `[label=...]`

## 术语表条目
替位式杂质 | 杂质原子顶替晶格原子的位置，大小和被替换的原子相近 |  | sec:sub-int
间隙式杂质 | 杂质原子挤在晶格空隙里，一般原子半径小 |  | sec:sub-int
施主 | 能给出电子、电离后带正电的杂质，硅中的 P、As、Sb〔多出一个价电子〕 |  | sec:donor
施主能级 $E_D$ | 施主束缚电子的能级，在导带底下方很近处 |  | sec:donor
受主 | 能接受电子（给出空穴）、电离后带负电的杂质，硅中的 B、Al、Ga、In |  | sec:acceptor
受主能级 $E_A$ | 在价带顶上方很近处 |  | sec:acceptor
n 型半导体 | 施主占优，电子是多子 |  | sec:donor
p 型半导体 | 受主占优，空穴是多子 |  | sec:acceptor
电离能 | 把电子从施主拿到导带（或空穴从受主拿到价带）要的能量，$\Delta E_D=E_c-E_D$ |  | sec:hydrogenic
类氢模型 | 把杂质当成泡在介质里的氢原子：$13.6\,\mathrm{eV}\times(m_c/m_0)/\varepsilon_r^2$ |  | sec:hydrogenic
浅能级 | 离带边很近（几十 meV）的杂质能级，室温下基本全电离 |  | sec:hydrogenic
补偿 | 施主的电子先去填受主，两者互相抵消，有效掺杂 $|N_D-N_A|$ |  | sec:compensation
有效掺杂浓度 | 补偿后剩下的 $N_D-N_A$ 或 $N_A-N_D$ |  | sec:compensation
深能级 | 离带边远、可多次电离的杂质能级，如硅中的金，主要作复合中心 |  | sec:deep
两性杂质 | 既能当施主又能当受主的杂质，如 GaAs 中的 Si |  | sec:gaas-imp
等电子杂质 | 和被替换原子同族、价电子数相同的杂质，如 GaAs 中的 P |  | sec:gaas-imp
半绝缘 GaAs | 掺 Cr、O 等深能级把载流子钉住，电阻率约 $10^7\,\Omega\,\mathrm{cm}$ |  | sec:gaas-imp
点缺陷 | 空位、间隙原子、反结构缺陷 |  | sec:defects
弗仑克尔缺陷 | 空位和间隙原子成对出现 |  | sec:defects
肖特基缺陷 | 只形成空位 |  | sec:defects
反结构缺陷 | 化合物里 Ga 占了 As 位（受主）或 As 占了 Ga 位（施主） |  | sec:defects
位错 | 一条线附近原子排列偏离周期性，在硅中是深受主 |  | sec:defects

## 题干信号词
P、As、Sb 掺入硅 | 施主，n 型 | sec:donor
B、Al、Ga、In 掺入硅 | 受主，p 型 | sec:acceptor
电离能、玻尔半径、类氢 | 类氢模型 | sec:hydrogenic
同时掺入施主和受主 | 补偿 | sec:compensation
金、铜、铁等非 III、V 族元素 | 深能级、复合中心 | sec:deep
GaAs 中掺 Si、Te、Be、Cr | 化合物中的杂质 | sec:gaas-imp

## 符号
$N_D$, $N_A$ | 施主、受主浓度 | cm^-3
$E_D$, $E_A$ | 施主、受主能级 | eV
$\Delta E_D$, $\Delta E_A$ | 施主、受主电离能 | eV
$\varepsilon_r$ | 相对介电常数 | 无量纲

## 课件疑点
- 无明显笔误。课件 2-1 p13 类氢模型里有效质量应取电导有效质量（硅约 $0.26m_0$），不是态密度有效质量，已写进易错框。第 4 到 7 章统一记作 $m_c$（正文 $m_{\mathrm c}$），与态密度有效质量 $m_{dn},m_{dp}$ 分开。
- 2-1 p31 说 Si 中位错能级在价带顶以上 0.03 到 0.09 eV，却和 Ge 的一起归为深受主；按电离能判法它离价带很近，正文加了易错框说明，考试按课件说法。
- 2-1 p26 掺 O 写作半绝缘 p，按 O 是深施主、补偿浅受主来理解，正文已说明。
