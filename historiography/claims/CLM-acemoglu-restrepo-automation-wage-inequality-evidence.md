---
id: CLM-acemoglu-restrepo-automation-wage-inequality-evidence
type: claim
scholar: SCH-acemoglu-daron
work_title: "Automation and Rent Dissipation: Implications for Wages, Inequality, and Productivity"
publication_year: 2025
source_tier: A
perspectives: ["quantitative-cliometric", "weberian-institutional"]
local_source_path: "sources/articles/acemoglu_restrepo_automation_and_rent_dissipation/ch03_reduced-form_evidence.md#L21-L515"
original_pages: "pp. 2-3, 21-45, 56 [PDF pp. 4-5, 23-47, 58] (NBER Working Paper No. 32536, June 2024 / Rev. Oct 2025)"
targets_cards: ["CON-technological-determinism", "CON-deskilling-labor-process", "CON-algorithmic-management", "PER-ricardo-david"]
debate: DEB-automation-productivity-bandwagon
supports: ["CLM-acemoglu-restrepo-2019-historical-reinstatement-not-automatic", "CLM-acemoglu-johnson-2024-productivity-bandwagon-critique"]
rebuts: []
qualifies: ["CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement"]
---

## 核心论断命题（Thesis）
基于 1980–2016 年美国 500 个人口群体与 49 个行业的双策略简化式回归和多部门一般均衡量化，Acemoglu & Restrepo（2024/2025）证实自动化使受冲击群体脱离支付约 **35% 租金溢价**的“好工作”（四类代理区间 19%–44.5%），并在组内形成显著的 **U 型工资跌幅压缩**（70th–90th 分位受创最重）；在一般均衡下，自动化共解释了 1980 年以来美国**组间工资不平等扩大的 52%**（其中 42 个百分点来自竞争性需求/涟漪通道，10 个百分点来自不可转嫁的租金消散），是解释**非大学学历男性实际工资崩跌（预测 -8.0% vs 实际 -6.5%，其中租金消散独占 -5.6%）**的决定性因素，且非效率租金消散**抵消了自动化 60%–90% 的生产率成本节约增益**，令 36 年间自动化对全美净 TFP（+0.30%）、平均实际工资（+0.46%）与总消费（+0.46%）的贡献趋近于零。

## 论证链条与经验依据（Reasoning & Evidence）
1. **任务替代度量与组平均工资基准回归（Section 3.1–3.2，Figures 3–4，`ch03#L59-L192`，pp. 22–25）**：采用 1980 人口普查、2015–2017 ACS 与 49 个 BEA 行业核算数据，以调整工业机器人渗透率、专业软件与专用机械比重预测行业劳动份额降幅（三代理共同解释 1987 年以来 50% 的跨行业劳动份额下滑），结合 O*NET 常规化前 33% 职业构造 500 群体任务替代率 $\delta_g$（中及中下工资群体丧失 15%–20% 任务）。无控制变量下 $\hat{\beta} = -2.36$（s.e. 0.13，$R^2=66\%$）；控制性别/学历虚拟变量、1980 制造业占比与行业需求/租金转移后 $\hat{\beta} = -1.90$（s.e. 0.29，$R^2=53\%$，任务替代每增 10 pp 对应组平均工资跌 20%）。
2. **策略一：组内无条件分位回归与 U 型压缩验证（Section 3.3，Figures 5–7，`#L210-L338`，pp. 26–30）**：
   - 5th–40th 分位 $\beta(p) \in [-1.6, -1.75]$，**70th–90th 分位骤深至 $[-2.5, -3.0]$**，99th 分位回弹，直观反驳“技术进步呈分形方式同步拉大组间与组内不平等”的传统假说（Katz 1994），并解释了非大学组内不平等自 1990 年代起趋平并收敛的经验证据（Goldin & Katz 2007）。
   - 以 30th 分位剥离基础工资（$\hat{\beta} = -1.53$，s.e. 0.33），租金消散分量 $\Delta\ln\bar{w}_g - \Delta\ln w_g(30\text{th})$ 系数为 **$\hat{\beta} = -0.37$（s.e. 0.11，即 37% 租金消散率，占平均工资总损失约五分之一）**；经 1977 年就业质量调查（Quality of Employment Survey）综合指标剥离补偿性工资差异后仍达 **$\hat{\beta} = -0.28$（s.e. 0.11，28%）**，且对 20th/40th 切点与最低工资控制稳健。
3. **策略二：四项直接租金代理变量交叉收束（Figures 8–9，`#L339-L515`，pp. 30–35）**：
   - 1980 行业×职业（49×300）工资溢价：$\hat{\beta} = -0.39$（剥离工作质量后 **-0.37**，s.e. 0.11）；
   - CPS 失业工人调查（1984–2022，同人前后对比防不可观测能力偏误）再就业工资损失：$\hat{\beta} = -0.20$（剥离工作质量后 **-0.19**，s.e. 0.04）；
   - CPS 雇主间月度跳槽率（−EE，1994–2023，独立于补偿性差异）：$\hat{\beta} = -1.51\text{ pp}$（s.e. 0.25）$\Rightarrow$ 隐含租金消散 **28.4%**；
   - CPS 自愿离职失业率（−EU，1976–2023）：$\hat{\beta} = -0.30\text{ pp}$（s.e. 0.05）$\Rightarrow$ 隐含租金消散 **44.8%**（合并 Bassier et al. 2022 折算 **30.6%**）。自动化单独解释了各群体流出高租金岗位总趋势的 **33%–68%**（注 24）。
4. **多部门一般均衡量化总账（Section 4.2–4.3 & Table 1，`ch04#L342-L491`, `ch05#L707-L870`，pp. 40–44, 56）**：
   - GMM 估计 $\hat{\rho} = 0.35$（s.e. 0.12），$\Theta$ 平均对角元 0.34（受冲击群体承受约 40% 基础工资替代，约 60%/三分之二经涟漪效应分摊），而租金消散几乎全由受冲击群体自担。
   - **工资与不平等（1980–2016 基准 $\rho=35\%$）**：解释 **51.87%（~52%）** 组间不平等（基础工资含涟漪 **41.79%** + 租金消散 **~10 pp**）；**非大学男性实际工资预测 -8.0%**（基础工资 -2.4% + 租金消散 -5.6%，贴合实际数据 **-6.5%**；若忽略租金，自动化根本无法解释低学历群体实际工资崩跌）；非大学女性预测 **-2.2%**（基础工资 +2.4% + 租金消散 -4.6%）；基准模型下，全美平均实际工资的 **+4.54%** 基础工资分量与 **−4.08%** 组租金分量合计为 **+0.456%**（高租金消散 50% 情景下转负为 **-0.705%**）。
   - **生产率、GDP 与消费**：自动化虽凭资本深化推升人均 GDP **+14.41%** 与资本-产出比 **+27.9%**（吻合 BLS 30.0%），但其 **+3.02%** 直接成本节约被 **-2.72%** 配置效率恶化（非效率租金消散 -2.70%）吞噬 **90%**，净 TFP 增益仅 **+0.304%**、总消费仅 **+0.456%**（设定 $\rho=20\%$ 的敏感性情景中抵消约 60%、净 TFP **+1.27%**；设定 $\rho=50\%$ 的敏感性情景中净 TFP 转负为 **-0.47%**）。同期美国 TFP 实际增幅在注 32 中概述为 30%，Table 1 的观测对照为 35%。作者据模型推断，该段增长主要来自其他技术。

## 原文直引（Verbatim Quote）
> "We find that automation accounts for 52% of the rise in between-group wage inequality since 1980. 42 percentage points of the 52 are due to the baseline effects of automation working through labor demand. The remaining 10 percentage points are due to rent dissipation. We also estimate that the cost savings from automation increased tfp by 3% between 1980 and 2016. However, the inefficient targeting of high-rent tasks offsets 60–90% of these gains. On net, automation increased aggregate tfp by only 0.3–1.3% and aggregate consumption by just 0.45–1.95% during this period." `[p. 3 / PDF p. 5, ch01_introduction.md#L93-L99]`

> "Without accounting for rent dissipation, automation cannot explain the real wage declines experienced by many low-education groups between 1980 and 2016. Once rent dissipation is included, our estimates account for most of the observed real wage stagnation and decline over this period. ... Without rent dissipation, automation would have led to a 2.4% decline in the real wage of non-college men during 1980–2016 (compared to 6.5% in the data) and a 2.4% increase in the real wage of women. Once rent dissipation is factored in, we estimate an 8% decline for non-college men and a 2.2% decline for non-college women." `[p. 43 / PDF p. 45, ch04_general_equilibrium_effects_of_automatio.md#L430-L438]`

> "In the data, US tfp increased by 30% over this time period. Our estimates therefore imply that almost all of this increase was due to other technologies—not due to automation." `[p. 44 n.32 / PDF p. 46, ch04_general_equilibrium_effects_of_automatio.md#L486-L487]`

## 语境说明与局限提示
本卡综合论文第 3–5 节及 Table 1（pp. 21–45, 56）。需明注四项识别与参数边界：(1) 依据 Assumption 3 假定 1980–2016 年间仅常规任务被自动化且同行业内各群体常规任务替代率相同；(2) 因缺乏分行业细分成本数据，一般均衡量化对全行业统一采用工业机器人估算的 **$\pi = 30\%$** 成本节约率（注 26）与跨行业共同租金消散率 $\rho$；(3) 注 31 指出 Acemoglu & Restrepo（2022）竞争模型给出的 50% 组间不平等解释力实系误将部分租金消散混入了直接替代项，拆离后竞争渠道降至 42%；(4) 本文聚焦 1980–2016 年机器人与专用软件浪潮，尚未纳入 2022 年后生成式 AI 对高学历白领租金岗位的潜在冲击，本卡数值与页码采用 NBER WP 32536 的 2025 年 10 月修订稿。期刊定稿发表于《Quarterly Journal of Economics》141(2)，2026 年 5 月，pp. 1521–1579，DOI 10.1093/qje/qjag006。
