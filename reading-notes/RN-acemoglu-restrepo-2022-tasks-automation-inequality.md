---
id: RN-acemoglu-restrepo-2022-tasks-automation-inequality
type: reading-note
work_title: "Tasks, Automation, and the Rise in US Wage Inequality"
author: "Daron Acemoglu & Pascual Restrepo"
scholar: SCH-acemoglu-daron
publication_year: 2022
publisher: "Econometrica, Vol. 90, No. 5, pp. 1973–2016 (本地原文为 NBER Working Paper No. 28920, June 2021，含完整附录共 108 页)"
source_tier: A
local_source_dir: "sources/articles/acemoglu_restrepo_2022_tasks_automation_inequality"
chapters_read:
  - "ch00_frontmatter.md (NBER WP 28920 封面与摘要，PDF pp. 1–2)"
  - "ch01_introduction.md (Section 1 Introduction，论文 pp. 1–5 / PDF pp. 3–7)"
  - "ch02_conceptual_framework_tasks_wages_and_ine.md (Section 2 Conceptual Framework，论文 pp. 6–15 / PDF pp. 8–17)"
  - "ch03_data_measurement_and_descriptive_pattern.md (Section 3 Data, Measurement, and Descriptive Patterns，论文 pp. 16–20 / PDF pp. 18–22)"
  - "ch04_reduced-form_evidence_of_the_effects_of.md (Section 4 Reduced-Form Evidence，论文 pp. 21–28 / PDF pp. 23–30)"
  - "ch05_general_equilibrium_effects_and_quantita.md (Section 5 General Equilibrium Effects and Quantitative Analysis，论文 pp. 29–36 / PDF pp. 31–38)"
  - "ch06_concluding_remarks.md (Section 6 Concluding Remarks、References 与正文 Tables 1–9，论文 pp. 37–49 / PDF pp. 39–51)"
  - "ch08_additional_figures_and_tables.md (Appendix A-2 Figures A-1–A-2 与 Tables A-1–A-3，PDF pp. 64–68)"
  - "ch12_data_appendix.md (Appendix B-4 Data Appendix，PDF pp. 96–99)"
related_debates:
  - DEB-automation-productivity-bandwagon
  - DEB-luddism-to-neo-luddism-continuity
related_claims:
  - CLM-acemoglu-restrepo-2022-task-displacement-wage-inequality
  - CLM-acemoglu-restrepo-2022-automation-vs-sbte-empirical-decomposition
updated_at: "2026-11-24"
---

# 精读札记：Daron Acemoglu & Pascual Restrepo (2022 *Econometrica* / NBER w28920), *Tasks, Automation, and the Rise in US Wage Inequality*

> **版本与页码锚点说明**：本文最终发表于 *Econometrica*（Vol. 90, No. 5, Sept. 2022, pp. 1973–2016）；本库归档精读的原文为 **NBER Working Paper No. 28920**（**June 2021**，JEL 分类号 `J23, J31, O33`，共 108 PDF 页）。正文中满足 **论文页码 = PDF 页码 − 2**（论文 pp. 1–49 对应 PDF pp. 3–51，其中 Tables 1–9 位于论文 pp. 41–49 / PDF pp. 43–51；Appendix A-2 位于 PDF pp. 64–76；Appendix B-4 Data Appendix 位于 PDF pp. 96–99）。下文统一采用双标 `[MS p. X / PDF p. Y]`。

---

## 一、论文在 Acemoglu–Restrepo 任务模型谱系中的精确边界

为防止与本库已精读的同作者其他三篇核心论文混淆，必须严格锚定本文的理论与实证分工：
1. **区别于 2019 *JEP*（`RN-acemoglu-restrepo-2019-automation-new-tasks`）**：2019 年论文搭建单类劳动的任务内容方程 $\Gamma(I, N)$、界定“平庸自动化技术（so-so technologies）”并对 1947–2017 美国加总劳动需求做替代/复归历史分解，但不讨论多人口群体间的**工资结构不平等**。
2. **区别于 2020 *JPE*（`RN-acemoglu-restrepo-2020-robots-and-jobs`）**：2020 年论文聚焦狭义 IFR 工业机器人在 1990–2007 年美国 722 个通勤区的局部与跨区贸易一般均衡就业/工资效应，未建立跨全经济 49 行业（机器人 + 专用机械 + 软件）对 500 人口群体工资不平等的系统分解。
3. **本文（2022 *Econometrica* / NBER 28920）的独特突破**：首次构建**多群体、多部门竞争性任务一般均衡模型**，正面挑战主导劳动经济学三十余年的**技能偏向型技术进步（SBTC）**经典框架（Bound & Johnson 1992；Katz & Murphy 1992；Krusell et al. 2000）。实证证实 1980–2016 年美国 500 个人口群体间工资结构变化的 **50%–70%**（简化式基准 55%，双变量 67%，控相对供给达 72%，全一般均衡含涟漪效应为 48.35%）由快速自动化行业中常规任务工人的**任务置换（task displacement）**驱动；且本文同时解开了“剧烈工资不平等 + 低学历群体绝对实际工资下降 + 宏观全要素生产率（TFP）增速温和（自动化仅贡献 +3.77%）”三大并存谜题。
4. **严格界定与 2024/2025 租金消散论文（`RN-acemoglu-restrepo-automation-rent-dissipation`，NBER WP 32536）的分界**：**本文全篇严格设定在竞争性劳动力市场（competitive labor markets）中**——所有要素按边际产出定价，不存在工人租金楔子（$\mu_{gx}$），故包络定理成立（涟漪效应对 TFP 无一阶影响，且 $d\ln\text{TFP} = \sum_g s_g^L d\ln w_g > 0$，自动化仍必然小幅提升 TFP 与平均工资），同时去工会化在本文简化式 Table 5 中未显示显著直接效应。正是这一竞争性基准，为 2024/2025 年论文引入不完全市场租金消散机制（将竞争性渠道占比由 ~50% 校准至 ~42%、增补 ~10 个百分点租金消散，并将自动化净 TFP 贡献由 +3.77% 下压至 +0.304%）留出了精准的理论推进接口。

---

## 二、逐节顺读与理论—实证核心拆解

### 1. 引言与动机证据（Sec. 1，`ch01_introduction.md#L5-L240`，MS pp. 1–5 / PDF pp. 3–7）
- **核心经验背景（Figure 1 & 2）**：1980–2016 年间美国研究生以上群体实际工资强劲增长，而低学历群体显著下跌（无高中文凭男性实际收入较 1980 年低 **15%**，引 Autor 2019）。Figure 2 揭示关键经验规律：
  - 仅按 1980 年行业分布衡量群体暴露于“劳动份额下降行业”的程度（左图），已能解释 500 群体间工资结构变化的 **40%**；
  - 进一步乘以各群体在该行业**常规岗位（routine tasks）**中的相对专业化程度（右图，即基准任务置换指标），解释力跃升至 **67%**（且左图行业劳动份额暴露的残余解释力骤降至 10%）。
- **任务置换的定义边界（MS p. 3 fn. 5 / PDF p. 5）**：自动化技术指任何使机器/算法/资本执行原由人类承担的任务的技术；**任务置换不必表现为显性“失业/解雇（job loss）”**，也可表现为工人被转岗至企业内其他低生产率岗位或对特定任务的新增雇佣萎缩。

### 2. 理论框架：三类技术机制与多部门任务均衡（Sec. 2，`ch02#L5-L618`，MS pp. 6–15 / PDF pp. 8–17）
- **单部门竞争均衡（Sec. 2.1，Proposition 1，Eqs. 1–3）**：连续统任务 $x \in T$ 以替代弹性 $\lambda \ge 0$ 做 CES 合成；资本以边际成本 $1/q(x)$ 弹性供给（迂回生产），各类劳动 $g \in G$ 非弹性供给。均衡中产出、实际工资与资本份额均可写成**内生任务份额** $\Gamma_g(w, \Psi)$ 与 $\Gamma_k(w, \Psi)$ 的函数：
  $$w_g = \left(\frac{y}{\ell_g}\right)^{1/\lambda} A_g^{\frac{\lambda-1}{\lambda}} \Gamma_g^{1/\lambda}, \qquad s_K = A_k^{\lambda-1}\Gamma_k$$
  与标准外生分布参数的 CES 不同，此处 $\Gamma_g$ 既是技术又是要素价格的函数。
- **三类技术冲击的本质分化（Proposition 2，Eqs. 4–7，Assumption 1 排除涟漪效应基准）**：
  1. **要素增进型技术（factor-augmenting，$d\ln A_g, d\ln A_k$）**与**生产率深化（productivity deepening，$d\ln\Gamma_g^{\text{deep}}$，如 GPS 提升司机导航效率）**：对相对工资的直接影响为 $\frac{\lambda-1}{\lambda}(d\ln A_g + d\ln\Gamma_g^{\text{deep}})$，其方向取决于 $\lambda \gtrless 1$；且按赫尔滕定理（Hulten's theorem），$d\ln\text{TFP} = \sum s_g^L(d\ln A_g + d\ln\Gamma_g^{\text{deep}}) + s_K(d\ln A_k + d\ln\Gamma_k^{\text{deep}})$。**关键悖论**：若 SBTC 式要素增进技术驱动剧烈工资不平等（尤其当 $\lambda$ 接近 1 时），必然伴随巨大的 TFP 增长，且无法导致低技能工人**绝对实际工资下降**（除非发生技术倒退）；
  2. **任务置换型自动化（task displacement，$d\ln\Gamma_g^{\text{disp}}$，如数控机床、工业机器人、专用后台软件，以及概念上同构的离岸外包 offshoring）**：工资效应为 $\frac{1}{\lambda} d\ln y - \frac{1}{\lambda} d\ln\Gamma_g^{\text{disp}}$——第二项**恒为负**（无论 $\lambda \gtrless 1$）；TFP 增益为 $\sum s_g^L d\ln\Gamma_g^{\text{disp}}\pi_g$。当自动化的平均成本节约 $\pi_g$ 较小时，**即便发生大规模自动化与剧烈工资分化，TFP 增长也可任意微弱，置换效应压倒生产率效应从而引发受冲击群体绝对实际工资下跌**；同时 Eq. (6) 保证任务置换**必然推高资本份额、压低行业劳动份额**。
- **多部门均衡与实证方程推导（Sec. 2.2–2.3，Proposition 3，Eqs. 8–13）**：
  - 对数微分得简化式基准方程 Eq. (11)：群组工资变动 = 公共产出扩张（常数项吸收）+ 群体要素增进/深化项（由学历、性别虚拟变量与基期工资吸收）+ 行业需求转移项（$\text{Industry shifter}_g$）− $\frac{1}{\lambda}\sum_i \omega_g^i d\ln\Gamma_{gi}^{\text{disp}}$。
  - 在 **Assumption 2**（仅常规任务被自动化，且同行内各群体常规任务按同一比率被置换）与 $\lambda=1$、无加成率变动基准下，导出**策略一（综合劳动份额降幅度量，Eq. 12）**：
    $$\text{Task displacement}_g = \sum_{i\in I} \omega_g^i \cdot \left(\frac{\omega_{gi}^R}{\omega_i^R}\right) \cdot (-d\ln s_i^L)$$
    其中 $\omega_g^i$ 为 1980 年群体 $g$ 在行业 $i$ 赚取的工资份额，$\omega_{gi}^R / \omega_i^R$ 为该群体在行业 $i$ 常规岗位工资占比相对于全行业平均的**相对专业化比率**（注 15 进一步给出 $\lambda \ne 1$ 与加成率修正公式）。
  - **策略二（直接自动化代理与 2SLS 工具变量，Eq. 13）**：以行业工业机器人渗透率、专用机械占比与定制软件占比构造直接自动化指数，用作 Eq. (12) 的工具变量。

### 3. 数据、分母与口径核验（Sec. 3 & Appendix B-4，`ch03` & `ch12`，MS pp. 16–20 / PDF pp. 18–22, 96–99）
- **500 个人口群体（1980 vs 2016）**：
  - 划分维度：**2 性别 × 5 学历**（高中以下、高中毕业、部分大学、本科、研究生及以上）**× 5 年龄组**（16–25 至 56–65 岁，每 10 岁一档）**× 5 种族/族裔**（白人、黑人、亚裔、西语裔、其他）**× 2 出生身份**（本土 vs 外国出生）= **500 单元**。
  - 数据来源与清洗：1980 年美国人口普查 vs **2014–2018 年合并 ACS**（代表 2016 年；子期检验另用 2000 普查）。实际小时工资以 BEA PCE 平减至 **2007 年美元**，顶码值按 **1.5 倍**替代，上下截尾于 **$2–$180**；回归一律以 **1980 年各群体工时份额**加权。
- **49 个非政府行业与劳动份额**：源自 BEA Integrated Industry-Level Production Accounts（1987–2016 年 61 个 NAICS 行业合并为可跨普查一致追踪的 **49 个非政府行业**，政府部门假定零自动化/零外包；所有 1987–2016 变动按比例**折算为 36 年等效值**；为降噪将行业劳动份额在 20% 处缩尾 winsorize；BLS 多要素生产率表做稳健性复核）。
- **常规岗位口径（O*NET）**：依 Acemoglu & Autor（2011），$\text{routine index}_o = \text{routine manual}_o + \text{routine cognitive}_o - \text{average task input}_o$，取分布**前 33% 职业**界定为常规职业（Table A-10 复核前 40%、无减项指数及 Webb 2020 机器人/软件专利适配指数均稳健）。注 13 明确提示：样本期内（1980–2016）AI 尚处萌芽（2015 年后方起步），故常规任务代理适配机器人与专用软件浪潮。
- **自动化综合指数与竞争性替代解释变量**：
  - **工业机器人**：IFR 1993–2014 欧洲五国领先均值调整后机器人渗透率（$APR_i$，源自 Acemoglu & Restrepo 2020）；
  - **专用软件**：BLS 资本细目中**定制与企业内部自研软件**（排除 Word/Stata 等预装通用软件）占增加值份额变动；
  - **专用机械**：BLS 金属加工机械（典型为数控机床 NC）、非拖拉机农机、服务/工业专用机械、建筑与物料搬运设备占增加值份额变动；
  - **关键描述发现（Figures 4–7 & Table A-1）**：三项自动化指标合成的综合指数单独解释了 49 行业间劳动份额下降方差的 **50%**（Table A-1 Panel A col. 3，Panel B 任务置换为 48%），以及 500 群体间任务置换方差的 **95%**（Figure 7 左图）；离岸外包（Feenstra–Hanson / Wright 1990–2007 制造业进口中间品份额）仅解释行业方差的 **2%**；且任务置换呈**中段集中（驼峰型，Figure 7 右图）**——1980 年中等工资群体受置换最重（最高五分位 36 个群体平均任务置换达 **28.9%**、男性占比 **99.3%**、1980–2016 实际工资跌 **−12.0%**、就业人口比跌 **−16.23 pp**；最低五分位 191 个群体置换仅 **4.8%**、工资涨 **+26.5%**，Table A-2）。
  - **事前趋势伪证检验（Figure 8 Panel B）**：用 1980 后任务置换预测 **1950–1980 年**实际工资变动，斜率仅 **−0.2（SE = 0.2）**，统计不显著（战后三十年所有群体均享有约 50% 的实际工资增长）。

### 4. 简化式回归核心发现与 SBTC 正面拆解（Sec. 4 & Tables 1–7，`ch04` & `ch06`，MS pp. 21–28, 41–47）

| 检验维度与表号 | 核心设定 / 对比项 | 任务置换系数 (SE) | 任务置换解释方差占比 | 关键对照发现与口径意义 |
| :--- | :--- | :---: | :---: | :--- |
| **Table 1（OLS 基准）** | col. 1 双变量 / col. 2 +行业转移 / **col. 3 基准（+制造业占比、学历、性别）** / col. 4 +成分拆解 | `-1.598` (0.094) / `-1.323` (0.158) / **`-1.307` (0.188)** / `-1.659` (0.444) | **67%** / **55%** / **55%** / **70%** | col. 4 证明单靠“行业劳动份额暴露”(`0.178`) 或“常规岗专业化”(`0.072`) 均不显著，唯二者交互的**任务置换**起决定作用 |
| **Table 2（2SLS IV）** | Panel A/B col. 6 综合自动化指数 / col. 7 离岸外包 | IV **`-1.279` (0.193)** ($F=785.80$)；外包 `-0.813` (0.299) | 简化式 **52%** / IV **54%**；外包简化式仅 **9%** | 多工具变量（机器人+软件 $p=0.56$；机械+软件 $p=0.31$）均通过 Hansen 过度识别检验；确认主要由**自动化**而非外包驱动 |
| **Table 3（挑战 SBTC）** | col. 1 仅学历性别（无任务置换） vs **col. 2 OLS / col. 3 IV**（加入任务置换）；cols. 4–6 +1980 基期工资 | `-1.307` (OLS) / `-1.279` (IV)；含基期工资 `-1.028` / `-0.902` | **55% / 54%**（含基期工资 **43% / 38%**） | **正面击穿经典 SBTC**：学历虚拟变量解释力由 **55% 骤降至 8%（OLS）/ 9%（IV）**；本科溢价由 **+24.5% 归零（−1.9% / −1.3%）**，研究生溢价削去约四分之三（**+41.6% → +8.3% / +9.0%**）；Table A-4 控人口相对供给后任务置换升至 **72%**、学历降至 **4%** |
| **Table 4（就业与退出）** | 就业人口比（Panel A）与非劳动参与率（Panel B），col. 2 OLS / col. 5 IV | 就业 **`-0.465` (0.141)** / `-0.422`；退劳 **`+0.374` (0.138)** / `+0.337` | **15%–36%** | 任务置换每增 10 pp，就业人口比降 4.6 pp，主要通过**退出劳动力市场（+3.7 pp）**调整，印证需求收缩 |
| **Table 5（竞争性宏观趋势）** | 中国进口（1990–2011）、去工会化（CPS 1984–2016）、行业 $K/L$、行业 TFP（OLS & IV） | Panel A **`-1.235` ~ `-1.314`**（全高度稳健） | **52%–55%** | 四类替代解释均无显著直接效应（注 27 指仅经行业转移起微弱作用）；印证非自动化资本深化与 TFP 增长不拉大不平等 |
| **Table 6（市场势力与加成率）** | 销售集中度（SUSB 1997–2016）及三套加成率（会计法、材料份额倒数、调和加权 DLEU 2020） | Panel A **`-1.283` ~ `-1.417`**；Panel B 扣减加成率后 `-1.090` ~ `-1.809` | **44%–60%** | 集中度与加成率在所有设定中解释方差均 **≤ 3%**（或呈负贡献），驳斥“劳动份额下降与工资分化主因市场势力”论 |
| **Table 7（地区与通勤区）** | 9 大普查区×300 群体（2,633 单元）与 722 通勤区×54 群体（20,768 单元），含群体 FE | 控群体 FE 后地区 `-0.263 ~ -0.601`，CZ `-0.414 ~ -0.567` | — | 地区局部任务置换仍显著为负，但因跨区贸易与迁移传导，系数小于全国均衡（全国趋势为主导） |

- **其他稳健性（Sec. 4.8）**：剔除移民、分男女回归（Table A-8）、1980–2007 避开大衰退（Table B-3）、1980–2000 与 2000–2016 两期堆叠差分（Table A-9 两期系数均稳健）、$\lambda \in \{0.8, 1.2\}$ 与 BLS 劳动份额/剔除采掘业/仅用劳动份额下降行业（Tables B-4–B-5）均全面通过。

### 5. 一般均衡量化、涟漪效应与“高分化—低生产率”总账（Sec. 5 & Tables 8–9，`ch05` & `ch06`，MS pp. 29–36, 48–49）
- **放松 Assumption 1 引入传导矩阵 $\Theta$（Proposition 4）**：
  - 放开跨群体任务竞争后，真实工资变化满足 $d\ln w = \Theta \cdot (\frac{1}{\lambda}d\ln y + \frac{1}{\lambda}d\ln\zeta - \frac{1}{\lambda}d\ln\Gamma^{\text{disp}})$，其中 $\Theta = (I - \frac{1}{\lambda}\frac{\partial\ln\Gamma}{\partial\ln w})^{-1}$。按竞争经济包络定理，涟漪效应对 TFP 与行业价格仅有二阶效应（fn. 32），但对工资分配具有**一阶重大影响**。
  - **结构参数校准与 GMM 估计（Sec. 5.2，Table 8）**：$\sigma_i = 1$（资本-劳动总替代弹性），$\lambda = 0.5$（固定任务分配下的任务替代弹性，引 Humlum 2020），自动化成本节约 $\pi_i = 30\%$（参照 2020 工业机器人均值），跨行业需求替代弹性 $\eta = 0.2$（Buera et al. 2015）。按职业分布距离（330 职业）、行业分布距离（192 行业）与学历×年龄距离参数化并用 GMM 估计（Table 8 col. 1）：自身效应 $\theta/\lambda = 0.885$ (0.047)，三类涟漪贡献分别达职业 `0.362` (0.087)、行业 `0.221` (0.105)、学历×年龄 `0.179` (0.024)，规模相当。
- **Table 9 一般均衡量化总账（1980–2016 美国）**：
  1. **涟漪效应“民主化（democratize）”损失**：仅计行业转移（鲍莫尔式服务业扩张）仅解释工资结构变化的 **6.78%**；仅计直接任务置换会高估为 **100.54%**；纳入涟漪效应后，**全一般均衡解释 48.35%（自动化指数 41.10%）**。Figure 11 揭示：**153 个直接受冲击群体（占 34% 工时）**因向邻近非自动化任务再配置而减轻跌幅（如 26–35 岁白人高中学历男性由直接 −14% 缓和至 GE −5.3%），而 **347 个低暴露群体**反被分摊向下拖累（如 26–35 岁白人高中辍学女性由直接 +4% 转为 GE −1%）。
  2. **精准复现学历溢价与绝对降薪**：全一般均衡预测本科溢价上升 **+21.82%**（占观测值 +25.51% 的约 **80%**/精确 85.5%；正文 MS p. 35 概称 21% / 80%）、研究生溢价上升 **+24.06%**（占观测值 +40.42% 的约 **55%**/精确 59.5%，但低估顶层高学历涨幅，作者指出顶层可能受技术互补或赢家通吃机制驱动）；预测 **131 个群体（占 1980 年人口 41.71%）**遭遇**绝对实际工资下降**（实测 121 个群体、占 **53.10%**），无高中文凭男性实际工资跌 **−7.18%**（自动化指数 −7.09%，正文 MS p. 35 写作 6.7%，对比实测 **−8.21%**）——这是经典 SBTC 模型根本无法生成的现象。
  3. **“大分化、微生产率”核心机制**：尽管分配冲击剧烈，自动化任务置换在 36 年间仅产生 **+3.77% 的 TFP 增长**（自动化指数 +3.04%，对比实测 35%）与 **+5.71% 的平均实际工资增长**（对比实测 29.15%，其中约三分之二源自劳动力构成变化）；模型预测人均 GDP 增 +23.42%，主要靠投资驱动资本-产出比 $K/Y$ 跃升 **+41.93%**（对比实测 30%）；劳动份额降 **−11.69 pp**（对比实测 −8 pp）；制造业占 GDP 份额仅降 −0.41 pp（对比实测 −8.80 pp），但制造业工资总额因内部置换骤降 **−8.23%**（占实测 −35% 降幅的 **25%**）。

---

## 三、方法论局限与知识库跨文献演进坐标

1. **竞争性市场预设的边界与 2024/2025 自我修正**：本文（2021/2022）在竞争性框架下发现去工会化在 Table 5 中无显著直接作用，且自动化虽分配剧烈但仍录得 +3.77% 的正 TFP 与 +5.71% 的正平均工资。作者随后在 NBER WP 32536（2024/2025，`RN-acemoglu-restrepo-automation-rent-dissipation`）中打破这一竞争性边界，引入工会/效率工资带来的**工人租金（$\mu_{gx} \ge 1$）**，证明高租金“好工作”遭内生靶向自动化会产生不可经 $\Theta$ 分摊的租金消散（占组间不平等约 10 个百分点、竞争性基线由 ~50% 回调至 ~42%），并因配置效率恶化吞噬 60%–90% 直接成本节约，使 36 年净自动化 TFP 进一步压缩至 **+0.304%**。两篇文献合看方构成完整的“竞争性基线 → 不完全市场租金消散”学术演进。
2. **静态外生供给、新任务缺位与前 AI 时代边界（Sec. 6，`ch06#L67-L78`）**：作者在结语坦承三大局限：(a) 静态模型未纳入资本内生积累、内生技术方向与教育/技能供给调整；(b) 未将“创造新劳动密集型任务（reinstatement）”纳入本篇量化（留待后续）；(c) 样本截止于 2016 年（前生成式 AI 时代），且仅聚焦美国，尚未解释为何 1950–1970 年代中期美国工资结构保持高度稳定。
3. **对 `DEB-automation-productivity-bandwagon` 的核心枢纽作用**：本文以最系统的 500 群体计量分解正面拆解了新古典 SBTC（要素增进型技术进步）的统治叙事，实证钉死了“自动化如何与温和生产率增益及大面积低学历实际工资绝对下跌并行”，直接为批判“生产力大篷车”与衔接当代中层岗位空心化（Autor 2015）、算法/平台降薪（Rosenblat 2018）提供了宏观计量锚点。

---

## 四、已提炼原子论断卡索引

- `CLM-acemoglu-restrepo-2022-task-displacement-wage-inequality`（核心计量与一般均衡结论：1980–2016 美国 500 群体任务置换解释 50%–70% 简化式与 48.35% 全一般均衡工资结构变动、41.7% 人口绝对实际工资下跌，以及 +3.77% 微弱 TFP 增益并存之谜）
- `CLM-acemoglu-restrepo-2022-automation-vs-sbte-empirical-decomposition`（正面挑战 SBTC 与排他性实证检验：加入任务置换后学历虚拟变量解释力由 55% 跌至 8%–9%、本科溢价归零，且排除中国进口、去工会化、加成率、集中度与一般资本深化的竞争性解释，并标明竞争性市场设定的理论边界）
