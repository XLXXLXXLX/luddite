---
id: CLM-acemoglu-gitmez-shadmehr-2026-automation-repression-complementarity
type: claim
scholar: SCH-acemoglu-daron
work_title: "Automation and Repression"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/acemoglu_gitmez_shadmehr_2026_automation_and_repression/ch05_the_capitalist_state.md#L408-L519"
original_pages: "pp. 19-21 (PDF pp. 21-23); also pp. 2-3, 12-18 (PDF pp. 4-5, 14-20)"
targets_cards:
  - THE-task-displacement-and-reinstatement
  - CON-luddism
  - INS-british-army
  - INS-home-office
debate: DEB-automation-productivity-bandwagon
supports:
  - CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement
  - CLM-acemoglu-johnson-2024-ricardo-thompson-synthesis
  - CLM-horn-2006-threat-from-below-and-machine-breaking-1789
rebuts: []
qualifies:
  - CLM-frey-2019-labor-replacing-vs-enabling-and-luddite-trap
---

## 核心论断命题（Thesis）
在将任务型自动化模型与工人全局博弈起义嵌入同一政治经济框架后，**自动化与国家镇压之间存在内生互补性（complementarity between automation and repression）**：分散竞争市场因无视自动化推高劳资不平等所引发的起义外部性而过度自动化；代表资本家联合利益的“资本主义国家”若仅靠规制将被迫把自动化压低至最大化劳动收入的水平（$I^0 = I_L < I^d$），若靠征税提供公共品再分配则面临自动化程度越高、所需税率越高的递增边际成本（$I^0 < I^s < I^d$），而暴力镇压具有固定产出成本比例 $R$ 且允许资本家推行高于产出最大化的超额自动化（$I^r > I_K > I^Y$）；因此，只要起义威胁不是极弱（$\beta > \bar\beta(K)$），随着资本存量 $K$ 增加，资本主义国家必然更倾向于放弃再分配而选择镇压。

## 论证链条与经验依据（Reasoning & Evidence）
1. **全局博弈起义约束与分散均衡外部性**（`ch02–ch04`，`pp. 6–11 / PDF pp. 8–13`）：沿用 Acemoglu & Restrepo (2018b) 连续统任务模型（$i\in[0,1]$，CES 替代弹性 $\sigma$）并耦合 Morris & Shin (1998, 2003) 全局博弈起义模型；在私有信号噪声趋近于零的极限下，政权存活概率为 $\frac{w+c}{b} = \frac{1}{\beta}\frac{w+c}{rK/L}$（Proposition 1，`ch03#L76-L93`, `ch04#L7-L20`），随资本份额上升、劳动份额下降而严格降低。竞争性分散均衡虽最大化总产出（$I^d = I^Y = \frac{K}{K+L}$），却忽视起义风险，且满足严格排序 $I_L(K) < I^d(K) = I^Y(K) < I_K(K)$（Proposition 2，`ch04#L226-L246`）。
2. **纯规制、镇压与再分配三种工具的自动化排序**（`ch05#L44-L354`，`pp. 13–18 / PDF pp. 15–20`）：
   - **仅规制自动化**：因起义回报 $b \propto rK/L$ 抵消了资本回报上升，国家目标退化为 $\frac{1}{\beta}wL$，被迫选择 $I^0(K) = I_L(K) < I^Y(K)$（Proposition 3，`ch05#L64-L77`），与历史上罗马皇帝韦斯帕芗及伊丽莎白一世拒绝省力发明以防动乱的案例吻合（`ch01#L205-L214`，`p. 5 / PDF p. 7`）。
   - **镇压 + 规制**：支付固定产出比例 $R\in(0,1)$ 将起义成功概率压至 $\chi\in[0,1)$，有效税率 $R/s_K$ 随 $s_K$ 上升而被摊薄，反而激励国家采用比无起义时资本家最偏好水平还高的超额自动化：$I^r(K) > I_K(K) > I^Y(K)$（Proposition 4，`ch05#L111-L128`）。
   - **再分配 + 规制**：征税 $\tau$ 供给公共品 $g=\tau Y/L$（工人效用 $\alpha g, \alpha>2$），最优税率 $\tau^*(s_L)=\frac{\alpha-2s_L}{2\alpha-2s_L}$ 随劳动份额 $s_L$ 下降而上升（Lemma 2，`ch05#L225-L227`），故自动化须被限制在 $I^0(K) < I^s(K) < I^d(K) < I^r(K)$（Proposition 5，`ch05#L250-L277`）。
3. **有效成本单交叉性与资本存量—镇压互补性**（`ch05#L408-L519`，`pp. 19–21 / PDF pp. 21–23`）：由包络定理与 $s_K(I^r;K) > s_K(I^s;K)$ 可证 $u^r(K)/u^s(K)$ 随 $K$ 严格递增，有效成本 $e^r(K)$ 与 $e^s(K)$ 满足关于 $K$ 的严格单交叉性（Lemma 4，`ch05#L448`）。据此，国家选择镇压当且仅当 $\beta > \bar\beta(K)$，而临界阈值 $\bar\beta(K)$ 随镇压成本 $R$ 与残余起义风险 $\chi$ 递增、**随资本存量 $K$ 严格递减**，并在 $\alpha \ge \frac{1-\sigma}{\sigma}$ 时收敛至 $\bar\beta(\infty) = \frac{1}{1-\chi}\frac{\alpha}{4(1-R)}$（Proposition 6，`ch05#L467-L475`）。

## 原文直引（Verbatim Quote）
> "The most important, and to the best of our knowledge novel, result of our analysis is a complementarity between automation and repression. More automation reduces the labor share of national income, and because incentives to revolt are related to the capital share relative to the labor share, it increases the probability of a successful revolt. The capitalist state tries to counterbalance this using repression or redistribution. Because redistribution has an extra cost relative to repression—as more automation necessitates more redistribution—growing automation favors repression. All of the results in our paper turn on this complementarity." `[p. 3 / PDF p. 5, ch01_introduction.md#L96-L103]`

> "Proposition 6. The capitalist state represses if and only if the incentives to revolt are sufficiently high, $\beta > \bar{\beta}(K)$, and redistributes otherwise, where $\bar{\beta}(K)$ is given in (27). The threshold $\bar{\beta}(K)$ is increasing in repression cost factor, $R$; is increasing in the probability of successful revolt under repression, $\chi$; and is decreasing in the capital stock $K$. If $\alpha \geq \frac{1-\sigma}{\sigma}$, it satisfies $\lim_{K\to\infty} \bar{\beta}(K) = \bar{\beta}(\infty) := \frac{1}{1-\chi}\frac{\alpha}{4(1-R)}$." `[p. 20 / PDF p. 22, ch05_the_capitalist_state.md#L467-L475]`

## 语境说明与局限提示
本论断出自 NBER 工作论文（尚未经期刊同行评议）第 1、4、5 节，构成了全篇静态分析与后续动态定理的机制基石。其核心驱动力在于镇压具有显著固定产出成本比例 $R$（对应供养常备军与维稳警察机构，见脚注 2 引 Svolik 2012、Greitens 2016、Paine 2022），而再分配成本随劳动份额萎缩而内生递增。模型局限在于：假定资本家通过“资本主义国家”完全克服集体行动困境、镇压成功概率 $1-\chi$ 与成本比例 $R$ 为外生常数（未内生化军队倒戈的护卫困境或自动化程度对起义组织能力的反向影响），且在任务内假定资本与劳动完全替代、无工人技能分层。
