---
id: CLM-acemoglu-restrepo-2020-robots-employment-and-wage-effects
type: claim
scholar: SCH-acemoglu-daron
work_title: "Robots and Jobs: Evidence from US Labor Markets"
publication_year: 2020
source_tier: A
local_source_path: "sources/articles/acemoglu_restrepo_2020_robots_and_jobs/ch01_pages_26-50.md#L20-L205"
original_pages: "PDF pp. 3–4, 18–29, 44–49, 103–104 (MS pp. 2–3, 17–28, 43–48, A-54–A-55)"
targets_cards: ["CON-technological-determinism", "CON-deskilling-labor-process", "CON-luddism", "PER-ricardo-david"]
debate: DEB-automation-productivity-bandwagon
supports: ["CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement", "CLM-acemoglu-johnson-2024-productivity-bandwagon-critique"]
rebuts: []
qualifies: ["CLM-acemoglu-restrepo-rent-dissipation-good-jobs"]
---

## 核心论断命题（Thesis）
1990–2007 年间美国工业机器人的扩散在**地方通勤区局部均衡**与**全美跨区贸易一般均衡**两个层面上，均对就业人口比和小时工资产生了稳健且显著的负向因果效应，直接证伪“自动化生产率增益自动带动就业与工资同步上升”的“生产力大篷车”预设；且必须严格区分**局部相对效应**（含本地非贸易服务收缩溢出：每千名工人增 1 台机器人致就业人口比降 **0.39 个百分点**、小时工资降 **0.77%**，折合每台机器人本地净减约 **6 名**工人）与**全美加总一般均衡效应**（计入跨区贸易降价与共享资本收益正向外溢后减半但仍为负：每千名工人增 1 台机器人致全美就业人口比降 **0.2 个百分点**、全美工资降 **0.42%**，折合每台机器人净减全美约 **3.3 名**工人，累计约 **40 万个**岗位）。

## 论证链条与经验依据（Reasoning & Evidence）
1. **样本分母、IFR 口径与 2SLS 工具变量识别**（`ch00#L60-L75, L757-L895`；`ch01#L24-L68, L1528-L1745`）：
   - 覆盖美国本土全部 **722 个通勤区（CZs）**，主窗口为 **1990–2007**（刻意止于 2007 年以隔离大衰退冲击，2007 年由 2006–2008 ACS 测度并折算为 14 年等效变动以对齐 1993–2007 IFR 工业机器人存量数据；美国 1993–2007 存量翻四倍，每千名工人净增约 1 台、全美净增约 12 万台）。
   - 采用国际机器人联合会（IFR）严格定义（自动控制、可再编程、多用途机器，排除单一用途织布机/电梯/传送带），以机器人技术领先的**欧洲五国（EURO5：丹麦、芬兰、法国、意大利、瑞典；不含德国与日本）** 19 个行业调整后机器人渗透率（$APR_i$）乘以 1970 年通勤区行业就业份额作为工具变量（Table 7 Panel A cols. 3 & 6，一阶段系数 `1.15`，一阶段 $F = 33.62 / 34.35$；经 Borusyak et al. 2018 行业冲击聚类标准误检验 Table A30 仍显著；OLS 因北美口径测量误差与内生性存在衰减，Table A33 Panel A 为 `-0.254` pp / `-0.517%`）。
2. **局部均衡效应与传导机制**（`ch00#L1096-L1245, L1390-L1425`；`ch01#L5-L19, L693-L952, L1528-L1623`）：
   - **基准简化式与 2SLS 局部估计**：1990–2007 长差分全控制（人口统计、制造业/轻制造/女性制造业份额、中国进口与常规岗位占比）下，简化式为就业 `-0.448` pp（SE `0.059`）、工资 `-0.884`（SE `0.132`，以 250 个人口学单元×CZ 共 87,100 观测控制成分选择偏差）；堆叠差分（1990–2000 & 2000–2007）加入通勤区线性趋势后达 `-0.508` pp / `-1.608`（Table 3 col. 7）。2SLS 局部均衡基准为 **`-0.388` pp（SE `0.091`）** 与 **`-0.768%`（SE `0.148`）**（约本地减 6 岗/台、共约 75.6 万岗；为中国进口本地就业冲击 ~1 pp 的约 40%，fn. 27）。1990–2014 长窗口（Table 7 Panel C）显示就业效应缩小 40%（`-0.250` pp）而工资负效应扩大 40%（`-1.128%`）。
   - **非贸易品二次收缩、退劳与中低分位挤压**：本地就业下跌中制造业仅占约三分之一（`-0.16` / `-0.45` pp），其余三分之二源于本地收入下降引发的建筑、零售与个人服务等非贸易品需求萎缩；新增非就业人口约 **75%** 退出劳动力市场（SSA 伤残与退休转移上升），迁移缓冲极弱（仅及就业跌幅约四分之一）；冲击集中于常规体力蓝领及男性制造业（男 `-0.567` pp vs 女 `-0.336` pp），各学历组均为负（连研究生学历亦未现正向互补）；分位数回归（Fig. 10）显示全样本负工资效应位于 35 分位以下，而无大学学位群体延伸至 **85 分位**。
3. **跨区贸易一般均衡校准与全美加总效应**（`ch01#L81-L202`；`ch04#L456-L675`）：
   - 依 Proposition 3 的 Armington 跨区贸易模型，采用外部参数（$\sigma=1, \lambda=5, s_L=0.9916, \alpha=0.67, \varphi=0.25, \pi_0=0.30, \gamma_M/\gamma_L=3, \psi=0.02$）并匹配局部 IV 系数，反推出本地机器人集成服务供给缺乏弹性（$\eta=0.79$，因集成商占机器人总成本约 75%）及宏观劳动供给弹性参数（$\varepsilon=0.17$）。
   - 纳入跨区贸易降价（可贸易部门生产率 +0.33%）与全国共享资本收益（+1.87%）后，**全美加总效应为每千名工人增 1 台机器人压低就业人口比 `-0.2` pp（`d ln L = -0.56%`，约 40 万个岗位，折合 ~3.3 岗/台）、压低小时工资 `-0.42%`**（1990–2014 净增 18 万台则对应全美减 42 万岗、总工资降 1%，fn. 30）；Table A34 在宽幅参数敏感性测试中全美就业与工资效应均保持为负。

## 原文直引（Verbatim Quote）
> "Our estimates in columns 3 and 6 in Panel A, for example, imply that the adoption of one additional robot per thousand workers in a commuting zone reduces its employment to population ratio by 0.39 percentage points (roughly a 1 percent decline) and hourly wages by 0.77 percent relative to other commuting zones. These numbers suggest that one more robot reduces employment by about 6 workers in the affected commuting zone relative to others." `[ch01#L72-L77, PDF p. 27 / MS p. 26]`

> "Using these parameter estimates we compute the aggregate effects of robots. One more robot per thousand workers is predicted to reduce aggregate wages by 0.42 percent and the aggregate employment to population ratio by 0.2 percentage points (or 400,000 jobs); equivalently, one more robot reduces employment by 3.3 workers." `[ch01#L169-L172, PDF p. 29 / MS p. 28]`

## 语境说明与局限提示
本论断综合正文第 5–6 节及 Table 2、3、7 与附录 Table A30、A33、A34，是整篇论文最常被公共媒体误引的核心计量结论。**必须严守三项界线**：(1) **严禁混淆局部效应（`-0.39` pp / `-0.77%` / 6 岗）与全美加总一般均衡效应（`-0.2` pp / `-0.42%` / 3.3 岗）**；(2) 全美加总估计高度依赖 Proposition 3 的无成本贸易结构模型与 $\pi_0=0.30$ 等外部校准参数，作者明示其不确定性高于局部 IV 估计（`ch01#L108-L110`）；(3) 模型仍假定竞争性劳动力市场（尚未引入 2024/2025 租金消散机制），且 1990–2007 样本仅涵盖狭义工业机器人（总计 40 万岗规模远小于中国进口冲击），不可线性外推至生成式 AI 或忽略长期缓慢出现的新任务复归效应（`ch01#L238-L242`）。
