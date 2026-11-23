---
id: CLM-caprettini-voth-2020-threshing-machines-and-swing-riots
type: claim
scholar: SCH-caprettini-bruno
work_title: "Rage against the Machines: Labor-Saving Technology and Unrest in Industrializing England"
publication_year: 2020
source_tier: A
local_source_path: "sources/articles/caprettini_voth_2020_rage_against_the_machines/ch03_iii_empirical_analysis.md#L199-L592"
original_pages: "pp. 305–315 (AER: Insights 2[3]) / [PDF pp. 1–11]"
targets_cards:
  - CON-machine-breaking
  - CON-task-scape
  - POL-enclosure-acts
  - PER-ricardo-david
debate: DEB-rural-vs-industrial-luddism
perspectives:
  - quantitative-cliometric
  - contentious-politics
supports:
  - CLM-navickas-2011-agricultural-machinery-and-rumour-panic
  - CLM-roberts-2017-contracting-makeshift-economy
  - CLM-acemoglu-johnson-2024-productivity-bandwagon-critique
rebuts: []
qualifies:
  - CLM-tilly-1995-machine-breaking-structural-position
---

## 核心论断命题（Thesis）
依托英格兰与威尔士 9,674 个教区的截面样本（主回归以教区为观测；教区×十年面板只用于重土占比的事前趋势）与土壤母质工具变量（重质粘土占比），Caprettini 与 Voth（2020）首次在因果计量层面证明：1800–1830 年间省劳力脱粒机的扩散显著推高了 1830–1832 年“斯温船长”骚乱（Captain Swing riots）的发生概率与频次；这一结果揭示了不同于传统“负向经济冲击致乱”的新通道——**正向生产率技术冲击若属劳力替代型，被作者解释为省力技术提高地主利润、降低劳动所得份额后可能激化抗争；正文并未估计教区劳动收入份额**。

## 论证链条与经验依据（Reasoning & Evidence）
1. **剧烈的季节性生计剥夺机制**：机械化前，冬季手打脱粒占英格兰农业雇工冬季收入高达 **50%**（引 Clark 2001）。1786 年 Andrew Meikle 发明脱粒机并于 1810 年后加速普及，马拉（水力）脱粒机使人均生产率激增 **5 倍（10 倍）**。结合 1834 年济贫法失业数据可见，脱粒机普及教区的冬季失业率高达 **7.6%**（未普及区仅 **5.5%**），而夏季失业率毫无差异（$\beta = -0.001, p = 0.868$）（`ch01#L47-L48`, `ch02#L10-L17, L49-L52`, `[pp. 306–307]`）。
2. **全量教区数据库建构与描述统计**：检索 1800 年 1 月至 1830 年 7 月 **60 种地方报纸、118,758 期**中的 `"threshing machine"` 广告（466 个教区共 549 条），叠加农业委员会《农业总览》（*General Views of Agriculture*）记录构建教区脱粒机存量；骚乱数据取自 Holland (2005) FACHRS 数据库（45 郡逾 3,000 起骚乱，1830 下半年 514 台脱粒机遇袭）。无条件统计显示，无脱粒机教区骚乱概率为 **13.6%**，而有脱粒机教区飙升至 **26.1%**（翻倍，`ch01#L25-L27`, `ch02#L26-L41`, `[pp. 306–307]`）。
3. **OLS 基准回归与不可观测选择稳健性**：在最大样本 **N = 9,674** 个教区中控制 1801 年人口密度、农业劳动力占比、性别比、至报刊城镇距离、至首爆点 Elham 距离及英格兰四农业区加威尔士的区域固定效应后，教区每多观测 1 台脱粒机，OLS 预测斯温骚乱显著增加 **0.389 起** `[0.071]`（含区域 FE 为 **0.353 起** `[0.071]`）；Oster (2019) 系数稳定性检验表明，不可观测选择须达可观测选择的 **54.8%** 方能推翻显著性（`ch03#L210-L391, L403-L408`, `[pp. 311–312]`）。
4. **重质粘土工具变量（2SLS）识别与排他性验证**：鉴于地主可能因惧怕骚乱回避装机及严重观测误差（320 个发生袭机教区中仅 36 个即 11% 有报刊广告记录，`ch03#L441-L442`），作者利用英国地质母质层 $1\times 1\text{ km}$ 数据的**重质粘土占比（share of heavy soil）**作工具变量——英国紧实蓄水粘土不利小麦耕作，而**小麦是唯一适合早期脱粒机盈利加工的谷物**（燕麦与大麦人工连枷更便宜）。一阶段 F 统计量达 **17.7（含控制）/ 15.9（加区域 FE）**；平衡性检验显示重土占比与 1803 人均济贫税、总谷物占比、职业结构、人口密度及 1758–1829 年历史骚乱均无关，且教区×十年面板证实 1830 年前无前趋势。最终 2SLS 系数高达 **6.361** `[1.616]`（加区域 FE 为 **6.557** `[1.768]`，Rubin-Anderson $p = 0.000$），证实脱粒机对斯温暴动的强因果推力（`ch03#L230-L247, L372-L378, L420-L592`, `ch04#L17-L27`, `[pp. 311–315]`）。

## 原文直引（Verbatim Quote）
> "In parishes without threshing machines, the riot probability was 13.6 percent; in places where they had spread, it was twice as high (26.1 percent). ... To identify the causal effect of new technology, we instrument threshing machine adoption with soil composition. We use the share of heavy, clay-rich soils, which predicts wheat cultivation—the only crop that could be processed profitably with early threshing machines. We obtain strong IV results, confirming the link between labor-saving technology adoption and unrest." `[p. 306 / PDF p. 2, ch01#L25-L35]`

> "The IV estimates in Table 2 suggest that one extra machine, installed because of land characteristics, translated into 6.4–6.6 more riots during 1830–1832. These numbers are significantly larger than OLS estimates for the reasons we discussed in Section IIIB." `[p. 315 / PDF p. 11, ch04#L20-L23]`

> "Our findings unify the literatures on technological change and the economic determinants of unrest, providing evidence for an additional channel—the distributional effect of the new technology. The current literature on income and unrest overwhelmingly focuses on negative shocks. In contrast, new technologies represent a positive shock to output and productivity. Threshing machines are labor saving, producing the same output with less work. This increased profits for landowners but reduced the share of income going to labor." `[p. 317 / PDF p. 13, ch05#L39-L45]`

## 语境说明与局限提示
本论断是全文的核心因果计量基石，将 1811–1817 工业卢德研究向 1830 乡村脱粒机暴动延伸，并与 Navickas (2011) 关于 1812 年脱粒机纵火及 Roberts (2017) 关于生计收缩的质性史学相互印证。需注意三点计量边界：① 2SLS 系数（6.4–6.6 起/台）之所以远超 OLS（0.35–0.39），在很大程度上反映“广告+农调”仅捕捉到真实脱粒机存量的约一成（测量尺度放大效应），不宜机械直译为“每多一台真实脱粒机引发 6.5 次骚乱”；② 作者坦言缺乏教区级数据直接控制对旧济贫法的不满及爱尔兰移民冲击（`ch03#L208, L398`）；③ 斯温暴动发生于 1830–1832 农业区，将其外推至 1811–1817 工业卢德或现代自动化时需留意组织传统与劳动力市场结构的差异。
