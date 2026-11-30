---
id: CLM-acemoglu-gitmez-shadmehr-2026-democracy-erosion-and-coup
type: claim
scholar: SCH-acemoglu-daron
work_title: "Automation and Repression"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/acemoglu_gitmez_shadmehr_2026_automation_and_repression/ch08_democracy_and_repression.md#L12-L47"
original_pages: "pp. 37-38 (PDF pp. 39-40); also pp. 4, 39 (PDF pp. 6, 41)"
targets_cards:
  - CON-chartist-radicalism
  - CON-neo-luddism
  - POL-1799-1800-combination-acts
  - POL-1812-frame-breaking-act
debate: DEB-luddism-economic-vs-political
supports:
  - CLM-benanav-2020-underemployment-and-post-scarcity-critique
  - CLM-mueller-2021-actually-existing-automation-and-control
rebuts: []
qualifies:
  - CLM-acemoglu-johnson-2023-redirecting-technology-agenda
---

## 核心论断命题（Thesis）
即便社会最初实行工人占多数的**民主政体**，资本积累与自动化深化依然会从内部腐蚀民主的存续基础：在民主制下，多数工人将税率推至征税能力上限 $\hat\tau$ 以进行再分配，而资本家通过推翻民主、建立镇压型资本主义国家不仅能摆脱民主高税负，还能推行比民主制下更高的超额自动化（$I^r(K) > I_K(K)$）；由此产生的单交叉性使得反民主政变门槛 $\bar\tau(K)$ 随资本存量 $K$ 严格递减，只要民主征税能力不是极低（$\hat\tau > \bar\tau(\infty) = 1 - (1-\chi)(1-R)$），资本家终将在资本与自动化跨越临界阈值后联手发动**反民主政变**并转向镇压体制。

## 论证链条与经验依据（Reasoning & Evidence）
1. **民主政体下的税收均衡与资本家收益**（`ch08#L12-L36`，`p. 37 / PDF p. 39`）：在工人占多数的民主制下，工人最大化净收入 $(s_L(1-\tau)+\alpha\tau)Y$（$\alpha > 2$），因该式关于 $\tau$ 严格递增，民主政府必选最高可执行税率 $\hat\tau \in (0,1)$（上限源于税收无谓损失或资本藏匿/外逃，见脚注 18 引 Acemoglu & Robinson 2000, 2001a）。资本家联合选择自动化以最大化 $(1-\hat\tau)s_K(I;K)Y(I;K)$，最优自动化为 $I_K(K)$，净收益为 $u^{dem}(K) = (1-\hat\tau)s_K(I_K;K)Y(I_K;K)$。
2. **镇压政变收益与资本存量单交叉性**（`ch08#L37-L44`, `ch09#L7-L31`，`pp. 37–38 / PDF pp. 39–40`）：若资本家协调推翻民主并支付镇压成本 $RY$（政权存活概率 $1-\chi$），其最优自动化升至 $I^r(K) > I_K(K)$（由 Proposition 4），从而 $s_K(I^r;K) > s_K(I_K;K)$。与 Lemma 4 证明逻辑完全平行，包络定理保证比值 $u^r(K)/u^{dem}(K)$ 随 $K$ 严格递增，故 $u^r(K)$ 与 $u^{dem}(K)$ 满足关于 $K$ 的严格单交叉性（Lemma 11，`ch09#L8` 及附录 `ch09#L3905-L3981`，`A-29–A-30 / PDF pp. 76–77`）。
3. **政变临界阈值与动态泛化**（`ch09#L32-L47`，`p. 38 / PDF p. 40`）：资本家发动反民主政变当且仅当 $\hat\tau > \bar\tau(K) := 1 - (1-\chi)\frac{s_K(I^r;K)-R}{s_K(I_K;K)}\frac{Y(I^r;K)}{Y(I_K;K)}$（Eq. 34）。**Proposition 12** 证明 $\bar\tau(K)$ 随资本存量 $K$ 严格递减，且 $\lim_{K\to\infty}\bar\tau(K) = \bar\tau(\infty) = 1 - (1-\chi)(1-R)$。将其直接推广至第 6 节的动态资本积累框架可得 Theorem 1 的民主对应版：只要民主征税能力 $\hat\tau > \bar\tau(\infty)$，资本家要么立即推翻民主，要么在民主制下共存一段时间，待资本存量与自动化突破临界值后发动政变。
4. **现实政治经济学呼应**（`ch01#L15-L51`, `ch09#L79-L83`，`pp. 1–2, 39 / PDF pp. 3–4, 41`）：引言直指当代科技巨头（Palantir CEO Alex Karp、前 Google X 高管 Mo Gawdat 等）对“自动化—动乱—强力控制/限制选择/执法软件化”的公开表态，以及 2025 达沃斯百名百万富翁“taxes or pitchforks”公开信背后的两难：高自动化不仅制造“草叉”威胁，更通过放大民主再分配税负使资本精英对民主制度本身的容忍度持续下降。

## 原文直引（Verbatim Quote）
> "Proposition 12. Starting with democracy, capitalists coordinate and overthrow the regime to set up a repressive capitalist state whenever $\hat{\tau} > \bar{\tau}(K)$, where $\bar{\tau}(K)$ is given in (34). The threshold $\bar{\tau}(K)$ is decreasing in the capital stock, $K$, and satisfies $\lim_{K\to\infty} \bar{\tau}(K) = \bar{\tau}(\infty) = 1 - (1-\chi)(1-R)$." `[p. 38 / PDF p. 40, ch09_conclusion.md#L33-L35]`

> "Generalizing this model to our dynamic setup with capital accumulation is straightforward. In that case, we obtain an immediate generalizations of Theorem 1: so long as the tax collection capacity in a democracy is not very low ($\hat{\tau} > \bar{\tau}(\infty)$), either capitalists will immediately overthrow the democratic government, or, more interestingly, they will live under democracy for a while and once the level of the capital stock, and together with that the level of automation, reach critical thresholds, they will organize a coup against democracy." `[p. 38 / PDF p. 40, ch09_conclusion.md#L42-L47]`

## 语境说明与局限提示
本论断出自论文第 8 节“民主与镇压”及第 9 节结论，将 Acemoglu & Robinson (2000, 2001b, 2006) 经典的“不平等诱发精英反民主政变”理论引入任务型自动化与资本积累动态。作者在结论（`ch09#L84-L90`，`p. 39 / PDF p. 41`）坦承该扩展仍是高度简化的第一步：模型未建构民主制内部的微观政治互动，特别是**游说、竞选献金与“民主俘获（capture of democracy）”**等机制——在现实中，资本精英可能借制度俘获把有效税率 $\hat\tau$ 压低至 $\bar\tau(\infty)$ 以下，从而在保留选举外壳的同时实质瓦解再分配，而无需发动显性军事政变；此外，模型假定资本家在民主制下已能协调设定 $I_K(K)$ 且未赋予民主政府直接规制自动化水平 $I$ 的权力（若民主政府同时压低 $I$，资本家发动政变的激励还会进一步放大）。
