---
id: CLM-acemoglu-restrepo-rent-dissipation-good-jobs
type: claim
scholar: SCH-acemoglu-daron
work_title: "Automation and Rent Dissipation: Implications for Wages, Inequality, and Productivity"
publication_year: 2025
source_tier: A
perspectives: ["quantitative-cliometric", "weberian-institutional"]
local_source_path: "sources/articles/acemoglu_restrepo_automation_and_rent_dissipation/ch02_theory_automation_and_labor_market_disto.md#L176-L655"
original_pages: "pp. 1-4, 8-21 [PDF pp. 3-6, 10-23] (NBER Working Paper No. 32536, June 2024 / Rev. Oct 2025)"
targets_cards: ["CON-technological-determinism", "CON-deskilling-labor-process", "CON-algorithmic-management", "CON-luddism", "PER-ricardo-david"]
debate: DEB-automation-productivity-bandwagon
supports: ["CLM-acemoglu-restrepo-2019-so-so-technologies-and-labor-decline", "CLM-acemoglu-johnson-2024-productivity-bandwagon-critique"]
rebuts: []
qualifies: ["CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement", "CLM-noble-1995-political-choice-in-automation-design", "CLM-mueller-2021-actually-existing-automation-and-control"]
---

## 核心论断命题（Thesis）
当把任务模型从竞争性市场拓展至存在**工人租金（worker rents，即因效率工资、工会合同、集体议价、职业许可或社会规范而高于工人机会成本的工资溢价 $\mu_{gx} \ge 1$）**的不完全劳动力市场时，即便技术发明本身对租金完全中性，追求成本最小化的企业仍会内生地**优先将自动化瞄准高租金“好工作”**；这种**“租金消散（rent dissipation）”**机制不仅诱发广延边际上的社会过量自动化、使受冲击群体独自承担全部租金损失，而且因把工人从高边际产出（VMPL）岗位驱赶至低 VMPL 岗位而**恶化配置效率（allocative efficiency）**，从而抵消绝大部分直接成本节约型生产率增益，甚至导致全要素生产率（TFP）、平均实际工资与社会福利净下降。

## 论证链条与经验依据（Reasoning & Evidence）
1. **双边际市场无效率与广延边际过度自动化（Proposition 2，Eq. 3，`ch02#L176-L208`，pp. 8–9）**：企业按含租工资 $w_{gx} = w_g \mu_{gx}$ 雇佣劳工，不仅在集约边际造成高租金任务雇佣不足，更在广延边际上对满足 $\frac{w_g \mu_{gx}}{\psi_{gx}} > \frac{1}{\psi_{kx} q_x} > \frac{w_g \mu_g}{\psi_{gx}}$ 的任务实施**社会无效率的自动化**——机器成本低于企业面临的含租工资，却高于社会将劳动留在原任务的机会成本（注 6 并指出买方垄断 monopsony 形同雇佣税，产生类似过度自动化激励）。
2. **中性发明基准下的内生高租金靶向（Assumption 2 & Proposition 3，`#L254-L304`，pp. 10–11）**：即便新技术开启的可自动化任务集合 $A_g^T$ 在统计上与任务租金及比较优势完全独立，在假设 2 成立且可自动化但未采用的任务与已采用任务均有正测度时，实际自动化任务 $A_g$ 的租金分布在一阶随机意义上占优于原任务集合 $T_g$。若 $F_g$ 表示标准累积分布函数，则 $F_g(\mu\mid A_g)\le F_g(\mu\mid T_g)$。由此直接推导出**组内工资压缩与 U 型分位变动曲线（Proposition 4，Figure 1，pp. 11–12）**——底层零租金分位仅随基础工资变化，中高分位因失去高租金岗位跌得最惨，顶层未自动化高租岗再度回弹。
3. **非对称传导机制与 TFP 配置效率恶化公式（Proposition 5，Eqs. 10–11，`#L512-L645`，pp. 16–18）**：
   - 在无涟漪效应基准下，组平均工资变动为 $d\ln \bar{w}_g = \frac{1}{\lambda} d\ln y - \frac{1}{\lambda}\delta_g - (\frac{\mu_{A_g}}{\mu_g}-1)\delta_g$。关键差异在于：基础工资替代冲击会借传导矩阵 $\Theta$ 触发跨群边际任务再分配而被分摊，**但租金消散不引发额外任务再分配，故 100% 由受冲击群体独自承担**（`#L562-L570`）。
   - TFP 变动遵循 Baqaee & Farhi（2020）分解：$d\ln \text{tfp} = \sum_g s_g \delta_g \frac{\mu_{A_g}}{\mu_g}\pi_g - \sum_g s_g (\frac{\mu_{A_g}}{\mu_g}-1)\delta_g$（且 $d\ln c = \frac{1}{s_L} d\ln \text{tfp}$）。与竞争性市场中“自动化总能提高 TFP 与平均工资”不同，此处消灭高租金岗位把工人推入更低 VMPL 岗位，造成一阶配置效率损失——当自动化带来的直接成本节约 $\pi_g$ 较微薄而消散的租金较高时（“以省租金代替提效率”），净 TFP 与社会福利转负！注 12 进一步界定：既有机器资本深化与集约边际劳动增进型技术不损害配置效率，唯独广延边际夺走高租任务的自动化引发此弊。
4. **规范性边界：严格区分“租金”与“补偿性工资差异”（Section 2.4，`ch02#L708-L733`, `ch03#L7-L20`，pp. 20–21）**：高负效用（危险、单调、长工时）岗位因补偿性工资差异 $\zeta_{gx}$ 同样支付高薪且在实证上同样吸引企业自动化，但**规范福利含义截然相反**——自动化危险恶劣岗位符合社会计划者利益，唯有针对工人租金 $\mu_{gx}$ 的自动化构成配置无效率；故实证必须剔除工作质量差异。

## 原文直引（Verbatim Quote）
> "Worker rents distort hiring and automation decisions by creating a wedge between the wage firms must pay workers in some tasks and their opportunity cost. This wedge may be due to efficiency wages, bargaining, regulations (such as licensing requirements), or norms. These wedges artificially inflate the cost of hiring workers, reducing employment in high-rent tasks below the efficient level and encouraging excessive automation of these tasks." `[p. 1 / PDF p. 3, ch01_introduction.md#L23-L28]`

> "A key observation in our economy is that automating jobs that pay above-average rents (μ_Ag > μ_g) worsens allocative efficiency. At first this may seem paradoxical, since one might expect that eliminating high-rent jobs improves efficiency. This intuition is incorrect. Automation reallocates labor from high-rent to low-rent jobs, where workers' vmpl is lower. By pushing workers into lower-vmpl jobs, automation reduces allocative efficiency." `[pp. 17-18 / PDF pp. 19-20, ch02_theory_automation_and_labor_market_disto.md#L610-L618]`

> "The tfp formula in (11) establishes that rent dissipation offsets part of the productivity gains from automation and can even reduce aggregate productivity, average real wages, and welfare. This happens when new automation technologies are adopted in tasks where workers earn high rents but yield only small cost savings, so that automation saves on rents more than it improves efficiency." `[p. 18 / PDF p. 20, ch02_theory_automation_and_labor_market_disto.md#L628-L632]`

## 语境说明与局限提示
本论断出自 Acemoglu & Restrepo 的 NBER WP 32536（2024 年 6 月初版、2025 年 10 月修订，本卡定位所据版本，期刊定稿发表于 2026 年）第 1–2 节，是对 2019 年“平庸自动化”与 2022 年竞争性任务模型的重大理论深化，并与劳动过程学派（Noble 1995、Mueller 2021）关于“资本定向打击高薪强议价工会工种”的历史观察形成高度跨学科呼应。但须注意其方法论前提与边界：(1) 模型将工人租金设为**外生固定楔子**（未直接内生化工会瓦解、企业加成率 markups 与买方垄断的动态交互，作者在 `ch05` p. 45 列为后续方向）；(2) 与劳动过程学派将工会高薪视为反抗资本剥削的合理分配成果不同，本文在福利经济学意义上仍以“租金造成集约边际雇佣不足与楔子扭曲”作为基准参照系。
